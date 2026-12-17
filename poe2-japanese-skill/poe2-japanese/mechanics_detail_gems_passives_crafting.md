# ジェム・パッシブ・クラフトの詳細

- mechanics.md の詳細ファイル（2026-12-14時点、PoE2 1.0.0）。本体 §4〜6 の全文（レベル表・報酬12件・リスペック表・下限表含む）。
- 日本語名は確認済みのみ。未確認は英語名＋未確認。数値の出典タグは mechanics.md 冒頭の出典タグ表を見る。
- mechanics.md 本体の要約と食い違ったら、新しい検証結果を優先し、両方を直すこと。
- このファイルのタグ: [RAID-*]=raiddex各ガイド、[EXILEDB-RESPEC]=exiledb、[MOBA-*]=Mobalytics、[WIKI-*]=poe2wiki（旧版含む）、[PE-CRAFT]=playerecho、[GN-CRAFT]=gamesnews、[FACTS:slug]=作者の検証用ファクト集（非公開）、[GLOSS]=glossary.md、[SKILL]=SKILL.md。


## 4. ジェム

### 4.1 未加工ジェム（Uncut Gems）と彫刻（engraving）

スキルは装備のソケットではなくスキルパネルに入る。新しいスキルは未加工ジェムを右クリックして開く彫刻画面で選ぶ [RAID-GEM]。ジェムは戦闘経験値では育たない [RAID-GEM]。

| 未加工ジェム | レベル範囲 | 彫刻できるもの | レベル上げ |
|---|---|---|---|
| Uncut Skill Gem（日本語名未確認） | 1〜20 [RAID-GEM] | そのレベルの新規スキル、または既存スキルをそのレベルへ [RAID-GEM] | より高いレベルの同種ジェムを使うとそのレベルへ一気に上がる [RAID-GEM] |
| サポートジェムの原石（Uncut Support Gem）[GLOSS] | 1〜5 [RAID-GEM][GLOSS] | そのレベル（ティア）以下のサポート [RAID-GEM] | 不可。強いものが欲しければ高い原石で彫り直す [RAID-GEM] |
| Uncut Spirit Gem（日本語名未確認） | 4〜20 [RAID-GEM] | ヘラルド・バナー・トリガー等の永続バフ系スキル [RAID-GEM] | より高いレベルの同種ジェムで上げる [RAID-GEM] |

- 彫刻したスキルは、原石のレベルがそのままスキルレベルになる（例: ティアの低いスキルでも高レベル原石で彫れば高レベルで出る）[RAID-GEM]。原石のレベル以下のティアのスキルしか彫れない [FACTS:uncut_gems_and_jewellers_sockets]。
- スキルジェムの解禁ティアは奇数レベル刻みで I / III / V / VII / IX / XI / XIII、スピリット系は IV / VIII / XIV [RAID-GEM]。
- 同じスキルジェムは1個しか装着できない [RAID-GEM]。クラス制限はなく、武器と能力値が合えばどのクラスでも彫れる [RAID-GEM]。

#### スキルジェムレベルと要求・ドロップ（抜粋）

| ジェムLv | 新規解禁ティア | 要求キャラLv | 原石が落ちるエリアLv |
|---|---|---|---|
| 1 | I | 1 | 1 |
| 3 | III | 6 | 7 |
| 4 | スピリット IV | 10 | 11 |
| 5 | V | 14 | 15 |
| 7 | VII | 22 | 23 |
| 8 | スピリット VIII | 26 | 27 |
| 9 | IX | 31 | 32 |
| 11 | XI | 41 | 42 |
| 13 | XIII | 52 | 53 |
| 14 | スピリット XIV | 58 | 59 |
| 16 | ― | 66 | 66前後（実ドロップ開始） |
| 20 | ― | 90 | 80（実ドロップ開始） |

（[RAID-GEM]＋2026-12-14再検証。Lv15–20原石のDropLevelフィールドは62だが実ドロップの重み開始点ではない。Lv20原石が混ざるのはエリアLv80から。要求キャラLvは90。）

- スピリット原石の最低ドロップはエリアLv11で確定（12は旧版記述。2026-12-14再検証）。最低レベルは4。

### 4.2 サポートジェムのティア（1〜5）と原石レベル

- サポートジェムの原石はレベル1〜5で、原石レベル＝彫刻できるサポートのティア上限 [RAID-GEM][GLOSS]。通常サポートは原石ティア1〜5で彫刻可能 [GLOSS]。
- サポート自体はレベルを持たず、ティア（I、II…のローマ数字）が彫刻時に固定される。品質もコラプトも付けられない [RAID-GEM]。
- 家系ごとに到達ティアが違い、IIやIIIで止まるものが多く、Vまで行くのは少数 [PE-CRAFT系の検索結果]。例として 呪いブースト（Heightened Curse）は原石レベル5が必要 [RAID-GEM]。
- ⚠食い違い: [FACTS:support_gems_0_3_tiered_freedom] は「サポートはティア I〜III」と書くが、[GLOSS] の原石一覧（ティア1〜5）と [RAID-GEM]（原石1〜5）は5段階。I〜III は家系ティアの一般形を指した記述とみられ、原石レベル上限としては5が正しい扱いにする。個別サポートの最大ティアはツールチップ／対訳表で確認すること。

