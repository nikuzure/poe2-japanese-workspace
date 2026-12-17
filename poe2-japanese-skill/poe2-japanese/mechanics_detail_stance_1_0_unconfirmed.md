# スタンス・1.0変更点・未確認事項の詳細

- mechanics.md の詳細ファイル（2026-12-14時点、PoE2 1.0.0）。本体 §7〜9 の全文。§8は§1〜7と重なるが「古い知識の罠リスト」として全文保持。
- 日本語名は確認済みのみ。未確認は英語名＋未確認。数値の出典タグは mechanics.md 冒頭の出典タグ表を見る。
- mechanics.md 本体の要約と食い違ったら、新しい検証結果を優先し、両方を直すこと。
- このファイルのタグ: [facts:id]=作者の検証用ファクト集、[deltas:id]=公式1.0.0パッチノートから作った変更点データ（どちらも非公開）、[glossary]=glossary.md、[SKILL]=SKILL.md。


## 7. スタンスとチャージ

### 7.1 スタンス（Duelist の剣スキル）

スタンスは 1.0 で追加された Duelist の中核機構で、レディスタンス（Ready Stance）を基本形とし、ブラッドスタンス（Blood Stance）とサンドスタンス（Sand Stance）がその上位形になる `[glossary][facts:duelist_stances_valour_parry_1_0]`。

#### レディスタンス（Ready Stance）の基本ルール

> 注意: この節とパーフォレイト等のスタンス関連の記述は 1.0.0c（米国時間2026-12-16、日本時間12-17）より前に確認したもの。1.0.0c で「レディスタンス」のキーワード説明が、スキルによるブラッド／サンドスタンスの消費まわりを明確にする形で更新された。要再確認なのは、スキルを使うとスタンスが消費されるか（解けるか）と、血塗れ／砂まみれとの関係。パーフォレイトなど各スキル固有の数値はそのスキルのツールチップ由来で、この更新で変わったとは見ていない。

- 一部の剣スキルは、使用後にボタンを長押しすることでチャネリング状態のレディスタンスに入る。スタンスに入れるかどうかはスキル側の性質で、全剣スキルが入れるわけではない `[facts:duelist_stances_valour_parry_1_0]`（原典: GGG 1.0.0.2 KeywordPopups [ReadyStance]）。
- レディスタンスは無期限にチャネリングでき、コストはなく、クールダウンも持てない。チャネリング中は移動が遅くなる（キーワード文は「遅くなる」まで。移動速度ペナルティ 50% という数値は PoE2DB のスキルデータを読み取った二次ガイドの記述で、ツールチップ文そのものではない）`[facts:duelist_stances_valour_parry_1_0]` https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide https://metaroad.gg/poe2/database/keywords/ready-stance
- ブラッドスタンスとサンドスタンスは、どちらもレディスタンスとして扱われる。「レディスタンスで使用時」の効果は両スタンスでも発動し、そのうえで各スタンス固有の追加効果が乗る `[facts:duelist_stances_valour_parry_1_0]`。
- スキルを使うと通常はスタンスが解ける。例外はウォークライとマーク（呪印）で、使ってもスタンスを維持する `[facts:duelist_stances_valour_parry_1_0]`。
  - 個別例外: レンディングダッシュ（Rending Dash）は「レディスタンスを解かずに使用できる」と明記されている。ダッシュで近づいてから構えスキルを出す、という回し方ができる（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点のツールチップ転載）。
- スタンス自体に固有のステータスボーナス（ダメージ＋◯%等）は確認できていない。価値は「次に使う剣スキルが構え版の効果になる」ことだけであり、構え版の内容はスキルごとに違う。スタンスの有無を一律の倍率として DPS 計算に入れない。

#### ブラッド／サンドへの入り方

スタンスに入れるスキルは限られており、条件を満たして長押しすると上位スタンスになる。確認できた入口は次の3スキル `[glossary]` https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide :

| 入口スキル | ブラッドスタンス条件 | サンドスタンス条件 |
|---|---|---|
| ブラッディドブレード（Bloodied Blade） | パリィ（Parried）状態の敵を消費して血肉の爆発を起こした、またはフレンジーチャージを消費して使った | — |
| サンドスカー（Sand Scour） | — | 敵をヘビースタンさせた、またはフレンジーチャージを消費した |
| グラディエイターズプロウェス（Gladiator's Prowess） | パリィ対象に当てて血肉の爆発を起こした | 敵をヘビースタンさせた |

- 条件を満たさずに長押しした場合は通常のレディスタンスになる `[glossary]`（サンドスカー:「長押しでレディ／サンドスタンス」）。
- フレンジーチャージ消費は条件の代替になる。パリィもヘビースタンも取れない単体ボス戦では、チャージを1個払って上位スタンスに入るのが安定経路になる https://conquestcapped.com/guides/path-of-exile-2/charges/ 。
- グラディエイターズプロウェスはフレンジーチャージ消費で両スタンスに同時に入れる、という記述がある https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide 。両立時の各スキル効果がどう重なるかは未確認（§9）。
- 注意（既知の落とし穴）: スタン狙い（Brink）は「そのスキル自体ではヘビースタンできない」ため、サンドスカーに付けるとヘビースタン経由のサンドスタンス移行を壊す可能性が高い。フレンジーチャージ消費の経路は残る。直接の相互作用情報は未確認で、ツールチップ文面からの推定 `[SKILL]`。

#### 構え版の例（スキルごとに違うことの確認用）

- パーフォレイト（Perforate）: レディスタンスでは最初の2突きを飛ばしてドリル（最終打撃）を即座に放つ。ブラッドスタンスではドリルの各敵への初撃でブラッドノヴァ、サンドスタンスではサンドディスクが出る `[glossary]` https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide 。
- サイクロン（Cyclone）: ブラッド／サンドスタンスから使うと血の波／サンドディスクが数秒間出る。持続は出典で食い違う（実キャラのツールチップ転載では 6 秒、発売前映像ベースのガイドでは 8 秒）ため §9 に回す（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）。
- スタンスを経由しない代替バフ: 血塗れ（Blood-Soaked）と砂まみれ（Sand-Ingrained）（日本語名は poe2db.tw/jp/Ready_Stance の説明文で2026-12-17確認）。対応スタンスにいない状態でスタンス効果を持つスキルを使うと、このバフを消費して「そのスタンスにいたこと」として扱われる https://vaal.tools/mechanics/ 。入手源としてサポートやユニーク剣が挙がっているが、網羅は未確認。

#### スタンス関連のパッシブ・サポート

- 斬撃のスタンス（パッシブ Slicing Stance）: 構え状態（Readied）で使ったスキルの出血威力 +40% `[SKILL]`。poe.ninja の読み取りとデータベースが食い違った前例があるノードなので、使う前に全文ツールチップで再確認する `[SKILL]` 鉄則2。
- 斬撃のスタンス（サポート Cleaving Stance）: レディスタンスに入れるスキルをサポートし、そのスタンスから使うスキルの効果範囲が 25% 増加する。ティア3、コスト倍率 120% というデータがあるが、1.0 で実際に入手できるかは出典が割れている（§9）`[glossary][deltas:support_gem:cleaving_stance]` https://exiledb.com/gems/cleaving-stance 。
  - パッシブとサポートが同名「斬撃のスタンス」なので、報告時はどちらかを必ず明記する `[SKILL][glossary]`。
