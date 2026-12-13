# 計算と再現

2026-12-13 / v0.44

ここには現行四論文・二研究ノートの証明を補助する数学的計算ソースを置く。原稿の一般証明、一次資料の適用確認、有限計算、形式証明器による証明は異なる。各プログラムのコメントと出力に検証の射程を明示している。Floer多角形やactualなpolygon countや五次鏡の係数 $c_5$ を算出したプログラムは含まれていない。

## 実行

Python 3.10以降を用い、一部の検算には `sympy==1.14.0` が必要である。assertを有効にするため `-O` と `PYTHONOPTIMIZE` は使わない。

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/run_checks.py --suite restart
python3 verification/run_checks.py --suite new_math
python3 verification/run_checks.py --suite relative_model
python3 verification/run_checks.py --suite geometry
python3 verification/run_checks.py --suite smoothing
python3 verification/run_checks.py --suite all
```

`restart` は整数巡回・文字格子・有限bar計算の8本、`new_math` はCY4の3本、`relative_model` は三次元相対模型の5本、`geometry` はfan・Kummer・モノドロミー等の22本、`smoothing` は平滑化の合成行列・射影の障害・座標因子の次数条件・対角と生成・絶対圏の順序付き比較・細分と指標・列の形式性と混合射・端点の交叉・根線束・合成の余錐・完全交叉の被覆・指標別交叉・旧端点の直交・持ち上げ・根の整数群・固定点の商・点の反射・星状細分・外側の三項複体・二重被覆の高さ・重み別Euler数・三切断の22本、`all` は計97本の入口を順序付きで実行する。これらのsuiteは重複を持つ。別に `integral_hh_compute.py` を共用計算モジュールとして置き、独立の検算数には含めない。

入口は必要なソースと証明書を `build/verification/<suite>/` へ写し、その中で実行する。JSONとログと `summary.json` は同じ出力先にでき、現行ソースや入力証明書を上書きしない。結果の再生成にはネットワーク、外部サービス、Libraryの旧ファイルは不要である。依存Pythonパッケージの導入は別途必要となる。

## 計算資産の構成

| 分野 | 主な実行入口 | 対応する本文 |
| --- | --- | --- |
| 持ち上げと消滅円板 | [verify_meridian_lifts.py](verify_meridian_lifts.py) | 主稿第22–23節。局所単項式、二つのconeの次元、固定点の指標、整数行列式、$2\le d\le100$ の臨界点数を照合する。 |
| 三切断の族 | [verify_chow_triples.py](verify_chow_triples.py) | 主稿第31節。星状細分からの十曲面の次数、同じ高さの90組の単項式と各四重積、Picard群の表示からの位数、射影三空間と五次での非被約交叉を含むKoszul微分、210組と90組の内訳と次元の上界を検算。族の行列式の証明と実際のFloer群の計算は含まない。 |
| 重み別Euler数 | [verify_shear_height.py](verify_shear_height.py) | 主稿第30節。根基方向の変換の恒等式、45組の法二の指定、整数交叉の消去と商の一次独立性、鏡の固定点との交叉行列を検算。法二の幾何的対応を入力とし、実際の移送やFloer積は含まない。 |
| 二重被覆の高さ | [verify_deck_height.py](verify_deck_height.py) | 主稿第29節。二進局所解の初期値、局所Milnor格子、判別形式、十個の持ち上げ、第27節の星状細分での豊富な因子と100組の多項式、四つの数値例の高さ作用と、制限の双対に現れる次数を検算。実際の移送とFloer制限写像は含まない。 |
| 外側の三項複体 | [verify_outer_complex.py](verify_outer_complex.py) | 主稿第28節。三頂点の代数での微分と次数、Euler数、三切断のKoszul複体、300組の内訳、十辺の行列と三つの高さでの差分を整数・有理数で検算。実際の移送と異なる高さ間のFloer演算は含まない。 |
| 星状細分と窓 | [verify_star_windows.py](verify_star_windows.py) | 主稿第27節。120回の細分、壁の原始重み、安定化群、辺上の曲線配置、Koszul複体の次数、125本の半直線と625個の基本四面体、面の整合、論文IIの扇との差を整数演算で検査する。 |
| 旧特異圏の反射 | [verify_point_reflections.py](verify_point_reflections.py) | 主稿第26節。Koszul解像による指標の対、51点の連結性と直交性、基底の行列式、二つの双曲平面、反射の語によるEichler変換、二周期の射の基底の補集合と反例で使う次数を検査する。 |
| 旧消滅円板と一列 | [verify_point_component.py](verify_point_component.py) | 主稿第25節。五次の既存fan証明書で中央四面体を検査し、星状細分の窓、指標の剰余、商の拡大とEuler対、$2\le d\le50$ の一列の数値を調べる。 |
| 根の交叉の整数群 | [verify_root_grothendieck.py](verify_root_grothendieck.py) | 主稿第24節。旧三重曲線の整数小行列、交代複体の縮約と $2\le d\le8$ の指標・階数を調べる。 |
| 旧中心の整数生成元と指標別交叉 | [verify_character_euler.py](verify_character_euler.py) | 主稿補題19.6、第21節。安定化群と辺の和、旧球面のEuler行列、$2\le d\le8$ の固定錐と根の指標数、整数余核を検算する。 |
| 共通の始点での直交 | [verify_tube_orthogonal.py](verify_tube_orthogonal.py) | 主稿補題20.3・定理20.4。差の90組、30個の旧終点候補の435対と最大直交数を照合する。 |
| 完全交叉の被覆 | [verify_proper_cover.py](verify_proper_cover.py) | 主稿命題18.9。$1\le d\le100$ で被覆のEuler数と二通りの臨界点数を照合する。 |
| 旧部分を経由する合成の余錐 | [verify_root_defect.py](verify_root_defect.py) | 主稿定理16.1と系16.4の局所単項式、円弧の連結成分と二次の台。補題16.5・定理16.6・命題16.10の添字と交代和。 |
| 端点の射と球面の木 | [verify_endpoint_obstruction.py](verify_endpoint_obstruction.py) | 主稿補題14.17、定理14.20、補題14.21。shuffle鎖の符号、21頂点での積の指数と結合性、五次の125錐を使った三つの交叉数とExt次元の下界を検査する。 |
| 根の指標と直像 | [verify_root_windows.py](verify_root_windows.py) | 主稿第15節。指標の被覆、積の指数と結合性、八面体の三対角での値、限られた文字に対する負の部分複体の強い崩壊を整数で検査する。 |
| 列の形式性と混合射 | [verify_chain_formality.py](verify_chain_formality.py) | 主稿第14節。双対加群の解像、交互路の対角解像とtrace、四面体の二次細分、負の頂点の誘導部分複体と局所符号、混合射の二群の指数を整数で検査する。 |
| 分岐変更と高次切断 | [verify_period_subdivision.py](verify_period_subdivision.py) | 主稿第12・13節。$1\le d\le6$ の単模細分、面制限、リンク、下凸包と局所指標、列の合成指数・交点数・Euler対、導来HKRとGysinの両式からの指標付き級数の分子を比較。 |
| 絶対圏の順序付き比較 | [verify_absolute_ordered.py](verify_absolute_ordered.py) | 主稿第6–11節。補題6.7の交叉面への制限、命題6.8の有限重みの合成、同一ラベルの帯の安定分割、定理10.5の二次係数の恒等式と単元倍を変えた有理数例、例9.13の複比と線型障害、半線型作用素のJordan分解、面積の分解長、自己関手の補間、有限の上位順序の縮約、零面積の二入力項と正付値の零入力項を含むbar輸送と逆・余積、曲率付き行列の6次までの解の式と変数代入、四例の格子の正方形と頂点共役、有限局所環上の複体と線型項の逆、meridianの指標と変数変換、五次の高次切断のBetti数、分岐代入の対数、有限集合上の局所移動と固定した組、Novikov変数変換、四例の前向きの射、部分列の次数、二頂点の作用補正、行列式線の順列、懸垂、二通りの基底変更と小野の境界公式、検出列の分割・評価の規格化と二次の変更。向きの幾何学的な一致は検査外 |
| 相対対角と生成 | [verify_diagonal_generation.py](verify_diagonal_generation.py) | 主稿定理3.14–系3.23。行列分解、留数と境界、48項の次数、有限精度の模型、区間表現とbar符号、主稿命題8.4を含む長さの上界51・60・78・96、命題9.14の双対化の符号と入力数17・20・26・32、命題10.4の巡回鎖の境界と真部分列の次数条件、道代数のshuffle和、補題10.7の相対立方鎖の符号・境界行列の階数、命題10.8の120・2520語の巡回境界、定理10.9の正方形の境界と部分圏の頂点数 |
| 生成手順の持ち上げ | `verify_generation_projector.py` | 主稿命題3.12・例3.13。冪等元の補正、非対角項、二開被覆での $z^{-1}$ の係数 |
| 五次・二重八次の平滑化 | `verify_fermat_smoothing.py` | 主稿命題4.6・系4.7。群の全元、不変単項式、六対象の合成の極大小行列式、中心の関係と一次評価 |
| 座標因子からの一次類の検出 | `verify_coordinate_word.py` | 主稿命題6.2–6.3・8.4、補題6.5、定理8.5、命題8.6。補助因子の枚数と相対類、四例の鏡の指標と一次関係、変形の全sector、Hessian、格子、被覆次数、閉じた列、完全項の消滅、球面木の次元差の組合せ式 |
| 三次元相対模型 | `verify_relative_threefold_model.py` | 相対模型ノートの臨界値・楕円判別式・境界Gram/Smith・判別形式・rim residue・Euler格子・Cox quiverと30反標準単項式 |
| Orlovの六生成元 | `verify_relative_orlov_generators.py` | 三つのchartのKoszul contracting homotopy、全次数、二cone・基底変更・ExtからのEuler形式・点関係 |
| 反標準切断の変形 | `verify_relative_section_deformations.py` | Cox微分作用とEuler関係、toric/specified切断のrank9/11と像21/19、pencilの軌道恒等式、smooth K3の数値、三軌道の代表、トーラスの周期・単元格子、twistのEuler差、五次の126−21=105 |
| 正交叉重みのdirected変形 | `verify_relative_floer_comparison.py` | 84基底、五つの正重みの有限bar複体、HH²の次元1/1/0/0/0、198三入力の二変数PBW結合則、14関係 |
| 巡回対称性と幾何の有限式 | `verify_relative_symmetry.py` | PBW乗法の単射性・商の交叉、四trace、radical powers、固定被覆の判別式、二因子保存閉埋込みとpole表、adapted metricの有限証明書 |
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

現在の `relative_model` 5/5を実行し、全て終了コード0を確認した。従来の境界格子・判別式・Cox quiverの検算に加え、各プログラムが上表のKoszul収縮・Cox微分・有限bar/PBW計算を確認する。一次重みのbar複体の次元は $(24,102,129)$、二つの微分のrankは $(24,77)$ でHH²は一次元となる。二次重みでは $(4,18,28)$ と $(4,14)$ からHH²は零となる。PBW積は二つの変数を記号的に保持して198組全ての合成可能な三入力を検算した。追加の巡回対称性検算はPBW代数の有限行列・radical powers・固定被覆の判別式等を確認する。一般の変形分類・KS核・blow-up補正三角と、完全性・Floer trace・条件付き剛性は本文の数学的証明であり、有限計算だけを根拠としていない。

現行の全97本を一つの `all` 実行で再検算し、全て終了コード0を確認した。補題31.9から命題31.11の旧端点の同時指定と直交判定は原稿で論証し、これらの検算で実際のFloer群の総次元は求めていない。平滑化の検算では、五次の極大小行列式56個のうち4個、二重八次の1716個のうち20個が非零で、どれも $\pm t$ となる。B側の一次評価は両例とも $-1$ である。六線束の反例では直和射影の障害を表す Laurent 単項式の係数は1となる。主稿第6節では、$q^0$ での内側と外側の候補を五次で各192通り、二重八次で各288通り排除した。$q^1$ の純粋な列の候補は $r_0$ の単位成分だけで、$q^2$ では指数が $w$ だけ移ることも確認した。単位を除いた入力は長さ10・16まで、球面木の次元式の組合せ部分は6頂点までの全ラベル付き木に対して検算した。相対円板の計数値、共通の摂動の正則性と接着は検算の対象外である。実行順序と終了コードは `build/verification/all/summary.json` に生成される。

回収ソースのPython構文と、回収した三論文・研究ノートのラベル・参照・引用キーの整合も点検した。一般証明の全件再検証や形式証明を意味しない。新しい定理の数学的点検、現在の実行成否、六原稿の組版・保存の状態は [research/verification.md](../research/verification.md) を参照する。元資料の過去の成功ログを今回の実行結果として転記していない。
