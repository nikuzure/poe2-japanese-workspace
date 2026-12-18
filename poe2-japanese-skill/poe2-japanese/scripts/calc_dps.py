#!/usr/bin/env python3
"""実効DPSを guides/build_calc.md の式で計算して比べる（ヒット・出血・失血・発火・毒）。

ヒットの書き方は2通り。
- シート型: hit_dps（シートのヒットDPS）を書く。出血・失血だけを足す。敵の軽減は計算しない
- 敵あり型: hits（タイプ別の1ヒット）と attack_rate を書く。敵の耐性・アーマー・感電なども計算する

例: python scripts/calc_dps.py --sample > build.json
    python scripts/calc_dps.py --sample-enemy > build.json
    python scripts/calc_dps.py build.json
"""
import argparse
import json
import math
import sys
from pathlib import Path

# PoE2 1.0.0、対モンスター（mechanics/ailments.md）
BLEED_BASE = 0.30   # 物理ヒットの30%/秒
IGNITE_BASE = 0.20  # 火ヒットの20%/秒
POISON_BASE = 0.20  # 物理＋混沌ヒットの20%/秒
POISON_SECONDS = 4
FLAMMABILITY_SECONDS = 8
TYPES = {"phys": "物理", "fire": "火", "cold": "冷気", "lightning": "雷", "chaos": "混沌"}

# 名前: (既定値, 最小, 最大, 説明)。% は 40 のように書く
FIELDS = {
    "hit_dps": (None, 0, None, "【シート型】シートのヒットDPS"),
    "phys_share": (None, 0, 100, "【シート型】ヒットのうち物理の割合%"),
    "attack_rate": (None, 0, None, "1秒あたりのヒット回数（敵あり型では必須）"),
    "phys_hit_avg": (None, 0, None, "【シート型】出血の元になる物理ヒット平均（軽減前・クリ込み）。省略時は hit_dps ÷ attack_rate × phys_share で近似"),
    "skill_bleed_more": (0, -100, None, "スキル固有の出血倍率%（+400% なら 400）"),
    "bleed_magnitude_inc": (0, -100, None, "出血威力 increased の合計%"),
    "bleed_speed_inc": (0, -100, None, "出血速度 increased の合計%"),
    "double_share": (0, 0, 100, "敵が移動中、または出血が悪化している時間の割合%"),
    "bleed_uptime": (100, 0, 100, "敵が出血している時間の割合%。敵あり型では書いたときだけ出血を計算する"),
    "blood_loss_from_hit": (0, 0, 100, "物理ヒットが失血として溜まる割合%"),
    "blood_loss_consume": (0, 0, None, "失血の消費で与える追加ライフ損失%"),
    "consume_dps_cap": (None, 0, None, "失血消費DPSの上限（例: 敵の最大ライフ×10%/秒）。enemy_life を書いたときは書かなくてよい"),
    "enemy_life": (None, 1, None, "敵の最大ライフ。書くと倒すまでを追って計算する（失血は欠けたライフを超えて溜まらない）"),
    "consume_interval": (None, 0.1, None, "失血を消費する間隔（秒。クールダウンや使う頻度）。enemy_life と失血消費を書くときは必須"),
    "consume_cap_pct": (10, 0, None, "失血消費のライフ損失の上限（敵の最大ライフの%/秒。レンディングダッシュは10）"),
    "other_dps": (0, 0, None, "ヘラルド爆発など、別に見積もったDPS"),
}
# 敵あり型だけで使う項目
ENEMY_FIELDS = {
    "crit_chance": (0, 0, 100, "クリティカル率%。hits を非クリティカルの平均で書いたときだけ使う"),
    "crit_bonus": (100, 0, None, "クリティカルダメージボーナス%（基礎100）"),
    "hit_chance": (100, 0, 100, "命中率%"),
    "ignite_uptime": (None, 0, 100, "敵が発火している時間の割合%。書いたときだけ発火を計算する"),
    "ignite_magnitude_inc": (0, -100, None, "発火の強度 increased の合計%"),
    "ignite_speed_inc": (0, -100, None, "発火速度 increased の合計%"),
    "ignite_aggravated": (0, 0, 100, "発火が悪化している時間の割合%"),
    "poison_chance": (None, 0, 100, "毒の付与確率%。書いたときだけ毒を計算する"),
    "poison_limit": (1, 1, None, "同時に効く毒の上限数（既定1）"),
    "poison_magnitude_inc": (0, -100, None, "毒の強度 increased の合計%"),
    "poison_speed_inc": (0, -99, None, "毒速度 increased の合計%"),
    "poison_duration_inc": (0, -99, None, "毒の持続 increased の合計%"),
}
GROUPS = {
    "hits": ({t: (0, 0, None, "") for t in TYPES},
             "タイプ別の1ヒットの平均ダメージ（軽減前）。phys / fire / cold / lightning / chaos"),
    "penetration": ({t: (0, 0, 100, "") for t in TYPES if t != "phys"},
                    "貫通%。fire / cold / lightning / chaos。ヒットだけに効く"),
    "enemy": ({"armour": (0, 0, None, "アーマー"),
               **{f"{t}_res": (0, -200, 90, f"{n}耐性%（曝露・呪いを引いた後の値）") for t, n in TYPES.items() if t != "phys"},
               "damage_taken_inc": (0, -100, None, "受けるダメージ increased の合計%（感電=20など）"),
               "phys_hit_taken_inc": (0, -100, None, "受ける物理ヒット increased の合計%（完全アーマー破壊=25など）"),
               "phys_taken_inc": (0, -100, None, "受ける物理ダメージ increased の合計%。ヒットと出血の両方に効く（Open Wound など）"),
               "dot_taken_inc": (0, -100, None, "受ける継続ダメージ increased の合計%（衰弱=1つ5など）"),
               "ailment_threshold": (None, 1, None, "元素系状態異常閾値。書くと可燃性の目安を出す")},
              "敵の値。書かない項目は0"),
}
LISTS = {
    "hit_more": "ヒットの more/less%。1つずつ書く（例: [30, -25]）",
    "bleed_more": "出血の more/less%。1つずつ書く（例: [75]）",
}
ENEMY_LISTS = {
    "ignite_more": "発火の more/less%。1つずつ書く",
    "poison_more": "毒の more/less%。1つずつ書く",
}
SAMPLE = {
    "注意": "数値は架空の例。自分のキャラの値に書き換える",
    "builds": [
        {"name": "現在", "hit_dps": 1000, "phys_share": 100, "attack_rate": 2, "skill_bleed_more": 100,
         "bleed_magnitude_inc": 50, "double_share": 50, "blood_loss_from_hit": 20, "blood_loss_consume": 35},
        {"name": "重出血 I を追加", "base": "現在", "hit_more": [-25], "bleed_more": [75]},
    ],
}
SAMPLE_ENEMY = {
    "注意": "数値は架空の例。自分のキャラと相手の値に書き換える",
    "builds": [
        {"name": "現在", "hits": {"phys": 500, "fire": 1000}, "attack_rate": 2,
         "penetration": {"fire": 10}, "enemy": {"armour": 5000, "fire_res": 50},
         "ignite_uptime": 100, "ignite_magnitude_inc": 50},
        {"name": "敵が感電", "base": "現在", "enemy": {"damage_taken_inc": 20}},
    ],
}


