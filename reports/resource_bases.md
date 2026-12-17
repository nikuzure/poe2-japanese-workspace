# ベースアイテム対訳の出典差し替え（InfinityBuilds 由来データの除去）ログ

- 作業日: 2026-12-17
- 対象: `poe2-japanese/glossary_bases.md`、`glossary_bases_*.md`（6本）、`data/bases_unverified_rows.md`
- 作業用スクリプト: `/tmp/work/scripts/bases_match.py`、`bases_decide.py`、`bases_rewrite.py`、`bases_rewrite2.py`
- 取得データ（非公開・作業用）: `/tmp/work/dl_bases/`（metabot.gg クラス別ページ36本の「日本語名 | スラッグ | DropLv」抜き出し、PoE2DB の抜き出し、判定結果 `decide.json`）

## やり方

1. metabot.gg 日本語版のクラス別ページ（`https://metabot.gg/ja_JP/path-of-exile-2/base-items/c/<slug>`、36クラス）を WebFetch で1本ずつ順に読み、各行の「日本語名・リンク先スラッグ・DropLv」を抜き出した。スラッグは英語名から作られている（例 `runeforged-twig-circlet`、バリアントは `...-four...` の内部ID付き）。429 は一度も出なかった。
   - 鎧ページは本文が長く、WebFetch の上限（12万字）で DropLv67 以降の約70行が読めなかった。
2. 判定（`bases_decide.py`）: 表の各行について、英語名から作ったスラッグ・クラス・DropLv・日本語名が metabot.gg の行と一致したら **M**。スラッグが一意に一致し日本語名だけ違う行は metabot.gg の日本語名を採用（1行: Golden Blade）。
   抜き出しの読み違いがあっても「一致しない」側に倒れるだけで、誤って M になることはない（表側の英語名・日本語名・DropLv と独立に一致した行だけが M）。
3. metabot.gg で取れなかった行は PoE2DB 日本語版で確認（**D**）: 鎧クラス一覧 https://poe2db.tw/jp/Body_Armours （リンク先 `/jp/<英語名>` 付きで抜き出し。WebFetch の注記では 2026-12-11 時点の保存コピー）と、個別ページ19本（Runemastered 鎧10本、Runeforged Overclad Armour、Golden Wreath/Caligae/Obi/Hoop/Flame、Golden Blade、Energy Blade、Prospero's Coin）。
4. bases_slug_*.md（ノート）の42件は、metabot.gg の個別ページの日本語名とスラッグの対で、今回の一覧取得で全部同じ対が出た（別途使う必要なし）。InfinityBuilds のノートは出典として使っていない。

## 件数（コーディネーターが glossary.md・CREDITS.md に入れる数字）

- 全1,826行: **M（metabot.gg）1,752行 / D（PoE2DB）74行 / 日本語名未確認 0行**

- `glossary_bases_body_armours.md`: M 283 / D 67 / 未確認 0
- `glossary_bases_gloves_boots.md`: M 393 / D 1 / 未確認 0
- `glossary_bases_helmets.md`: M 257 / D 1 / 未確認 0
- `glossary_bases_jewellery_misc.md`: M 108 / D 3 / 未確認 0
- `glossary_bases_offhand.md`: M 255 / D 1 / 未確認 0
- `glossary_bases_weapons.md`: M 456 / D 1 / 未確認 0

- 日本語名を変えた行: 3行
  - Overclad Armour Lv73: 重装のアーマー → オーバークラッドアーマー（D）
  - Runeforged Overclad Armour Lv73: ルーンフォージの重装のアーマー → ルーンフォージの殺戮者の鎧（D、個別ページで確認）
  - Golden Blade Lv1: ゴールデンブレード → 黄金の刃（M。PoE2DB 個別ページも黄金の刃）
- 「（日本語名未確認）」になった行: なし（0行）。
- `data/bases_unverified_rows.md` の旧51行: 全行が M（48）か D（3）で確認できたので、ファイルを「確認結果」に書き換えた（要確認0行、うち2行は日本語名変更）。ファイル名は他ファイルから参照されているのでそのまま。

## D になった74行