- 防御のスタンス（Defensive Stance、サポート）: レディスタンスに入るとガードを獲得する、という要約がある。ガード量の数値は未確認 `[glossary]` https://outputlag.com/guides/path-of-exile-2-1-0-new-skills/ 。

#### 姿勢崩し（Broken Stance。敵側のデバフ）

自分のスタンスとは別物で、敵に付く状態異常系のデバフ。日本語名は poe2db.tw/jp/Broken_Stance で確認（2026-12-17）。

- 付与したヒットの軽減前物理ヒットダメージの 20% を蓄積し、付与者のその敵への以降のヒットに、同量がスケール不可の追加物理ヒットダメージとして乗る。姿勢崩し中の敵は再度眩暈（Daze）状態にならない `[facts:duelist_stances_valour_parry_1_0]`。
- 蓄積分は再度スケールしない（「スケール不可」）。二重に倍率を掛ける計算をしない `[facts:duelist_stances_valour_parry_1_0]`。
- 1.0 で蓄積率が 10% から 20% に上がったスキルがある（Vaulting Impact、ヴォルティングインパクト [glossary]）`[deltas:skill_gem:vaulting_impact]`。

### 7.2 勇猛（Valour）とグローリー（Glory）

どちらも「チャージ」とは別のリソースで、混同しない。

#### 勇猛（Valour）

- 勇猛1ごとにアーマーと回避力が 1% more になる。既定の上限は 40（＝最大で 40% more）`[facts:duelist_stances_valour_parry_1_0][deltas:unique:the_knight_errant]`。
- 勇猛は、獲得も消費もしない状態が 20 秒続くと全て消える `[facts:duelist_stances_valour_parry_1_0]`。
- 勇猛は憤怒（Rage）およびダークネス（Darkness）と排他。勇猛を獲得すると既存の憤怒／ダークネスが同量減り、勇猛を持っている間は憤怒もダークネスも獲得できない `[facts:duelist_stances_valour_parry_1_0]`。「勇猛と憤怒を両方積む」計算は成立しない。
- 主な入手源はナイト（Knight）の名誉に縛られし者（Honourbound）: レア／ユニークの敵が存在下にいる間、2秒ごとに勇猛を4獲得し、グローリーを10消費するごとに勇猛を4獲得する `[glossary]`。ユニーク The Knight Errant（日本語名未確認）は移動1メートルごとに勇猛を1獲得する `[deltas:unique:the_knight_errant]`。
- 誓約せし者（Oathsworn）は名誉に縛られし者状態になった時に、ダメージ性でないランダムなシュラインバフを 20 秒間獲得する `[glossary]`。

#### グローリー（Glory）

- グローリーはスキルごとの蓄積リソースで、全スキル共通のプールではない。各グローリースキルが自分の条件で貯め、最大まで貯まると発動できる（バナー、Hammer of the Gods（ハンマーオブゴッド [glossary]）等）`[facts:glory_mechanic_and_pob2_limits]`。
- バナー（ウォーバナー War Banner 等3種）は必要グローリー 100、持続 10 秒。アタックヒットでモンスターのパワーの 100% 分のグローリーを生成し、ユニークモンスター相手は生成量が 50% less（例: パワー20のユニークで10）`[facts:glory_mechanic_and_pob2_limits][facts:tactician_glory_and_opening_blows]`。実キャラのウォーバナーのツールチップでも「必要グローリー100／モンスターパワーの100%を生成／ユニークからは50% less／持続10秒」が確認できる（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）。
- 生成にはスキルごと・モンスターごとに 0.5 秒のクールダウンがある。獲得が 15 秒途切れると毎秒2ずつ減る。発動中のインスタンスがある間はそのスキルはグローリーを生成しない（バナーは例外）`[facts:glory_mechanic_and_pob2_limits]`。
- バナーは種類ごとに1つずつ同時設置が全クラス共通の基本仕様になった。タクティシャン（Tactician）の支払いが最も高いもの（Whoever Pays Best）は「スキルが最大グローリーの2倍まで貯められる」効果で、バナー専用ではない。対訳表では同ノードに「バナーは毎秒5のグローリーを獲得する」も併記されている `[facts:tactician_glory_and_opening_blows][glossary]`。
- 聖戦を導く（Lead the Crusade、ナイト）: グローリーを必要とするスキルは2秒ごとにグローリーを3生成する `[glossary]`。
- PoB2 はグローリーの静的な修正値とバナーのオーラ効果は追うが、生成と消費の回転（実効稼働率）はシミュレーションしない。稼働率100%前提で計算しない `[facts:glory_mechanic_and_pob2_limits]`。

### 7.3 チャージ（フレンジー／パワー／エンデュランス）

最重要の前提: **PoE2 のチャージには固有ボーナスがない。** PoE1 の「フレンジーチャージ1個で攻撃・キャスト速度とダメージ上昇」「パワーチャージでクリティカル率上昇」「エンデュランスチャージで被ダメージ軽減」という知識を持ち込まない。持っているだけでは何も起きず、生成するスキルと消費／参照するスキルの組み合わせで初めて価値が出る https://conquestcapped.com/guides/path-of-exile-2/charges/ （2026-12-13 更新、1.0 ゲームデータ照合と明記）。

#### 共通ルール

- 3種とも既定の最大数は3、持続は15秒。同種のチャージを新たに獲得すると全個数のタイマーが更新される（最大数で新規分が失われる場合も更新される）https://conquestcapped.com/guides/path-of-exile-2/charges/ 。実キャラ表示でも Charges 3 / 3 / 3 が確認できる（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）。
- チャージを消費するスキルを使っている間、その種のタイマーは止まる、という記述がある（出典は上記ガイドのみ。一次資料での裏取りは未了、§9）。
- 最大数はパッシブ・装備・アセンダンシーで増減できる。例: Redflare Conduit（日本語名未確認）は最大パワーチャージ +3 `[deltas:unique:redflare_conduit]`。
- 「◯◯チャージを持っている間」の効果は個数比例とは限らない。チャージレギュレーション（Charge Regulation）はパワーチャージ所持中にクリティカル率 27〜30% 増加、フレンジーチャージ所持中にスキル速度 18〜19% 増加で、どちらも所持の有無で一度だけ効く（個数分重ならない）`[facts:spirit_reservation_and_weapon_sets][deltas:skill_gem:charge_regulation]`。
- レアリティで生成数が増えるスキルが多い（通常／マジック1、レア2、ユニーク3）。例: レンディングダッシュのキル時フレンジーチャージ、ボーンシャッター（Boneshatter）のヘビースタン時エンデュランスチャージ `[deltas:skill_gem:boneshatter]`（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）。

#### 種類ごとの位置づけ（固有効果ではなく、主な生成／消費の傾向）

