# Round 3 VERIFIER report (final), 2026-12-17

Scope: /tmp/work/repo compared with /tmp/work/repo_before_r3, round3_improver.md, the coordinator edits, and the round 2 fix list. I made small fixes myself (listed in §5). Nothing was published.

## 1. Diff repo_before_r3 → repo

`diff -rq` shows 18 changed files: README, CREDITS, SKILL, modifiers_league, glossary, the 6 bases files, bosses_areas_quests, notables_c, skills_t_z, mechanics, and 3 mechanics_detail files. I read every hunk of `diff -ru` (691 lines).

### Matches round3_improver.md
- **Act 5 areas** (bosses_areas_quests.md, Act 5 table): オリアスの港 / 隠れ場所 / セオポリスのスラム. A note below the table gives the old spellings and the source.
- **6 confirmed terms**: 血塗れ, 砂まみれ, 姿勢崩し, アビサルリッチ, クリティカルウィークネス, アーマー寸断.
  - They replace the English-only or 未確認 wording in mechanics.md (l.20, 42/51, 102, 104, 115, 118, 132, 134), damage (l.82, 241, 404), stance (l.45, 54/58, 130, 167, 170, 264, 273-274) and SKILL.md:403.
  - The invented 「クリティカル弱点」 is gone.
  - The note that poe2db also shows 「断裂されたアーマー」 is there.
  - A 確認済みの用語 block was added to glossary.md. アビサルリッチ is listed below the class table, and the 26 count is unchanged.
- **Engage**: エンレイジ → エンゲージ at stance:99. エンレイジ now appears only in notes that explain it as the old or PoE2DB display: SKILL:333 and :399, glossary:71, stance:99.
- **Other name fixes**: Ziggurat Refuge → ジッグラトの避難所 (mechanics:165, campaign:160) and Embrace the Night → エンブレイスナイト (damage:375). Both names come from the release's own glossary.
- **Item 3**: mechanics.md:3 now reads 「2026-12-14 に独立再検証し」.
- **Item 4**: the counts in the glossary.md Detail Files list are 406 / 603.
- **Item 5**: the Ready Stance caveat is narrowed in 4 places: SKILL:178, mechanics:42 and :99, stance:17.
- **Item 6**:
  - stun 15%未満 / players 10%未満, plus monster multipliers 100% / 33% (mechanics:50, :175; damage §2.8 table, l.231, appendix 3)
  - flammability has its own independent 8 s duration; only the player 4 s is still hedged (mechanics:44, damage:170)
  - electrocute no longer says 要再確認 (mechanics:39, damage:135)
  - the warcry 1.0.0c lines (mechanics §11, campaign §11.2, skills_t_z Whispers row)
  - the Festering Wounds 1.0.0b line (mechanics:118, with the 同名 note against the notable 膿む傷)
  - the 門弟, キタヴァ/キタバ and 調合訳 notes (glossary.md 表記ゆれ, notables_c:27)
- **Item 7**:
  - L1: 。 added
  - L2: 「通常はI/II」
  - L3: header label fixed in all 6 bases files
  - L4: PoE2DB line reworded
  - L5: the Exiled Exchange 2 drawback and the in-game price-check judgment are removed
  - L6: stance:242 「、」 removed and l.266 reordered
  - L7: patchbot.io added to CREDITS
- **CREDITS rewrite**:
  - the content-type breakdown replaces 「要約・整理」
  - a new per-file source table
  - the takedown sentence is merged into the permission sentence
- **README 出典**: one line added on what is verbatim and what is summarised.

### Matches the coordinator edits
- exiledb lag note (SKILL:94)
- いのまる and ゲームエイト URLs (SKILL:95-96)
- Xiletrade official URL (SKILL:273)
- poe.ninja/ja/poe2/builds (SKILL:88)
- the README freshness sentence (README:75)
- the Diamora alias, written as 「Diamora, (the) Song of Death」
- the Lumerius / ルメリアス note below the Act 5 boss table
- 「米国時間2026-12-16、日本時間12-17」 in README, SKILL:30, mechanics:3, stance:17 and modifiers_league:7

### Names re-checked on poe2db.tw/jp today
I picked 3 of the 11 renamed items with `shuf`. All 3 match:

| Page | poe2db says |
|---|---|
| /jp/Broken_Stance | 「姿勢崩し」; 「…軽減前の物理ヒットダメージの20%を自身の強度として蓄積する。」 (the 20% matches too) |
| /jp/The_Hideaway | 「隠れ場所」, Act: 5 |
| /jp/Critical_Weakness | 「クリティカルウィークネス」; 「…合計クリティカル ヒット率を+1%する。」 (the +1% matches too) |

