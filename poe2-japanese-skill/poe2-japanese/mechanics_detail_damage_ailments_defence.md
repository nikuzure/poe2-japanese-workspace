# ダメージ・状態異常・防御の詳細

- mechanics.md の詳細ファイル（2026-12-14時点、PoE2 1.0.0）。本体 §1〜3 の全文（表・例・出典URL含む）。
- 日本語名は確認済みのみ。未確認は英語名＋未確認。数値の出典タグは mechanics.md 冒頭の出典タグ表を見る。
- mechanics.md 本体の要約と食い違ったら、新しい検証結果を優先し、両方を直すこと。


## 1. ダメージ計算の順番

### 1.1 全体パイプライン（ヒット1発）

| 順 | 段階 | 内容 |
|---|---|---|
| 0 | 命中判定 | アタックは命中 vs 回避で判定（§1.6）。回避されたヒットはダメージも状態異常も発生しない [W:Evasion] |
| 1 | 基礎＋フラット追加 | アタックは（武器基礎＋フラット追加）×Attack Damage %。スペルはジェム記載値＋フラット追加×Effectiveness of Added Damage（スペル基礎自体の有効度は100%で、有効度はフラット追加分にだけ掛かる）[2026-12-14再検証] [W:Mobalytics順序ガイド] |
| 2 | 変換（Conversion）＋追加（Gain as Extra） | 2段階変換（§1.3）と「〜として追加」（§1.4）はこの段階で処理される [F:damage_conversion_two_step][F:gain_as_extra_scaling][W:Mobalytics順序ガイド] |
| 3 | increased / reduced | 該当する全 increased・reduced を**合算して1つの倍率**として適用（§1.2）[W:Receiving damage] |
| 4 | more / less | 各 more・less を**個別に乗算**（§1.2）[W:Receiving damage] |
| 5 | クリティカル | クリティカル時はクリティカルダメージボーナス分の倍率が乗る（§1.5）[F:base_crit_damage_bonus_100] |
| 6 | 軽減（Mitigation） | アーマー（物理）／耐性（元素・混沌）。貫通はここで効く（§3.4）[F:armour_formula_and_before_resistances][F:resistances_penetration_leech_ailments_crit_1_0] |
| 7 | 被ダメージ修正（Damage Taken） | フラット → increased/reduced 合算 → more/less 個別乗算の順。Deflection はこの直後に適用 [W:Mobalytics順序ガイド] |

```
ヒットダメージ（軽減前） = アタック:(基礎 + フラット追加) × 有効度 ／ スペル:ジェム記載値 + フラット追加 × 有効度
    → 変換・追加でタイプ別に振り分け
    → × (1 + Σincreased − Σreduced)      … タイプごとに該当分だけ
    → × Π(1 + more) × Π(1 − less)
    → × クリティカル倍率（クリティカル時のみ）
最終被ダメージ = (軽減後ダメージ + フラット被ダメ) × (1 + Σ被ダメincreased − Σ被ダメreduced) × Π被ダメmore/less
```

注意:

- 変換後のダメージに乗るのは**変換先タイプ**の修正だけ。全体の「物理ダメージ increased」は変換後の元素ダメージには乗らない（武器ローカルの物理 increased は変換前の武器基礎を上げるので間接的に効く）[F:damage_conversion_two_step]
- シートDPS（ツールチップ）は敵の耐性・アーマー・感電・曝露等を含まないとされる。敵側の軽減と被ダメ修正は別途掛ける [W:conquestcappedダメージ]（⚠この一式の出典はconquestcappedのみ。2026-12-14再検証で単一出典と判明）
- 継続ダメージ（DoT）は変換できない [F:damage_conversion_two_step]

### 1.2 increased vs more/less vs final

| 種別 | 計算 | 例 |
|---|---|---|
| increased / reduced | 同じ値に対するものは全て**加算**してから1回適用。種類が違っても（投射物 increased と雷 increased）互いに乗算にはならない [W:Receiving damage][W:Mobalytics順序ガイド] | +20% と +30% increased → ×1.50（×1.2×1.3=×1.56 ではない） |
| more / less | 1つごとに**独立乗算**。ただし同一ソースの「1ステージごとに10% more」型はソース内で加算されてから乗算される [W:Receiving damage] | +20% increased と +30% more → ×1.2×1.3=×1.56 |
| final | ローカルゲームデータ／PoB表記の「+X% final」は、手計算では more/less 相当の独立乗算として扱ってきた（例: パーフォレイトのドリル出血効果+400% final＝5倍、効果範囲集中の範囲ダメージ+30% final）[S][D]。公式ツールチップ文言としての「final」の定義は未確認 | +400% final → ×5 |

- increased の逓減: 既に +200% increased がある状態で +30% increased を足すと実質 +10%（×3.0→×3.3）。+30% more は常に実質 +30% [W:raiddexダメージ]
- 被ダメージ側も同じ規則: 感電の「受けるダメージ20% increased」[F:shock_chill_freeze_electrocute_thresholds] や完全アーマー破壊の「受ける物理ダメージ25% increased」[F:poison_impale_armour_break_freeze_pin_1_0] は increased 同士で合算される。Withered の「受ける継続ダメージ5% increased/スタック（最大10）」も感電等と加算 [F:withered_1_0_dot_only_and_withering_disintegration]
- ローカル修正 vs グローバル修正: 武器自体の「物理ダメージ increased」は武器基礎値を直接上げ、パッシブの同名は全体の increased 合算に入る [W:raiddexダメージ]。武器品質は格闘武器で品質1%ごとに物理ダメージ1% **more**（乗算）で、ローカル increased とも乗算になる [F:quality_multiplicative_more][S]

### 1.3 変換（Conversion）の2段階

