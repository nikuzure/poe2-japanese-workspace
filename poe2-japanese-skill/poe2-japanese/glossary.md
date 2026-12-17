# Path of Exile 2 英語→日本語 対訳表

- 出典: PoE2DB 日本語版（https://poe2db.tw/jp/）と metabot.gg 日本語版（https://metabot.gg/ja_JP/path-of-exile-2/ 。ノータブル・ベースアイテム・モッドの主な出典）を中心に、poe.ninja日本語版・英日併記の日本語ガイドで実際に確認できたもののみ収録。推測した日本語名は入れていない。各カテゴリの出典・検証方法は詳細ファイル冒頭に明記。
- 作成日: 2026-12-14（PoE2 1.0 / Conquerors of Wraeclast 時点）
- 使い方: 英語で検索・計算し、ユーザーに言うときだけこの表で日本語名に変換する。表本体はカテゴリ別の詳細ファイル（末尾の Detail Files）にある。**詳細ファイルは全文読まず、`python scripts/lookup.py "名前"` で該当行だけ引く**（日本語・英語のどちらでも可。Python が無ければ、スキルのフォルダで `grep -n '^| Perforate ' glossary_*.md`。日本語名からの逆引きは `grep -n '斬撃のスタンス' glossary_*.md`）。
- 表にない用語は `https://poe2db.tw/jp/<English_Name>`（アンダースコア区切り）で直接確認する。確認できたら該当する詳細ファイルに足す。表にない＝存在しない、ではない。
- 効果欄: （要約）は1行要約、（未取得）／「—」は名前のみ確認。数値・条件はビルド判断前に必ず原文ツールチップ全文を確認すること。PoE2DB日本語ページは抽出時にキーワードが欠落することがある（（抽出欠落）と注記した行）。
- 出典列: ノータブル（`glossary_passives_notables_*.md`）とベースアイテム（`glossary_bases_*.md`）の表は、最後の列「出典」に行ごとの出典がある（D＝PoE2DB 日本語版、M＝metabot.gg 日本語版、D・M＝両方で同じ表記）。英語名での検索（`^| 英語名 `）はそのまま使える。
- 補足データ（切替式ノータブル全クラス一覧・モッド文・ユニーク索引・ベースの旧要確認行の確認結果）は `data/` にある。収集原本・検証記録は公開版には含めていない（各ファイルでは「非公開」と書く）。
- 「ローカルDB」「ローカル1.0データ」「ローカルツリーデータ」は、作者が手元で読んだゲームデータ（主にクライアント1.0.0.2時点、非公開）を指す。

## カバー率（2026-12-14作成、2026-12-15〜17更新分を反映）

| カテゴリ | 収録 | 推定総数 | 状態 | 詳細ファイル |
|---|---|---|---|---|
| アクティブ＋スピリットスキル | 406 | 約369〜416 | 原石彫刻可能分は全件（2026-12-15検証で欠落26件追加）。効果欄は全件（要約）、数値詳細はSkewerのみ | `glossary_skills.md` |
| サポートジェム | 603（通常486＋原石一覧外27＋リネージュ90） | 約570〜616 | 原石彫刻可能分は全件。リネージュ90件の日本語名は2026-12-15検証で全件確認済み。原石一覧外27件は入手経路未確認 | `glossary_supports.md` |
| キーストーン | 38 | 38 | メインツリー全件（タイムレスジュエル用8件除く） | `glossary_passives.md` |
| ノータブル | 1,066 | 1,066 | 全件（2026-12-17 出典を作り直し: D・M 244／D 7／M 815、各行に出典列。D＝PoE2DB日本語版の個別ページ、M＝metabot.gg日本語版ノータブル一覧。日本語名未確認0） | `glossary_passives.md` |
| アセンダンシークラス | 26 | 26 | 全件（下表。Lich の切替版 Abyssal Lich＝アビサルリッチは表の下に別記） | このファイル |
| アセンダンシーノード | 307 | 約200（小型除く） | 全26クラス（小型パッシブ除く、選択肢サブノード含むため総数推定より多い） | `glossary_ascendancy_nodes.md` |
| 通貨／オーブ | 89（コア38＋他51） | コア38＋ | コア全件。エッセンス/お告げ/ルーン/ソウルコアは代表＋段階名規則 | `glossary_currency.md` |
| ベースアイテム | 1,826 | 1,826 | 全件（2026-12-17 出典を差し替え: metabot.gg 日本語一覧 1,752行・PoE2DB 日本語版 74行で1行ずつ確認、各行に出典列。日本語名未確認0行。Keyblade/Ethereal Blade は日本語名未確認で未収録、Waystone/石板/レリック対象外） | `glossary_bases.md` |
| ボス | 84 | キャンペーン69＋試練等 | キャンペーン＋試練/エンドゲーム主要＋リーグ任意3体（マップボス約70体未収集） | `glossary_bosses_areas_quests.md` |
| エリア | 97 | キャンペーン約96 | キャンペーン全件（Atlasマップ約236件未収集） | `glossary_bosses_areas_quests.md` |
| クエスト | 39行（重複除く38件） | 107 | キャンペーンのメイン＋主要サイド | `glossary_bosses_areas_quests.md` |
| モッド文 | 192（頻出96＋リーグ96、2026-12-17追加・同日出典差し替え） | 通常1146グループ（metabot.gg集計）＋リーグ系 | 頻出分とリーグモッド（Bloodmark/Forgemark/Bloodforged等）。日本語はPoE2DB日本語版・metabot.gg日本語版で確認。リーグのBloodforged等74行は日本語未確認（英語文で記録）。詳細は `glossary_modifiers.md` | `glossary_modifiers.md` |
| ユニークアイテム | 532（うち日本語名519） | — | 英語名・日本語名・ベースタイプ・部位・必要レベル（一部）。日本語名は PoE2DB 日本語版（2026-12-17）。未確認13件の一覧と注意は `data/uniques_index.md` | `glossary_uniques_local_*.md` |