class InputError(Exception):
    pass


def number(name, key, value, low, high):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise InputError(f"{name}: {key} は数字で書いてください")
    if low is not None and value < low or high is not None and value > high:
        raise InputError(f"{name}: {key} は {low}{'以上' if high is None else f'〜{high}'} にしてください（今は {value}）")
    return value


def resolve(builds):
    """base で指定した構成を引き継ぎ、書いてある項目だけ上書きする。"""
    if not isinstance(builds, list) or not builds:
        raise InputError("builds に構成を1つ以上書いてください")
    done = {}
    for raw in builds:
        if not isinstance(raw, dict) or not isinstance(raw.get("name"), str) or not raw["name"].strip():
            raise InputError("どの構成にも name（文字）が必要です")
        name = raw["name"]
        if name in done:
            raise InputError(f"name が重複しています: {name}")
        unknown = set(raw) - set(FIELDS) - set(LISTS) - set(ENEMY_FIELDS) - set(ENEMY_LISTS) - set(GROUPS) - {"name", "base", "hit_more_affects_bleed", "note"}
        if unknown:
            raise InputError(f"{name}: 知らない項目です: {', '.join(sorted(unknown))}")
        base = raw.get("base")
        if base is not None and base not in done:
            raise InputError(f"{name}: base「{base}」が、これより前にありません")
        merged = {**(done[base] if base else {}), **{k: v for k, v in raw.items() if k != "base"}}
        for key in GROUPS:
            if key in raw:
                if not isinstance(raw[key], dict):
                    raise InputError(f"{name}: {key} は {{\"名前\": 数字}} の形で書いてください")
                merged[key] = {**(done[base].get(key, {}) if base else {}), **raw[key]}
        done[name] = merged
    return list(done.values())


