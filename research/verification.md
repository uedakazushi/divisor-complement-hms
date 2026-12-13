# 現行資料の検証状態

2026-12-13 / v0.44

本書は現行の主張について、何がどの方法で確認されたかを示す。作業履歴や過去の成功ログの集積ではない。数学の方針は [研究方針](../00_research_plan.md)、証明の入口は [研究ノート](notes.md)、計算の再現方法は [verification/README.md](../verification/README.md) を参照する。

## 状態の区別

| 対象 | 現在確認した状態 | この確認に含まれないこと |
| --- | --- | --- |
| 原稿の存在と内容の統合 | 主稿・三つの独立論文・二つのTeX研究ノートに有効な成果を保持。相対ノートへ二因子保存接続、対称な幾何と正実生成元、固定被覆・巡回trace・条件付きPBW剛性を統合。 | 長い既存原稿の全証明を今回再検証したこと。 |
| 相対三次元模型の証明 | 新しい完全な二因子保存transport、六thimbleのtorus内配置、正実生成元、C3固定点traceとPBW剛性を作成担当と別担当が独立に点検。既存のK3・格子・B側変形公式を保持。 | 同じdouble-star経路の三Floer比較入力、境界section class、HKとのWeinstein同定、指定stop・生成・相対HMS、初出性の確定。 |
| 既存不変量の数学的点検 | 全次元結果、CY4の全正multidegreeの整数復元、有限標数・Bockstein・最高モノドロミーについて、下記の仮定と論理の点検を保持した。今回は本文を変更していない。 | 既存の全証明を今回改めて再検証したこと、外部査読、形式証明。 |
| 全検算 | `all` 97/97が終了コード0。別途、二つの分割証明書を含む `geometry` 22/22と `smoothing` 22/22も成功。 | 数学的証明全体、相対Floer積の決定。 |
| 相対模型の厳密計算 | 現行 `relative_model` 5/5が終了コード0。既存4入口に巡回対称性・PBW不変量・固定被覆・二因子保存幾何・adapted metricの有限式を追加して全5入口を実行。 | Floer多角形のcount、解析的完備性・Floer traceの形式検証、一般証明を有限計算だけで証明したこと。 |
| 形式証明器 | 未実施。 | Python・SymPyのassert成功を形式証明として扱わない。 |
| LuaLaTeX組版 | 主稿409頁を再組版。論文I 111頁、論文III 125頁。六原稿のlatexmk確認に成功。主稿の最終ログに警告なし。 | 論文I・IIIに旧書体命令とサイズ代用、論文IIIにしおり用文字列の警告が残る。既存三原稿の強制再生成、全頁の目視点検、VS Code UI操作は含まない。 |
| 保存の確認 | 本文の正本は本repoのmain。研究一覧の要約はresearch-hubのmain。 | mainのハッシュをそれぞれリモートと照合する。 |

## 平滑化と相対関手の検証範囲

[主稿第6節](../papers/sections/compact-coordinate.tex) の補題6.7・命題6.8・系6.9では、固定した非退化な弦、節点の全ての枝の同時延長、近似中の曲率積分、極限での追加切断との交点数、接触次数による合流排除、有限入力数での転送を点検した。整数次数一・二の自己射がないことを使い、零入力のない有限範囲の合成で係数が閉じることと、可算個の方程式から形式模型を得る手順を区別した。解析的な別証の点検と、正則化を一度で無限の範囲まで取ることは別である。

[主稿第7節](../papers/sections/compact-absolute.tex) は、動く標点を固定する局所座標、相異なる辺ラベルの巡回列、帯の最小長を先に固定してから自己弦の係数を選ぶ順序、遷移部分の見積り、標点衝突の際に閉類で巻数を比較する議論を点検した。局所変分、固定弦による近似、CF摂動の局所次数、固定領域の符号は別担当とも検討した。$W^{1,p}$ の写像と動く標点を同時に評価した写像が一般に微分可能とは置けないため、評価点を固定して方程式の方を動かすよう補った。

[有限検算](../verification/verify_absolute_ordered.py) で、座標面9枚までの包除による延長の45制限、相異なる2–11辺と内部標点0–12個での安定な切り方48492件を検査した。同一ラベルの10140件は全て外部の角を持たない側に標点が必要だった。ラベルを反復すると無標点の反例がある。四例の各59049組の指数の和を4次まで検査し、追加指数が零の9組の合成を確認した。smoothing 11/11、all 86/86 に成功。有限検算にGromovコンパクト性、横断性、仮想個数や向きの幾何的証明は含まない。

[補題31.9と定理31.10](../papers/sections/compact-window-sphere.tex) では内部の三つの移行で $(m,s_j,b)=(5,2,2),(10,3,3),(15,4,3)$ を使い、最後の拡大で自明線束を保つこと、窓が次数零を含むこと、例外因子の線束倍に必要な窓の変更を点検した。5を含む四指標の線型化の交換と、残る六指標だけで用いる外側の完成円板を区別した。[命題31.11](../papers/sections/compact-window-pair.tex) では零次の合成の台、三次での双対、二つの余錐の完全列と周期射の次数を点検した。実際の移送後のFloer群の上界、完成円板の直交、定理30.12の選択との両立は未確認である。既存の全97検算と平滑化22検算を再実行したが、この追加の圏論的議論の形式検証は含まない。

[第31節の三切断](../papers/sections/compact-chow-open.tex) では共通零点が有限にならない集合の余次元、特異曲面から来る因子の多重次数と重複度、非被約交叉での正則列と長さを点検した。[命題31.3](../papers/sections/compact-chow-family.tex) では前向きの短い差だけで決まる積、二次の境界射を旧制限で検出できる部分、ベクトル束の行列式を調べた。[定理31.4](../papers/sections/compact-chow-test.tex) は高さ零の十対象を固定してから冪を選び直す。新しい高さでの210組の次数集中は仮定である。この論証のうち、開集合の余次元、次数別の境界射と判定の依存関係を別担当も点検した。

[同じ高さでの表](../papers/sections/compact-chow-table.tex) では星状細分を固定し、扇の隣接関係、狭義変換の切断の定数性、単項式の貼り合わせを点検した。異なる全90組の大域切断の個数を別担当とも照合した。指標 $12,34$ での四重積は $-24$ であり、別の解消を使う第27節以前の例の $10$ と区別した。式(194)は鏡側の計算で、式(193)が実際に成立することを確認したわけではない。

[三切断の検算](../verification/verify_chow_triples.py) では、十曲面の次数を指標の主因子で再計算し、既存の固定点局所化と一致した。式(194)の90組の格子点を数え、各四重積から計算したEuler数が順逆の個数の和になることを検査した。基準偏極3通りと冪指数1–8で行列式の位数、射影三空間とFermat五次で次数1–5の三切断のKoszul微分と余核を検査した。700組と300組、210組と90組の内訳と、仮定した次元式の整数例637通りを照合した。族の上での同型の構成とFloer演算の決定は含まない。

[第30節の整数格子](../papers/sections/compact-shear-lattice.tex) では根基を除いた階数32の商の単模性と、根基内での半分の旧格子の指数5を点検した。[定理30.3と系30.4](../papers/sections/compact-shear-group.tex) では二乗の像の正規性、根基への写像とその核、通約可能な格子の間の冪の選択を確認した。旧部分上で一致する二つの等長変換の可換性は仮定しない。[補正後の移送](../papers/sections/compact-shear-correction.tex) では二周期的な末尾の打ち切りと符号を、[鏡の交代空間](../papers/sections/compact-shear-mirror.tex) では三重交叉の係数と根基を除く商での作用を点検した。

[二つの屋根](../papers/sections/compact-shear-roof.tex) では同時に取ったfiberとconeの関係、[管の持ち上げ](../papers/sections/compact-shear-modtwo.tex) では移送和による曖昧さ、直径の交叉と節点での二球面・三球面の対応を確認した。[高さ零](../papers/sections/compact-shear-parity.tex) の法二からの三段の補正と [定理30.12](../papers/sections/compact-shear-height.tex) の固定点の行列、全ての高さでの誤差の符号と三次差分を点検した。共通冪の具体値、Floer射の次数別消滅、旧制限写像の階数は得ていない。

[整数変換の検算](../verification/verify_shear_height.py) は法二の幾何的対応を入力とし、交代格子の例で中心項を含む積、45組の指定と交叉の消去を照合した。$h=8$ で63回の変更により交叉が64で割れ、その後の整数変換で交叉が零、商の独立性を検出する行列が $8I_{10}$ となる。$h=256$ の例も検算した。式(186)の固有値は $-4,-2,4$ が順に1,4,5個、行列式は $-65536$ である。この検算は幾何的なループの実現、群の有限指数性、または高次積の計算を含まない。

[第29節の反不変格子](../papers/sections/compact-deck-lattice.tex) は符号 $(20,65)$、判別群 $(\mathbb Z/2)^{53}$ である。[整数生成](../papers/sections/compact-deck-vanishing.tex) では無限遠を除いた族の全空間と135本の消滅円板を用いた。[局所模型](../papers/sections/compact-deck-local.tex) で16個の節点を分離し、[反射群の同定](../papers/sections/compact-deck-group.tex) では局所格子中の六元と、全ての平方 $-2$ の根を要する部分格子の範囲、向きの符号を点検した。[定理29.7](../papers/sections/compact-deck-height.tex) では旧側と新しい反不変格子の判別群上の作用、歪随伴作用素と二次式の係数を比較した。高さを与える線束の四乗は、平滑化の基底変更ではない。

[系29.8](../papers/sections/compact-deck-excess.tex) では同一の小円が二次切断で鏡映、三次元の被覆では交代形式の変換を与える点、二乗での重み一の偶奇、両向きの次元の上界を点検した。[定理29.9・系29.10](../papers/sections/compact-deck-test.tex) では商の双対の次数 $3-j$、周期射の冪と標準の $t$ 構造の直交性、零次での特異圏の像を点検した。210組では順方向が零次、逆方向が二次、90組では順方向だけが次数 $-1$ で単射、それ未満で同型を要する。実際の制限写像は未計算であり、条件を実現する持ち上げは得ていない。

[第29節の検算](../verification/verify_deck_height.py) で二進の6,144通りの初期解と一段の持ち上げ、局所格子の行列式16と慣性指数 $(2,14)$、六元のGram行列、判別形式の符号、十個の平方 $-4$ の原始類と可除度二を確認した。第27節の扇の1,250枚の壁で凸性を確認し、125個の固定点で局所化して十辺の次数と100組のHilbert多項式の係数を計算した。定数項は差集合の交叉式とTodd類で照合した。第17節とは解消が異なり、100成分中66成分が異なる。第27節の旧赤道十個のGram行列の慣性指数は $(3,4,3)$ である。これらの数値と別に選んだ三組の辺の重みで指数写像と高さの交叉、冪零部分の階数20・10を検算した。248個の次数付き写像と転置で式(162)の次数と上下限を検査した。消滅格子に関する引用定理、幾何的な移送、補正前のFloer演算の検証はこの計算に含まない。

[第28節の四項複体](../papers/sections/compact-outer-four.tex) では短い範囲だけでの積の復元、一般三切断の共通零点の近傍での局所自由性、旧直和因子の補の消滅、等しい高さでの射を共通零点で検出する箇所を点検した。[外側への制限](../papers/sections/compact-outer-restriction.tex) では第二変数が固有の場合の導来加群の双対と一般の第二変数に対する巻数一の作用を区別した。

