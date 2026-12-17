# 出典差し替え後の反映作業ログ（2026-12-17）

対象: /tmp/work/repo（README.md、CREDITS.md、poe2-japanese/）
作業前の控え: /tmp/work/repo_before_apply/（このログの作業直前の状態）
スクリプト: /tmp/work/scripts/apply_resource_edits.py（本体、各置換は1か所一致を確認）、apply_resource_fix2.py（CREDITS のユニーク行の微修正）、apply_gate.py（r3v_gate.py＋README一覧チェック）、apply_colcheck.py（4列表と出典件数の確認）

## 1. 3本のログの「コーディネーター向け」修正を反映

- glossary.md
  - 3行目の出典説明に metabot.gg 日本語版（ノータブル・ベース・モッドの主な出典）を追加
  - 新しい箇条「出典列」を追加（ノータブル／ベースの表は最後の列「出典」に D／M／D・M。`^| 英語名 ` の検索はそのまま使える）
  - カバー率表: ノータブル行（D・M 244／D 7／M 815、未確認0）、ベース行（metabot 1,752・PoE2DB 74、未確認0。「InfinityBuilds掲載分」「手動確定96」「残余51」を削除）、モッド行（通常1146グループ〈metabot集計〉、日本語未確認74行）
  - 「ノータブルの効果文には InfinityBuilds 由来の文字化け11件…」を、出典どおりに作り直した旨と行内注記の説明に置換
  - Detail Files: glossary_bases.md の説明、data/bases_unverified_rows.md の説明（以前の版で要確認だった51行の確認結果、要確認0行）
  - 「ベースの要確認行」→「ベースの旧要確認行の確認結果」
- SKILL.md
  - 「手動確定96件は根拠が弱く…残余51行…」を削除し、行ごとの出典列（D／M／D・M）、D の行と出典間で表記が違う行はゲーム内表示で確かめる、ノータブル効果文の差異は行内注記、に置換
  - data/ の説明「ベースの要確認行」→「ベースの旧要確認行の確認結果」
  - 日本語ソース一覧に metabot.gg 日本語版を1項目追加（主な出典である旨、1.0.0系表示）
- CREDITS.md
  - 対訳表の出典表: PoE2DB の用途にノータブル251件（D・M 244＋D 7）・ベース74行・モッド・リーグ素材・クエスト／アセンダンシーノード確認を追加。metabot.gg を「日本語版」として、ベース1,752行・ノータブル1,059件（M 815＋D・M 244）・モッド T1 名と効果文・血の小瓶等・サポート一括リストに更新。FlameLitt を削除（modifiers_league から出典表記が消えたため）、poe2crafting.com は記事URLに。PoE2 Database は /mods に。poe2way に Opening Blow の定義を追加
  - 「metabot.gg のクレジット」節を新設: 「データ: metabot.gg」＋使ったページ5本（base-items、passive-tree/notables、mods、currency、support-gems）の通常リンク
  - ファイルごとの主な出典表: notables、bases、bosses（InfinityBuilds のクエスト1件→PoE2DB アクト別一覧）、modifiers_common（D・M 33／M 60／D 3）、modifiers_league、uniques の各行を更新
- README.md: 出典の段落の InfinityBuilds 日本語版 → metabot.gg 日本語版

## 2. 利用条件の書き方（CREDITS.md 他）

