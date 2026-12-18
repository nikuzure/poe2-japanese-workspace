# パッシブの振り直し・次に取るノードを探す

パスは、すべてスキルのフォルダ（`SKILL.md` のある場所）から見たもの。道具は2つ。

| 道具 | すること | 使うとき |
|---|---|---|
| `scripts/passive_view.py` | 取得済みを日本語の一覧にする。あと何点で何が取れるかを並べる | パッシブの相談では**毎回最初に**。ビルドの種類を問わない |
| `scripts/passive_opt.py` | 弱いノードと強いノードの入れ替えを自動で試し、火力を比べる | アタックのヒットか出血が主力のときだけ |

**ツリーを画像やノードIDの羅列から読み取らない。** 取り違えが多い。必ず passive_view.py の一覧を読んでから答える。

## 今のツリーの把握と、次の候補（passive_view.py）

### 1. データを用意する（パッチごとに1回）

poe.ninja 日本語版のパッシブツリーのページ（https://poe.ninja/ja/poe2/passive-skill-tree ）を開き、
ページが読み込んだ `https://assets.poe.ninja/d/<英数字>.json` を**全部**1つのフォルダ（例: 作業フォルダの `tree_data/`）に保存する。
URL の一覧は、ページで `performance.getEntriesByType('resource')` を見るか、読み込み記録で取る。ファイルは公開されていて、ログインはいらない。

- 中身で自動で見分けるので、どれが何かを調べなくてよい。ツリー本体、日本語のノード名、日本語の効果文が入っている
- ツリー本体（`classes` と `nodes` と `attributeChoices` があるもの）は、passive_opt.py の `--tree` にもそのまま使える
- スキルの中には置かない（他サイトのデータなので配らない）。パッチが変わったら取り直す

### 2. キャラのパッシブを保存する（書き写さない）

取得元は次の順に試す。poe.ninja は取り直しが遅れたり止まったりして、取ったばかりのパッシブが出ないことがある。

1. **PoB2（Path of Building 2）**: ゲームのサーバーから今のキャラを読み込める（下の「2-A」）
2. **poe.ninja**: PoB2 が無い・使えないとき（下の「2-B」）
3. **ツリーのスクショ**: どちらも取れないとき。読み取りの間違いが多いので、仮の答えだと書く

公式サイトの `character-window/get-passive-skills` は PoE2 のキャラを返さない（試して確認済み。ログインしていても空か「Resource Not Found」）。使わない。

#### 2-A. PoB2 から

PoB2 はパソコンのアプリ（無料）。公式の配布元:

- 公式サイト: https://pathofbuilding.community/
- ダウンロード（最新版）: https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases/latest
  （`PathOfBuildingCommunity-PoE2-Setup.exe` がインストール版）

**自動では同期しない。パッシブを取ったら、毎回読み込み直す。** 公式の取得口が止まっている時期は PoB2 も読み込めない。そのときは 2-B、だめならスクショ。

PoB2 の画面は英語。ボタン名は英語のまま書く。

自分にできることで、次の「操作できる AI」か「それ以外の AI」かを選ぶ。

##### 操作できる AI（パソコンでコマンドを実行でき、画面も操作できる）

インストールから読み込みまで、自分でする。ユーザーにコードの貼り付けを頼まない。

1. **入っているか確かめる**: ドキュメントフォルダに `Path of Building (PoE2)` があるか、アプリの一覧に Path of Building があるかを見る
2. **無ければインストールする**: ダウンロードとインストールの前に、ユーザーに一度だけ確認する（何を、どこから入れるか）。
   了承をもらったら、上の公式の配布元から `PathOfBuildingCommunity-PoE2-Setup.exe` を落として実行する。他のサイトからは落とさない
3. **最初の一回だけ、ログインの許可をユーザーにしてもらう**: PoB2 で新しいビルドを開き、「Import/Export Build」→「Authorize with Path of Exile」を押す。
   ブラウザに公式サイトのログイン画面が出るので、**ログインと許可はユーザーにしてもらう**（パスワードは入力しない。60秒以内に済ませる必要がある）。
   一度許可すれば、次からは要らない
4. **読み込む（毎回）**: 「Import/Export Build」→ 領域（realm）で PoE2 を選ぶ → キャラを選ぶ →「Passive Tree and Jewels」→ 確認で「Import」。
   続けて保存（Ctrl+S。初回は「Save As」でキャラ名などの名前を付け、次からは同じファイルに上書き）
5. **保存したファイルを直接読む**: 標準の保存先は `ドキュメント\Path of Building (PoE2)\Builds\<名前>.xml`
   （ドキュメントが OneDrive の下にあることもある。ポータブル版なら PoB2 のフォルダの `Builds`）。
   この `.xml` を `passive_view.py` にそのまま渡す。コードを書き写さないので、写し間違いが起きない

##### それ以外の AI（画面を操作できない、またはチャットだけ）

ユーザーにビルドコードを頼む。頼むときは次をそのまま伝える。

