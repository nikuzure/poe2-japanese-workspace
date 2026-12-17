# 出典差し替え後の検証（resource verifier、2026-12-17）

対象: /tmp/work/repo（README.md、CREDITS.md、poe2-japanese/ 57ファイル、1,120,191バイト）
スクリプト: /tmp/work/scripts/vr_notables.py（出力 vr_notables.out）、vr_pair.py、vr_bases.py、vr_mods.py、vr_infinity.py、vr_infinity2.py、vr_pick.py、vr_pickb.py、vr_gate.py（すべて `python3 -I`）
ネット確認: WebFetch のみ、1件ずつ。429 なし。

## 結論: GO（パッケージング可）

データの出典の主張は、保存した取得記録とライブのページの両方で裏付けられた。InfinityBuilds 由来の文面は公開物に残っていない（旧名の注記3件を除く。下記）。
ゲートチェックもすべて通った。公開そのものの判断（metabot.gg の「無断転載を禁じます」表示、ライセンス選び）は本人の判断事項として残る。

## 1. 出典の照合（全行、スクリプト）

### ノータブル（1,066行: M 815／D・M 244／D 7）
- 正規化: 空白を全部除き、効果文を「 / 」で条項に分けて集合で比較（順序は無視）。「※」以降の注記は除外。metabot 抜き出しの名前に付いている「(1.0で新規)」（156件）は除去。
- M の条件: 日本語名と条項集合が `notes/glossary_parts/notables_metabot/ja_01〜12.txt`（計1,066件）のどれかと一致。D の条件: 英語名・日本語名・条項集合が `notables_batch1〜6.md`／`passives.md` の記録と一致。
- 結果: **1,065行が主張どおりの出典に一致。不一致1行。**
  - Commandments of Silence（沈黙の戒律、D・M）: 効果2条項は両出典で一致。3条項目「同胞団の教えが必要です」は PoE2DB 記録だけにあり、metabot 一覧には無い。
    → **修正した**: 行内注記に「『同胞団の教えが必要です』は PoE2DB 個別ページのみの表示（metabot.gg 一覧には無い）」を追記（`glossary_passives_notables_c.md` 61行。件数は変えていない。修正前の控え: /tmp/work/scripts/vr_backup_notables_c.md）。
- metabot 一覧の1,066件はすべて公開物のどれかの行で使われている（未使用0）。

### ベースアイテム（1,826行: M 1,752／D 74）
- M の条件: クラス別抜き出し `/tmp/work/dl_bases/<クラス>.txt` に、英語名から作ったスラッグ（バリアント `-four...` も可）・日本語名・DropLv が3つとも一致する行があること。D の条件: `poe2db_body-armours.txt`／`poe2db_misc.txt` に `/jp/<英語名>` と日本語名が一致する行があること。
- 結果: **不一致0行**。DropLv だけ違うのが2行（Golden Bracers・Golden Visage。表は Lv12、metabot は Lv1。名前・スラッグは一致。bases ログと索引に記載済みで、既知の件）。

### モッド（data/modifiers_common.md 96行）
- 証拠 `notes/mods_resource/evidence.md` は逐語の控えではなく要約（「冷気/火/雷」のようなまとめ書き、「…」での省略あり）。数値を # にして照合すると81行がそのまま見つかった。残り15行は要約の書き方の違い（耐性の最大値4行、ダメージの追加獲得3行、スペルスキルレベル5行、ハイブリッド2行、「アーマーおよび回避力が…」1行）で、目で見て全部証拠に対応があることを確認した。
- T1 モッド名は、「ユニークで確認」の2行（出血付与・悪化）を除き全部証拠にある。
- 証拠が要約なので、モッドの裏付けはノータブル・ベースより弱い。下のライブ確認で補った。

## 2. ライブ抜き取り確認（WebFetch、2026-12-17）

