# Round 3 tracker report (final), 2026-12-17

Scope: freshness, the gaps left by round 2 (Act 5 quests, bosses with a comma in the name), a new random sample of 30 rows, and a liveness check of the URLs in SKILL.md. I only read /tmp/work/repo/poe2-japanese/ and did not edit it. Round 1 and 2 findings are not repeated here.

Tool note: poe2db.tw can't be reached with curl here (the proxy blocks it). WebFetch works, and pages whose slug contains a comma work with `%2C` once the URL has appeared in a search result or on an index page. The quickest route to every boss name was the act index pages, `https://poe2db.tw/jp/Act_1` through `Act_6`, which list each boss with its `%2C` slug.

---

## A. Freshness

| Item | Evidence | URL | Conf. |
|---|---|---|---|
| Latest patch is still **1.0.0c**, posted 2026-12-17 00:42 UTC (09:42 JST). | patchbot: "1.0.0c Patch Notes", metadata "2026-12-17T00:42:02+00:00". No newer article is listed. | https://patchbot.io/games/path-of-exile-2/articles/2746-100c-patch-notes | High |
| Latest hotfix is **1.0.0c Hotfix**, posted 2026-12-17 02:52 UTC (11:52 JST), with a single fix. | "Fixed an instance crash introduced in 1.0.0c." No "1.0.0c Hotfix 2" is linked. It changes no game data. | https://pathofexile.gg/1-0-0c-hotfix | High |
| I found nothing after that 1.0.0c Hotfix. | Searches for "1.0.0c Hotfix 2", "1.0.0d" and "1.0.1" returned nothing for 1.0. | (search) | Med-High (copies cached about 04:45 UTC) |
| No upcoming patch has been announced (no 1.0.1 or 1.0.0d date). | The 1.0.0c notes contain no "future patch", "next patch" or "restart patch" wording. The only pending items are carried over from 1.0.0b (poe-vault tracker): Returning Projectiles "will be adjusted in a restart patch", and Atsak's Sight "will be changed to Ambushing Hits Poison the enemy in a future patch". | https://www.poe-vault.com/poe2/news/path-of-exile-2-1-0-hotfix-tracker | Med |
| Release pace so far: 1.0.0 on 12-11, then 1.0.0 Hotfix 1–9, 1.0.0b with 3 hotfixes, and 1.0.0c with 1 hotfix, all within 6 days. | patchbot list plus the poe-vault tracker | https://patchbot.io/games/path-of-exile-2 | High |