> PoB2（https://pathofbuilding.community/ ）で、パッシブを取った後のキャラを読み込み直してください。
> 「Import/Export Build」→ キャラを選ぶ →「Passive Tree and Jewels」→「Import」。
> 続けて同じ画面の「Generate」→「Copy」で出た長い文字列を、ここに貼ってください。
> 初めてのときは「Authorize with Path of Exile」で、公式サイトにログインして許可してください（最初の一回だけ）。

1. 貼られたコードを**1文字も変えずに**ファイル（例: `pob.txt`）に保存する。改行や空白は入っていても構わない
2. `passive_view.py` にそのファイルをそのまま渡す。中身で見分けるので、指定は要らない
   - コードが欠けたり変わったりしていれば、読めないと言って止まる。そのときはコピーし直してもらう
   - ファイルを読める AI なら、保存した `.xml` の場所を教えてもらって直接読んでもよい。こちらが確実

##### どちらでも

- PoB2 のデータには取得日時が無い。答えには「PoB2 で読み込んだ時点」と書く。操作できる AI は自分が読み込んだ日時を、
  それ以外はいつ読み込んだかをユーザーに確かめて書く
- アイテムで付くパッシブ（PoB2 が「付与」と見なすもの）は、取得済みに入らないことがある

#### 2-B. poe.ninja から

キャラ情報の poe.ninja のキャラページを開き、必要なら更新する（`SKILL.md` の「今の状態の取得」）。
そのページで次のコードを**そのまま**実行する。保存用の中身が、1行の文字列で返ってくる。

```js
const u = performance.getEntriesByType('resource').map(e => e.name).filter(u => u.includes('/character?')).pop();
const d = await fetch(u).then(r => r.json());
const ids = [...d.passiveSelection, ...d.passiveSelectionSet1, ...d.passiveSelectionSet2];
const ov = d.passiveSkillOverrides || {};
JSON.stringify({class: d.class, level: d.level, updatedUtc: d.updatedUtc,
  passiveSelection: d.passiveSelection, passiveSelectionSet1: d.passiveSelectionSet1, passiveSelectionSet2: d.passiveSelectionSet2,
  passiveSkillOverrides: ov, passiveCounts: d.passiveCounts,
  check: {count: ids.length, sum: ids.reduce((a, b) => a + b, 0),
          overrides: Object.keys(ov).length, overrideSum: Object.keys(ov).reduce((a, b) => a + Number(b), 0)}})
```

- 返ってきた文字列を、**1文字も変えずに**ファイル（例: `char.json`）に保存する。並べ直したり、項目を選んだり、整形したりしない
- アカウント名は入らない。ファイルは作業フォルダに置き、スキルの中には置かない
- `check` は写し間違いを見つけるための数値。合わなければ passive_view.py が止まるので、もう一度ページで作って保存し直す
- `u` が見つからない（エラーになる）ときは、ページを再読み込みしてからもう一度実行する
- `updatedUtc` は poe.ninja がキャラを最後に取り直した日時。レベルと一緒に答えに書く
- クリップボードを使う方法は、ページにフォーカスが無いと拒否されて使えない。ファイルのダウンロードは毎回許可が要るので使わない
- `class` はアセンダンシー名（例: Acolyte of Chayula）。`passiveSkillOverrides` は、能力値ノードで選んだ能力値と、アセンダンシーの選択式ノード
- passive_opt.py 用の `tree_build.json`（`class` と `passives`）もそのまま読める。ただし武器セットの区別と能力値の選択は出ない

### 3. 実行して読む

**`--history` を毎回付ける。** 記録用のフォルダ（例: 作業フォルダの `tree_history/`）に取得のたびの状態が貯まり、
前回から変わった所が先頭に出る。2回目からは、まず変わった所だけを読めば足りる。

```
python scripts/passive_view.py pob.txt --data tree_data --history tree_history                # PoB2 のコードから（.xml でもよい）
python scripts/passive_view.py char.json --data tree_data --history tree_history              # 前回からの変化、取得済みの一覧、6点以内の候補
python scripts/passive_view.py char.json --data tree_data --history tree_history --only diff  # 前回からの変化だけ
python scripts/passive_view.py char.json --data tree_data --only near --near 8 --find 毒      # 8点以内で「毒」を含む候補
```

- 「前回からの変化」は、今と違う一番新しい記録と比べる。取ったノード、外したノード、能力値の選び直しを効果文つきで出す。
  同じ状態で何度実行しても、記録は増えない。PoB2 と poe.ninja のどちらから取っても、同じ記録と比べられる
- 前回の後に何を取ったかをユーザーが話していれば、その話と合っているかをここで確かめる
- 記録のフォルダにはキャラの状態が入る。スキルの中には置かず、配らない
- 出るもの: キーストーン、ノータブル、ジュエルソケット、アセンダンシー（武器セットI/II の分は印つき）、能力値ノードの内訳、
  小ノードの名前ごとの合計、効果の合計。続けて、あと N 点で取れるノード（点数、道の途中で一緒に取れる効果、道順）と、
  取っていないアセンダンシーのノータブル