| チャージ | 対応属性 | 主な生成 | 主な消費・参照 |
|---|---|---|---|
| フレンジーチャージ（Frenzy Charge） | 器用さ | パリィ消費（エンゲージ Engage 等。1.0.0c で表示修正。PoE2DB 日本語版は2026-12-17時点で旧表示「エンレイジ」）、キル、カリング、マーク消費、凍結／麻痺／足止め | 剣・槍・弓スキルの強化版（スタンス移行含む）、全消費系バフ |
| パワーチャージ（Power Charge） | 知性 | カリングキル、感電消費、死体、コンボ消費 | クォータースタッフスキル、スペル、トーテム |
| エンデュランスチャージ（Endurance Charge） | 筋力 | ヘビースタン、アーマー完全破壊、ブロック | ウォークライのクールダウン回避、スラム、トーテム |

出典: https://conquestcapped.com/guides/path-of-exile-2/charges/ `[glossary]`

- Duelist 文脈の消費例: ブラッディドブレード／サンドスカー／グラディエイターズプロウェスはフレンジーチャージ1個消費で上位スタンス（§7.1）。エコーイングストライク（Echoing Strikes）とスライシングウィンド（Slicing Winds）はフレンジーチャージを全消費し、消費数で残像数／持続が伸びる `[glossary]` https://conquestcapped.com/guides/path-of-exile-2/charges/ 。
- 生成サポートの例: チャージ追加付与 I（Charge Profusion I）はチャージ生成時に 30% の確率で追加で1個生成する https://conquestcapped.com/guides/path-of-exile-2/charges/ 。
- 消費を節約するサポートの例: チャージ温存（Perpetual Charge）は消費時に 25% の確率でチャージが減らない（効果は得る）https://conquestcapped.com/guides/path-of-exile-2/charges/ 。

### 7.4 憤怒（Rage）

- 憤怒1ごとにアタックダメージが 1% more。既定の最大は30（＝最大で 30% more）https://www.poe2wiki.net/index.php?title=Rage&curid=917&oldid=108385 https://mobalytics.gg/poe-2/guides/rage 。
- 憤怒の獲得も被ダメージもない状態が4秒続くと、0.2秒ごとに1ずつ失う（＝毎秒5）。獲得か被ダメージで喪失タイマーが止まる https://www.poe2wiki.net/index.php?title=Rage&curid=917&oldid=108385 。
  - 旧仕様（2秒で喪失開始、0.1秒ごとに1＝毎秒10）のページも残っているので、古い記事の数値を使わない https://www.poe2wiki.net/index.php?title=Rage&oldid=47028 。
- ヒットによる憤怒獲得は0.5秒に1回まで（共有クールダウン）。近接ヒット時獲得などの修正値は合算されてからこの制限を受ける https://www.poe2wiki.net/index.php?title=Rage&curid=917&oldid=108385 https://mobalytics.gg/poe-2/guides/rage 。
- 「憤怒の効果 increased」系は憤怒バフ全体（固有の 1% more と「憤怒ごとに◯◯も付与」系の両方）に掛かる。例として Lv20 Berserk（バーサーク [glossary]）の憤怒効果 59% 増加で、憤怒30が実効 47% more 相当になる計算が示されている https://mobalytics.gg/poe-2/guides/rage 。この 59% は二次ガイドの数値で、使う前にツールチップで確認する。
- 最大数はパッシブ等で増える。例: アンガーマネジメント（Anger Management）最大 +15（代わりに喪失開始が200%速い）、戦闘トランス状態（Battle Trance）最大 +8 `[glossary]`。プライマルハンガー（Primal Hunger、キーストーン）は最大憤怒 100% more、直近に憤怒を4消費するごとに毎秒1自動回復する代わりに、憤怒の固有効果がなくなる `[glossary][facts:evasion_spells_and_acrobatics]`。
- 憤怒はコストとしても消費される。例: Rampage（ランページ [glossary]）は1.0で毎秒4憤怒消費（旧5）`[deltas:skill_gem:rampage]`。ブラッドレイジ（Blood Rage、1.0新規）は現在の憤怒を全消費し、消費1ごとにフレンジーチャージ獲得の超過確率（Surpassing Chance）5% を得る https://conquestcapped.com/guides/path-of-exile-2/charges/ `[deltas:skill_gem:blood_rage]`。
- 勇猛・ダークネスとは排他（§7.2）。憤怒を積む構成と勇猛を積む構成は両立しない `[facts:duelist_stances_valour_parry_1_0]`。
- サポート憤怒 I〜III（Rage I〜III）は日本語名のみ対訳表で確認済みで、効果文・数値は未取得。数値を言う前にツールチップ全文を確認する `[glossary]`。

## 8. 1.0で変わった点（古い知識を持ち込まないリスト）

この節は「PoE1 の知識」と「PoE2 0.x の知識」の両方を対象に、1.0.0 時点で使ってはいけない前提を列挙する。個々のビルド判断では、ここに載っていない数値も現在のツールチップで確認すること。

### 8.1 クラス・キャンペーン・試練

- 1.0.0 は10クラス／27アセンダンシー。Duelist（ナイト Knight／武具マスター Master at Arms）と Shadow（アサシン Assassin／インフィルトレイター Infiltrator）が1.0で追加された。旧情報の「8クラス／23アセンダンシー」を使わない `[facts:classes_released_vs_1_0_upcoming][glossary]`。
  - Duelist は筋力＋器用さの剣クラスで専用スキル23種、Shadow は器用さ＋知性の短剣・トラップ・シェードで29種 `[facts:classes_released_vs_1_0_upcoming]`。
  - Scion は PoE2 に存在しない。PoE1 のアセンダンシー名（Trickster、Slayer、Gladiator、Champion 等）で提案しない `[facts:classes_released_vs_1_0_upcoming]`。
  - 対訳表のアセンダンシー収録は26件で、27件目のアビサルリッチ（Abyssal Lich、poe2db.tw/jp、2026-12-17確認）は表の下に別記している。表にない＝存在しない、ではない（§9）`[glossary]`。
- キャンペーンは Act 1〜6。Act 5・6 で24エリア、ユニークボス18体、ベースタイプ120種以上が追加され、キャンペーン・インタールードは削除された（既存キャラの Qimah 七本柱ボーナスも消えた）`[facts:classes_released_vs_1_0_upcoming]`。
- アセンダンシーポイントは最大8で、得られるのはセケマの試練（Trial of the Sekhemas、Act 2）とカオスの試練（Trial of Chaos、Act 3）だけ。先祖の試練（Trial of the Ancestors、Act 4）は1.0でもアセンダンシーポイントを与えない。迷宮（Labyrinth）はない `[SKILL][facts:atlas_masters_and_pinnacles_0_5][glossary]` https://games.gg/path-of-exile-2/guides/path-of-exile-2-ascendancy-trials-all-8-points/ 。
  - セケマの試練では、ルーンワード（Runic Ward）が受けたダメージでもHonour（日本語名未確認）が減るようになった。ワードで Honour を守る前提は1.0で崩れている `[facts:trial_of_sekhemas_honour_relics_0_5]`。
  - カオスの試練はHonour バーがなく、代わりに Ruin が7スタックで即失敗する `[facts:trial_of_chaos_ultimatum_hazards_readiness]`。

