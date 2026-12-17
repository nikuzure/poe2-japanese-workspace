# Round 1 improver log (structure + privacy)

## Summary
- Release (/tmp/work/repo): 57 files (README.md, CREDITS.md, skill folder 55 files incl. data/ 6 files).
- Moved to /tmp/work/notes: 78 files (6 top-level work notes, glossary_parts/ 70 files incl. 2 .py, mechanics_parts/ 4 files) + character_original_PRIVATE.md copy. orig/ untouched.
- Personal-info grep (kaneta|nikun|nikuzure|workspace|poe2brain|custom-skills|/home/|C:\Users|muse.read) over repo: 0 hits.
- Reference check: all relative file references resolve. Only false positives: `~/.claude/skills/poe2-japanese/SKILL.md` (install path in README) and the filename template `<キャラ名>-pob-<日付>-lv<レベル>.txt`.
- All file/folder names ASCII.

## Per file
- SKILL.md: added frontmatter (name: poe2-japanese, description 285 chars, Japanese, third person, what+when). File-structure section rewritten (mechanics_detail_*, glossary_*, data/, character.md as empty template); added definition of 「ローカルDB/ローカルデータ」 = author's private game data (1.0.0.2) not included. Added "follow character.md for preferences but never break the iron rules". Removed all "(2026-12-xx kaneta指示)" attributions; "購入はkaneta本人" → ユーザー本人; hard-coded league in trade rule → 現在のリーグ（character.md に記入）. "kanetaの価格確認の好み" replaced by neutral list of tools (PoE Overlay II, Exiled Exchange 2 with official URL from the file's own fake-site section, Xiletrade without URL, in-game Shift+Alt+click) + "which one is main = character.md". "2026-12-16事故" label dropped, rule kept. Pointers to glossary_parts → data/. Lineage line fixed (all 90 confirmed). Unique-name line reconciled.
- character.md: replaced with fill-in template (player/char/account/league/class, poe.ninja URL placeholder, 運用ルール defaults + example lines for spoilers/early-res/filter, 好み with examples incl. price-tool preference, 現在のビルド empty, 計算環境のパス placeholder, privacy reminder). Original → notes/character_original_PRIVATE.md.
- glossary.md: data/ pointer + local-data definition; coverage table updated from detail files' own headers (skills 380→406, supports 576→603 incl. 原石一覧外27, lineage all confirmed per glossary_supports.md / verification log); bases residual pointer → data/bases_unverified_rows.md; added ユニークアイテム row and rewrote the "ユニーク未収録" sentence (English list 532 + tablet/relic 15 JP confirmed); fixed broken table (blank lines splitting rows); same-name audit pointer → `grep -n '同名注意' glossary_*.md`; outdated 未収集 bullets for lineage/skills/non-uncut supports updated to match detail files; muse.read → generic offset/limit wording; Detail Files list now includes uniques files and data/ files.
- glossary_bases.md + 6 glossary_bases_*.md: header pointer bases_full → glossary_bases.md (same content there); residual list → data/bases_unverified_rows.md; "poe2brain poe2.sqlite" → 作者のローカルのゲームデータ（非公開）.
- glossary_passives*.md: switchable pointer → data/switchable_notables.md; effect-verify / notables_infinity / infinity_jp_line pointers replaced with "公開版に含めない"; muse.read fixed.
- glossary_skills.md, glossary_supports.md: verify/effect_verify pointers removed; `~/workspace/.../poe2.sqlite` → 作者のローカルのゲームデータ（1.0.0.2、非公開）.
- glossary_ascendancy_nodes.md: effect_verify pointer → 照合記録は公開版に含めない.
- glossary_modifiers.md: dropped "kaneta依頼"; pointers → data/modifiers_*.md.
- glossary_uniques_local_*.md: pointers → data/uniques_index.md, data/uniques_tablet_relic_ja.md; "ローカル1.0データ" clarified.
- mechanics.md: MECHANICS_CHECK pointer removed; tag legend [F:slug] = author's fact collection (not included), [D] = author's local data + hand calc (private, path removed); "character.md 固有: 闘技場の血" → neutral; _facts.txt note rewritten; Detail Files: removed _facts/part_a-c/MECHANICS_CHECK entries; muse.read fixed.
- mechanics_detail_stance_1_0_unconfirmed.md: tag legend rewritten ([character] tag removed); §9.1 three character-specific items generalized (passive-point distance, socket count, ascendancy-granted skill level); Herald bullet's character.md sentence neutralized; Bloodletting bullet marked as later resolved (2026-12-15, consistent with SKILL.md/mechanics.md); "kaneta提供スクショ" → ゲーム内スクリーンショット; `_facts.txt` → ファクト集.
- mechanics_detail_campaign_combat_items_endgame.md: removed "kanetaの表示-2.0%..." personal snapshot, replaced with generic sentence.
- mechanics_detail_gems_passives_crafting.md: [FACTS:slug] legend → not included.
- data/ (new): switchable_notables.md (personal "kaneta（Duelist）への影響照合" section cut), modifiers_common.md, modifiers_league.md (verbatim), uniques_tablet_relic_ja.md (poe2.sqlite → neutral), uniques_index.md (paths, muse.read, uniques_infinity pointer rewritten), bases_unverified_rows.md (extracted the 51-row table + breakdown from verify_bases_mechanics log; "下記注記" → "上の内訳を参照").
- README.md, CREDITS.md: new (see files). Install steps checked 2026-12-17 against support.claude.com "Use skills in Claude" (Plugins → Add → Upload plugin, or Customize → Skills → + → Create skill → Upload a skill; code execution required; folder name must match skill name) and code.claude.com/docs/en/skills (~/.claude/skills/<name>/SKILL.md, /reload-skills).

## Decisions / unsure
- mechanics_parts/_facts.txt (157KB English fact base, has poe2brain mentions and known stale entries) moved to notes, not data/. [F:slug]/[facts:id] tags stay as provenance markers. Reviewer may prefer shipping a cleaned copy.
- uniques_infinity_jp_*.md (raw batches, only ~18 of ~430 JP names confirmed due to HTTP 429) moved to notes. Possible future source for a few confirmed unique JP names.
- audit_samename log moved; replaced by a grep instruction (rows are annotated inline).
- Third-party public character profile URLs (pathofcodex.com/.../vhongola-4590/...) remain as source citations in mechanics_detail_stance_1_0_unconfirmed.md. Not the author, but another player's account name; consider whether to keep.
- metabot.gg ToS requires credit + dofollow link; CREDITS.md lists it with link, but redistribution permission of transcribed data (InfinityBuilds/metabot/PoE2DB) is unverified — flagged in CREDITS, not claimed.
- Remaining "ローカルDB …1.0.0.2" phrasing throughout detail files kept (defined once in SKILL.md and glossary.md).
- SKILL.md still contains bleed/Duelist-centric worked examples (手計算の式, 確認済み対訳 抜粋). They are generic lessons, not personal data, but make the skill feel Duelist-flavored.
- Glossary/SKILL lineage+skills count fix relied on the detail files' own 2026-12-15 headers; no game facts or names invented.