#### サポート原石のドロップ開始エリアレベル

| 原石Lv | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 落ち始めるエリアLv | 1〜4で出典が割れる（クエストで序盤入手可） | 16 | 33 | 45 | 55 |

（[RAID-GEM]。⚠ [WIKI-UNCUT] の旧表はサポート原石が最大レベル3で止まっており、0.3以前の古いデータ。使わない。）

### 4.3 サポートの装着制限

- **同一スキル内は、同じカテゴリのサポートを2個入れられない**（1カテゴリにつき1個まで）[FACTS:support_gems_0_3_tiered_freedom][RAID-GEM]。
- 通常サポートに「キャラ全体で1個まで」の制限はない。同じサポートを別スキルに重ねて使える [FACTS:support_gems_0_3_tiered_freedom][RAID-GEM]（0.1時代の1個制限は廃止済み [FACTS:support_gems_0_3_tiered_freedom]）。
- 例外1: リネージュサポートはキャラ全体で各1個まで（4.7参照）[FACTS:lineage_supports_endgame]。
- 例外2: 自身がスピリットをリザーブするサポートは、ティアごとに1個まで [RAID-GEM]。[FACTS:support_gems_0_3_tiered_freedom] は「永続リザーブスキルに全体効果を与えるサポートはキャラ全体で1個」と表現しており、範囲の言い回しが少し違う。⚠個別サポートで確認する。
- 能力値不足で無効になるのはそのサポートジェムだけ。スキル全体は止まらない [FACTS:support_gems_0_3_tiered_freedom]。
- サポート装着総数には能力値由来の容量（Support Gem Capacity、日本語名未確認）がある。対応能力値5ポイントにつき同色サポート1個（筋力＝赤、器用さ＝緑、知性＝青）[RAID-GEM]。例: 筋力20／器用さ40／知性30なら赤4・緑8・青6個まで [RAID-GEM]。

### 4.4 サポートソケット 2→5（宝飾職人のオーブ）

彫刻直後のスキルジェムはサポートソケット2個 [FACTS:uncut_gems_and_jewellers_sockets][RAID-GEM]。通常の増設は宝飾職人のオーブ系のみ（各オーブは「その個数に設定する」方式で、現在の個数より多い場合だけ使える）だが、コラプト+1の例外がある（上限5）。装備・アセンダンシー付与スキルはキャラLvでソケット数が増える（Lv36で3、64で4、90で5）[2026-12-14再検証]。

| オーブ | 設定後ソケット | 落ち始めるエリアLv |
|---|---|---|
| 宝飾職人のオーブ (見習い)（Lesser Jeweller's Orb）[GLOSS] | 3 [GLOSS][FACTS:uncut_gems_and_jewellers_sockets] | 25 [RAID-GEM] |
| 宝飾職人のオーブ (上級)（Greater Jeweller's Orb）[GLOSS] | 4 [GLOSS][FACTS:uncut_gems_and_jewellers_sockets] | 45 [RAID-GEM] |
| 宝飾職人のオーブ (完全)（Perfect Jeweller's Orb）[GLOSS] | 5 [GLOSS][FACTS:uncut_gems_and_jewellers_sockets] | 65 [RAID-GEM] |

- 上限は5個。コラプトでも5を超えない [RAID-GEM]（コラプトで+1する経路はあるが上限5 [FACTS:uncut_gems_and_jewellers_sockets]）。
- 色ソケット／リンクの概念はない。色変え・リンク用のオーブ（PoE1のChromatic Orb／Orb of Fusing）は存在しない [FACTS:uncut_gems_and_jewellers_sockets]。

### 4.5 品質（ジェム）

- 宝石細工師のプリズム（Gemcutter's Prism）[GLOSS] 1個でスキルジェムの品質+5%、上限20% [RAID-GEM][MOBA-CUR]。品質効果はスキルごとに違う [MOBA-CUR]。
- サポートジェムには品質を付けられない [RAID-GEM]。
- コラプトで品質が増減し、上限は23%まで届く（4.6参照）[SKILL][RAID-GEM]。

### 4.6 コラプト（ヴァールオーブ）

ヴァールオーブ（Vaal Orb）[GLOSS] でスキルジェムをコラプトすると、次の4区分のいずれかになる（各25%はコミュニティ推定でGGG未公表。2026-12-14再検証）:

| 結果 | 内容 |
|---|---|
| 変化なし | コラプト状態だけ付く |
| レベル±1 | 上下どちらか |
| サポートソケット±1 | 上限5 |
| 品質±10% | 上限23% |

（区分と25%・上限は [SKILL]。Mobalytics 1.0版も「レベル増減／ソケット増減（最大5）／品質増減（最大23%）／無変化」の4区分で一致 [MOBA-CUR]。品質の増減幅「±10%」は [SKILL] のみで、[MOBA-CUR] は幅を明記していない。⚠幅は未照合。）

