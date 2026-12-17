#!/usr/bin/env python3
"""出血ビルドの実効DPSを、guides/build_calc.md の式で計算して比べる。

例: python scripts/calc_dps.py --sample > build.json
    python scripts/calc_dps.py build.json
"""
import argparse
import json
import math
import sys
from pathlib import Path

BLEED_BASE = 0.30  # 物理ヒットの30%/秒（PoE2 1.0.0、対モンスター）

# 名前: (既定値, 最小, 最大, 説明)。% は 40 のように書く
FIELDS = {
    "hit_dps": (None, 0, None, "シートのヒットDPS（必須）"),
    "phys_share": (None, 0, 100, "ヒットのうち物理の割合%"),
    "attack_rate": (None, 0, None, "1秒あたりのヒット回数"),
    "phys_hit_avg": (None, 0, None, "出血の元になる物理ヒット平均（軽減前・クリ込み）。省略時は hit_dps ÷ attack_rate × phys_share で近似"),
    "skill_bleed_more": (0, -100, None, "スキル固有の出血倍率%（+400% なら 400）"),
    "bleed_magnitude_inc": (0, -100, None, "出血威力 increased の合計%"),
    "bleed_speed_inc": (0, -100, None, "出血速度 increased の合計%"),
    "double_share": (0, 0, 100, "敵が移動中、または出血が悪化している時間の割合%"),
    "bleed_uptime": (100, 0, 100, "敵が出血している時間の割合%"),
    "blood_loss_from_hit": (0, 0, 100, "物理ヒットが失血として溜まる割合%"),
    "blood_loss_consume": (0, 0, None, "失血の消費で与える追加ライフ損失%"),
    "consume_dps_cap": (None, 0, None, "失血消費DPSの上限（例: 敵の最大ライフ×10%/秒）"),
    "other_dps": (0, 0, None, "ヘラルド爆発など、別に見積もったDPS"),
}
LISTS = {
    "hit_more": "ヒットの more/less%。1つずつ書く（例: [30, -25]）",
    "bleed_more": "出血の more/less%。1つずつ書く（例: [75]）",
}
SAMPLE = {
    "注意": "数値は架空の例。自分のキャラの値に書き換える",
    "builds": [
        {"name": "現在", "hit_dps": 1000, "phys_share": 100, "attack_rate": 2, "skill_bleed_more": 100,
         "bleed_magnitude_inc": 50, "double_share": 50, "blood_loss_from_hit": 20, "blood_loss_consume": 35},
        {"name": "重出血 I を追加", "base": "現在", "hit_more": [-25], "bleed_more": [75]},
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
        unknown = set(raw) - set(FIELDS) - set(LISTS) - {"name", "base", "hit_more_affects_bleed", "note"}
        if unknown:
            raise InputError(f"{name}: 知らない項目です: {', '.join(sorted(unknown))}")
        base = raw.get("base")
        if base is not None and base not in done:
            raise InputError(f"{name}: base「{base}」が、これより前にありません")
        done[name] = {**(done[base] if base else {}), **{k: v for k, v in raw.items() if k != "base"}}
    return list(done.values())


def calculate(build):
    name = build["name"]
    v = {}
    for key, (default, low, high, _) in FIELDS.items():
        value = build.get(key, default)
        v[key] = None if value is None else number(name, key, value, low, high)
    if v["hit_dps"] is None:
        raise InputError(f"{name}: hit_dps が必要です")
    mult = {}
    for key in LISTS:
        values = build.get(key, [])
        if not isinstance(values, list):
            raise InputError(f"{name}: {key} は [30, -25] の形で書いてください")
        mult[key] = math.prod(1 + number(name, key, x, -100, None) / 100 for x in values)
    affects = build.get("hit_more_affects_bleed", True)
    if not isinstance(affects, bool):
        raise InputError(f"{name}: hit_more_affects_bleed は true か false にしてください")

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
    bleed = (phys_avg * BLEED_BASE * (1 + v["skill_bleed_more"] / 100)
             * (1 + v["bleed_magnitude_inc"] / 100) * (1 + v["bleed_speed_inc"] / 100)
             * mult["bleed_more"] * (1 + v["double_share"] / 100) * v["bleed_uptime"] / 100)
    consume = (bleed + phys_dps * v["blood_loss_from_hit"] / 100) * v["blood_loss_consume"] / 100
    if v["consume_dps_cap"] is not None and consume > v["consume_dps_cap"]:
        consume = v["consume_dps_cap"]
        notes.append("失血消費は上限で頭打ち")
    elif consume and v["consume_dps_cap"] is None:
        notes.append("失血消費は上限なしの推定（実際はこれ以下）")
    return {"name": name, "hit": hit, "bleed": bleed, "consume": consume, "other": v["other_dps"],
            "total": hit + bleed + consume + v["other_dps"], "notes": notes}


def ratio(value, base):
    return "—" if not base else f"{(value / base - 1) * 100:+.1f}%"


def report(results):
    first = results[0]
    cell = lambda s: s.replace("|", "／").replace("\n", " ")
    print(f"基準: {first['name']}\n")
    print("| 構成 | ヒット | 出血 | 失血消費 | その他 | 実効DPS | 基準との差 | ヒットだけの差 |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in results:
        print(f"| {cell(r['name'])} | {r['hit']:,.1f} | {r['bleed']:,.1f} | {r['consume']:,.1f} | {r['other']:,.1f} "
              f"| {r['total']:,.1f} | {ratio(r['total'], first['total'])} | {ratio(r['hit'], first['hit'])} |")
    print("\n前提:")
    for r in results:
        for note in r["notes"]:
            print(f"- {r['name']}: {note}")
    print("- 出血は最強の1つだけが効く前提。「出血している時間」は入力値どおり")
    print("- 敵の物理軽減・被ダメージ増加、回避中の攻撃不能時間は入っていない。絶対値は目安で、比較に使う")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(
        description="出血ビルドの実効DPS比較", formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="入力できる項目:\n" + "\n".join(f"  {k}: {f[3]}" for k, f in FIELDS.items())
               + "\n" + "\n".join(f"  {k}: {t}" for k, t in LISTS.items())
               + "\n  hit_more_affects_bleed: ヒットの増減が出血の元にも効くか（既定 true）"
               + "\n  base: 引き継ぐ構成の name。書いた項目だけ上書きする")
    p.add_argument("file", nargs="?", help="入力するJSONファイル")
    p.add_argument("--sample", action="store_true", help="入力の見本を出す")
    a = p.parse_args()
    if a.sample:
        print(json.dumps(SAMPLE, ensure_ascii=False, indent=2))
        return 0
    if not a.file:
        p.error("JSONファイルを指定してください（見本は --sample）")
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