[三項複体](../papers/sections/compact-outer-complex.tex) と [有限判定](../papers/sections/compact-outer-test.tex) では、右端を零次とするshift、旧制限での零ホモトピー、二度のconeと三次元双対性での端の次数、式(136)の三入力の次数を点検した。210組と90組の消滅は定理27.13の条件に同値で、適用には第27節までの旧比較と十分高い共通冪を要する。一般のコンパクトHMSの必要条件ではない。

[境界交叉](../papers/sections/compact-outer-boundary.tex) と [移送の必要条件](../papers/sections/compact-outer-height.tex) では、管の差を取る向き、移送後の旧端点の基本類の検出、二枚の交叉の和と差、三次差分の消滅と交叉形式の符号数を点検した。[持ち上げの変更](../papers/sections/compact-outer-monodromy.tex) では根基を持つ交叉空間での稠密性と、一つの共役類の選択で700組全ての一次係数を非零にする議論を用いた。これは消滅を破る例を与える。消滅を満たす共通の持ち上げは未構成である。

[第28節の検算](../verification/verify_outer_complex.py) では三頂点の代数の積から微分を作り、二乗零と双対性、係数を変えた36対での第二頁、自己対のEuler数2と次数、三切断のKoszul複体の二行を確認した。700組から300組への添字の制限、二つの台の辺の分割、十辺の行列の行列式 $-192$ を検算し、二例の正の重みで差分前後のGram行列の慣性指数 $(20,10,0)$ を確認した。幾何的な異なる高さ間の射、三入力の値や消滅条件そのものの検証は含まない。

[主稿第27節の窓の移動](../papers/sections/compact-star-window.tex) では、単位のconeと余捻りを対角核の標準濾過から計算した。随伴の合成の直和分解は仮定しない。[例外列での分解](../papers/sections/compact-star-factor.tex) では右端からの消去の順序、基底線型な三角の特殊化、[曲面上の例外列と節点](../papers/sections/compact-star-nodes.tex) では葉から和への半直交性と特殊fiberの生成を点検した。全空間での線型構造を忘れた二つの同値の比較には第25節の剛性を使う。

[星状細分の検算](../verification/verify_star_windows.py) では、120段の原始関係、安定化群と剛化後の位数、各辺の商格子での扇、曲線を移すKoszul複体の次数、125本の半直線、625個の単模錐、10個の共通面、五つのNewton分割を検査した。論文IIの証明書との共通の極大錐数は座標順に9・1・1・1・1である。射影性は[補題27.4](../papers/sections/compact-star-fan.tex) で各段の高さを選べることから従う。検算には関手の同定や層の軌道の判定は含まれない。

[第27節の同時実現](../papers/sections/compact-star-transport.tex) では全空間での点と曲線の像、特異圏に移した後の作用と補集合のシフト、旧対象との二つのconeを区別した。[混合射の判定](../papers/sections/compact-star-mixed.tex) では長さ一の解消による次数境界、引き戻しの完全列、逆向きの両側barの双対と旧加群への制限、交叉対によるEuler数、共通の持ち上げの冪を使う箇所を点検した。補正後の対象が埋め込み型であることは用いない。式(123)の源の700組の消滅条件は未証明である。隣り合う100組では逆向きの三次も含む。

[主稿第26節の整数格子](../papers/sections/compact-point-reflections.tex)では冪等完備化前のVerdier商を使う。旧球面の交叉形式の階数204の単模な直和因子を除き、数値群への全射の核が零になることを点検した。指標の差の式で51点の等方ベクトルとの直交性と連結性を確かめた。本文の漸化式では最後の三係数が97926、−1156、5となり、整数消去と同じ行列式を得た。二つの双曲平面での行・列の操作、零行列から始める場合、判別式5を使った整除性を確認した。[線束の作用](../papers/sections/compact-point-heights.tex)については、台の次元による消滅、五成分の交叉行列の符号と階数、等方基底の整数上での拡張、四段の変換を点検した。系26.6は特異圏の整数類についての同時実現である。

[対象の判定](../papers/sections/compact-point-detection.tex)では中心の二次の射が全空間へ単射になる指標差、四次の積の冪零性、補集合による完全対の生成系からの延長、偶数次数の安定範囲を確認した。命題26.9では一周目の拡大が特異圏でも分裂しないので、二周目の三角の最初の射を射影と合成すると非単元になる。このことから、第三の点の剰余体からの射を偶奇別に計算した。式(108)の一般の語での非零性は仮定できない。第27節では移送の選び方を変えて八十組の同型を直接示した。

本文の51個の指標を[第26節の検算](../verification/verify_point_reflections.py)の表と照合した。この検算で52次のGram行列の行列式5、反射とEichler変換の恒等式2652件、二つの双曲平面、外積基底の補集合2000件、二周の例の全空間での次数1500件を検査した。これらの有限計算は関手の同定や式(108)の一般的な非零性を扱わない。

[主稿第25節](../papers/sections/compact-point-component.tex)では星状細分の最初の壁で選ぶ指標の範囲、剰余体の複体を制限する両側での微分、追加の壁で保つ単項式を確認した。[成分の球面捻り](../papers/sections/compact-component-twists.tex)が構造層を保つ条件と、[一列の両端](../papers/sections/compact-single-root.tex)の写像からシフトを定める箇所を点検した。ここでは指定ごとに旧比較を選ぶ。

[節点の移送](../papers/sections/compact-meridian-action.tex)の向き、[対のループの持ち上げ](../papers/sections/compact-pair-loops.tex)で保存するデータ、[回転](../papers/sections/compact-rotation-action.tex)の五本目の錐の次数を点検した。[点に台を持つ商](../papers/sections/compact-point-ideals.tex)を一層ずつ増やす逆捻りでは、全空間の射を用いる。命題25.13のEuler対は特異圏で取り、比較の選択を固定したまま二つの高さを同時に実現する際の制約を与える。この制約の対象は定理25.12の有限族と記載した補正である。

[定理25.14](../papers/sections/compact-marked-chain.tex)ではグラフの通過順、補助超平面による交点数の計算、同じ両端を持つ列への定理14.19の適用を調べた。中心で右直交に残る対象と、一般fiberでの生成を区別した。複数の列を同時に比較する際の混合射は未決定である。

[第25節の検算](../verification/verify_point_component.py)では星状細分の順序24通り、面15個、成分和30個、指標を含む商21875個、一方向の延長444通りを検査した。共通の指標を除いたEuler対3828125組で絶対値の上界2を確認した。さらに $2\le d\le50$ で列内の添字の組22099通りを検査した。これらの検算は移送の幾何や関手の同定を証明するものではない。

[主稿第22節](../papers/sections/compact-proper-deformation.tex)では球面上での障害類の検出、旧部分に制限したときの最初の非零次数とパラメータの規格化を検討した。[二次の判定](../papers/sections/compact-meridian-lifts.tex)で二回の錐を取る順序、次数のずれ、旧部分を経由する射の像を区別し、[鏡の二周期分解](../papers/sections/compact-lift-mirror.tex)と照合した。[消滅円板](../papers/sections/compact-thimble-skyscraper.tex)の旧制限で一つの端にのみ射が残ることを確認した。所定の旧制限と式(78)を同時に満たす八十対象の幾何的構成は残る。

[主稿第23節](../papers/sections/compact-lift-generation.tex)では円板の境界での原始形式の変更、[節点の内側の巻数と次数](../papers/sections/compact-lift-inner.tex)、[巡回被覆の節点の数と降下](../papers/sections/compact-lift-pencil.tex)、[共通のWeinstein構造](../papers/sections/compact-lift-lefschetz.tex)の指数と切断面での符号を点検した。補題23.8では特殊fiberでの生成から商での $q$ の可逆性を得た後に一般fiberを用いる。定理23.9の小相対圏での生成と、旧比較を延ばす全忠実関手を要する鏡の全空間との同値を区別した。第5–7節に依存する解析と第18–31節の一連の証明の独立検証は完了していない。

[主稿第24節](../papers/sections/compact-root-grothendieck.tex)の計算では旧交叉の整数関係、自由加群を加えた後の同型、同変構造を忘れる前後でのEuler対の像を区別した。[整数群の検算](../verification/verify_root_grothendieck.py)では六つの三次小行列の行列式、縮約と $2\le d\le8$ の階数を検査した。二次の同変群の階数は681、通常の群の階数は341である。

[射と節点の検算](../verification/verify_meridian_lifts.py)では局所単項式40500件、二回の錐における次元と階数の組134112件、固定点の52指標のGram行列式5、$2\le d\le100$ の節点数を検査した。二次の被覆では850点になる。検算は実際のFloer微分や積、関手の全忠実性を判定するものではない。

[主稿第19節](../papers/sections/compact-meridian.tex) では [商の対角](../papers/sections/compact-meridian-period.tex) の両側bar、三次元双対性の次数、商の次数零の上界と高次数の次元、自然変換の冪零因子の消去を点検した。旧部分からの射をViterbo制限で計算する段階と、巡回被覆の各シートを直和因子なしで持ち上げる段階を分けた。[補題19.6](../papers/sections/compact-meridian-basis.tex) は有限群商の辺の各指標を数え、頂点和で三生成元を消去する。命題19.8では $B=C[-1]$ とおき、$L$ の最小自己射次数が $n$ なら $B$ では $n-1$ であること、次数 $-1$ の標準射の合成、例19.9では全空間上の因子の係数を確認した。所定の旧制限を持ち、混合射の条件も満たす全指標の持ち上げの同時構成は残る。

[主稿第20節](../papers/sections/compact-singular-replacement.tex) では、旧部分を経由する二つの導来テンソル積、屋根の置換、全空間での自己射の次数 $0,4$ と反対の重みへの次数 $1,3$、二周期作用の単射性、補正後の射の核と余核を点検した。[一つの消滅円板の構成](../papers/sections/compact-thimble-branch.tex) では、旧領域の外の原始関数の寄与を両端のシートから消去することと、円板を一度だけ使う制限Yoneda加群の比較を検討した。任意の指定された旧球面についての一交点の実現や特異圏での同型は、第20節だけからは従わない。

[旧端点の直交の検算](../verification/verify_tube_orthogonal.py) は [補題20.3・定理20.4](../papers/sections/compact-tube-orthogonal.tex) の90組と435対を列挙し、四元の直交部分集合が8個、五元以上が零であることを確認した。[指標別の検算](../verification/verify_character_euler.py) は補題19.6で150個の辺の類の関係に単元ピボット37個、旧Euler行列で204個を確認した。$2\le d\le8$ では [固定部分のEuler数](../papers/sections/compact-character-fixed.tex) と [交叉形式の余核](../papers/sections/compact-character-lattice.tex) の数値、根の指数の差による計算を確認した。二次では固定部分のEuler数340、余核の二元巡回因子136個である。被覆の全交点の幾何的計算やHMSの形式検証ではない。

[主稿第18節](../papers/sections/compact-proper-generation.tex) では、(a), (b)から左右の加群を復元する塔のshiftの向き、定理18.3での次数二の前合成と逆極限の一次項、系18.4の冪等完備性を点検した。命題18.5は第5節のclosed–open写像と相対一次類の比較を二球面に使う。定理18.6では、局所的にperfectな部分へのHochschild制限が同型になり、次数零が一次元となることを使う。系18.8の出発点は旧比較を保つ全忠実関手であり、その存在自体を導いたものではない。

