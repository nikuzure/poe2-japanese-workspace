#!/usr/bin/env python3
"""今のパッシブツリーから、弱いノードを強いノードへ自動で入れ替えて、火力の高い形を探す。

- 開始地点からつながっていること、点数、耐久（ライフ・アーマーと回避・再生・耐性など）を下げないことを守る
- 外してよい点数ごとに、一番良かった案を出す。全部の組み合わせは試さないので「見つけた中で一番」
- 点を増やして外さなければ、「次に何を取るか」にも使える

例: python scripts/passive_opt.py --sample > tree_build.json
    python scripts/passive_opt.py tree_build.json --tree tree.json
    python scripts/passive_opt.py tree_build.json --tree tree.json --add 5 --remove 0

手順と tree.json の取り方は guides/passive_respec.md。
"""
import argparse
import json
import math
import os
import random
import sys
import time
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

# ツリーの効果ID → (種類, 効く割合)。割合は「ボスに効いている時間」の目安。
# 種類: inc=ダメージ増加 / gain=物理として追加 / mag=出血の強度 / fast=出血の速度 / speed=アタックスピード
COMMON = {
    "damage_+%": ("inc", 1), "attack_damage_+%": ("inc", 1), "melee_damage_+%": ("inc", 1),
    "physical_damage_+%": ("inc", 1), "physical_attack_damage_+%": ("inc", 1),
    "attack_damage_+%_vs_rare_or_unique_enemy": ("inc", 1), "damage_+%_to_rare_and_unique_enemies": ("inc", 1),
    "damage_vs_enemies_on_low_life_+%": ("inc", 0.35),
    "non_skill_base_all_damage_%_to_gain_as_physical": ("gain", 1),
    "attack_speed_+%": ("speed", 1), "melee_attack_speed_+%": ("speed", 1), "skill_speed_+%": ("speed", 1),
    "attack_speed_+%_if_rare_or_unique_enemy_nearby": ("speed", 1),
}
PROFILES = {
    "one_hand": {
        "damage_+%_with_one_handed_weapons": ("inc", 1), "damage_+%_with_one_handed_melee_weapons": ("inc", 1),
        "one_handed_attack_speed_+%": ("speed", 1), "one_handed_melee_attack_speed_+%": ("speed", 1)},
    "dual_wield": {
        "damage_while_dual_wielding_+%": ("inc", 1), "attack_speed_while_dual_wielding_+%": ("speed", 1)},
    "sword": {"sword_damage_+%": ("inc", 1), "sword_attack_speed_+%": ("speed", 1)},
    "two_hand": {
        "damage_+%_with_two_handed_weapons": ("inc", 1), "two_handed_melee_attack_speed_+%": ("speed", 1)},
    "bleed": {
        "attack_damage_vs_bleeding_enemies_+%": ("inc", 1), "hit_damage_+%_vs_enemies_affected_by_ailments": ("inc", 1),
        "damage_+%_vs_enemies_affected_by_status_ailments": ("inc", 1),
        "base_bleeding_effect_+%": ("mag", 1), "ailment_effect_+%": ("mag", 1), "base_damaging_ailment_effect_+%": ("mag", 1),
        # 1回のヒットで5%、最大50%。ボスに当て続けて最大になっている前提
        "bleeding_magnitude_+%_for_each_time_you_have_hit_recently_up_to_50%": ("mag", 10),
        "faster_bleed_%": ("fast", 1), "damaging_ailments_deal_damage_+%_faster": ("fast", 1)},
    "readied": {
        "base_bleeding_effect_+%_if_used_from_readied": ("mag", 1),
        "damage_+%_if_you_have_used_a_skill_from_readied_stance_recently": ("inc", 1),
        "non_skill_base_all_damage_%_to_gain_as_physical_if_used_from_readied": ("gain", 1)},
    "herald_of_blood": {
        "damage_+%_while_affected_by_a_herald": ("inc", 1), "physical_damage_+%_while_affected_by_herald_of_blood": ("inc", 1)},
    "maim": {"attack_damage_+%_vs_maimed_enemies": ("inc", 0.8)},
}
# 下げてはいけない耐久。種類: (表示名, {効果ID: 割合})
DEFENCE = {
    "armour_evasion": ("アーマーと回避 increased%", {
        "evasion_and_physical_damage_reduction_rating_+%": 1, "physical_damage_reduction_rating_+%": 0.5, "evasion_rating_+%": 0.5}),
    "regen": ("ライフ再生 %/秒", {"life_regeneration_rate_per_minute_%": 1 / 60}),
    "resist": ("耐性の合計%", {
        "base_cold_damage_resistance_%": 1, "base_fire_damage_resistance_%": 1, "base_lightning_damage_resistance_%": 1,
        "base_chaos_damage_resistance_%": 1, "base_resist_all_elements_%": 3}),
    "flask": ("フラスコのライフ回復 %", {"flask_life_recovery_rate_+%": 1, "flask_life_to_recover_+%": 1}),
    "life": ("筋力などからのライフ", {}),  # 計算は totals()
}
ATTR = "display_passive_attribute_text"  # 能力値を選べる小ノード（+5）
SAMPLE = {
    "注意": "架空の例。自分のキャラの値に書き換える。説明は guides/passive_respec.md",
    "class": "Duelist", "points": 83, "passives": [2394, 2455],
    "profiles": ["one_hand", "dual_wield", "sword", "bleed", "readied"],
    "base": {"inc": 0, "gain": 30, "mag": 0, "fast": 0, "speed": 20},
    "bleed_share": 0.7, "attr_nodes_needed": 2, "keep": [], "weights": {}, "jewel": {},
}


