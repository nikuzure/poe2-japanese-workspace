# PoE2 1.0 ユニーク英語名一覧の索引（2026-12-15）

作者のローカルのゲームデータ（PoE2 1.0、非公開）から2026-12-15に集めたユニーク532件の索引。全行は末尾の詳細ファイル3件（`../glossary_uniques_local_*.md`）にある。収集時の表には出典・取得方法の細かい記録が残っていない。日本語名は 2026-12-17 に PoE2DB 日本語版で確認し、519件に付けた。

## この表で分かること・分からないこと

- 各行は英語名・日本語名・ベースタイプ（base_type）・部位（slot_category）・必要レベル（req_level）・注記。効果・入手方法・入手可否は入っていない。
- req_level が入っているのは90件だけ（1〜78。65が20件と最多）。残り442件の空欄は未記録であり、必要レベル0や制限なしを意味しない。レベルを言うときは空欄を推測で埋めず、別ソースで確認する。
- ベースタイプが `Amulet`、`Sword`、`Body Armour` のような総称のままの行が約60件ある（Sword 8件、Amulet 7件、Body Armour 6件など）。その行の具体的なベースはこの表では決まらない。
- 「日本語名未確認」の13件は推測で訳さない。その場で日本語ソースを確認するか、英語名のまま未確認と明記する。
- 532件すべてが現行で入手できるとは限らない。下記のとおり他ソースと食い違う行があり、旧名・別表記・未実装分が混ざっている可能性がある。入手可否や現行名は別ソースで裏を取る。

## 件数（部位別）

| 部位 | 件数 | 部位 | 件数 | 部位 | 件数 |
|---|---:|---|---:|---|---:|
| body armour | 77 | helmet | 58 | gloves | 40 |
| ring | 39 | amulet | 33 | shield | 32 |
| boots | 30 | belt | 26 | mace | 24 |
| sword | 16 | jewel | 14 | bow | 13 |
| staff | 13 | charm | 12 | sceptre | 12 |
| spear | 12 | wand | 12 | quiver | 10 |
| tablet | 10 | crossbow | 8 | focii | 8 |
| warstaff | 8 | flask | 7 | talisman | 7 |
| relic | 6 | dagger | 4 | body | 1 |

同名の重複はない（532件すべて別名）。部位内はほぼ英語名のアルファベット順だが、helmet だけ Crown of Thorns が Crown of the Pale King より前に来ている。位置ではなく名前で検索する。

## 日本語名の確認結果（2026-12-17）

- 500件: PoE2DB のユニーク一覧（日本語版 https://poe2db.tw/jp/Unique_item と英語版 https://poe2db.tw/us/Unique_item ）を、同じページ番地どうしで結び付けた。英語名は完全一致だけを採用
- 19件: 一覧の日本語版に無いため、個別ページで確認
- 13件は日本語名未確認: Husk of Dreams、Kingsguard、The Dancing Mirage、The Immortan、Aerisvane's Wings、Horns of Bynden、Brynabas、Infernoclasp、Sekhema's Resolve Cold、Sekhema's Resolve Fire、Sekhema's Resolve Lightning、Guiding Palm、Splinter of Loratta
- `Kingsguard` は素材名「キングスガードの遺産」だけが見つかった。ユニーク自体の名前は確認できていないので入れていない
- **同じ日本語名**: 「アッツィリの軽蔑」は Atziri's Contempt（槍）と Atziri's Disdain（兜）の2つある。部位を明記する

## 食い違い・近似行

似た行も別行として両方載っている。どちらが現行表記かはこの表だけでは決めない。

- Brynabas（Wide Belt、req_level 14）と Byrnabas（Wide Belt、空欄）
- Splinter of Loratta（Hardwood Spear、req_level 1）と Splinter of Lorrata（Hardwood Spear、空欄）
- The Road Warrior（Raider Plate）だけ部位が `body` で、他の胴77件は `body armour`
- Sekhema's Resolve は Cold / Fire / Lightning の3行に分かれている（いずれも Ring、req_level 空欄）
- Guiding Palm は無印と of the Eye / of the Heart / of the Mind の計4行（いずれも Shrine Sceptre、req_level 65）

## 他ソースとの差（2026-12-15時点）

英語名の照合のため、InfinityBuilds のユニーク英語一覧（https://poe2.infinitybuilds.gg/en/database/uniques ）と名前を突き合わせた（2026-12-15。照合のためだけに使い、一覧は転載していない。胴は照合対象外）。胴・石板・レリックを除いても次の差がある。

- この表にだけある11件: Brynabas、Infernoclasp、Aerisvane's Wings、The Master's Reach、Demigod's Virtue、Horns of Bynden、Sekhema's Resolve Cold / Fire / Lightning、Splinter of Loratta、The Dancing Dervish
- 照合先（InfinityBuilds 英語版）にだけ見られた5件: Eshtera's Path、Horns of Brynden、Pledge of Absolution、Safrin's Resolve、Zaida's Longevity

Horns of Bynden / Brynden のように綴りが割れているものもあるため、名前を確定させるときはこの表単独で決めない。

## 使い方

詳細ファイルは全文読まず、スキルのフォルダで英語名を検索して該当行だけ引く。

```
grep -n '^|Headhunter|' glossary_uniques_local_*.md
```

## Detail Files

全532行はここにある（スキルのフォルダ直下）。部位が分かっているとき、または検索で当たりを付けたいときに必要な範囲だけ開く。

- `../glossary_uniques_local_armour.md` — 防具206件（body 1・body armour 77・boots 30・gloves 40・helmet 58の順）。胴・兜・手袋・靴のユニークを引くとき。
- `../glossary_uniques_local_weapons.md` — 武器・オフハンド179件（bow 13・crossbow 8・dagger 4・focii 8・mace 24・quiver 10・sceptre 12・shield 32・spear 12・staff 13・sword 16・talisman 7・wand 12・warstaff 8）。武器・盾・矢筒・タリスマンを引くとき。
- `../glossary_uniques_local_jewellery_misc.md` — 装飾品・ベルト・その他147件（amulet 33・belt 26・charm 12・flask 7・jewel 14・relic 6・ring 39・tablet 10）。指輪・アミュレット・ベルト・チャーム・フラスコ・ジュエル・石板・レリックを引くとき。