### 8.2 ダメージ計算の土台

- **ブルータリティ（Brutality）の作り直し**: ブルータリティ I は「ダメージの25%を物理として追加、元素ダメージ 50% less」、II は追加30%・元素 50% less。旧仕様の「物理ダメージ more、元素ダメージなし、カオスダメージなし」ではない。カオスや毒は禁止されなくなった `[deltas:support_gem:brutality_i][deltas:support_gem:brutality_ii][facts:rakiata_rake_and_support_overhaul]`。旧ブルータリティ III は純粋なブルータリティ（Pure Brutality）に改名された `[deltas:support_gem:pure_brutality][glossary]`。
  - 「物理として追加」は gain-as-extra であり、元のタイプの increased では伸びず、追加先タイプの修正で伸びる。追加されたダメージは再変換できない `[facts:gain_as_extra_scaling]`。出血ビルドでは出血の元になる物理ヒットが太る点が要点 `[SKILL]`。
- **アーマー係数は10を採用（⚠GGG未公表、12説も残る）**: 軽減率 = アーマー ÷（アーマー + 10 × ヒットダメージ）、上限90% [2026-12-14再検証]。
  - 「アーマーの◯%が元素ダメージにも適用」系は、耐性適用前の大きなヒットに対して軽減計算する。耐性後の小さいヒットに効く前提で計算しない `[facts:armour_formula_and_before_resistances]`。
  - アーマーブレイクでアーマーが0未満（オーバーブレイク）になると、物理ヒット被ダメージが増える側に働く `[facts:armour_formula_and_before_resistances]`。
- **変換は2段階まで**: (1) スキル固有の変換、(2) 装備・パッシブ等の非スキル変換が残りに同時適用。2回変換はできず、継続ダメージは変換できない。変換後のダメージは変換先タイプの修正でしか伸びない（全体の「物理ダメージ increased」は変換後の元素ダメージに乗らない）`[facts:damage_conversion_two_step]`。PoE1 の物理→雷→冷気→火→カオスの多段変換チェーンを持ち込まない。
- **品質は more で乗る**: 格闘武器は品質1%ごとにローカル物理ダメージ 1% more（品質20%で1.20倍）で、ローカルの物理 increased と乗算になる。防具もアーマー／回避／エナジーシールド／ルーンワードに同様。PoE1 のように increased と加算しない `[facts:quality_multiplicative_more][SKILL]`。
  - アイテム自体の品質上限は 40% から 50% に上がった。ただし外部から付与される品質（ジェムリングリージョネア Gemling Legionnaire の付与等）はこの上限の対象外 `[facts:quality_multiplicative_more][facts:quality_50_cap_and_breach_craft][deltas:base_item:item_quality_cap]`。
  - 罠: ブリーチの指輪（Breach Ring）は基礎の最大品質40%にVaal Catalysing Infuser（日本語名未確認、+10%）で上限50%に届くため、そこにEssence of the Breach（日本語名未確認、最大品質 +20%、フラクチャード接頭辞）を付けると無駄になる `[facts:quality_50_cap_and_breach_craft]`。
- **クリティカルの基礎**: プレイヤーのクリティカルヒットダメージボーナス基礎は +100%（クリティカル時200%）。PoE1 の +50%（150%）ではない。「クリティカルダメージボーナス increased」は基礎ボーナスに乗算で掛かる `[facts:base_crit_damage_bonus_100]`。
- **属性の固有ボーナスは単一**: 筋力1 = 最大ライフ +2、器用さ1 = 命中力 +6、知性1 = 最大マナ +2。レベルアップでは属性は増えず、ライフ +12／マナ +4／命中力 +6 が増える。PoE1 の「筋力で近接物理%・器用さで回避%・知性でエナジーシールド%」はない `[facts:attribute_inherent_bonuses]`。
- **命中力の距離減衰**: 20ユニットを超えると命中力が下がり始め、90ユニットで最大 90% less になる。遠距離ほど当たらない `[facts:accuracy_distance_penalty]`。
- **チャージに固有ボーナスはない**（§7.3）。PoE1 のチャージ効果表を使わない https://conquestcapped.com/guides/path-of-exile-2/charges/ 。
- **カリングの閾値はレアリティ依存**: ノーマル35%／マジック20%／レア10%／ユニーク5%のライフ以下でカリング。ユニークボスを10%で倒せる前提にしない `[facts:culling_strike_rarity_thresholds]`。
- **リーチ**: ヒットごとにリーチ量を1.0秒かけて回復する。40,000を超えるヒットはリーチ計算上40,000として扱われる。PoE1 のインスタンス上限・総量上限の式を持ち込まない `[facts:leech_one_second_and_40k_hit_cap]`。
- **耐性と貫通**: 耐性上限は既定75%、ハードキャップ90%。上限超過分は呪い・曝露へのバッファになるが貫通には効かない。貫通はヒットのみに効き、状態異常ダメージには効かない `[SKILL][facts:resistances_penetration_leech_ailments_crit_1_0]`。

### 8.3 状態異常まわり（1.0で大きく変わった）

- **出血**: 基礎威力は軽減前物理ヒットの 15%/秒から 30%/秒に倍増し、モンスターへの基礎持続は5秒から8秒になった（プレイヤー／ミニオンは5秒のまま）`[facts:poison_impale_armour_break_freeze_pin_1_0]` https://poe2.mgn.gg/bleeding 。旧数値で出血DPSを計算しない。
  - 代わりに、汎用の出血付与源（パッシブツリー、ジュエル、Bleed I〜IV サポート、Incision サポート）は削除された。「どのスキルにも出血を付けて出血ビルド」は成立しない `[facts:poison_impale_armour_break_freeze_pin_1_0]`。
  - レーキ（Rake）の「出血威力 100% more」は削除された。全体の出血倍増と二重に数えない `[facts:rakiata_rake_and_support_overhaul]`。
  - ヘラルドオブブラッド（Herald of Blood）は出血の悪化（Aggravate）確率を失い、代わりに出血威力 increased を与えるようになった。爆発で死体も破壊しなくなった `[deltas:skill_gem:herald_of_blood][facts:spirit_reservation_and_weapon_sets]`。悪化の上乗せをヘラルド前提で計算しない。