class InputError(Exception):
    pass


class Tree:
    def __init__(self, data, build):
        self.cls = build["class"]
        starts = {c["name"]: str(c["startingNode"]) for c in data["classes"]}
        if self.cls not in starts:
            raise InputError(f"class は {', '.join(starts)} のどれかにしてください")
        self.start = starts[self.cls]
        self.nodes = {
            i: n for i, n in data["nodes"].items()
            if not n.get("ascendancyName") and not n.get("ascendancyUnlock") and not n.get("variants")
            and (i == self.start or i not in starts.values())}
        self.adj = defaultdict(list)
        for i, n in self.nodes.items():
            for o in n.get("out", []):
                o = str(o)
                if o in self.nodes and o not in self.adj[i]:
                    self.adj[i].append(o)
                    self.adj[o].append(i)

    def view(self, i):
        """クラスで切り替わるノードは、そのクラス側の名前と効果を返す。"""
        n = self.nodes[i]
        return {**n, **(n.get("overrides") or {}).get(self.cls, {})}

    def connected(self, chosen):
        seen, queue = {self.start}, deque([self.start])
        while queue:
            for j in self.adj[queue.popleft()]:
                if j in chosen and j not in seen:
                    seen.add(j)
                    queue.append(j)
        return seen - {self.start}


class Model:
    def __init__(self, tree, build):
        self.tree, self.b = tree, build
        self.weights = dict(COMMON)
        for p in build["profiles"]:
            if p not in PROFILES:
                raise InputError(f"profiles の「{p}」がありません。使えるもの: {', '.join(PROFILES)}")
            self.weights.update(PROFILES[p])
        self.weights.update({k: tuple(v) for k, v in build["weights"].items()})
        self.keys = ["inc", "gain", "mag", "fast", "speed", "str", "attr", *[k for k in DEFENCE if k != "life"]]
        for kind, _ in self.weights.values():
            if kind not in self.keys[:5]:
                raise InputError(f"weights の種類「{kind}」は使えません")
        self.vec = {i: self.vector(i) for i in tree.nodes}
        self.floor = None

    def vector(self, i):
        out = dict.fromkeys(self.keys, 0.0)
        node = self.tree.view(i)
        stats = [(s["id"], s.get("v", 0)) for s in node.get("stats", [])]
        if node.get("isJewelSocket"):
            stats += list(self.b["jewel"].items())
        for sid, v in stats:
            if sid in self.weights:
                kind, factor = self.weights[sid]
                out[kind] += v * factor
            if sid in ("base_strength", "base_strength_and_dexterity", "base_strength_and_intelligence", "additional_all_attributes"):
                out["str"] += v
            if sid == ATTR:
                out["attr"] += 1
            for key, (_, ids) in DEFENCE.items():
                if sid in ids:
                    out[key] += v * ids[sid]
        return [out[k] for k in self.keys]

    def total(self, chosen):
        t = [0.0] * len(self.keys)
        for i in chosen:
            t = [a + b for a, b in zip(t, self.vec[i])]
        return t

    def parts(self, t):
        """(ヒット, 出血) の相対値。出血はアタックスピードの影響を受けないとみなす。"""
        base, m = self.b["base"], dict(zip(self.keys, t))
        hit = (1 + (base["inc"] + m["inc"]) / 100) * (1 + (base["gain"] + m["gain"]) / 100)
        return (hit * (1 + (base["speed"] + m["speed"]) / 100),
                hit * (1 + (base["mag"] + m["mag"]) / 100) * (1 + (base["fast"] + m["fast"]) / 100))

    def defence(self, t):
        m = dict(zip(self.keys, t))
        m["life"] = 2 * (m["str"] + 5 * max(0, m["attr"] - self.b["attr_nodes_needed"]))
        return {k: m[k] for k in DEFENCE}

    def set_baseline(self, chosen, attr_strength):
        t = self.total(chosen)
        self.base_parts = self.parts(t)
        self.floor = self.defence(t)
        if attr_strength is not None:  # 今、実際に筋力にしている数を基準にする
            self.floor["life"] = 2 * (dict(zip(self.keys, t))["str"] + 5 * attr_strength)

    def damage(self, t, share=None):
        share = self.b["bleed_share"] if share is None else share
        hit, bleed = self.parts(t)
        return (1 - share) * hit / self.base_parts[0] + share * bleed / self.base_parts[1]

    def score(self, t):
        lost = 0.0
        for k, v in self.defence(t).items():
            if v < self.floor[k] - 1e-9:
                lost += 0.1 + (self.floor[k] - v) / self.floor[k]
        return math.log(self.damage(t)) - 0.5 * lost

    def useful(self, i):
        return any(self.vec[i])


