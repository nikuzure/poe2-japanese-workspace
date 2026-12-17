# Round 2 improver log (2026-12-17)

All edits are in /tmp/work/repo. orig/ and notes/ were not changed. The only script used was /tmp/work/scripts/r2_edits.py, run with `python3 -I`. Every replacement was asserted to match exactly once.

## Verifier fixes

1. **H1, bases.** Copied the section 「## 要確認（転記通り残した食い違い）」 verbatim from notes/glossary_parts/bases_full_2026-12-14.md into glossary_bases.md, after 同名注意 and before Detail Files.
   - It holds 6 mismatched Runeforged/Runemastered names and 4 items that exist only as the prefixed version.
   - Restored 「（下の要確認も参照）」 on the 針付きの弓籠手 bullet.
   - Header line 3 of the 6 glossary_bases_*.md files now also points to 「要確認（日本語名の食い違い）」.
2. **H2, GGG statement.** README.md (intro and footer) and CREDITS.md (商標) now carry both lines verbatim:
   - 「このプロジェクトは Grinding Gear Games と提携しておらず、同社に承認・推奨されたものでもありません。」
   - "This product isn't affiliated with or endorsed by Grinding Gear Games in any way."
3. **H3, third-party profile.** Replaced all 7 pathofcodex profile URLs in mechanics_detail_stance_1_0_unconfirmed.md (lines 21, 42, 75, 87, 91, 240, 264). Each now reads 「（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）」.
   - Line 21 says 「…のツールチップ転載」.
   - I wrote 「時点」 because the original said 「2026-12-13 更新」, so the date may be when the page was updated rather than when it was fetched.
   - 0 hits for vhongola anywhere in the repo.
4. **M1, movement-speed penalty.** mechanics_detail_campaign_combat_items_endgame.md:50 now reads 「胴と盾の両方にペナルティがある場合の重なり方（合算か別計算か）は未確認。」. The unsourced claim that the penalties add up is gone.
5. **L5, CREDITS terms.** CREDITS.md now states plainly that permission to redistribute data transcribed from InfinityBuilds, metabot.gg and PoE2DB has **not** been confirmed, and that the author decides before publishing. It adds a takedown line: data is removed if a rights holder or site objects.
6. **L2, README.**
   - Added: don't upload GitHub's "Download ZIP" as it is (it wraps everything in `<リポジトリ名>-main/`); unzip it and re-zip only the `poe2-japanese` folder.
   - Team/Enterprise line now reads: 「組織の設定でスキルが無効にされていると使えません（Enterprise は管理者が有効にする必要があります）」.
   - Added that on claude.ai, editing character.md means re-zipping and re-uploading; in Claude Code you edit ~/.claude/skills/poe2-japanese/character.md directly.
7. **L1, L3, L6.**
   - glossary.md uniques row now says 「16件中15件のみ」.
   - 「デルタJSON」 (3 places) is now 「変更点データ（非公開）」.
   - The grep example in glossary.md is prefixed with 「スキルのフォルダで実行。」.
8. **L4, L7, L8 polish.**
   - Stance appendix line: 「アセンダンシー表示: 武具マスター、エリア: タイタンの洞窟」 is now 「名称の表示例: アセンダンシー「武具マスター」（Master at Arms）、エリア「タイタンの洞窟」」. The two confirmed in-game names are kept; the author-screenshot framing is dropped.
   - SKILL 鉄則2 anecdote is now a general lesson: 「poe.ninja 側の読み違いだった。ユーザーに違うと言われたら、自分の読みを疑って原文を確かめ直す」.
   - character.md tool example is neutral: 「レア装備の価格確認は PoE Overlay II を主に使う」. The judgment on Exiled Exchange 2 is removed.
   - 「英語⇔日本語」 is now 「英語と日本語」 in the SKILL.md description and in README. 0 「⇔」 left in the repo.
   - 「公開版に含めない」: kept the definition in glossary.md:8 (now ends with 「各ファイルでは「非公開」と書く」) and the one in mechanics.md:8. The other 10 places are shortened to 「非公開」.
   - glossary_ascendancy_nodes.md:8 now ends with 「。」.

## Tracker fixes

1. **Exiled Exchange 2 (SKILL.md ツールの偽サイト注意).** The hyphenated domain claim is removed. The section now says:
   - The official sources are only these 2: kvan7.github.io/Exiled-Exchange-2 and GitHub Kvan7/Exiled-Exchange-2. Treat any other domain as suspect.
   - The official FAQ says `exiledexchange2.com` (no hyphen) is not official, and that other mirrors are unknown to the developer and may be unsafe.
   - Lookalike spellings are treated the same way.
   - The 「Google最上位」 claim was dropped because it couldn't be verified.