- コラプト後も未加工ジェムでレベル上げは可能（±1は素レベルと独立に保持される）。不可なのは品質上げと宝飾職人のオーブによるソケット追加。仕上げ順序は品質→ソケット→コラプト→レベル上げが可能 [2026-12-14再検証]。
- サポートジェムはコラプトできない [RAID-GEM]。
- Crystallised Corruption（日本語名未確認）でコラプト済みジェムをもう一度変えるか破壊する経路がある [RAID-GEM]。詳細条件は未確認。

### 4.7 リネージュサポート

- 原石からは彫刻できないドロップ専用サポート。マップや特定ボスから出る [FACTS:lineage_supports_endgame][RAID-GEM]。
- **同じリネージュサポートはキャラ全体で1個まで**（全スキル合計）[FACTS:lineage_supports_endgame][RAID-GEM]。
- 大半は要求キャラレベル65 [RAID-GEM]。
- 通貨交換所で取引可能（カテゴリ名 lineagesupportgems）[FACTS:lineage_supports_endgame]。
- 1.0で13種追加された [FACTS:lineage_supports_endgame]。対訳表収録は90件。⚠ゲーム内総数は出典で割れる（リネージュ88〜90、ローカルDB実データ89。通常サポートはDB上517種で、対訳表の486件は収録数に過ぎない可能性。2026-12-14再検証）。日本語名未確認のリネージュが多数ある [GLOSS]。
- PoE1の Awakened サポートとは別物 [FACTS:lineage_supports_endgame]。

### 4.8 リシェイプ（フード姿の男）

- 1.0追加。フード姿の男（The Hooded One）[SKILL] にゴールドを払うと、彫刻済みスキル／サポートジェムを同種・同レベルの未加工ジェムに戻せる [SKILL][FACTS:support_gems_0_3_tiered_freedom][RAID-GEM]。
- 原石から作れないジェム（リネージュ等）は対象外 [RAID-GEM]。品質は失われる [SKILL]。コラプト済みが対象外かは独立した出典が無く未確認（[SKILL] とファクト集の記述だけで、相互に参照しているだけの可能性がある）。
- 宝飾職人のオーブで増やしたサポートソケットは、リシェイプで2個に戻る。1.0.0c で、リシェイプ時にソケット数が2になる警告が出るようになった（1.0.0c パッチノート、二次サイトの転載で確認、2026-12-17）。
- スピリットジェムも対象で、Uncut Spirit Gemに戻る（品質・追加ソケットは失われる）[2026-12-14再検証: gameriv/poe2wiki。公式ノート文面は「スキル／サポート」のみのため、貴重なジェムでは画面で確認]。
- リシェイプのゴールド額（レベル依存かどうか）は未確認。使う前に画面で確認する。

### 4.9 1.0でのサポート整理（注意）

- 旧サポート約50種が削除・変換・入手不可になり、新規の通常サポート約70種が追加、約30種が改名された（47はユニーク再設計数との混同。2026-12-14再検証） [FACTS:support_gems_0_3_tiered_freedom]。古いガイドのサポート名（Bleed I〜IV、Poison I〜III、属性貫通の単体版など）は現行では使えないものが多い [FACTS:support_gems_0_3_tiered_freedom][GLOSS]。
- サポートはその場で自動アップグレードされる場合がある [FACTS:support_gems_0_3_tiered_freedom]。既存キャラの構成はログイン後に実物で確認する。


---

## 5. パッシブ

### 5.1 ポイントの総数

| 入手元 | ポイント | 出典 |
|---|---|---|
| レベルアップ（Lv2〜100、各1点） | 99 | [RAID-PT] |
| キャンペーン報酬12件（各+2） | 24 | [RAID-PT] |
| Olroth's Boon（日本語名未確認） | 通常点+0（武器セット上限+1のみ） | [2026-12-14再検証] |
| Site of the Chosen（条件付き） | +1（リーグ内でLv100キャラがMartyrとして犠牲になった後に請求可） | [2026-12-14再検証] |
| **合計（Lv100）** | **123（Site請求込み124）** | [2026-12-14再検証] |
| アセンダンシーポイント（別枠） | 8（2点×4回） | [RAID-PT][FACTS:atlas_masters_and_pinnacles_0_5] |
| 武器セットポイント上限 | 25（24+1） | [RAID-PT][SKILL] |

- ⚠食い違い: 125説はOlroth's Boonを通常点にも二重計上した集計とみられる。アイテム実文は武器セット点のみで、poe2wiki・公式プランナー表示・1.0ガイドは123（Site込み124）。**ビルド計算の上限は123（条件付き124）とし、125を使わない** [2026-12-14再検証]。
- 武器セットポイントは追加点ではなく、通常ポイント総数のうち武器セットI／IIで振り分けを変えられる上限 [SKILL]。キャンペーン報酬で24、Olroth's Boon（Expedition）で+1の計25 [SKILL][RAID-PT]。

