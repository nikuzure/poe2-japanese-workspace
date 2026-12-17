# モッド対訳ほかの出典差し替え（InfinityBuilds 由来データの除去） 2026-12-17

作業メモ（取得結果の控え）: /tmp/work/notes/mods_resource/evidence.md
スクリプト: /tmp/work/scripts/mods_league_rewrite.py, mods_glossary_rewrite.py, mods_asc_notes.py, mods_uniques_notes.py

## 取得方法
- poe2db.tw は curl ではプロキシで拒否（403）されたため、WebFetch で1ページずつ取得。PoE2DB の一部は WebFetch の保存コピー（2026-11-23〜12-16取得）。
- PoE2DB の装備クラス別モッド表（#ModifiersCalc）は JavaScript 読み込みで取得できず。代わりに「アイテム モッド」表のあるキーワードページ（Life, Mana, Spirit, Resistance, 各Resistance, Leech, Critical_hit, Movement_speed）を使用。Physical_damage / Armour / Attack_speed 等の大きいページは表が取れなかった。
- 残りは metabot.gg 日本語版（/ja_JP/path-of-exile-2/mods/<クラス> と /mods/<クラス>/<モッド>）の T1 行で確認。metabot で1回レート制限（429相当）があり、以後は4件ずつに減らして再取得。

## 件数（data/modifiers_common.md、96行）
- D・M（PoE2DB日本語版＋metabot両方で確認）: 33行
- M のみ: 60行
- D のみ: 3行（移動スピード、出血付与確率、出血悪化）
- 日本語未確認: 0行
- モッド名欄: 96行すべて InfinityBuilds の英語モッド名を廃止し、D/M で確認した日本語 T1 名（Lv・装備クラス付き）に置換（出血付与・悪化の2行はユニーク表記のまま）。
- 英語文: poe2database.com のまま。1行（武器クリティカル）だけ PoE2DB 英語版（De）に変更。旧 InfinityBuilds 英語版由来だった出血・状態異常の強度2行は poe2database.com で同文を確認。

## 件数（data/modifiers_league.md、96行）
- D（PoE2DB日本語版）: 素材 14行（D 9／D・M 2／D・A 3）、キーワード名 5行（仕組み説明は poe2crafting.com を自分の言葉で要約、「（要約）」表記）
- M（metabot.gg 日本語版）のみ: 2行（エルドラ・リスヴァの血の小瓶）。セヴィラは D・M／De
- P（poe2crafting.com 英語）: Bloodforged 64行＋キーワード1行（従来どおり英語のみ）
- V（vaal.tools）6行、A 1行、W 1行、gamingwithdaopa 1行（従来どおり）
- 日本語未確認「（日本語未確認）」: 74行（Bloodforged 64、Opening Blow関連 6、Bloodforged/Blood Marked/Opening Blow キーワード 3、Bloodstone of Sevira 1）。ほかに Sanguar Resin/Thread/Oil の新名3行は旧名の日本語のみ確認。
- FlameLitt と InfinityBuilds JP の出典表記は削除（Sanguine Iron も PoE2DB で直接確認できた）。