1. **第1段階: スキル固有の変換**（スキルジェム記載の変換）が先に適用される [F:damage_conversion_two_step]
2. **第2段階: それ以外の全変換**（装備・パッシブ・Avatar of Fire 等）が、残った未変換分に対して**同時に**適用される [F:damage_conversion_two_step]
3. ダメージは**2回変換できない**（PoE1 の物理→雷→冷気→火→混沌の連鎖は無い）[F:damage_conversion_two_step]
4. 各段階で変換率合計が100%を超えたら100%に正規化（比例縮小）される [W:Mobalytics順序ガイド]
5. 変換後ダメージは変換先タイプの修正でのみスケールする（§1.1）[F:damage_conversion_two_step]
6. Avatar of Fire は全ダメージの75%を火に変換し、非火ダメージを与えられなくなる [F:keystone_avatar_of_fire]

### 1.4 追加（Gain as Extra、「〜として追加」）

- 「物理ダメージのX%を雷ダメージとして追加」は、元の物理を残したまま雷分を上乗せする。計算は increased/more の**前**に行われる [F:gain_as_extra_scaling]
- 追加分は**追加先タイプ**の修正でのみスケールし、元タイプの全体 increased ではスケールしない（元＝追加先の場合を除く）[F:gain_as_extra_scaling]
- 追加分は通常その後変換されないが、スキル固有の追加（第1段階）は第2段階の変換を受ける場合がある [2026-12-14再検証: Mobalytics変換ガイド]

```
追加ダメージ(X) = その段階時点の元タイプ量（スキル変換後を含む） × 追加率 × (1 + increased(X)) × more(X)
```
[F:gain_as_extra_scaling]

例: ブルータリティ I「全ダメージの25%を物理として追加、元素ダメージ50% less」は、出血の元になる物理ヒットが太るため出血ビルドで強い [S][D]。

### 1.5 クリティカル

- 基礎クリティカルダメージボーナス: プレイヤー **+100%**（クリティカル時ダメージ200%）、モンスター +60%、プレイヤーのミニオンも +100%（旧記述の+30%/+70%は古い。2026-12-14再検証: Mobalytics/poe2wiki現行） [F:base_crit_damage_bonus_100]。PoE1 の基礎+50%（150%）ではない。
- 「クリティカルダメージボーナス increased」は基礎ボーナス自体を乗算で伸ばす。フラットの「+X% to Critical Damage Bonus」は基礎に加算される [F:base_crit_damage_bonus_100]

```
クリティカル倍率 = 1 + (基礎ボーナス1.00 + フラット加算) × (1 + increased合計)
実効クリティカル率 = 基礎率 × (1 + increased合計) × Πmore/less + フラット加算（フラットは最後に加算。more/less修正がある場合は別途乗算）
```

- フラット加算の例: クリティカルウィークネス（Critical Weakness、poe2db.tw/jp、2026-12-17確認）は1スタックごとに**合計クリティカル率に+1%**（increased で増えない）、最大10スタック・持続8秒 [F:critical_weakness_1_0_flat_total_crit]
- 武器ローカルの「クリティカル率 increased」接尾辞は武器基礎率を上げる（例: 基礎5%の武器が T1 57–66% で最大8.3%）[F:local_weapon_crit_1_0_percent_increased]
- **出血・毒・発火の強度と可燃性は軽減前の最終ヒット（クリティカル込み）で決まる。感電の付与確率と冷却の強度は軽減後のダメージ基準。** クリティカルでヒットが大きくなればどちらも間接的に上がる。ただしクリティカル自体は状態異常を自動付与しない（PoE1 の「クリティカルで発火確定」や継続ダメージ倍率を持ち込まない）[S][W:poe2wiki Ignite]
- 回避判定の再判定: 回避チェックをすり抜けて命中したクリティカルヒットは、もう一度回避判定を受け、回避されると通常ヒットに格下げされる [W:Evasion]（回避側の話。§3.2）

### 1.6 命中（Accuracy）と距離ペナルティ、敵の回避

- 命中はアタック専用。プレイヤーのスペルは敵の回避の影響を受けない。敵の非範囲スペル（投射物等）はプレイヤーの回避で避けられる場合がある [2026-12-14再検証]
- 基礎命中: レベルごとに +6、器用さ1ごとに +6 [F:attribute_inherent_bonuses]
- 命中率の式（攻撃側命中 vs 防御側回避）[W:Evasion][W:Accuracy]:

```
命中率(%) = 命中 × 1.25 × 100 ÷ (命中 + 回避 × 0.3)   … 下限5%、上限100%
```

- 式の帰結として、回避が命中のおおよそ83%を超えるまでは命中率が100%に張り付く（少しの回避は無効）[W:conquestcapped防御]（算術的帰結。推定ではなく式からの導出）
- **距離ペナルティ**: プレイヤーのアタックは距離2m（20ユニット）までは無ペナルティ、そこから線形に増えて9m（90ユニット）以上で命中力が90% less になる。主に投射物スキルに効く [F:accuracy_distance_penalty][W:Evasion]

```
ペナルティ(d) = 0 (d<=20) / min(0.90, 0.90 × (d − 20) ÷ 70) (d>20)   … d はユニット
```
[F:accuracy_distance_penalty]

- 敵には距離ペナルティが無い（一部効果で付与される場合を除く）[W:Evasion]
- 敵モンスターの回避値そのものの代表値は未確認（レベル・種類依存とみられる）。手計算では「命中率が上限100%に届いているか」をシート表示で確認するのが現実的。
- 盲目（Blind）は対象の回避と命中を20%下げる [W:Accuracy]

出典URL（§1）: https://mobalytics.gg/poe-2/guides/damage-defence-calc-order / https://www.poe2wiki.net/wiki/Evasion / https://raiddex.com/en/path-of-exile-2/guides/damage-scaling / https://conquestcapped.com/guides/path-of-exile-2/damage-scaling/

---