### 5.2 キャンペーン報酬の内訳（各+2パッシブ／+2武器セット）

報酬は主に Book of Specialisation（日本語名未確認）等のアイテムで、拾って使うまで点は入らない [RAID-PT]。

| Act | 入手元 | エリア |
|---|---|---|
| 1 | ボス クロウベル（The Crowbell） | Hunting Grounds（狩場）[GLOSS] |
| 1 | サイドクエスト 失くしたリュート（The Lost Lute）[GLOSS] | Ogham Farmlands でリュート回収→クリアフェルの野営地の Una（日本語名未確認）へ |
| 2 | ボス Kabala, Constrictor Queen（日本語名未確認） | ケス（Keth）[GLOSS] |
| 2 | サイドクエスト 伝統の犠牲者（Tradition's Toll、最終書簡の配達） | デシャール（Deshar）[GLOSS]→アードゥラのキャラバンの Shambrin（日本語名未確認）へ |
| 3 | ボス マイティ・シルバーフィスト（Mighty Silverfist） | ジャングルの遺跡（Jungle Ruins）[GLOSS] |
| 3 | 血の生贄（Sacrificial Heart、正式クエスト名かは未確定 [GLOSS]）の祭壇への捧げ | アゴラット（Aggorat）[GLOSS] |
| 4 | メインクエスト 闇の霧（Dark Mists）[GLOSS]、報酬は Mist-shrouded Tome（日本語名未確認） | Journey's End（旅の終わり）[GLOSS]、報酬受取はキングスマーチの Tujen（日本語名未確認） |
| 4 | サイドクエスト 先祖の試練（Trial of the Ancestors）[GLOSS]、報酬は Tattoo of Hinekora（日本語名未確認） | ヒネコラの目／死者の殿堂、報酬は Navali（日本語名未確認） |
| 5 | サイドクエスト 親愛なるヴェロニカ（Dear Veronica）[GLOSS]、Thrax（日本語名未確認）撃破 | 大闘技場（The Grand Arena）[GLOSS] |
| 5 | サイドクエスト 喜びと痛み（Pleasure and Pain）[GLOSS]、Armando（日本語名未確認）撃破 | 快楽の巣窟（Den of Pleasure）[GLOSS] |
| 6 | ボス Oriana, the Fractured（日本語名未確認） | オリアナの夢（Oriana's Dream）[GLOSS] |
| 終盤開始時 | メインクエスト 先人の遺産（Legacy of the Precursors）[GLOSS] | 獣撃破後、ジッグラトの避難所で Doryani（日本語名未確認）から受取 |

（全行 [RAID-PT]。エリア・クエストの日本語名は [GLOSS] で確認できたもののみ併記。）

- Act別小計は Act1〜5が各4点、Act6が2点、終盤開始時2点で計24点 [RAID-PT]。
- 旧Interlude報酬はAct5・6・終盤開始時の報酬に置き換わっており、取得済みキャラが二重に貰うことはない [RAID-PT]。1.0でキャンペーンInterlude自体が削除された [FACTS:classes_released_vs_1_0_upcoming]。
- 1件逃すとパッシブ2点と武器セット2点の両方が欠ける [RAID-PT]。点が足りないときはまずこの12件の取り漏らしを疑う。

### 5.3 武器セットポイントの制限

- 武器セットごとに振り分けを変えられるのは上限25点まで [SKILL][RAID-PT]。残りは共通（デフォルト）ツリーとして両セット共通 [RAID-PT]。
- **キーストーンとジュエルソケットは武器セット専用に振れない** [SKILL]。共通点で取るしかない。
- 武器セットI／IIは瞬時に切り替わり、スピリット合計・永続バフのオンオフ・武器セット点の振り分けがセットごとに独立する [FACTS:spirit_reservation_and_weapon_sets]。
- 例外的に上限を広げるアセンダンシーノードがある。ウェポンマスター（Weapon Master）[GLOSS] は100パッシブポイントが武器セットポイントになる（通常上限25への追加かどうかは出典が割れる）[GLOSS][2026-12-14再検証]。万芸の達人（Manifold Master）[GLOSS] は武器セットを1つ追加し6点が武器セットポイントになる [GLOSS][FACTS:spirit_reservation_and_weapon_sets]。

### 5.4 アセンダンシー試練

アセンダンシーポイントは合計8点、2点ずつ4回 [RAID-PT][FACTS:atlas_masters_and_pinnacles_0_5]。得られるのは次の2試練のみで、どちらで取ってもよい（混ぜてもよい）[RAID-TRIAL]。PoE1のラビリンスは存在しない [FACTS:atlas_masters_and_pinnacles_0_5]。

