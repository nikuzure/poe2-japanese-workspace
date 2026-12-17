# Round 1 – PoE2 INFO TRACKER report (2026-12-17)

Scope: SKILL.md sections 基礎メカニクス / 既知の落とし穴 / 確認済み対訳 / ノード効果 / ツール, plus licensing.
Limits this round: pathofexile2.com (official patch-notes forum, JS-only) and poe2wiki.net (Anubis bot wall) could not be read, and GitHub API access was not available. Official 1.0.0c wording was therefore taken from secondary sites that quote it verbatim (patchbot.io, titanquisitor.com). Confidence is lowered where that applies.

## A. Current state of PoE2

| Item | Finding | Source | Conf. |
|---|---|---|---|
| Release / league | PoE2 1.0 full release, Dec 11 2026 (PST). Challenge league = **Conquerors of Wraeclast**; poe.ninja PoE2 economy slug `conquerorsofwraeclast` | pathofexile.com/forum/view-thread/3999509 ; poe2db.tw/Conquerors_of_Wraeclast_league ; poe.ninja/ja/poe2 | High |
| Current patch | **1.0.0c** (released Dec 16 2026, ~16:06 PT), followed by the **1.0.0c Hotfix** (Dec 17: "Fixed an instance crash introduced in 1.0.0c.") | patchbot.io/games/path-of-exile-2/articles/2746-100c-patch-notes ; gamefragger.com (1.0.0c article) ; pathofexile.gg/1-0-0c-hotfix | High |
| Patches since 12-14 | 1.0.0b Hotfix 2/3 (crash fixes, weapon set III passive fix, Trialmaster etc.), 1.0.0c, 1.0.0c Hotfix. The 1.0.0c lines that touch the skill are listed below | poe-vault.com hotfix tracker ; patchbot 1.0.0c | Med-High |
| mechanics.md:2 "1.0.0 … 1.0.0.2時点" | The date stamp is fine, but the data predates 1.0.0b/1.0.0c. Add "1.0.0c 時点で未再照合" or re-check | — | — |

