# PoE2 モッド文 対訳（索引）

- 作成日: 2026-12-17（Blood Marked が対訳表になかったため収録開始）
- 収録: 計192件（頻出モッド96件＋リーグモッド96件）。日本語名・効果文は実際に確認できたものだけ採用し、推測訳は入れていない。未確認は各ファイルに「（日本語未確認）」と明記。
- 出典の差し替え: 2026-12-17、日本語の出典を PoE2DB 日本語版（https://poe2db.tw/jp/ ）と metabot.gg 日本語版（https://metabot.gg/ja_JP/path-of-exile-2/mods ）に差し替えた。
- 引き方: 英語名・英語効果文・日本語名で `grep -n` して該当行だけ引く。全文読まない。

## 詳細ファイル（data/）

- `data/modifiers_common.md` — 頻出の通常モッド文96件（ライフ・マナ・耐性・追加ダメージ・移動速度・クリティカル・リーチ・能力値・防御・スキルレベル+・出血等）。日本語効果文・モッド名（T1）の出典: PoE2DB日本語版（D）・metabot.gg日本語版（M）。英語文: PoE2 Database（poe2database.com）、一部 PoE2DB英語版。
- `data/modifiers_league.md` — リーグモッド96件（キーワード・マーク8、リフォージ素材18、Bloodforged個別64、Opening Blow関連6）。出典: PoE2DB日本語版・英語版、metabot.gg日本語版、poe2crafting.com（英語、仕組みは要約）、1.0.0cパッチノート、vaal.tools。

## 未収録・未確認範囲

- Blood Marked / Bloodforged / Opening Blow(s) の日本語キーワード表記は未確認（日本語記事でも英語表記のまま）。Blood Markedモッド自体は1.0.0cでOpening Blow時リーチ1%→30%。
- Bloodforged個別モッド64件とOpening Blow関連6件の日本語効果文は未確認（「（日本語未確認）」として英語文で記録）。
- 1.0.0c改名後の Sanguar Resin / Thread / Oil の日本語名は未確認（旧名 Crimson Copper=クリムゾンカッパー等は確認済み）。
- ジュエル／フラスコ／チャーム専用、ハイブリッド全組み合わせ、エッセンス・冒涜・コラプト・暗黙・ユニーク固有モッド、出血付与確率・出血悪化系は確認できた2件のみ収録（別表記は未収録）。
- 通常モッドは頻出96件のみ（metabot.gg の集計で全1146グループ）。全件収録は今後の課題。