- **毒**: 基礎持続は2秒から4秒。汎用の毒付与源（Poison I〜III 等）は削除。ガス雲は敵1体に壊死毒（Necrotic Poison）を1つだけ維持し、重ねがけできない `[facts:poison_impale_armour_break_freeze_pin_1_0][facts:necrotic_poison_decay_opening_blows_exposure_1_0]`。
- **発火**: 基礎持続は4秒から5秒。可燃性（Flammability）の蓄積で発火確率が決まる仕組みで、クリティカルが自動で発火させるわけではない `[facts:ignite_flammability_system]`。
- **感電・冷気・凍結**: 感電は基礎で被ダメージ 20% 増加の固定威力（PoE1 のようにヒット量で5〜50%に伸びない）。冷気（Chill）は30〜50%の鈍足で、30%未満は無視される `[facts:shock_chill_freeze_electrocute_thresholds]`。
- **曝露（Exposure）**: 既定で耐性 -30%（旧 -20%）、持続4秒。マジック／レア／ユニークには効果がそれぞれ 15%／30%／50% less になる `[facts:necrotic_poison_decay_opening_blows_exposure_1_0]`。
- **衰弱（Withered）**: 1スタックで継続ダメージ被ダメージ 5% 増加、最大10スタック。カオスヒットには効かなくなった（キーストーン・ウィザリングディスインテグレーション（Withering Disintegration）を取った場合のみカオスヒットにも効くが、その代わり継続ダメージを与えられなくなる）`[facts:withered_1_0_dot_only_and_withering_disintegration]`。
- **串刺し（Impale [glossary]）**: 上限20スタック。付与できるヒットは取り出し（extract）できないため、付与用と取り出し用の2スキル回しが必須 `[facts:poison_impale_armour_break_freeze_pin_1_0]`。
- **アーマー系デバフは3種**: 完全破壊（Fully Broken）はモンスター15秒／プレイヤー4秒で、非プレイヤーは物理ヒット被ダメージ 25% 増加。アーマー寸断（Sundered Armour、poe2db.tw/jp、2026-12-17確認）はさらに 25% 増加、アーマー切断（Riven Armour）は付与ヒットの軽減前物理の5%を蓄積して以降のヒットに上乗せする `[facts:poison_impale_armour_break_freeze_pin_1_0]`。
- **スタンは2種**: ライトスタン（0.5秒の中断）とヘビースタン（ポイズバー満了で3.0秒行動不能）。「スタン＝1種類」で語らない `[facts:light_stun_vs_heavy_stun_mechanics]`。
- **オープニングブロー（Opening Blows）**: 一部の「フルライフの敵に」条件が置き換わった。ヒット前のライフがノーマル65%以上／マジック80%以上／レア90%以上／ユニーク95%以上で成立する。ただし全てのフルライフ条件が置き換わったわけではない（弱点看破 Find Weakness、奇襲 Surprise Attack はフルライフ判定のまま）`[facts:tactician_glory_and_opening_blows][facts:necrotic_poison_decay_opening_blows_exposure_1_0]`。
- **クリティカルウィークネス（Critical Weakness、poe2db.tw/jp、2026-12-17確認）**: 1スタックで合計クリティカル率に +1%（increased の乗算対象外）、最大10スタック、持続8秒。旧仕様の20スタック・increased 乗算で計算しない `[facts:critical_weakness_1_0_flat_total_crit]`。
- **穢れた血（Corrupted Blood）**: 平坦な物理継続ダメージではなく、蓄積したライフ損失を倍化する仕組みに作り直された。PoE1／0.x の感覚で語らない `[facts:corrupted_blood_1_0_stored_life_loss_doubler]`。

### 8.4 ジェムまわり

- **ジェムのリシェイプ（1.0追加）**: フード姿の男（Hooded One）にゴールドを払うと、スキル／サポートジェムを同種・同レベルの未加工ジェムに戻せる。未加工ジェムから作れないジェム（リネージュ等）は対象外で、品質は失われる `[SKILL][facts:support_gems_0_3_tiered_freedom]`。追加したサポートソケットは2個に戻る（1.0.0c でリシェイプ時に警告が出るようになった）。コラプト済みが対象外かは独立した出典が無く未確認。スピリットジェムも対象とされる（§9.1の注記参照）。
- **サポートの1キャラ1個制限は撤廃済み**: 通常サポートは同じスキル内では同カテゴリ1個までだが、キャラ全体では何個でも使える。1キャラ1個制限が残るのはリネージュサポートと、持続予約スキルに全体効果を与えるサポートだけ。属性不足で無効になるのはそのサポートだけで、スキル全体は止まらない `[facts:support_gems_0_3_tiered_freedom]`。0.1.0 の制限を繰り返さない。
- **サポートの大量削除・改名**: 旧サポート約50種が削除／変換され、新規の通常サポート約70種とリネージュ13種が追加された `[facts:support_gems_0_3_tiered_freedom][facts:lineage_supports_endgame]`。件数は集計方法で割れる（削除48〜52、改名約30〜47。§9）。
  - 削除・入手不可の代表: Bleed I〜IV、Poison I〜III、Incision、Blindside、Pin II／III、Pinpoint Critical、Inexorable Critical I／II、Upwelling I／II、Urgent Totems III、Brutus' Brain（いずれも日本語名未確認のものは英語名のまま）`[facts:support_gems_0_3_tiered_freedom]`。
  - ログイン時に削除されるもの: Catharsis、Volatility `[facts:support_gems_0_3_tiered_freedom][deltas:support_gem:volatility]`。
  - 変換されるもの: Armour Break I〜III は Break Endurance（破壊時エンデュランス）の効果に、Cold／Fire I／Lightning Penetration は Elemental Penetration（元素耐性貫通 [glossary]）に変換された `[facts:support_gems_0_3_tiered_freedom][glossary]`。
  - 改名の代表: Ambush → 弱点看破（Find Weakness）、Blind I → 奇襲（Surprise Attack）、Blind II → Blinding Potency、Elemental Armament III → Elemental Conflux、Projectile Acceleration II → Phasing、Mirage Archer → Projected Mirage、Brutality III → 純粋なブルータリティ（Pure Brutality）`[facts:support_gems_0_3_tiered_freedom][glossary]`。改名は効果変更を伴うことが多いので、名前だけ読み替えない。
- **ソケットはジェム側にある**: Chromatic Orb と Orb of Fusing（どちらも日本語名未確認）は存在しない。スキルジェムは初期でサポートソケット2個を持ち、宝飾職人のオーブ（Jeweller's Orb）系で3／4／5個に増やす `[facts:uncut_gems_and_jewellers_sockets]`。
- **予約はマナではなくスピリット**: ヘラルド・オーラ・バナー等の持続効果はスピリットを予約する。基礎スピリットは0で、キャンペーンのボスから +100 が得られる。武器セットごとにスピリット総量と予約が別管理になる `[facts:spirit_reservation_and_weapon_sets]`。
  - 装備が付与する持続バフと同名のジェムは重ねて有効化できない `[facts:spirit_reservation_and_weapon_sets]`。
  - サポートジェムのマナコスト倍率はスピリット予約量を増やさない（追加予約サポートと予約倍率サポート9種が例外。§3.6）。PoB の Spirit 不足表示と実ゲームが食い違うことがある `[SKILL]`。
- **メタジェムはエネルギー制**: Cast on Critical 等は固定クールダウンではなく、メタジェムごとのエネルギーが溜まると発動する。必要エネルギーは基礎キャスト時間0.1秒ごとに10、追加キャスト時間0.1秒ごとに20 `[facts:meta_gems_energy_mechanics]`。
  - Comet 等の「基礎1.0秒＋追加1.0秒」は「基礎2.4秒」に一本化され、必要エネルギーは300から240に下がった。上がったと誤読しない `[facts:meta_gems_energy_mechanics]`。
