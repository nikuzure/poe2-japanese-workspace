# Round 3 improver log (2026-12-17, final round)

All edits are in /tmp/work/repo. orig/ and notes/ were not changed. Edits were made with /tmp/work/scripts/r3_edits.py plus two small inline `python3 -I` follow-ups; every replacement was asserted to match exactly once. A pre-round copy is at /tmp/work/repo_before_r3 (outside the repo, for diffing only; delete before packaging if not needed). 17 files changed (diff -rq).

No data was deleted. No license was chosen.

## Item 2: confirmed name corrections (source: poe2db.tw/jp, 2026-12-17, per round 2 tracker + verifier)

Area names (glossary_bosses_areas_quests.md, Act 5 table):
- Oriath Harbour: オリアス港 → **オリアスの港**
- The Hideaway: 隠れ家 → **隠れ場所**
- Slums of Theopolis: テオポリスのスラム街 → **セオポリスのスラム**
- Added a note under the table with the source and the old spellings (so a grep for the old names finds the correction).
- The old names appear nowhere else in the release.

Terms, with 未確認 removed and a short source note at the main place in each file:
- **血塗れ (Blood-Soaked) / 砂まみれ (Sand-Ingrained)**:
  - mechanics.md:102 and :132
  - stance:45 and :273
- **姿勢崩し (Broken Stance)**:
  - mechanics.md:104 and :132
  - stance:54 (heading plus source line), :58 and :274; :274 also notes that poe2db says 20%
- **アビサルリッチ (Abyssal Lich)**:
  - mechanics.md:115
  - stance:130 and :264
  - Added to glossary.md under the class table as a separate line. It is not counted in the 26, so no count changes elsewhere. The coverage row says so.
- **クリティカルウィークネス (Critical Weakness)**:
  - mechanics.md:20 and :118
  - damage:82
  - stance:170, which used to say 「クリティカル弱点」, an invented translation, now removed
  - SKILL.md:403
- **アーマー寸断 (Sundered Armour)**:
  - mechanics.md:51
  - damage:241 and :404
  - stance:167
  - Each main place carries the 同英語名 note: poe2db shows a separate heading 「断裂されたアーマー」 on the same page.
- **Lists of unconfirmed names** (mechanics.md:134, stance §9.3):
  - The 6 confirmed terms are removed from the lists.
  - A line now records what was confirmed on 2026-12-17.
- **glossary.md**: a new 「確認済みの用語」 block holds the 6 terms and Engage = エンゲージ. Stance §9.3 says to add terms to the glossary before replacing them in the text, so this follows its own rule.
- **エンレイジ → エンゲージ** at stance:99. The note says PoE2DB JP still shows エンレイジ as of 2026-12-17.
- **Consistency fixes inside the release.** Not on the verifier's list; the tracker flagged them, and the names were already in the release's own glossary:
  - Ziggurat Refuge（未確認）→ ジッグラトの避難所 (mechanics.md:165, campaign:160)
  - Embrace the Night（未確認）→ エンブレイスナイト (damage:375)

Consistency grep after the edits:
- 0 hits for オリアス港, テオポリス, 隠れ家 or クリティカル弱点, except in the correction note.
- エンレイジ remains only in notes that say it is the old or PoE2DB display.
- No 未確認 is left next to any of the 8 English terms.
- Every remaining English mention of these terms is paired with the new Japanese name, or sits in a 「確認済み」 list.
- Existing uses agree:
  - 血塗れ / 砂まみれ in supports tier4
  - クリティカルウィークネス in supports tier1 and ascendancy Bullseye
  - アーマー寸断 in the Sunder skill
  - 姿勢崩し in Vaulting Impact

## Items 3–7
- **3, mechanics.md:3.** 「同日に独立再検証し」 → 「2026-12-14 に独立再検証し」.
- **4, glossary.md Detail Files.**
  - Skills: 406件（全件に効果要約）.
  - Supports: 603件（通常486＝原石ティア順、原石一覧外27、リネージュ90）.
- **5, Ready Stance caveat narrowed** (SKILL.md:178, mechanics.md:42 and :99, stance l.17). It now says:
  - Perforate's numbers come from its own tooltip.
  - What needs rechecking after the 1.0.0c keyword update is whether using a skill consumes (ends) the stance, and how that interacts with 血塗れ／砂まみれ.