def read_fields(name, source, fields, prefix=""):
    out = {}
    for key, (default, low, high, _) in fields.items():
        value = default if source.get(key) is None else source[key]
        out[key] = None if value is None else number(name, prefix + key, value, low, high)
    return out


def read_lists(name, build, lists):
    mult = {}
    for key in lists:
        values = build.get(key, [])
        if not isinstance(values, list):
            raise InputError(f"{name}: {key} は [30, -25] の形で書いてください")
        mult[key] = math.prod(1 + number(name, key, x, -100, None) / 100 for x in values)
    return mult


def bleed_dps(phys_avg, v, more, uptime):
    return (phys_avg * BLEED_BASE * (1 + v["skill_bleed_more"] / 100)
            * (1 + v["bleed_magnitude_inc"] / 100) * (1 + v["bleed_speed_inc"] / 100)
            * more * (1 + v["double_share"] / 100) * uptime / 100)


FIGHT_STEP = 0.02     # 秒
FIGHT_LIMIT = 600     # 秒。これより長い戦いは打ち切る


def fight(name, v, steady_dps, pool_rate, notes):
    """敵の最大ライフから倒すまでを追う。失血消費の平均DPSと討伐秒数を返す。

    失血は欠けたライフを超えて溜まらない。消費は consume_interval ごとに全部消費し、
    消費量 × blood_loss_consume% をライフ損失として、上限（最大ライフの consume_cap_pct%/秒）の速さで与える。
    """
    life = v["enemy_life"]
    consuming = pool_rate > 0 and v["blood_loss_consume"] > 0
    if consuming and v["consume_interval"] is None:
        raise InputError(f"{name}: enemy_life と失血消費を書くときは consume_interval（消費する間隔の秒数）も書いてください")
    cap = life * v["consume_cap_pct"] / 100
    if v["consume_dps_cap"] is not None:
        cap = min(cap, v["consume_dps_cap"])
    if consuming and cap <= 0:
        consuming = False
    hp, pool, pending, lost, t, step = life, 0.0, 0.0, 0.0, 0.0, 0
    next_consume = v["consume_interval"] or 0
    while hp > 0 and t < FIGHT_LIMIT:
        if not consuming:
            t = min(FIGHT_LIMIT, life / steady_dps) if steady_dps else FIGHT_LIMIT
            hp = life - steady_dps * t
            break
        step += 1
        t = step * FIGHT_STEP
        hp -= steady_dps * FIGHT_STEP
        pool = min(pool + pool_rate * FIGHT_STEP, max(0.0, life - hp))
        if t >= next_consume - 1e-9:
            pending += pool * v["blood_loss_consume"] / 100
            pool = 0.0
            next_consume += v["consume_interval"]
        loss = min(pending, cap * FIGHT_STEP, max(0.0, hp))
        pending -= loss
        hp -= loss
        lost += loss
    if hp > 1e-6:
        notes.append(f"{FIGHT_LIMIT}秒で倒しきれない（残りライフ {hp / life * 100:.1f}%）。平均は{FIGHT_LIMIT}秒までの値")
    return (lost / t if t else 0.0), t


def consume_dps(name, bleed, phys_dps, v, notes, steady_dps):
    """失血消費DPSと討伐秒数（enemy_life が無ければ None）を返す。"""
    pool_rate = bleed + phys_dps * v["blood_loss_from_hit"] / 100
    if v["enemy_life"] is not None:
        consume, seconds = fight(name, v, steady_dps, pool_rate, notes)
        if consume:
            unlimited = pool_rate * v["blood_loss_consume"] / 100
            notes.append(f"失血消費は倒すまでの平均（溜まり始めは欠けたライフが少ない。上限を考えない見積もりは {unlimited:,.1f}）")
        return consume, seconds
    consume = pool_rate * v["blood_loss_consume"] / 100
    if v["consume_dps_cap"] is not None and consume > v["consume_dps_cap"]:
        consume = v["consume_dps_cap"]
        notes.append("失血消費は上限で頭打ち")
    elif consume and v["consume_dps_cap"] is None:
        notes.append("失血消費は上限なしの推定（実際はこれ以下。enemy_life を書くと欠けたライフの上限も入る）")
    return consume, None