- metabot.gg の利用規約を自分で WebFetch で再確認（https://metabot.gg/en/legal/terms-of-service）: Effective Date 12/09/2026、"Any use of MetaBot.GG data must credit MetaBot.GG with a dofollow link to the specific metabot.gg page the data came from"、"Reuse of MetaBot.GG data without the required attribution is not permitted"、"All content on MetaBot.GG, including text, graphics, data compilations, and design, is owned by us or our licensors"。非商用の記述はサイト・アプリの利用（personal, non-commercial use）とクリップについてで、データ再利用の条件としては書かれていない。
- CREDITS.md の注意節: metabot.gg（規約の内容を事実として記述、フッターの「無断転載を禁じます」、GitHub は nofollow を自動付与するので dofollow 条件は GitHub 上では完全には満たせない）、PoE2DB（General disclaimer: 特記がない限り CC BY-NC-SA 3.0、ゲーム内名称・テキストは GGG 帰属）、InfinityBuilds（データは載せていない、ユニーク英語名の照合のみ）、再配布許可は未確認・要望があれば削除（対象サイトを metabot.gg・PoE2DB に）。許可を得たとは書いていない。
- 規約の記述が古かった2か所も合わせて修正: glossary_bases.md（「非商用利用で…通常のリンクが条件」）と glossary_passives.md（「非商用・クレジットと元ページへのリンク付きで利用」）を、dofollow リンクでのクレジットが条件・無断転載表示あり・再配布許可未確認、に置換。CREDITS.md はスキル単体の zip に入らないので、ファイル名はリンクにせず「GitHub 版ではリポジトリ直下の CREDITS.md」と文で書いた。

## 3. 残った言及の確認

- `grep -rni infinity`: 残りは5か所で、すべてユニーク英語名の照合の注記
  - CREDITS.md 26行（出典表）・56行（ファイル別表）・82行（注意節）
  - data/uniques_index.md 41行（照合の説明）・44行（照合先にだけあった英語名5件の列挙。照合結果の事実で、一覧の転載ではない）
  - data/uniques_tablet_relic_ja.md 4行（照合用に参照）
- 古い数字: 567、802、手動確定、残余（51）、264件、根拠が弱、非商用、FlameLitt → リリース内0件

## 4. 4列表と grep 例

- glossary_passives_notables_*（8本）・glossary_bases_*（6本）の表行はすべて4列（区切り数の不一致0）。出典列の集計はログの数字と一致: ベース M 1,752／D 74、ノータブル D・M 244／D 7／M 815。
- 文書中の grep 例（Perforate、Montante、Battle-hardened、各ノータブルファイルの例、Armed to the Teeth、Ancestral Bond、斬撃のスタンス）はすべて該当行に当たることを確認。列の並びを説明する文は glossary_bases.md（「4列目『出典』」）と各詳細ファイル冒頭（作業エージェントが記述済み）で正しく、glossary.md と SKILL.md に出典列の説明を追加した。

## 5. ゲートチェック（apply_gate.py、check_refs.py）

- 個人情報 grep（kaneta, nikun, nikuzure, 5666, workspace, poe2brain, custom-skills, vhongola）: 0件。拡張パターンの1件は character.md のテンプレート例（`<アカウント名>` のプレースホルダ）で以前と同じ。
- SKILL.md フロントマター: YAML OK、キーは name・description、name＝フォルダ名、description 285字、<> なし。
- 相対参照: 未解決は README のインストール先パス（~/.claude/skills/…）と `<キャラ名>-pob-…txt` のプレースホルダだけで、作業前のスナップショットと同じ（誤検出）。
- README のファイル一覧: 一覧の全項目が実在し、一覧に入らないファイルなし。
- 名前は全部 ASCII、隠しファイル・スクリプト・__pycache__・CR・空フォルダなし。57ファイル、1,120,073バイト。

## 本人に伝えるとよい点

- metabot.gg の規約は「dofollow リンクでクレジットすれば再利用可」だが、同時にデータ編集物の権利は MetaBot.GG にあるとし、フッターに「無断転載を禁じます」がある。ベース1,752行・ノータブル1,059件はほぼ metabot.gg の表記そのままなので、大量転載にあたるかの判断・許可取りは本人の判断事項として残っている。GitHub 上では nofollow が付くので dofollow 条件は完全には満たせない。
- PoE2DB は CC BY-NC-SA 3.0（非営利・継承）なので、リポジトリのライセンス選びはこれと矛盾しない形にする必要がある（ライセンスは未定のまま）。
