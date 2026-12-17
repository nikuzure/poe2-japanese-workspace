#!/usr/bin/env python3
"""対訳表をまとめて検索する。日本語・英語のどちらでも引ける。

例: python scripts/lookup.py "斬撃のスタンス" "Regal Orb"
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ファイル名の先頭 → 種類。上から順に見て、最初に合ったものを使う
KINDS = [
    ("glossary_ascendancy_nodes", "アセンダンシーノード"),
    ("glossary_bases", "ベースアイテム"),
    ("glossary_bosses_areas_quests", "ボス・エリア・クエスト"),
    ("glossary_currency", "通貨"),
    ("glossary_passives_keystones", "キーストーン"),
    ("glossary_passives", "ノータブル"),
    ("glossary_skills", "スキル"),
    ("glossary_supports", "サポート"),
    ("glossary_uniques", "ユニーク"),
    ("modifiers_common", "モッド"),
    ("modifiers_league", "リーグモッド"),
    ("quick_terms", "用語"),
    ("keywords", "用語"),
    ("glossary", "用語・アセンダンシー"),
]
# 対訳表と同じ内容の再掲なので読まない
SKIP = {"glossary_modifiers.md", "bases_unverified_rows.md", "switchable_notables.md", "uniques_index.md", "patch_status.md",
        "aliases.md", "uniques_tablet_relic_ja.md"}
TIER = re.compile(r"\s+(?:[IV]+|\d)$")
TERM = re.compile(r"([A-Z][A-Za-z'’\- ]*[A-Za-z])\s*=\s*([^=（(:：、。/／※]+)")


def norm(text):
    """全角半角、大文字小文字、ひらがなカタカナ、空白や記号の違いを無視する。"""
    text = unicodedata.normalize("NFKC", text).casefold()
    text = "".join(chr(ord(c) + 0x60) if "ぁ" <= c <= "ゖ" else c for c in text)
    return re.sub(r"[\s_・'’`\"“”,、.\-]", "", text)


def kind_of(path):
    return next(label for prefix, label in KINDS if path.name.startswith(prefix))


def split_row(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def load_entries(root=ROOT):
    entries = []
    files = sorted(root.glob("glossary*.md")) + sorted((root / "data").glob("*.md"))
    for path in files:
        if path.name in SKIP:
            continue
        kind = kind_of(path)
        rel = path.relative_to(root).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        section, cols = "", None
        for i, line in enumerate(lines):
            if line.startswith("#"):
                section, cols = line.lstrip("# ").strip(), None
            elif line.startswith("|"):
                following = lines[i + 1] if i + 1 < len(lines) else ""
                if re.fullmatch(r"\|[\s:|\-]+\|", following.strip()):
                    head = split_row(line)
                    en = next((n for n, h in enumerate(head) if h.startswith("English") or h == "name"), None)
                    ja = next((n for n, h in enumerate(head) if h.startswith("日本語")), None)
                    effect = next((n for n, h in enumerate(head) if h.startswith(("効果", "注記"))), None)
                    base = next((n for n, h in enumerate(head) if h == "base_type"), None)
                    cols = None if en is None else (en, ja, effect, base, len(head))
                    continue
                if cols is None or re.fullmatch(r"\|[\s:|\-]+\|", line.strip()):
                    continue
                cells = split_row(line)
                en, ja, effect, base, width = cols
                if len(cells) < width or not cells[en]:
                    continue
                entries.append(make(kind, cells[en], cells[ja] if ja is not None else "",
                                    cells[effect] if effect is not None else "", section, rel, i + 1))
                if base is not None:
                    entries[-1]["base"] = cells[base]
            else:
                cols = None
                # 「英語 = 日本語」の形で書かれた用語
                if kind.startswith("用語") and "=" in line:
                    for en_name, ja_name in TERM.findall(line):
                        ja_name = ja_name.strip(" `*")
                        if re.search(r"[ぁ-んァ-ヶ一-龠]", ja_name):
                            entries.append(make(kind, en_name.strip(), ja_name, line.strip("- "), section, rel, i + 1))
    # 用語の抜粋は、本体の表に同じ組があれば省く
    main = {(norm(e["en"]), norm(e["ja"])) for e in entries if not e["kind"].startswith("用語")}
    # 用語どうしの重複は、状態異常などの表（keywords.md）を優先する
    entries.sort(key=lambda e: e["file"] != "data/keywords.md")
    result, seen = [], set()
    for e in entries:
        key = (norm(e["en"]), norm(e["ja"]))
        if e["kind"].startswith("用語"):
            if key in seen or (key in main and e["file"] != "data/keywords.md"):
                continue
            seen.add(key)
        result.append(e)
    # ユニークのベース名も日本語で出せるようにする
    bases = {norm(e["en"]): e["ja"] for e in result if e["kind"] == "ベースアイテム"}
    for e in result:
        if "base" in e:
            e["base_ja"] = bases.get(norm(e["base"]), "")
    return result


def load_aliases(root=ROOT):
    """別名 → 正式な英語名"""
    result = {}
    path = root / "data" / "aliases.md"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = split_row(line) if line.startswith("|") else []
            if len(cells) >= 3 and cells[0] != "別名" and not cells[0].startswith("-"):
                result[norm(cells[0])] = (cells[1], cells[2])
    return result


def make(kind, en, ja, effect, section, file, line):
    if not ja or ja in {"—", "-"}:
        state = "日本語名は未収録"
    elif "未確認" in ja:
        state = "日本語名は未確認"
    elif "未確認" in effect or "⚠" in effect:
        state = "名前は収録済み。効果欄に未確認の注記あり"
    else:
        state = "収録済み"
    return {"kind": kind, "en": en, "ja": ja, "effect": effect, "section": section,
            "state": state, "file": file, "line": line}


def search(entries, query, kind=None, contains=False):
    """(一致の種類, 結果) を返す。exact → partial → near の順で、最初に見つかった段階だけ。

    contains なら完全一致があっても、その語を含む名前を全部返す。
    """
    q = norm(query)
    if not q:
        return "none", []
    pool = [e for e in entries if not kind or kind in e["kind"]]

    def names(e):
        found = [norm(e["en"]), norm(e["ja"])]
        found += [norm(re.sub(r"[（(].*?[）)]", "", e[k])) for k in ("en", "ja")]
        if e["kind"] == "サポート":  # 「ブルータリティ」で I・II・III も出す
            found += [norm(TIER.sub("", e[k])) for k in ("en", "ja")]
        return [n for n in found if n]

    exact = [e for e in pool if q in names(e)]
    if exact and not contains:
        return "exact", exact
    partial = [e for e in pool if any(q in n for n in names(e))]
    if partial:
        return "partial", sorted(partial, key=lambda e: min(len(n) for n in names(e) if q in n))
    scored = []
    for e in pool:
        score = max((difflib.SequenceMatcher(None, q, n).ratio() for n in names(e)), default=0)
        if score >= 0.7:
            scored.append((score, e))
    return ("near" if scored else "none"), [e for _, e in sorted(scored, key=lambda x: -x[0])]


def namesakes(entries, hits):
    """完全一致した語と、日本語名または英語名が同じ別の項目を探す。"""
    ja = {norm(e["ja"]) for e in hits if e["ja"] and "未確認" not in e["ja"] and e["ja"] != "—"}
    en = {norm(e["en"]) for e in hits}
    return [e for e in entries if e not in hits and (norm(e["ja"]) in ja or norm(e["en"]) in en)]


def show(e, full):
    print(f"- [{e['kind']}] {e['ja'] or '—'} ＝ {e['en']}")
    print(f"  状態: {e['state']} / 場所: {e['file']}:{e['line']}" + (f"（{e['section']}）" if e["section"] else ""))
    if e.get("base"):
        print("  ベース: " + (f"{e['base_ja']}（{e['base']}）" if e["base_ja"] else f"{e['base']}（日本語のベース名は表に無い。総称の場合もある）"))
    if e["effect"]:
        text = e["effect"]
        if not full and len(text) > 110:
            # 効果は縮めても、※と⚠の注意は落とさない
            at = re.search(r"[※⚠]", text)
            body, note = (text[:at.start()], text[at.start():]) if at else (text, "")
            body = body[:110] + "…（続きは --full）" if len(body) > 110 else body
            text = body + " " + note if note else body
        print("  効果・注記: " + text)


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="PoE2 対訳表の検索（日本語・英語）")
    p.add_argument("words", nargs="+", help="探す名前。空白を含む名前は引用符で囲む")
    p.add_argument("--kind", help="種類で絞る（例: スキル、サポート、ノータブル、通貨、ユニーク）")
    p.add_argument("--limit", type=int, default=8, help="1語あたりの表示件数（既定8）")
    p.add_argument("--full", action="store_true", help="効果文を省略しない")
    p.add_argument("--contains", action="store_true", help="その語を含む名前を全部出す")
    p.add_argument("--json", action="store_true", help="JSONで出力する")
    a = p.parse_args()
    if a.limit < 1:
        p.error("--limit は1以上にしてください")
    if a.kind and not any(a.kind in label for _, label in KINDS):
        p.error("--kind に使えるのは: " + "、".join(dict.fromkeys(label for _, label in KINDS)))

    entries, aliases = load_entries(), load_aliases()
    dump = []
    for word in a.words:
        level, hits = search(entries, word, a.kind, a.contains)
        alias = None
        if level != "exact" and not a.contains and norm(word) in aliases:
            official, reason = aliases[norm(word)]
            found = search(entries, official, a.kind)
            if found[0] == "exact":
                alias, (level, hits) = {"official": official, "reason": reason}, found
        same = namesakes(entries, hits) if level == "exact" else []
        more = len(search(entries, word, a.kind, True)[1]) - len(hits) if level == "exact" and not alias else 0
        if a.json:
            dump.append({"query": word, "match": level, "alias": alias, "total": len(hits), "hits": hits[:a.limit], "namesakes": same})
            continue
        label = {"exact": "一致", "partial": "部分一致", "near": "一致なし。近い候補（同じものとは限らない）",
                 "none": "見つからない。推測で訳さず、日本語ソースで確認する"}[level]
        print(f"## {word}: {label}" + (f" {len(hits)}件" if hits else ""))
        if alias:
            print(f"! 別名: 「{word}」は対訳表の名前と違う（{alias['reason']}）。下の名前を使う")
        for e in hits[:a.limit]:
            show(e, a.full)
        if more > 0:
            print(f"  この語を含む名前がほかに{more}件（--contains で表示）")
        if len(hits) > a.limit:
            print(f"  …ほか{len(hits) - a.limit}件（--limit で増やせる）")
        if level == "exact" and any(len({norm(e[k]) for e in hits}) < len(hits) for k in ("en", "ja")):
            print("! 同名あり: どの種類の話かを明記する")
        if same:
            print("! 同名あり: 名前が重なる別の項目")
            for e in same[:a.limit]:
                show(e, a.full)
        print()
    if a.json:
        print(json.dumps(dump, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