Neither pending item dates the skill directly. Atsak's Sight is only a name/base row (glossary_uniques_local_armour.md:162 `|Atsak's Sight|Veiled Mask|helmet||`), with no effect text, and Returning Projectiles isn't mentioned anywhere.

The date in SKILL.md:30 is a minor issue. It says 「1.0.0c（2026-12-16）＋ホットフィックス（2026-12-17）」. That is correct in US/NZ time, but in JST both releases came out on 2026-12-17. Optional change: 「1.0.0c と 1.0.0c Hotfix（どちらも2026-12-17 日本時間。Hotfix はクラッシュ修正のみ）」.

**Line for the README (proposed):**
> このスキルのデータは PoE2 1.0.0c（2026-12-17）時点。1.0 直後は数日おきにパッチ／ホットフィックスが出ており、数値・名前は次の大型パッチ（予告はまだ無い）で古くなる。ゲーム内表示と公式パッチノートを優先してね。

---

## B. Gaps from round 2

### B1. Act 5 quest table (glossary_bosses_areas_quests.md, 「### Act 5（5）」): 5/5 match

| Row | poe2db.tw/jp | URL |
|---|---|---|
| The Siege of Oriath = オリアス包囲戦 | 「オリアス包囲戦」 (Quest index, Act 5) | https://poe2db.tw/jp/Quest |
| Restoring the Supply = 物資の補充 | Title 「物資の補充」, 「アクト 5」 | https://poe2db.tw/jp/Restoring_the_Supply |
| Dear Veronica = 親愛なるヴェロニカ | Title 「親愛なるヴェロニカ」, 「アクト 5」 | https://poe2db.tw/jp/Dear_Veronica |
| Pleasure and Pain = 喜びと痛み | 「喜びと痛み」 (Quest index, Act 5) | https://poe2db.tw/jp/Quest |
| The Blighted = 荒廃したものたち | Title 「荒廃したものたち」, Optional, Act 5 | https://poe2db.tw/jp/The_Blighted |

Coverage, not an error: the poe2db Quest index also lists these Act 5 quests, which the table doesn't have:
- Plumbing the Depths = 深部の配管工事
- Trarthan Gladiator = トラーサスの剣闘士
- Pinned Down = 雁字搦め
- No Rest for the Blighted = 荒廃に休息はない (a different quest from The Blighted)
- Infiltrating Oriath = オリアス侵入

The index copy is cached from 2026-10-23, so Med confidence for these five.

Note: the 3 Act 5 *area* fixes from round 2 (オリアス港, 隠れ家, テオポリスのスラム街) were **still unapplied** in the candidate when I read it (glossary_bosses_areas_quests.md, Act 5 area table). poe2db's Act_5 page lists 「オリアスの港」「隠れ場所」「セオポリスのスラム」 again: https://poe2db.tw/jp/Act_5 (cached 2026-12-16).

### B2. Bosses whose English name contains a comma: 0 mismatches

I checked every comma-named boss in the boss tables against poe2db JP:
- Act 1: Areagne, Asinia, Draven, Candlemass
- Act 2: Rudja, Balbala, Jamanra ×2, Kabala, Azarian, Iktab, Ekbab, Zalmarath, Tor Gul
- Act 3: Xyclucian, Blackjaw, Zicoatl, Ignagduk, Mektul, Ketzuli, Doryani
- Act 4: Krutog, Diamora, Torvian, Benedictus, Tavakai
- Act 5: Odyg, Ursea, Thrax, Phanos, Caelus, Armando, Siro, Paulius, Nero, Magnus, Lumerius
- Act 6: Asala, Doryani, Tavakai
- League bosses: Valen, Pruvius, Kyros
- Endgame: Xesht, Rattlecage, Zarokh, Atziri, Olroth, Omniphobia

**All 50 Japanese names match exactly.** The 14 Act 5 non-comma bosses match too.

Sources:
- https://poe2db.tw/jp/Act_1, /Act_2, /Act_3, /Act_4 (cached 2026-12-17), /Act_5 (2026-12-16), /Act_6
- https://poe2db.tw/jp/Breach (「一つの我ら、ゼシュト」, slug Xesht%2C_We_That_Are_One)
- https://poe2db.tw/jp/Trial_of_the_Sekhemas (「大地を砕く者、ラトルケージ」「時のザロク」)
- https://poe2db.tw/jp/Atziri%2C_the_Red_Queen (「赤き女王、アッツィリ」)
- https://poe2db.tw/jp/Olroth%2C_Origin_of_the_Fall (「破滅の元凶、オルロス」)
- https://poe2db.tw/jp/Omniphobia%2C_Fear_Manifest (「恐怖の顕現、オムニフォビア」, Act 4 boat-return flag)

Notes (not mismatches):
1. **Lumerius has two client strings.** The boss row reads 「救世主、ルメリウス」 (Lumerius%2C_the_Saviour). The objective text in Square of the Saviour reads 「ユートピアをもたらす者、ルメリアス」 (note ア, not ウ), with no English link. Players may see the objective name, so a one-line alias note would help. Med. https://poe2db.tw/jp/Square_of_the_Saviour
2. **Diamora has two English forms.** poe2db's English Act 4 page uses both "Diamora, the Song of Death" (slug, boss list) and "Diamora, Song of Death" (Singing Caverns table). The glossary has only the second, so an English search for "the Song of Death" misses the row. Low. https://poe2db.tw/us/Act_4
3. **Trarthan is spelled two ways, and both are client spellings, so leave them.** Trarthan Ingenuity = 「トラーサン・インジェニュイティ」 (https://poe2db.tw/jp/Trarthan_Ingenuity) and Trarthan Cannon = 「トラーサスキャノン」 (https://poe2db.tw/jp/Trarthan_Cannon).

---

## C. New random sample: 30 rows, 0 mismatches

**Method.**
- Pool: all table rows of glossary_passives_notables_*.md, glossary_supports_tier1–5.md and glossary_currency.md, which is 1,641 rows. Minus the 26 names checked in round 2, that leaves 1,617.
- Draw: `shuf -n 30 --random-source=<aes-ctr stream, pass "round3seed20261217">`. The sample is in /tmp/r3/sample.txt.
- Checks: the Japanese name on poe2db.tw/jp; the effect lines for notables and currency; the tier and summary content for supports.

**Result: names 30/30 match (0%). Effect text and tiers: 0 mismatches.**

| File | Rows (all match) |
|---|---|
| notables (19) | Adverse Growth 有害な成長, Limitless Pursuit 際限なき追跡, Torturer's Thrill 拷問者の愉悦, Stand Ground 踏ん張り, Overwhelming Strike 圧倒する一撃*, Power Conduction 電気伝導, Warm the Heart 心臓を温めよ, Intense Flames 強烈な炎, Polymathy 博識, Perforation 穿孔, Clean Shot クリーンショット (incl. both ハントレス lines), Melding 融合, Empowering Infusions 強化されたインフュージョン*, Electrifying Daze 感電する眩暈, Invocated Efficiency 発動の効率, Mutewind Agility ミュートウィンドの敏捷さ, Succour 救援, Far Sighted 遠視, Swift Interruption 素早い妨害. Effect lines are verbatim in every case |
| supports (9) | Fire Attunement ファイヤーアチューンメント T1, Vampirism 吸血 T1, Life Leech III ライフリーチ III T5, Verglas 氷晶破壊 T3, Pin 足止め T1, Mark for Death II 死の呪印 II T4, Rageforged I レイジフォージド I T4, Concoct II 出血薬品 II T4, Steadfast I チャネリング中頑強 I T1. Each （要約） matches the client numbers (25%/50%, 6 s, 16%, 2000/1%/6 s, 40%, 憤怒10/35%, 30%/3%, 50%) |
| currency (2) | Blacksmith's Whetstone 鍛冶屋の砥石 (poe2db: 「マーシャル武器の品質を向上させる。」; the repo paraphrases this), Lesser Jeweller's Orb 宝飾職人のオーブ (見習い) (poe2db: 「スキルジェムに3個のサポートジェムソケットをセットする。」; the repo paraphrases this) |

\* Two rows had no stat lines on the JP page, so I checked them elsewhere:
- **Overwhelming Strike.** The current poe2db Thai page gives two lines, 25% crit damage bonus and 30% more stun build-up from crits, which matches the repo. The /us/ stored copy dated 2026-09-26 shows the older 3-line version (15% crit chance / 20% / 20%). So the repo has the 1.0 values. Med-High. https://poe2db.tw/th/Overwhelming_Strike
- **Empowering Infusions.** /us/ says "35% increased Spell Damage if you have consumed an Elemental Infusion Recently", which matches. https://poe2db.tw/us/Empowering_Infusions

Combined with round 2 (1 mismatch in 60 random rows, outside the Act 5 area table), the random error rate across these files is now about **1 in 90 (~1%)**. The known errors cluster in content new in 1.0 (the Act 5 areas).

---

## D. URLs in SKILL.md (日本語ソース, l.86–96; tool notes, l.264–273 and 424–427)

| URL / source (SKILL.md line) | Status today | Note | Conf. |
|---|---|---|---|
| https://poe.ninja/ja/poe2 (l.88) | Live. Canonical is `https://poe.ninja/ja`, the shared PoE1/PoE2 Japanese home | It works, but it lands on a page shared by both games. Linking `https://poe.ninja/ja/poe2/builds` (ビルド/キャラ検索) and `/ja/poe2/passive-skill-tree` is more direct; both are linked from that page. The PoE2 economy path shows league `conquerorsofwraeclast` | High |
| https://poe2db.tw/jp/<英語名> (l.89), example /jp/Slicing_Stance → 斬撃のスタンス | Live, and the example matches (「斬撃のスタンス」) | | High |
| https://exiledb.com (l.94) | Live, PoE2 | The site still states **"Patch 1.0.0, client 1.0.0.2"**, so it hasn't been updated for 1.0.0b/c. Rule 2 (SKILL.md:59–60) says to prefer the database when poe.ninja and the database disagree, so a short caveat is needed | High |
| いのまるの秘密基地 (l.95, no URL) | Live: https://innomaroom.hatenablog.com/entry/poe2-guide-keystone. Title says 「パッチ1.0.0：Conquerors of Wraeclast対応」 and it lists 32 keystones. The support-gem page is still 「パッチ0.5.0」: https://innomaroom.hatenablog.com/entry/poe2-guide-support-gems | Add the URL. The blog says its data is 「PoE2DBの情報を引用・再構成したもの」 and has no reuse policy | High |
| ゲームエイト PoE2 (l.96, no URL) | https://game8.jp/poe2 appears in search as 「PoE2攻略Wiki」. The page itself can't be fetched (robots_disallowed), so I can't confirm the date or contents of the passive list | Add the URL, and keep the 「日付を確認」 caveat | Med |
| https://poe2scout.com (l.264) | Live | Only nav and footer came through, so I couldn't confirm the price-history feature itself | Med |
| https://www.poeoverlay.com/poe2 (l.269) | Live: 「PoE 2 Price Checker & Overlay \| PoE Overlay II」. Downloads go through link.poeoverlay.com | The changelog confirms **1.78.0 = Dec 16, 2026 (latest)**, and the league reminder came in 1.77.0 (Dec 15): "Evaluate now shows a reminder to check your trade league when a new challenge league is available". SKILL.md is accurate. https://www.poeoverlay.com/changelog/poe-overlay-ii | High |
| https://kvan7.github.io/Exiled-Exchange-2/ (l.272, l.426) | Live | The FAQ still says: "No, the only official website is https://kvan7.github.io/Exiled-Exchange-2/ … the official github repo is https://github.com/Kvan7/Exiled-Exchange-2. Any other mirrors are not known to the developer, downloading from them may be unsafe or malicious." SKILL.md:426–429 is accurate. https://kvan7.github.io/Exiled-Exchange-2/faq | High |
| Xiletrade (l.273, no URL) | Official: https://maxensas.github.io/xiletrade (「Xiletrade : PoE & PoE2 Price Check Overlay」) and the repo github.com/maxensas/xiletrade, where downloads come from releases/latest | Add the official URL. This also fits SKILL.md:430's rule 「公式ページ/GitHubだけを案内する」 | High |