[命題18.7](../papers/sections/compact-proper-cover.tex) では留数形式の重み $-d$、一周のshift $[2d]$、追加handleで閉じたcocoreへの三角、制限後の二つのlinking disk、被覆の終点のシートを固定した積の分解を点検した。文献との関係は [文献調査](literature-review.md#局所的にperfectな対象と完全交叉被覆) に記す。GPSの停止付き圏と巻き付けの比較、向きの整合性、第5–7節の解析的議論は独立の検証が望まれる。

[命題18.9の検算](../verification/verify_proper_cover.py) では、$1\le d\le100$ について射影的完全交叉のChern数を計算し、被覆のEuler数と、臨界点数の最上Chern数と全空間から一般fiberを引いたEuler数の一致を確認した。$d=2$ で一般fiberは $-680$、全空間は $2730$、臨界点は3410個である。臨界点の非退化性、次数付き同位、円板の計数、関手の全忠実性は検算の対象外である。

[主稿定理16.1–系16.4](../papers/sections/compact-root-defect.tex) で $s-\Theta$ の行列分解、$t$ 倍で移る周期項、中心の内部Homと剰余の差を点検した。[検算](../verification/verify_root_defect.py) では $2\le d\le5$、局所成分数1–4について、重み・二指標・各指数の零か正かを合わせた36,560,160通りを、成分の対称性と正の指数の寄与を使ってまとめ、境界行列の階数と閉弧の共通部分を照合した。二次の偶奇の台、四切断の帰納の添字（高さ7–32、負の捻りの添字3–32）、1–10乗のKoszul複体の交代和も確認した。

[主稿補題16.5–系16.11](../papers/sections/compact-root-ladder.tex) では商での分数表示、次数三の格子と $d_4$ の始域・終域、八つの捻りからの帰納、重みを一周させる積、旧四対象での切断の作用を点検した。特に負の捻りでは最初の余核の一段前も必要なので $b\ge2$ とした。[例16.12–系16.14](../papers/sections/compact-root-kernel.tex) は二次での取り替えと指標ごとの関手を仮定した別判定である。定理16.15は対角の三角の加群への作用と、周囲の圏の固有性による冪零性を使う。系16.16で全ての球面を含むという結論は旧比較を保つ全忠実関手を仮定する。この仮定から直交因子を除くのが系18.8である。80ラベルは未構成である。

[主稿定理17.1–系17.3](../papers/sections/compact-tube-form.tex) では次数三の双対性と有限長の符号、coneの自己対2、原始格子の判別式5、基底変更による長さの倍率を点検した。[命題17.4–系17.8](../papers/sections/compact-double-transport.tex) では種数16の曲線と原始部分の次元から $32+52=84$、反不変部分全体で $256+84=340$ となること、交叉数と二指標のEuler数の係数、個別移送の指数差を確認した。任意の移送の分類や、根の指標との同定を含まない。これらの論理点検・有限検算はFloer円板の解析的基礎や高次切断のHMS全体の独立な検証を与えない。

[主稿補題14.15–定理14.19](../papers/sections/compact-endpoint-trace.tex) では、旧変数の上での形式化、ねじれた係数の可縮性、shuffle鎖の符号と全列への制限、旧部分の一次類とtraceを用いる二段階を点検した。Ganatraのcompact exact圏の入力は [文献調査](literature-review.md#旧部分への貼り合わせと有限次数の根) に記す。両端の対象そのものの同定は未完である。

[定理14.20](../papers/sections/compact-sphere-tree.tex) では正の球冠の個数、実際の計量での襟の調整、異なる二枝の臨界点、二切断の巻数の符号、最短路の積を点検した。[補題14.21・命題14.22](../papers/sections/compact-endpoint-obstruction.tex) ではRiemann–Rochの偶数次の係数とtorsionによる次元の増加、共通の対数を使える範囲を検査した。[有限検算](../verification/verify_endpoint_obstruction.py) では $m=2,4,6$ でshuffle 15、495、18,564項の境界が消え、係数3、5、7を得た。木の積9,261通りと結合性194,481通り、五次の局所125錐を用いた交叉数 $10,-4,-4$ とExt全次元の下界 $10,8,8$ を検査した。Floer曲線の数値計算ではない。

[定理15.1](../papers/sections/compact-root-tilting.tex) の半開区間の共通点、八面体での負のリンク、有限大域次元と相対双対性による生成、各 $s^n=0$ での生成の保存を確認した。[定理15.5–15.8](../papers/sections/compact-root-windows.tex) では $s$ 倍による直和因子の移動、四重点で使う指標、曲率付き変形を延ばす向き、旧比較で変数の全係数を決めるための中心の同型を点検した。全忠実関手の存在は未証明であり、一般fiberの比較には第6・7・9・12節の入力を使う。

[根線束の検算](../verification/verify_root_windows.py) で $d=2,\ldots,6$ の指標の被覆、一座標の積12,200通りと三重積376,760通り、二次の部分集合961対で旧式との一致を確認した。$2\le d\le5$ の局所四成分までで、指標と単位八面体の3,256対中441対だけに一つの対角で欠損があった。$m_i\in\{-1,0,1\}$、$0\le a<d$ で7,964,250通りの符号を検査し、重複を除いた60,850複体が全て空か一点に強く崩壊する。一般の文字に対する証明は本文の補題15.2・15.3による。

[主稿第14節](../papers/sections/compact-chain-formality.tex) では、両側解像の二つの係数、導来traceの次数の変化、余鎖に戻す前に双対を取る手順、中心で形式性を保つ帰納を別担当とも点検した。二次の [生成系と非生成の例](../papers/sections/compact-cap-window.tex) では四重点上の二方向のKoszul完全列、三重開交叉上の例外曲線と非零の右直交を確認した。非連続な部分集合の列では順序を変えたときの共通細分の例外因子と、射の比較の余核の非輪状性を調べた。

[混合射](../papers/sections/compact-chain-mixed.tex) は絶対側の共通の重み模型、二群への分解、直像の文字条件、graph両側加群による貼り合わせを別担当とも照合した。小相対側での一列内部の形式性と、絶対側での旧対象を含む合成を区別する。[二次の生成代数](../papers/sections/compact-cap-algebra.tex) は負の頂点の複体の可縮性と $\pi_*$ による有理関数の積を使う。[球面の格子](../papers/sections/compact-sphere-span.tex) は符号を除く共役性、法素数での単射、原始性を用いた最大公約数、meridianの留数を点検した。中間ホモロジーの生成は圏の分裂生成を意味しない。両端での旧同値との両立、複数の列のA側での実現、解析的証明全体の正式検証は含まない。

[第14節の有限検算](../verification/verify_chain_formality.py) で $d=2,\ldots,8$ の両側作用15,316通り、長さ12までの対角解像3,360ブロックとtraceの840基底を確認した。二次の四面体の150制限中20件が壁を横断し、連続区間の横断は零だった。負の頂点の非空な161複体と符号1,568通りを検査した。$2\le d\le32$ で混合射の指数34,720通りと直像の閾値を照合した。有限範囲での等式の確認と一般証明は区別する。

[主稿第12節](../papers/sections/compact-subdivision.tex) では正規化blow-upの局所格子、構造層の直像、相対Koszul複体による生成、二つの相対モノイドと四切断の標点、無標点の帯、基底変更の根と一般点での生成を点検した。第6・7節の解析的入力の精査は残る。[球面の列](../papers/sections/compact-graph-chain.tex) について、極間の巻数、隣接する往復の係数の位数、交点の重みと多変数の一次類を調べた。線束の列と同定したのは列内の次数付き圏である。旧対象を含む高次積を比較したものではない。

[主稿第13節](../papers/sections/compact-subdivision-hh.tex) の商と横断錐のEuler数、Clemens–Schmid列の添字、通常の形式と対数形式の表、導来外冪で残り得る二つの微分と全次数の次元は別担当の計算とも照合した。さらに [環構造](../papers/sections/compact-subdivision-cup.tex) について、対角の余剰交叉からの完全列、グラフ上での完全対、分岐の指標と再細分での次数三の全射性を点検した。とくに $d=2$ では指標だけで次数三同士の積を消すことはできない。環同型は中心のHMSを証明しない。

[有限検算](../verification/verify_period_subdivision.py) で $d=1,\ldots,6$ の各面の単模性・細分の整合性、双対複体の全リンク、凸な持ち上げ、局所指標、列の積の指数・結合則・制限次数・階差のEuler対を検査した。導来HKRの表とGysinの式から別々に表現環係数の分子を作り、全係数を比較した。二次の面数は $(15,55,80,40)$、中心のEuler数は340、次数四の次元は138である。有限例から一般の正則性、生成や圏同値を推定していない。

[主稿第11節](../papers/sections/compact-periods.tex) では、線型項の代数群の安定像、内共役の持ち上げ、有限局所環上の望遠鏡と還元の両立、同一ラベルの節点と長い帯を切った相対円板、標点の合流を排除する合同式を点検した。異なる台の射のコホモロジーの平坦性は不要である。一般判定の仮定は中心での生成と定理3.18の鎖であり、系11.5で第5節を使う場合と区別する。

五次の滑らかな高次切断については、実五次の球面成分、グラフの一次変分、極間の閉路の巻数、局所系の作用、対の移送、二項積の交点数差を別担当と検討した。定理11.8は共通の近傍で指標が自明な有限族に対する非生成である。定理11.11では、二球面への制限が一次類を検出すること、曲率を許した生成部分からの延長、線束族と球面の持ち上げ、一般鏡での右随伴、分岐次数を入れた変数変換の一意性を点検した。高次切断での中心のHMSは仮定である。解析的比較全体の独立検証、形式証明、新規性の確認は含まない。

[有限検算](../verification/verify_absolute_ordered.py) では $d=2,\ldots,6$ で法 $q^d$ の二項複体の可縮対の消去と線型項の逆を検査した。$d=1,\ldots,10$ の円分多項式で1770組の指数と逆・合成を含む60本の級数を $4d+1$ 次まで照合した。五次の切断の $b_2$ を $d=1,\ldots,30$ で随伴公式とKoszul解像・Noether公式の両方から検算し、最初の二値53・138を得た。最初の非零変形が $q^d$ のときの代入の対数は42通りで $n+d-1$ 次の項を確認した。smoothing 11/11、all 86/86 に成功。幾何的な円板の個数や生成の証明は検算の対象外。

[主稿補題10.10–系10.15](../papers/sections/compact-supports.tex) では、零入力を含む重みの帰納、解の挿入後の単位、生成部分への制限の核での補正、単位を補う前後の比較を点検した。AFOOO の標準模型からの関手は、異なる台では線型項が恒等、同一台では法 $q$ で調和代表の包含となるため、cone の収縮を持ち上げる。追加の台について一次の有標点多角形を比較する必要がないこと、一般位置、spin の輸送、Liouville 流の延長、各解の付値に応じた持ち上げを別担当と検討した。有限族ごとの形式的な比較から同一の体上の比較を取るには、生成球面を固定する自己同値の有限性と各台での本質像の条件を用いた。第6・7節の解析的入力の独立検証はなお残る。

[曲率と自己同値の検算](../verification/verify_absolute_ordered.py) では $2n+k-1$ の加法性を29260挿入（うち零入力2310）で、正付値の零入力を含むbar写像の逆と余積条件を空語を含む15語で法 $q^4$ まで検査した。非零曲率を持つ次数付き行列環で、6次までの交換子54件と変数代入を含む解の式108件（うち解36件）を照合した。四例の $P_n,Q_n$ に共通の格子で正方形864・780・756・688個を使い、木の外の矢513・476・540・496本の倍率を整数係数の単元で消去した。検算は高次積の非零性や解析的比較の検証を含まない。smoothing 11/11、all 86/86 に成功。

[主稿第10節](../papers/sections/compact-two.tex) で、同じ変数変換の有限族への拡張、二項積の自己同型、内部次数と入力数、二つの重みによる帰納、単元の根、原点の接写像を使う規格化を点検した。各因子のSerre関手の周期、両側加群としての復元、traceの先頭が双対の部分複体からの全射と非零性を区別した。非零性にはFrobenius双対と一次元性が要る。最小性は指定した極小模型で入力数順に対象を保つ関手の式を課すときのもの。

[鎖の検算](../verification/verify_diagonal_generation.py) では長さ17・20・26・32、内部次数18・21・27・33で先頭と巡回項を含む二項積の境界を整数上で検算した。四例の $Q_n$ では各一語、相異なる頂点数は順に17・20・26・32で、長さ二以上の真部分列で出力可能な窓は全て零件。元の道代数を使う五次と二重八次は13824・46656語を展開し、62208・279936組の相殺を確認した。鎖が境界でないことは計算の対象外。[復元式の検算](../verification/verify_absolute_ordered.py) は $U^m$ を掛け戻した二次までの恒等式と、両側独立の単元倍で各三通りの有理数例を確認した。実際のFukaya演算も四例の二次係数の数値も未計算である。

補題10.7の相対立方鎖と多重barの符号、部分複体の共通部分の縮約、非零な最高次元セルの上端による非境界性、命題10.8の共役の係数 $1/2$ と局所解の独立性を点検した。[鎖の検算](../verification/verify_diagonal_generation.py) は $\ell=2,3$、$1\le n\le9$ で1469セル・2782面の符号を検算。$\ell\le n$ の15組では相対境界行列の積が零であること、有理数上でホモロジーが次数 $\ell-1$ の一本であること、指定鎖の列を追加すると階数が一増すことを確認した。

四例の低い方の鎖は16頂点・120語または27頂点・2520語で、非零境界項480項（巡回96項）または15120項（巡回1890項）が整数上で相殺した。定理10.9では高い方の語を分割した閉路が、順に37・37・58・61枚の向き付き正方形の境界であることと、頂点集合の大きさ58・64・92・96を検算。これは部分圏で基底をそろえる組合せの検査であり、生成や実際のFloer演算の検証ではない。

[定理9.11と系9.12](../papers/sections/compact-global.tex) は、特殊fiberの $HH^1=0$ と非零の一次類を使う。半線型自己同型の冪単部分が基底の冪単な変換を保つこと、係数微分を引いた対数が線型になること、原始元の零入力を許して全長のHochschild複体で逐次消去することを別担当とも確認した。有限アフィン線型系の安定像で有限長を取り、一次係数の可能性には一次の有限代数群表示の微分を使う。規格化後の変数の一意性が対象で、比較関手の一意性や変数の恒等性は含まない。

命題9.14で二項積の双対化の符号、相対bar、特殊fiberから各精度への消滅、入力数 $d$ の差を入力数 $d-1$ の関手成分で消す帰納を点検した。別担当も次数と一周期の数値を独立に照合した。[長さの検算](../verification/verify_diagonal_generation.py) では32通りの偶奇と各周期を検査し、$f(l)\le0$ の正の候補が順に $\{1,2,6\},\{1,2,7\},\{1,2,3,9\},\{1,2,3,11\}$ で、$L=17,20,26,32$ を得た。この上界計算単独では最小性は従わない。

[補題6.5](../papers/sections/compact-coordinate.tex) と [定理8.5](../papers/sections/compact-stack.tex) の移送では、一枚の $D$ と三枚の $mD$ 類は $m>1$ でPS Definition 1.1を満たさない。$D$ を別に保ち $mD$ 類四枚を取るよう修正した。凸なレベルの共通選択、相対類、随伴次数の二重化、分割点での補助系の比較、全次数でのboundingを点検した。[第7節](../papers/sections/compact-absolute.tex) は別担当と局所変分、補助標点の極限、向きの規約を原典と比較した。内部の長い円筒での曲率、同じ切断に付く二標点の局所交点数、CF摂動の分割、逆capの境界条件を明記した。全ての解析的細部の外部検証には至っていない。

座標因子の検算で相対類の符号と補助因子の枚数を204通り調べ、混合した12組の不適合を確認した。絶対圏の検算では二つの有理独立な面積を使うモノイドで264元・16,542個の和を調べた。例9.13で複比を記号計算し、$1\le n\le8$ の式(9)で係数行列の階数 $7(n+1)$ と拡大行列の階数 $7(n+1)+1$ を確認した。$2\le n\le8$ の半線型作用素でJordan分解後の係数微分を引いた線型性も確認した。四例の幾何的な積や $\chi$ の数値を計算する検査ではない。

[主稿第9節](../papers/sections/compact-global.tex) の補題9.1では有限bar長での付値評価と形式自然変換の構成、有限線型系の階数と例外点、安定像の逆極限を点検した。形式解をそのまま特殊化しない。補題9.3では一般fiberのグラフ間の一次Extの消滅を、補題9.4・9.6・9.7では組全体を動かす横断性、球面上の正付値ゲージ、順序が有向でなくても有限部分複体を縮める方法を確認した。剛性と余終性は別担当も独立に点検した。定理9.8は各台の全解の本質像を取り直す。比較ごとの自然同型が高次の整合性を自動的に満たすとの仮定は置かない。系9.9では固定した大域対象を表す解を使う。定理9.10の実数指数の係数変更では付値の有界区間ごとの有限性と逆写像を確認した。

[主稿第7節](../papers/sections/compact-absolute.tex) 補題7.1は、生成に使う評価の次数と自己Cardyの適用範囲を別担当と点検した。四例では、拡大全体に横断的なコピーを先に選び、コピー側の単位を使って誘導加群から各対象へ分裂を与える別証にした。打切りを外しても二つのbarの交換が擬同型であることを確認した。命題7.5ではAFOOOの定数三角形の摂動依存性を考慮し、零面積の二入力以上のホモトピー項を許した。第6・7節の正則性、標点の極限、向きと作用の解析的比較を含む全過程の独立検証は未完了である。非自明な定数接続やはめ込みを許す相対braneの比較、付値環上で全対象を同一の摂動により扱う構成、二次以降の座標の一致、一般の最大退化に対する貼り合わせも含まない。

[補題9.15–命題9.18](../papers/sections/compact-global.tex) で制限と逆時間輸送、局所的な移動の台の外にある生成系の選択、Hamiltonianの部分和の流れとgrading、二つの生成系を使った比較の独立性を点検した。局所移動と解のラベルの扱いは別担当とも照合した。任意の比較の整合性や個別の解の経路独立性を仮定しない。面積の相対格子評価、自己交点の次数一の項、対角標点で異なる接続を使う場合の平行移動の位置とHermite随伴を点検した。原典のKuranishi構造や区間上の仮想鎖の一般構成の再証明は含まない。

[絶対圏の検算](../verification/verify_absolute_ordered.py) でbar長5までの補間の係数459個、非有向な60族の例で上位順序の合計264頂点・424本の狭義の辺に対する共通の組による縮約、負数を含む五つの有理指数での二方向の逆写像と乗法性を12次まで検算した。零面積の二入力項と正付値の一入力項を含むbar輸送では、空語を含めた63語で法 $q^4$ の逆写像と余積条件を有理数で照合した。七点上の互換の例で、固定する二点組を選べる76,356通りと、余点不足の5,670通りを区別した。smoothing 11/11、all 86/86 に成功。有限検算は無限級数の収束や圏の比較の証明を代替しない。

[主稿第8節](../papers/sections/compact-stack.tex) の定理8.1は、有限群商で相対対角の引き戻しの各cohomologyが有限であること、各精度での長さ短縮、固定した複体のtorsionによる精度損失、Krullの共通部分と一般fiberでのグラフの双対性を別担当とも点検した。全空間が正則であること、一般点での自由作用、対角の恒等射に対応する整係数の類の法 $t$ での非消滅は要求しない。補題8.2で被覆上の持ち上げのtorsorと線型化の二次障害を区別した。補題8.3の非特異なトーリック細分は固定点を除いた開集合で用いる。命題8.4の指数二を含む中心の同値には [文献調査](literature-review.md) の定理文を用い、その証明中の制限を記した。定理8.5の絶対圏は横断的有限族での主張であり、第6・7節の幾何的比較も引き継ぐ。

命題8.6は指数二に対する別証である。変形分類のtilting対象、非恒等元の法行列式と追加の双対変数、十次の平方完成、特異点の自由軌道と通常二重点の対角解像、二乗への射影でのmatching pathを照合した。四例で最大対角群の共通指標の核をそれぞれ625・648・1024・1000元について列挙した。LU22 (3.12)–(3.13) の次数二で恒等元以外の寄与はなく、残る $x_0$ の指数は $(1,5),(1,6),(2,8),(2,10)$。対数Hessianの行列式を $P'^4$ で割った値は125・108・128・100である。有限検算は引用定理やmatching sphereの幾何の形式検証を含まない。

六次・十次で [長さの検算](../verification/verify_diagonal_generation.py) は最大の双対因子数19・31と上界60・96を確認した。[座標の検算](../verification/verify_coordinate_word.py) は被覆群位数648・1000、鏡の群の全108・100元で五つの道と平滑化項の指標、一次補正の消滅、各224・352通りの内側と外側の完全項、閉じた列の1820・7084件を検査した。[順序付き列](../verification/verify_absolute_ordered.py) は前向き21・55組、次数判定15309・3247695件と規格化を検査した。四例での拡張後に smoothing 11/11、all 86/86が成功した。これは鎖の上界の最小性、円板数の非消滅、符号の幾何的比較、一般の中心の同値を検証する計算ではない。

[主稿第7節](../papers/sections/compact-absolute.tex) の定理7.11は、二例についてAFOOOの横断的有限族の絶対圏を扱う。補題7.1の自己Cardy、定理7.2の中心の条件、補題7.3の望遠鏡、補題7.4の前向きの完全項を点検した。命題7.5では面積モノイド、重みの保存と法 $q$ の三角性を示した。定理7.6の二入力に対して、補題7.7–7.8でPerrierの分解と局所変分、標点極限で同一の境界条件を持つ長いstripの排除、有限段階とCF摂動の局所次数、命題7.10で並進を含む向きの線の比較を論証した。特にこれらは原稿での証明で、独立の査読や形式検証を経ていない。系7.12は可逆な変数変換までの比較。補題7.13–定理7.15では、望遠鏡の単位での正規化、極小模型の関手方程式、有限の範囲で因子の近傍を固定し直す手順、参照データで先頭の列だけに課す追加因子の条件、可算な多項式系を点検した。中心の同定を選んだ上での一次までの一致である。高次の変数の一致、全対象を保つ自然な関手、一般の最大退化からの貼り合わせは含まない。

[順序付きコピーの検算](../verification/verify_absolute_ordered.py) は、五次と二重八次の前向きの組15・36組、各頂点のshiftを $-1,0,1$ とした次数判定3645・236196件、面積補正の相殺、アリティ12までの正規化後の二頂点の符号方程式を検算した。入力数1–10の全2046個の次数の偶奇について、懸垂の交換を順列から計算し、二種類の基底変更と小野の境界公式の94206個の挿入を追加検算した。長さ5・8に対して全16・128通りの連続ブロック分割で関手の線型項だけが残ること、頂点ごとの64・512通りのスカラー変更で評価の比が変わらないこと、二次係数の変化の有限例を確認した。幾何学的な向き付けや仮想基本鎖の検証を含まない。

[定理3.14–命題3.19](../papers/sections/compact-diagonal.tex) では、局所Extの消滅範囲と大域filtrationの長さ、留数の境界と対数三次積、双対性のshift、一般fiberの最高次Ext、有限barと基底変更を点検した。中心での一次元性を使う箇所と、幾何側だけで証明できる生成判定を区別した。[命題3.20](../papers/sections/compact-maximal-example.tex) の両chart、直交対象と変形次元の下界、[定理3.21–系3.23](../papers/sections/compact-bar-bound.tex) の長さ短縮、双対因子数ごとの二つのbar、区間表現とtraceの下界を原稿で論証した。

[対角の検算](../verification/verify_diagonal_generation.py) では局所式の4種の行列分解、八成分の双対複体の境界階数 $(7,17,15)$ と留数の二乗和16、48項の次数、Smith一成分の模型、直線箙の区間表示（頂点数1–23）、bar符号の有限例、剰余類ごとの長さ上界51・78を検算した。実際のFloer鎖の係数や必要最小長、個別の族でのtorsionの指数は計算していない。一般の中心のHMS、別定義の絶対圏との比較、形式証明、初出性の確認は含まない。

[主稿第3節](../papers/sections/compact-smoothing.tex) はKellerの反対側の全忠実性をGorenstein双対から導く点、連続した線束の隣接射の基底変更、arity zeroの消滅、相対KSからの帰納、一般fiberの生成を別担当と論理点検した。SheridanとPerutz–Sheridanの幾何的比較で証明が略されている箇所は定理3.5の入力とした。命題3.8と定理3.9で、A側の一次非零性を仮定せず、全空間の生成から全小相対圏への比較を得る部分を追加点検した。制限Yoneda加群が有界連接であることを射影空間の対角から、perfect性を特殊fiberとproper性から別々に確認した。[命題3.11](../papers/sections/compact-generation-example.tex) は射影束の変形と二重被覆による生成性の反例で、最大退化ではない。

[命題3.12・例3.13](../papers/sections/compact-generation-example.tex) は小拡大の障害、射の持ち上げ、非対角成分の消滅、完備環での逆極限、冪等完備化、連続冪の同定を点検。Lieblichの定理は平坦有限表示とproper性を確認した。[追加の検算](../verification/verify_generation_projector.py) は冪等元の補正多項式、障害の二ブロックの式、遷移行列の共役、二つの開集合での一次補正後も $z^{-1}$ の係数が1であることを調べる。有限平坦被覆への引き戻しの単射性は本文の直像分解を使う。

[主稿第4節](../papers/sections/compact-fermat.tex) では、論文IIの指定SNC中心に対して、既知のMilnor fiber HMS、導来基底変更、消滅球面の総代数、全空間での生成、変数変換と有限次数の判定を点検した。命題4.8で一標点模型に移す際の比例する面積類と f-regular な摂動条件は別担当とも照合した。論文I・IIIで相対KSの非零性を使う幾何的結論の仮定を明記した。絶対圏との比較は第7節で別に扱う。最大退化からの一般のWeinstein貼り合わせは未証明。

[主稿第5節](../papers/sections/compact-neck.tex) は解析的証明案。補題5.1の境界向き、meridianの周期、capの曲率の符号、命題5.3の単純球面による実次元の補正 $2+2-6=-2$、補題5.4の作用不等式を点検した。別担当の点検で自励的なchordの横断性には端点変分が必要と分かり、命題5.5に補った。非コンパクトな対象の定数自己chordの退化を避けるため、添字0と1で殻の外の開弦Hamiltonianを分けた。定理5.6で非分岐性から生成とNovikov基底変更への論理を確認した。定理5.7で一般化に必要な仮定を二例と照合し、中心の同値、有限個の実際のbraneとその生成手順を入力とした。有限の計算で検証した定理ではない。特にパラメータ付き接着の全ての角、行列式線の符号の移送と混合データの整合は精査を要する。

入力列の表記を読み替える箇所では、Ganatra (2.2) と Sheridan (A–1) の両方が先行する入力の被約次数を使う。右作用と左作用を交換するときに重ねていたKoszul反転を削除した。次数二の閉弦入力の符号を零入力まで帰着する分裂、およびcapのcutoff部で普遍変分を取れる理由も補った。

[主稿第6節](../papers/sections/compact-coordinate.tex) は、全座標因子の計算を入力とする。補題6.1の斉次収縮、命題6.2の二つの次数式、被覆上のshift、任意の零入力を含む完全項の消滅を別担当とも照合した。[追加の検算](../verification/verify_coordinate_word.py) は次数群の未消去の二成分を使う。内側・外側の各候補は五次で192通り、二重八次で288通りで全て消える。$q^1$ の候補が単位成分一つだけであることを確認した。実際の係数の非零性はGHHPS Lemma 3.4, Proposition 3.5に依存する。

命題6.3は PS Definitions 5.4–5.5, 5.8、式(15), (23) と照合した。円板には追加の切断への接触条件を付けず、球面の含有層を細分する。付着点の補正が不変なこと、局所jetを指定する線型化の三角性、共通の標点数での一致を確認した。追加交点を持つ全ての計数の同一視は行わない。補題6.4の斉次転送とbar共役、補題6.5の補助切断の同時同定・共通の襟・全入力数で一様な摂動の範囲を別担当とも点検した。定理6.6の入力は全座標因子の既知の計算と定理4.1の形式比較であり、命題4.8、定理5.6とは独立である。一般の最大退化の貼り合わせと別定義の絶対圏との比較は含まない。

検算では、閉じた列の非単位入力に対し、五次で長さ10まで1,144通り、二重八次で長さ16まで3,876通りの次数条件を確認した。6頂点までのラベル付き木1,442本で、誘導される森87,230通りについて頂点数と辺数の差が連結成分数となることを確認した。全入力数と任意の木に対する証明は本文にある。これらはSard–Smaleの適用、円板の計数や向きの機械的検証ではない。

[六対象の検算](../verification/verify_fermat_smoothing.py) は重み付き整数指数を全列挙し、群の125元・128元による指標判定を行う。五次で合成は $5\times8$、中心階数4、極大小行列式56個中4個、二重八次では $6\times13$、中心階数5、1716個中20個が非零。非零なものは全て $\pm t$。関係の一つの評価は両方 $-1$。これは多項式の $t$ についての微分である。相対圏での $\ell M'(0)k$ の値を与えていない。

[境界三軌道](sections/relative-open-recognition.tex) は成分の重複度、単元射、可約fiberのLaurent方程式、作用の持ち上げを点検した。[第21節](sections/relative-torus-characters.tex) は周期・grading、文字の分離、Eisensteinの適用と整数格子を確認。[第22節](sections/relative-cup-recognition.tex) は別担当と、双対性とEuler対称性、counitのcone、局所化、capとcupの随伴、反復cotwistのshiftを点検した。実際の停止付き圏の同定と全忠実性の消滅条件の成立は未確認である。外部査読・初出性・形式証明はいずれも未確認。一次資料の使用箇所は[文献比較](literature-review.md#境界認識と延長判定で使う入力)に記す。

拡張した検算は二つのSNC代表について各六つのCox chart、四成分の空でない部分集合15通りの計180通りでヤコビアン判定を行い、さらに第三代表の非横断性、周期式、指数格子、Euler差、五次式126方向から座標変換等の21方向を引く計算を確認した。relative_model の5本が成功した。これらは有限計算であり、軌道の網羅性や変形比較の一般証明は本文にある。

## 新しい幾何と巡回剛性の点検

- **二因子保存transport**：[証明](sections/relative-divisor-transport.tex) の閉埋込み復元式、因子上のKähler metricのblock分解、相対K3 compactificationの $A_3$ pole表とcancellationを独立に確認した。凸再パラメータ化の水平lift式、compact annulusごとのmajorant、fiberwise critical locusの一様有界性、Liouville完全性を手計算で点検した。全六thimbleがtorus内にありsmooth logarithmを持つ結論を含む。標準toric primitiveとのexact比較は含まない。
- **対称なbraneと正実生成元**：[証明](sections/relative-cyclic-geometry.tex) のS3同変模型とC3 grading・spin、正実部分のproper strict convexityとreal gradient flowを点検した。Abouzaid–Sylvan §2.2の正実生成元と同定し、open imageが $\mathcal O_U$ であることを一次資料で照合した。compact側の $\mathcal O_V$ や六対象全体の認識は結論していない。
- **Floer trace**：三者で、通常のgeneric dataに対するpushforwardとcontinuation、actionを保つ群作用、diagonal項のenergy零、constant stripの線型正則性、実orientation line上の位数三作用を確認した。Cho–Hong, arXiv:1307.4573v1, Lemma 6.11のcanonical cohomology作用と積の互換を原文で確認した。未構成のequivariant regular moduliを仮定していない。
- **固定被覆とPBW剛性**：[証明](sections/relative-cyclic-symmetry.tex) の $R_\tau(t)=3t+\tau/(t^3-1)$ の分岐値非衝突、三組のtransposition、四traceによる代数消滅を点検した。PBW型へのvertex-preserving同定とdegree-zeroの条件は残る三Floer入力に依存する。非零PBW型のradical三乗の次元40と零型の38も確認し、通常代数の同型では非零補正を隠せないことを区別した。非零型の頂点固定S3作用がC3上自明となる純代数命題も証明したが、全S3のbrane liftへの適用は保留する。derived Morita非同値は主張しない。
- **模型の限界**：二因子保存接続とS3不変接続を同一視しない。全三座標因子を保つ接続は正則点 $a=b=c=0,\ W=-1$ で存在しない。今回の成果は相対HMSの完成や、境界の30次元section classの計算ではない。初出性は未確認であり、外部査読・形式証明器による検証は行っていない。

## 三次元の相対HMSへの再開

研究方針・README・主稿の序論を、三次元の幾何的HMSを主目標とする構成へ更新した。不変量についての有効な結果と独立稿の証明は保持した。新しい幾何計算の完全な証明は [相対三次元模型ノート](relative-threefold-model.tex)、既知入力の適用範囲と既存の境界split MHSは [研究ノート](notes.md#三次元の相対hmsと貼り合わせ) にある。

- 境界内の直線を吹き上げた $V=\operatorname{Bl}_C\mathbb P^3$ の $K_V+D=0$、四境界成分、開部分 $U=\{uv=1+x+y\}$ をblowup chartで確認した。
- $H^*(U)$ はGysin列の留数写像から計算した。境界の整数split MHSは成分のPicard格子のkernelを直接求め、$H,E$ の制限が行列式一の基底となることから証明した。有理MHSについてもcompact-support列と重みのstrictnessによる別の確認を行った。別担当が独立に点検し、HK25のsplit条件が整数係数であることも原文で確認した。
- Gammage, arXiv:2105.12863v2, Theorem 1.2と2026 Corrigendum、およびAbouzaid–Sylvan Theorem 1.2により $M=X_{2,1}\simeq\mathbb A^3\setminus\{abc=1\}$ のopen HMSは既知。Argüz, arXiv:2109.08664v3, §5式(5.2)の $d=1$ と曲線変数1への特殊化から同じ鏡の方程式、theta和から $W=a+b+c+(abc-1)^{-1}$ の候補を得る。これらを新規成果としない。
- $W$ の有限臨界点を直接微分して六つ全てMorseと確認した。臨界値の二つの三次式、各判別式 $-23^3,-31^3$、互いのresultant $1255616$ を厳密消去で確認し、別担当の計算とも照合した。導出式はノートに記す。相対SNC解消から有限の追加位相分岐を排除し、通常のalgebraic Stein deformation class内のcomplete exact transportとcompact convex Lefschetz模型まで構成した。全空間のcompletionと指定stopの比較、Fukaya–Seidel圏の生成、相対HMSは未完成である。
- 一次資料の版・定理・仮定・訂正を [先行研究調査](literature-review.md) にまとめた。HKの境界、toric／clusterの相対関手、categorical descent、既知の大域HMS、2025–2026年の基礎論と新結果まで対象とし、abstractのみを確認した周辺文献は区別した。各文献の全証明の独立再検証、今回の完全な指定相対図式の初出性の確定はしていない。
- 指定された境界を持つstop／LG模型、cup–$i_*$対応、全strataの互換、三次元のsectorial gluing、所望の $X\setminus H$ との幾何同定は未構成。相対主張の初出性も未確認。既存五次模型のweighted graphとの同定は着想の段階である。

- 文献上の適用範囲は別担当でも点検した。HlavinkaのRFRにはfull rankとsaturated latticeの両方が必要であり、Ansatzは§5全体のself-mirror応用に使われる。Theorems 4.4, 4.16のconstructed-mirror結果はそれと区別した。
- Gammageの2026 Corrigendumは全文を確認し、旧Kähler potentialの誤りと修正後の証明を区別した。Gammage–Le v5の旧§5削除、Hanlon–HicksのK0と全関手の差、Gammage BHの条件付き2-periodic結果を確認した。
- Sheridan–Smith Theorems C,Dの番号・仮定をPDFで照合した。Ganatra–Sheridan 2511.04498のIntroduction・Remark 1.18脚注2を原文で確認し、PS23/She25と合わせたrelative Fukaya基礎の解消、およびMPCS・embeddednessの適用範囲を反映した。一般absolute Fukaya比較を解決済み／未解決と断定しない。
- $T_M=\{ab\ne0\}$、$z=(abc-1)^{-1}$、$c=(z+1)/(abz)$ による三次元トーラスchartを直接確認した。$W$は既知toric Laurent polynomialとなり、補われるfiberの二直線のEuler数差は1、体積形式は $-d\log a\wedge d\log b\wedge d\log z$。これらはノート中の初等計算であり、FS不変性や新しい相対HMSの証明ではない。

### 相対模型の証明と点検範囲

[relative-threefold-model.tex](relative-threefold-model.tex) は次を完全な論証として記載する。

- **開K3と原始格子**：$3A_2+3A_3$ の局所解析座標と相対blowup、19成分21節点の境界、rank18・判別式 $-9$ の格子、三つの追加直線の整数因子関係を明示した。楕円模型の全reducible fiberを列挙し、full trivial latticeの判別式81とMordell–Weil torsionの上界3を使ってprimitive性を証明した。$s=-1$ の $IV$ fiberを別扱いし、$I_1$を二重計数しない。別の読み手が局所座標、full trivial lattice、Schütt–Shiodaの適用仮定、整数群への帰結を点検した。
- **整数群とHodge構造**：relative dualityとK3格子のunimodularityから $H_1(F_s)=\mathbb Z$, $H_2(F_s)=\mathbb Z^7$、torus fiberでは $\mathbb Z^3,\mathbb Z^8$ を得た。Hodge構造はweight filtrationのassociated gradedを記述し、拡大の分裂を主張しない。
- **相対比較と位相的Lefschetz列**：二回の相対Gysinの消える項を明示して $H^*(M,F_s;\mathbb Z)\simeq H^*(T,F_s\cap T;\mathbb Z)$ を証明。写像自体がMHSとmonodromyに整合する。relative SNC compactificationによる位相的局所自明性から六つの3-cellを得て、六消滅サイクルのrank5・一つの原始整数関係を導いた。個々のサイクルの係数やFloer積は未計算。
- **整数消滅格子と数値境界比較**：[整数格子の節](sections/relative-vanishing-lattice.tex) では、原始境界格子の判別形式とK3格子への埋込みから非退化商を求め、rim toriの留数写像が整数で全射であることを行列式 $-1$ の小行列で確認する。六消滅サイクルの格子は $0\oplus\mathbb U\oplus\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$ となり、torus chartからの包含はこの格子を保つ。Picard–Lefschetz公式から、全 $H_2(F_s)$ のmonodromy不変部分は交叉形式のradical、消滅格子の不変部分はそのrank1のradicalと同定した。別担当がrimの整数presentation・留数の全射性・不変部分の論証を独立に点検した。B側では $K_0(V)\to K_0(\operatorname{Perf} D)$ のkernelが原始なpoint class $(-1,1,2,-2,-1,1)$ の生成する $\mathbb Z$ であることを、滑らかな境界成分への制限とChern characterで証明し、restriction imageの負Euler格子との整数合同を確認した。このkernelと整数合同も別担当が点検した。抽象格子の一致であり、Floerの基底対応や関手の構成ではない。
- **HK境界鏡のchain計算**：HK25 §2.3.4のhandle構成、Lemma 2.19の境界符号、section $L_0$に沿うfaceのattachingを一次資料で確認。別の読み手も整数presentationとtorsionの消滅を点検した。$H_1=\mathbb Z,H_2=\mathbb Z^7$ の一致であり、Weinstein同定やHK側の判別形式の計算ではない。
- **Liouville比較の障害**：追加因子を横切るholomorphic diskを構成し、標準toric primitiveの境界積分 $2\pi\log\varepsilon+O(\varepsilon^2)$ とsmooth ambient primitiveの $O(\varepsilon^2)$ を比較した。自然な包含のexact性を否定するが、別のsector embedding、変形、FS同値の不存在を主張しない。
- **Complete transportとcompact exact模型**：[exact幾何の節](sections/relative-exact-geometry.tex) では、正係数ample境界のlog potential $\phi$ に対して $e^\phi$ を用い、Liouville場の $\phi$ 方向の速度とhorizontal liftの増大を直接評価した。有限長pathでの逃走を排除し、通常の閉埋込みのStein構造とのcomplete finite-type deformation、全正則fiber上のexact transport、六つの実際のexact vanishing spheresとthimblesを得た。compact convex模型のcutoff領域は、基点のsphereだけでなく六つ全てのthimbleとtransport traceのcompactな和集合から離して選び、その全体の近傍でconnectionを保つ。別担当がこの閾値とradial transportの評価、primitiveのfiberwise exact差、McLeanのcompact模型への適用を独立に点検した。全ambient completionの同定、指定stop・stable polarization・境界関手の比較は含まない。
- **B側の通常代数とdg模型**：境界pencilのCox次数・flat性・動く一成分の全空間のODP、六直線束のfull strong性、84次元代数、境界perfect圏の生成とKoszul dg模型、boundary twistを独立な読み手も点検した。[境界代数の節](sections/relative-boundary-algebra.tex) は、16矢印・14関係のquiverをCox単項式ごとのnormal formで証明する。全164 pathが84個のclassへ移る有限列挙も別に行った。特異境界のCoh全体をperfect圏へ置き換えてはいない。
- **切断類と全高次構造**：積空間のtilting Morita同値により $P=A^\vee[-3]$ と $\operatorname{Ext}^3_{A^e}(A^\vee,A)=H^0(V,-K_V)\cong\mathbb C^{30}$ を同定した。Koszul三角のclassは切断そのものであり、次数の制約から一dual入力の $m_4$ のbar classとなる。非零切断の非形式性は $A$ の標識を忘れても成立する。作成担当と統合担当が、このMorita同定・bar class・標識を忘れる論証を独立に確認した。全 $r\ge1$ に対する $R\operatorname{Hom}_{A^e}(P^{\otimes_A^{\mathbb L}r},A)$ の負次数消滅を対角kernelのsheaf Extから証明し、Seidelの一意性定理を適用した。結論は固定した $A,P$ 上のnoncommutative divisorの一意性であり、canonicalまたはcyclicな同型ではない。30個のCox基底とpencilのclassの座標 $(1,-\tau,-\tau)$ を与え、有限homological perturbationによる多項式noncommutative pencilも構成した。個々の四入力に対する $m_4$ の構造定数やFloer多角形は計算していない。


- **四対象と曲線二対象のOrlov模型**：[生成元の節](sections/relative-orlov-generators.tex) は、二つのcone、$\mathcal O(3H)$ の三項Koszul複体、cross RHom、fullness、唯一の正次数Extを証明する。導出担当と別の読み手が法束 $\mathcal O_E(1,-1)$、Cartier双対性、六線束の回収を独立に確認した。三つのunit chartで明示的なcontracting homotopy、Cox次数、整数行列式 $-1$、Euler形式と点関係を検算。Orlovの原文の負twistの左成分と、本例のtwist 0の右成分の順序を区別した。Hurwitz変換と実際のthimble対応は未構成。
- **曲線blow-upの相対公式**：[互換性の節](sections/relative-blowup-compatibility.tex) の仮定はsmooth projective三次元、reduced SNC反標準境界、smooth curveが一成分に含まれ二重曲線と横断し三重点を避けること。種数・Fano・tilting仮定はない。作成担当と統合担当が、total transform $D'+E$ の完全列からの補正三角、法方向の一次jet、Orlov gluingのshift、各stratumのrestriction、$K_C$ を持つpushforwardを確認した。strict transformの正方形をCartesianとせず、一般のpushforwardのperfect性も仮定していない。幾何的surgeryと新規性は未確認。
- **圏のKS写像の核**：[切断変形の節](sections/relative-section-deformations.tex) について作成・統合担当に加え、第三の読み手がnormalized relative Hochschild複体のarity/degree、$f_1$ のderivation性、一dual入力のarity4、inner derivationとscalar、幾何的Lie作用の同定を独立に点検した。全ての非零切断で核をscalarとambient無限小自己同型に同定し、singular/nonreduced切断を含む。Cox軌道rank9/11と厳密小行列、pencilの軌道恒等式と特殊点の非零接方向を検算。滑らかなK3ではnormal sequenceから18次元の像と二つのPicard条件を独立に確認した。30方向のmarked liftと全非可換変形のunobstructednessを区別する。
- **正交叉重みの二係数分類**：[有限判定の節](sections/relative-floer-comparison.tex) について作成・統合担当に加え、第三の読み手が重みbound、14関係、重なり $v_0e_1u_2y_3$ による二箇所の係数一致、84基底の三角性、二定数の一意性、有限な同型と逆を独立に確認した。固定頂点上の $\mathbb C[[q_a,q_b]]$-双線型・strictly unital・Cox重みを満たす平坦な結合代数変形の分類であり、全HH変形の分類ではない。bar複体とPBW積を作成担当・点検担当・統合担当で実行し、二つの一次重みのHH²が各一次元、二次重みが零となることを確認した。polygonのargument principleと、実際のperturbed Floer模型・compact性・特殊化の三つの未証明入力を分けた。この分類だけから二係数の消滅は従わない。下記の巡回剛性は同じdouble-star経路との比較を追加して消滅を導く。

一次資料ではDHKOP v2 §5.2・Appendix B.33、Schütt–Shioda Corollary 7.2・Lemmas 7.3, 7.8、Orlov Theorem 2.6、Bondal–Van den Berghの生成定理、Fukaya–Seidel–Smith Lemma 2・Remark 18、McLean Theorem 1.3の仮定を確認した。整数格子・exact幾何・境界代数の入力として、Nikulin 1.6.1・1.6.2・1.9.4・1.14.2、McLean Definitions 2.12・2.14、Theorem 2.15、Lemma 8.6の証明Step 1、Seidel Definition 2.9・Lemmas 2.12, 2.14・§2hを一次資料で確認した。McLeanのample-pencil仮定を今回のgraph compactificationへ無条件に移さず、必要な完備性とcutoffを本文で証明している。MaのCorollary 2.2、Lemmas 3.1・3.2のsection–bimodule比較との関係も確認したが、その直交圏の復元定理を本例の証明の入力にはしていない。

局所操作・変形については、Orlov Lemma 4.1・Assertion 4.2・Theorem 4.3、Gammage–Le v5 Theorems 4.12・4.13、Beauville Propositions 1.1・1.4と§3の式(3.3)–(3.5)、Toda v3 Theorem 2.5・§4、Hanlon–Hicks Corollary D・Remark 1.1と脚注、Yekutieli出版版Corollary 0.6を一次資料で確認した。Gammage–Leの一般代数的pushoutとseed条件付きのHMS、Hanlon–HicksのFLTZ模型と実際のthimble、HKRとPBWの直接証明を区別する。

DHKOP §5.2の直交分解表示とB.33の判別形式の不一致は別担当も掲載Gram行列から確認した。B.33と一致する本ノートの直接計算を用い、著者が意図した訂正は推測しない。K3コンパクト化・格子鏡対称性の既知性と、今回の開境界・相対模型の計算を分ける。Seidelのsection classと一意性の一般定理も既知の入力であり、本例の30座標による具体化と区別する。今回の計算・具体化の初出性は未確定である。

この再開ではFloer曲線の新しい数値計算や形式証明を行っていない。CY4の3本および既存67本は変更しておらず、上に記録した成功を今回の再実行と扱わない。

## 既存資料の根拠と再検証の限界

実際に取得して内容を確認した移行元は、同名で内容が異なる二つの `cy3_divisor_complement_hms_research_v21.zip` である。

| 資料識別子 | 資料の完全性の確認 |
| --- | --- |
| `libfile_30a3365af9d48191a2ecd5385f0cc5e8` | ZIP全体のCRC検査と、manifestに載る320件すべてのSHA-256照合に成功。 |
| `libfile_fde3_f-87f40d1770d881918ac71202d24cd557_49a37d1227488191afb5740001f38c05` | ZIP全体のCRC検査と、manifestに載る316件すべてのSHA-256照合に成功。 |

一方には文字格子・coherence・Pham比較、他方には一般Schur補題・五を可逆にしたbroad因子・有限bar転送などの固有内容があるため、片方だけで代用していない。現行原稿には両者の有効な内容を統合した。旧ZIP・旧PDF・監査ログを再開に必要なファイルとして収録してはいない。資料の完全性の検査は、そこで述べられた数学の正しさの検査ではない。v22の存在・内容は今回の証拠として用いていない。

回収した原稿には詳細な証明があるが、その全件を今回独立に読み直したわけではない。特に、既存の同変HMS・整数比較・相対生成・高次mixed転送の一般証明を、下記の有限計算の成功から再認証していない。主張を使用する際は本文の仮定と証明依存を確認する。

## 計算の実行範囲

現行 `all` 97本を一括実行し、終了コード0を確認した。実行入口は次の構成である。

```sh
python3 verification/run_checks.py --suite restart   # 8本
python3 verification/run_checks.py --suite new_math  # CY4の3本
python3 verification/run_checks.py --suite relative_model  # 相対模型の5本
python3 verification/run_checks.py --suite smoothing  # 平滑化の22本
python3 verification/run_checks.py --suite geometry   # 幾何22本（部分集合）
python3 verification/run_checks.py --suite all       # 67+3+5+22の計97本
```

`relative_model` は境界格子・Cox代数、Orlov生成元、切断の変形、PBW比較、巡回対称性の5本からなる。実行結果は `build/verification/relative_model/summary.json` に生成される。一次重みのbar複体の次元・微分rankは $(24,102,129)$ と $(24,77)$、二次重みでは $(4,18,28)$ と $(4,14)$。二つの変数を保ったPBW結合則は198三入力を全て確認し、二つのcubic関係のみが補正されることも確認した。これらは有限な代数計算であり、実Floer多角形のcountではない。

`integral_hh_compute.py` は共用モジュールであり、数学的Pythonソース98本・実行入口97本となる。必要な六つのfan証明書を保持し、結果JSONは再生成する。

有限範囲の行列計算、整数恒等式、特定の証明書の検査が成功したことは、無限個の未計算例や解析的構成まで機械的に確認したことを意味しない。各検算の実際の射程はソースに記す。

## 全次元のlog退化・復元・socle

証明の所在は [主稿](../papers/divisor-complement-hms.tex) の `thm:all-dim-log-degeneration`、`cor:all-dim-integral-divisibility`、`thm:all-dim-betti-reconstruction`、`thm:all-dim-socle`、`cor:all-dim-intrinsic-dimension` である。

数学担当が [Ganatra–Pomerleano, arXiv:1811.03609v2](https://arxiv.org/abs/1811.03609v2) の次の箇所を一次資料で確認した。

- Conventionsの任意ground ring、§2.4の式(2.111)–(2.114)による収束・乗法性、Theorem 4.31のlog第一頁。
- §5.3のDefinition 5.23とTheorem 5.26。$\kappa_D=1$ と球面の正の整数面積によりprimitive unitがadmissibleとなる条件。
- Theorem 5.30の証明、式(5.38)による境界単位の整数closed lift。この入力に必要なのは当該正規化とstratumの連結性であり、全log PSSの乗法性やtopological pair条件を追加仮定として使っていない。

これらのFloer理論の入力を明示的に前提として、証明作成担当とは別の読み手が次の論理を独立に確認した。

- Stein coreのCW次元とPoincaré–Lefschetz双対性による、$H^a(U)\to H^a(S)$ の低次数同型・単射。
- winding零・一による生成とLeibniz則からの全微分の消滅。結論がassociated graded代数であり、全cup環の分裂ではないこと。
- $H_1(X;\mathbb Z)=0$ の下での整数 $SH^2$ のtorsionによる偏極可除度の復元。
- Gysin列・hard Lefschetz・弱LefschetzによるBetti数の式と有限次数からの復元。
- 次数二の冪零部分、乗法の核、原始中間コホモロジーとsocleの一致、非零socleの次数による複素次元の復元。

この点検は明記した外部入力からの数学的推論の点検であり、Floer鎖複体の解析を独立に再構成したものではない。任意係数環での退化と、標数零でのhard Lefschetzを用いる復元結果は適用範囲を分けている。Hochschildへの移送では既知の体上のclosed–open同型を用い、整数closed–open同型を未確認のまま追加しない。

超曲面・超平面補集合に対する既存結果との関係は主稿に記す。ここでの一般的帰結と復元定理の初出性は未確定であり、証明の点検とは分けて扱う。

## CY4の原始偏極とHilbert多項式

所在は主稿の `thm:cy4-hilbert-collision` と [cy4-hilbert-obstruction.tex](../papers/sections/cy4-hilbert-obstruction.tex)。例の作成担当とは別の読み手が、次を独立に確認した。

- $(2,2,4)$ 型超曲面の随伴と構造層コホモロジーによるstrict CY4条件。
- 整数弱Lefschetzによる二つの偏極の原始性、非常に豊富であること、滑らかな連結因子の存在。
- $\mathbb Z[A,B,C]/(A^2,B^2,C^4)$ における独立な打切りChern計算と交叉数。$c_2,c_3,c_4$、$\chi(X)=1824$、両境界のEuler数が本文と一致した。
- 超曲面の完全列からの独立な周囲空間Hilbert計算。Riemann–Roch表示との一致と、全パラメータでの差 $(62m^4+22m^2)(k-1)/3$ を確認した。
- Gysin列による補空間・法円周束のBetti数、$h^0$、境界の幾何種数、および $k=2$ の全数値。

[verify_cy4_collision.py](../verification/verify_cy4_collision.py) は厳密多項式恒等式と整数Smith形を扱う。Smith検算を含む強化版を含む現行 `new_math` 3/3が成功し、終了コード0と出力 `build/verification/new_math/cy4_collision_exact.json` のSmith型・例を確認した。独立検算はこのスクリプトの出力の読み替えではなく、別実装の打切りChow計算と直接Hilbert計算による。有限個の $k$ の試行だけを一般式の根拠としていない。

等しいと結論するのは標数零における次数付き加法的 $SH$ と、それに対応するHochschild次元である。その部分は全次元退化定理に依存する。

### 整数 $SH^6$ の識別と拡大の確認

所在は [cy4-enriched-detectors.tex](../papers/sections/cy4-enriched-detectors.tex) の `prop:cy4-integral-sh-six`。証明作成担当とは別の読み手が、次の整数の議論を独立に確認した。

- 整数弱Lefschetzから $H_1(D;\mathbb Z)=0$、$H_2(D;\mathbb Z)=\mathbb Z^3$。普遍係数定理により $H^3(D;\mathbb Z)$ は自由であり、Poincaré双対性により $H^4(D;\mathbb Z)$ は $H^2(D;\mathbb Z)$ の整数双対となる。
- Gysin列は $0\to\operatorname{coker}Q_H\to H^4(S;\mathbb Z)\to H^3(D;\mathbb Z)\to0$ を与える。右端の自由性によりtorsionは余核と一致する。
- 行列 $Q_H$ の成分の最大公約数は2、二次小行列式の最大公約数は4、行列式は $32N$、$N=12ab+2a+2b+1$。従って全ての $a,b\ge1$ でSmith型は $(2,2,8N)$ である。二次小行列式の証明は、16と $4(4b+1)^2$ の最大公約数が4であることによる。
- 全次数六では $H^6(U)=0$ で、正のwindingの項は $H^4(S)t$、$H^2(S)t^2$、$H^0(S)t^3$ だけである。後の二つの商は、それぞれ $\mathbb Z^2$ と $\mathbb Z$ で自由なので加法的拡大は分裂する。これによりassociated gradedのtorsionを、filtrationを忘れた実際の $SH^6$ のtorsionと同定できる。

従って $(\mathbb Z/2)^2\oplus\mathbb Z/(8N)$ という群は、単なるlog頁の観察ではない。$k=2$ の二群の位数 $5920,9888$ も独立に確認した。この結論は整数gradingを保つLiouville同値を排除するが、整数Hochschildへの移送には整数closed–open比較の確認を要する。

`cor:cy4-integral-hilbert` の復元式も別々の読み手が代数的に確認した。この $(a,b,1)$ 族では $d=48ab+8(a+b)$、$e=-96ab-264(a+b)-304$ なので $c_2(X)H^2=(11d-10e-1552)/31$ である。$d=|\operatorname{Tors}SH^6|/8-4$ と $e=8-\dim SH^5(U;\mathbb Q)$ を代入すれば、族内のHilbert多項式が決まる。一般の四次元偏極を復元する定理として扱わない。

[cy4-geometric-refinements.tex](../papers/sections/cy4-geometric-refinements.tex) のBorel不変量は指定した法円周作用を用い、混合Hodge不変量は代数的な構造を用いる。Hodge部分の一次資料は数学担当がDeligne『Théorie de Hodge II』Theorem 3.2.5、Corollary 3.2.13を確認した。これらの幾何的不変量を複素wrapped圏から内在的に回収する比較は未構成であり、複素圏の同値・非同値、全cup–BV環による識別を結論していない。

## CY4の全正multidegreeの整数復元

所在は [cy4-general-polarization.tex](../papers/sections/cy4-general-polarization.tex) の `prop:cy4-sh-six-splitting`、`lem:cy4-primitive-second-divisor`、`thm:cy4-general-integral-reconstruction`。$a,b,c>0$ と滑らかな境界を仮定し、$\gcd(a,b,c)=1$ は仮定しない。本文の作成担当とは別の読み手が、以下の論理を確認した。

- $m=\gcd(a,b,c)$ のとき $H^2(S;\mathbb Z)=\mathbb Z^2\oplus\mathbb Z/m$。非原始の場合、次数六のfiltrationの中央の商にはtorsionがあり、自由拡大だけでは分裂を証明できない。
- 低次数の制限同型 $r^*:H^2(U;\mathbb Z)\simeq H^2(S;\mathbb Z)$ と境界単位の整数lift $s$ により、$\alpha\mapsto\operatorname{PSS}((r^*)^{-1}\alpha)s^2$ が中央の商のsectionとなる。この群準同型はtorsionの関係式も保つ。最後の自由な商を $s^3$ で分裂させ、$G=\operatorname{Tors}SH^6=\operatorname{coker}Q_H\oplus\mathbb Z/m$ を得る。全cup環の分裂は主張しない。
- 原始化 $H=mH_0$ に対して $Q_H=m^2Q_{H_0}$。原始行列のSmith因子は全て偶数なので、$G$ の非自明な不変因子の数は原始時3、非原始時4である。後者の最小因子が $m$。従って抽象有限群だけから可除度と原始Smith因子が分かる。
- 原始行列の二次determinantal divisorは、$c_0$ の奇偶・二進位数と $a_0b_0$ の奇偶に応じて $4c_0^2,16c_0^2,32c_0^2,64c_0^2$。小行列式の共通奇素因子が存在しないことと、二進位数の四場合を整数的に証明し、$c_0$ を復元する。
- $T=|G|/m=\det Q_H$、$c=mc_0$ から $d=H^4=T/(8c^2)-4c^4$ を得る。$e=\chi(D)=8-\dim_{\mathbb Q}SH^5$ と併せて $a+b,ab,c_2(X)H^2$ を求める式を代数的に確認した。

主張は固定した $(2,2,4)$ 型CY4上の全ての正のmultidegreeの数値復元である。二つの $\mathbb P^1$ の順序を忘れた $\{a,b\}$ と $c$ を得る。全ample cone、偏極多様体の同型、整数Hochschildからの復元を結論していない。$G$ の位数だけではなく抽象有限群を用い、別に次数五のrankを用いる。winding filtrationの標識は復元の入力に含めない。

`verify_cy4_general_polarization.py` は行列式・復元式の記号的恒等式と、$1\le a,b,c\le30$ の27,000組、うち原始22,495組について、Smith形と抽象不変因子からの復元を検算した。一般性の根拠は本文の最大公約数とfiltrationの証明であり、この有限走査ではない。

## 有限標数の非同値とBockstein

所在は [cy4-finite-characteristic.tex](../papers/sections/cy4-finite-characteristic.tex) の `lem:cy4-integral-cohomology`、`prop:cy4-characteristic-jump`、`cor:cy4-characteristic-three`、`prop:cy4-delayed-bockstein`。本文の作成担当とは別の読み手が、有限標数の論理とその外部入力の適用を点検した。

### 体係数のclosed–open比較

[Ganatra, arXiv:1304.7312](https://arxiv.org/abs/1304.7312) のp.8 Conventionsは体の標数を任意とする。Definition 1.1、Theorem 1.1、`3.1式(3.14)–(3.15)の向き付け・整数gradingを確認した。[Chantraine–Dimitroglou Rizell–Ghiggini–Golovko, arXiv:1712.09126v4](https://arxiv.org/abs/1712.09126v4) のTheorem 1.1、Remark 1.3、`11.4 Proposition 11.8とその後の議論から、有限Weinstein補空間のcocore生成、open–closedの単位、closed–open同型への適用を確認した。spin・grading付きの整数次数付き圏を用いる。整数係数の同型はこれらの体係数定理から推論していない。

Ganatra–PomerleanoのRemark 5.27にある係数一般化の未解決点も確認した。本稿で使うのは、整数で既に構成されたprimitive unitのclosed liftの係数変更であり、同remarkが保留する一般Gromov–Witten写像の構成ではない。log第一頁は各係数環で直接用いる。

### 整数Gysin列と標数依存性

- 補空間の整数コホモロジーが自由という補題の範囲は $H=aA+bB+C$ に限定した。一般の $c$ に拡張していない。
- 周囲空間からの $H^4$ の原始性は、整数Lefschetz・相対群と普遍係数定理で確認した。$HA,HB,HC$ の行列には行列式1の小行列があり、境界Gysin像の原始性が従う。
- 法円周束の整数コホモロジーを全次数で計算し、唯一のtorsion $T=(\mathbb Z/2)^2\oplus\mathbb Z/(8N)$ が $H^4(S;\mathbb Z)$ に現れることを確認した。
- $U,S$ に普遍係数定理を適用し、log第一頁から直接、標数 $p$ での増分が全 $j\ge5$ で $\tau_p$、$j\le4$ で零となることを証明した。$\tau_2=3$、奇素数 $p\mid N$ なら $\tau_p=1$、他は零。整数 $SH$ の係数変更の仮定は用いない。
- $N_L=98k-11$、$N_M=222k-135=3(74k-45)$ から、標数三・$k\ge2$・$k\not\equiv1\pmod3$ の全てで、全 $j\ge5$ のHochschild次元の差が1となる。整数次数付き・体線型enhanced Morita同値を排除する。標数零の加法的次元は一致し、複素係数の圏の非同値は未証明である。

`verify_cy4_finite_characteristic.py` は記号的な行列式・小行列式・Poincaré級数の恒等式、$1\le a,b\le12$ と109以下の全素数について4,176件のmod $p$ 階数計算、$k=2$ の特性素数、8個の遅延Bockstein例を確認した。

### 任意に高い検出頁

整数log filtrationでは、全次数でtorsionを持つ項が最初の非零winding項であり、残りの商が自由であることから加法的拡大を分裂させた。三局所化した整数Floer鎖複体の次数五・六には、torsion指数 $3^e$ に対応するPID上の二項複体 $[\mathbb Z_{(3)}\xrightarrow{3^e}\mathbb Z_{(3)}]$ が現れる。これによりBocksteinの唯一の非零微分は第 $e$ 頁でrank 1となる。

$74k-45\equiv3^{e-1}\pmod{3^e}$ は任意の $e\ge1$ に対して解を持ち、$k\ge2$ を取れる。この合同式から $v_3(N_M)=e$、$v_3(N_L)=0$ を直接確認した。これは整数Floer鎖複体の追加構造についての結果である。標数三のwrapped圏だけからBocksteinを内在的に回収する比較は構成していない。

## 最高モノドロミーの等号条件

所在は [幾何模型論文](../papers/fermat-mirror-models.tex) の `thm:mr-extremal-support` と `cor:mr-manifold-rigidity`。文献担当が [Stewart–Vologodsky, arXiv:1101.0874v4](https://arxiv.org/abs/1101.0874v4) のTheorem 2(c)、Lemma 2.7、§2.2、特に式(2.12)–(2.13)を一次資料で確認した。整数weight spectral sequenceの存在と有理 $E_2$ 退化を区別し、一般の整数edge全射性を仮定していない。最高pairingの単体ごとの係数が1で階乗因子を持たないことも確認範囲に含む。

当該節の作成担当が、大域頂点ラベルを持つ整数cycleの最小二乗ノルムと等号時の面の貼り合わせ、rank-one整数格子の計算、$\kappa=q s^2$ の適用条件を点検した。一般に得られるのは最高cycleの**支持**の同定である。双対複体**全体**を同定する系は、向き付け可能な連結閉PL多様体という追加仮定を明記している。単なるホモトピー球面条件でこの仮定を置き換えていない。

最高pairing自体は既知結果である。そこから得る等号剛性の初出性は未確認であり、形式証明器による確認も行っていない。

## 組版・参照の確認

リポジトリ直下で `latexmk -norc -r .latexmkrc` を実行し、全六原稿のPDFとSyncTeX、主稿のログを確認した。主稿第6節の補題6.7、命題6.8、系6.9、第7節の補題7.8、命題7.14、定理7.15、第8節の定理8.1、補題8.2・8.3、命題8.4、定理8.5と命題8.6、主稿第9節の補題9.1・9.3・9.4・9.6・9.7、定理9.8、系9.9、定理9.10・9.11、系9.12、例9.13、命題9.14と式(9)、補題9.15、定理9.16、系9.17、命題9.18、第10節の補題10.1–10.3、命題10.4、定理10.5、系10.6、補題10.7、命題10.8、定理10.9、補題10.10・10.11、命題10.12、補題10.13、定理10.14、系10.15と式(10)・(11)、第11節の補題11.1・11.2、命題11.3、定理11.4、系11.5・11.6、命題11.7、定理11.8、命題11.9、補題11.10、定理11.11と式(12)、第12節の命題12.1・12.2、補題12.3、定理12.4・12.5、命題12.6・12.7、第13節の定理13.1、補題13.2–13.5、系13.6、命題13.7、補題13.8・13.9、定理13.10と式(13)–(16)、第14節の補題14.1、命題14.2、補題14.3、定理14.4、命題14.5・14.6、補題14.7・14.8、定理14.9・14.10、系14.11、定理14.12、系14.13、定理14.14、補題14.15–14.17、命題14.18、定理14.19・14.20、補題14.21、命題14.22と式(17)–(24)、第15節の定理15.1、補題15.2・15.3、系15.4、定理15.5、系15.6、補題15.7、定理15.8と式(25)–(28)、第16節の定理16.1、命題16.2、定理16.3、系16.4、補題16.5、定理16.6、注意16.7、補題16.8、系16.9、命題16.10、系16.11、例16.12、定理16.13、系16.14、定理16.15、系16.16、第17節の定理17.1、系17.2・17.3、命題17.4、系17.5、命題17.6、定理17.7、系17.8と式(49)–(56)、第18節の補題18.1、系18.2、定理18.3、系18.4、命題18.5、定理18.6、命題18.7、系18.8、命題18.9と式(57)、第19節の定理19.1から例19.9、第20節の補題20.1から系20.12、第21節の命題21.1から命題21.6と式(58)–(74)、第22節の補題22.1から系22.12、第23節の補題23.1から定理23.9、第24節の定理24.1から系24.3と式(75)–(92)、第25節の補題25.1から定理25.14と式(93)–(103)、第26節の補題26.1から命題26.9と式(104)–(108)、第27節の定理27.1から定理27.13と式(109)–(123)、第28節の系28.1から定理28.10と式(124)–(144)、第29節の補題29.1から系29.10と式(145)–(163)、第30節の補題30.1から定理30.12と式(164)–(186)、第31節の補題31.1から命題31.11と式(187)–(194)の番号をauxで確認した。主稿393–395頁を画像で確認し、変更したMarkdownのローカルファイル参照を検査した。VS CodeのUI操作と外部URLの網羅的な死活確認は含まない。
