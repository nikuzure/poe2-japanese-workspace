# Round 2 VERIFIER report (2026-12-17)

Scope: the round 2 improver changes in /tmp/work/repo, checked against orig/, the round 1 tracker and the round 2 tracker. No release files were modified.

## Summary
- **Improver claims:** all 8 verifier fixes and all 7 tracker items in round2_improver.md are present in the files. Wording matches the tracker's findings. Nothing was lost.
- **Collateral damage:** two small wording problems (M1, L1 below).
- **Privacy / structure:** clean.
  - 0 hits for kaneta, nikun, nikuzure, 5666, workspace, poe2brain, custom-skills, vhongola, /home/, Users, muse.read, C:\ and デルタJSON.
  - The only profile URL left is the template placeholder in character.md:17. No email addresses.
  - All names are ASCII. Only .md files. No empty folders, hidden files or CR line endings.
  - Frontmatter is valid YAML: name `poe2-japanese`, description 285 characters, no `<` `>` and no ⇔.
  - Every backticked .md reference resolves. The only false positives are the README install path and the `<…>.txt` filename template.
- **orig vs repo (SKILL.md and mechanics.md):** every changed fact, number or name is explained by the round 1 or round 2 logs. Unlogged items are listed in §3.
- **Round 2 tracker names:** I fetched poe2db.tw/jp myself and confirmed all 9. One extra caveat on Sundered Armour.
- **Licensing blocker:** I read the InfinityBuilds terms §05 myself. It requires written permission for bulk copying, database extraction and scraping. This is still the main pre-publish blocker, and it is the author's decision.

## 1. Round 2 changes vs the round 1 tracker

| Item | Result |
|---|---|
| Exiled Exchange 2 (SKILL.md:427-430) | OK. I re-fetched the FAQ (stored copy 2026-12-17 05:23 UTC). Its question is "Is exiledexchange2.com an official website?", with no hyphen. It says "Any other mirrors are not known to the developer, downloading from them may be unsafe or malicious." The SKILL wording is faithful, and the unverified 「Google最上位」 claim is gone. |
| Reshape socket reset (SKILL.md:288-291, mechanics.md:75, gems_passives_crafting §4.8 l.118-119, stance l.175) | OK. It is worded as the patch says: the **warning** is new in 1.0.0c ("…now warns you that its Socket count will be reduced to 2"). It does not claim the reset itself is new. 「コラプト済みは対象外」 is marked 未確認 in all 4 places. |
| Weapon-set exceptions (SKILL.md:248-251, mechanics.md:80) | OK, and better grounded than the tracker's paraphrase. The tracker said Master at Arms gives "+6 weapon set points"; the improver followed the client text instead. glossary_ascendancy_nodes.md:409 (Manifold Master) reads 「6パッシブスキルポイントが武器セットスキルポイントとなる。武器セットを追加で1獲得する」, and l.247 (Weapon Master) reads 「100パッシブスキルポイントが武器セットスキルポイントとなる」. 武具マスター (glossary.md:35) and ウィッチハンター (glossary.md:54) are in the glossary too. |
| PoE2DB staleness (SKILL.md:333-336, pointer at l.92-93) | OK, verified. poe2db.tw/jp/Engage still has the title 「エンレイジ」 (stored copy 2026-12-17 03:07 UTC). poe2db.tw/jp/Charms says 「チャームスロットの最大数の上限は3である。」, and /us/Charms says "capped at 3". |
| Version stamps (SKILL.md:29, mechanics.md:3, README 注意・限界) | OK: 1.0.0 / client 1.0.0.2, against 1.0.0c (2026-12-16) + hotfix (2026-12-17). See M1 for a side effect in mechanics.md:3. |
| Ready Stance recheck (SKILL.md:178, mechanics.md:42 and :99, stance l.17) | Present. The round 2 tracker suggests narrowing it (see fix list). |
| Essence / armour 90% | OK in SKILL.md:282-283 and :239, mechanics.md:90, gems_passives_crafting l.264. |
| Deep Cuts math (SKILL.md:226-230, mechanics.md:42, damage_ailments_defence l.155) | Correct. My recomputation, with H = hit DPS and B = bleed DPS: (a) if the hit penalty also shrinks the bleed base, the new total is 0.75H + 0.75×1.75B = 0.75H + 1.3125B. That equals H + B when 0.3125B = 0.25H, so B = 0.8H (80%). (b) If it doesn't, the new total is 0.75H + 1.75B, which equals H + B when 0.75B = 0.25H, so B = H/3 (about 33%). Both numbers in the text are right. Format nit: see L1. |