def paths(tree, model, chosen, depth):
    """選択済みの所から近い順に、途中のノードの得も見ながら道を作る。"""
    dist, gain, prev = {i: 0 for i in chosen}, {}, {}
    dist[tree.start] = 0
    layer = list(dist)
    for d in range(1, depth + 1):
        found = {}
        for i in layer:
            for j in tree.adj[i]:
                if j in dist or tree.nodes[j].get("isKeystone"):
                    continue
                g = gain.get(i, 0) + model.rough[j]
                if j not in found or g > found[j][0]:
                    found[j] = (g, i)
        for j, (g, i) in found.items():
            dist[j], gain[j], prev[j] = d, g, i
        layer = list(found)
        for j in layer:
            if model.useful(j):
                route, k = [], j
                while k in prev:
                    route.append(k)
                    k = prev[k]
                yield route


def fill(tree, model, chosen, points, rng, noise, original, max_removed, depth=9):
    chosen, t = set(chosen), model.total(chosen)
    while len(chosen) < points:
        now, best = model.score(t), None
        room = points - len(chosen)
        # 戻さなければならない点数（外しすぎの分）を残す
        missing = max(0, len(original - chosen) - max_removed)
        for route in paths(tree, model, chosen, min(depth, room)):
            new = sum(1 for i in route if i not in original)
            if new > room - missing:
                continue
            u = t
            for i in route:
                u = [a + b for a, b in zip(u, model.vec[i])]
            value = (model.score(u) - now) / len(route) * rng.uniform(1 - noise, 1 + noise)
            if best is None or value > best[0]:
                best = (value, route, u)
        if best is None:
            break
        chosen.update(best[1])
        t = best[2]
    return chosen


def prune(tree, chosen, count, keep, rng):
    """端のノードから順に、つながりを壊さずに外す。半分は1つの枝にまとめて外す。"""
    chosen, last = set(chosen), None
    focus = rng.random() < 0.5
    for _ in range(count):
        leaves = [i for i in chosen if i not in keep and sum(j in chosen or j == tree.start for j in tree.adj[i]) <= 1]
        if not leaves:  # 輪になっている所は、外してもつながる1点を探す
            leaves = [i for i in chosen if i not in keep and len(tree.connected(chosen - {i})) == len(chosen) - 1]
        if not leaves:
            break
        near = [i for i in leaves if last and i in tree.adj[last]]
        last = rng.choice(near if focus and near else leaves)
        chosen.remove(last)
    return chosen


def optimise(tree, model, original, points, max_removed, seconds, rng, keep):
    best = cur = fill(tree, model, original, points, rng, 0, original, max_removed)
    best_s = cur_s = model.score(model.total(best))
    if max_removed == 0:
        return best
    start = time.time()
    while (passed := (time.time() - start) / seconds) < 1:
        cut = prune(tree, cur, rng.randint(1, min(30, max(2, 2 * max_removed))), keep, rng)
        new = fill(tree, model, cut, points, rng, 0.4, original, max_removed)
        if len(original - new) > max_removed or len(new) < points:
            continue
        s = model.score(model.total(new))
        if s > cur_s or rng.random() < math.exp((s - cur_s) / (0.02 * (1 - passed) + 1e-6)):
            cur, cur_s = new, s
            if s > best_s:
                best, best_s = new, s
    return best