## 2. 状態異常（Ailments）と関連デバフ

### 2.0 共通ルール

- 状態異常は7種: 出血・発火・毒（ダメージ型）、感電・冷却（弱体型）、凍結・麻痺（蓄積型）[W:poe2wiki Ailment]
- ダメージ型の強度は、付与したヒットの**軽減前・被ダメ修正前**の該当タイプダメージで決まる。付与後にヒット側の修正を変えても既存の状態異常は変わらない [W:poe2wiki Ailment]
- 発火（可燃性）・感電・冷却は対象の**元素系状態異常閾値（Elemental Ailment Threshold）**との比で決まる（感電確率・冷却強度は軽減後ダメージ基準）。凍結・麻痺の蓄積は専用の凍結/麻痺閾値基準で、元素状態異常閾値ではない。プレイヤーの基礎閾値は最大ライフの50% [F:shock_chill_freeze_electrocute_thresholds]
- 凍結・麻痺・ヘビースタン・足止め（Pin）の蓄積は、凍結/麻痺/スタン閾値という別閾値に対して溜まる（Poiseと呼ぶ資料もある。日本語名未確認） [W:conquestcapped状態異常]
- 出血・発火・感電は重ならず**最も強い1つだけ**が効果を持つ（他は持続時間だけ独立に進む）。毒は上限スタックまで、可燃性は積み上がる例外。冷却の最強のみは推定[W:poe2wiki Ailment]
- 発火・感電の強度（Magnitude）修正は付与確率に影響しない（ただし可燃性強度はそのまま発火確率になる）。持続時間修正は毎秒ダメージに影響しない（総ダメージは増える）。「ダメージが速く進む」修正は総量を短時間に圧縮し毎秒ダメージを上げる [W:Mobalytics発火][W:conquestcapped状態異常]
- 1.0.0 で汎用の「出血/毒/アーマー破壊/串刺し等の付与確率」はパッシブツリー・ジュエル・旧サポート（Bleed I〜IV、Poison I〜III 等）から削除された。付与手段はスキル固有のものが中心 [F:poison_impale_armour_break_freeze_pin_1_0]

### 2.1 一覧表（基礎値）

| 状態異常 | 元タイプ | 基礎強度 | 基礎持続 | 重なり |
|---|---|---|---|---|
| 出血 Bleeding | 物理 | 物理ヒットの30%/秒 [F:poison_impale_armour_break_freeze_pin_1_0] | モンスター8秒／プレイヤー・ミニオン5秒 [F:poison_impale_armour_break_freeze_pin_1_0] | 最強の1つのみ [W:Mobalytics出血] |
| 毒 Poison | 物理＋混沌 | 合算ヒットの20%/秒を混沌DoT [F:resistances_penetration_leech_ailments_crit_1_0] | 4秒 [F:poison_impale_armour_break_freeze_pin_1_0] | 既定上限1スタック [W:poe2wiki Poison] |
| 発火 Ignite | 火 | 火ヒットの20%/秒 [F:ignite_flammability_system] | 5秒 [F:ignite_flammability_system] | 最強の1つのみ [W:Mobalytics発火] |
| 感電 Shock | 雷 | 受けるダメージ20% increased [F:shock_chill_freeze_electrocute_thresholds] | モンスター8秒／プレイヤー4秒 [F:shock_chill_freeze_electrocute_thresholds] | 最強の1つのみ [W:conquestcapped状態異常] |
| 冷却 Chill | 冷気 | 行動速度30〜50%低下 [F:shock_chill_freeze_electrocute_thresholds] | 非プレイヤー8秒／プレイヤー2秒 [W:poe2wiki Chill] | 最強の1つのみ（推定: 共通ルールから） |
| 凍結 Freeze | 冷気 | 行動不能（蓄積型）[W:poe2wiki Ailment] | 敵4秒／プレイヤー2秒 [W:raiddex状態異常] | 蓄積バー方式 |
| 麻痺 Electrocute | 雷（明記スキル限定）[F:shock_chill_freeze_electrocute_thresholds] | 行動不能（蓄積型） | 敵5秒／プレイヤー2秒 [2026-12-14再検証][W:conquestcapped状態異常 2026-12-13版でも同値] | 蓄積バー方式 |

### 2.2 出血（Bleeding）

- 基礎: 軽減前の物理ヒットの **30%/秒**（1800%/分）、持続 **8秒**（対モンスター）／5秒（対プレイヤー・ミニオン）[F:poison_impale_armour_break_freeze_pin_1_0][S][D]。旧値15%/秒・5秒（対モンスター）から1.0.0で強化された [W:vaalcore]
- 付与には明示的な出血付与確率が要る（物理ヒットだけでは付かない）[W:poe2wiki Bleeding]
- 重ならない。付与された出血は各々持続時間を持ち、最も強い1つだけがダメージを与える [W:Mobalytics出血]
- **移動・悪化で+100%**: モンスターは移動中、出血ダメージが100%追加（2倍）。悪化（Aggravated）した出血は静止中でも移動中扱いで2倍。移動中かつ悪化でも重ならず2倍のまま（4倍にならない）[S][W:Mobalytics出血]
- 悪化は出血インスタンスごとに付く。悪化後に付与された新しい出血は別途悪化させる必要がある [W:poe2wiki Bleeding]
- プレイヤーが受ける出血は移動で増えない [W:Mobalytics出血]
- 出血ダメージはエナジーシールドを素通りしてライフに直接入る（§3.5）[F:energy_shield_chaos_2x_and_bleed_poison_bypass]。アーマーでは軽減されない（継続ダメージにアーマーは効かない）[S]
- ライフにダメージが入らないヒットでは出血が付かないという旧版記述があるが、現行キーワード文にその制限はない（1.0では未確認。2026-12-14再検証）
- 手計算式 [S][D]:

```
出血DPS = 物理ヒット平均（軽減前・クリティカル込み） × 0.30
          × スキル固有の出血効果倍率 × (1 + 出血威力increased合計)
          × (1 + 出血速度increased合計) × (移動中 or 悪化なら2)
```

  例: パーフォレイトのドリルは出血効果+400% final（5倍）・付与率100% [D]。重出血 I（Deep Cuts I）はヒット-25% final・出血効果+75% final で、損益分岐は出血DPSがヒットDPSの80%を超えるかどうか [S][D]（ヒット-25%が出血の元の物理ヒットにも効く前提: 0.75×1.75＝1.3125倍。効かない場合の損益分岐は約33%）

### 2.3 毒（Poison）

- 基礎: 軽減前の物理＋混沌ヒット合算の **20%/秒** を混沌継続ダメージとして与える [F:resistances_penetration_leech_ailments_crit_1_0][W:poe2wiki Poison]
- 持続 **4秒**（旧2秒から1.0.0で延長）[F:poison_impale_armour_break_freeze_pin_1_0]。poe2wiki には旧値2秒の記述が残っている箇所があるので注意（食い違い。facts と Mobalytics は4秒）
- 重なり: 既定の上限は**1スタック**。上限は修正で増やせる。各インスタンスは独立した持続時間を持ち、上限数までの最強分だけがダメージを与える [W:poe2wiki Poison][W:Mobalytics毒]
- 壊死毒（Necrotic Poison）は通常の毒の上限を無視して無制限に重なり、通常の毒とも併存するが拡散しない。ガス雲（Gas Cloud、未確認）は対象ごとに Necrotic Poison を1つだけ付与する [F:poison_impale_armour_break_freeze_pin_1_0][F:necrotic_poison_decay_opening_blows_exposure_1_0]
- 毒ダメージはエナジーシールドを素通りしてライフに直接入る [F:energy_shield_chaos_2x_and_bleed_poison_bypass]。混沌耐性では軽減される（継続ダメージにも耐性は効く。貫通はヒット専用で毒には乗らない [F:resistances_penetration_leech_ailments_crit_1_0]）

### 2.4 発火（Ignite）と可燃性（Flammability）

- 基礎: 軽減前の火ヒットの **20%/秒**、持続 **5秒**（旧4秒）[F:ignite_flammability_system]。基礎総量は火ヒットの100%相当 [W:conquestcapped状態異常]
- 付与は直接判定ではなく2段構え: 火ヒットが対象に可燃性を積み、その合計強度が「火ヒットで発火する確率」になる [F:ignite_flammability_system]
  - 可燃性加算量: 対象の状態異常閾値の5%分の火ダメージごとに1%（＝火ダメージ÷閾値×20）[F:resistances_penetration_leech_ailments_crit_1_0][W:conquestcapped状態異常]
  - 可燃性持続: モンスター8秒／プレイヤー4秒。各ヒットの加算は独立に積み上がる [F:ignite_flammability_system]。可燃性は1回ごとに独立した持続を持つ（更新で延びない。poe2db.tw/us/Ignite「Each instance of Flammability has its own independent duration, lasting 8 seconds by default.」、2026-12-17確認）。プレイヤー側の4秒は PoE2DB に記載がなく未確認
  - ヒットしない効果（発火地面等）が発火させるには、可燃性50%以上が必要 [F:resistances_penetration_leech_ailments_crit_1_0]（poe2wiki 旧版には100%という記述もあり食い違う。facts の50%を採用）
- 重ならない。最強の1つだけがダメージを与える [W:Mobalytics発火]
- 悪化した発火は100%追加ダメージ（2倍）[F:ignite_flammability_system]
- 耐性は二重に掛からない: 発火強度は軽減前の火ヒットで決まり、火耐性はヒットと発火にそれぞれ1回ずつ適用される。貫通はヒットにしか効かず発火には乗らない [W:poe2wiki Ignite]

### 2.5 感電（Shock）

- 基礎強度: 受けるダメージ **20% increased**（固定値。ヒット量では変わらず、感電強度修正で伸ばす）[F:shock_chill_freeze_electrocute_thresholds]。強度上限100%という記述がある [W:conquestcapped状態異常]（要再確認）
- 持続: モンスター8秒／プレイヤー4秒 [F:shock_chill_freeze_electrocute_thresholds]
- 付与確率: 状態異常閾値の4%分の雷ダメージごとに1%（＝閾値と同量の雷ヒットで25%、閾値の4倍で100%）[F:resistances_penetration_leech_ailments_crit_1_0][W:poe2wiki Ailment]
- 重ならない。最強の1つだけが効く [W:conquestcapped状態異常]。被ダメ increased なので、完全アーマー破壊や Withered 等の同種修正とは加算される（§1.2）
- 麻痺（Electrocute）は感電とは別物で、明記した雷スキル／サポートだけが蓄積できる [F:shock_chill_freeze_electrocute_thresholds]

### 2.6 冷却（Chill）／凍結（Freeze）

冷却:

- 冷気ヒットは確率判定なしで冷却を付ける。強度は軽減後の冷気ダメージと状態異常閾値の比で決まり、**30%未満は破棄**、既定上限50% [F:shock_chill_freeze_electrocute_thresholds][W:poe2wiki Chill]
- 持続: 非プレイヤー8秒／プレイヤー2秒 [W:poe2wiki Chill]
- 冷却は「スロウ」の一種で、スロウ同士は乗算。レアリティが高い敵ほどスロウ効果が下がる（マジック15% less、レア30% less、ユニーク50% less）[W:poe2wiki Chill]
- ダメージに依らない冷却（冷却地面等）は既定30% [W:poe2wiki Chill]

凍結:

- 冷気ヒットで蓄積バー（Poise に対して）を溜め、満タンで凍結。持続は敵4秒／プレイヤー2秒 [W:raiddex状態異常][W:conquestcapped状態異常]
- 冷気ダメージはヘビースタン蓄積を溜めない（代わりに凍結蓄積）[W:poe2wiki Chill]
- 凍結・足止めの「消費」可能回数: ノーマル／マジック1回、レア2回、ユニーク3回 [F:freeze_consumption_and_fragmentation_rounds_1_0]
- 蓄積の減衰: モンスターは最後に蓄積したヒットから8秒後に毎秒5%ずつ減衰。プレイヤーは2秒後から毎秒50% [W:conquestcapped状態異常]
- 凍結直後は対象の凍結閾値が跳ね上がり、約14秒かけて戻る（連続凍結防止）[W:conquestcapped状態異常]
- 蓄積が一定割合（ノーマル40%／マジック50%／レア60%／ユニーク70%。別資料では40/60/70/80。要実機確認）を超えると Primed（未確認）状態になる [W:poe2wiki Stun]

### 2.7 失血（Blood Loss）の蓄積と消費

- 失血は敵のライフバーに暗く表示される蓄積プール。それ自体はダメージを与えず、消費して初めて効果になる [W:Mobalyticsビルドガイド]
- 蓄積源:
  - 対象が受けた物理継続ダメージ（出血を含む）は全て失血として蓄積される。失血は対象の欠けているライフを超えない [W:poe2k Blood of the Arena キーワード]
  - 闘技場の血（Blood of the Arena）: 物理ヒットダメージの20%が失血になる（出血していなくても溜まる）[D][W:poe2k]
- 消費の例:
  - レンディングダッシュ: 失血を100%消費し、消費量の35%（Lv5。レベルで上昇しLv20で50%）を追加ライフ損失として与える。クールダウン4.9秒（当時の構成）[D]
  - ヘラルドオブブラッド: 失血のある敵を倒すと爆発。爆発は基礎物理ダメージ＋蓄積失血の15%（品質で最大+4ポイント）を、スケールしない物理アタックダメージとして与える [2026-12-14再検証]。出血威力 increased も付与する（レベル別数値は出典で食い違う。§9参照）
  - 闘技場の血は消費時・キル時に失血量に応じたライフリーチも付ける（消費時11〜20%、キル時25〜35%という範囲表記）[W:poe2k][W:poe2fix]
- 手計算式 [S][D]:

```
失血プール/秒 = 出血DPS + 物理ヒットDPS × 失血蓄積率（闘技場の血なら20%）
消費DPS = 失血プール/秒 × 消費時の追加ライフ損失率（レンディングダッシュLv5なら35%）
```

- 注意: 上式は上限推定。レンディングダッシュのライフ損失は**最大ライフの10%/秒が上限**で、プールも欠けライフ上限に当たる。実際の消費タイミングと上限で前後する [2026-12-14再検証: ExileDB]

### 2.8 ライトスタンとヘビースタン

| | ライトスタン Light Stun | ヘビースタン Heavy Stun |
|---|---|---|
| 発生 | ヒットごとの確率判定 [F:light_stun_vs_heavy_stun_mechanics] | 蓄積バー（Poise）が満タン [F:light_stun_vs_heavy_stun_mechanics] |
| 効果 | 約0.5秒の行動中断 [F:light_stun_vs_heavy_stun_mechanics] | 数秒の行動不能。プレイヤーは3.0秒 [F:light_stun_vs_heavy_stun_mechanics]（モンスター側の持続は種類依存 [W:poe2wiki Stun]） |
| 判定式 | 基礎確率＝ヒットダメージ÷スタン閾値（通常は対象最大ライフ。同量で100%）。15%未満は0%扱い。プレイヤーが受けるヒットは10%未満が0%扱い（poe2db.tw/us/Stun、2026-12-17確認） [F:light_stun_vs_heavy_stun_mechanics][W:conquestcappedスタン] | 蓄積/ヒット ≒ 0.58 × ダメージ × タイプ倍率 × 蓄積修正 ÷ Poise [W:conquestcappedスタン]（係数0.58は要再確認） |
| タイプ倍率 | プレイヤーの物理・近接は各50% more（物理近接で2.25倍）[F:light_stun_vs_heavy_stun_mechanics]。モンスターの物理は100% more、近接は33% more（poe2db.tw/us/Stun） | 同左。冷気は蓄積しない [W:raiddexスタン] |

- プレイヤーのスタン閾値の基礎は最大ライフと同値。ライトスタンを受けるたび、4秒間ライトスタン閾値が50% more ずつ上がる（連続スタン防止）[F:light_stun_vs_heavy_stun_mechanics][W:poe2wiki Stun]
- poe2wiki内には下限10%と15%の記述が混在する。PoE2DB（poe2db.tw/us/Stun、2026-12-17確認）では15%が一般則、10%はプレイヤーが受けるヒットの下限で、どちらも「未満」が0%扱い
- プレイヤーのヘビースタン蓄積は通常は溜まらず、レイズシールド（Raise Shield）・パリィ・騎乗中など特定状況でのみ溜まる。スプリント中にヒットを受けるとヘビースタンする [F:light_stun_vs_heavy_stun_mechanics]
- ヘビースタン中のプレイヤーはブロック・回避ができない（Deflection不可は未確認。2026-12-14再検証） [F:light_stun_vs_heavy_stun_mechanics]
- ブロックしたヒットでもライトスタン判定・ヘビースタン蓄積は発生する [W:poe2wiki Stun]（盾構えがライトスタンを防ぐ点は §3.3）
- Primed（蓄積40〜70%、レアリティ依存。§2.6）になると、Crushing Blow（未確認）等で即ヘビースタンにできる [W:conquestcapped状態異常]

### 2.9 アーマー破壊（Armour Break）