Round 1 verifier fixes:
- **H1 bases section:** copied verbatim. A script confirmed the 731-character section is an exact substring. The 「（下の要確認も参照）」 pointer is restored. See L3 for a label mismatch.
- **H2 GGG statement:** present in README (intro and footer) and CREDITS, in Japanese and in the exact English: "This product isn't affiliated with or endorsed by Grinding Gear Games in any way."
- **H3 third-party profile URLs:** 0 hits for vhongola.
- **M1 movement speed:** hedged.
- **L1–L8:** applied. One exception: 「公開版に含めない」 now remains only as the 2 definitions, in glossary.md:8 and mechanics.md:8. That is as intended.

## 2. Findings

### M1 (low–med) mechanics.md:3: "同日" now points to the wrong date
- Quote: 「確認日: 主に2026-12-14（…）。2026-12-17 時点のゲームは 1.0.0c（2026-12-16）＋ホットフィックス（2026-12-17）で、…照合し直していない。同日に独立再検証し誤り24件を修正…」
- Problem: the new sentence sits between 2026-12-14 and 「同日」. A reader now takes 「同日」 to mean 12-17, but the re-check was done on 12-14.
- Fix: replace 「同日に独立再検証し」 with 「2026-12-14 に独立再検証し」, or move the new sentence after the re-check sentence.

### M2 (low–med) glossary.md Detail Files list has stale counts
- glossary.md:108: 「`glossary_skills.md` — アクティブ＋スピリットスキル380件（効果要約131件、残り名前のみ）」
- glossary.md:109: 「サポートジェム576件」
- Problem: the coverage table in the same file says 406 skills and 603 supports, and every skill row now carries a （要約）. The round 2 tracker flagged this too.
- Fix:
  - l.108: 「406件（全件に効果要約）」
  - l.109: 「603件（通常486＋原石一覧外27＋リネージュ90）」

### M3 (med, pre-publish) CREDITS calls the content a summary, but much of it is verbatim
- CREDITS.md:3 says the content was 「作者が要約・整理したもの」.
- The round 2 tracker (D2) counts about 1,500 rows (about 68k characters) of near-verbatim client effect text: notables, ascendancy nodes, keystones and currency.
- I confirmed the InfinityBuilds terms §05 (infinitybuilds.gg/ja/terms?game=poe2) myself. It requires 書面による許可 for:
  - 「本サイトのコンテンツを大量に複製すること」
  - 「質的または量的に相当なデータベースの部分を抽出または再利用すること」
  - scraping
  - text and data mining
- The release says outright that it copied InfinityBuilds lists in full (「InfinityBuilds掲載分全件」, 「全件転記」).
- This is the author's decision, not an improver fix. Until it is decided:
  - CREDITS should not call everything a summary. For example: 「一部は要約、一部（ノータブル等の効果文）はゲーム内表記の転記」.
  - The author must choose before publishing: get permission, re-source the data, or ship names only.

### L1 (low) SKILL.md:229-230: missing sentence end
- Quote: 「…損益分岐は約33%まで下がる」 followed on the next line by 「出血割合が上がるほど得になる。」
- Problem: in rendered Markdown these run together as 「…下がる出血割合が上がるほど得になる」.
- Fix: add 「。」 after 下がる.

### L2 (low) Weapon-set summary still says "I/II"
- SKILL.md:245 reads 「武器セットI/IIで振り分けを変えられる上限」, while l.249-250 now says Manifold Master adds a third set.
- Fix: 「武器セット（通常はI/II）で…」.

