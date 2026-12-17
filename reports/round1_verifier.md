# Round 1 VERIFIER report (2026-12-17)

Scope: the improver's round 1 changes in /tmp/work/repo, checked against /tmp/work/orig. No release files were modified.

## Summary
- Privacy: author data is gone. 0 hits in the release for kaneta, nikun, nikuzure, 5666, workspace, poe2brain, custom-skills, /home/, Users, muse, C:\, email addresses, katakana variants, or the old build/progress/sales details (stat snapshot, weapons, Lv43/46, items sold, next-plan path). The only poe.ninja/profile URL is the template placeholder. One open issue: another player's public profile URL (pathofcodex) appears 7 times.
- Counts: every number the improver changed in glossary.md matches the row counts in the detail files.
  - skills 406 (48+80+64+44+50+63+57)
  - supports 603 (tiers 1–5 = 486, plus 27 outside the uncut list, plus 90 lineage)
  - lineage: 90 rows, all with Japanese names
  - uniques: 532 English names (206+179+147)
  - tablets/relics: 16 rows, 15 confirmed
  - unverified bases: 51 rows
  - also checked: notables 1,066 and bases 1,826
- Skill validity: the frontmatter is valid YAML (keys name and description). `name: poe2-japanese` matches the folder name. The description is 285 characters and meaningful. SKILL.md is 418 lines. Every relative file reference resolves. All file and folder names are ASCII. There are no empty folders, hidden files or CRLF line endings, and only .md files are in the release. Nothing references notes/; the one "notes/1-0-0" hit is part of a poecaddy.com URL.
- Lost content: game facts, formulas, pitfalls and verified translations in SKILL.md, mechanics.md and glossary.md all survived. The other edits only changed paths, removed attributions or generalized wording. The modifier data files are byte-identical to the originals. switchable_notables.md lost only the personal Duelist section. One useful section was lost (H1 below).
- Install steps: they match Anthropic's current docs.
  - support.claude.com "Use skills in Claude": Settings > Capabilities, code execution ("Create and edit files"), Plugins > Add > Upload plugin, or Customize > Skills > + > Create skill > Upload a skill. Upload fails if the folder name does not match the skill name.
  - code.claude.com/docs/en/skills: `~/.claude/skills/<name>/SKILL.md` or the project `.claude/skills/`, and `/reload-skills` if a new skill doesn't appear.
- License section is an undecided placeholder ("未定（作者が選んで追加予定）"). Good. CREDITS says that being listed does not mean approval or partnership; it claims no permission. Good.
- character.md template: no personal data. Usable placeholders. Consistent with what SKILL.md reads from it: league for trade, preferences, price-tool preference, item-filter opt-out, spoiler and early-game rules (covered by "運用ルールは character.md に従う"), current build, calculation-environment path.

## Findings

### H1 (med) A useful pitfall section was lost: base items whose Japanese names don't follow the Runeforged/Runemastered pattern
- Files: all 6 `glossary_bases_*.md` (header line 3) now say:
  "`glossary_bases.md`（索引）の詳細ファイル。出典・対応付け・検証・同名注意はそちらを見る。"
- The improver's log says bases_full has "same content there". That is not quite true. orig `glossary_parts/bases_full_2026-12-14.md` lines 54–70 have a section 「## 要確認（転記通り残した食い違い）」 that is not in glossary_bases.md or anywhere else in the release.
  - 6 Runeforged/Runemastered Japanese names don't match the base name plus the prefix, for example "Runeforged Attuned Focus = ルーンフォージの調和のフォーカス（Attuned Focus = 調律のフォーカス）" and "Runemastered Fine Bracers = ルーンマスターの針付きの弓籠手".
  - 4 items exist only in a prefixed version.
- Fix: copy that section verbatim into glossary_bases.md as a new 「## 要確認（転記通り残した食い違い）」 after 「## 同名注意」. Also restore the "（下の要確認も参照）" pointer on the 針付きの弓籠手 bullet (glossary_bases.md:86–87).