- 「ヒットダメージのX%分のアーマーを破壊」等の効果で対象のアーマー値を直接削るデバフ。破壊量はノーマルモンスターに対して3倍、マジックに対して2倍になる [W:poe2wiki Armour Break]
- アーマーが0になると**完全アーマー破壊（Fully Broken Armour、未確認）**: 持続モンスター15秒／プレイヤー4秒。非プレイヤー対象はヒットから受ける物理ダメージが25% increased（プレイヤーにはこの追加効果なし）[F:poison_impale_armour_break_freeze_pin_1_0]
- アーマー寸断（Sundered Armour、poe2db.tw/jp、2026-12-17確認。同じページに別項目の見出し「断裂されたアーマー」もあるので同英語名注意）: 完全破壊中の対象にさらに受ける物理ヒットダメージ25% increased を追加。持続は完全破壊に追随して更新される [F:poison_impale_armour_break_freeze_pin_1_0]
- アーマー切断（Riven Armour）: 付与ヒットの軽減前物理ダメージの5%を蓄積し、付与者の以降のアタックヒットにスケールしない追加物理ダメージとして乗せる [F:poison_impale_armour_break_freeze_pin_1_0]
- アーマーを0未満まで破壊できる効果（Imploding Impacts 等）では負のアーマーになり、物理ヒットダメージが増える。負の下限は元のアーマー値にマイナスを付けた値（例: アーマー1000なら-1000まで）[F:armour_formula_and_before_resistances][W:poe2wiki Armour Break]
- 1.0.0 で汎用のアーマー破壊付与はツリー・旧サポートから削除され、入手手段は絞られた [F:poison_impale_armour_break_freeze_pin_1_0]
- 旧値メモ: 完全破壊は以前「持続12秒・受ける物理20% increased」だった。poe2wiki には旧記述が残る箇所がある（食い違い。facts の15秒・25%を採用）

### 2.10 弱点（Weakness）

- 弱点は敵ライフバー上にハイライト区間として現れる。「表示（Reveal）」型と「付与（Inflict）」型がある。現在のライフが区間内にある敵は Open Weakness（未確認）状態で、**自分から見えている弱点を持つ敵は自分から受けるダメージが20% more**。弱点同士が重なっても追加効果はない [W:poe2way Weaknessesキーワード]
- 表示型: 区間合計は最大ライフの45%をランダムな区間で（区間数は未確認）[2026-12-14再検証]
- 付与型（スキュワー）: 最大ライフの8%分の弱点を付与。ヘビースタン中なら16%。二刀流なら弱点をもう1つ追加。付与後はヘビースタンするまで追加付与に免疫 [W:ExileDB Skewer][D]
- 付与型の弱点は最大6つまで。敵が出血中は、全ての付与型弱点が毎秒最大ライフの2%ずつ拡大する [W:vaal.tools Inflicting Weakness][D]
- 手計算への組み込み方: 弱点区間内（＝Open Weakness 中）の被ダメ倍率は ×1.20（more）。区間外では ×1.0。ボス戦の実効倍率は「ライフのうち弱点区間が占める割合」で平均化するのが目安（推定）。スキュワー開幕1発（8%×2枚）だけなら区間は最大ライフの16%分で、全体平均では約+3.2%相当（算術的目安。出血中の拡大とヘビースタン後の再付与で増える）

出典URL（§2）: https://mobalytics.gg/poe-2/guides/bleed / https://mobalytics.gg/poe-2/guides/poison / https://mobalytics.gg/poe-2/guides/ignite / https://www.poe2wiki.net/wiki/Poison / https://www.poe2wiki.net/wiki/Armour_Break / https://exiledb.com/gems/skewer / https://vaal.tools/mechanics/inflicting_weakness/ / https://www.poe2way.com/db/keyword/weaknesses/en

---

## 3. 防御

### 3.1 アーマー（Armour）

```
物理軽減率 = アーマー ÷ (アーマー + 10 × ヒットダメージ)   … 上限90%
被ダメージ = ヒット × (1 − 軽減率)
```
[F:armour_formula_and_before_resistances][S]

- 係数は10を採用（PoB2/コミュニティ値。GGG未公表で、12とする資料も残る。⚠食い違い。2026-12-14再検証）
- 原則として物理ヒットのみに効く。継続ダメージには効かない [S]
- 目安: 軽減33%にはヒットの5倍、50%には10倍、66%には20倍、75%には30倍、90%には90倍のアーマーが要る [W:poe2wiki Armour]（式からの算術）
- 例: アーマー600 vs 100ダメージ → 37.5%軽減 [S]。大きなヒットほど軽減率は下がり、防げる量はアーマー÷10 が上限に近づく [W:poe2wiki Armour]
- 「アーマーのX%が火/冷気/雷/混沌ダメージにも適用」系の修正では、アーマー軽減は**耐性適用前の大きなヒット**に対して計算され、その後に耐性が掛かる（PoE1 の Transcendence 型の順序ではない）[F:armour_formula_and_before_resistances]

```
被ダメージ = 生ヒット × (1 − min(0.90, アーマー ÷ (アーマー + 10 × 生ヒット))) × (1 − 耐性)
```
[F:armour_formula_and_before_resistances]

- 防具品質は品質1%ごとにローカルアーマー（回避・エナジーシールドも）1% more [F:quality_multiplicative_more]（⚠PoE2独立ソース未確認。2026-12-14再検証）

### 3.2 回避（Evasion）と Deflection

- 回避は**赤フラッシュのボススキル以外の全ヒット**（範囲・スペル含む）に有効（0.3.0以降）。回避率上限95% [2026-12-14再検証: poe2wiki Evasion版履歴]
- 旧 Acrobatics（全ヒット回避可能・回避力75% less）は1.0.0で削除済み [F:evasion_spells_and_acrobatics]
- 命中率の式は §1.6。回避判定は完全ランダムではなくエントロピー方式（命中率をカウンタに積み、100を超えたら命中して100引く）で、長期的な命中回数が確率通りに均される [W:Evasion]
- クリティカルヒットは回避判定を再判定され、回避されると通常ヒットに格下げされる [W:Evasion]