ユニークアイテムは532件中519件に日本語名がある。残り13件は英語名のまま未確認と明記する（自然なカタカナでも推測で断定しない）。

## アセンダンシークラス（全26）

| English | 日本語 |
|---|---|
| Master at Arms | 武具マスター |
| Knight | ナイト |
| Amazon | アマゾン |
| Deadeye | デッドアイ |
| Pathfinder | パスファインダー |
| Titan | タイタン |
| Warbringer | ウォーブリンガー |
| Smith of Kitava | キタヴァの鍛冶屋 |
| Infernalist | インファーナリスト |
| Blood Mage | ブラッドメイジ |
| Lich | リッチ |
| Stormweaver | ストームウィーバー |
| Chronomancer | クロノマンサー |
| Invoker | インヴォーカー |
| Martial Artist | マーシャルアーティスト |
| Assassin | アサシン |
| Infiltrator | インフィルトレイター |
| Acolyte of Chayula | チャユラの信奉者 |
| Gemling Legionnaire | ジェムリングリージョネア |
| Witchhunter | ウィッチハンター |
| Tactician | タクティシャン |
| Oracle | オラクル |
| Shaman | シャーマン |
| Spirit Walker | スピリットウォーカー |
| Disciple of Varashta | ヴァラシュタの弟子 |
| Ritualist | リチュアリスト |

確認済みの個別対訳: Pit Fighter = 闘技場の戦士、Blood of the Arena = 闘技場の血（2026-12-14 PoE2DB日本語版で確認）。Blood Loss = 失血。

Abyssal Lich = アビサルリッチ（Lich の切替版のアセンダンシー。上の表の26件には数えていない。poe2db.tw/jp、2026-12-17確認）。

確認済みの用語（poe2db.tw/jp、2026-12-17確認）:
- Blood-Soaked = 血塗れ、Sand-Ingrained = 砂まみれ（どちらも /jp/Ready_Stance の説明文。スタンスにいないとき、消費してブラッド／サンドスタンス中として扱われるバフ）
- Broken Stance = 姿勢崩し（敵側のデバフ。/jp/Broken_Stance）
- Critical Weakness = クリティカルウィークネス（/jp/Critical_Weakness）
- Sundered Armour = アーマー寸断（/jp/Sundered_Armour。同じページに別項目の見出し「断裂されたアーマー」もある。同英語名注意。完全アーマー破壊中の敵に付くデバフは「アーマー寸断」）
- Engage = エンゲージ（1.0.0c で日本語クライアントの誤表示「エンレイジ」を修正。PoE2DB 日本語版は 2026-12-17 時点でまだ「エンレイジ」）

## 同名・番号ずれの注意