**Dead links: none. Redirects: only poe.ninja/ja/poe2, which canonicalises to /ja (cosmetic).**

I also spot-checked two URLs outside SKILL.md. Both are live:
- https://www.poe2way.com/db/skill-gems/ja (glossary_skills.md:35): 「POE2 スキルジェム — 一覧 | POE2WAY」, game 1.0.0.
- https://conquestcapped.com/guides/path-of-exile-2/charges/ (cited 10×): updated 13 Dec 2026, 1.0.

---

## Prioritized fix list (concrete edits)

1. **glossary_bosses_areas_quests.md, Act 5 area table** (still unapplied from round 2):
   - `| Oriath Harbour | オリアス港 |` → `| Oriath Harbour | オリアスの港 |`
   - `| The Hideaway | 隠れ家 |` → `| The Hideaway | 隠れ場所 |`
   - `| Slums of Theopolis | テオポリスのスラム街 |` → `| Slums of Theopolis | セオポリスのスラム |`
2. **SKILL.md:94 (exiledb):** append 「（2026-12-17時点でサイト表示は 1.0.0／クライアント1.0.0.2。1.0.0b/c の変更は未反映のことがある）」.
3. **README:** add the freshness line from section A.
4. **SKILL.md:95–96 and 273, add URLs:**
   - いのまる → `https://innomaroom.hatenablog.com/entry/poe2-guide-keystone` （キーストーンは1.0.0対応、サポートジェム表は0.5.0のまま）
   - ゲームエイト → `https://game8.jp/poe2`
   - Xiletrade → 「（公式 https://maxensas.github.io/xiletrade/ と GitHub maxensas/xiletrade）」
