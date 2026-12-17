#!/usr/bin/env python3
"""装備の交換・品質・ルーンで、火力とライフ・耐性がどれだけ変わるかを今との比率で比べる。

武器の物理・元素、左右の武器、出血（最も強い1つだけ有効）を計算する。アタック用。

例: python scripts/gear_compare.py --sample > gear.json
    python scripts/gear_compare.py gear.json

使い方と読み方は guides/gear_upgrade.md。
"""
import argparse
import json
import sys

SAMPLE = {
    "hits": {"main": 1, "off": 1},
    "gain_phys": 0.25,
    "inc_phys": 1.0,
    "inc_ele": 0.5,
    "ele_mult": 0.5,
    "flat_phys": 5,
    "flat_ele": 0,
    "bleed_share": [0.5, 0.9],
    "now": {
        "main": {"phys": [60, 100], "ele": [10, 20], "aps": 1.5},
        "off": {"phys": [80, 140], "aps": 1.4, "quality": 0, "local_inc_phys": 0.8},
        "life": 1500,
        "res": {"火": 30, "冷気": 20, "雷": 40, "混沌": 0},
    },
    "options": [
        {"name": "右手の剣を交換", "main": {"phys": [90, 150], "aps": 1.4}},
        {"name": "左手の品質を20%に", "off": {"to_quality": 20}},
        {"name": "左手に物理16%のルーン", "off": {"add_inc_phys": 0.16}},
        {"name": "指輪を交換", "flat_phys_add": -2.5, "life_add": 60, "strength_add": 10,
         "res_add": {"火": 10, "雷": -15}},
    ],
}

HELP = """書き方（割合は 0.25 = 25%。品質だけは 20 のように%の数で書く）
  hits          1回の攻撃で、右手(main)と左手(off)がそれぞれ何回当たるか。両手武器や片手だけなら off を書かない
  gain_phys     「ダメージの○%を物理として追加」の合計
  inc_phys/ele  装備の外（パッシブ・ジェム等）の、物理と元素のダメージ増加の合計
  ele_mult      元素ダメージに掛かる倍率（50%低下なら 0.5）
  flat_phys/ele 指輪・手袋などの「アタックに追加」の平均。武器に書いてある分は入れない
  bleed_share   今の火力のうち出血の割合。[低め, 高め]。出血しないなら [0, 0]
  now           今の武器・ライフ・耐性。phys と ele は品質込みの表示値
  options       案。書いた項目だけ今から変わる。武器に phys を書くと、その武器を丸ごと交換する
    武器の強化    to_quality（品質を何%にするか。元の品質が要る）、
                  add_inc_phys（ルーンなどの物理増加。local_inc_phys = 武器自身の物理増加の合計が要る）
    ほかの部位    flat_phys_add、flat_ele_add、gain_phys_add、inc_phys_add、speed_add（攻撃速度増加の差）、
                  life_add、strength_add（1につきライフ2）、res_add
"""

WEAPON_KEYS = {"phys", "ele", "aps", "quality", "local_inc_phys", "to_quality", "add_inc_phys"}
OPTION_KEYS = {"name", "main", "off", "flat_phys_add", "flat_ele_add", "gain_phys_add", "inc_phys_add",
               "speed_add", "life_add", "strength_add", "res_add"}
TOP_KEYS = set(SAMPLE) | {"speed"}


def fail(message):
    sys.exit("入力の誤り: " + message)


def check_keys(found, allowed, where):
    unknown = set(found) - allowed
    if unknown:
        fail(f"{where} に知らない項目があります: {', '.join(sorted(unknown))}")


def average(value):
    return sum(value) / len(value) if isinstance(value, list) else value


def weapon(now, change, where):
    """今の武器に案の変更を当て、物理・元素の平均と攻撃速度を返す。"""
    check_keys(change, WEAPON_KEYS, where)
    item = dict(change) if "phys" in change else {**(now or {}), **change}
    if "phys" not in item or "aps" not in item:
        fail(f"{where} に phys と aps が必要です")
    phys = average(item["phys"])
    if "to_quality" in item:
        if "quality" not in item:
            fail(f"{where} の to_quality には、元の品質 quality が必要です（付いていなければ 0）")
        phys *= (100 + item["to_quality"]) / (100 + item["quality"])
    if "add_inc_phys" in item:
        if "local_inc_phys" not in item:
            fail(f"{where} の add_inc_phys には local_inc_phys が必要です")
        phys *= 1 + item["add_inc_phys"] / (1 + item["local_inc_phys"])
    return phys, average(item.get("ele", 0)), item["aps"]


