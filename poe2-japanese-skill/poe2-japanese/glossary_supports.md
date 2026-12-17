# サポートジェム対訳（通常486＋原石外27＋リネージュ90＝603件・索引）

`glossary.md` の詳細ファイル。対訳603行は下の Detail Files 7本に
原石ティア／リネージュ／原石一覧外で分けてある。この索引自体に行は置かない。
引くときは詳細ファイルを全文読まず、このファイルのあるディレクトリから
英語名で検索して該当行だけ取ること
（例: `grep -n '^| Brutality I ' glossary_supports_*.md`。日本語名の逆引きは
`grep -n 'ブルータリティ I' glossary_supports_*.md`。同名がスキル・
ノータブル等にもあるか確かめるときは `glossary_*.md` 全体を検索する）。
使い方・カバー率・注意の全体は `glossary.md` 冒頭を見る。
行を修正するときは詳細ファイル側だけを直す。

## 出典・検証

- 出典: PoE2DB日本語版 サポートジェムの原石
  （https://poe2db.tw/jp/Uncut_Support_Gems 、ティア1〜5で彫刻可能な
  通常サポート）と同英語版（https://poe2db.tw/us/Uncut_Support_Gems ）を
  同順で照合。リネージュは https://poe2db.tw/jp/Lineage_Supports と
  個別ページ（https://poe2db.tw/jp/<English_Name> ）で確認し、
  日本語名は2026-12-15検証で全90件確認済み（poe2way一覧の英日併記。
  PoE2DB日本語版リネージュページは更新が遅れており、[DNT-UNUSED]項目を
  含み新規分が欠けるため）。推測訳は入れていない。
- 作成日: 2026-12-14（PoE2 1.0 / Conquerors of Wraeclast 時点）。
  1.0で通常サポート約70件・リネージュ約13件が追加され、旧サポート
  （Bleed I〜IV、Poison I〜III、Fire/Cold/Lightning Penetration等）が
  削除・入手不可になったため、通常サポート一覧に含めていない。
- 並び順: 通常サポートは原石ティアごとのファイルに分け、ティア内は
  PoE2DB表示順。原石ティア列はローカルDB（patch 1.0.0.2）由来で
  2026-12-15追加。各ティアの件数はPoE2DB日本語版原石一覧と一致する。
- 旧表のSevira's Wrath / Sevira's HungerはローカルDB・poe2wayの
  どちらにも無く削除し、欠落していたBhatair's Vengeance /
  Silas' Hungerを追加した（Sevira系はDevotion/Maliceの2件）。

## 効果欄の読み方

- 効果欄は2026-12-15に全603件を照合・補完済み（「—」408件→0件）。
  数値・条件・デメリットはmetabot.gg JPサポートジェム一括リスト
  （1.0.0、全708種、
  https://metabot.gg/ja_JP/path-of-exile-2/support-gems ）の効果行を
  要約し、対象範囲はローカルDB
  （作者のローカルのゲームデータ、1.0.0.2時点、非公開）の説明文冒頭から補った。
- ⚠ローカルDBの数値・説明文は1.0変更前のものが残る
  （例: Brutality I/II、Rapid Attacks II、Crescendo II、Rage III）。
  数値が食い違う場合は1.0一括リスト／公式パッチノート側を採用した。
  出典間の食い違いが残る行には⚠注記を付けた（Rageforged II、
  Pure Brutality、Rigwald's Ferocity、Solerai's Spite等）。
- トリガー先・バフ側に数値があるものは効果欄に数値が無い場合があるため、
  ビルド判断では原文ツールチップ全文も確認すること。

## 注記・不一致・欠落

- 番号の不一致: Heavy Projectiles II の日本語名は「重量投射物 I」
  （Iと同名）。Open Wound は「生傷」、Open Wound II は「生傷 I」。
  Corrupting Cry I / II の日本語名は「コラプティングクライ 1 / 2」
  （算用数字）。Pin と Pinned はどちらも「足止め」。
- Cleaving Stance（サポート）= 斬撃のスタンス。パッシブ
  Slicing Stance も同名「斬撃のスタンス」で別物
  （2026-12-14 PoE2DB日本語版で両方確認）。逆引き時は文脈で区別する。
- Brutus' Brain（リネージュ）のみローカルDB非liveで入手可否未確認。
- 原石一覧にないサポートがPoE2DBの他ページに存在する
  （例: Ricochet III、Ferocity、Stormchain、Commiserate、Blindside、
  Shock Conduction II、Pinpoint Critical、Excise等）。うちローカルDBで
  liveな27件は2026-12-15に原石一覧外として追加済み（入手経路は未確認）。
  Ferocity等DB非liveのものは入れていない。

## Detail Files

表本体はすべてここにある。全文は読まず、英語名（または日本語名）で
`grep -n` して該当行だけ引く。範囲が分かっているときは、その1本だけを
ファイル読み取りの範囲指定（offset/limit）で開くか検索対象にする。

- `glossary_supports_tier1.md` — 通常サポート原石ティア1、100件。ティア1原石で彫刻できるものを引くとき。
- `glossary_supports_tier2.md` — 通常サポート原石ティア2、110件。ティア2原石で彫刻できるものを引くとき。
- `glossary_supports_tier3.md` — 通常サポート原石ティア3、117件。ティア3原石で彫刻できるものを引くとき。
- `glossary_supports_tier4.md` — 通常サポート原石ティア4、86件。ティア4原石で彫刻できるものを引くとき。
- `glossary_supports_tier5.md` — 通常サポート原石ティア5、73件。ティア5原石で彫刻できるものを引くとき。
- `glossary_supports_lineage.md` — リネージュサポート90件。リネージュの日本語名・効果を引くとき。
- `glossary_supports_non_uncut.md` — 原石一覧外の通常サポート27件。原石で彫刻できない通常サポートを引くとき。
