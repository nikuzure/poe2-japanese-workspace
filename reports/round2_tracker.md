# Round 2 – PoE2 INFO TRACKER report (2026-12-17)

Scope: A) Japanese-name spot-check of the glossaries, B) 1.0.0 to 1.0.0c patch changes that touch the skill, C) 10+ numeric claims in mechanics.md, D) InfinityBuilds terms and how much verbatim text the release contains.
Repo read: /tmp/work/repo/poe2-japanese/ (read-only; another agent is editing it, so line numbers may drift slightly).
Access limits:
- poe2db.tw can't be reached with curl (proxy 403), so every check used WebFetch. Several WebFetch results are cached copies; their retrieval dates are noted where they matter.
- poe2db pages whose English name contains a comma (e.g. "Xesht, We That Are One", "Siro, …", "Odyg, …", "Lumerius, …", "Caelus, …") failed to load, so those rows are unchecked.
- poe.ninja/ja is rendered by JavaScript, so its class names couldn't be read.

---

## A. Glossary spot-check (Japanese names vs poe2db.tw/jp/<English_Name>)

### A1. Random sample

**Method.** I pooled every table row from glossary_skills_*, supports_*, passives_notables_*, passives_keystones, ascendancy_nodes, currency, bases_*, and bosses_areas_quests: 4,556 rows. I drew 42 rows with a seeded `random.sample`. Base-item rows are over-represented, as they are in the pool. I added 18 rows from a second draw focused on skills, currency, bosses and keystones. After finding a mismatch in the Act 5 area table, I checked that table in full plus some Act 5/6 neighbours: 34 more rows.

**Result.** 94 rows checked, 3 mismatches, all in one table.
- Random rows: **0 / 42** in the first draw, **1 / 60** including the second draw (1.7%).
- Act 5 area table: **3 / 18** wrong (17%).
- Act 6 areas: 6 / 6 OK. Act 5 bosses: 3 / 3 OK. Act 1–4 areas: 5 / 5 OK. Currency: 4 / 4 OK.

Rows that matched poe2db JP exactly:
- **Bases:** Runeforged Layered Gauntlets, Runeforged Knight Armour, Leather Vest, Runeforged Wolfskin Mantle, Engraved Crest Shield, Runemastered Aberrant Sledge, Runemastered Studded Boots, Akoyan Club, Recurve Bow, Tawhoan Tower Shield, Golden Flame, Knightly Mitts, Arched Greataxe, Wrapped Sandals, Regalia Longsword, Runeforged Firm Bracers, Fists of Stone
- **Notables:** Dangerous Blossom, Ramako's Solstice, Martial Artistry, Chillproof, Investing Energies, Primed to Explode, Prolonged Fury, Exposed to the Inferno, Seeing Stars, Celestial Concoction
- **Ascendancy nodes:** Lead the Crusade, Esteemed Mentor, Footprints in the Sand, Dedication to Kitava, Shattering Concoction (= 粉砕の混合物 on poe2db.tw/jp/Pathfinder; the bare /jp/Shattering_Concoction page is the granted *skill*, シャッタリングコンコクション)
- **Supports:** Viridi's Lead, Precision I, Zenith II, Ice Bite I, Poison Spores, Delayed Reaction, Rally, Mysticism I, Charge Inhibitor, Refraction II, Splinter Totem I, Practiced Combo
- **Skills:** Fragmentation Rounds, Fire Trap, Overwhelming Presence, Dread Banner, Mortar Cannon, Living Bomb, Cast on Shock, Inevitable Agony, Gladiator's Prowess
- **Keystones:** Crimson Assault, Mind Over Matter
- **Currency:** Perfect Orb of Augmentation, Exalted Orb, Orb of Annulment, Divine Orb
- **Bosses and areas:** Freythorn, The Bloated Miller, Tavakai the Chieftain, Temple of Kopec, Infested Barrens, The Matlan Waterways, The Lost City, Doryani's Dream; Act 5: The Cisterns, Plaza of Patrons, The Grand Arena, Eternal Pantheon, The Hallowed Tombs, Blighted Crypt, Gardens of Cecilia, Fallen Estates, Den of Pleasure, Estate of the High Templar, The Undercroft, Cradle of the Nine, The Procession Hall, Noble Terraces, Square of the Saviour, The Vermin Lord, The Profane Colossus, Heart of the Blight; Act 6: All That Remains, Corrupted Expanse, Asala's Dream, Domain of the Beast, Nexus of Nightmare, The Ziggurat Refuge