- **トーテム**: トーテムがスキルを使うたびにプレイヤーがコストを払い、クールダウンはプレイヤーと共有する。置いたら無料・独立クールダウンという0.xの前提は使えない `[facts:totems_1_0_player_cost_and_shared_cooldowns]`。
- **個別サポートの作り直し（計算に直結するもの）**:
  - Rakiata's Flow（ラキアタの流れ [glossary]）は強化（Empowered）されたスペル／アタック専用になった `[facts:rakiata_rake_and_support_overhaul]`。
  - Arakaali's Lust（アラカーリの肉欲 [glossary]）は毒1つごとに 8% more、上限 40% more。バグで320%まで伸びていた旧挙動は修正済み `[facts:rakiata_rake_and_support_overhaul][deltas:support_gem:arakaalis_lust]`。
  - Chain（連鎖）系は初撃の less ダメージがなくなった `[facts:rakiata_rake_and_support_overhaul]`。
  - Chaos Attunement（カオスアチューンメント [glossary]）は「非カオスダメージ -50%」が消え、ダメージの20%をカオスとして追加するだけになった `[facts:rakiata_rake_and_support_overhaul]`。

### 8.5 防御・フラスコ・チャーム

- **ユーティリティフラスコはない**: フラスコはライフ1・マナ1の手動使用のみ。代わりにチャームが条件で自動発動し、スロットは最大6個（ベルトの固有プロパティで +1〜2 等）。クイックシルバー等の前提で移動・防御を組まない `[facts:charms_replace_utility_flasks][SKILL]`。
  - 解凍のチャーム（Thawing Charm）は凍結時に発動し3秒間凍結無効 `[SKILL]`。
  - Pragmatism（日本語名未確認）装備時はチャームを使えなくなる代わりに、装備チャームごとに受動ボーナスが付く。シャーマン（Shaman）の聖なる流れ（Sacred Flow、空きチャームスロットごとにスピリット +40）とは正反対で両立しない `[facts:charms_replace_utility_flasks][facts:anti_synergy_traps_1_0][glossary]`。
- **回避はスペルにも効く**: 赤フラッシュのボススキル以外の全ヒット（範囲・スペル含む）を回避でき、上限は95%（0.3.0以降）[2026-12-14再検証]。
  - 旧キーストーン Acrobatics（全ヒット回避可能・回避力 75% less）は1.0で削除され、その位置はプライマルハンガーになった `[facts:evasion_spells_and_acrobatics][glossary]`。
- **受け流し（Deflection）**: PoE1 のスペルサプレッションの代わりに、AoE含む全ヒットに対して独立判定し、既定でヒットダメージの40%を防ぐ `[facts:deflection_0_5_formula]`。
- **ブロック**: 受動ブロック率の基礎上限は50%（ハードキャップ90%）。PoE1／0.1.0 の75%ではない。能動ブロック（盾を構える／パリィ）も別にある `[facts:passive_block_cap_50_and_active_block]`。
  - 筋力＋器用さの盾は Round Shield ではなくTarge（日本語名未確認）で、付与スキルは Raise Shield（レイズシールド [glossary]）ではなくパリィ（Parry）。パリィは Buckler（日本語名未確認）、Targe（日本語名未確認）、オフハンドの片手剣で使える `[facts:passive_block_cap_50_and_active_block][facts:duelist_stances_valour_parry_1_0][deltas:base_item:targes]`。「パリィには Buckler 必須」ではない。
- **エナジーシールドとカオス／出血／毒**: カオスダメージはエナジーシールドを素通りせず、代わりに2倍のエナジーシールドを削る。出血と毒はエナジーシールドを素通りしてライフを削る。PoE1 と逆 `[facts:energy_shield_chaos_2x_and_bleed_poison_bypass]`。
- **Grim Feast（グリムフィースト [glossary]）**: エナジーシールドを溢れさせる旧仕様は廃止され、ミニオン蘇生スキルになった。「必須スピリットジェム」として勧めない `[facts:grim_feast_minion_revival_rework]`。

### 8.6 同名キーストーンの中身が違う

名前が PoE1 と同じでも効果が別物。名前だけで判断しない。

- Chaos Inoculation（カオスイノキュレイション [glossary]）: 最大ライフ1、カオスダメージと出血の両方に完全免疫 `[facts:keystone_chaos_inoculation]`。
- Eldritch Battery（エルドリッチバッテリー [glossary]）: エナジーシールドをマナに変換し、スキルのマナコストが2倍になる `[facts:keystone_eldritch_battery]`。
- Mind Over Matter（マインドオーバーマター [glossary]）: 全ダメージの100%をライフより先にマナで受ける代わり、マナ回復率 50% less `[facts:keystone_mind_over_matter]`。
- Glancing Blows（グランシングブロウズ [glossary]）: ブロックとは無関係で、「回避判定が不利（Unlucky）、受け流し（Deflection）判定が有利（Lucky）」 `[facts:keystone_glancing_blows]`。
- Avatar of Fire（アバターオブファイヤー [glossary]）: 全ダメージの75%を火に変換し、火以外のダメージを与えられない `[facts:keystone_avatar_of_fire]`。
- アンウェイバリングスタンス（Unwavering Stance）: ライトスタンを受けなくなる。スプリント中のヒットはヘビースタンではなく35%のヘビースタン蓄積になり、スプリントの移動速度ボーナスが半分になる `[glossary][facts:light_stun_vs_heavy_stun_mechanics]`。
- Resolute Technique（レゾリュートテクニック [glossary]）: 命中が保証されるのではなく、命中力が2倍になる代わりにクリティカルしなくなる `[facts:keystones_damage_resources_minions_1_0]`。
- クリムゾンアサルト（Crimson Assault）: 出血が悪化し威力 50% more だが基礎持続1秒。回避の多いボス戦では出血が切れやすい `[SKILL]`。

### 8.7 マップ・アトラス・クラフト・経済

- **ウェイストーン（Waystone）の復活回数はモッド数で減る**: ノーマル（モッド0）5回、マジック（モッド2）4回、モッド4のレア2回、モッド6のレア0回（1回死ぬとマップが終わる）。PoE1 の6ポータル前提も、0.1 の1ポータル前提も使わない `[facts:waystone_revives_portal_scaling]`。
- **Tablet（日本語名未確認）はマップデバイスに直接入れる**: 旧仕様の「塔の中で使う」ではない。Scarab（日本語名未確認）と呼ばない `[facts:tablets_in_map_device_and_towers]`。
- **アトラス**: コアアトラスツリーは75ポイント。リーグピナクルボスの撃破で得られるアトラスパッシブポイントは3（旧6ではない）`[facts:atlas_masters_and_pinnacles_0_5]`。Kirac／Maven 等の PoE1 のマスター名を持ち込まない。
- **クラフトの前提が違う**: Orb of Scouring、Orb of Alteration（どちらも日本語名未確認）、PoE1 のクラフトベンチのメタモッド（接頭辞変更不可等）は存在しない `[facts:crafting_no_scour_no_alteration_no_bench]`。
  - モッドのティアは T1 が最強（0.2.1 で逆転済み）。0.1.0 の「T1が最弱」を使わない `[facts:crafting_tier_numbering_t1_is_best]`。
  - エッセンスは PoE1 と違い、レッサー〜グレーターはマジックをレア化して保証モッドを1つ足し（既存モッドは残る）、パーフェクト／コラプトはレアのランダムモッド1つを消して保証モッドを足す `[facts:crafting_essences_vs_perfect_corrupted_essences][SKILL]`。
  - 錬金術のオーブ（Orb of Alchemy）はマジックアイテムにも使え、既存モッドを消してレアに作り直す `[facts:alchemy_orb_magic_reroll_0_5][SKILL]`。
  - ルーンは上書き可能（「一度付けたら永久」は0.1.0の話）。ただし Socket-Bound（日本語名未確認）のルーンは上書きできない `[facts:crafting_augment_sockets_overwrite_and_bonded]`。
  - Homogenising 系オーメンとリコンビネーター（Recombinator、日本語名未確認）は削除済みで、旧メタのクラフト手順を提案しない `[facts:crafting_homogenising_and_recombinators_removed]`。