| 回 | セケマの試練（Trial of the Sekhemas）[GLOSS] | カオスの試練（The Trials of Chaos）[GLOSS] |
|---|---|---|
| 1回目（+2、クラス選択） | Act2、1階層（エリアLv22）[RAID-PT] | 4ラウンド完走が目安（クエスト順序前提の表では7試練以上）⚠ |
| 2回目（+2） | 2階層、エリアLv45から [RAID-PT] | Act3クエスト「カオスの試練」で取得（単独なら7ラウンド）⚠ |
| 3回目（+2） | 3階層、エリアLv60から [RAID-PT] | 10ラウンド完走 [RAID-PT] |
| 4回目（+2） | 4階層、エリアLv75から、最終ボス Zarokh（日本語名未確認）[RAID-PT] | 10ラウンド＋奥の Trialmaster（試練の達人 [GLOSS]）撃破 [RAID-PT] |

- キャンペーン内ではAct2のセケマ1階層とAct3のカオスで計4点まで [RAID-PT]。残り4点はエリアLv60／75級の鍵が要る [RAID-PT]。
- カオスの試練は単独では4/7/10ラウンドで各セットが目安だが、Act2セケマ＋Act3カオスのクエスト完走で4点が先に揃う。鍵のエリアレベル閾値は出典が割れるため、鍵の表示で確認する [2026-12-14再検証]。
- **先祖の試練（Trial of the Ancestors、Act4）は1.0でもアセンダンシー試練として未実装で、アセンダンシーポイントは得られない** [SKILL][FACTS:atlas_masters_and_pinnacles_0_5]。ただしAct4のサイドクエストとしては存在し、パッシブ／武器セット各+2の報酬がある（5.2参照）[RAID-PT]。「未実装＝存在しない」ではないので混同しない。
- アセンダンシークラスの変更は、到達済みの最高段階の試練を再完走し、アセンダンシーポイント未振りの状態で祭壇を使う [RAID-PT]。

### 5.5 振り直し（リスペック）のゴールド費用

- 振り直しは後悔のオーブではなくゴールド払い。フード姿の男に1点ごとに払う [FACTS:gold_economy_respec_gamble_async_trade][RAID-RESPEC]。後悔のオーブはドロップしない [FACTS:gold_economy_respec_gamble_async_trade]。
- 1点あたりの額はキャラレベルで決まるとされる（振った点数では変わらない。⚠深さ/回数で上がるとする旧記述も残る）[EXILEDB-RESPEC][2026-12-14再検証]。

| キャラLv | 1点あたりゴールド |
|---|---|
| 1 | 15 |
| 10 | 98 |
| 20 | 273 |
| 30 | 470 |
| 40 | 736 |
| 50 | 1,089 |
| 60 | 1,550 |
| 70 | 2,145 |
| 80 | 2,904 |
| 90 | 5,081 |
| 95 | 7,383 |
| 100 | 10,129 |

（全行 [RAID-RESPEC][EXILEDB-RESPEC] で一致。Lv80以降の伸びが急で、Lv80→100で約3.5倍 [RAID-RESPEC]。倍率は上表からの計算。）

- アセンダンシーポイントの振り直しは通常点の5倍 [EXILEDB-RESPEC]。能力値ノードの選び直し（筋力／器用さ／知性の切替）は通常点の半額 [RAID-RESPEC]。
- 全振り直しの目安: Lv90上限113点（Site込み114）、Lv100は123点で約1,246,000ゴールド／124点で約1,256,000ゴールド（総数123前提で再計算。2026-12-14再検証）。
- Atlasパッシブ点は振り直し不可（0.5.0以降、1.0でも同様。全点取得可能のため。複数選択ノードのみ無料切替）[2026-12-14再検証]。5,000ゴールド説は旧仕様。
- ゴールドは同一リーグの全キャラ共有で取引不可 [RAID-RESPEC][FACTS:gold_economy_respec_gamble_async_trade]。


---

## 6. クラフト／通貨

### 6.1 基本の流れ（変成→増強→王者→高貴）

モッド上限はマジックが2個（プレフィックス1＋サフィックス1）、レアが6個（各3）[GN-CRAFT]。基本クラフトは「白から青、青から黄へ一段ずつ育てる」前進型で、既存モッドを消してやり直す手段は基本的にない（6.8参照）[FACTS:crafting_no_scour_no_alteration_no_bench]。

| 段階 | 通貨 | 対象→結果 | 既存モッド |
|---|---|---|---|
| 1 | 変成のオーブ（Orb of Transmutation）[GLOSS] | ノーマル→モッド1個のマジック [GLOSS] | ― |
| 2 | 増強のオーブ（Orb of Augmentation）[GLOSS] | マジックにモッド1個追加（計2個まで）[GLOSS] | 保持 |
| 3 | 王者のオーブ（Regal Orb）[GLOSS] ※「貴族」ではない [SKILL] | マジック→レア、モッド1個追加 [GLOSS] | 保持 [GLOSS] |
| 4 | 高貴なオーブ（Exalted Orb）[GLOSS] | レアにモッド1個追加（最大6個まで）[GLOSS] | 保持 |