### Damage and invention check
- **No collateral damage.** Every hunk is a targeted replacement. No rows were deleted, and the table structure is intact.
- **Nothing invented.**
  - Every new fact traces to round2_tracker.md (B2, B3, C1, C5, C7, A-notes) or round3_tracker.md (A, B2 notes, D). The round 2 tracker quotes poe2db for the stun 10%/15% rule, the monster multipliers and the independent flammability duration. B2/B3 quote the 1.0.0c and 1.0.0b warcry and Festering Wounds lines.
  - The CREDITS per-file table restates the file headers. It makes no new claims.
- **Small issue I fixed:**
  - The Diamora alias as written, 「Diamora, (the) Song of Death」, breaks an exact search for "Diamora, the Song of Death".
  - The hotfix date 「ホットフィックス（2026-12-17）」 sat next to the new US/JST pair, but the hotfix went out at 02:52 UTC, which is still 12-16 in US time.
  - See §5 for both fixes.

## 2. Round 2 fix list, items 2–7

| # | Done | Evidence |
|---|---|---|
| 2 Name fixes (3 areas, 6 terms, エンレイジ) | **Yes** | bosses_areas_quests Act 5 table; glossary.md 確認済みの用語; grep finds オリアス港 / テオポリス / 隠れ家 / クリティカル弱点 only in the correction note. There are 0 places where one of the 6 terms is followed by 未確認. |
| 3 mechanics.md:3 「同日」 | **Yes** | 「2026-12-14 に独立再検証し」 |
| 4 glossary.md counts | **Yes** | l.120-121: 406件（全件に効果要約） and 603件（通常486…原石一覧外27、リネージュ90） |
| 5 Ready Stance caveat narrowed | **Yes** | SKILL:178, mechanics:42/:99, stance:17. Each says the skill numbers come from the tooltip, and that consumption and 血塗れ/砂まみれ need a recheck. |
| 6 Other mechanics and aliases | **Yes** (Weapon Set III left out on purpose, which the improver logged) | stun, ignite, electrocute, warcry, Festering Wounds, 門弟, キタバ, 調合訳: see §1 |
| 7 L1–L7 (and L8) | **Yes** | L1–L7: see §1. L8: the outdated 「公開前に作者が判断します」 sentence is replaced by a stable one. |

Item 1, the licensing decision, belongs to the author. The CREDITS wording is now honest.

## 3. Final release gate

I ran it with `python3 -I /tmp/work/scripts/r3v_gate.py /tmp/work/repo`, after my fixes.