- **6, other mechanics.**
  - **Stun:**
    - mechanics.md:50 now reads 15%未満は0%, and for hits taken by players 10%未満.
    - Added the monster multipliers (physical 100% / melee 33% more) so the player 2.25× isn't applied to monsters.
    - damage §2.8 table, the l.231 note and appendix item 3 are updated the same way.
    - The mechanics.md §14 summary is updated too.
    - Source: poe2db.tw/us/Stun.
  - **Ignite** (mechanics.md:44, damage:170): each flammability instance has its own independent 8 s duration (poe2db.tw/us/Ignite, quoted). The ⚠ is resolved. Only the player 4 s is still marked unconfirmed.
  - **Electrocute** 5 s / 2 s: 要再確認 dropped (mechanics.md:39, damage:135). damage:135 cites conquestcapped 2026-12-13.
  - **Warcry 1.0.0c lines** (the warcry topic exists, at mechanics.md:151 and campaign §11.2):
    - attacks that deal no damage are no longer empowered
    - Whispers of the Damned (ウィスパーオブダムド, a warcry) can empower all attacks, including triggered ones
    - Also a one-line note on the Whispers row in glossary_skills_t_z.md.
  - **Festering Wounds 4→8 s (1.0.0b):** one line in mechanics.md §8, next to the existing impale line. It says the Japanese name is unconfirmed, and that it is not the same thing as the notable 膿む傷.
  - **Weapon set III bug fix:** not added. It is optional and the SKILL text doesn't discuss set III passives.
  - **チャユラの門弟:** added as a search alias in glossary.md 表記ゆれ. 信奉者 stays in the table.
  - **キタヴァ / キタバ:** 表記ゆれ note added.
  - **天上の調合訳:** 「クライアント表記ママ・直さない」 note added in glossary.md and on the notables_c row.
- **7, low items.**
  - **L1:** 。 added after 約33%まで下がる.
  - **L2:** 「武器セット（通常はI/II）」.
  - **L3:** header line 3 of the 6 bases files now points to 「要確認（転記通り残した食い違い）」, the real heading.
  - **L4:** SKILL.md now reads 「ゲーム内表示と公式パッチノートを優先する。それらと食い違うときは、PoE2DB の表記だけを根拠に対訳表を書き換えない」.
  - **L5:** the Exiled Exchange 2 drawback and the 「モッド条件を絞らないと比較しにくい」 judgment are removed. The tool list is neutral.
  - **L6:** stray 「、」 at stance:242 removed. stance:266 is reworded so that each value sits next to its source.
  - **L7:** CREDITS mechanics row now includes patchbot.io. It says the 1.0.0b/1.0.0c wording was read via reposts.

## CREDITS honesty (no license chosen, no data removed)
- The 「要約・整理」 claim is replaced with an accurate breakdown:
  - names are taken from the sources as-is
  - skill and support effects are summaries
  - notable, ascendancy-node, keystone and currency effects, mod text and the switchable-notable list are close to the in-game wording
  - mechanics is the author's own write-up
- New table 「ファイルごとの主な出典」: each release glossary/data file → its main sources and content type (names only / summary / effect text / mod text), taken from the file headers. It is meant to support a later names-only or re-sourced version.
- The time-bound sentence is replaced with: 「InfinityBuilds・metabot.gg・PoE2DB から写したデータの再配布許可は確認していません。権利者から要望があれば該当部分を削除します。」 The duplicate takedown bullet was merged into it.
- README 出典 section: one added line says the same thing briefly (names as-is; skill/support effects summarized; notables etc. close to in-game text).

## Final checks
- Frontmatter: valid YAML, name poe2-japanese, description 285 characters.
- All file and folder names are ASCII. Only .md files, no hidden or empty files.
- README 中身 and the SKILL.md ファイル構成 section match the actual files: README, CREDITS, SKILL, character, glossary*, mechanics*, data/.
- Backticked references all resolve. The only false positives are the same 4 as before: the README install paths and the `<…>.txt` template.
- Privacy grep finds 0 hits. Patterns: kaneta, nikun, nikuzure, 5666, workspace, poe2brain, custom-skills, vhongola, /home/, Users/, muse.read, C:\, デルタJSON, email-like strings.
- Version stamps are unchanged and consistent: 1.0.0 / client 1.0.0.2 data, game at 1.0.0c + 2026-12-17 hotfix (SKILL.md, mechanics.md, README).

## Still open (for the author)
- **Licensing decision (blocker, not an improver fix).** InfinityBuilds terms §05 require written permission for bulk copying or database extraction. The release still contains:
  - the full InfinityBuilds base list (1,826 rows)
  - 802 notables taken from InfinityBuilds
  - about 1,500 rows of near-verbatim effect text

  The author chooses: get permission, re-source the data, or ship names only. CREDITS now describes this accurately but makes no decision. The license is still 「未定」.
- **Act 5 quest table** (glossary_bosses_areas_quests.md ~l.309-316): not spot-checked against poe2db. The tracker suggested it after the 3 Act 5 area errors.
- **Ready Stance:** the new 1.0.0c keyword text is still not visible on any mirror. Closing this needs the in-game tooltip.

## Summary
- **Name fixes:** applied the 9 confirmed corrections (3 Act 5 areas; 6 terms with sources and the アーマー寸断／断裂されたアーマー note) and the last エンレイジ. The names are consistent across the release, and the confirmed terms are added to glossary.md.
- **Mechanics fixes:**
  - the date wording
  - the skill and support counts
  - the narrowed Ready Stance caveat
  - stun 15%/10%
  - the independent flammability duration
  - electrocute without 要再確認
  - the 1.0.0c warcry lines and the 1.0.0b Festering Wounds line
  - the aliases and spelling notes
  - all Low items
- **CREDITS:** now states honestly which parts are summaries and which are near-verbatim. It adds a per-file source table and a stable redistribution/takedown sentence. No data was removed and no license was picked.
- **Checks:** all structural and privacy checks pass.