### A2. Mismatches (all in glossary_bosses_areas_quests.md, Act 5 area table, ~lines 220–223)

| Row | File says | poe2db.tw/jp says | URL | Conf. |
|---|---|---|---|---|
| Oriath Harbour | `\| Oriath Harbour \| オリアス港 \|` | **オリアスの港** (title, heading, and waypoint label; "Id: G5_1", Act 5, area Lv54). The string "オリアス港" appears nowhere on the page | https://poe2db.tw/jp/Oriath_Harbour | High |
| Slums of Theopolis | `\| Slums of Theopolis \| テオポリスのスラム街 \|` | **セオポリスのスラム**. The repo's own notables also use セオポリス (glossary_passives_notables_c.md: Champion of Theopolis = セオポリスの覇者), so the テオ spelling is inconsistent inside the release too | https://poe2db.tw/jp/Slums_of_Theopolis | High |
| The Hideaway | `\| The Hideaway \| 隠れ家 \|` | **隠れ場所** | https://poe2db.tw/jp/The_Hideaway | High |

The pattern points to the Act 5 area names (new in 1.0) coming from a non-client source such as a guide translation. The other 15 rows of the table do match.

**Fix:** correct the 3 rows. The rest of the Act 5 table is now fully verified. Also re-check the Act 5 *quest* table (lines ~309–316), which I didn't check.

### A3. Ascendancy class names (glossary.md lines 31–60, all 26)

**All 26 match poe2db JP.**
- 21 matched the class list on https://poe2db.tw/jp/Ascendancy_class (cached copy 2026-10-06).
- The 1.0 classes were checked on their own pages: 武具マスター (/jp/Master_at_Arms), ナイト (/jp/Knight), アサシン (/jp/Assassin), インフィルトレイター (/jp/Infiltrator).