1.0.0c lines that touch the skill (quoted by patchbot.io / titanquisitor.com):
- "Fixed a bug where エンゲージ was incorrectly displaying as エンレイジ in Japanese clients." → **This confirms SKILL.md:378 (Engage = エンゲージ).** BUT **poe2db.tw/jp/Engage still shows the title 「エンレイジ」** (fetched 12-17). PoE2DB JP can lag behind localisation fixes. Add this as a 落とし穴 example.
- "Updated the Ready Stance Keyword to clarify behaviour surrounding Blood and Sand Stance consumption for Skills." → SKILL.md:155-163 (Perforate / Ready / Blood / Sand stance behaviour, "2026-12-15 ゲーム内確認") was checked before this clarification. Mark it as "1.0.0c で文言更新、要再確認". Med.
- "Reshaping a Skill Gem with added Support Gem Sockets now warns you that its Socket count will be reduced to 2." → **SKILL.md:269-271 (リシェイプ) is missing this: reshaping resets added support sockets to 2** (so Jeweller's investment is lost). High.
- "Fixed a bug where The Hooded One was not able to Reshape Gems in non-town areas." (minor; the skill makes no claim about this)
- "Fixed a bug where Skewer could dash a long distance without a target." (minor; no conflict with SKILL.md:379)
- "Fixed a bug where some Essence types that stated they were usable on Martial Weapons could not be used on Traps." (no conflict)

## A2. Spot-checks of SKILL.md claims (16 claims)

| # | SKILL.md line / claim | Current source says | Source URL | Verdict / Conf. |
|---|---|---|---|---|
| 1 | L221 armour = A/(A+10×D), "12説も残る" | mobalytics (2025-09): `AR/(AR+10*DMG)`, phys DR cap 90%; maxroll (EA, 2024-12): `Armour/(Armour+12*Damage)`. Not on poe2db's page. GGG hasn't published one | mobalytics.gg/poe-2/guides/armour ; maxroll.gg/poe2/getting-started/defence-guide | OK as hedged. Could add "物理軽減上限90%". Med |
| 2 | L148-153 bleed base 30%/s, 8 s vs monsters | poe2db: "30% of the Pre-mitigation Physical damage of the Hit"; "5 seconds on players and 8 seconds on non-players". poe-vault: 1.0 raised 15%→30% and monster duration 5→8 s | poe2db.tw/us/Bleeding ; poe-vault.com (bleed-damage-doubles article) | Correct. High |
| 3 | L226 aggravated = same +100% as moving | poe2db: "Aggravated always treats the target as moving, which causes it to deal 100% extra damage" | poe2db.tw/us/Bleeding | Correct. High |
| 4 | L397 Crimson Assault | poe2db: "Bleeding you inflict is Aggravated" / "Base Bleeding Duration is 1 second" / "50% more Magnitude…" (last change 0.4.0) | poe2db.tw/us/Crimson_Assault | Correct. High |
| 5 | L229-231 weapon-set points 24 + Olroth +1 = 25; keystones/jewel sockets can't be set-specific | conquestcapped (12-13): campaign 24, Olroth's Boon "grants one more weapon set point", "Keystones and jewel sockets always need normal points." **New in 1.0: Master at Arms (Manifold Master) adds a 3rd weapon set and +6 weapon set points; Witchhunter Weapon Master makes 100 points weapon-set points** | conquestcapped.com/guides/path-of-exile-2/passive-tree/ | Correct for the generic case. **The SKILL summary says "武器セットI/II" and "上限25" without exceptions.** mechanics.md:80 has them; add a short note in SKILL. High |
| 6 | L269 reshaping: gold, Hooded One, same type/level uncut, quality lost | theclick.gg (cites the 1.0 notes): gold only, same type & level, quality removed, "Gems that cannot normally be crafted from an uncut gem are excluded"; corruption carry-over "not confirmed" | theclick.gg/path-of-exile-2-gem-reshaping/ | Mostly OK. **"コラプト済みは対象外" has no independent source**: mechanics_detail cites only [SKILL]/_facts, which is circular. Mark it 未確認. Add the socket reset (see 1.0.0c). Med |
| 7 | L280 Vaal on gems: 4 outcomes, ±10% quality, cap 23% | mobalytics (2025-01): 25% none / 12.5% each ±socket, ±level / 25% quality ±up to 10%, cap 23%. switchbladegaming (verified on 0.5.4): same 4×25%. **maxroll (EA, 2025-03) instead says quality "-7% to +3%"** | mobalytics.gg/poe-2/guides/vaal-corrupting ; switchbladegaming.com/path-of-exile-2/vaal-orb-outcomes/ ; maxroll.gg/poe2/resources/corruption-outcomes | Consistent with the majority. Already flagged 推定. Nothing found for 1.0. Med |
| 8 | L283 max res hard cap 90% | conquestcapped (12-13): default 75%, "a hard limit of 90%" | conquestcapped.com/guides/path-of-exile-2/resistances/ | Correct. High |
| 9 | L285 trials: Sekhemas (A2) + Chaos (A3) give points; Ancestors (A4) none, but +2 passive/weapon set | gamertagmythras walkthrough (12-12/15): Ancestors gives "+2 Weapon Set points"; only Sekhemas and Chaos give ascendancy points | gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-campaign-walkthrough | Correct. High |
| 10 | L276 charms max 6 in 1.0 | poe-vault: "up to six Charms instead of three"; belt mods now +1–2. **poe2db.tw/us/Charms still says "capped at 3"** (stale) | poe-vault.com (1-0-doubles-charm-slots-to-6) ; poe2db.tw/us/Charms | SKILL correct. Don't "fix" it from poe2db. High |
| 11 | L262 essences Lesser→normal→Greater→Perfect→Corrupted; Perfect/Corrupted remove 1 random mod and add a guaranteed one | poe2db: Lesser/base/Greater = magic→rare; Perfect "Removes a random modifier and augments a Rare item…"; Corrupted (Hysteria/Delirium/Horror/Insanity) same wording | poe2db.tw/us/Essence | Correct. Nit: "Corrupted" is a separate family, not a 5th tier of each type. Med |
| 12 | L378 Engage = エンゲージ, consumes parry debuff → explosion + frenzy charge | 1.0.0c fix (above). poe2db JP effect text: "パリィのデバフ…消費して敵の周囲に爆発…フレンジーチャージを1個獲得" (but titled エンレイジ) | patchbot 1.0.0c ; poe2db.tw/jp/Engage | Correct. High |
| 13 | L386 Slicing Stance +40% bleed magnitude while Readied | "Skills used while Readied have 40% increased Bleeding Magnitude" | poe2db.tw/us/Slicing_Stance | Correct. High |
| 14 | L387 Bloodletting 20% attack dmg vs bleeding + bleed 10% faster | exact match | poe2db.tw/us/Bloodletting | Correct. High |
| 15 | L392 Hard to Kill 40% flask life recovery rate + 0.75% regen | exact match (3 IDs, incl. Duelist/Mercenary start variants) | poe2db.tw/us/Hard_to_Kill | Correct. High |
| 16 | L394-396 Cross Strike, Guts and Glory | exact match | poe2db.tw/us/Cross_Strike ; /Guts_and_Glory | Correct. High |
| 17 | L201/L207/L212 Concentrated Area 30% more area dmg / 50% less AoE; Brutality I 25% extra phys / 50% less ele; Deep Cuts I 75% more bleed / 25% less hit | all exact matches | poe2db.tw/us/Concentrated_Area ; /Brutality_I ; /Deep_Cuts_I | Correct. High. The Deep Cuts break-even (bleed > 80% of hit) is internally consistent if "less hit damage" also shrinks the bleed base (0.75×1.75=1.3125). Say that assumption explicitly; if it doesn't, the break-even would be ~33% |

Not checked this round: Armed to the Teeth (poe2db fetch failed), Blade Flurry passive, Herald of Blood Lv6, Rending Dash, Blood of the Arena (those were checked in-game per the file).

## B. Tools / URLs

| SKILL.md | Finding | Source | Conf. |
|---|---|---|---|
| L76 poe.ninja/ja/poe2 | Live, Japanese UI, PoE2 league slug `conquerorsofwraeclast`; footer: "poe.ninjaはGrinding Gear Gamesとは提携しておらず、公認も受けていません。" | poe.ninja/ja/poe2 | High |
| L77 poe2db.tw/jp/<name> | URL pattern works (e.g. /jp/Engage). **Caveat: JP names can be stale (エンレイジ still shown after the 1.0.0c fix).** Generic pages can also be stale (Charms "capped at 3") | poe2db.tw/jp/Engage | High |
| L80 exiledb.com | Live; "Checked against game files · 1.0.0", client 1.0.0.2; fan site, "not affiliated with or endorsed by Grinding Gear Games". Not yet updated to 1.0.0c at fetch time | exiledb.com | High |
| L249 poe2scout.com | Live; footer "Not affiliated with Grinding Gear Games"; has API docs and GitHub. Front page doesn't state the unique price history, so claim unverified (plausible) | poe2scout.com | Med |
| L254-257 PoE Overlay II | www.poeoverlay.com/poe2 is the developer's own site (Kyusung Interactive; "not affiliated with or endorsed by Grinding Gear Games"). Changelog: **1.78.0 = Dec 16 2026 (latest)**; 1.77.0 (Dec 15) "reminds you to check your trade league when a new challenge league becomes available". Both SKILL claims are correct. Overwolf & Standalone both exist (Replay only in Overwolf). Page doesn't name Alt+E (calls it the "Evaluate hotkey"); keep Alt+E as user-reported | poeoverlay.com/poe2 ; poeoverlay.com/changelog/poe-overlay-ii | High |
| **L402-404 Exiled Exchange 2 fake site** | Official = kvan7.github.io/Exiled-Exchange-2/ + github.com/Kvan7/Exiled-Exchange-2 (correct). **But the FAQ entry reads "Is exiledexchange2.com an official website?" (no hyphen). It says the only official site is the github.io page and repo, and "Any other mirrors are not known to the developer, downloading from them may be unsafe or malicious."** SKILL says the FAQ names **exiled-exchange2.com** (hyphen). That is a different domain. Either it is a typo, or the hyphenated one is another lookalike that the FAQ doesn't name. Fix: quote the FAQ's domain exactly, and state the general rule (anything other than the two official URLs is unofficial). The "Google最上位" claim could not be verified | kvan7.github.io/Exiled-Exchange-2/faq | High (spelling verified twice) |

## C. Licensing / redistribution (not legal advice)

What the documents say:
1. **GGG Terms of Use** (pathofexile.com/legal/terms-of-use-and-privacy-policy):
   - Cl.4: GGG "is the owner or licensee of all rights including all copyright" in game content.
   - Cl.6: users get a licence "for your own personal and non-commercial use".
   - Cl.7.1: users may not "Adapt, reproduce, store, distribute, print, display, publish or create derivative works" beyond the licence.
   - Cl.7.3/7.6: no bots, no "data gathering and extraction tools" on the **Website**.
   - Cl.24: no GGG logos or trademarks in links without approval.
   - **There is no explicit fan-content policy.** Only Cl.8 (streaming and video) grants a fan licence.
2. **GGG developer docs** (pathofexile.com/developer/docs, for third-party tools):
   - "As a general rule, we cannot allow our Intellectual Property to be used to generate commercial revenue."
   - Don't present a project "in a way that could be construed as it being developed or officially authorised"; no imitating logos.
   - Required notice: **"This product isn't affiliated with or endorsed by Grinding Gear Games in any way."**
   - "Executable apps that interact with the game or game files … will result in immediate account termination."
3. **PoE2DB** (footer + poedb.tw/us/General_disclaimer):
   - "Wikis Content is available under CC BY-NC-SA 3.0 unless otherwise noted."
   - GGG holds rights incl. "in-game names, characters, locations and any virtual items".
   - **No licence is stated for the database pages** (item, skill and passive data extracted from the client). So the CC licence covers wiki text, not the DB data, and the DB text is GGG's.
   - poewiki-derived articles are CC BY-NC-SA 3.0.
4. **metabot.gg ToS** (effective 2026-04-01):
   - "personal, non-commercial use"; content incl. "data compilations" owned by MetaBot.GG.
   - Reuse is allowed only with attribution: "a standard HTML link with no rel="nofollow"…", "Use the source URL provided with the data", "Do not present MetaBot.GG data as your own".
   - "Reuse of MetaBot.GG data without the required attribution is not permitted."
   - → The glossary's base-item rows from metabot (≈46 metabot URLs, bases_metabot_* files) need per-source credit with a link. glossary_bases.md:46-48 already notes this, but no credit section exists for publication yet.
5. **InfinityBuilds** (poe2.infinitybuilds.gg): footer has 利用規約 / 法的情報 / クレジット links plus "本製品は Grinding Gear Games とは関係がなく、承認も受けていません。" **I couldn't read the ToS this round** (hrefs not extractable, host blocked for curl). Round 2 should read it before publication.
6. Other fan sites (poe.ninja, exiledb, poe2scout, PoE Overlay) all carry the "not affiliated with/endorsed by GGG" line. That is the community norm.

Assessment (what is clear vs unclear):
- **Generally low-risk:** names alone (item, skill and passive names, EN↔JP pairs). Short names/phrases are generally not protected as works, and community DBs/wikis republish them widely. Still, GGG asserts rights over "in-game names", and ToU 7.1 literally bars reproduction. **Tolerance is a matter of practice, not an explicit permission.**
- **Higher-risk:**
  - (a) Long verbatim effect texts copied in bulk. The notable files hold ~1,066 rows of what looks like verbatim JP client text, e.g. glossary_passives_notables_s.md, plus uniques and supports. A bulk compilation of official text is closer to "reproduce/distribute".
  - (b) Rows taken from metabot and InfinityBuilds compilations. Their own ToS claim "data compilations" and require attribution / non-commercial use.
  - (c) Any text taken from wiki pages, which carries CC BY-NC-SA share-alike: the derived files would have to be CC BY-NC-SA 3.0 and non-commercial.
  - (d) Copying official patch notes verbatim ("公式1.0パッチノート転載", MECHANICS_CHECK.md:4).
- **Common mitigations:**
  - Credit every source with a link (metabot requires dofollow links to the source URL).
  - Put the GGG notice in README: "This product isn't affiliated with or endorsed by Grinding Gear Games in any way." Add a trademark line (Path of Exile is a trademark/copyright of GGG).
  - Make it non-commercial. Use no logos or art.
  - Summarise effects in your own words instead of verbatim, or link to poe2db/poe.ninja for the full text.
  - Choose a licence for the user's own text (e.g. CC BY-NC-SA 4.0 for docs, which is compatible with wiki SA content). Exclude game-derived text from any permissive licence claim.
  - Promise takedown on request.
  - Don't ship scripts that read local game data. The two .py files read a PoB tree lua and local paths (`~/workspace/poe2/...`) and also expose the home-dir layout. Treat them as working notes, not deliverables.
- Unclear: whether GGG would object to a JP glossary on GitHub (no stated policy; precedent says unlikely if non-commercial and credited); InfinityBuilds' terms; whether metabot's attribution clause, written for "AI agents & automated tools", applies to manual transcription (it says "this data", so assume yes).

## Top fixes for the improver (most important first)

1. **Exiled Exchange 2 fake-site line (SKILL.md:402-404):** the FAQ names `exiledexchange2.com` (no hyphen), not `exiled-exchange2.com`. Quote the FAQ exactly and generalise ("公式は2つだけ、それ以外は非公式").
2. **Licensing prep for publication:**
   - Add a README credits section: PoE2DB, InfinityBuilds, metabot.gg (with source links; dofollow for metabot), poe2wiki, official client.
   - Add the GGG notice ("This product isn't affiliated with or endorsed by Grinding Gear Games in any way.") and a trademark line.
   - Mark it non-commercial. Choose a licence compatible with CC BY-NC-SA.
   - Consider replacing bulk verbatim effect text (notables, uniques, supports) with short summaries or links.
   - Read the InfinityBuilds ToS before publishing.
3. **Reshape (SKILL.md:269-271):** add "追加サポートソケットは2に戻る（1.0.0cで警告追加）". Mark "コラプト済みは対象外" as 未確認 (no independent source). Note that it works outside town after 1.0.0c.
4. **Weapon sets (SKILL.md:228-231):** add the exceptions. Master at Arms adds a 3rd weapon set and +6 weapon-set points; Witchhunter Weapon Master makes 100 points weapon-set points. The 25 cap applies to the generic case.
5. **PoE2DB JP staleness:** add to 日本語ソース/既知の落とし穴 that poe2db JP may keep old or buggy names (e.g. still 「エンレイジ」 after the 1.0.0c fix) and old generic text (Charms "capped at 3" vs 1.0's 6). The in-game client/patch notes win.
6. **Ready Stance-related text (SKILL.md:155-163):** note that the 1.0.0c keyword clarification on Blood/Sand stance consumption postdates the 12-15 in-game check. Re-verify.
7. **Version stamp:** update to "1.0.0c (2026-12-16) + hotfix (12-17)". Note that mechanics data is 1.0.0/1.0.0.2 and wasn't re-checked against 1.0.0b/c.
8. Minor:
   - Essence tiers: "Corrupted" is a separate essence family, not a 5th tier.
   - Armour: add "物理軽減上限90%".
   - Deep Cuts break-even: state the assumption that the hit penalty also lowers the bleed base.
   - Remove the local home-dir paths and the "kaneta" mentions (SKILL.md:29,246,249,254, etc.) before publishing (already known).

Sources used: pathofexile.com (forum 3999509, 4023062, view-forum/2212, legal/terms-of-use-and-privacy-policy, developer/docs); patchbot.io 1.0.0c; titanquisitor.com 1.0.0c; gamefragger.com 1.0.0c; pathofexile.gg/1-0-0c-hotfix; poe-vault.com (hotfix tracker, charms, bleed); poe2db.tw (Bleeding, Crimson_Assault, Armour, Vaal_Orb, Charms, Essence, Resistances, Slicing_Stance, Bloodletting, Hard_to_Kill, Guts_and_Glory, Cross_Strike, Concentrated_Area, Deep_Cuts_I, Brutality_I, jp/Engage, Conquerors_of_Wraeclast_league); poedb.tw/us/General_disclaimer; conquestcapped.com (passive-tree, resistances); gamertagmythras.com campaign walkthrough; theclick.gg gem reshaping; mobalytics.gg (armour, vaal-corrupting); maxroll.gg (defence-guide, corruption-outcomes, trials); switchbladegaming.com vaal outcomes; poeoverlay.com (/poe2, changelog); kvan7.github.io/Exiled-Exchange-2(/faq); poe2scout.com; exiledb.com; poe.ninja/ja/poe2; metabot.gg/en/legal/terms-of-service; poe2.infinitybuilds.gg/ja/database/bases.