| 対象 | 件数 | 結果 |
|---|---:|---|
| ノータブル M 行（無作為、seed固定）を metabot.gg 日本語版ノータブル一覧で | 10 | 10件とも名前・効果文が一致（Equilibrium、Shield Expertise、Lucidity、Nurturing Guardian、Echoing Frost、Javelin、Mystic Avalanche、Give Up Your Essence、Vale Shelter、Disorientation） |
| ノータブル D・M 行を PoE2DB 日本語版個別ページで | 5 | 5件とも一致（Endless Blizzard［保存コピー 2026-10-22］、Blighted Blade、Endurance、Cut to the Bone、Affliction Enforcer）。PoE2DB の聖油行とウィッチ側の条項は表で省略しているが、ファイルの説明どおり（Affliction Enforcer は切替式の注記あり） |
| ベース M 行を metabot.gg クラス別ページで | 10 | 10件ともスラッグ・日本語名・DropLv が一致（Boots 3、Wands 2、Foci 3、Spears 2） |
| モッド M 行を metabot.gg モッドページで | 5 | 5件とも日本語文が一致（手袋: 命中力、アタックスピード、器用さ／ワンド: 雷スペルスキルレベル、スペルスキルレベル）。T1 名もモッド別ページで2件確認（gloves/dexterity＝風の Lv81、wands/…lightningspell…＝嵐の Lv75。表と一致） |

- metabot.gg の個別ノータブルページの URL は `/ja_JP/path-of-exile-2/passive-tree/<スラッグ>`（`/notables/<スラッグ>` ではない）。

## 3. 英語名と日本語名の対応（ノータブル）

- 同じ日本語名が複数の英語名に付いている組は5組（氷結、とどめを刺せ、力への渇望、迅速な一撃、破滅）。**5組とも行内に同名注意の注記あり**。壊滅は同じ英語名 Devastation の2行（効果が違う、注記あり）。Strike True は同じ英語名で日本語名が2つ（的確な一撃／精確な一撃、注記あり）。
- PoE2DB の記録がある264英語名と日本語名を突き合わせると、違いは2件だけで、どちらもログ記載の名前直し（Crashing Wave＝砕ける波〈PoE2DB 記録は押し潰す波〉、Crushing Fear＝押し潰す恐怖〈PoE2DB 記録はクラッシングフィアー〉）。
- metabot.gg 個別ページ（URLスラッグ＝英語名）で6件を確認し、全部一致: crashing-wave（砕ける波、1.0.0b、英語文も表示）、crushing-fear、equilibrium、javelin、vale-shelter、finish-the-job（同名組の片方、効果文で区別できる）。

## 4. InfinityBuilds の痕跡

- `grep -i infinity`: 残りは CREDITS.md 3か所（26・56・82行）、data/uniques_index.md 2か所（41・44行）、data/uniques_tablet_relic_ja.md 1か所（4行）。**すべてユニーク英語名の照合の注記**で、データの出典としての記載ではない。
- InfinityBuilds の転記原文（infinity_jp_line*、bases_infinity_jp_*、notables_infinity、uniques_infinity_jp_*）から6文字以上の日本語の単位3,934個を作り、公開物の全文と照合した（全件。抜き取りではない）。公開物に出てくるもののうち、宣言した出典の控え（metabot 抜き出し、PoE2DB batch/passives、dl_bases、モッド証拠）に無いものは次だけ:
  - 旧名の注記3件: `data/bases_unverified_rows.md` 69・70行の「旧: ルーンフォージの重装のアーマー」「旧: 重装のアーマー」、`glossary_bases.md` 106行の「以前の版でゴールデンブレード」。名前3つだけで、変更履歴として書かれている。消しても害はないが、残しても転載とは言えない程度（判断は調整役に任せる。今回は触っていない）。
  - アセンダンシーノードの効果文6件（例「パリィのデバフは追加で+1秒持続する」）: PoE2DB 由来の `notes/glossary_parts/ascendancy.md` と metabot の武器ベース控えにもあり、InfinityBuilds だけの文面ではない。
  - 「ブロックできない」: 一般的な語句。