- Body Armours | Golden Mantle | 黄金の外套 | Lv20
- Body Armours | Runeforged Conqueror Plate | ルーンフォージの征服者のプレート | Lv67
- Body Armours | Runeforged Corvus Mantle | ルーンフォージの鴉の外套 | Lv67
- Body Armours | Umbral Garb | 影の服 | Lv67
- Body Armours | Conqueror Plate | 征服者のプレート | Lv67
- Body Armours | Corvus Mantle | 鴉の外套 | Lv67
- Body Armours | Shrouded Mail | シュラウドメイル | Lv70
- Body Armours | Slipstrike Vest | スリップストライクベスト | Lv70
- Body Armours | Runeforged Shrouded Mail | ルーンフォージのシュラウドメイル | Lv70
- Body Armours | Runeforged Slipstrike Vest | ルーンフォージのスリップストライクベスト | Lv70
- Body Armours | Runeforged Primal Markings | ルーンフォージの原始の刻印 | Lv70
- Body Armours | Runeforged Rambler Jacket | ルーンフォージの散策者のジャケット | Lv70
- Body Armours | Runeforged Conjurer Mantle | ルーンフォージの祈祷師の外套 | Lv70
- Body Armours | Runeforged Flowing Raiment | ルーンフォージの緩やかな装束 | Lv70
- Body Armours | Runeforged Ornate Plate | ルーンフォージの華美なプレート | Lv70
- Body Armours | Runemastered Strider Vest | ルーンマスターのストライダーベスト | Lv70
- Body Armours | Runemastered Ancient Mail | ルーンマスターの古代のメイル | Lv70
- Body Armours | Runemastered Revered Vestments | ルーンマスターの畏敬の祭服 | Lv70
- Body Armours | Runemastered Havoc Raiment | ルーンマスターの破壊の装束 | Lv70
- Body Armours | Runemastered Exquisite Vest | ルーンマスターの精巧なベスト | Lv70
- Body Armours | Runemastered Corvus Mantle | ルーンマスターの鴉の外套 | Lv70
- Body Armours | Primal Markings | 原始の刻印 | Lv70
- Body Armours | Ancient Mail | 古代のメイル | Lv70
- Body Armours | Rambler Jacket | 散策者のジャケット | Lv70
- Body Armours | Conjurer Mantle | 祈祷師の外套 | Lv70
- Body Armours | Flowing Raiment | 緩やかな装束 | Lv70
- Body Armours | Ornate Plate | 華美なプレート | Lv70
- Body Armours | Runeforged Zenith Vestments | ルーンフォージの天頂の祭服 | Lv73
- Body Armours | Runeforged Enlightened Robe | ルーンフォージの悟りのローブ | Lv73
- Body Armours | Runeforged Assassin Garb | ルーンフォージの暗殺者の服 | Lv73
- Body Armours | Runeforged Abyssal Cuirass | ルーンフォージの深淵の胴鎧 | Lv73
- Body Armours | Runeforged Adorned Coat | ルーンフォージの装飾コート | Lv73
- Body Armours | Runeforged Overclad Armour | ルーンフォージの殺戮者の鎧 | Lv73
- Body Armours | Runemastered Assassin Garb | ルーンマスターの暗殺者の服 | Lv73
- Body Armours | Zenith Vestments | 天頂の祭服 | Lv73
- Body Armours | Enlightened Robe | 悟りのローブ | Lv73
- Body Armours | Assassin Garb | 暗殺者の服 | Lv73
- Body Armours | Abyssal Cuirass | 深淵の胴鎧 | Lv73
- Body Armours | Adorned Coat | 装飾コート | Lv73
- Body Armours | Overclad Armour | オーバークラッドアーマー | Lv73
- Body Armours | Utzaal Cuirass | ウトザールの胴鎧 | Lv75
- Body Armours | Death Mail | デスメイル | Lv75
- Body Armours | Runeforged Utzaal Cuirass | ルーンフォージのウトザールの胴鎧 | Lv75
- Body Armours | Runeforged Death Mail | ルーンフォージのデスメイル | Lv75
- Body Armours | Runeforged Wyrmscale Coat | ルーンフォージのワームスケイルコート | Lv75
- Body Armours | Runeforged Death Mantle | ルーンフォージの死の外套 | Lv75
- Body Armours | Runeforged Sacramental Robe | ルーンフォージの聖餐のローブ | Lv75
- Body Armours | Runeforged Falconer's Jacket | ルーンフォージの鷹匠のジャケット | Lv75
- Body Armours | Runemastered Arcane Raiment | ルーンマスターのアーケインの装束 | Lv75
- Body Armours | Wyrmscale Coat | ワームスケイルコート | Lv75
- Body Armours | Death Mantle | 死の外套 | Lv75
- Body Armours | Sacramental Robe | 聖餐のローブ | Lv75
- Body Armours | Falconer's Jacket | 鷹匠のジャケット | Lv75
- Body Armours | Warlord Cuirass | ウォーロードの胴鎧 | Lv80
- Body Armours | Seastorm Mantle | シーストームの外套 | Lv80
- Body Armours | Runeforged Warlord Cuirass | ルーンフォージのウォーロードの胴鎧 | Lv80
- Body Armours | Runeforged Seastorm Mantle | ルーンフォージのシーストームの外套 | Lv80
- Body Armours | Runeforged Thane Mail | ルーンフォージの族長のメイル | Lv80
- Body Armours | Runeforged Corsair Coat | ルーンフォージの海賊のコート | Lv80
- Body Armours | Runeforged Austere Garb | ルーンフォージの禁欲の衣 | Lv80
- Body Armours | Runeforged Feathered Raiment | ルーンフォージの羽付きの装束 | Lv80
- Body Armours | Runemastered Primal Markings | ルーンマスターの原始の刻印 | Lv80
- Body Armours | Runemastered Adorned Coat | ルーンマスターの装飾ベスト | Lv80
- Body Armours | Thane Mail | 族長のメイル | Lv80
- Body Armours | Corsair Coat | 海賊のコート | Lv80
- Body Armours | Austere Garb | 禁欲の衣 | Lv80
- Body Armours | Feathered Raiment | 羽付きの装束 | Lv80
- Boots | Golden Caligae | 黄金のカリガ | Lv12
- Helmets | Golden Wreath | 黄金の花冠 | Lv12
- Coin | Prospero's Coin | プロスペロのコイン | Lv1
- Belts | Golden Obi | 金の帯 | Lv12
- Rings | Golden Hoop | 黄金の指輪 | Lv12
- Tower Shields | Golden Flame | 黄金の炎 | Lv15
- One Hand Swords | Energy Blade | エナジーブレード | Lv1