def calculate(build):
    name = build["name"]
    v = read_fields(name, build, FIELDS)
    mult = read_lists(name, build, LISTS)
    affects = build.get("hit_more_affects_bleed", True)
    if not isinstance(affects, bool):
        raise InputError(f"{name}: hit_more_affects_bleed は true か false にしてください")
    if v["consume_dps_cap"] == 0:
        raise InputError(f"{name}: consume_dps_cap に0は書けません。上限が分からないときは項目ごと消してください")
    if "hits" in build:
        return calculate_enemy(name, build, v, mult, affects)
    extra = sorted(k for k in build if k in ENEMY_FIELDS or k in ENEMY_LISTS or k in GROUPS)
    if extra:
        raise InputError(f"{name}: {', '.join(extra)} は、hits（タイプ別の1ヒット）を書いたときだけ使えます")
    if v["hit_dps"] is None:
        raise InputError(f"{name}: hit_dps か hits のどちらかが必要です")

    notes = []
    phys_avg = v["phys_hit_avg"]
    if phys_avg is None:
        if v["phys_share"] is None or not v["attack_rate"]:
            raise InputError(f"{name}: phys_hit_avg か、phys_share と attack_rate（0より大）の両方が必要です")
        phys_avg = v["hit_dps"] / v["attack_rate"] * v["phys_share"] / 100
        notes.append("物理ヒット平均は近似（多段・二刀流・追加ダメージがあるとずれる）")
    if v["phys_share"] is not None:
        phys_dps = v["hit_dps"] * v["phys_share"] / 100
    elif v["attack_rate"]:
        phys_dps = phys_avg * v["attack_rate"]
    elif v["blood_loss_from_hit"] and v["blood_loss_consume"]:
        raise InputError(f"{name}: 失血の計算には phys_share か attack_rate が必要です")
    else:
        phys_dps = 0

    hit = v["hit_dps"] * mult["hit_more"]
    phys_dps *= mult["hit_more"]
    if affects:
        phys_avg *= mult["hit_more"]
    elif mult["hit_more"] != 1:
        notes.append("ヒットの増減が出血の元に効かない前提")
    bleed = bleed_dps(phys_avg, v, mult["bleed_more"], v["bleed_uptime"])
    consume, seconds = consume_dps(name, bleed, phys_dps, v, notes, hit + bleed + v["other_dps"])
    return {"name": name, "hit": hit, "bleed": bleed, "consume": consume, "other": v["other_dps"],
            "total": hit + bleed + consume + v["other_dps"], "seconds": seconds, "notes": notes, "enemy": False}