食い違いメモ（回避式）:

- 防御側（モンスター→プレイヤー）は PoB2 式を採用: 回避率 = 95% × 回避 ÷ (回避 + 4 × 敵命中)（0.3.0パッチノート由来とされる）
- [W:Evasion] の式 命中率 = 命中×1.25 ÷ (命中 + 回避×0.3) は攻撃側（プレイヤー→モンスター）の命中式で、防御に流用されている資料がある。⚠食い違い（2026-12-14再検証）
- スペル回避判定に使う敵命中値の正体は未確認。

Deflection（受け流し）:

- 回避とは独立に判定され、全ヒット（アタック・スペル・範囲含む）に有効。成功時は既定でヒットダメージの40%を防ぐ（状態異常の元ダメージも下がる）[F:deflection_0_5_formula]
- 上限95%。判定式は敵命中との対抗式 [F:deflection_0_5_formula]:

```
Deflect率(%) = clamp(100 − round(150 × 敵命中 ÷ (敵命中 + 0.12 × Deflection力) − 50), 0, 95)
```

- 適用順序は被ダメ修正の直後とされる（§1.1 手順7。⚠独立ソース未確認）

### 3.3 ブロック（Block）とアクティブブロック

- 受動ブロック率の基礎上限は **50%**（PoE1／初期PoE2 の75%ではない）。最大ブロック率を上げる修正で絶対上限90%まで [F:passive_block_cap_50_and_active_block]
- ブロックはヒットダメージを防ぐが、通常はスタン（ライトスタン判定・ヘビースタン蓄積）は残る [F:passive_block_cap_50_and_active_block][W:poe2wiki Stun]
- スタン中・凍結中のプレイヤーはブロックできない [F:passive_block_cap_50_and_active_block]
- アクティブブロック:
  - レイズシールド（Raise Shield）: タワーシールド（筋力）／クレストシールド（筋力・知性）が付与。ブロック可能なヒットをブロックし、ブロックしたヒットのライトスタンも防ぐ。構え中は回避できない。代わりに回避率はヘビースタン蓄積を避ける確率として働く [F:passive_block_cap_50_and_active_block]
  - パリィ（Parry）: バックラー／タージ（筋力・敏捷）が付与。次に来る対象ヒット1発をブロックして反撃する。パリィ可能なヒットは回避できず、回避率はヘビースタン蓄積回避に回る [F:passive_block_cap_50_and_active_block]
- 例外: Warbringer の Turtle Charm はブロックしたダメージの15%を通す [F:passive_block_cap_50_and_active_block]

### 3.4 耐性（Resistances）・オーバーキャップ・貫通

- 元素（火・冷気・雷）／混沌耐性の既定上限は **75%**、最大耐性のハードキャップは **90%** [S][F:resistances_penetration_leech_ailments_crit_1_0]
- 上限を超えた分（オーバーキャップ）は、呪いや曝露（Exposure）による耐性低下へのバッファになる。ただし**貫通には効かない** [S][F:resistances_penetration_leech_ailments_crit_1_0]
- 曝露の既定値は耐性-30%・持続4秒で、マジックには15% less、レアには30% less、ユニークには50% less の効果になる [F:necrotic_poison_decay_opening_blows_exposure_1_0]
- 貫通（Penetration）はヒット専用。耐性を下げて計算するが既定では0%が下限で、状態異常（発火・毒等）のダメージには乗らない [F:resistances_penetration_leech_ailments_crit_1_0]

```
ヒットに効く耐性 = max(min(上限適用後の耐性, 0), 上限適用後の耐性 − 貫通)  … 貫通は正の耐性部分だけを削り、負の耐性はそのまま効く
被ダメージ = ヒット × (1 − 効く耐性)
```

- 「耐性を無視する（Ignoring Resistance）」は耐性の効果自体を丸ごと無効化する別物 [F:resistances_penetration_leech_ailments_crit_1_0]
- 耐性75%→90%の価値: 被ダメージは25%→10%で、相対的には60%減（算術）。上限を上げる修正はオーバーキャップとは別に必要。

### 3.5 ライフ／エナジーシールド／マナ

基礎値:

| 項目 | 基礎 |
|---|---|
| レベルアップ | ライフ+12、マナ+4、命中+6（属性はレベルで増えない）[F:attribute_inherent_bonuses]（⚠ライフ/マナは独立ソース未確認、命中+6は確認済み） |
| 属性の固有ボーナス | 筋力1＝最大ライフ+2／敏捷1＝命中+6／知性1＝最大マナ+2 [F:attribute_inherent_bonuses]（PoE1 の「筋力で近接物理%」等は無い） |
| マナ再生 | 最大マナの4%/秒が基礎 [W:Mobalytics再生] |
| ライフ・エナジーシールド再生 | 基礎は0（修正で得る）[W:Mobalytics再生] |
| エナジーシールドリチャージ | エナジーシールドを失ってから4.0秒後に開始、最大値の12.5%/秒 [F:energy_shield_chaos_2x_and_bleed_poison_bypass] |

エナジーシールド（ES）の特則（PoE1 と逆）[F:energy_shield_chaos_2x_and_bleed_poison_bypass]:

- 毒以外の混沌ダメージはエナジーシールドを素通り**しない**。代わりにエナジーシールドを**2倍**削る
- **出血と毒はエナジーシールドを素通りしてライフに直接入る**
- それ以外のダメージはエナジーシールドが先に受ける

```
混沌ヒットによるES損失 = 軽減後混沌ダメージ × 2
出血・毒によるライフ損失 = そのままライフへ（ES無関係）
```

関連キーストーン:

- Chaos Inoculation（カオスイノキュレイション [G]）: 最大ライフ1、混沌ダメージと**出血**に完全無効 [F:keystone_chaos_inoculation]。毒は混沌ダメージなのでCIで無効化される（ES素通りでも入らない）[2026-12-14再検証]
- Eldritch Battery（エルドリッチバッテリー [G]）: 最大エナジーシールドの100%を最大マナに変換し、スキルのマナコストが2倍になる [F:keystone_eldritch_battery]
- Mind Over Matter（マインドオーバーマター [G]）: 全ダメージの100%をライフより先にマナで受け、マナ回復率50% less [F:keystone_mind_over_matter]
- 状態異常閾値・スタン閾値はライフ基準（§2.0・§2.8）。ライフ1のCI構成は「最大ESの%を閾値に加える」系の修正が必須になる [F:shock_chill_freeze_electrocute_thresholds]

### 3.6 Spirit と予約（Reservation）

- Spirit はマナとは別枠。常駐ミニオン・ヘラルド・常駐バフ・メタジェムはマナではなく Spirit を予約する。基礎 Spirit は0で、キャンペーンボスから合計+100、Uhtred's Boonで+10、永続合計+110 [2026-12-14再検証]。セプター・ソーラーアミュレット・胴／アミュレット接頭辞等に Spirit ロールがある [F:spirit_reservation_and_weapon_sets]
- **サポートジェムのマナコスト倍率は Spirit 予約量を増やさない。** ただし例外が2系統ある: (1) 追加予約（Additional Reservation）を明記したサポート（Clarity 等）はその分上乗せ、(2) 予約倍率を持つサポート9種（Heightened Curse ×1.4、Hulking Minions ×1.3、Catha's Brilliance ×1.25、Find Weakness ×1.2、Khatal's Rejuvenation ×1.2、Durability I/II ×1.1、Essence Harvest ×1.1、Dialla's Desire ×0.9）は予約量自体に倍率が掛かる [2026-12-14再検証: exiledb Spirit計算機、ゲーム内未確認注記あり]
- 予約効率（Reservation Efficiency、未確認）: 全ソースを合算してから割る [W:poe2wiki Reservation]

```
予約量 = (基礎予約量 + 追加予約) × 予約倍率 ÷ (1 + 予約効率合計 ÷ 100)
例: 30 Spirit・効率+50% → 20。効率+100% → 15（半分）
```

- 「Spirit を50% less 予約」型の乗算修正は予約効率とは別に乗算される [W:poe2wiki Reservation]
- 武器セット1／2は Spirit 合計・常駐スキルの有効状態・武器セット用パッシブを独立に持ち、瞬時に切り替わる [F:spirit_reservation_and_weapon_sets]
- 装備が付与する常駐バフと同名のジェムを重ねて有効化はできないとされる（⚠独立ソース未確認）
- Spirit を0にするのは Embrace the Night（エンブレイスナイト）キーストーンのみとされる。セプターの「Spirit X% reduced」はローカル Spirit にだけ掛かるとされる（⚠いずれも独立ソース未確認）
- PoB 上で Spirit 不足表示でも実ゲームでは有効なことがあるとされる（⚠逸話的。シート表示だけで判断しない）

出典URL（§3）: https://www.poe2wiki.net/wiki/Armour_Break / https://www.poe2wiki.net/wiki/Reservation / https://mobalytics.gg/poe-2/guides/regeneration / https://poe2ref.com/spirit

---

## 付録: §1〜3の食い違い・未確認・推定の一覧（2026-12-14 時点）

食い違い（採用した側を明記）:

1. 毒の持続: facts・Mobalytics は4秒、poe2wiki 旧記述は2秒 → 4秒を採用 [F:poison_impale_armour_break_freeze_pin_1_0]
2. 完全アーマー破壊: facts は持続15秒・受ける物理25% increased、poe2wiki 旧記述は12秒・20% → facts を採用
3. ライトスタン下限: facts は15%未満切り捨て、poe2wiki 旧記述は10% → 15%を採用。2026-12-17 に PoE2DB（poe2db.tw/us/Stun）で、10%はプレイヤーが受けるヒットの下限と確認（§2.8）
4. 回避式: 防御はPoB2式、poe2wiki式は攻撃側命中式の流用と判明（§3.2）。⚠資料間では依然食い違う
5. 非ヒット発火に必要な可燃性: facts は50%、poe2wiki 旧記述は100% → 50%を採用
6. ヘラルドオブブラッドの出血威力: Lv6=12%は独立確認済み。Lv20はゲームデータ側26% vs パッチノート側29%で食い違う（§9.1）
7. 流血（Bloodletting）の出血威力+10%: poe.ninja 読み取りにはあり、ローカル tree データには無い → tree 側を採用した計算がある [S][D]
8. Aggravated の日本語: 「悪化」と「激化」が併存 [G]
9. Crimson Assault の出血強度: 50% **more** で確認済み（2026-12-14再検証）

未確認（数値・仕様）:

- 敵モンスターの回避値・状態異常閾値・Poise の代表値（レベル／レアリティ別）
- スペル回避判定に使う命中値の正体（§3.2）
- 感電強度の上限100%の真偽、ヘビースタン蓄積係数0.58の真偽（いずれも二次ガイド由来）
- 表示型弱点の区間合計45%が1.0.0でも同値か
- ヘラルドオブブラッド爆発の失血換算率15%の真偽
- 「final」表記の公式定義（手計算では more/less 相当として運用中）
- Open Weakness・Poise・Magnitude 等の日本語名（Sundered Armour＝アーマー寸断は2026-12-17確認済み）

推定として書いたもの:

- 弱点の全体平均倍率（区間割合での平均化、§2.10）
- 失血プール／消費DPS式の前提（全量消費・上限未到達、§2.7）
- 冷却の重なり（共通ルールからの推定、§2.1）