2. **Gem reshape.** In SKILL.md, mechanics.md §4, mechanics_detail_gems_passives_crafting.md §4.8 and mechanics_detail_stance §8.4:
   - Added that support sockets added with Jeweller's Orbs go back to 2. Since 1.0.0c the game shows a warning about this on reshape.
   - 「コラプト済みは対象外」 is now marked 未確認（独立した出典なし）.
3. **Weapon set points (SKILL.md).** Added the exceptions, marked 「1.0時点の情報、使う前に確認」:
   - 万芸の達人（Manifold Master）of 武具マスター adds one weapon set, and 6 passive points become weapon-set points.
   - ウェポンマスター（Weapon Master）of ウィッチハンター makes 100 passive points weapon-set points. Sources disagree on whether this raises the normal cap; that is noted with a pointer to mechanics.md §5.
   - The Japanese names are taken from glossary_ascendancy_nodes.md / glossary.md. The "6点" wording follows the glossary text.
4. **PoE2DB lag.** New 既知の落とし穴 bullet in SKILL.md: PoE2DB 日本語版 may not reflect game fixes. Examples:
   - Engage was fixed to エンゲージ in 1.0.0c, but PoE2DB still shows エンレイジ (as of 2026-12-17).
   - The old 「チャーム上限3」 text is still there.
   - Prefer the in-game display and the patch notes.
   - A pointer to this bullet was added in 日本語ソース.
5. **Ready Stance recheck.** Each note says the stance behaviour was checked before 1.0.0c, which updated the レディスタンス keyword text about Blood/Sand stance consumption, so it needs rechecking. Notes added in:
   - SKILL.md (Perforate in 手計算の式)
   - mechanics.md (the Perforate line in §2, and the stance bullet in §7)
   - mechanics_detail_stance (a block note at the top of the レディスタンス basics)
6. **Version stamps.** Data is as of 1.0.0 / client 1.0.0.2. The game is currently 1.0.0c (2026-12-16) + hotfix (2026-12-17), and the data hasn't been fully re-checked against 1.0.0b/1.0.0c. Added to:
   - SKILL.md (a new 「データの時点」 paragraph under the local-data definition)
   - mechanics.md (header)
   - README.md 注意・限界
7. **Minor fixes.**
   - Essences: コラプト系 is a separate family, not a 5th tier. Fixed in SKILL.md, mechanics.md §6 and the detail file §6.3.
   - Armour: 「物理ダメージ軽減の上限は90%」 added to SKILL.md. mechanics.md already had 上限90%.
   - Deep Cuts: the assumption is written out in SKILL.md, mechanics.md and mechanics_detail_damage_ailments_defence.md. The ~80% break-even assumes the −25% hit penalty also shrinks the bleed base (0.75×1.75＝1.3125). If it doesn't, the break-even is ~33%.

## Checks after edits

- Frontmatter still parses: name poe2-japanese, description 285 chars, no ⇔.
- All file and folder names are ASCII. 50 entries in the skill folder (incl. data/).
- Privacy grep (kaneta|nikun|nikuzure|vhongola|workspace|poe2brain|/home/|muse.read|デルタJSON) finds 0 hits.
- All backticked .md references resolve. The `../glossary_uniques_local_*.md` hit is relative to data/ and is fine.
- SKILL.md is now 434 lines.

## Not changed / for the author

- Redistribution permission for InfinityBuilds, metabot.gg and PoE2DB data is still open. It is a pre-publish decision for the author. The InfinityBuilds ToS hasn't been read yet.
- The license is still 「未定」.
- No game facts or Japanese names were added beyond the listed fixes. Names used in new text (武具マスター, 万芸の達人, ウィッチハンター, ウェポンマスター, 宝飾職人のオーブ) all come from the existing glossary or mechanics files.

## Summary

The verifier's 8 fixes and the tracker's 7 items in scope are applied:
- the restored bases section
- the GGG not-affiliated / not-endorsed statement in Japanese and English
- the third-party profile URLs replaced
- the unsourced claim hedged
- a plain redistribution status in CREDITS
- the README additions
- the Exiled Exchange 2 domain fix
- the reshape socket reset
- the weapon-set exceptions
- the PoE2DB-lag pitfall
- the Ready Stance recheck notes
- the version stamps
- essence, armour and Deep Cuts clarifications

The skill still validates and the privacy grep is clean.