5. **SKILL.md:88:** `https://poe.ninja/ja/poe2` → `https://poe.ninja/ja/poe2/builds` （キャラ検索。パッシブツリーは /ja/poe2/passive-skill-tree）. Optional, since the current URL still works.
6. **glossary_bosses_areas_quests.md, below the Act 5 boss table:** add a note: 「※救世主の広場の目標表示は『ユートピアをもたらす者、ルメリアス』（表記ゆれ。ボス名は救世主、ルメリウス）」.
7. **glossary_bosses_areas_quests.md, Act 4:** `| Diamora, Song of Death |` → `| Diamora, (the) Song of Death |`. Alternatively add the alias "Diamora, the Song of Death".
8. **Optional:**
   - Act 5 quest table header 「Act 5（5）」: either add the 5 extra quests from B1 (深部の配管工事, トラーサスの剣闘士, 雁字搦め, 荒廃に休息はない, オリアス侵入) and update the count line 「クエスト件数: 39行」, or leave the table as main quests only.
   - SKILL.md:30 date: write 1.0.0c and its Hotfix as 2026-12-17 JST, and note the Hotfix is a crash fix only.

No mismatches were found in the 30-row sample, the Act 5 quest table, or the 50 comma-named bosses, so nothing else in those tables needs editing.