- 全対訳表の機械監査（2026-12-15）: 日本語名が重なる群38件、英語名が重なる群38件。危険な行には効果欄末尾に「※同名注意／※同英語名注意」を付けた（93行）。該当行は `grep -n '同名注意' glossary_*.md` で一覧できる（監査記録は非公開）。同名は斬撃のスタンスだけではない（麻痺・火炙り・激痛・アンリーシュ等）。名前を言う時はカテゴリを明記する。
- サポート Cleaving Stance とパッシブ Slicing Stance はどちらも「斬撃のスタンス」で別物。逆引き・報告時はサポートかパッシブかを明記する。
- ノータブル Devastation は同名2件（どちらも「壊滅」、効果が違う）、Strike True も同名2件（的確な一撃／精確な一撃）。効果文で区別する。
- サポートの番号ずれ: Heavy Projectiles II の日本語名は「重量投射物 I」（Iと同名）。Open Wound は「生傷」、Open Wound II は「生傷 I」。Corrupting Cry I / II は「コラプティングクライ 1 / 2」（算用数字）。Pin と Pinned はどちらも「足止め」。
- ベースアイテムは同じ日本語名で別ベースがある（例: 整列のフォーカス = Array Buckler / Arrayed Focus、要塞のサバトン = Bastion Lv59 / Fortress Lv75）。ドロップレベルで区別する。一覧は `glossary_bases.md` 冒頭。
- クエスト The Trail of Corruption（穢れの痕跡）は Act 1 と Act 2 の両方に出るため2行ある。

## 表記ゆれ（ソース間で不一致だったもの）

基本方針は PoE2DBタイトル ＞ navi ＞ gamerch/poe2way ＞ 旧Game8日本語版。

- Areagne: 忘却の魔女、アリアグネ（gamerch）／ 忘れられた魔女、アリアグネ（Game8日本語）
- Tor Gul: 冒涜者、トール・ガル（navi）／ 冒険者、トール・ガル（gamerch、誤記と思われる）
- Mawdun Quarry: マウドゥンの採石場 ／ マウドゥン採石場
- Traitor's Passage: 裏切り者の通路 ／ 裏切りの通路
- Chimeral Wetlands: キメラの湿地 ／ キメラル湿地
- The Azak Bog: アザク湿原 ／ アザク湿地
- Heart of the Tribe: エリア名 部族の中心 ／ クエスト文中「部族の心臓」
- Blighted Crypt: 感染した納骨堂（PoE2DBタイトル）／ 荒廃した地下墓所（navi）
- Plaza of Patrons: パトロンプラザ（PoE2DB）／ パトロンのプラザ（gamerch・クエスト文）
- Phanos: オーリア最後の弟子、ファノス（PoE2DB）／ オーリアス最後の弟子、ファノス（gamerch）
- Paulius: パウリウス ／ バウリウス（gamerch）
- Nero: ボス欄 ユートピアの教皇、ネロ ／ 目標文「ユートピアの大神官、ネロ」
- The Slithering Dead: 蛇まみれの死者 ／ 這い寄る死者（gamerch）
- Zarokh: 時のザロク（metabot）／ ザロク・ザ・テンポラル（別ガイド）、時空のザロック（旧Game8）。PoE2DBの該当URLは404で直接確認できず
- Acolyte of Chayula: チャユラの信奉者（PoE2DB個別ページのタイトル、本表で採用）／ チャユラの門弟（PoE2DBアセンダンシー一覧の旧キャッシュ、gamerch のクラスページ）。日本語名で探すときは両方で検索する
- Kitava: クライアント内でも表記が割れる。キタヴァの鍛冶屋・キタヴァの刻印・キタヴァの貪欲 ／ キタバの刻印・キタバへの捧げもの（いずれも PoE2DB日本語版どおり）。日本語名で探すときは「キタヴァ」と「キタバ」の両方で検索する
- Celestial Concoction: 天上の調合訳（PoE2DB日本語版どおり。「調合薬」の誤字に見えるが、クライアント表記のまま残している。直さない）
- 旧Game8日本語版は全体に古い訳が多い（例: 灰の裁定者、錆びた王、死刑執行人）ため採用していない

## 主な未収集・今後の課題