### L3 (low) The bases header label doesn't match the heading
- Line 3 of the 6 glossary_bases_*.md files points to 「要確認（日本語名の食い違い）」.
- The actual heading in glossary_bases.md:89 is 「## 要確認（転記通り残した食い違い）」.
- Fix: use the real heading text, so a search for it finds the section.

### L4 (low) The PoE2DB pitfall line reads ambiguously
- SKILL.md:336: 「PoE2DB だけを根拠に「直さない」」
- Problem: the quotation marks make it ambiguous.
- Fix: 「PoE2DB の表記だけを根拠に対訳表を書き換えない」.

### L5 (low) The author's opinions now read as tool facts
- SKILL.md:272-275 now state as fact:
  - Exiled Exchange 2: 「他人の出品アイテムの詳細は見られないため、レアの価格判断には向かない場面がある」
  - in-game price check: 「モッド条件を絞らないと比較しにくい」
- In orig both were the author's own assessments (「と本人が評価している」). Round 1 neutralised the wording, but neither claim has a source.
- Fix: drop the Exiled Exchange 2 drawback, or mark it as an impression (「作者の使用感」). Keep the tool list neutral.

### L6 (low) Formatting in the stance file
- mechanics_detail_stance_1_0_unconfirmed.md:242: 「…herald-of-blood 、（pathofcodex.com 掲載の…）」 has a stray 、 before the parenthesis.
- l.266: 「（…2026-12-13 時点）、https://guides-factory…」 reads awkwardly.
- Fix: write 「…herald-of-blood （pathofcodex.com…）」 with no 、.

### L7 (low) CREDITS source line for the 1.0.0c patch notes
- CREDITS lists 公式パッチノート（pathofexile2.com）for 1.0.0c.
- Per round 1 and the gems detail file, the 1.0.0c wording was read from secondary mirrors (patchbot.io and others; 「二次サイトの転載で確認」).
- Fix: add patchbot.io to the CREDITS mechanics row.

### L8 (low) Wording that goes stale after publishing
- CREDITS.md: 「公開するかどうか（どのデータを含めるか）は、公開前に作者が判断します。」
- Problem: once the repo is public, this sentence is out of date.
- Fix: replace it with the outcome of the author's decision before publishing. For example: 「再配布の許可は得ていません／○○から許可を得ました」.

### Info
- Leftover エンレイジ at mechanics_detail_stance_1_0_unconfirmed.md:99. It is in the round 2 tracker, not yet applied.
- README:
  - The GGG disclaimer appears exactly, in both languages, at the top and bottom of README and in CREDITS 商標.
  - The install steps are short and consistent. Step 1 (zip only the folder, and the Download ZIP warning) matches the character.md re-zip note.
  - The Japanese reads naturally. Step 4 (the Team/Enterprise note) is a note rather than a step; optional.
- Reshape nit: the patch says "added Support Gem Sockets". Sockets can also come from corruption (+1), not only from a Jeweller's Orb. 「追加したサポートソケット」 would be more exact. Optional.

## 3. orig vs repo diff: changes in SKILL.md and mechanics.md that no log explains
- None in game facts or numbers.
- Wording-only changes not specifically logged:
  - PoE Overlay 「最新は2026-12-16の1.78.0」 became 「2026-12-16時点の最新は1.78.0」. The meaning is fine; the round 1 tracker gives 1.78.0 as the Dec 16 release.
  - The L5 opinion-to-fact shift above.
- Everything else (lineage 90 confirmed, uniques line, league placeholder, paths, attributions) is covered by round 1.

## 4. Round 2 tracker names, checked independently on poe2db.tw (2026-12-17)

