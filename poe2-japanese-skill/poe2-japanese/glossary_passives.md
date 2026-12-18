# パッシブ対訳（キーストーン38＋ノータブル1,066件＋切替式クラス別表示名31件・索引）

`glossary.md` の詳細ファイル。対訳1,135行は下の Detail Files 10本に分けてある。
この索引自体に行は置かない。引くときは詳細ファイルを全文読まず、この
ファイルのあるディレクトリから英語名で検索して該当行だけ取ること
（例: `grep -n '^| Battle-hardened ' glossary_passives_*.md`。日本語名の逆引きは
`grep -n '斬撃のスタンス' glossary_passives_*.md`）。
使い方・カバー率・注意の全体は `glossary.md` 冒頭を見る。
行を修正するときは詳細ファイル側だけを直す。

切替式ノードはクラスで名前・効果が変わる。ツリー全体で切替式ノータブル
42個、うち2クラスで名前が変わるもの13個、単一クラス側で名前が変わるもの
19個（2026-12-15）。この表の表示は片側のクラスのみのことがあるので、
ノータブルを案内する前にツリーデータの `options` で対象クラス側の
名前・効果を確認すること。一覧は
`data/switchable_notables.md`、クラス別表示名31件は
`glossary_passives_switchable.md` にある（Battle-hardened は Duelist には
Untouchable＝不可侵として表示され、効果も違う）。

Oracle（ドルイドのアセンダンシー）の目に見えぬ道（The Unseen Path）を
取ったときだけツリーに出る隠しノータブルが42件ある（Scent of Blood、
Anger Management、Deadly Thorns など。PoE2DB の Requires 表示で確認、
2026-12-18）。通常のツリーには無いので、Oracle 以外のビルドに案内しない。
該当行は効果欄末尾に「※取得条件」の注記があるので、ノータブルを案内する
前に行末を確認すること（一覧は `grep -n '※取得条件' glossary_passives_notables_*.md`）。

同名の英語名が複数行あるものは別ノードなので、効果文で区別すること。
Devastation と Strike True はどちらも同名ノータブルが2件ずつあり、
Careful Planning と Living Death は通常ノータブルと切替式表示名の両方に
ある。同名・同日本語名の注意は各行の効果欄末尾にも付けてある。

## 出典・効果欄・検証

- 出典（キーストーン・切替式表示名）: PoE2DB 日本語版 `https://poe2db.tw/jp/<English_Name>` の
  個別ページ／一覧と英日一覧の照合で確認できた日本語名・効果文。推測訳は入れていない。
- 出典（ノータブル）: 各詳細ファイルの「出典」列に行ごとに書いてある。
  D = PoE2DB 日本語版の個別ページ（https://poe2db.tw/jp/ ）、
  M = metabot.gg 日本語版ノータブル一覧
  （https://metabot.gg/ja_JP/path-of-exile-2/passive-tree/notables 、1.0.0表示、2026-12-17取得）、
  D・M = 両方で同じ文面を確認。英語名と日本語名の対応は、ローカル1.0ツリーデータとの
  照合（聖油レシピ・効果数値）で作った対応を、metabot.gg 一覧の日本語名・効果数値と、
  metabot.gg 個別ページ（URLが英語名のスラッグ）の抜き取り12件で確かめたもの。
  poe.ninja 日本語版での全件照合は未実施。
- クレジット: PoE2DB（poe2db.tw）の wiki の内容は、同サイトの表示では特記がない限り CC BY-NC-SA 3.0
  （ゲーム内の名称・テキストは Grinding Gear Games に帰属）。データ: metabot.gg
  （https://metabot.gg/ja_JP/path-of-exile-2/passive-tree/notables ）。metabot.gg の利用規約
  （2026-12-09施行）は、取ったページへの dofollow リンクでのクレジットを再利用の条件にしている。
  再配布の許可は確認していない（GitHub 版ではリポジトリ直下の CREDITS.md に詳細）。
- 効果欄は日本語効果文を「 / 」でつないだもの（差異のある行は行内注記）。
  フレーバーテキストは省略。
- 効果文照合（2026-12-15）: キーストーン38件・ノータブル1,066件・
  切替式表示名31件をローカル1.0.0.2ツリーデータと機械照合し、
  切替式表示名の日本語効果文を補完した。ノータブルは2026-12-17の出典
  作り直しで本文を出典の表示どおりに戻し、英語データと食い違う点は
  行内注記にした（キーストーン・切替式表示名は従来どおり実効果を本文に置く）。補完文は PoE2DB JP の
  クラス別条項・既存対訳の文型で確認できた範囲に限り、ゲーム内表記
  そのものの確認ではない（照合記録は非公開）。

## カバー率・未収集（キーストーン2026-12-14、ノータブル2026-12-17時点）

- キーストーン: 38件収録（メインツリー全件とされる38件）。PoE2DB の
  `/jp/Keystone` 一覧は Passive /32 表示で1.0新規キーストーンが
  一覧抽出に現れなかったため、1.0新規分は英日一覧と個別ページ／
  効果照合で補った。タイムレスジュエル用キーストーン8件は未収録。
- ノータブル: 1.0の総数1,066件を全件収録。2026-12-17に出典を作り直した。
  内訳は D・M（PoE2DB 個別ページと metabot.gg 一覧の両方で同文）244件、
  D（PoE2DB 個別ページのみ。クラス別条項・取得条件の行を含むため metabot.gg 一覧と文面が違う）7件、
  M（metabot.gg 一覧）815件。日本語名未確認の行は0件。
  Hard to Kill は一覧の名前が「殺しにくい」で、Duelist・Mercenary側のゲーム内表示は「不死身」（行内注記）。
- 効果文の注意: 出典の日本語表示がそのまま英語の条項（Piercing Shot、Shrapnel、
  Shredding Force、Commandments of Silence）は英語のまま載せ、日本語の要約を
  「（要約・英語版から）」として注記した。日本語表示と英語データ（1.0.0.2）で
  数値・条件が違う行（Thrill of the Fight 上限100%/60%、Strike Fast 上限50%、
  Instilled Venom 衰弱4秒、Coated Arms のマーシャル限定、Ancestral Artifice の近接限定など）は、
  本文は出典の表示のまま、英語データ側の内容を行内に注記した。
  効果数値はビルド判断前にゲーム内ツールチップで確認すること。

## Detail Files

表本体はすべてここにある。全文は読まず、英語名（または日本語名）で
`grep -n` して該当行だけ引く。範囲が分かっているときは、その1本だけを
ファイル読み取りの範囲指定（offset/limit）で開くか検索対象にする。

- `glossary_passives_keystones.md` — キーストーン38件。キーストーン名・効果を引くとき。
- `glossary_passives_notables_a_b.md` — ノータブル A–B、132件。
- `glossary_passives_notables_c.md` — ノータブル C、86件。
- `glossary_passives_notables_d_e.md` — ノータブル D–E、140件。
- `glossary_passives_notables_f_h.md` — ノータブル F–H、138件。
- `glossary_passives_notables_i_m.md` — ノータブル I–M、143件。
- `glossary_passives_notables_n_r.md` — ノータブル N–R、159件。
- `glossary_passives_notables_s.md` — ノータブル S、133件。
- `glossary_passives_notables_t_z.md` — ノータブル T–Z、135件。
- `glossary_passives_switchable.md` — 切替式ノードのクラス別表示名31件。クラス側の表示名（Untouchable 等）を引くとき。
- `data/switchable_notables.md` — 切替式ノータブル42個の全クラス一覧（クラス別の名前と英語効果文）。対象クラス側の名前・効果を確かめるとき。