## 5. CREDITS.md と各サイトの規約

- metabot.gg 利用規約（https://metabot.gg/en/legal/terms-of-service 、本日取得）: Effective Date 12/09/2026。"Any use of MetaBot.GG data must credit MetaBot.GG with a dofollow link to the specific metabot.gg page the data came from"、"Reuse of MetaBot.GG data without the required attribution is not permitted"、"All content on MetaBot.GG, including text, graphics, data compilations, and design, is owned by us or our licensors"。非商用の記述はサイト・アプリの利用とクリップについてだけ。スクレイピング・大量複製を直接扱う文は無い。日本語ページのフッター「© 2026 MetaBot LLC. 無断転載を禁じます。」も確認した。
  → CREDITS.md の記述（dofollow リンクでのクレジットが条件、データ編集物の帰属、フッター表示、GitHub の nofollow で条件を完全には満たせない、許可は未確認）は**正確**。許可を得たとは書いていない。
  - 補足（本人に伝える価値あり）: 再利用の条件は規約の「Data Usage & Attribution (AI Agents & Automated Tools)」節にあり、"aggregate game statistics" を AI エージェントなどが使う場面を想定した書き方。日本語の名前・効果文の一覧をまるごと再配布することまで想定しているかは、規約からははっきりしない。同じ節に "No misrepresentation … Do not present MetaBot.GG data as your own" もある。CREDITS 冒頭の「以下のサイトの内容をもとに作者が作ったもの」は出典を明記しているので問題は小さいが、気になるなら「各サイトの表記を集めたもの」のような書き方にする手もある。
- PoE2DB General disclaimer（https://poe2db.tw/us/General_disclaimer 、保存コピー 2026-10-23）: "Wikis Content is available under CC BY-NC-SA 3.0 unless otherwise noted."、GGG が権利者。→ CREDITS.md の記述は**正確**。CC BY-NC-SA は非営利・継承なので、リポジトリのライセンス選びはこれと矛盾しない形にする必要がある（未決のまま）。

## 6. ゲートチェック（vr_gate.py）

- 個人情報 grep（kaneta、nikun、nikuzure、5666、workspace、poe2brain、custom-skills、vhongola、/mnt/、/tmp/、チャンネル・メッセージID、アカウントURL）: 該当0件。`poe.ninja/poe2/profile` の1件は character.md のテンプレート例（`<アカウント名>` のプレースホルダ）で、作業前と同じ。
- SKILL.md のフロントマター: YAML として読めて、キーは name・description だけ。name＝poe2-japanese（フォルダ名と一致）、description 285字、<> なし。
- 相対参照（*.md の名前とワイルドカード）: 未解決0。
- ファイル名は全部 ASCII。隠しファイル・.md 以外のファイル・空フォルダ・CR・BOM なし。
- README の「中身」一覧: 一覧の全項目が実在し、一覧に当てはまらないファイルなし。
- 出典の件数（CREDITS.md、glossary.md、glossary_bases.md）は実際の出典列の集計と一致（ベース M 1,752／D 74、ノータブル D・M 244／D 7／M 815、モッド D・M 33／M 60／D 3）。

## 今回の修正

1. `poe2-japanese/glossary_passives_notables_c.md` 61行（Commandments of Silence）: 3条項目が PoE2DB だけの表示である旨を行内注記に追記。

## 残る点（パッケージングは止めない）

- 旧名の注記3件（InfinityBuilds 時代の名前）を消すかどうか（任意）。
- モッドの証拠は要約の控えなので、ノータブル・ベースより裏付けが弱い（ライブ5件は全部一致）。
- 公開の判断は本人: metabot.gg のフッター「無断転載を禁じます」と、データ編集物は MetaBot.GG に帰属という条項。GitHub では dofollow の条件を完全には満たせない。PoE2DB の CC BY-NC-SA 3.0 とライセンスの整合。