One caveat, Acolyte of Chayula:
- glossary has **チャユラの信奉者**. That is the title of https://poe2db.tw/jp/Acolyte_of_Chayula, and it is used in the class table of gamerch's 2026-12-12 build page (https://gamerch.com/poe2/1017814).
- poe2db's Ascendancy_class list (cached 2026-10-06) and the *title* of gamerch's class page (https://gamerch.com/poe2/889017, updated 2026-12-14) say **チャユラの門弟**.
- So both renderings are in circulation. Keep 信奉者 but add 門弟 as a search alias. Med.

Abyssal Lich, which mechanics.md:115/132/134 lists as 日本語名未確認, is **アビサルリッチ** (https://poe2db.tw/jp/Abyssal_Lich). High.

### A4. Other name notes found along the way (not errors in the sample)

1. **Celestial Concoction = 天上の調合訳** (glossary_passives_notables_c.md:27). This matches poe2db JP exactly, but "調合訳" looks like a client typo (most likely 調合薬). Keep it as-is, since that is what the client shows, and add a short "※クライアント表記ママ" note so nobody "fixes" it. Med.
2. **Kitava spelling differs inside the client**: class キタヴァの鍛冶屋 vs node Dedication to Kitava = キタバへの捧げもの. Both match poe2db. Worth a 表記ゆれ note in glossary.md so a search for キタヴァ also tries キタバ. High.
3. **Leftover wrong name: mechanics_detail_stance_1_0_unconfirmed.md:99** still says `パリィ消費（エンレイジ Engage 等）`. Per 1.0.0c ("Fixed a bug where エンゲージ was incorrectly displaying as エンレイジ in Japanese clients."), this should be エンゲージ. SKILL.md:334/400 are already fixed. High.
4. These "日本語名未確認" terms now have poe2db JP names:

| Term | Japanese | Source |
|---|---|---|
| Blood-Soaked | **血塗れ** | https://poe2db.tw/jp/Ready_Stance: 「ブラッドスタンス中でない場合、ブラッドスタンス中に使用すると追加効果を得るスキルは、血塗れを消費してブラッドスタンス中であるかのように機能します。」 |
| Sand-Ingrained | **砂まみれ** | Same page, same wording. The repo already uses both words in glossary_supports_tier4.md (Blood Reave, Sand and Death) |
| Broken Stance | **姿勢崩し** | https://poe2db.tw/jp/Broken_Stance: 「…軽減前の物理ヒットダメージの20%を自身の強度として蓄積する」, which also confirms the 20% |
| Critical Weakness | **クリティカルウィークネス** | https://poe2db.tw/jp/Critical_Weakness |
| Sundered Armour | **アーマー寸断** | https://poe2db.tw/jp/Sundered_Armour |
| The Ziggurat Refuge | **ジッグラトの避難所** | Already in glossary_bosses_areas_quests.md:251, but mechanics.md:165 and mechanics_detail_campaign_combat_items_endgame.md:160 still say "Ziggurat Refuge（未確認）". Internal inconsistency |
| Embrace the Night | **エンブレイスナイト** | Already in glossary_passives_keystones.md:22, but mechanics_detail_damage_ailments_defence.md:375 says "Embrace the Night（未確認）". If 未確認 refers to the Spirit-0 claim rather than the name, reword it |

   These affect mechanics.md:104/134 and mechanics_detail_stance_1_0_unconfirmed.md:45/54/273/274/285. High (poe2db JP; these pages had no cached date shown).

---

## B. 1.0.0 → 1.0.0c changes that touch SKILL.md / mechanics*

Sources:
- patchbot.io verbatim mirrors of 1.0.0 Hotfix 8 (12-13), Hotfix 9 (12-14), 1.0.0b restartless (12-14), 1.0.0b Hotfix (12-15), Hotfix 2 (12-15), Hotfix 3 (12-15), 1.0.0c (12-16).
- No "1.0.0a" article exists on patchbot; 1.0.0b follows the 1.0.0 hotfix series.
- URLs: https://patchbot.io/games/path-of-exile-2/articles/2746-100c-patch-notes , …/2684-100b-patch-notes-restartless , …/2687-100b-hotfix , …/2691-100b-hotfix-2 , …/2715-100b-hotfix-3 , …/2679-100-hotfix-9 , …/2678-100-hotfix-8.

Already handled in the repo (no action, confirming):
- Engage/エンゲージ (except mechanics_detail_stance:99, see A4).
- Reshape socket reset to 2 (mechanics.md §4).
- Sanguar renames and Blood Marked leech 1%→30% (glossary_modifiers.md, data/modifiers_league.md).
- The 1.0.0c caveat on the stances (SKILL.md:178, mechanics.md §7, mechanics_detail_stance §7.1).

Not yet reflected, or worth a line:

| # | Patch line (quoted) | Touches | Action | Conf. |
|---|---|---|---|---|
| B1 | 1.0.0c: "Updated the Ready Stance Keyword to clarify behaviour surrounding Blood and Sand Stance consumption for Skills." | SKILL.md:174-181 (Perforate), mechanics.md §7, mechanics_detail_stance §7.1 | See B-detail below | Med |
| B2 | 1.0.0c: "Attacks that do not deal damage will no longer be empowered by Warcries." and "Whispers of the Damned can now empower all attacks, including triggered attacks." | mechanics_detail_campaign_combat_items_endgame.md:80 (warcries empower "以降の近接アタック数回"); glossary_skills_t_z.md:59 | Add: attacks that deal no damage don't consume an empower (1.0.0c); Whispers of the Damned empowers *all* attacks incl. triggered. Note it is tagged **Warcry** (poe2db.tw/us/Whispers_of_the_Damned: "Tags: Warcry, AoE, Chaos, Duration, Nova"). The glossary summary (「…呪詛を囁く」) doesn't say it is a warcry | High |
| B3 | 1.0.0b: "The Festering Wounds debuff inflicted by extracting Impale from Poisoned enemies now lasts 8 seconds (previously 4 seconds)." | Not in repo as a debuff. The notable "Festering Wounds / 膿む傷" is a different thing | Optional. Add only if impale/poison is discussed; mark it 同名注意 (notable vs debuff) | High |
| B4 | 1.0.0c: "Quality on Explosive Shots is now 0-20% more Reload Speed, previously 0-30% more Ignite Magnitude." | glossary_skills_c_e.md:87 ("Explosive Shot", no quality text) | No conflict. Note: the patch says "Explosive Shot**s**" | Med |
| B5 | 1.0.0c: "Fixed a bug where Living Bomb …never explode[d]" / "Keeper of the Flame had approximately half the attack speed" / "Pathfinder's Path Seeker Passive Skill was not functioning" / "Blood Mage's Exsanguinate Skill had an Intelligence requirement" / "Volcano would channel slower than intended" | Glossary rows only (Living Bomb, Path Seeker, Exsanguinate, Volcano) | No conflict. Useful only as "1.0.0c 前の検証値は古い" hints | High |
| B6 | 1.0.0c: Desert Adept atlas notable now "Rare Monster Packs in Desert Areas have a 15% increased chance to have an Additional Rare Monster" | Not in repo | None | High |
| B7 | 1.0.0b Hotfix 2: "Fixed a bug where some passive skills would not function or could become unallocated when assigned to weapon set III." | Round 1 asked for the Master at Arms 3rd weapon set exception | If that line was added, append "(weapon set III の不具合は 1.0.0b Hotfix 2 で修正)". Optional | High |
| B8 | 1.0.0 Hotfix 9 / 1.0.0b: "Fixed a bug where Fragmentation Rounds could cause more Freeze consumption explosions than intended." | glossary_skills_f_h.md (Fragmentation Rounds) | None | High |

No 1.0.0a/b/c line changes any of these: the ailment base numbers, stun rules, ES recharge, spirit totals, the waystone/atlas basics, or any support/keystone number quoted in SKILL.md.

**B-detail: what the Ready Stance keyword update means**
- **The new wording isn't online yet.** Every mirror I could read still shows the pre-1.0.0c keyword:
  - metaroad.gg: https://metaroad.gg/poe2/database/keywords/ready-stance
  - DaOpa: https://gamingwithdaopa.ellatha.com/poe2/keywords/readystance/
  - poe2db: https://poe2db.tw/us/Ready_Stance , cached 2026-12-16 05:11 UTC, i.e. before or around the patch
  - The text they show: "The Skill that places you in Ready Stance may also be able to place you in Blood Stance or Sand Stance, which grant even more powerful effects to specific Skills. These stances otherwise function identically to, and count as, Ready Stance. Using a Skill normally breaks you out of Ready Stance, but Warcries and Marks maintain Ready Stance when used."
  - poe2db JP's keyword entry is only the short 「武器を構えレディスタンス状態になっている」.
- **What the clarification most likely affects:**
  - Whether using a skill that has Blood/Sand-stance effects *consumes* the stance (you drop out of it), and how that interacts with consuming 血塗れ/砂まみれ (Blood-Soaked/Sand-Ingrained) when you are *not* in the stance.
  - It is labelled a keyword-text update ("clarify"), not a balance change. That suggests behaviour didn't change, only the description.
- **For Perforate (SKILL.md:174-181):** the numeric and skill-specific facts come from Perforate's own tooltip and should be unaffected: drill +400% bleed magnitude, Ready → instant drill, Blood → Blood Nova on first hit per enemy, Sand → Sand Disc, 3.2 m, 0.15 s, quality +5%.
  - The current caveat sits right after the Blood/Sand sentence and reads as if the Perforate numbers were in doubt.
  - **Suggest narrowing it:** 「1.0.0c でレディスタンスのキーワード説明（ブラッド／サンドスタンスの消費）が更新。パーフォレイト自体の数値は影響しない見込みだが、スタンスが使用で消費されるか・血塗れ/砂まみれとの関係はゲーム内キーワードで再確認」.
  - Same treatment for mechanics.md §7 and mechanics_detail_stance §7.1. Their sentence "スキルを使うと通常はスタンスが解ける。例外はウォークライとマーク" matches the pre-1.0.0c keyword and is probably still right.
- **The only way to close this:** hover the keyword in the 1.0.0c client (Japanese UI), or wait for poe2db to re-cache. Med.

---

## C. mechanics.md numeric spot-checks (11 claims)

| # | mechanics.md claim (line) | Source says | URL | Verdict / Conf. |
|---|---|---|---|---|
| C1 | Ignite 20%/s, 5 s; flammability 1% per 5% of threshold; non-hit ignite needs 50%; "フラマビリティ持続はモンスター8秒／プレイヤー4秒（⚠独立か更新か資料間で食い違う）" (l.44/45) | poe2db: "20% of the Fire damage dealt by the Hit"; "lasts for 5 seconds by default"; "1% chance … for every 5% of the target's Ailment Threshold dealt as Fire damage"; "only Ignite once the total Flammability … reaches 50%"; **"Each instance of Flammability has its own independent duration, lasting 8 seconds by default."** | https://poe2db.tw/us/Ignite (cached 12-15) | Numbers correct. **Resolves the ⚠: independent durations.** The player 4 s value isn't on poe2db; keep it hedged. High |
| C2 | Shock fixed 20% increased damage taken; monsters 8 s / players 4 s (l.44/47) | conquestcapped (12-13, 1.0): "A Shocked target takes 20% increased damage from all sources", 8 s enemies / 4 s players. poe2db 0.3.0 note: "Shock now lasts 8 seconds on non-players by default … still lasts 4 seconds on players." | https://conquestcapped.com/guides/path-of-exile-2/ailments/ ; https://poe2db.tw/us/Shock | Correct. High |
| C3 | Chill 30–50%, below 30% discarded; non-player 8 s / player 2 s (l.44/48) | poe2db: "a minimum of 30%", "Chills smaller than 30% will be ignored", "a default maximum of 50%", "lasts 2 seconds on players or 8 seconds on non-players" | https://poe2db.tw/us/Chill (12-16) | Correct. (The rarity "less" 15/30/50 isn't on poe2db's Chill page; unverified.) High |
| C4 | Freeze enemies 4 s / players 2 s (l.44) | conquestcapped (12-13): "Freeze lasts 4 seconds on monsters and 2 seconds on players." poe2db 1.0.0: freeze/pin consumable multiple times (rare 2, unique 3), matching l.49 | conquestcapped ailments ; https://poe2db.tw/us/Freeze | Correct. High |
| C5 | Electrocute enemies 5 s / players 2 s **（要再確認）** (l.44) | conquestcapped (12-13, 1.0): "cannot move or act for 5 seconds (2 seconds on players)" | conquestcapped ailments | Correct. Can drop 要再確認 (or say "1出典＋conquestcapped 12-13"). Med-High |
| C6 | Poison 20%/s of phys+chaos, 4 s (l.44) | conquestcapped: 20% of combined phys+chaos as chaos/s; 4 s both | conquestcapped ailments | Correct. High |
| C7 | Light stun: "基礎確率＝ヒット÷スタン閾値、15%以下は0%。10%とする旧記述あり"; physical & melee each 50% more (2.25×) (l.50) | poe2db: general rule "Chances lower than 15% are treated as 0%"; **under Player Stun Threshold: "A Stun chance of less than 10% is treated as 0%."** Players: "Player Physical damage and Melee Damage each have 50% more Light Stun chance and Heavy Stun buildup." Monsters: 100% more (phys) / 33% more (melee). "Your base Stun Threshold is equal to your maximum Life." | https://poe2db.tw/us/Stun (12-16) | Mostly correct, two refinements. (a) The 10% isn't an "old statement": it is the cutoff for hits *against players*; 15% is the general/monster-side rule. (b) Write 未満, not 以下 ("lower than"). (c) Optionally add the monster multipliers 100%/33% so nobody applies 2.25× to monster hits. High |
| C8 | ES recharge starts 4.0 s after loss, 12.5%/s (l.62) | poe2db: "Lost Energy Shield will start Recharging at a rate of 12.5% per second after a base delay of 4 seconds." conquestcapped (12-13): "4 seconds" after losing ES or Life, "12.5% of maximum ES per second"; faster start: delay = 400/(100+faster start) | https://poe2db.tw/us/Energy_Shield_Recharge ; https://conquestcapped.com/guides/path-of-exile-2/defences/ | Correct. Could add "ライフを失っても遅延がリセット" (conquestcapped). High |
| C9 | Evasion cap 95%; Deflection prevents 40% by default, cap 95% (l.58/59) | conquestcapped (12-13): "your chance to evade can never exceed 95%"; "A deflected hit has 40% of its damage prevented by default"; formula "capped at 95%". poe2db/Deflect: "preventing 40% of the damage". poe2db/Deflection: "Gain Deflection Rating equal to 8% of Evasion Rating" (a modifier, not a base rule) | conquestcapped defences ; https://poe2db.tw/us/Deflect | Correct. The deflect *formula* in mechanics.md has no second source (poe2db gives none). Keep it attributed. Med-High |
| C10 | Spirit: base 0 + campaign 100 + Uhtred's Boon +10 = 110 (l.65) | poe2db: Gembloom Skull +30, Gemrot Skull +30, Gemcrust Skull +40 ("Grants +40 to Maximum Spirit"), Uhtred's Boon "Grants +10 to Maximum Spirit" | https://poe2db.tw/us/Spirit (12-16) | Correct (30+30+40+10). High |
| C11 | Culling thresholds 35/20/10/5 by rarity (l.117) | poe2db: "kill Normal enemies if their life is at 35% or below … Magic … 20% … Rare at 10% … Unique at 5%" | https://poe2db.tw/us/Culling_Strike (cached 2026-10-26, pre-1.0) | Matches. Note the cache predates 1.0; no 1.0 change was found. Med |
| C12 | Atlas core 75 points; league pinnacles 3 (not 6) (l.122) | poe-vault: "requires just 75 Atlas Passive Points"; "League Pinnacle Bosses now award 3 Atlas Passive Points … (previously 6)" | https://www.poe-vault.com/poe2/news/path-of-exile-2-patch-1-0-rebuilds-the-atlas-tree-and-changes-endgame-progression | Correct. High |
| C13 | Waystone revives 0–1 mods→5 … 6→0 (l.166); tiers 1–16, area level 64+tier (l.165) | gamertagmythras endgame guide (12-12, 1.0): T1 = 65 … T16 = 80 (correct). On revives it says the poe2wiki table "could not be confirmed with a second source" and doesn't print it | https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-endgame-guide | Tiers/levels correct. **The revive table still rests on poe2wiki + Game8 only.** The existing ⚠ is right; keep it. Med |

---

## D. Licensing follow-up

### D1. InfinityBuilds terms

Source: InfinityBuilds 利用規約, https://infinitybuilds.gg/ja/terms?game=poe2 (linked from the poe2.infinitybuilds.gg/ja footer), 「最終更新: 2026年12月3日」. Quotes below are verbatim Japanese.

- **§03 Ownership.**
  - 「本サイトの画像およびデザインは、Infinity Team とそのクリエイターが制作したものです。」「これらは著作権により保護され」.
  - The database is also claimed under **French database-maker rights** (Code de la propriété intellectuelle, Art. L341-1 et seq.; this is the EU sui generis database right).
  - 「Diablo IV および Path of Exile 2 の名称、データおよびアートは、それぞれ Blizzard Entertainment および Grinding Gear Games に帰属します。」
- **§04 Allowed without asking:**
  - 「個人的な目的でコンテンツを閲覧し利用すること。」
  - 「InfinityBuilds を出典として明示し、引用元のページへのリンクを示すことを条件に、コンテンツの短い一部を引用すること。」
- **§05 Prohibited without prior written permission:**
  - 「本サイトのコンテンツを大量に複製すること。」
  - 「当サイトのビルド、ガイド、ティアリストまたは翻訳の全部または相当部分を、他のウェブサイト、アプリまたはサービスで再公開すること。」
  - 「質的または量的に相当なデータベースの部分を抽出または再利用すること。」
  - Scraping: 「ボット、スクレイパー、クローラーその他の自動化された手段を用いて、本サイトのページ、データファイルまたは API の応答を収集すること。」 (search engines that respect robots.txt are excepted).
  - 「AI モデルの学習目的を含む、テキストおよびデータマイニング。」 (they expressly reserve this right).
- **Credits page** (https://poe2.infinitybuilds.gg/ja/credits):
  - Data sources named: GGG ("公開されているパッシブツリー、あらゆるアイテムとジェムの裏にあるデータ"), NeverSink, poe2scout.
  - No reuse licence. 「InfinityBuilds はファンサイトです。」

**What this means for the release:**
- The repo says outright that it copied InfinityBuilds lists *in full*:
  - glossary.md:22 「1,826（InfinityBuilds掲載分）…全件」
  - glossary_bases.md:52 「1,826行（InfinityBuilds掲載分全件）」
  - glossary_passives.md:50-51 「InfinityBuilds JP（poe2.infinitybuilds.gg/ja/database/passives）全件転記」
  - glossary.md:102 mentions InfinityBuilds-derived mojibake in the notable effects.
- That is squarely what §05 prohibits ("大量に複製", "相当なデータベースの部分を抽出または再利用"), and it was presumably also done for the TDM/AI purposes they reserve. **A credit line is not enough under these terms. §04 only covers short quotes.**
- Counter-point: §03 itself says the game names and data belong to GGG, and the Japanese names are GGG's official localisation. Still:
  - Copying them *as InfinityBuilds' compiled list* can engage the database right even if each name is GGG's.
  - The ToS is a contract with site users.
- If any of the transcription was automated, the scraping clause applies too. The repo doesn't say how it was done.
- **Options for the author (not legal advice):**
  - (a) Ask InfinityBuilds for written permission (they list a contact/Discord).
  - (b) Re-source the bases and notable lists from the game client data or per-row PoE2DB, and cite InfinityBuilds only as a cross-check for specific rows.
  - (c) Ship names only and link to the source for details.
  - Option (b)/(c) also removes the 11 InfinityBuilds mojibake rows.
- Combined with GGG's ToU 7.1 and the metabot attribution terms (round 1), the bases and notables files are the highest-risk part of the release.

### D2. How much verbatim effect text ships

Method: a script counted every `| …` table row in glossary_*.md and data/*.md and classified the effect column.
- **names only**: no or empty effect column
- **（要約）**: summary flagged by the author
- **full**: anything else, i.e. full effect sentences

Totals: **4,910 rows**:
- **2,274 names-only**
- **1,058 （要約）** (~67k chars)
- **1,578 full effect text** (~67.6k chars)

| Group | Rows | Type | Notes |
|---|---|---|---|
| Bases (6 files) | 1,826 | names only (+DropLv) | Copied in full from InfinityBuilds (see D1) |
| Bosses/areas/quests | 221 | names only | |
| data/bases_unverified, modifiers_common, switchable_notables, uniques_index, uniques_tablet_relic_ja | 227 | names-only tables (my parser found no 効果 column) | modifiers_common may hold effect text in another column; not inspected |
| Skills (7 files) | 405 | （要約） (median 77 chars) | Spot-read: condensed paraphrases. Note glossary.md:108 still says 「効果要約131件、残り名前のみ」, but every skill row now carries a 要約. **Update that count** |
| Supports (7 files) | 603 | （要約） (median 51 chars) | Paraphrased. Low risk |
| Ascendancy nodes | 307 | 257 full / 50 （要約） | ~10.5k chars of full text |
| **Notables (8 files)** | **1,066** | **full** | **~48k chars.** Verified verbatim: Seeing Stars row 「スタン蓄積が20%増加する / 眩暈持続時間が20%増加する / 眩暈の強度が20%増加する」 = poe2db.tw/jp/Seeing_Stars line for line (order differs). Partly InfinityBuilds-sourced |
| Keystones | 38 | full | ~2.4k chars |
| Switchable notables | 31 | full | ~1.8k chars |
| Currency | 89 | full | ~2.7k chars; short one-liners, near-verbatim client text |
| data/modifiers_league.md | 96 | full (English text from vaal.tools / poe2crafting / patch notes) | ~1.9k chars |
| glossary_skills_s.md | 1 | full | Single row lacks the （要約） tag |

**Bottom line for the "bulk verbatim copying" risk:** about **1,500 rows / ~68k characters** are near-verbatim official client text. That is the notables, ascendancy nodes, keystones and currency, mostly the 1,066 notables. On top of that, **1,826 base names plus the notable list** are a wholesale copy of InfinityBuilds' compilation. Skills and supports are paraphrased and lower risk.
- The cheapest risk reduction is to cut the notable, ascendancy, keystone and currency effect columns to short （要約） or to nothing (names + link to poe2db/poe.ninja).
- The design already says to confirm numbers in-game (glossary.md:102), so dropping the verbatim text costs little.

---

## Prioritized fix list

1. **Licensing (D1/D2):** the release copies InfinityBuilds' base and notable lists in full, which its ToS §05 forbids without written permission (credit alone isn't enough). Either get permission, or re-source names from client/PoE2DB rows and drop the "InfinityBuilds掲載分全件/全件転記" wording. Separately, reduce the ~1,500 verbatim effect rows (notables 1,066, ascendancy 257, keystones 38, currency 89) to （要約） or names only, and add the credits/GGG notice from round 1.
2. **glossary_bosses_areas_quests.md Act 5 areas:** Oriath Harbour → **オリアスの港**; Slums of Theopolis → **セオポリスのスラム**; The Hideaway → **隠れ場所**. Then spot-check the Act 5 quest table.
3. **mechanics_detail_stance_1_0_unconfirmed.md:99:** エンレイジ → **エンゲージ** (1.0.0c fix).
4. **Fill in the now-known Japanese names** (and remove 未確認 in mechanics.md:104/134/165, mechanics_detail_stance:45/54/273/274/285, mechanics_detail_campaign…:160, mechanics_detail_damage…:375):
   - Blood-Soaked = 血塗れ, Sand-Ingrained = 砂まみれ
   - Broken Stance = 姿勢崩し, Abyssal Lich = アビサルリッチ
   - Critical Weakness = クリティカルウィークネス, Sundered Armour = アーマー寸断
   - Ziggurat Refuge = ジッグラトの避難所 (already in glossary), Embrace the Night = エンブレイスナイト (already in glossary)
5. **Ready Stance caveat (SKILL.md:178, mechanics.md §7, mechanics_detail_stance §7.1):** narrow it to stance consumption/exit behaviour and 血塗れ/砂まみれ. Say the Perforate numbers come from the skill tooltip and are not expected to change. Re-verify the keyword text in the 1.0.0c client; no mirror has the new text yet.
6. **mechanics.md stun line (l.50):** "15%以下は0%。10%とする旧記述あり" → 「15%未満は0%（プレイヤーが受けるヒットは10%未満が0%）」. Optionally add the monster multipliers (physical 100% / melee 33% more).
7. **mechanics.md ignite (l.45):** flammability durations are independent per instance, 8 s (poe2db). Drop the "独立か更新か" ⚠ and keep only the player-4 s hedge. Electrocute (l.44): 5 s / 2 s confirmed by conquestcapped 12-13, so drop 要再確認.
8. **Warcry note (mechanics_detail_campaign…:80) and glossary_skills_t_z.md:59:** add the two 1.0.0c lines (no empower on non-damaging attacks; Whispers of the Damned empowers all attacks incl. triggered, and it is a Warcry).
9. **glossary.md:**
   - Add alias チャユラの門弟 for Acolyte of Chayula.
   - Add a キタヴァ/キタバ 表記ゆれ note.
   - Mark 天上の調合訳 as クライアント表記ママ.
   - Update the skills count at l.108 (all 405 rows now have 要約, not 131).
10. Optional:
    - Festering Wounds debuff 4→8 s (1.0.0b) with 同名注意 vs the notable.
    - Weapon set III passive bug fixed in 1.0.0b Hotfix 2.
    - Keep the waystone revive-table ⚠ (still single-source).

Sources used this round:
- **poe2db.tw/jp/** (all name checks listed in A1–A4; Ascendancy_class, Pathfinder, Ready_Stance, Broken_Stance, Abyssal_Lich, Critical_Weakness, Sundered_Armour, Oriath_Harbour, Slums_of_Theopolis, The_Hideaway, Acolyte_of_Chayula, Celestial_Concoction, Seeing_Stars)
- **poe2db.tw/us/** (Ready_Stance, Ignite, Shock, Chill, Freeze, Electrocute, Stun, Energy_Shield, Energy_Shield_Recharge, Spirit, Deflect, Deflection, Culling_Strike, Find_Weakness, Whispers_of_the_Damned)
- **patchbot.io** (1.0.0 Hotfix 8/9, 1.0.0b, 1.0.0b Hotfix 1/2/3, 1.0.0c)
- **Guides:** metaroad.gg Ready Stance keyword; gamingwithdaopa.ellatha.com Ready Stance; conquestcapped.com (ailments, defences); poe-vault.com 1.0 atlas article; gamertagmythras.com endgame guide
- **gamerch.com/poe2** (889017, 1017814)
- **InfinityBuilds:** infinitybuilds.gg/ja/terms?game=poe2; poe2.infinitybuilds.gg/ja/credits; poe2.infinitybuilds.gg/ja/database/bases