| Check | Result | Evidence |
|---|---|---|
| Personal-info grep | **PASS** | Patterns, all case-insensitive: kaneta, nikun, nikuzure, 5666, workspace, poe2brain, custom-skills, vhongola, /home/, Users, muse.read, C:\\, デルタJSON, email regex, poe.ninja/…profile. Only one hit, the template `character.md:17` `https://poe.ninja/poe2/profile/<アカウント名>/<リーグ>/character/<キャラ名>`. |
| SKILL.md frontmatter | **PASS** | yaml.safe_load OK. Keys are name and description. name = `poe2-japanese` = folder name. description is 285 chars (≤1024) and has no `<` or `>`. |
| Relative references in every .md | **PASS** | All markdown links, backticked `*.md` paths, bare `data/…md` paths and globs resolve. The only "unresolved" one is README `~/.claude/skills/poe2-japanese/character.md`, an install path, which is expected. |
| README 中身 list matches actual files | **PASS** | Every one of the 57 files matches README, CREDITS, poe2-japanese/{SKILL,character,glossary,mechanics}.md, glossary_*.md, mechanics_detail_*.md or data/*.md. Nothing is left unmatched. SKILL.md ファイル構成 agrees. |
| All names ASCII | **PASS** | 0 non-ASCII file or folder names |
| No empty dirs, hidden files or scripts | **PASS** | 0 empty dirs, 0 dotfiles, 0 non-.md files, 0 CR line endings, 0 shebangs |
| GGG disclaimer, JP + EN | **PASS** | README:6-7 and :94-96 (the EN sentence appears twice). CREDITS 商標 (JP + exact EN sentence). |
| License | **PASS** (placeholder) | README 「未定（作者が選んで追加予定）。」. No LICENSE file. |
| CREDITS does not claim permission | **PASS** | No 許可を得 wording. CREDITS:10 says the listing ≠ endorsement. CREDITS:70: 「InfinityBuilds・metabot.gg・PoE2DB から写したデータの再配布許可は確認していません。権利者から要望があれば該当部分を削除します。」 |
| Size and count | **INFO** | **57 files** (README, CREDITS, 55 in poe2-japanese/, of which 6 are in data/). **1,099,071 bytes** (about 1.05 MB uncompressed). |

## 4. README read as a non-programmer who can't read English

The README reads naturally overall. The order is: what it is, the disclaimer, what it does, contents, install, character.md, limits, sources, license.

Small items I fixed:
- l.44: the help page title 「Use skills in Claude」 had no explanation, so I added 「（スキルの使い方を説明した英語のページ。support.claude.com）」. A Japanese reader now knows what the page is and that it is in English.
- l.75: the hotfix date now says 日本時間, so it isn't read as US time next to the new US/JST pair.

Left as is, for the author to consider:
- The install steps use English UI labels: Capabilities, Create and edit files, Plugins, Add, Upload plugin, Customize, Skills, Create skill, Upload a skill. These are on-screen labels, so I kept them. If the claude.ai UI shows Japanese labels, the author could add the Japanese label in parentheses after checking the real screen.
- The Claude Code section (l.46-55) uses `~/.claude/...` paths and `/reload-skills`. That fits its audience. `/reload-skills` was checked against the docs in round 1.
- A few slightly technical words remain: 照合 (l.75, l.80) and モッド文 (l.11). Both are understandable in context, and PoE players know モッド.
- l.75 is one long bullet. It reads fine but could be split in two. That is cosmetic.

## 5. Fixes I made (all small; script /tmp/work/scripts/r3v_fixes.py, each replacement asserted to match exactly once)

1. **Hotfix date.** 「＋ホットフィックス（2026-12-17）」 → 「＋ホットフィックス（日本時間2026-12-17）」 in README.md:75, SKILL.md:30 and mechanics.md:3. Reason: 02:52 UTC is still 12-16 in US time, and the new 「米国時間…日本時間…」 pair right before it made the bare date ambiguous.
2. **README help page.** README.md:44 now has the Japanese gloss described in §4.
3. **CREDITS.md いのまる row.** Added the URL that round 3 put in SKILL.md:95: https://innomaroom.hatenablog.com/entry/poe2-guide-keystone
4. **CREDITS.md ツール list.** Added 「Xiletrade https://maxensas.github.io/xiletrade/ — 価格確認ツール」. SKILL.md now introduces Xiletrade with that official URL, and this list is titled 「スキルの中で紹介しているもの」.
5. **glossary_bosses_areas_quests.md, below the Act 4 boss table.** Added a one-line note: 「※ Diamora: 英語表記は "Diamora, Song of Death" と "Diamora, the Song of Death" の両方がある（poe2db.tw/us）。英語で探すときは "Song of Death" で検索する。」 The row 「Diamora, (the) Song of Death」 is unchanged.
6. **Permissions.** Normalised 53 files from 0640 to 0644. Directories are 0755. Reason: 0640 entries in a zip can extract unreadable for other users.

After these fixes I re-ran the gate. All checks pass, with the same results as §3.

## 6. Verdict

**GO for packaging**, meaning zipping /tmp/work/repo for the author.
- Zip the contents of /tmp/work/repo (README.md, CREDITS.md, poe2-japanese/).
- Don't include repo_before_r3, scripts/, reports/ or notes/. All of these sit outside repo/.

**Publishing is NOT cleared.** That is the author's decision, and these points are still open:
1. **Data licensing (blocker for publishing).** InfinityBuilds terms §05 require written permission for bulk copying or database extraction. The release contains:
   - the full base list (1,826 rows)
   - 802 notables from InfinityBuilds
   - about 1,500 near-verbatim effect rows

   The author chooses one of: get permission, re-source the data (client / per-row PoE2DB), or ship names only. CREDITS describes this honestly now. The per-file table shows what a names-only version would touch.
2. **Pick a license** for the author's own text. It is 「未定」 now. Any data license depends on decision 1.
3. **Publishing steps.** The author does these themselves: create the GitHub account and repo, then publish.
4. **Optional content follow-ups:**
   - Ready Stance after 1.0.0c: needs the in-game tooltip.
   - The 5 extra Act 5 quests (round3 tracker B1): add them, or label the table as main quests only.
   - The player 4 s flammability value.
   - Japanese UI labels in the README install steps.