- **リスペックはゴールド**: Orb of Regret（日本語名未確認）はドロップしない。パッシブ／アセンダンシーの振り直しはゴールド払い `[facts:gold_economy_respec_gamble_async_trade]`。
- **価格は日々動く**: 通貨価格を言うときはリーグ・日時・集計元を明記し、古い価格を断定しない `[SKILL]`。

## 9. 未確認事項

「分からないことを推測で埋めない」ための一覧。各項目に、食い違いの内容と、どうすれば確定できるかを書く。確定したらこの節から消して該当節へ移す。

### 9.1 主要な未確認（2026-12-14 時点）

- **ヘラルドオブブラッド（Herald of Blood）Lv6 の出血威力ボーナス: 12% でほぼ確定、ただし範囲表記に食い違いあり。**
  - Lv6 = 出血威力 12% increased。レベル別表（Lv4=10%、Lv6=12%、Lv7=13%、Lv10=16%、Lv20=26%）と、2026-12-13 更新の実キャラの Lv6 ツールチップ転載（12%）が一致する https://www.vietrpg.com/en/guides/path-of-exile-2/skill-gem/herald-of-blood （pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）。Lv4 の +10% を仮置きした古い計算は、Lv6 では 12% に置き換えてよい。
  - 食い違い: 公式パッチノート由来の要約は「ジェムレベル4〜20で 10〜29%」`[deltas:skill_gem:herald_of_blood]` だが、レベル別表では Lv20 が 26% で 29% に届かない。品質や他要素込みの数値なのか、ノート側の転記違いなのかは未確認。Lv20 近辺の数値を使うときはゲーム内ツールチップで確認する。
  - ついでに同ジェムの爆発は「爆発した敵の失血の15%をスケール不可の物理アタックダメージとして与える」、基礎物理ダメージは Lv6 で 22〜33（上記実キャラ転載）。品質効果は未確認。
- **流血（Bloodletting）に出血威力 +10% があるか: 未確定。**
  - 対訳表の効果文は「出血状態の敵に対するアタックダメージが20%増加する／付与した出血がダメージを与える速度が10%速くなる」の2行のみで、出血威力 +10% はない `[glossary]`。
  - 一方 poe.ninja の読み取りには出血威力 +10% があり、ローカル tree データにはない `[SKILL]`。現在は tree 側（+10%なし）を採用中（その後 2026-12-15 のゲーム内確認で +10% は無いと確定。SKILL.md・mechanics.md §9 参照）。
  - 確定方法: ゲーム内パッシブツリーでノードのツールチップ全文を見るか、PoE2DB 日本語版の個別ページで確認する。出血威力の合計に10%入れるかどうかで実効DPSが変わるので、計算時は採用側を明記する。
- **スピリットジェムがリシェイプ対象か: 未確定。**
  - 公式パッチノートの文面は「スキルジェムとサポートジェムをリシェイプできる」で、スピリットジェムに触れていない https://poecaddy.com/patch-notes/1-0-0 `[facts:support_gems_0_3_tiered_freedom]`。
  - 二次ガイドには「スピリットジェムも対象で、GGG が確認した」と書くものと、スキル／サポートのみと書くものが両方ある https://gameriv.com/path-of-exile-2-reset-skill-support-gems/ https://vaalcore.com/guides/mechanics-skills 。Wiki は「加工済みジェムを同種・同レベルの未加工ジェムと交換」と一般化して書く https://www.poe2wiki.net/wiki/Gem#Support_gems 。
  - 確定方法: フード姿の男のリシェイプ画面にスピリットジェムを置いてみる（確定前に貴重なスピリットジェムで試さない）。それまでは「対象外の可能性あり」として案内する。
  - 併せて未確認: リシェイプのゴールド費用の具体額（「パッシブ1点の振り直し程度」という発売前インタビュー由来の目安のみ）https://www.arpgcentral.com/poe2-1-0-gem-reshaping-jonathan-rogers-la/ 。
- **斬撃のスタンス（サポート Cleaving Stance）が1.0で入手できるか: 未確定。**
  - 効果自体は複数データベースで一致する（レディスタンスから使うスキルの効果範囲 25% 増加、ティア3、コスト倍率120%）https://exiledb.com/gems/cleaving-stance `[glossary]`。変更点データ（非公開）にも1.0新規サポートとして載る `[deltas:support_gem:cleaving_stance]`。
  - しかし exiledb は「ゲームファイルにはあるが PoB の現行ジェム一覧にないため、1.0.0 では入手不可（削除または未リリース）の可能性が高い」と注記している https://exiledb.com/gems/cleaving-stance 。一方、PoE2DB 日本語版は入手元を「サポートジェムの原石 (レベル3)」と表示し（https://poe2db.tw/jp/Cleaving_Stance 、2026-12-17確認）、「未加工ジェム・ティア3」と書くデータベースもある https://gamingwithdaopa.ellatha.com/poe2/gems/cleaving-stance/ 。
  - 確定方法: ゲーム内のジェムカッティング画面でティア3サポート一覧に存在するか見る、または取引で実物を確認する。それまでは構成案に入れない。
- **ノータブルまでの必要パッシブ点数**: キャラの現在位置からの最短経路をツリーで数えるまで、取得時期を断定しない。
- **スキルのサポートソケット数**: サポート差し替え案は、そのスキルの現在のソケット数を確認してから出す。
- **アセンダンシー付与スキルのレベル（例: 闘技場の血 Blood of the Arena）: 要確認**。アセンダンシー付与スキルは PoB エクスポート補完でも再現できない場合があり、効果は手計算側で扱う `[SKILL]`。

### 9.2 その他の食い違い・未裏取り