- `--find` は日本語名・英語名・効果文・効果IDのどれかに含むものに絞る。空白で区切ると全部を含むもの。
  主力スキルに関わる言葉（例: `毒`、`混沌`、`ミニオン`、`投射物`）で絞ると早い
- 点数は最短の道の一例。別の道でも同じ点数で届くことがある
- 「ツリーのデータに無いID」は、リーグ専用の仕組みやデータの版違いの可能性がある。推測で埋めず、そのまま伝える
- 「開始地点につながっていない取得済み」は、アミュレットの塗油などで得たノードの可能性がある
- ジュエルに入れた効果は一覧に出ない。キャラページの装備欄で見る
- このプログラムは良し悪しを決めない。候補から勧めるときは、主力スキル・防御の弱い所・必要な能力値と照らして理由を書く。
  答えは「次の候補 → 点数 → 何が良くなるか」の表にする

## 入れ替えで火力を比べる（passive_opt.py）

`scripts/passive_opt.py` が、弱いノードと強いノードの入れ替えを自動で試す。手作業で案を並べて比べない。

標準の基準は「耐久を今より下げずに、ボスへの火力を一番高くする」。違う希望があるときだけ変える。毎回は聞かない。

今の対応は、アタックのヒットと出血だけ。発火・毒・呪文・ミニオンが主力なら、このプログラムの答えを使わず、
計算できていないと伝える。

## 手順

1. **1回で読む**: `SKILL.md` の「今の状態の取得」のとおり更新し、パッシブツリーのページで次をまとめて取る
   - レベル、取得済みノードのID（`passiveSelection` と武器セット分）、使った点数、能力値ノードの内訳
   - 装備とジェムが求める能力値、主力スキルの構成
   - 更新した後に読み直したデータか、レベルと取得日時で確かめる（前のデータが残っていることがある）
2. **計算する**: `--sample` を元に入力を作り、実行する
   ```
   python scripts/passive_opt.py --sample > tree_build.json
   python scripts/passive_opt.py tree_build.json --tree tree.json              # 振り直し
   python scripts/passive_opt.py tree_build.json --tree tree.json --add 5 --remove 0   # 次の5点
   ```
3. **変わる所だけ確かめて答える**: 入れ替えるノータブルの効果と日本語名を照合し、
   「外す → 取る → 伸び → 費用」の表を1つ出す。少ない点数で伸びの大半が取れるなら、それを勧める

## tree.json の取り方

poe.ninja のパッシブツリーのページが読み込む `https://assets.poe.ninja/d/<英数字>.json` のうち、
中に `classes` と `nodes` があるもの。ページの読み込み記録で見つけ、保存して使い回す。
パッチが変わったら取り直す。スキルの中には置かない（他サイトのデータなので配らない）。

## 入力の書き方

| 項目 | 内容 |
|---|---|
| `points` | 使える点数。取得済みの点数＋未使用の点数 |
| `passives` | 取得済みのノードID。クエスト報酬やアセンダンシーのIDが混ざっていてもよい |
| `profiles` | 有効な条件: `one_hand` `two_hand` `dual_wield` `sword` `bleed` `readied`（レディスタンス中） `herald_of_blood` `maim`（重傷を付ける手段がある） |
| `base` | ツリー以外の合計%。`inc`=ダメージ増加、`gain`=物理として追加、`mag`=出血の強度（ヘラルド等）、`fast`=出血の速度、`speed`=アタックスピード増加 |
| `bleed_share` | 実効火力のうち出血の割合（0〜1）。出血しないなら0。前後0.2も自動で出る |
| `attr_nodes_needed` | 器用さ・知性などの要求のために、筋力にできない能力値ノードの数 |
| `attr_strength` | 今、筋力にしている能力値ノードの数。書くとライフの比較が正しくなる |
| `keep` | 外さないノードID。雑魚狩り用のノードや、計算に入らないが必要なノード |
| `jewel` | 空のソケットに入れるジュエルの効果。持っていないなら空のまま |
| `weights` | 効果IDの追加や変更。例: `{"効果ID": ["inc", 0.5]}` |

## 読み方と注意

- 出る火力は今を100%とした比率。絶対値ではない。「見つけた中で一番」と伝え、絶対の一番とは言わない
- 「火力に数えていない増減」を必ず見る。命中力、移動スピード、キル時の効果、範囲を失うなら答えに書く
- **「近くのキーストーン」を必ず見る。** キーストーンは自動では取らない。能力値ノードだけの枝がその手前で
  止まっていたら、ユーザーがそこを狙っている途中かもしれない。外す案を出す前に触れる
- 低ライフの敵へのダメージは35%、重傷中の敵へのダメージは80%の時間だけ効くと仮定している。
  出血中のヒット回数で増える強度は、最大の50%で数える
- 「計算ごとの差」が大きいときは `--seconds` を増やす
- ライフは、余った能力値ノードを筋力に振り替えた場合の値。振り替えが必要なら答えに書く
- 費用は `mechanics/passives.md` §5.5