def damage(data, option, name):
    """ヒットの秒間火力と、出血の元になる最も重い物理ヒットを返す（比率用）。"""
    flat_p = data.get("flat_phys", 0) + option.get("flat_phys_add", 0)
    flat_e = data.get("flat_ele", 0) + option.get("flat_ele_add", 0)
    gain = data.get("gain_phys", 0) + option.get("gain_phys_add", 0)
    inc_p = data.get("inc_phys", 0) + option.get("inc_phys_add", 0)
    speed = 1 + data.get("speed", 0) + option.get("speed_add", 0)
    total, heaviest, rates = 0, 0, []
    for hand in ("main", "off"):
        count = data["hits"].get(hand, 0)
        if not count:
            if hand in option:
                fail(f"{name} は {hand} を変えていますが、hits に {hand} がありません")
            continue
        phys, ele, aps = weapon(data["now"].get(hand), option.get(hand, {}), f"{name} の {hand}")
        phys, ele = phys + flat_p, ele + flat_e
        phys_hit = (phys + gain * (phys + ele)) * (1 + inc_p)
        ele_hit = ele * (1 + data.get("inc_ele", 0)) * data.get("ele_mult", 1)
        total += count * (phys_hit + ele_hit)
        heaviest = max(heaviest, phys_hit)
        rates.append(aps)
    if not rates:
        fail("hits に main か off が必要です")
    return total * sum(rates) / len(rates) * speed, heaviest


def signed(value):
    return f"{value:+.1f}%"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, epilog=HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="入力のJSON")
    parser.add_argument("--sample", action="store_true", help="入力の見本を出す")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    if args.sample:
        print(json.dumps(SAMPLE, ensure_ascii=False, indent=2))
        return
    if not args.file:
        parser.error("入力のJSONか --sample が必要です")
    with open(args.file, encoding="utf-8-sig") as handle:
        data = json.load(handle)

    check_keys(data, TOP_KEYS, "全体")
    for key in ("hits", "bleed_share", "now", "options"):
        if key not in data:
            fail(f"{key} が必要です")
    shares = data["bleed_share"]
    shares = shares if isinstance(shares, list) else [shares]
    if not shares or any(not 0 <= share <= 1 for share in shares):
        fail("bleed_share は 0〜1 で書きます")

    now = data["now"]
    base_hit, base_bleed = damage(data, {}, "今")
    if base_hit <= 0 or base_bleed <= 0:
        fail("今の武器のダメージが0です")
    rows = []
    heading = "今との比較（推定。全体の幅は、出血の割合を低め・高めにした場合）\n"
    for option in data["options"]:
        name = option.get("name", "名前なし")
        check_keys(option, OPTION_KEYS, name)
        hit, bleed = damage(data, option, name)
        hit, bleed = hit / base_hit, bleed / base_bleed
        totals = sorted(((1 - share) * hit + share * bleed - 1) * 100 for share in shares)
        overall = signed(totals[0])
        if signed(totals[-1]) != overall:
            overall += f" 〜 {signed(totals[-1])}"
        gain_life = option.get("life_add", 0) + 2 * option.get("strength_add", 0)
        life = "変わらず"
        if gain_life:
            life = f"{gain_life:+g}"
            if now.get("life"):
                life += f"（{signed(gain_life / now['life'] * 100)}）"
        res = []
        for kind, change in option.get("res_add", {}).items():
            before = now.get("res", {}).get(kind)
            res.append(f"{kind}{change:+g}" if before is None else f"{kind} {before}→{before + change}")
        bleed_text = signed((bleed - 1) * 100) if max(shares) else "なし"
        rows.append(f"| {name} | {overall} | {signed((hit - 1) * 100)} | {bleed_text} | {life} | "
              f"{'、'.join(res) or '変わらず'} |")
    print(heading)
    print("| 案 | 火力全体 | ヒット | 出血 | ライフ | 耐性 |")
    print("|---|---|---|---|---|---|")
    print("\n".join(rows))
    print("\n数えていないもの: 命中力、クリティカル、リーチ、ルーン以外の武器固有の効果、ライフ増加%の上乗せ、耐性の上限")


if __name__ == "__main__":
    main()