## 不確かな点・注意

- Runeforged Overclad Armour = ルーンフォージの殺戮者の鎧（PoE2DB）は、素の Overclad Armour（オーバークラッドアーマー）と語が合わない。metabot.gg では読めなかった範囲。PoE2DB の表記どおりにして、索引の「要確認」に入れた。
- Runeforged Umbral Garb: metabot.gg はルーンフォージの影の服（表はこちら、M）、PoE2DB クラス一覧はルーンフォージの信者の服。出典どうしで違う。索引に記載。
- 旧「要確認（転記通り）」6件（調和のフォーカス、秘教の冠、羽根飾りの帽子×2、針付きの弓籠手、装飾ベスト）は、metabot.gg／PoE2DB の表記でも同じだった。出典の表記どおりとして要確認節に残した（＋Overclad で7件）。
- Golden Bracers / Golden Visage: 表は DropLv12、metabot.gg の一覧は Lv1 の行だけ（スラッグ・日本語名は一致したので M）。レベル違いの統合バリアントとして索引に記載。
- 統合バリアントの追加判明: Ascetic Garb の Lv45 バリアント = 禁欲の衣（metabot.gg）で、Austere Garb Lv80 = 禁欲の衣（PoE2DB）と同名。Runeforged Fur Plate Lv38 バリアント = Lv4 と同名。索引の統合バリアント・同名注意に追記。
- 抜き出しは WebFetch（小さなモデルがページを読んで返す）経由。M は表側データと4項目一致した行だけなので誤判定の余地は小さいが、D の74行は PoE2DB の表示を1回読んだだけ（鎧クラス一覧は保存コピー）。PoE2DB はゲーム側の修正が遅れることがある（SKILL.md の注意どおり）。
- metabot.gg の再取得をしていないクラスはない（36クラスすべて今回取得）。Coin（Prospero's Coin）は metabot.gg にクラスページが無く D。

## 他ファイルで直す必要がある箇所（私は触っていない）

- `glossary.md` 22行目（カバー率表のベースアイテム行）。案:
  `| ベースアイテム | 1,826 | 1,826 | 全件（2026-12-17 出典を差し替え: metabot.gg 日本語一覧 1,752行・PoE2DB 日本語版 74行で1行ずつ確認、日本語名未確認0行。Keyblade/Ethereal Blade は日本語名未確認で未収録、Waystone/石板/レリック対象外） | `glossary_bases.md` |`
  （2列目の「1,826（InfinityBuilds掲載分）」は「1,826」に）
- `glossary.md` 132行目: `data/bases_unverified_rows.md` の説明「要確認の51行」→「以前の版で要確認だった51行の確認結果（2026-12-17に全行確認済み、要確認0行）」
- `glossary.md` 125行目: 「冒頭に同名注意と公開利用時のクレジット条件」はそのままで可（索引に出典・クレジット条件あり）。
- `SKILL.md` 337〜339行目: 「ベースのうち手動確定96件は根拠が弱く…残余51行…」を削除し、例えば「ベースアイテムは各行に出典（M=metabot.gg / D=PoE2DB）を付けてある。D の行と、出典どうしで表記が違う行（`glossary_bases.md` の要確認）は、取引検索など日本語名が決定的な場面ではゲーム内表示で確かめる」に。
- `CREDITS.md`（リポジトリ直下）:
  - 18行目 InfinityBuilds の用途から「ベースアイテム全件の日本語名」を削除。
  - 19行目 metabot.gg の用途を「ベースアイテムの日本語名と英日対応（日本語ベース一覧 https://metabot.gg/ja_JP/path-of-exile-2/base-items 、1,752行）…」に。クレジット表記「データ: metabot.gg」＋上記ページへの通常リンク。
  - 17行目 PoE2DB の用途に「ベースアイテムの日本語名（74行）」を追加。
  - 42行目 `glossary_bases*.md` 行の出典を「metabot.gg（日本語ベース一覧・クラス別ページ、1,752行）、PoE2DB 日本語版（クラス一覧・個別ページ、74行）」に（InfinityBuilds を削除）。