- **アセンダンシー総数 26 vs 27**: ファクト集は10クラス／27アセンダンシーで、Witch にアビサルリッチ（Abyssal Lich）を含む `[facts:classes_released_vs_1_0_upcoming]`。対訳表のクラス表は26件で、アビサルリッチは表の下に別記（日本語名は poe2db.tw/jp/Abyssal_Lich で2026-12-17確認）`[glossary]`。クラス数を言うときは27、対訳表の収録は26と区別する。
- **サポート削除・改名の件数**: ファクト集は「旧サポート約50種削除、改名47種」`[facts:support_gems_0_3_tiered_freedom]`、変更点データ（非公開）の集計は削除52件・改名40件（全834エントリ中）。集計範囲（オーグメントやベースアイテムを含むか等）の差とみられるが、正確な内訳は未確認。件数を断定せず「約50種削除」と言う。
- **サイクロン（Cyclone）のブラッド／サンド強化の持続**: 実キャラのツールチップ転載（pathofcodex.com 掲載の他プレイヤーのキャラページ、2026-12-13 時点）では6秒、発売前映像ベースのガイド https://guides-factory.com/guides/poe2-duelist-class-guide では8秒。実キャラ側（6秒）が新しそうだが、ジェムレベル差の可能性も含めゲーム内確認が要る。
- **レディスタンス中の移動速度ペナルティ 50%**: キーワード文は「遅くなる」までで、50% は PoE2DB データを読み取った二次ガイドの数値 https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide 。一次資料での裏取り未了。
- **チャージ持続15秒・最大3・消費中タイマー停止**: 最大3は実キャラ表示でも確認できるが、持続15秒と「消費スキル使用中はタイマーが止まる」は二次ガイド1件の記述 https://conquestcapped.com/guides/path-of-exile-2/charges/ 。ゲーム内のキャラクター画面（チャージ欄）で裏取りしたい。
- **グラディエイターズプロウェスでブラッド＋サンド両スタンス同時成立時の挙動**: 同時に入れるという記述はあるが、各スキルのブラッド版とサンド版が両方出るのか、片方だけなのかは未確認 https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-duelist-class-guide 。
- **防御のスタンス（Defensive Stance）のガード量**: 「レディスタンスに入るとガード獲得」という要約のみで数値未確認 `[glossary]`。
- **憤怒 I〜III（Rage I〜III）サポートの効果数値**: 日本語名のみ確認済みで効果文未取得 `[glossary]`。同様にバーサーク（Berserk）Lv20 の憤怒効果 59% 増加は二次ガイドの数値 https://mobalytics.gg/poe-2/guides/rage 。
- **純粋なブルータリティ（Pure Brutality）の正確な効果**: 対訳表は要約のみ。変更点データ（非公開）では「旧ブルータリティ III から改名、敵の物理軽減を無視する20%確率は削除」までしか分からない `[glossary][deltas:support_gem:pure_brutality]`。追加物理の割合と元素 less の有無はツールチップ確認が要る。
- **血塗れ／砂まみれ（Blood-Soaked／Sand-Ingrained）の入手源と持続**: 仕組み（消費してスタンス扱い）は確認できたが、入手源の網羅・持続は未確認（日本語名は2026-12-17に poe2db.tw/jp で確認済み） https://vaal.tools/mechanics/ 。
- **姿勢崩し（Broken Stance）の持続時間**: 蓄積率20%は確認済み（poe2db.tw/jp/Broken_Stance の説明文も20%）だが、デバフ持続は未確認 `[facts:duelist_stances_valour_parry_1_0]`。
- **勇猛（Valour）の消費先と上限増加手段**: 獲得源と上限40・排他ルールは確認済みだが、勇猛を消費する効果の網羅と上限を上げる手段は未確認 `[facts:duelist_stances_valour_parry_1_0]`。
- **グローリーのスキル別必要量**: バナーの100は確認済みだが、他のグローリースキルはスキルごとに閾値が違うとされるだけで、個別の数値は未収集 `[facts:glory_mechanic_and_pob2_limits]`。
- **スタン狙い（Brink）をサンドスカーに付けた場合の実際の相互作用**: 「ヘビースタン経由の移行を壊す可能性が高い」はツールチップ文面からの推定で、直接の相互作用情報はない `[SKILL]`。
- **試練キーのレベル要件**: セケマ／カオスの各段階のキー要件（レベル・フロア数）は0.5.x の値が1.0でも使われているとされるが、1.0ノートで再明記されていないため、最初のキーで表示を確認する https://therealsmaw.com/gameguides/poe2/progression/ascendancy-trials-guide/ 。
- **計算環境側の未解決**: poe.ninja の PoB エクスポートが1.0新スキルのグループを落とす件、PoB のサポート計算が1.0新クラス帯で当てにならない件は、2026-12-14 時点で未解決の既知問題。直ったかどうかは毎回エクスポートの完全性確認で判定する `[SKILL]`。

### 9.3 日本語名が未確認のまま英語名で書いた主な用語

推測訳を避けるため、以下は対訳表に載るまで英語名＋「日本語名未確認」で扱う（§7・§8 内の表記も同じ）。

- Pragmatism、The Knight Errant、Redflare Conduit、Buckler、Tablet、Honour
- 2026-12-17 に確認し、`data/keywords.md` か対訳表に載せたもの: Blood Rage＝ブラッドレイジ、Necrotic Poison＝壊死毒、Riven Armour＝アーマー切断、Corrupted Blood＝穢れた血
- 2026-12-17 に PoE2DB日本語版で確認し、本文を日本語名に置き換えたもの（対訳は glossary.md のアセンダンシー表の下）: Abyssal Lich＝アビサルリッチ、Blood-Soaked＝血塗れ、Sand-Ingrained＝砂まみれ、Broken Stance＝姿勢崩し、Sundered Armour＝アーマー寸断、Critical Weakness＝クリティカルウィークネス
- 確認方法は `SKILL.md` の手順どおり、PoE2DB 日本語版 `https://poe2db.tw/jp/<English_Name>` の個別ページで1件ずつ当たる。確認できたら対訳表に足してから本文を置き換える。

## 付録: ゲーム内画面で確認した日本語用語（2026-12-14、ゲーム内スクリーンショット）

- 属性: 筋力 / 器用さ / 知性
- 資源: ライフ / エナジーシールド / マナ / スピリット
- 防御: アーマー（推定物理ダメージ軽減率、アイテムアーマー）/ 回避力（推定回避率）/ ブロック
- 耐性: 火耐性 / 冷気耐性 / 雷耐性 / 混沌耐性（最大値75%表記）
- 憤怒: 憤怒最大値30、固有憤怒喪失遅延4秒、秒間固有憤怒喪失量5（実測値。基礎値か修正込みかは未分離）
- 状態異常保護: 元素系状態異常閾値
- フラスコ: フラスコライフ回復速度モッド等、チャーム: チャームチャージ獲得モッド
- チャージ: パワーチャージ最大数 / フレンジーチャージ最大数 / エンデュランスチャージ最大数（各3）
- その他: 移動スピードモッド
- 名称の表示例: アセンダンシー「武具マスター」（Master at Arms）、エリア「タイタンの洞窟」

### 耐性ペナルティ
- 元素耐性（火/冷気/雷）に進行ペナルティ。混沌は対象外。
- Act1: 0 / Act2: -10 / Act3: -20 / Act4: -30 / エリアLv54-59: -40 / 60-64: -50 / 65+: -60。
- 75%キャップ到達に必要な装備分はペナルティ分だけ増える（エンドゲーム135）。
- 出典: poe2wiki Resistance、exiledb（ゲームファイル由来と明記）、raiddex。2026-12-14確認。