- 流れの要約は「変成→増強→王者」[SKILL]。良いマジック（欲しいモッド2個）を王者でレア化し、高貴で埋めていくのが基本形。
- カオスオーブ（Chaos Orb）[GLOSS] はレアからランダムなモッド1個を除去し、ランダムな新モッド1個を追加する [GLOSS]。消去のオーブ（Orb of Annulment）[GLOSS] はモッド1個をランダム除去する [GLOSS]。どちらも「狙って消す」ことはできず、お告げ（6.7）で側だけは絞れる。

#### 上級／完全版（モッドレベル下限）

変成・増強・王者・高貴・カオスには通常／上級（Greater）／完全（Perfect）の3段階があり、上位版は追加モッドの最低レベル（下限）が上がる [GLOSS][FACTS:crafting_tiered_basic_orbs_floors]。

| 通貨 | 通常 | 上級の下限 | 完全の下限 |
|---|---|---|---|
| 変成／増強 | 下限なし（1） | 44 | 70 |
| 王者／高貴／カオス | 下限なし（1） | 35 | 50 |

（下限値は [FACTS:crafting_tiered_basic_orbs_floors]。日本語名は 変成のオーブ (上級)/(完全)、増強のオーブ (上級)/(完全)、王者のオーブ (上級)/(完全)、高貴なオーブ (上級)/(完全)、カオスオーブ (上級)/(完全) [GLOSS]。）

- 下限は低レベル帯のモッドを候補から外すが、ソフトフロア（安全弁）があり、系統全体が下限未満なら最高ティアが残るため系統自体は消えない [2026-12-14再検証: poe2wiki Minimum Modifier Level]。
- モッドのティア表示は Tier 1 が最強（0.2.1で逆転済み）[FACTS:crafting_tier_numbering_t1_is_best]。内部データのID番号（Strength1等）は弱い順なので、表示ティアと混同しない [FACTS:crafting_tier_numbering_t1_is_best]。

### 6.2 錬金術・神のオーブ

- 錬金術のオーブ（Orb of Alchemy）[GLOSS]: ノーマルまたはマジックを、モッド4個のレアにする。既存モッドは維持されない [GLOSS][FACTS:alchemy_orb_magic_reroll_0_5]。マジックに使えるのは0.5以降 [FACTS:alchemy_orb_magic_reroll_0_5]。育てたマジックを潰すので、変成→増強で良い2モッドが付いた物には使わない。
- 神のオーブ（Divine Orb）[GLOSS]: アイテム上の暗黙＋明示モッドの数値を範囲内で振り直す（フラクチャード除く）[2026-12-14再検証]。モッドの種類・ティアは変わらない。暗黙モッドだけに制限するには祝福のお告げ（Omen of the Blessed）[GLOSS] を併用する [GLOSS]。
- 聖別のお告げ（Omen of Sanctification）[GLOSS] 併用の神のオーブは聖別になり、各モッド数値が78%〜122%のランダム倍率で振り直され、以降の通貨クラフトがロックされる [FACTS:crafting_sanctification_and_corruption_finishers]。仕上げ専用。

### 6.3 エッセンス

段階は レッサー → 通常 → グレーター → パーフェクト [SKILL]。コラプト系は各系統の5段目ではなく、別系統のエッセンス（下の表）。通常系は19系統 [FACTS:crafting_essences_vs_perfect_corrupted_essences][MOBA-ESS]。PoE1式（白やレアを全面リロール）ではない [FACTS:crafting_essences_vs_perfect_corrupted_essences]。

| 段階 | 対象 | 効果 |
|---|---|---|
| レッサー／通常／グレーター | マジック | レア化し、保証モッド1個を追加。既存マジックモッドは保持 [FACTS:crafting_essences_vs_perfect_corrupted_essences][GLOSS] |
| パーフェクト | レア | ランダムなモッド1個を除去し、保証モッド1個を追加 [FACTS:crafting_essences_vs_perfect_corrupted_essences][GLOSS] |
| コラプト（Horror／Hysteria／Insanity／Delirium／the Breach／the Abyss、日本語名は個別未確認） | レア | パーフェクトと同じ除去＋追加で、専用モッドプール [FACTS:crafting_essences_vs_perfect_corrupted_essences] |

- 王者の代わりに使うのがレッサー〜グレーターの位置づけ（狙った1モッドを確定で付けてレア化）[FACTS:crafting_essences_vs_perfect_corrupted_essences]。段階が上がるほど保証モッドの数値帯が上がる [MOBA-ESS]。
- パーフェクト／コラプトの除去側は、左側／右側の結晶化のお告げ [GLOSS] でプレフィックス／サフィックスに絞れる [FACTS:crafting_essences_vs_perfect_corrupted_essences]。
- エッセンスモッドはアイテムに1個まで（0.5以降、クラフトモッド枠を共有）[MOBA-ESS]。
- エッセンス3個合成（Forgemaster's Bench）: 3レッサー→通常1個、3通常→グレーター1個までが昇格。3グレーター→ランダムなグレーター1個、3パーフェクト→ランダムなパーフェクト1個（同段階ランダム）[2026-12-14再検証: poe2wiki]。
- 日本語名の段階対応は Lesser＝レッサー、無印＝通常、Greater＝グレーター、Perfect＝パーフェクトだが例外がある（例: 氷のエッセンス通常品は「氷晶のエッセンス」）ため機械生成しない [GLOSS][SKILL]。

