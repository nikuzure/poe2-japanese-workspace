#!/usr/bin/env python3
"""パッチノートを読み、このスキルのどの行を見直すべきかを一覧にする。

ファイルは書き換えない。使い方は guides/patch_check.md。
例: python scripts/patch_check.py notes.txt
"""
import argparse
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # スキルのフォルダに __pycache__ を残さない
from lookup import ROOT, TIER, load_entries  # noqa: E402

# 仕様まとめ側の見出し語。名前ではなく、仕組みの変更を拾うためのもの
TOPICS = {
    r"bleed(?:ing|s)?": "出血", r"blood loss": "失血", r"poison(?:ed|s)?": "毒", r"ignit\w+": "発火",
    r"flammability": "可燃性", r"shock(?:ed|s)?": "感電", r"chill(?:ed|s)?": "冷却",
    r"freez\w+|frozen": "凍結", r"electrocut\w+": "麻痺", r"stun(?:ned|s)?": "スタン",
    r"armour break|broken armour": "アーマー破壊", r"armour": "アーマー", r"evasion": "回避",
    r"energy shield": "エナジーシールド", r"resistances?": "耐性", r"critical": "クリティカル",
    r"stances?": "スタンス", r"(?:power|frenzy|endurance) charges?": "チャージ", r"spirit": "スピリット",
    r"charms?": "チャーム", r"flasks?": "フラスコ", r"corrupt\w*": "コラプト", r"quality": "品質",
    r"reshap\w+": "リシェイプ", r"support gems?": "サポートジェム", r"leech\w*": "リーチ",
    r"opening blows?": "Opening Blow", r"impale\w*": "Impale", r"parry|parries|parried": "パリィ",
    r"weapon set": "武器セット", r"trials? of": "試練", r"essences?": "エッセンス",
}
TOPIC_RE = {ja: re.compile(rf"\b(?:{pat})\b", re.I) for pat, ja in TOPICS.items()}
NUMBERS = re.compile(r"\d%|\d seconds?|\d met(?:re|er)s?|previously|instead of|no longer|\bnow\b|renamed"
                     r"|increased|reduced|lowered|halved|doubled", re.I)


def read_notes(path, start, end):
    text = path.read_text(encoding="utf-8-sig")
    if re.search(r"<(?:html|body|p|li|div)\b", text, re.I):
        text = re.sub(r"(?is)<(script|style|svg|head)\b.*?</\1>", "", text)
        text = re.sub(r"(?i)</?(?:br|p|li|h\d|div|ul|ol|tr)\b[^>]*>", "\n", text)
        text = html.unescape(re.sub(r"<[^>]+>", "", text))
    lines = [re.sub(r"\s+", " ", x).strip(" •*-\t").replace("’", "'") for x in text.splitlines()]
    lines = [x for x in lines if x]
    if start:
        at = [i for i, x in enumerate(lines) if start in x]
        if not at:
            raise ValueError(f"--from の文字が見つかりません: {start}")
        lines = lines[at[0] + 1:]
    if end:
        at = [i for i, x in enumerate(lines) if end in x]
        if not at:
            raise ValueError(f"--to の文字が見つかりません: {end}")
        lines = lines[:at[0]]
    return lines


def name_index(entries):
    index = {}
    for e in entries:
        if e["kind"] == "モッド":  # 効果文なので名前としては探さない
            continue
        plain = re.sub(r"[（(].*?[）)]", "", e["en"]).replace("’", "'")
        for name in plain.split("→"):
            name = name.strip()
            for key in {name, TIER.sub("", name)}:
                if len(key) >= 4 and not re.search(r"[%#:;]", key):
                    index.setdefault(key, []).append(e)
    return index


def body_lines():
    files = sorted((ROOT / "mechanics").glob("*.md")) + sorted((ROOT / "guides").glob("*.md"))
    files += [ROOT / "SKILL.md", ROOT / "data" / "quick_terms.md", ROOT / "data" / "switchable_notables.md"]
    return [(f.relative_to(ROOT).as_posix(), n, line)
            for f in files if f.name != "patch_check.md"
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1)]


def mentions(body, name, entries):
    """本文で、その名前に触れている場所。対訳表そのものは含めない。"""
    words = [rf"(?<![A-Za-z]){re.escape(name)}(?![A-Za-z])"]
    words += [re.escape(TIER.sub("", e["ja"])) for e in entries
              if len(e["ja"]) >= 4 and "未確認" not in e["ja"]]
    found = re.compile("|".join(words))
    return [f"{f}:{n}" for f, n, line in body if found.search(line)]


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="パッチノートから、見直す行の一覧を作る（書き換えはしない）")
    p.add_argument("file", help="英語のパッチノートを保存したファイル（.txt か .html）")
    p.add_argument("--from", dest="start", help="この文字を含む行の次から読む")
    p.add_argument("--to", dest="end", help="この文字を含む行の手前まで読む")
    a = p.parse_args()
    try:
        lines = read_notes(Path(a.file), a.start, a.end)
    except (OSError, ValueError) as e:
        print(f"エラー: {e}", file=sys.stderr)
        return 1
    if not lines:
        print("エラー: 読み取れる行がありません", file=sys.stderr)
        return 1

    index, body = name_index(load_entries()), body_lines()
    pattern = re.compile(r"(?<![A-Za-z])(?:" + "|".join(
        re.escape(k) for k in sorted(index, key=len, reverse=True)) + r")(?![A-Za-z])")
    named, topical, rest = [], [], []
    for line in lines:
        names = list(dict.fromkeys(pattern.findall(line)))
        topics = [ja for ja, rx in TOPIC_RE.items() if rx.search(line)]
        (named if names else topical if topics else rest).append((line, names, topics))

    print(f"# パッチ点検: {Path(a.file).name}\n")
    print(f"全{len(lines)}行 / 名前が一致 {len(named)}行 / 仕様の語だけ一致 {len(topical)}行 / 対応なし {len(rest)}行")
    print("機械的な文字の一致なので、関係の有無は1行ずつ読んで決める。★は数値や動作の変更らしい行。\n")
    print("## 1. 対訳表の名前が出てくる行\n")
    for line, names, topics in named:
        print(f"- {'★ ' if NUMBERS.search(line) else ''}{line}")
        for name in names:
            found = index[name]
            vague = "（一語の名前。別の意味かもしれない）" if " " not in name else ""
            for e in found[:4]:
                print(f"  - {name} ＝ {e['ja'] or '日本語名は未収録'} [{e['kind']}] {e['file']}:{e['line']}{vague}")
            if len(found) > 4:
                print(f"  - ほか{len(found) - 4}件（lookup.py で確認）")
            places = mentions(body, name, found)
            if places:
                print(f"    本文: {', '.join(places[:6])}" + (f" ほか{len(places) - 6}か所" if len(places) > 6 else ""))
        if topics:
            print(f"  - 仕様の語: {'、'.join(topics)}")
    print("\n## 2. 仕様の語だけが出てくる行\n")
    for line, _, topics in topical:
        print(f"- {'★ ' if NUMBERS.search(line) else ''}{line}\n  - 仕様の語: {'、'.join(topics)}（mechanics/ をこの語で検索）")
    print("\n## 3. 対応が見つからない行（新しい名前や改名がないか、目で確認する）\n")
    for line, _, _ in rest:
        print(f"- {'★ ' if NUMBERS.search(line) else ''}{line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
