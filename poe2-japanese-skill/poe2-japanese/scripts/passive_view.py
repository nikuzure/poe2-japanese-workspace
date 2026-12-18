#!/usr/bin/env python3
"""今のパッシブツリーを日本語の一覧にし、あと数点で取れるノードを並べる。

- 取得済み: キーストーン、ノータブル、ジュエルソケット、アセンダンシー、小ノード、能力値、効果の合計
- 候補: 取得済みの所から N 点以内で届くノータブル・キーストーン・ジュエルソケットと、その点数・道順・効果
- ビルドの種類（アタック・呪文・ミニオンなど）を問わない。良し悪しの判断はしない（材料を出すだけ）

例: python scripts/passive_view.py pob.txt --data tree_data      # PoB2 のビルドコードを保存したもの（.xml でもよい）
    python scripts/passive_view.py char.json --data tree_data    # poe.ninja から保存したもの
    python scripts/passive_view.py char.json --data tree_data --near 8 --find 毒
    python scripts/passive_view.py char.json --data tree_data --only near
    python scripts/passive_view.py char.json --data tree_data --history tree_history --only diff   # 前回からの変化だけ

データの取り方と入力の書き方は guides/passive_respec.md。
"""
import argparse
import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path

ATTR_TEXT = "display_passive_attribute_text"


class InputError(Exception):
    pass


# ---------- データの読み込み ----------