- リネージュサポートの日本語名は2026-12-15に全90件確認済み（PoE2DB日本語版リネージュ一覧は更新が遅れているため、poe2way一覧の英日併記で確認）。Sevira's Hunger / Silas' Hunger、Sevira's Wrath の英語名は出典間で表記が割れており要確認。
- スキル: 2026-12-15検証で欠落26件を追加済み（Concussive Trap / Fire Trap 等）。効果欄は要約で、ダメージ倍率・持続時間等の数値は含まない（Skewer除く）。Withering Presence（ウィザリングプレゼンス／衰弱の存在感）や弾薬系（ラウンド／弾）の表記ゆれ未解消。
- 原石一覧にないサポートは、ローカルDBでliveな27件だけ「原石一覧外」として収録（Ricochet III 等。入手経路は未確認）。Ferocity 等のDB非liveのものは未収録。1.0で削除・入手不可になった旧サポート（Bleed I〜IV等）も含めていない。
- タイムレスジュエル用キーストーン8件、アセンダンシーの小型パッシブ。
- 通貨: エッセンス19系統×4段階・ルーン200件超・お告げ50件は代表＋段階名規則のみ（段階名の機械生成は例外があるため個別確認。例: 氷のエッセンス通常品は「氷晶のエッセンス」）。ヴァール系インフューザー、カタリスト、合金、アビス骨等は英語名との対応未確認のため未収録。
- ベース: Keyblade（両手剣）/ Ethereal Blade（短剣）の日本語名未確認。Waystone/石板/レリック系は対象外。
- マップボス約70体、Atlasマップ約236件、リーグ／エンドゲームクエストの大半（推定総数107件中39行収録）。
- ノータブルの効果文は2026-12-17に出典（PoE2DB日本語版・metabot.gg日本語版）の表示どおりに作り直した。出典の表示が英語のままの条項（4件）と、日本語表示と英語データの数値・条件の差異は行内注記にした。日本語名は全件出典で確認済みだが、効果数値はゲーム内ツールチップで確認すること。poe.ninja日本語版での全件照合は未実施。

## Detail Files

表本体はすべてここにある。全文は読まず、英語名（または日本語名）で `grep -n` して該当行だけ引く。各ファイル冒頭の出典・収録範囲・注意は、ファイル読み取りの範囲指定（offset/limit）で冒頭だけ読む。

- `glossary_skills.md` — アクティブ＋スピリットスキル406件（全件に効果要約）。スキル名を引くとき。
- `glossary_supports.md` — サポートジェム603件（通常486＝原石ティア順、原石一覧外27、リネージュ90）。サポート名・リネージュの日本語名確認状況を引くとき。
- `glossary_passives.md` — キーストーン38件＋ノータブル1,066件（英語名アルファベット順、効果文付き）。パッシブ名を引くとき。末尾にカバー率・検証経緯。
- `glossary_ascendancy_nodes.md` — アセンダンシーノード307件（全26クラス別、小型パッシブ除く）。アセンダンシー固有ノードを引くとき。
- `glossary_currency.md` — 通貨／オーブ89件（コア38＋ヴァール系・エッセンス・お告げ・ルーン・ソウルコア代表）。オーブ名と段階名の規則を引くとき。
- `glossary_bases.md` — ベースアイテム1,826件（クラス別、ドロップレベル付き）。装備ベース名を引くとき。冒頭に出典（行ごとの出典列 M／D）、同名注意、出典の利用条件。
- `glossary_bosses_areas_quests.md` — ボス84体・エリア97件・クエスト39行（Act別）。キャンペーンの固有名詞を引くとき。
- `glossary_modifiers.md` — モッド文192件の索引（頻出96＋リーグ96、本体は `data/modifiers_common.md` と `data/modifiers_league.md`）。アイテムモッドの日本語効果文・リーグモッド名を引くとき。
- `glossary_uniques_local_armour.md` / `glossary_uniques_local_weapons.md` / `glossary_uniques_local_jewellery_misc.md` — ユニーク532件（日本語名519件）。ユニークの名前・ベース・部位を引くとき。
- `data/switchable_notables.md` — 切替式ノータブル42個の全クラス一覧。クラスで名前・効果が変わるノードを確かめるとき。
- `data/uniques_index.md` — ユニーク一覧の索引・件数・他ソースとの食い違い。
- `data/uniques_tablet_relic_ja.md` — ユニーク石板・レリック16件の英日対訳。
- `data/bases_unverified_rows.md` — 以前の版で要確認だった51行の確認結果（2026-12-17に全行確認済み、要確認0行）。出典どうしで表記が違う行は `glossary_bases.md` の「要確認」節。