def calculate_enemy(name, build, v, mult, affects):
    """敵の軽減と被ダメージ増加を入れて計算する。"""
    clash = [k for k in ("hit_dps", "phys_share", "phys_hit_avg") if k in build]
    if clash:
        raise InputError(f"{name}: hits と {', '.join(clash)} は一緒に書けません（どちらか一方の書き方にする）")
    if not v["attack_rate"]:
        raise InputError(f"{name}: hits を使うときは attack_rate（0より大）が必要です")
    v.update(read_fields(name, build, ENEMY_FIELDS))
    mult.update(read_lists(name, build, ENEMY_LISTS))
    group = {}
    for key, (fields, _) in GROUPS.items():
        source = build.get(key, {})
        unknown = set(source) - set(fields)
        if unknown:
            raise InputError(f"{name}: {key} に知らない項目があります: {', '.join(sorted(unknown))}")
        group[key] = read_fields(name, source, fields, key + ".")
    hits, pen, enemy = group["hits"], group["penetration"], group["enemy"]
    if not any(hits.values()):
        raise InputError(f"{name}: hits に1つ以上のダメージを書いてください")

    notes = []
    rate = v["attack_rate"] * v["hit_chance"] / 100
    crit = 1 + v["crit_chance"] / 100 * v["crit_bonus"] / 100
    source = {t: x * crit for t, x in hits.items()}            # 状態異常の元（軽減前）
    raw = {t: x * mult["hit_more"] for t, x in source.items()}  # 実際のヒット（軽減前）
    if affects:
        source["phys"] = raw["phys"]
    elif mult["hit_more"] != 1:
        notes.append("ヒットの増減が出血の元に効かない前提（発火・毒の元には効かせている）")

    armour_cut = min(0.90, enemy["armour"] / (enemy["armour"] + 10 * raw["phys"])) if raw["phys"] else 0
    taken = {}
    for t in TYPES:
        if t == "phys":
            taken[t] = (1 - armour_cut) * (1 + (enemy["damage_taken_inc"] + enemy["phys_hit_taken_inc"]
                                                + enemy["phys_taken_inc"]) / 100)
        else:
            res = enemy[t + "_res"]
            taken[t] = (1 - max(min(res, 0), res - pen[t]) / 100) * (1 + enemy["damage_taken_inc"] / 100)
    by_type = {t: raw[t] * taken[t] * rate for t in TYPES}
    hit = sum(by_type.values())
    notes.append("敵に通るヒットDPSの内訳: " + "、".join(f"{n} {by_type[t]:,.1f}" for t, n in TYPES.items() if hits[t]))
    if enemy["armour"] and raw["phys"]:
        notes.append(f"アーマーによる物理軽減 {armour_cut * 100:.1f}%（係数10を採用。GGGは未公表）")
    if v["crit_chance"]:
        notes.append("クリティカルは平均にならして計算。アーマーの軽減や最強の状態異常は、実際と少しずれる")

    dot_inc = 1 + (enemy["damage_taken_inc"] + enemy["dot_taken_inc"]) / 100
    bleed = ignite = poison = None  # None は「計算していない」
    if "bleed_uptime" in build:
        bleed = (bleed_dps(source["phys"], v, mult["bleed_more"], v["bleed_uptime"])
                 * (1 + (enemy["damage_taken_inc"] + enemy["dot_taken_inc"] + enemy["phys_taken_inc"]) / 100))
        if enemy["phys_taken_inc"]:
            notes.append("受ける物理ダメージ increased はヒットと出血に効かせ、失血消費のライフ損失には効かせていない（未確認）")
    elif hits["phys"]:
        notes.append("出血は計算していない（計算するなら bleed_uptime を書く）")
    if v["ignite_uptime"] is not None:
        ignite = (raw["fire"] * IGNITE_BASE * (1 + v["ignite_magnitude_inc"] / 100)
                  * (1 + v["ignite_speed_inc"] / 100) * mult["ignite_more"] * (1 + v["ignite_aggravated"] / 100)
                  * (1 - enemy["fire_res"] / 100) * dot_inc * v["ignite_uptime"] / 100)
        notes.append("発火は最強の1つだけ。発火している時間は入力値どおり")
    elif hits["fire"]:
        notes.append("発火は計算していない（計算するなら ignite_uptime を書く）")
    if hits["fire"] and enemy["ailment_threshold"]:
        per_hit = raw["fire"] / enemy["ailment_threshold"] * 20
        if v["ignite_uptime"] and per_hit * rate * FLAMMABILITY_SECONDS < 100:
            notes.append("発火確率が100%に届かないので、発火している時間（ignite_uptime）は下げたほうがよい")
        notes.append(f"可燃性の目安: 1ヒットで {per_hit:.1f}%、当て続けて最大 "
                     f"{min(100, per_hit * rate * FLAMMABILITY_SECONDS):.1f}%（これが1ヒットごとの発火確率。可燃性の強度修正は含まない）")
    if v["poison_chance"] is not None:
        seconds = POISON_SECONDS * (1 + v["poison_duration_inc"] / 100) / (1 + v["poison_speed_inc"] / 100)
        tried = rate * v["poison_chance"] / 100 * seconds
        active = min(v["poison_limit"], tried)
        poison = ((raw["phys"] + raw["chaos"]) * POISON_BASE * (1 + v["poison_magnitude_inc"] / 100)
                  * (1 + v["poison_speed_inc"] / 100) * mult["poison_more"]
                  * (1 - enemy["chaos_res"] / 100) * dot_inc * active)
        notes.append(f"毒は平均 {active:.2f} 個が効く計算（上限 {v['poison_limit']:g}、1個 {seconds:.2f} 秒、上限が無ければ {tried:.2f} 個）")
    elif hits["chaos"]:
        notes.append("毒は計算していない（計算するなら poison_chance を書く）")
    if v["blood_loss_from_hit"] and v["blood_loss_consume"]:
        notes.append("失血は、敵の軽減後の物理ヒットから溜まる前提（軽減前か後かは未確認）")
    dots = (bleed or 0) + (ignite or 0) + (poison or 0)
    consume, seconds = consume_dps(name, bleed or 0, by_type["phys"], v, notes, hit + dots + v["other_dps"])
    return {"name": name, "hit": hit, "bleed": bleed, "ignite": ignite, "poison": poison, "consume": consume,
            "other": v["other_dps"], "total": hit + dots + consume + v["other_dps"], "seconds": seconds,
            "notes": notes, "enemy": True}