def has_japanese(text):
    return bool(re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", text))


def load_data(paths):
    """フォルダかファイルを受け取り、中身でツリー・日本語名・効果文を見分ける。"""
    files = []
    for p in paths:
        p = Path(p)
        files += sorted(p.glob("*.json")) if p.is_dir() else [p]
    tree, names, stats_ja, stats_en = None, None, {}, {}
    for f in files:
        try:
            d = json.loads(f.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(d, dict):
            continue
        if "classes" in d and "nodes" in d and "attributeChoices" in d:
            tree = d
        elif "nodes" in d and "ascendancies" in d and isinstance(d["nodes"], dict):
            names = d
        elif set(d) == {"stats"}:
            sample = json.dumps(d["stats"], ensure_ascii=False)[:4000]
            (stats_ja if has_japanese(sample) else stats_en).update(d["stats"])
    if tree is None:
        raise InputError("ツリーのデータ（classes と nodes と attributeChoices があるファイル）が見つかりません")
    return tree, names or {}, stats_ja, stats_en


# ---------- 効果文 ----------

def tidy(text):
    """[Attack|アタック] → アタック、[Strength] → Strength"""
    return re.sub(r"\[([^\]|]+)\|([^\]]+)\]", r"\2", re.sub(r"\[([^\]|]+)\]", r"\1", text)).strip()


def matches(rule, v):
    if rule == "#":
        return True
    if rule.startswith("!"):
        return v != float(rule[1:])
    if "|" in rule:
        lo, hi = rule.split("|")
        return (lo == "#" or v >= float(lo)) and (hi == "#" or v <= float(hi))
    return v == float(rule)


def number(v):
    return f"{v:g}" if isinstance(v, (int, float)) and abs(v - round(v)) > 1e-9 else str(int(round(v)))


class Text:
    def __init__(self, stats_ja, stats_en):
        self.ja, self.en = stats_ja, stats_en

    def lines(self, stats):
        """{効果ID: 値} を効果文の行にする。複数の効果IDで1行になるものはまとめる。"""
        values, used, out = dict(stats), set(), []
        for sid in stats:
            if sid in used or sid == ATTR_TEXT:
                continue
            templates = self.ja.get(sid) or self.en.get(sid)
            line = None
            for t in templates or []:
                ids = t.get("s") or [sid]
                vals = [values.get(i, 0) for i in ids]
                rules = (t.get("r") or " ".join("#" for _ in ids)).split(" ")
                if len(rules) != len(vals) or not all(matches(r, v) for r, v in zip(rules, vals)):
                    continue
                vals = [float(v) for v in vals]
                for e in (t.get("e") or "").split(","):
                    parts = e.split()
                    if len(parts) < 2 or not parts[1].isdigit():
                        continue
                    k = int(parts[1]) - 1
                    if not 0 <= k < len(vals):
                        continue
                    kind = parts[0]
                    if kind == "negate":
                        vals[k] = -vals[k]
                    elif kind.startswith("per_minute_to_per_second"):
                        vals[k] = round(vals[k] / 60, 2)
                    elif kind.startswith("milliseconds_to_seconds"):
                        vals[k] = round(vals[k] / 1000, 2)
                    elif kind.startswith("divide_by_ten"):
                        vals[k] = round(vals[k] / 10, 1)
                    elif kind == "divide_by_one_hundred":
                        vals[k] = vals[k] / 100
                    elif kind == "add_one":
                        vals[k] += 1

                order = iter(range(len(vals) + 9))

                def fill(m):  # {0} {1:+d} のほか、番号なしの {} {:+d} は前から順に使う
                    i, fmt = (int(m.group(1)) if m.group(1) else next(order)), m.group(2) or ""
                    v = vals[i] if i < len(vals) else 0
                    return ("+" if "+" in fmt and v >= 0 else "") + number(v)
                line = tidy(re.sub(r"\{(\d*)(?::([^}]*))?\}", fill, t["t"])).replace("\n", " ")
                used.update(ids)
                break
            if line is None:
                line = f"{sid} {number(stats[sid])}（効果文なし）"
                used.add(sid)
            out.append(line)
        return out


# ---------- ツリー ----------

class Tree:
    def __init__(self, data, names, cls):
        classes = data["classes"].values() if isinstance(data["classes"], dict) else data["classes"]
        base_of, starts = {}, {}
        for c in classes:
            starts[c["name"]] = str(c["startingNode"])
            base_of[c["name"]] = c["name"]
            for a in c.get("ascendancies", []):
                base_of[a["name"] if isinstance(a, dict) else a] = c["name"]
        if cls not in base_of:
            raise InputError(f"class「{cls}」がツリーにありません。使えるもの: {', '.join(base_of)}")
        self.base, self.asc = base_of[cls], (cls if base_of[cls] != cls else None)
        self.start = starts[self.base]
        self.all = data["nodes"]
        self.attr = {a["id"]: a for a in data["attributeChoices"].values()}
        self.names = names.get("nodes", {})
        self.ja_asc = names.get("ascendancies", {})
        self.ja_class = names.get("classes", {})
        self.ja_skill = names.get("grantedSkills", {})
        self.main = {
            i for i, n in self.all.items()
            if not n.get("ascendancyName") and not n.get("ascendancyUnlock")
            and (i == self.start or i not in starts.values())}
        self.adj = defaultdict(set)
        for i, n in self.all.items():
            for o in n.get("out", []):
                o = str(o)
                if o in self.all:
                    self.adj[i].add(o)
                    self.adj[o].add(i)

    def view(self, i, choice=None):
        n = self.all[i]
        n = {**n, **(n.get("overrides") or {}).get(self.base, {})}
        if choice in self.attr:
            a = self.attr[choice]
            n = {**n, "name": a["name"], "stats": a["stats"], "attr_choice": True}
        elif choice:
            for v in n.get("variants") or []:
                if v.get("id") == choice:
                    n = {**n, **v}
        return n

    def ja(self, name):
        j = self.names.get(name)
        return tidy(f"{j}（{name}）" if j and j != name else name)

    def kind(self, n):
        if n.get("isKeystone"):
            return "keystone"
        if n.get("isJewelSocket"):
            return "jewel"
        if n.get("isNotable"):
            return "notable"
        return "small"

    def reach(self, sources, allowed, depth):
        """取得済みから何点で届くか。キーストーンと他クラスの開始地点は通り抜けない。"""
        sources = sorted(sources, key=int)  # 同じ点数の道が複数あっても、毎回同じ道を出す
        dist, prev, queue = {i: 0 for i in sources}, {}, deque(sources)
        while queue:
            i = queue.popleft()
            if dist[i] >= depth:
                continue
            if dist[i] > 0 and self.all[i].get("isKeystone"):
                continue
            for j in sorted(self.adj[i], key=int):
                if j in allowed and j not in dist:
                    dist[j], prev[j] = dist[i] + 1, i
                    queue.append(j)
        return dist, prev

    def connected(self, chosen, start):
        seen, queue = {start}, deque([start])
        while queue:
            for j in self.adj[queue.popleft()]:
                if j in chosen and j not in seen:
                    seen.add(j)
                    queue.append(j)
        return seen


# ---------- 入力 ----------

POB_ATTR = {"str": "Strength", "dex": "Dexterity", "int": "Intelligence"}


def pob_xml(text):
    """PoB2 のビルドコード（または保存した .xml の中身）を XML にする。"""
    text = text.strip()
    if text.startswith("<"):
        return text
    import base64
    import zlib
    code = re.sub(r"\s+", "", text).rstrip("/").split("/")[-1]  # pobb.in などの URL なら最後の部分
    try:
        raw = base64.b64decode(code.replace("-", "+").replace("_", "/") + "=" * (-len(code) % 4))
        return zlib.decompress(raw).decode("utf-8")
    except (ValueError, zlib.error) as e:
        raise InputError("PoB コードとして読めません。途中で欠けたか、1文字でも変わると読めなくなります。"
                         f"poe.ninja のページで取り直すか、コピーし直してください（{e.__class__.__name__}）")


def load_pob(text, tree_data):
    """PoB2 のビルドを、poe.ninja の形と同じ中身にする。"""
    import xml.etree.ElementTree as ET
    try:
        root = ET.fromstring(pob_xml(text))
    except ET.ParseError as e:
        raise InputError(f"PoB2 のビルドの中身（XML）が読めません: {e}")
    build, tree_el = root.find("Build"), root.find("Tree")
    specs = tree_el.findall("Spec") if tree_el is not None else []
    if build is None or not specs:
        raise InputError("PoB2 のビルドに、キャラかパッシブツリーが入っていません")
    try:
        spec = specs[int(tree_el.get("activeSpec", "1")) - 1]
    except (ValueError, IndexError):
        spec = specs[0]
    asc = build.get("ascendClassName") or ""
    cls = asc if asc and asc != "None" else build.get("className")
    if not cls:
        raise InputError("PoB2 のビルドにクラスが入っていません")
    nodes = [i for i in re.findall(r"\d+", spec.get("nodes", ""))]
    sets, extra = {n: [] for n in ("1", "2")}, []
    for el in spec:
        m = re.fullmatch(r"WeaponSet(\d)", el.tag)
        if m and m.group(1) in sets:
            sets[m.group(1)] += re.findall(r"\d+", el.get("nodes", ""))
        elif m:
            extra += re.findall(r"\d+", el.get("nodes", ""))
    if extra:  # 3つ目以降の武器セット（万芸の達人など）は、本体に混ぜず一覧から外す
        print(f"注意: 3つ目以降の武器セットのノード（{', '.join(extra)}）は、この一覧に入れていません")
    in_set = set(sets["1"]) | set(sets["2"]) | set(extra)
    # 能力値ノードの選択と、選択式ノード（アセンダンシーなど）の選択
    attrs = tree_data.get("attributeChoices", {}).values()
    def attr_id(name):
        found = [a["id"] for a in attrs if a.get("name") == name]
        generic = [i for i in found if i.startswith("generic_attribute_")]
        return (generic or found or [None])[0]
    skill_to_variant = {}
    for i, n in tree_data.get("nodes", {}).items():
        for v in n.get("variants") or []:
            if v.get("skill") is not None:
                skill_to_variant[(i, str(v["skill"]))] = v["id"]
    choices, unknown = {}, []
    for ov in spec.iter("Overrides"):
        for el in ov:
            if el.tag == "AttributeOverride":
                for key, name in POB_ATTR.items():
                    for i in re.findall(r"\d+", el.get(key + "Nodes", "")):
                        choices[i] = attr_id(name)
                for other in el.findall("other"):
                    choices[other.get("id")] = attr_id(other.get("dn"))
            elif el.tag == "VariantOverride":
                i, eff = el.get("nodeId"), el.get("effectId")
                choices[i] = skill_to_variant.get((i, eff))
    for i, v in list(choices.items()):
        if v is None:
            unknown.append(i)
            del choices[i]
    if unknown:
        print(f"注意: PoB2 の選択のうち、ツリーのデータで見つからないもの（ノード {', '.join(unknown)}）は選択なしで出します")
    return {
        "class": cls, "level": int(build.get("level")) if (build.get("level") or "").isdigit() else None,
        "updatedUtc": None, "source": "PoB2",
        "passiveSelection": [int(i) for i in nodes if i not in in_set],
        "passiveSelectionSet1": [int(i) for i in sets["1"]],
        "passiveSelectionSet2": [int(i) for i in sets["2"]],
        "passiveSkillOverrides": choices,
    }


def load_character(path, tree_data=None):
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    if text.startswith('"'):  # ブラウザの道具が返した文字列を、引用符ごと保存したもの
        try:
            text = json.loads(text).strip()
        except json.JSONDecodeError as e:
            raise InputError(f"{path} の中身が途中で欠けているか、変わっています。ページで取り直してください（{e}）")
    if text.startswith("{"):
        raw = json.loads(text)
        if "pathOfBuildingExport" in raw:  # poe.ninja のページで取った PoB コード（更新日時つき）
            if tree_data is None:
                raise InputError(f"{path} の PoB コードを読むには、ツリーのデータが要ります")
            pob = load_pob(raw["pathOfBuildingExport"], tree_data)
            pob.update(updatedUtc=raw.get("updatedUtc"), source="poe.ninja（PoB コード）")
            raw = pob
    else:
        if tree_data is None:
            raise InputError(f"{path} は JSON ではありません")
        raw = load_pob(text, tree_data)
    if "class" not in raw:
        raise InputError("class を書いてください（アセンダンシー名でも基本クラス名でもよい）")
    ids = lambda k: [str(i) for i in raw.get(k) or []]
    main = ids("passiveSelection") or ids("passives")
    if not main:
        raise InputError("passiveSelection（poe.ninja の形）か passives（tree_build.json の形）を書いてください")
    ch = {
        "class": raw["class"], "level": raw.get("level"), "updated": raw.get("updatedUtc"),
        "main": main, "set1": ids("passiveSelectionSet1"), "set2": ids("passiveSelectionSet2"),
        "choices": {str(k): v for k, v in (raw.get("passiveSkillOverrides") or {}).items()},
        "counts": raw.get("passiveCounts"), "source": raw.get("source") or "poe.ninja", "raw": raw,
    }
    check = raw.get("check")
    if check:  # ページで作った検査用の数値と合うか。合わなければ保存の途中で中身が変わっている
        every = ch["main"] + ch["set1"] + ch["set2"]
        now = {"count": len(every), "sum": sum(int(i) for i in every),
               "overrides": len(ch["choices"]), "overrideSum": sum(int(k) for k in ch["choices"])}
        wrong = [k for k in now if k in check and check[k] != now[k]]
        if wrong:
            raise InputError(f"{path} の中身が、ページで作ったときと合いません（{', '.join(wrong)}）。"
                             "書き写さずに、ページで作った文字列をそのまま保存し直してください")
    return ch


# ---------- 前回との差 ----------

def snapshot_key(ch):
    return (sorted(ch["main"], key=int), sorted(ch["set1"], key=int), sorted(ch["set2"], key=int),
            sorted(ch["choices"].items()))


def history(path, ch, folder):
    """今と違う一番新しい記録を前回として返す。一番新しい記録と今が違えば、今回を保存する。"""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    prev, latest_same = None, None
    for f in sorted(folder.glob("*.json"), reverse=True):
        try:
            old = load_character(f)
        except (InputError, OSError, json.JSONDecodeError, KeyError):
            continue
        if snapshot_key(old) != snapshot_key(ch):
            prev = (f.name, old)
            break
        if latest_same is None:
            latest_same = f.name
    if latest_same is None:
        import datetime
        stamp = re.sub(r"[^0-9]", "", ch["updated"] or "")[:14] or datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        name = f"{stamp}_lv{ch['level'] or 0}.json"
        if not (folder / name).exists():  # PoB2 のコードも JSON にして残す（次回から読み比べられるように）
            (folder / name).write_text(json.dumps(ch["raw"], ensure_ascii=False), encoding="utf-8")
    return prev


def show_diff(tree, text, ch, prev):
    print("# 前回からの変化")
    if prev is None:
        print("今と違う記録がまだありません（今回の分は記録してある）。次に変わったとき、変わった所だけを出します")
        return
    name, old = prev
    print(f"前回: {name}" + (f"（レベル {old['level']} → {ch['level']}）" if old["level"] != ch["level"] else ""))
    changed = False
    for key, label in (("main", "本体"), ("set1", "武器セットI"), ("set2", "武器セットII")):
        now, before = set(ch[key]), set(old[key])
        for sign, ids in (("＋取った", now - before), ("－外した", before - now)):
            for i in sorted(ids, key=int):
                changed = True
                if i not in tree.all:
                    print(f"{sign}（{label}）: [{i}]（ツリーのデータに無いID）")
                    continue
                choice = (ch if sign.startswith("＋") else old)["choices"].get(i)
                n = tree.view(i, choice)
                kind = "アセンダンシー" if n.get("ascendancyName") else \
                    {"keystone": "キーストーン", "notable": "ノータブル", "jewel": "ジュエルソケット", "small": "小ノード"}[tree.kind(n)]
                print(f"{sign}（{label}・{kind}）" + node_line(tree, text, i, n)[1:])
    for i in sorted(set(ch["choices"]) & set(old["choices"]), key=int):
        if ch["choices"][i] != old["choices"][i] and i in tree.all:
            changed = True
            a, b = tree.view(i, old["choices"][i])["name"], tree.view(i, ch["choices"][i])["name"]
            print(f"＊選び直し: [{i}] {tree.ja(a)} → {tree.ja(b)}")
    if not changed:
        print("変化なし")


# ---------- 出力 ----------

def node_line(tree, text, i, n, tag=""):
    body = "／".join(text.lines({s["id"]: s.get("v", 0) for s in n.get("stats", [])}))
    skill = n.get("grantedSkillName")
    if skill:
        body = f"スキル「{tree.ja_skill.get(skill, skill)}」を得る" + (f"／{body}" if body else "")
    return f"- {tree.ja(n['name'])}[{i}]{tag}: {body or '（効果なし）'}"


def summarize(tree, text, ids, choices):
    """小ノードを名前ごとに数え、効果を合計する。"""
    groups = defaultdict(lambda: [0, defaultdict(float)])
    for i in ids:
        n = tree.view(i, choices.get(i))
        g = groups[n["name"]]
        g[0] += 1
        for s in n.get("stats", []):
            g[1][s["id"]] += s.get("v", 0)
    out = []
    for name, (count, stats) in sorted(groups.items(), key=lambda x: (-x[1][0], x[0])):
        out.append(f"- {tree.ja(name)} ×{count}: {'／'.join(text.lines(stats)) or '（効果なし）'}")
    return out


def show_current(tree, text, ch):
    sets = {"main": set(ch["main"]), "set1": set(ch["set1"]), "set2": set(ch["set2"])}
    every = sets["main"] | sets["set1"] | sets["set2"]
    unknown = sorted(every - set(tree.all), key=int)
    asc = sorted((i for i in every & set(tree.all) if tree.all[i].get("ascendancyName")), key=int)
    tree_ids = (every & tree.main) - {tree.start}
    linked = tree.connected(tree_ids, tree.start)
    loose = sorted(tree_ids - linked, key=int)
    tag = {i: "（武器セットI）" for i in sets["set1"]}
    tag.update({i: "（武器セットII）" for i in sets["set2"]})

    print("# 今のパッシブツリー")
    cls = tree.ja_asc.get(tree.asc, tree.asc) if tree.asc else tree.ja_class.get(tree.base, tree.base)
    print(f"クラス: {cls}" + (f"（{tree.ja_class.get(tree.base, tree.base)}）" if tree.asc else "")
          + (f" / レベル {ch['level']}" if ch["level"] else "") + f" / 取得元 {ch['source']}")
    n_main = len((sets["main"] & tree.main) - {tree.start})
    print(f"点数: 本体 {n_main} / 武器セットI {len(sets['set1'])} / 武器セットII {len(sets['set2'])}"
          f" / アセンダンシー {sum(1 for i in asc if not tree.all[i].get('isAscendancyStart'))}")
    if ch["counts"]:
        print(f"poe.ninja の集計: {json.dumps(ch['counts'], ensure_ascii=False)}")
    if unknown:
        print(f"ツリーのデータに無いID {len(unknown)}個（リーグ専用の仕組みやデータの版違いの可能性。推測で埋めない）: {', '.join(unknown)}")
    if loose:
        print(f"開始地点につながっていない取得済み（塗油などの可能性）: {', '.join(loose)}")

    picked = {k: [] for k in ("keystone", "notable", "jewel", "small")}
    for i in sorted(tree_ids, key=int):
        n = tree.view(i, ch["choices"].get(i))
        picked[tree.kind(n)].append((i, n))
    for kind, title in (("keystone", "キーストーン"), ("notable", "ノータブル"), ("jewel", "ジュエルソケット")):
        print(f"\n## {title}（{len(picked[kind])}）" + ("　※入れたジュエルの効果はここに出ない。装備欄で見る" if kind == "jewel" else ""))
        for i, n in sorted(picked[kind], key=lambda x: (tag.get(x[0], ""), x[1]["name"])):
            print(node_line(tree, text, i, n, tag.get(i, "")))
        if not picked[kind]:
            print("- なし")

    print(f"\n## アセンダンシー（{sum(1 for i in asc if not tree.all[i].get('isAscendancyStart'))}）")
    for i in asc:
        n = tree.view(i, ch["choices"].get(i))
        if not n.get("isAscendancyStart"):
            print(node_line(tree, text, i, n))

    attrs = defaultdict(int)
    smalls = []
    for i, n in picked["small"]:
        if ATTR_TEXT in {s["id"] for s in tree.all[i].get("stats", [])}:
            attrs[tree.ja(n["name"]) if n.get("attr_choice") else "未選択"] += 1
        else:
            smalls.append(i)
    print(f"\n## 能力値ノード（{sum(attrs.values())}）: " + (" / ".join(f"{k} ×{v}" for k, v in attrs.items()) or "なし"))
    for label, ids in (("小ノード（本体）", [i for i in smalls if i not in tag]),
                       ("小ノード（武器セットI）", [i for i in smalls if tag.get(i) == "（武器セットI）"]),
                       ("小ノード（武器セットII）", [i for i in smalls if tag.get(i) == "（武器セットII）"])):
        if ids:
            print(f"\n## {label}（{len(ids)}）")
            print("\n".join(summarize(tree, text, ids, ch["choices"])))

    total = defaultdict(float)
    for i in (sets["main"] & tree.main) | set(asc):
        for s in tree.view(i, ch["choices"].get(i)).get("stats", []):
            total[s["id"]] += s.get("v", 0)
    print("\n## 効果の合計（本体とアセンダンシー。武器セットの分は入れない）")
    for line in sorted(text.lines(total)):
        print(f"- {line}")


def show_near(tree, text, ch, depth, find, limit):
    every = set(ch["main"]) | set(ch["set1"]) | set(ch["set2"])
    owned = (every & tree.main) | {tree.start}
    linked = tree.connected(owned - {tree.start}, tree.start)
    dist, prev = tree.reach(linked, tree.main, depth)
    rows = []
    for i, d in dist.items():
        if d == 0:
            continue
        n = tree.view(i)
        kind = tree.kind(n)
        if kind == "small":
            continue
        route, k = [], i
        while k in prev:
            route.append(k)
            k = prev[k]
        route.reverse()
        rows.append((d, kind, i, n, route, k))
    if find:
        words = [w.lower() for w in find.split()]

        def hit(row):
            _, _, i, n, _, _ = row
            hay = " ".join([n["name"], tree.ja(n["name"]), *(s["id"] for s in n.get("stats", [])),
                            *text.lines({s["id"]: s.get("v", 0) for s in n.get("stats", [])})]).lower()
            return all(w in hay for w in words)
        rows = [r for r in rows if hit(r)]
    rows.sort(key=lambda r: (r[0], {"keystone": 0, "notable": 1, "jewel": 2}[r[1]], r[3]["name"]))
    label = {"keystone": "キーストーン", "notable": "ノータブル", "jewel": "ジュエルソケット"}
    print(f"\n# あと{depth}点以内で取れるノード（{len(rows)}件" + (f"、「{find}」で絞り込み" if find else "") + "）")
    print("点数は、取得済みの所から最短で数えた一例。道の途中の小ノードの効果も、その点数で一緒に取れる")
    for d, kind, i, n, route, origin in rows[:limit]:
        print(f"\n### {d}点: {label[kind]} " + node_line(tree, text, i, n)[2:])
        if len(route) > 1:
            on_way = defaultdict(float)
            for j in route[:-1]:
                for s in tree.view(j).get("stats", []):
                    on_way[s["id"]] += s.get("v", 0)
            attr = sum(1 for j in route[:-1] if ATTR_TEXT in {s["id"] for s in tree.all[j].get("stats", [])})
            extra = text.lines(on_way) + ([f"能力値ノード ×{attr}"] if attr else [])
            print(f"  途中で一緒に取れる: {'／'.join(extra) or 'なし'}")
        print(f"  道順: {tree.ja(tree.view(origin, ch['choices'].get(origin))['name'])}[{origin}] の隣から → "
              + " → ".join(f"{tree.ja(tree.view(j)['name'])}[{j}]" for j in route))
    if len(rows) > limit:
        print(f"\n…ほか {len(rows) - limit} 件（--limit を増やすか --find で絞る）")

    if tree.asc:
        asc_nodes = {i for i, n in tree.all.items() if n.get("ascendancyName") == tree.asc}
        mine = every & asc_nodes
        start = next((i for i in asc_nodes if tree.all[i].get("isAscendancyStart")), None)
        if start:
            d2, _ = tree.reach(mine | {start}, asc_nodes, 8)
            todo = sorted(((d, i) for i, d in d2.items() if d > 0 and tree.all[i].get("isNotable")),
                          key=lambda x: (x[0], x[1]))
            print(f"\n# 取っていないアセンダンシーのノータブル（{len(todo)}件、点数は1回2点で入る通常の点とは別枠）")
            for d, i in todo:
                print(f"- {d}点: " + node_line(tree, text, i, tree.view(i))[2:])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("character", help="キャラのパッシブ（PoB2 のビルドコードか .xml、poe.ninja の形、tree_build.json の形）")
    ap.add_argument("--data", nargs="+", required=True, help="poe.ninja から保存したデータのフォルダかファイル")
    ap.add_argument("--near", type=int, default=6, help="候補を探す点数（既定 6）")
    ap.add_argument("--find", help="候補をこの言葉で絞る。日本語名・英語名・効果文・効果IDのどれかに含むもの（空白区切りで AND）")
    ap.add_argument("--limit", type=int, default=60, help="候補を出す最大件数（既定 60）")
    ap.add_argument("--only", choices=["now", "near", "diff"], help="1つだけ出す（diff は前回からの変化だけ。--history が要る）")
    ap.add_argument("--history", help="記録を貯めるフォルダ。前回からの変化を先頭に出し、変わっていれば今回を保存する")
    args = ap.parse_args()
    if args.only == "diff" and not args.history:
        ap.error("--only diff には --history が要ります")
    try:
        tree_data, names, ja, en = load_data(args.data)
        ch = load_character(args.character, tree_data)
        tree = Tree(tree_data, names, ch["class"])
        prev = history(args.character, ch, args.history) if args.history else None
    except (InputError, OSError, json.JSONDecodeError, KeyError) as e:
        print(f"入力エラー: {e}", file=sys.stderr)
        return 1
    if not names:
        print("注意: 日本語名のデータが無いので、ノード名は英語で出します（guides/passive_respec.md）")
    if not ja:
        print("注意: 日本語の効果文のデータが無いので、英語か効果IDで出します")
    text = Text(ja, en)
    if args.history and args.only in (None, "diff"):
        show_diff(tree, text, ch, prev)
        print()
    if args.only == "diff":
        return 0
    if args.only != "near":
        show_current(tree, text, ch)
    if args.only != "now":
        show_near(tree, text, ch, args.near, args.find, args.limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
