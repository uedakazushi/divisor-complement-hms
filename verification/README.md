# 計算と再現

2026-12-12 / v0.6

ここには現行四論文・二研究ノートの証明を補助する数学的計算ソースを置く。原稿の一般証明、一次資料の適用確認、有限計算、形式証明器による証明は異なる。各プログラムのコメントと出力に検証の射程を明示している。未知のactual係数 $c_5$ を算出したプログラムは含まれていない。

## 実行

Python 3.10以降を用い、一部の検算には `sympy==1.14.0` が必要である。assertを有効にするため `-O` と `PYTHONOPTIMIZE` は使わない。

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/run_checks.py --suite restart
python3 verification/run_checks.py --suite new_math
python3 verification/run_checks.py --suite relative_model
python3 verification/run_checks.py --suite geometry
python3 verification/run_checks.py --suite all
```

`restart` は整数巡回・文字格子・有限bar計算の8本、`new_math` はCY4の3本、`relative_model` は三次元相対模型の1本、`geometry` はfan・Kummer・モノドロミー等の22本、`all` は既存67本、CY4の3本、相対模型の1本の計71本の入口を順序付きで実行する。これらのsuiteは重複を持つ。別に `integral_hh_compute.py` を共用計算モジュールとして置き、独立の検算数には含めない。

入口は必要なソースと証明書を `build/verification/<suite>/` へ写し、その中で実行する。JSONとログと `summary.json` は同じ出力先にでき、現行ソースや入力証明書を上書きしない。結果の再生成にはネットワーク、外部サービス、Libraryの旧ファイルは不要である。依存Pythonパッケージの導入は別途必要となる。

## 計算資産の構成

| 分野 | 主な実行入口 | 対応する本文 |
| --- | --- | --- |
| 三次元相対模型 | `verify_relative_threefold_model.py` | 相対模型ノートの臨界値・楕円判別式・境界Gram/Smith・判別形式・rim residue・Euler格子・Cox quiverと30反標準単項式 |
| CY4・Hilbert・整数torsion | `verify_cy4_collision.py` | 主稿の原始偏極の組、Gysin行列とSmith形 |
| 全正multidegreeの復元 | `verify_cy4_general_polarization.py` | 主稿の一般Gysin行列、第二determinantal divisor、非原始群の不変因子、逆公式 |
| 有限標数とBockstein | `verify_cy4_finite_characteristic.py` | 主稿の全標数SH次元、標数三の無限族、Bockstein検出頁の合同式 |
| 射影fan・格子・Kummer | `verify_quintic_triangulation.py`、`verify_sextic_stack_triangulation.py`、`verify_octic_weight4_fan.py`、`verify_decic_partial_fan.py`、`verify_coordinate_kummer.py` | 幾何模型論文IIの各模型と証明書付録 |
| 曲面境界・整数BV・偏極 | `verify_boundary_bv_lattice.py`、`verify_connes_reconstruction.py`、`verify_real_hilbert_reconstruction.py` | 論文Iの整数・有理・実復元 |
| 有限Borel・Thom模型 | `verify_thom_minimal.py`、`verify_one_winding_module_reconstruction.py`、`verify_finite_borel.py` | 論文Iの局所Floer・mixed比較 |
| 整数五次・分岐・生成 | `verify_integral_koszul.py`、`verify_generation.py`、`verify_ramified_cohomology.py`、`integral_hh_verify.py` | 論文IIIの生成・全Hom・ordinary HH |
| 高次巡回・原始格子 | `verify_normalization.py`、`verify_residual_connes.py`、`verify_character_coherence.py`、`verify_norm_intersection_audit.py` | 論文IIIのConnes・原始規格化・character/Pham比較 |
| 巡回拡張・有限bar | `verify_cyclic_extension.py`、`verify_e4_groups.py`、`verify_determinant_frontier.py`、`verify_away_five_axis.py`、`verify_finite_bar.py` | 論文IIIの退化、torsion、固定軸、有限転送 |
| 算術的な不十分性 | `verify_arithmetic_sharpness.py`、`verify_prime_power_detection.py` | 研究ノートのmixed実現例と五進検出精度 |

各プログラムは対応する仮定下での有限式・行列・証明書を検算する。例の数を増やすことを全称命題の証明とみなさず、圏の同値やFloer解析の代わりにも用いない。

## 保存する証明書

容易に再生成できる結果JSONは含めず、独立なfanの入力を以下の六つにまとめた。

- `global_triangulation_exact.json`
- `double_octic_global_triangulation_exact.json`
- `sextic_stack_triangulation_exact.json`
- `sextic_weight2_fan_exact.json`
- `octic_weight4_fan_exact.json`
- `decic_partial_fan_exact.json`

六次terminal fanと六次stack fanの入力は同一の内容であり、一つの証明書を二つの比較で使う。`verify_terminal_smooth_crepant_comparison.py` の参照先も統一した。その他の計算入力は各ソースの整数・有理数・有限集合として明示されている。

## 検証状態

既存67本と `restart` の8本には2026-12-12の実行成功記録があり、8本は67本の部分集合である。CY4の拡張時には変更範囲を対象とする `new_math` 3/3を実行し、全て終了コード0で成功した。一般偏極の検算は記号恒等式と $1\le a,b,c\le30$ の27,000組（原始22,495組）、有限標数の検算は4,176件の独立なmod $p$ 行基本変形と $e=1,\ldots,8$ のBockstein算術例を含む。全称的gcd証明、filtrationの分裂、Floer比較は本文の証明による。v0.6では `relative_model` 1/1を実行し終了コード0を確認した。記号的resultant・判別式、19成分のGram行列とSmith形、原始関係、判別形式の有理証明書、Cox単項式の独立列挙によるHom行列を検算する。さらにrim residueの整数全射、Euler格子のunimodular変換、point class、16矢印・14関係の全164 pathから84次元商への一致、30個の反標準単項式を確認した。原始埋込みの証明、同時解消、相対Gysin、complete transportとcompact Lefschetz構造、HKのhandle計算、高次積の切断類と一意性は本文の数学的論証であり、このスクリプトがそれら全体を証明するわけではない。現行71本を一つの `all` 実行で再完走したという報告ではない。実行順序と終了コードは `build/verification/<suite>/summary.json` に生成される。

回収ソースのPython構文と、回収した三論文・研究ノートのラベル・参照・引用キーの整合も点検した。一般証明の全件再検証や形式証明を意味しない。新しい定理の数学的点検、現在の実行成否、六原稿の組版・保存の状態は [research/verification.md](../research/verification.md) を参照する。元資料の過去の成功ログを今回の実行結果として転記していない。