def ratio(value, base):
    return "—" if not base else f"{(value / base - 1) * 100:+.1f}%"


def report(results):
    enemy = any(r["enemy"] for r in results)
    if enemy and not all(r["enemy"] for r in results):
        raise InputError("hit_dps の構成と hits の構成は並べて比べられません（敵の軽減を入れるかどうかが違うため）")
    first = results[0]
    cell = lambda s: s.replace("|", "／").replace("\n", " ")
    print(f"基準: {first['name']}\n")
    columns = [("ヒット", "hit"), ("出血", "bleed")] + ([("発火", "ignite"), ("毒", "poison")] if enemy else [])
    columns += [("失血消費", "consume"), ("その他", "other"), ("実効DPS", "total")]
    if any(r["seconds"] is not None for r in results):
        columns.append(("倒す秒数", "seconds"))
    print("| 構成 | " + " | ".join(c for c, _ in columns) + " | 基準との差 | ヒットだけの差 |")
    print("|---|" + "---:|" * (len(columns) + 2))
    for r in results:
        print(f"| {cell(r['name'])} | " + " | ".join("—" if r[k] is None else f"{r[k]:,.1f}" for _, k in columns)
              + f" | {ratio(r['total'], first['total'])} | {ratio(r['hit'], first['hit'])} |")
    print("\n前提:")
    for r in results:
        for note in r["notes"]:
            print(f"- {r['name']}: {note}")
    print("- 出血は最強の1つだけが効く前提。「出血している時間」は入力値どおり")
    if enemy:
        print("- 表の「—」は、入力が無いので計算していない項目")
        print("- 受けるダメージ increased（感電など）は、継続ダメージにも効く前提")
        print("- 回避中の攻撃不能時間は入っていない。絶対値は目安で、比較に使う")
    else:
        print("- 敵の物理軽減・被ダメージ増加、回避中の攻撃不能時間は入っていない。絶対値は目安で、比較に使う")


def help_text():
    rows = lambda d: "\n".join(f"  {k}: {f[3] if isinstance(f, tuple) else f}" for k, f in d.items())
    out = ["入力の形:",
           '  {"builds": [{"name": "現在", ...}, {"name": "候補", "base": "現在", 変わる項目だけ}]}',
           "  先頭が基準。% は 40 のように書く。シート型（hit_dps）と敵あり型（hits）のどちらか一方で書く",
           "\nどちらの型でも使う項目（【シート型】とあるものを除く）:", rows(FIELDS), rows(LISTS),
           "  hit_more_affects_bleed: ヒットの増減が出血の元にも効くか（既定 true）",
           "  base: 引き継ぐ構成の name。書いた項目だけ上書きする",
           "\n敵あり型だけで使う項目:", rows(ENEMY_FIELDS), rows(ENEMY_LISTS)]
    for key, (fields, text) in GROUPS.items():
        out.append(f"  {key}: {text}")
        out += [f"    {k}: {f[3]}" for k, f in fields.items() if f[3]]
    return "\n".join(out)


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(
        description="実効DPSの比較（ヒット・出血・失血・発火・毒）", formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=help_text())
    p.add_argument("file", nargs="?", help="入力するJSONファイル")
    p.add_argument("--sample", action="store_true", help="シート型の見本を出す")
    p.add_argument("--sample-enemy", action="store_true", help="敵あり型の見本を出す")
    a = p.parse_args()
    if a.sample or a.sample_enemy:
        print(json.dumps(SAMPLE_ENEMY if a.sample_enemy else SAMPLE, ensure_ascii=False, indent=2))
        return 0
    if not a.file:
        p.error("JSONファイルを指定してください（見本は --sample か --sample-enemy）")
    try:
        data = json.loads(Path(a.file).read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict):
            raise InputError("一番外側は {\"builds\": [...]} の形にしてください")
        report([calculate(b) for b in resolve(data.get("builds"))])
    except (InputError, OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        print(f"エラー: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
