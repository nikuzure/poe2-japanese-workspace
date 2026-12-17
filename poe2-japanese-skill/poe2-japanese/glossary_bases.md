# ベースアイテム対訳（1,826件・索引）

`glossary.md` の詳細ファイル。ベースアイテムの英語名→日本語名＋ドロップレベル
（DropLv）の対訳1,826行は、下の詳細ファイル6本にカテゴリ別に分けてある。
この索引自体に行は置かない。引くときは詳細ファイルを全文読まず、この
ファイルのあるディレクトリから英語名で検索して該当行だけ取ること
（例: `grep -n '^| Montante ' glossary_bases_*.md`）。
使い方・カバー率・注意は `glossary.md` 冒頭を見る。
行を修正するときは詳細ファイル側だけを直す。

## 出典（データ: metabot.gg ／ PoE2DB）

各行の4列目「出典」が、その行の日本語名の出典を示す。

- **M** = metabot.gg 日本語ベース一覧（1,752行）。
  データ: [metabot.gg](https://metabot.gg/ja_JP/path-of-exile-2/base-items)
  （クラス別ページは各詳細ファイルの節見出しの下にリンク。ゲームデータ1.0.0表記）。
  一覧の各行は日本語名と、英語名から作られたリンク先スラッグ
  （例: 小枝のサークレット → `twig-circlet`）を持つ。このスラッグと英語名、
  クラス、DropLvが一致した行だけを M とした。
- **D** = PoE2DB 日本語版（74行）。https://poe2db.tw/jp/ のクラス一覧
  （例: https://poe2db.tw/jp/Body_Armours ）と個別ページ
  （https://poe2db.tw/jp/ ＋英語名、例: `Golden_Wreath`）で、英語名のページに
  出ている日本語名を採った。metabot.gg の一覧に無い行、または読み取れなかった行
  （鎧のDropLv67以降の多く、Golden系のLv12〜20ベース、Energy Blade、
  Prospero's Coin）が D。
- 日本語名未確認: 0行。どちらでも確かめられない行は日本語欄を
  「（日本語名未確認）」にする決まり（推測で埋めない）。
- 英語名・DropLv・クラスは作者のローカルのゲームデータ（1.0.0系、非公開）による。
  M・D とも2026-12-17に確認。DropLvは出典側の値と全行一致（例外は
  Golden Bracers / Golden Visage の2行。表はLv12、metabot.gg の一覧はLv1の
  バリアントだけを載せている。下の統合バリアントを参照）。
- 以前の版から日本語名を変えた行（3行）: Overclad Armour Lv73 =
  オーバークラッドアーマー（D）、Runeforged Overclad Armour Lv73 =
  ルーンフォージの殺戮者の鎧（D。下の要確認を参照）、Golden Blade Lv1 =
  黄金の刃（M。PoE2DBも同じ）。
- 出典の利用条件: metabot.gg の利用規約（https://metabot.gg/en/legal/terms-of-service 、
  2026-12-09施行）は、データを取ったページへの dofollow リンクでのクレジットを
  再利用の条件にしている（サイトのフッターには「無断転載を禁じます」の表示もある）。
  PoE2DB も出典として明記する。再配布の許可は確認していない
  （GitHub 版ではリポジトリ直下の CREDITS.md に詳細）。
- PoE2DB 日本語版はゲーム側の修正が遅れて反映されることがある
  （`SKILL.md` の注意を参照）。D の行で取引検索など日本語名が決定的な場面では、
  ゲーム内表示で確かめること。

## 件数・統合バリアント・未収録

- 件数: 1,826行。同名バリアント（同じ英語名で固有モッド違い・レベル違い等）は
  1行にまとめてある。metabot.gg の一覧はバリアントを別行で数えるため総数が違う。
- 統合バリアントで日本語名が違うもの（詳細ファイルに無い。
  metabot.gg日本語一覧で確認）: Studded Boots Lv54=鋲付きのブーツ
  （詳細ファイルはLv28=スタッドブーツ）、Runeforged Studded Boots
  Lv54=ルーンフォージの鋲付きのブーツ、Ornate Buckler Lv65=華美なバックラー
  （詳細ファイルはLv54=装飾のバックラー）、Runeforged Ornate Buckler
  Lv65=ルーンフォージの華美なバックラー、Montante（別バリアント）
  Lv56=モンタンテ（詳細ファイルはマンタンテ）、Ascetic Garb Lv45版=禁欲の衣
  （詳細ファイルはLv51=禁欲者の服。Austere Garb Lv80=禁欲の衣と同名）。
  同じ日本語名でレベルだけ違う統合バリアント: Golden Bracers Lv1、
  Golden Visage Lv1（詳細ファイルはどちらもLv12。metabot.gg の一覧はLv1のみ）、
  Runeforged Shortbow Lv55、Runeforged Gladiatorial Helm Lv80、
  Runeforged Fur Plate Lv38、Energy Blade（両手剣）Lv1（PoE2DBでも
  エナジーブレード）。
- 未収録: Keyblade（両手剣）/ Ethereal Blade（短剣）はローカルデータにあるが
  metabot.gg の日本語一覧に無く、日本語名未確認。
  Waystone/石板/レリック系は対象外。

## 同名注意

同じ日本語名で別ベースがあるものは下の7項目（Runeforged版を素の行と
まとめた数）＋統合バリアントの禁欲の衣。逆引き時はドロップレベルと英語名
（とアイテムクラス）で区別すること。いずれも metabot.gg の表記どおり。

- 整列のフォーカス: Array Buckler Lv59 / Arrayed Focus Lv54
  （Runeforged版も同名: ルーンフォージの整列のフォーカス Lv59 / Lv54）
- 装飾のロングソード: Flourished Longsword Lv33 / Ornate Longsword Lv74
- 巻き布の帽子: Swathed Cap Lv26 / Wrapped Cap Lv54
  （Runeforged版も同名: ルーンフォージの巻き布の帽子 Lv26 / Lv54）
- 不気味な手袋: Ominous Gloves Lv45 / Grim Gloves Lv65
- 放浪者の鎧: Vagabond Armour Lv16 / Wanderer Armour Lv51
- 要塞のサバトン: Bastion Sabatons Lv59 / Fortress Sabatons Lv75
  （Runeforged版も同名: ルーンフォージの要塞のサバトン Lv59 / Lv75）
- ルーンマスターの針付きの弓籠手: Runemastered Spined Bracers Lv38 /
  Runemastered Fine Bracers Lv45（下の要確認も参照）
- 禁欲の衣: Austere Garb Lv80（D）/ Ascetic Garb のLv45バリアント（詳細ファイルに無い）

## 要確認（出典の表記どおり残した食い違い）

Runeforged/Runemastered版の日本語名が、素の行の日本語名に接頭辞を付けた形と
合わないものが7件ある。どれも出典（M＝metabot.gg、D＝PoE2DB）の表記どおりで、
推測で直していない。ゲーム側の訳の揺れか出典の誤りかは未確認なので、
日本語名が決定的な場面ではゲーム内表示で確かめること。

- Runeforged Attuned Focus Lv57 = ルーンフォージの調和のフォーカス（M）
  （Attuned Focus = 調律のフォーカス）
- Runeforged Cabalist Helm Lv54 = ルーンフォージの秘教の冠（M）（Cabalist Helm = 秘教の兜）
- Runeforged Plumed Cap Lv61 / Runemastered Plumed Cap Lv65 =
  ルーンフォージ／ルーンマスターの羽根飾りの帽子（M）（Plumed Cap = 羽飾りの帽子）
- Runemastered Fine Bracers Lv45 = ルーンマスターの針付きの弓籠手（M）
  （Fine Bracers = 上質な弓籠手。Spined Bracers系と同名になっている）
- Runemastered Adorned Coat Lv80 = ルーンマスターの装飾ベスト（D）（Adorned Coat = 装飾コート）
- Runeforged Overclad Armour Lv73 = ルーンフォージの殺戮者の鎧（D）
  （Overclad Armour = オーバークラッドアーマー。metabot.gg では確認できず）

出典どうしで表記が違ったもの: Runeforged Umbral Garb Lv67 は metabot.gg で
ルーンフォージの影の服（表はこちら＝M）、PoE2DB のクラス一覧では
ルーンフォージの信者の服。Golden Blade は以前の版でゴールデンブレードと
していたが、metabot.gg・PoE2DB とも黄金の刃。

素の行が無く接頭辞版だけあるものが4件ある: Runeforged Elegant Focus Lv54、
Runeforged Magus Focus Lv61、Runemastered Verisium Cuffs Lv55
（=ルーンマスターのカルグールのカフス。metabot.gg のスラッグも verisium-cuffs）、
Runemastered Torment Jacket Lv65。

## Detail Files

カテゴリ全体を見るときに必要な範囲だけ開く。

- `glossary_bases_weapons.md` — 武器457件（M 456・D 1）。Quarterstaves 37、
  Crossbows 38、Staves 18、Spears 37、Sceptres 13、Talismans 31、Traps 22、
  Flails 13、Wands 17、Two Hand Maces 40、Two Hand Swords 31、Two Hand Axes 13、
  Bows 36、One Hand Maces 36、One Hand Swords 26、One Hand Axes 13、
  Daggers 23、Claws 13。武器ベース名を引くときに開く。
- `glossary_bases_offhand.md` — オフハンド256件（M 255・D 1）。Crest Shields 45、
  Targes 43、Tower Shields 57、Bucklers 49、Foci 51、Quivers 11。
  盾・フォーカス・矢筒を引くときに開く。
- `glossary_bases_helmets.md` — Helmets（兜）258件（M 257・D 1）。兜を引くときに開く。
- `glossary_bases_body_armours.md` — Body Armours（鎧）350件（M 283・D 67）。
  鎧を引くときに開く。
- `glossary_bases_gloves_boots.md` — Gloves（手袋）203件＋Boots（靴）191件
  （M 393・D 1）。手袋・靴を引くときに開く。
- `glossary_bases_jewellery_misc.md` — 装飾品・その他111件（M 108・D 3）。
  Amulets 24、Coin 1、Jewels 9、Charms 13、Belts 18、Mana Flasks 10、
  Life Flasks 9、Rings 27。アミュレット・指輪・ベルト・フラスコ・チャーム・
  ジュエルを引くときに開く。
- `data/bases_unverified_rows.md` — 以前の版で要確認としていた51行の扱い
  （2026-12-17に全行を出典で確認済み）。