## 見つかった差異
1. 武器のクリティカルヒット率: poe2database.com は `+#% to Critical Hit Chance`、PoE2DB英語版は `#% increased Critical Hit Chance`（ローカル、T1 57〜66%）。日本語は D・M とも「クリティカルヒット率が#%増加する」。表は PoE2DB 側に合わせた。
2. 兜・手袋のクリティカル率 T1 は英語版 PoE2DB で of Ruin（Lv58）。日本語名は未確認（注意点に記載）。
3. 盾のブロック率 T1 とエナジーシールド% T1 が metabot 日本語版でどちらも「断固たる」。
4. アーマー＋ES% の T1 名が metabot で「教浸されし」（2回取得して同じ表示）。表記どおり収録。
5. 血の小瓶: PoE2DB日本語版のリーグページでは エルドラ・リスヴァ が両方「防具またはベルトの…」と取れた（取得ツールも割り当てに自信なしと回答）。metabot ではエルドラ=「防具の…」（使用先 レア防具またはベルト）、リスヴァ=「アミュレットまたは指輪の…」。表は metabot に合わせ注記。
6. セヴィラの血の小瓶: 日本語は D・M とも「アミュレットまたは指輪」。英語版 PoE2DB は説明文 "Amulet or Belt"、使用方法 "amulet or ring" で英語版内でも不一致。
7. 血石の原石: PoE2DB は「レアのジュエルの…」、metabot は「ジュエルの…」（使用先レアジュエル）。
8. 盾の追加物理ダメージ軽減: metabot でも「物理ダメージ軽減率が8%される」と途中で切れた表示 → 引き続き未収録。
9. 串刺しの強度: metabot ジュエルで日本語「串刺しの強度が#%増加する」を確認。英語文は未確認のため未収録のまま。
10. クエスト Reaching Clearfell: PoE2DB日本語版 Act_1 で「クリアフェルに到着」を確認（ファイルの表記と一致）。同一覧では Finding_the_Forge が「鍜治場探し」（鍜＝U+925C）と取れた。ファイルは「鍛冶場探し」。取得ツールの読み違いの可能性もあるので、気になるなら別途確認を（このファイルの該当行は私の担当外なので未変更）。
11. アセンダンシー（glossary_ascendancy_nodes.md）: PoE2DB日本語版の個別ページで
    - The Mhacha's Gift →「マハの贈り物」（本文の名前を変更。旧記録「マハチャの贈り物」を注記）
    - ...and Protect me from Harm →「...そして危害から我を守り給え」（本文の名前を変更。旧記録「外から」を注記）
    - Marked for Death（アセンダンシー）→ ノード名「死の印」、「死の標的」は同ページでバフ名（本文の名前を変更）
    - First Blood → 見出し「最初の流血」・詳細欄「ファーストブラッド」が両方あり、未確定のまま（PoE2DB の表示として注記）
    - Tale Woman's Attunement → PoE2DB に削除表示なしで掲載。ローカル1.0データに無い件は要確認のまま
    - Myriad Flurry → PoE2DB日本語版も耐久力50%低下（英語データは40%）。注記の出典を PoE2DB に変更
   いずれも InfinityBuilds の別表記は不要になったため削除（クレジット付き別表記も残していない）。
12. uniques_index.md / uniques_tablet_relic_ja.md: 英語名の照合だけに使ったと書き直し（一覧は転載していない旨）。差の5件の注記は短い事実の記述として残した。「収集できた英語名432件」「509件」の件数表記は削除。

## 出典の利用条件（確認したもの）
- poe2database.com /terms: ゲームのテキスト・データは GGG に帰属と明記。サイト自身のデータの転載・再利用についての制限や許可の記載なし。最終更新日の記載なし。
- metabot.gg: フッターに「© 2026 MetaBot LLC. 無断転載を禁じます。」、データは PoE2 クライアント由来と記載。利用規約ページの中身は未確認。依頼文の「非商用・クレジット＋リンクで再利用可」とは別に、フッターの「無断転載禁止」表示があることを本人に伝えておくのがよいと思う。
- poe2crafting.com: 利用規約ページへのリンクなし。「GGGと無関係」「ゲームデータは poe2db から」と記載。日本語欄はこの英語記事の内容を要約し、原文は転載していない（Bloodforged の英語モッド文64行は従来どおり記録）。
- PoE2DB: フッターに CC BY-NC-SA 3.0 の表記（/jp/Modifiers ページで確認）。

## CREDITS.md に入れる行（案）
- PoE2DB（https://poe2db.tw/jp/ ・ https://poe2db.tw/us/ ）— モッド文の日本語・英語表記、モッド名、リーグ素材の日本語名と説明文、クエスト名・アセンダンシーノード名の確認。CC BY-NC-SA 3.0。
- metabot.gg（https://metabot.gg/ja_JP/path-of-exile-2/mods ・ https://metabot.gg/ja_JP/path-of-exile-2/currency ）— 装備クラス別モッドの日本語効果文と T1 モッド名、血の小瓶・血石の原石の説明文。© MetaBot LLC、非商用でクレジットとリンクを付けて参照。
- PoE2 Database（https://poe2database.com/mods ）— モッドの英語効果文。
- poe2crafting.com（https://poe2crafting.com/guides/poe2-reforging-bench-forgemarks ）— フォージマーク／ブラッドマークの仕組み（要約）と Bloodforged モッドの英語一覧。
- （InfinityBuilds のモッド一覧・クエスト一覧は使っていない。ユニークの英語名照合にのみ参照した: https://poe2.infinitybuilds.gg/en/database/uniques ）

## glossary.md のカバー率表に入れる行（案）
26行目（「通常567系統」は InfinityBuilds の件数なので差し替え）を次に置き換え:

| モッド文 | 192（頻出96＋リーグ96、2026-12-17追加・同日出典差し替え） | 通常1146グループ（metabot.gg集計）＋リーグ系 | 頻出分とリーグモッド（Bloodmark/Forgemark/Bloodforged等）。日本語はPoE2DB日本語版・metabot.gg日本語版で確認。リーグのBloodforged等74行は日本語未確認（英語文で記録）。詳細は `glossary_modifiers.md` | `glossary_modifiers.md` |