### H2 (med) The GGG non-affiliation statement is weaker than the one GGG asks for
- README.md line 6 and the last line: "Grinding Gear Games とは関係ありません。"
- CREDITS.md 商標: "Grinding Gear Games とは関係ありません。"
- Problem: this only says "not affiliated". GGG's developer docs ask for "This product isn't affiliated with or endorsed by Grinding Gear Games in any way." Neither file says "not endorsed", and neither has the English sentence.
- Fix: add to both files:
  "このプロジェクトは Grinding Gear Games と提携しておらず、同社に承認・推奨されたものでもありません。"
  and the English line verbatim: "This product isn't affiliated with or endorsed by Grinding Gear Games in any way."

### H3 (med) Another player's account name is in source URLs
- File: `mechanics_detail_stance_1_0_unconfirmed.md` lines 21, 42, 75, 87, 91, 240, 264.
- Quote: "https://pathofcodex.com/poe2/profile/vhongola-4590/conquerors-of-wraeclast/character/vhongolacw"
- Problem: it is public, but it puts a third party's account name and character name into a published repo, seven times. The citation doesn't need the identity.
- Fix (author's choice):
  - (a) Replace each URL with a neutral note, for example "（pathofcodex.com 掲載の他プレイヤーのキャラページのツールチップ転載、2026-12-13取得）".
  - (b) Keep one citation. If keeping is chosen, note it in the release decision.

### M1 (low–med) The improver added a mechanic that has no source
- File: `mechanics_detail_campaign_combat_items_endgame.md:50`
- Quote: "キャラ画面の移動速度ペナルティは、胴と盾の組み合わせで合算される。"
- Problem: the original only said that the author's -2.0% "この系統で説明がつく". Nothing in orig, including the _facts entry `armour_and_shield_movement_speed_penalties`, says the penalties add up.
- Fix: delete the sentence, or hedge it: "胴と盾の両方にペナルティがある（重ね方は未確認）。"

### L1 (low) The uniques row in the coverage table says two different things
- File: `glossary.md` uniques row.
- Quote: "英語名532（日本語名は石板・レリック16件のみ）" next to "16件中15件のみ確認済み".
- Fix: "英語名532（日本語名は石板・レリック16件中15件のみ）".

### L2 (low) README gaps for non-programmers
- README.md 入れ方:
  1. A GitHub "Code → Download ZIP" archive wraps everything in `<repo>-main/`. Uploading it directly will fail. Add one line: 「GitHub の Download ZIP をそのままアップロードせず、中の `poe2-japanese` フォルダだけを zip にし直す」.
  2. "Team / Enterprise プランでは、組織の管理者がスキルを許可している必要があります" is a little off. Per the docs, Team has skills on by default. Enterprise owners must turn on code execution and Skills in Organization settings > Plugins & skills > Policy. Suggest: 「Team / Enterprise では、組織の設定でスキルが無効にされていると使えません（Enterprise は管理者が有効化）」.
  3. Add: on claude.ai, character.md is inside the uploaded zip, so editing it later means zipping and uploading again. In Claude Code you edit the file directly.

### L3 (low) The phrase 「デルタJSON」 is unexplained
- File: `mechanics_detail_stance_1_0_unconfirmed.md:263, 270`.
- Quotes: "デルタJSONの集計は削除52件・改名40件" and "デルタJSONでは…".
- Problem: the tag legend at line 6 now calls it 「公式1.0.0パッチノートから作った変更点データ（非公開）」, but the body still says デルタJSON.
- Fix: replace with 「変更点データ（非公開）」.

### L4 (low) Remaining traces of the author's own character (not private, but Duelist-flavored)
- `mechanics_detail_stance_1_0_unconfirmed.md:297`: "アセンダンシー表示: 武具マスター、エリア: タイタンの洞窟". This is the author's screenshot context. Drop the line or make it neutral.
- `SKILL.md` 鉄則2: "poe.ninja 側の読み違いで、ユーザーの指摘が正しかった". It is a fine anecdote; it could read 「利用者の指摘が正しかった」.
- `character.md` example lines mirror the author's real preferences (Act5 spoilers, early resistances, melee bossing). One example reads as a standing judgment on a third-party tool: "Exiled Exchange 2 は主軸として勧めない". Suggest a neutral example: 「（例: レア装備の価格確認は PoE Overlay II を主に使う）」.
- SKILL.md 手計算の式 and ノード効果 are bleed/Duelist examples. They are generic lessons; keep them. The author may want to add a note that they are examples.

### L5 (low) The CREDITS terms section gives readers an instruction instead of stating the status
- CREDITS.md: "各サイトのデータを再配布してよいかは、公開前・更新時に各サイトの規約を確認してください。"
- Problem: this reads as an instruction to readers and leaves the status unclear. Redistribution permission for transcribed data from InfinityBuilds, metabot and PoE2DB has not been confirmed. That is an open decision for the author before publishing, not something for readers to check.
- Fix: say the status plainly, for example 「転記データの再配布可否は各サイトに未確認です。問題があれば該当データを削除します」. Flag it to the author as a pre-publish decision.

### L6 (low) A grep example assumes the current folder
- File: `glossary.md:5`.
- Quote: "`grep -n '^| Perforate ' glossary_*.md`".
- Problem: on claude.ai the skill lives in its own directory. glossary_supports.md already says 「このファイルのあるディレクトリから」; glossary.md doesn't.
- Fix: add 「（スキルのフォルダで実行）」.

### L7 (low) A character in the description might fail upload validation
- SKILL.md description contains "⇔" and "/".
- The support page lists "invalid characters in the skill name or description" as an upload-failure cause but doesn't list which characters. YAML parses fine.
- Fix: test one upload. If it fails, change "英語⇔日本語" to 「英語と日本語」.

### L8 (low, style) Repeated 「公開版に含めない」 notes
- 「…は公開版に含めない」 now appears in about 12 headers. It is fine, but a reader of the public repo meets it often.
- Optionally define it once in glossary.md and mechanics.md, and shorten the rest to 「（非公開）」.
- glossary_ascendancy_nodes.md:8 ends without 「。」.

### Info
- The Japanese in the edits is natural. No broken sentences found.
- The Exiled Exchange 2 official URL was taken from the original SKILL.md (fake-site section), not invented.
- The Bloodletting note at stance line 245 was added by the improver: 「その後 2026-12-15 のゲーム内確認で +10% は無いと確定」. It agrees with SKILL.md:399 and mechanics.md:129.
- About 18 confirmed unique Japanese names from the InfinityBuilds batches sit in notes/. They could be added to the release later with their sources.

## Prioritized fix list for round 2
1. H1: restore the 要確認（転記通り残した食い違い） section from orig bases_full into glossary_bases.md, and the 針付きの弓籠手 cross-reference.
2. H2: add the full GGG not-affiliated / not-endorsed sentence, in Japanese and the exact English, to README.md and CREDITS.md.
3. H3: replace or limit the pathofcodex third-party profile URLs (7 places). Ask the author to decide.
4. M1: remove or hedge 「合算される」 in mechanics_detail_campaign_combat_items_endgame.md:50.
5. L5: turn the CREDITS redistribution line into a status statement, and raise redistribution permission as a pre-publish decision for the author.
6. L2: README: GitHub Download ZIP warning, Team/Enterprise wording, re-upload after editing character.md.
7. L1, L3, L6: glossary.md uniques row wording; 「デルタJSON」 → 変更点データ; note to run grep in the skill folder.
8. L4, L8, L7: neutralize the leftover author-flavor lines and the tool-judgment example in character.md; optionally de-duplicate the 「公開版に含めない」 notes; test-upload the description with "⇔".

Sources checked: https://support.claude.com/en/articles/12512180-use-skills-in-claude.md , https://code.claude.com/docs/en/skills