| Term | poe2db result | Verdict |
|---|---|---|
| Oriath Harbour | /jp/Oriath_Harbour title 「オリアスの港」; 「オリアス港」 does not appear | **Confirmed**. Fix glossary_bosses_areas_quests.md:221 |
| Slums of Theopolis | /jp title 「セオポリスのスラム」 (セオ, not テオ; スラム, not スラム街) | **Confirmed**. Fix l.223 |
| The Hideaway | /jp title 「隠れ場所」 | **Confirmed**. Fix l.222 |
| Blood-Soaked | /jp/Ready_Stance: 「…血塗れを消費してブラッドスタンス中であるかのように機能します。」; /us/Ready_Stance: "…will Consume Blood-Soaked…" (parallel sentence) | **Confirmed**. Already used in glossary_supports_tier4.md:21. Note: the stored /jp copy is from 2026-12-13, before 1.0.0c |
| Sand-Ingrained | Same pages: 「…砂まみれを消費して…」 / "Consume Sand-Ingrained" | **Confirmed**. Already in tier4.md:89 |
| Broken Stance | /jp title 「姿勢崩し」; text 「…軽減前の物理ヒットダメージの20%を自身の強度として蓄積する」 | **Confirmed**, and so is the 20% |
| Abyssal Lich | /jp title 「アビサルリッチ」 | **Confirmed** |
| Critical Weakness | /jp title 「クリティカルウィークネス」 | **Confirmed**. Already used in glossary_supports_tier1.md:47 |
| Sundered Armour | /jp title 「アーマー寸断」 (「…完全アーマー破壊状態の敵に付与でき…物理ダメージを追加で25%増加させる」). The same page also has a separate heading 「断裂されたアーマー」 for a different "Sundered Armour" entry | **Confirmed** as アーマー寸断 for the debuff. Add a 同名注意: poe2db also shows 「断裂されたアーマー」 on that page |

Places to update (from the tracker; I checked that they exist):
- mechanics.md:104 and :134
- mechanics_detail_stance:45 (Blood-Soaked/Sand-Ingrained (日本語名未確認))
- mechanics_detail_damage_ailments_defence.md:82 (Critical Weakness（未確認）), :241 (Sundered Armour（未確認）) and :404
- stance:266 (Abyssal Lich 日本語名未確認)

## Prioritized fix list for round 3
1. **(Author decision, blocker)** InfinityBuilds ToS §05 (confirmed) forbids bulk copying or database extraction without written permission. The author must choose one of:
   - get permission
   - re-source the bases and notables from the client or per-row PoE2DB
   - ship names only and link out

   Then fix the CREDITS claim that everything is 「要約・整理」 (M3), and make the CREDITS status line final (L8). Also decide on the ~1,500 verbatim effect rows.
2. Apply the confirmed name fixes:
   - Area names: オリアスの港, セオポリスのスラム, 隠れ場所 (glossary_bosses_areas_quests.md:221-223).
   - Terms: 血塗れ, 砂まみれ, 姿勢崩し, アビサルリッチ, クリティカルウィークネス, アーマー寸断 (plus the 断裂されたアーマー 同名注意). Remove 未確認 at the places listed in §4.
   - Leftover: エンレイジ → エンゲージ at mechanics_detail_stance:99.
3. M1: mechanics.md:3 「同日」 → 「2026-12-14 に」.
4. M2: glossary.md:108-109 counts → 406 (全件要約) / 603.
5. Narrow the Ready Stance caveat as the round 2 tracker suggests (SKILL.md:178, mechanics.md:42/99, stance l.17): Perforate's numbers come from its own tooltip. What needs rechecking is stance consumption and how it interacts with 血塗れ/砂まみれ.
6. Other round 2 tracker items, if in scope:
   - stun 「15%未満」 + players 10%
   - flammability independent 8 s
   - drop 要再確認 on Electrocute
   - Warcry 1.0.0c lines
   - チャユラの門弟 alias, キタヴァ/キタバ note, 天上の調合訳 クライアント表記ママ
7. Small fixes:
   - L1: 。 after 下がる
   - L2: I/II wording
   - L3: bases header label
   - L4: PoE2DB line wording
   - L5: neutralise tool opinions
   - L6: stance punctuation
   - L7: add patchbot.io to CREDITS