### 6.4 ルーン／ソウルコア（オーグメント）

装備側のソケットはスキル用ではなく、ルーンやソウルコアを入れるオーグメントソケット [GLOSS][GN-CRAFT]。

- 熟練工のオーブ（Artificer's Orb）[GLOSS] でソケットを1個追加する [GLOSS]。上限は胴鎧と両手武器が2個、その他の武器・防具が1個 [WIKI-CRAFT][PE-CRAFT]。矢筒と装身具には通常追加できない [PE-CRAFT]。
- ルーン段階は レッサー／通常／グレーター／パーフェクト [GLOSS]。効果は装備部位で変わる（例: 鉄のルーンは攻撃武器で物理ダメージ増加、呪文武器でスペルダメージ増加、防具でローカル防御値増加）[GLOSS]。個別数値は対訳表・ツールチップで確認する。
- ソウルコアはルーンより強力で専用モッドを持つ上位オーグメント。主にカオスの試練の報酬 [GLOSS][PE-CRAFT]。例: アズカパのソウルコアはマーシャルウェポンでスピリット+15 [GLOSS]。
- 装着した通常オーグメントは取り出せないが、新しいオーグメントを上書き装着して置き換えられる（旧品は消える）[FACTS:crafting_augment_sockets_overwrite_and_bonded][PE-CRAFT]。「一度入れたら永久に変えられない」は旧仕様 [FACTS:crafting_augment_sockets_overwrite_and_bonded]。
- 例外: Socket-Bound（日本語名未確認）のオーグメント（Atziri's Soul Cores、Aldur's Legacy Runes、Astrid's Creativity、いずれも日本語名未確認）は除去も置換もできない [FACTS:crafting_augment_sockets_overwrite_and_bonded]。入れる前にツールチップの制限表示を確認する。
- 抽出のオーブ（Orb of Extraction）[GLOSS] はアイテムを破壊してソケット済みオーグメントを取り戻す [GLOSS]。⚠Socket-Bound品に使えるかは未確認。

### 6.5 品質通貨（装備）

通常の品質上限は20% [GN-CRAFT]。1.0でアイテム自体に載る品質のハードキャップは50%に上がったが、通常通貨で届くのは20%までで、それ以上はヴァール系インフューザー等の特殊手段 [FACTS:quality_multiplicative_more][GN-CRAFT]。⚠旧Wikiは「最大品質は30%を超えない」と書くが1.0前の記述 [WIKI-CRAFT系]。50%を採用する。

| 通貨 | 対象 | 品質1%あたりの効果 |
|---|---|---|
| 鍛冶屋の砥石（Blacksmith's Whetstone）[GLOSS] | マーシャルウェポン [GLOSS] | ローカル物理ダメージ1% more（元素部分には乗らない）[SKILL][FACTS:quality_multiplicative_more] |
| 鎧鍛冶の端材（Armourer's Scrap）[GLOSS] | 防具 [GLOSS] | ローカル防御値（アーマー／回避／ES／ルーンワード）1% more [FACTS:quality_multiplicative_more] |
| 秘術師の彫刻針（Arcanist's Etcher）[GLOSS] | ワンド／スタッフ／セプター [GLOSS] | 固有スキルの品質が上がる [SKILL]。セプターも固有スキル品質（スピリット倍化は0.2.0で修正済みの旧バグ）[2026-12-14再検証] |
| ガラス吹きの飾り玉（Glassblower's Bauble）[GLOSS] | フラスコ [GLOSS] | 回復量1% more [WIKI-CRAFT系の検索結果] |
| 宝石細工師のプリズム（Gemcutter's Prism）[GLOSS] | スキルジェム [GLOSS] | 1個で品質+5%、上限20%（4.5参照）[RAID-GEM] |

- 品質はローカル値への more 倍率で、ローカルの % increased と加算ではない。品質20%の格闘武器は物理部分が1.20倍 [FACTS:quality_multiplicative_more]（1.20は20%からの計算）。
- カタリスト（Catalyst、日本語名は個別未確認 [GLOSS]）は指輪・アミュレットの品質用で、対応タグのモッド数値を伸ばす [WIKI-CRAFT系の検索結果]。詳細は未確認。
- 品質通貨1個あたりの上昇量はアイテムレベルで変わる [WIKI-CRAFT系の検索結果]。⚠具体的な上昇表は未確認。ジェム用プリズムだけ+5%固定 [RAID-GEM]。

### 6.6 サルベージと3個合成