def job(args):
    tree, model, original, points, limit, seconds, seed, keep = args
    new = optimise(tree, model, original, points, limit, seconds, random.Random(seed), keep)
    return model.score(model.total(new)), sorted(new)


def routes(tree, original, new, ja):
    """取るノードを、残すノードからの道順にして返す。"""
    done, out = (original & new) | {tree.start}, []
    def label(i):
        n = tree.view(i)
        stats = ", ".join(f"{s['id']}={s.get('v', '')}" for s in n.get("stats", []))
        return f"{ja.get(n['name'], n['name'])}{{{stats}}}"
    while todo := new - done:
        first = min((i for i in todo if any(j in done for j in tree.adj[i])), key=int)
        origin = min((j for j in tree.adj[first] if j in done), key=int)
        line, i = [], first
        while i:
            line.append(i)
            done.add(i)
            i = next((j for j in tree.adj[i] if j in new - done), None)
        out.append(f"{label(origin)} の隣から → " + " → ".join(label(i) for i in line))
    return out


def keystones(tree, chosen, ja, depth=4):
    """選んだツリーから近いキーストーンと点数。キーストーンは自動では取らないので、知らせるだけ。"""
    dist, queue, out = {i: 0 for i in chosen}, deque(chosen), []
    while queue:
        i = queue.popleft()
        for j in tree.adj[i]:
            if j not in dist and dist[i] < depth:
                dist[j] = dist[i] + 1
                if tree.nodes[j].get("isKeystone"):
                    out.append(f"{ja.get(tree.view(j)['name'], tree.view(j)['name'])} {dist[j]}点")
                else:
                    queue.append(j)
    return "、".join(out) or "なし"


def names(tree, ids, ja):
    """ノータブル等は1つずつ、小ノードは名前ごとにまとめる。"""
    big, small = [], defaultdict(int)
    for i in sorted(ids, key=lambda i: tree.view(i)["name"]):
        n = tree.view(i)
        if n.get("isNotable") or n.get("isKeystone") or n.get("isJewelSocket"):
            big.append(f"{ja.get(n['name'], n['name'] + '（日本語名は要確認）')}[{i}]")
        else:
            small[n["name"]] += 1
    return big, [f"{k}×{v}" for k, v in small.items()]


def japanese():
    try:
        from lookup import load_entries
        out = {"[Jewel] Socket": "ジュエルソケット"}
        for e in load_entries():
            kind, en, name = (e.get(k) if isinstance(e, dict) else getattr(e, k, None) for k in ("kind", "en", "ja"))
            if en and name and ("ノータブル" in str(kind) or "キーストーン" in str(kind)):
                out.setdefault(en, f"{name}（{en}）")
        return out
    except Exception:  # 対訳表が読めなくても計算は続ける
        return {}