- Salvage Bench（日本語名未確認）: Act1クエスト「鍛冶場探し」（Finding the Forge）[GLOSS] で解放。品質付き装備を分解して品質通貨に戻し、ソケット付き装備からは熟練工のシャードが出る [PE-CRAFT][WIKI-CRAFT]。
  - 換算は品質5%につき品質通貨1個が目安で、端数で追加抽選、ソケット1個につき熟練工のシャード1個 [PE-CRAFT]。熟練工のシャード10個で熟練工のオーブ1個 [GLOSS]。
  - 戻る通貨は部位対応（マーシャルウェポン→鍛冶屋の砥石、ワンド／スタッフ／セプター→秘術師の彫刻針、防具→鎧鍛冶の端材、フラスコ／チャーム→ガラス吹きの飾り玉）[PE-CRAFT]。
  - ⚠フラスコ／チャームがサルベージ可能かは出典が食い違う。品質付きフラスコは可能に寄る証拠があり、チャームは未確定。ジェムと装身具は不可で一致。装着済みオーグメントは戻らない [2026-12-14再検証]。
- Forgemaster's Bench（日本語名未確認、1.0で Reforging Bench から改名 [FACTS:crafting_no_scour_no_alteration_no_bench]）: 同じベース・同じレアリティのアイテム3個を1個に合成する [PE-CRAFT][GN-CRAFT]。結果のアイテムレベルは最も低い入力に合う [PE-CRAFT]。Act3で解放 [GN-CRAFT]。
  - これはPoE1のクラフトベンチ（メタモッド付与）ではない。3個合成専用の設備 [FACTS:crafting_no_scour_no_alteration_no_bench]。

### 6.7 お告げ（Omens）の基本

インベントリで有効化すると、次に使う対応通貨の挙動を変える消耗品 [GLOSS]。左側（Sinistral）＝プレフィックス、右側（Dextral）＝サフィックス [GLOSS][FACTS:crafting_omens_sinistral_dextral_whittling_catalysing]。

- 高貴・消去・カオス・エッセンス除去などに側指定版がある。例: 左側の高貴なお告げは次の高貴なオーブがプレフィックスだけを追加する [GLOSS]。⚠王者の側指定お告げ（Sinistral/Dextral Coronation）は0.3.0で入手不可（既存品のみ）[2026-12-14再検証]。
- 偉大なる高貴なお告げは追加が2モッドになる。⚠偉大なる消去のお告げは0.3.0で入手不可（既存品のみ）[2026-12-14再検証]。
- 削減のお告げ（Omen of Whittling）[GLOSS] は次のカオスオーブが最も要求レベルの低いモッドを除去する [FACTS:crafting_omens_sinistral_dextral_whittling_catalysing]。表示ティア番号ではなく要求レベルで判定する [FACTS:crafting_omens_sinistral_dextral_whittling_catalysing]。
- 穢れのお告げ（Omen of Corruption）[GLOSS] は次のヴァールオーブが必ず変化を起こす（無変化を消す）[GLOSS][FACTS:crafting_sanctification_and_corruption_finishers]。
- ⚠均質化のお告げ（Omen of Homogenising Exaltation／Coronation）は対訳表に収録がある [GLOSS] が、0.4でドロッププールから削除済み [FACTS:crafting_homogenising_and_recombinators_removed]。現行リーグのクラフト計画に入れない。Recombinator（日本語名未確認）も0.5で廃止 [FACTS:crafting_homogenising_and_recombinators_removed]。

### 6.8 存在しないもの（PoE1との違い）

次はPoE2に存在しない。古いガイドやPoE1の知識で提案しない [FACTS:crafting_no_scour_no_alteration_no_bench]。

| ないもの | 代わり |
|---|---|
| Orb of Scouring（白に戻す） | なし。マジックの作り直しは新しいベースで変成から。レアのモッド除去は消去／カオス／パーフェクトエッセンス等のランダム除去のみ |
| Orb of Alteration（マジックのリロール） | なし。変成→増強の2モッドが外れたらベースごと替える |
| クラフトベンチのメタモッド（接頭辞／接尾辞変更不可 等） | お告げによる側指定（6.7） |
| Eternal Imprint（複製保存） | なし |
| 色変え／リンク用オーブ | ソケットはジェム側（4.4）、装備側はオーグメントソケット（6.4） |
| Orb of Regret（日本語名未確認） | ゴールド払いの振り直し（5.5） |

（存在しないことの出典は [FACTS:crafting_no_scour_no_alteration_no_bench]、代わりの各手段は本節の各項。）

### 6.9 未確認・要再確認リスト

- リシェイプのゴールド額とスピリットジェム対象可否（4.8）。
- ジェムコラプトの品質増減幅「±10%」の裏取り（4.6）。
- サポート全体制限の範囲（スピリットリザーブ系サポートの言い回しの差、4.3）。
- パッシブ単独1点の入手元と、Atlas振り直しの可否・費用（5.1、5.5）。
- カオスの試練3回目の条件表記（10試練と部屋数段階の対応、5.4）。
- エッセンス3個合成の1.0可否、フラスコ／チャームのサルベージ可否、品質通貨の上昇量表（6.3、6.5、6.6）。
- Book of Specialisation、Salvage Bench、Forgemaster's Bench、Olroth's Boon、Uncut Skill／Spirit Gem 等の日本語名。