def load_build(path):
    raw = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    unknown = set(raw) - set(SAMPLE) - {"attr_strength", "note", "updated"}
    if unknown:
        raise InputError(f"知らない項目です: {', '.join(sorted(unknown))}")
    for key in ("class", "points", "passives", "profiles", "base"):
        if key not in raw:
            raise InputError(f"{key} を書いてください（--sample を参照）")
    missing = set(SAMPLE["base"]) - set(raw["base"])
    if missing:
        raise InputError(f"base に {', '.join(sorted(missing))} を書いてください")
    build = {"bleed_share": 0.0, "attr_nodes_needed": 0, "keep": [], "weights": {}, "jewel": {}, **raw}
    if not 0 <= build["bleed_share"] <= 1:
        raise InputError("bleed_share は 0〜1 にしてください")
    return build


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("build", nargs="?")
    ap.add_argument("--tree", help="ツリーのデータ（guides/passive_respec.md）")
    ap.add_argument("--remove", default="5,10,20,200", help="外してよい点数。カンマ区切り（既定 5,10,20,200）")
    ap.add_argument("--add", type=int, default=0, help="これから増える点数")
    ap.add_argument("--seconds", type=float, default=40, help="1案あたりの計算時間")
    ap.add_argument("--runs", type=int, default=min(6, os.cpu_count() or 1), help="同時に走らせる計算の数。一番良いものを採る")
    ap.add_argument("--sample", action="store_true", help="入力の見本を出す")
    args = ap.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, ensure_ascii=False, indent=1))
        return 0
    if not args.build or not args.tree:
        ap.error("入力ファイルと --tree が必要です")
    try:
        build = load_build(args.build)
        tree = Tree(json.loads(Path(args.tree).read_text(encoding="utf-8")), build)
        model = Model(tree, build)
        original = {str(i) for i in build["passives"]} & set(tree.nodes)
        loose = original - tree.connected(original)
        if loose:
            raise InputError(f"開始地点につながらないノードがあります: {', '.join(sorted(loose))}")
        if len(original) > build["points"]:
            raise InputError(f"取得済みが {len(original)} 点で、points の {build['points']} を超えています")
        keep = {str(i) for i in build["keep"]}
        if keep - original:
            raise InputError(f"keep に、取得していないノードがあります: {', '.join(sorted(keep - original))}")
    except (InputError, OSError, json.JSONDecodeError, KeyError) as e:
        print(f"入力エラー: {e}", file=sys.stderr)
        return 1
    model.set_baseline(original, build.get("attr_strength"))
    t0 = model.total(original)
    one = model.score(t0)
    model.rough = {}
    for i in tree.nodes:  # 道を選ぶときの目安（今のツリーに1つ足した得）
        model.rough[i] = model.score([a + b for a, b in zip(t0, model.vec[i])]) - one
    ja, points = japanese(), build["points"] + args.add
    print(f"基準: 取得済み {len(original)} 点 / 使える点 {points} 点")
    print("合計: " + ", ".join(f"{k} {v:g}" for k, v in zip(model.keys, t0)))
    print("近くのキーストーン（計算に入れていない）: " + keystones(tree, original, ja))
    shares = sorted({max(0, build["bleed_share"] - 0.2), build["bleed_share"], min(1, build["bleed_share"] + 0.2)})
    limits = [int(x) for x in args.remove.split(",")]
    tasks = [(tree, model, original, points, limit, args.seconds, seed, keep) for limit in limits for seed in range(1 if limit == 0 else args.runs)]
    with ProcessPoolExecutor(max(1, args.runs)) as pool:
        found = list(pool.map(job, tasks))
    for limit in limits:
        # 外す点数が少ない案は、多い案の条件も満たすので候補に入れる
        results = [f for f, task in zip(found, tasks) if task[4] <= limit]
        new = set(max(results)[1])
        own = [f[0] for f, task in zip(found, tasks) if task[4] == limit]
        assert tree.connected(new) == new and len(new) <= points and keep <= new
        t = model.total(new)
        d, f = model.defence(t), model.floor
        print(f"\n## 外すのは最大{limit}点: 実際は{len(original - new)}点を外し、{len(new - original)}点を取る")
        print("火力（今=100%）: " + " / ".join(f"出血の割合{s:.0%}なら {model.damage(t, s):.1%}" for s in shares))
        print("耐久: " + " / ".join(f"{DEFENCE[k][0]} {f[k]:g}→{d[k]:g}" for k in DEFENCE) + ("" if all(d[k] >= f[k] - 1e-9 for k in d) else " ★下がる項目あり"))
        print(f"計算ごとの差: {math.exp(min(own)):.1%}〜{math.exp(max(own)):.1%}（差が大きければ --seconds を増やす）")
        for label, ids in (("外す", original - new), ("取る", new - original)):
            big, small = names(tree, ids, ja)
            print(f"{label}: {'、'.join(big) or 'ノータブルなし'} ｜小ノード: {'、'.join(small) or 'なし'}")
        for line in routes(tree, original, new, ja):
            print("  道順: " + line)
        ignored = defaultdict(float)
        for sign, ids in ((1, new - original), (-1, original - new)):
            for i in ids:
                for s in tree.view(i).get("stats", []):
                    if s["id"] not in model.weights and s["id"] != ATTR and not any(s["id"] in x[1] for x in DEFENCE.values()):
                        ignored[s["id"]] += sign * s.get("v", 0)
        print("火力に数えていない増減: " + (", ".join(f"{k} {v:+g}" for k, v in ignored.items() if v) or "なし"))
        print(f"ID 外す={sorted(map(int, original - new))} 取る={sorted(map(int, new - original))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
