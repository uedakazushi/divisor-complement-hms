# 研究ノートの入口

2026-12-12 / v0.38

最初に [研究方針](../00_research_plan.md) を読む。本書は現行の数学的資料と証明の所在を示す。再開に旧bundleや過去の会話は必要ない。研究の主目的・優先課題は研究方針、実際に確認した範囲は [検証状態](verification.md) を正本とする。

## 原稿の分担

| 現行原稿 | 内容と再開箇所 |
| --- | --- |
| [divisor-complement-hms.tex](../papers/divisor-complement-hms.tex)（主稿） | 第3節の一変数平滑化への延長判定と生成手順の持ち上げ、第4節の五次・二重八次の全空間比較、第5節の円筒の挿入による証明案と第6節の座標因子からの非分岐延長、第7–9節の絶対圏・有限群商・全許容有限族の同時実現、全次元のlog退化・Betti復元・socle、CY4の全正multidegreeの整数復元、有限標数の圏の非同値、高次Bockstein。`sec:all-dimensional-log`、`thm:cy4-general-integral-reconstruction`、`subsec:cy4-finite-characteristic` が入口。 |
| [fermat-mirror-models.tex](../papers/fermat-mirror-models.tex)（幾何模型・論文II） | 四つの滑らかな重み付きFermat CY3、八種類の座標境界、有限商とKummer変更、fan・SNC中心・整数モノドロミーと全次元の等号剛性。`sec:BP`、`sec:DM`、`sec:octic-nine-flops`、`thm:mr-extremal-support` と証明書付録へ進む。 |
| [hochschild-polarization.tex](../papers/hochschild-polarization.tex)（論文I） | 一般のstrict CY3に対するHochschild環・BV構造、整数・有理・実係数の偏極復元、複素係数での情報消失、有限Borel/Thom模型、変形障害。序論と「Calabi–Yau類の指定を要しないBV不変量」の節から必要部分へ進む。 |
| [integral-mirror.tex](../papers/integral-mirror.tex)（論文III） | 五次鏡の整数生成・分岐変形・全Hom、ordinary HHとConnes作用、整数負巡回群、文字格子、高次作用、相対HMS・自然鏡座標。未解決の係数を扱う入口は `v20:sec-finite-windows`、`v21:sec-finite-bar-model`、`v21:sec-character-coherence`。 |
| [relative-threefold-model.tex](relative-threefold-model.tex) | 主目標の局所証明ノート。第21–22節の単元格子と条件付きcup復元、K3・整数格子・境界高次構造、Orlov・blowup・KSの具体化を保持する。現在の入口は `sec:divisor-transport` のトーラス内thimble、`sec:cyclic-real-geometry` の対称性と固定点、`sec:floer-comparison` のPBW分類、`sec:cyclic-floer-criterion` の条件付き消滅。残る比較は `sec:remaining`。 |
| [research-notes.tex](research-notes.tex) | 論文を使うための辞書、反例・障害、位相的K理論の適用限界、整数模型、未構成の比較関手、算術データだけからは決まらない高次作用の実現例。論文IIIと重なる完全証明は論文を参照する。 |

四つの論文と二つの研究ノートは、本文と文献を持つ独立した日本語LuaLaTeX原稿である。論文I・II・IIIは上表の現行ファイルを指し、全次元の主稿とは分担している。定理の識別子は参照の安定性のため固定している。

## 主張の状態を読む際の注意

既存資料の証明と再現資産は現行原稿へ統合している。**原稿中に証明があることを、2026-12-12にその全件を再検証したことと同一視しない。** 個別に今回点検した定理・計算・一次資料と未検証範囲は [検証状態](verification.md) に明記する。外部査読・形式証明・先行性の網羅的確認は、それぞれ別の状態である。

HMSの既知入力では、整数grading、有限群への同変性、compact部分圏、wrapped圏、相対Fukaya圏、係数環を区別する。体上の比較から整数HMSを推論しない。GammageのBerglund–Hübsch論文（arXiv:2010.15570、Theorem 1.8）の条件付き2-periodic比較と、局所SYZ論文（arXiv:2105.12863）のstable polarizationを伴う比較を混同しない。単一の滑らかな豊富因子とtoric SNC境界の比較も自動ではない。一次資料の版・定理・適用限界は [先行研究調査](literature-review.md) を正本とする。

原稿内の新規性表示は現行の一次資料調査に合わせて判断する。有限計算はfanの整数条件や有限行列恒等式を検証するものであり、解析的なFloer構成、圏同値、全次数の定理を代替しない。

## 研究全体の目標と達成基準

以下は研究目標の定式化であり、相対HMS・大域HMS・Hodge比較の完成を主張しない。

### 因子補空間から平滑化の族へ

幾何的に指定したクラスの射影的NC CY3 $Y_0=\bigcup V_i$ について、$D_i=\bigcup_{j\ne i}(V_i\cap V_j)$ と置く。normal bundles、log structure、交叉strataの接着と平滑化方向を入力に保持する。各 $(V_i,D_i)$ の相対HMSを全strataのhomotopy-coherent diagramとして構成し、実際のsectorial coverから六実次元Weinstein $M(Y_0)$ を得る。目標は

$$
\mathcal W(M(Y_0))\simeq\operatorname{Coh}(Y_0),\qquad
\mathcal F_{\mathrm{ex}}(M(Y_0))\simeq\operatorname{Perf}(Y_0)
$$

に加え、指定された滑らかな偏極CY3の滑らかな豊富因子補空間 $X\setminus H$ と $M(Y_0)$ を同定することである。abstract descent、数値不変量、dual complexだけからこの同定を推論しない。最初の適用クラスはtoricモデル、境界内の曲線のblow-up、正値性・横断性など、HMSの成立とは独立に検査できる条件で定める。

次に相対Fukaya圏で $H$ と交わる円板を数える変形と、$\mathcal Y/R$ のlog smoothingを比較する。一次のKodaira–Spencer、障害、高次変形、基底変更、bounding cochainsとgeneric fiberの生成を分けて証明し、

$$
\mathcal F(X,\omega;\Lambda)\simeq\operatorname{Perf}(\mathcal Y_\eta)
$$

を目指す。$q=0$ の同値は族の同値を自動的に与えない。HK25 Theorem 1.2の二次元の結果は手本だが、その変形理論・分類を三次元へ移したとはしない。

**一変数での再開点。** [主稿第3節](../papers/sections/compact-smoothing.tex) の系3.2は、射影Gorenstein中心で包含を保つ上の同値から $\dim HH^2(\operatorname{Perf}(Y_0))=b_2(X)$ を導く。$b_2(X)=1$ のときの手順は次の通り。

1. $H^1(\mathcal O)=H^2(\mathcal O)=0$ と、平滑化が一次で自明でないことを確かめる。一般二重交叉の $xy=t$ なら足りる。$xy=q^r$、$r>1$ への変更後はこの検査を使えない。
2. 十分高い偏極の連続した冪を選ぶ。射影空間の次元とイデアルの生成次数を覆う長さを取り、関係の一次変形を積で検出する。幾何的braneを別の組で実現する場合は、系3.6の特殊・一般両fiberの生成と自己Ext消滅を確認する。
3. 一次の相対KSと巻数一のclosed–openの同定を選んだモデルで検証する。ここまで揃えば定理3.5が全次数の一致とsmall relative Novikov圏の生成を与える。変数変換の係数とVSHS・整数markingの同定は別に残る。

商を取らない五座標超平面の和では、五次式の変形126方向から座標と定数倍の21方向を除いた105方向が残る。系3.4の次元障害を、変更後の中心やstackへ流用しない。

**絶対側の比較を再開する箇所。** [定理7.2、7.6](../papers/sections/compact-absolute.tex) は正の面積を $T^{\lambda a_0}$ と交点の作用の差に分け、普遍Novikov体に移す前の有限球面系を使う。小相対圏からの全対象の関手を作ることはこの方法の入力ではない。絶対圏で構成した一次類が非零なら、中心での $HH^2$ 一次元性により高次の差を別の変数変換で除去できる。絶対圏でのsplit生成にはAFOOOのCardyと生成定理を使う。主稿の定理6.6はこの比較を必要としない。

- 零次は球面の任意の有限個のコピーの間の前向きHomを比較すればよい。補題7.3では可算な方程式系を有限部分ごとに解き、同じ対象のコピーを動かす射に沿う望遠鏡を両標的で共用する。典型的な落とし穴は、一つの有限な有向部分圏の包含をMorita同値として扱うこと、自己射の比較まで正則な多角形だけで済ませることである。
- 一次は閉じた列の終点を別コピーにした6・9対象で十分である。単一の球面上の円板泡は $q^1$ から次元だけでは除外できない。全座標因子で交点ベクトルを固定すると、泡の重み $mw$ が $e_0$ に入らない。これが二つの比較で付加条件を分ける理由である。
- [補題7.7–定理7.11](../papers/sections/compact-absolute.tex) で、単純曲線への分解、局所変分、補助切断の標点、並進とcapの向き、有限段階の演算を扱う。自己弦を定数の非退化な弦に固定し、参照データの台を長い帯のある領域に限る。短い断面で閉じた類を作り、標点と絶対類の比例性を使う。AFOOOの演算の符号で横断点の入力は形式として次数零であり、交点のMaslov次数は別の項に入る。
- [補題7.13–注意7.16](../papers/sections/compact-absolute.tex) で二つの変形の一次類を同じ列の射で同時に評価した。先頭の有限列から各望遠鏡への射を単位で正規化し、一次係数が一致する多項式条件を入れる。検出列では参照データだけに追加の座標因子を保つ条件を課す。これらを補助標点の対象に入れず、正則化ではこの条件を外せる。中心の準同値を選べば $\chi'(0)=1$ となる。
- 二次では $e_0+w$ が許される。さらに $x_1$ を $1+cq$ 倍すると長い積の一次係数 $u$ を保って二次係数は $cu$ だけ変化する。基底変更 $\chi$ を高次まで決めるには、他の積や接続で規格化した量が必要になる。

**四重点での別判定。** [主稿・定理3.14–3.18](../papers/sections/compact-diagonal.tex) では狭義半安定・相対双対化層自明・四重点ありを使う。第三syzygyの行列分解と非平滑locusの次元が $t^3$ の上界を与え、対数体積形式の留数と対角の双対が下界を与える。相対一次類を $c$ とし、中心の生成系を自己 $\operatorname{Ext}^{1,2}$ が消える実際のbraneで実現する。$b_2=1$ と中心の包含付き同値等を仮定すると、通常の相対鎖 $z$ で $c^3\cap z_0\ne0$ を示せば、非分岐性と生成の両方が得られる。各精度で長さの異なる鎖を得ただけでは不足する。

**長さの制御。** [定理3.21–系3.23](../papers/sections/compact-bar-bound.tex) は中心の射の次数が隣接しないときに、長さ $d$・内部次数 $d-3$ で二項積のHochschildホモロジーが高い $d$ で消えることを利用する。各精度でのcycleの最長部分を順に境界で消し、長さを固定してから持ち上げる。$C=\bigotimes_i C_{a_i-1}$ の次数三自明拡大では $\sum(1-2/a_i)>2$ が十分であり、二例では普遍族の生成を使わない独立の説明となる。51・78は鎖長の上界で、必要な係数の精度や最短長の主張ではない。次の適用では総代数の同定と相対一次類の検出を分けて進める。

**一様な有限精度の障害。** [命題3.20](../papers/sections/compact-maximal-example.tex) の八成分の例は任意の精度まで線束込みで一致する二つの変形を与える。中心での生成、自己Extの消滅、全空間の正則性、双対複体が球面であることだけでは足りない。変形次元が少なくとも68なので、一次元の場合への反例にはならない。命題3.19では微分の一般階数と非零小行列式から個々の精度を抑える。

**中心で生成を検査する場合。** [命題3.12](../papers/sections/compact-generation-example.tex) は出発対象の自己 $\operatorname{Ext}^2$ 消滅、coneを作る射の始域から終域への $\operatorname{Ext}^1$ 消滅、直和因子間の両向きの $\operatorname{Ext}^1$ 消滅を別に使う。中間対象すべてを剛体にする必要はない。例3.13の $\mathcal V$ は全空間でも六線束から作れるが、第二因子への射影は $tz^{-1}$ により一次から持ち上がらない。自己Extだけの検査が失敗する箇所である。

[定理5.7](../papers/sections/compact-neck.tex) はその条件を小相対圏への延長に使う。基点自由な滑らかな豊富因子、$b_2=1$、固定した中心の同値等を仮定する。一般形で論文IIに依存していた部分は中心を実現する操作と、全空間の生成系の具体的な構成である。定理5.7ではその二つを仮定と有限の生成手順に切り分けた。定理5.6の二例では命題3.12を使わず普遍族から生成対象を直接持ち上げる。

### 五次・二重八次の平滑化と一次類

[主稿第4節](../papers/sections/compact-fermat.tex) の定理4.1では消滅球面を選んだ段階で中心の同値を固定する。球面の総自己射代数は次数0,3に集中する。B側の生成対象は普遍族からaffineな基底変更で持ち込み、トーリックの相対核を使って解消に移す。二重八次の平方完成後の係数は $(u_2,u_8)=(1,256t)$。全空間の生成があると、定理3.9により、制限Yoneda加群から作る有界連接複体のperfect性を特殊fiberで確認できる。特殊fiberだけでの生成に置き換えると [命題3.11](../papers/sections/compact-generation-example.tex) の問題が生じる。

独立に検算するなら、系4.7の $\ell M'(0)k$。中心の $\mathcal O,L(h,1),L(w_i,\chi_i)$ の像を、球面の有限coneと直和因子に表す。これらは先の局所模型の六thimbleとは別の対象である。四つの純冪を $x_i$ で、積の項を $x_1$ で分解し、得られる五つのテンソルの和 $k$ に合成の一次補正を作用させる。$\ell$ は $x_0^h$ の係数を取る。補正は境界上の二項の基底変更で変わるが、この評価では消える。零なら高次の極大小行列式を調べる。余核が自由のままと決める根拠はない。

[主稿第5節](../papers/sections/compact-neck.tex) の幾何的な議論は、命題4.8の一標点模型を用いる。交点数一を使った球面木の次元評価だけでは、因子上の一周期軌道で切れた円筒の交点数を各側に配分できない。補題5.1は有限長で先に切断して、cap側と円板の外側を足す。境界弧で閉形式を零にしないことが重要で、全てのLagrangianが内側にあるので外側では許される。巻数一の法線方向を指定すると球面補正が残り得る。ここでは基本類を挿入するのでrayを忘れる。

補題5.4では作用の隙間で内側を部分複体にした後、もし二次増大の複体で境界なら有限台の原始元の外側を再び線型に変えて直極限での非零性に反する。命題5.5では全wrapped圏を二重化せず、有限個の球面だけに二つの添字を用いる。零になる領域を持つcompact用のHamiltonianをcocoreに使うと定数自己chordが退化する。内側の共通の殻と外側で異なる二組のデータを使う理由である。

定理5.6は以上を用いた非分岐延長の証明案である。接着の一様性、両側の行列式線の規約と混合データを精査する。論文I・IIIの周期からの座標公式を一次比較の根拠として用いない。左辺は小相対圏の分裂閉包で、絶対圏については第7節の別証明を用いる。指定SNC成分からのsectorの構成と一般の相対HMSは残る。

**一変数化の注意。** [主稿第6節](../papers/sections/compact-coordinate.tex) で使うのは被覆群625元・1024元のうち $[e_0]$ が作る長さ5・8の閉じた列である。球面を持ち上げた全族が一因子補空間を生成する必要はない。非零性を検出した後、別の消滅球面系が特殊fiberを生成することを使う。二つの族の和集合に制限した一次類が仲介する。

$r_i=1$（$i>0$）は形式級数環上の代入ではない。各弦列で可能な指数の差は $w$ の倍数で、$q$ の次数を固定したときにのみ有限になる。$q=0$ にも追加の交点が残るため、$\mathfrak m=0$ での準同値をそのまま引用できない。斉次なcone収縮、または弦を閉じた $H_1(W_B)$ 次数を用いる。さらに多変数のHochschild非零性は一般に特殊化で保たれるとは言えない。命題6.2は忘却後の **任意** のcochainを相手にして各項を消すのでこの問題を避ける。

**どの係数を比較するか。** $V_0$ は $W_B$ の相対類を張らない。二つの圏の全ての項を標点忘却で比較しようとすると、追加点だけを持つ零入力の円板は自己chordを閉じて排除できても、異なる二球面を結ぶstripは残る。PS §7の定理を直接使う根拠がない。主稿命題6.3ではこの強い比較は不要である。$D$ 側の計数に重みを付け、$r_0^2$ と $r_1,\ldots,r_4$ を零にした部分でだけ、共通の摂動による同じ解を比較する。$B$ 側で得た全係数を代入する操作と、$D$ 側で付けた重みを消す操作は区別する。

球面木に追加の含有条件を課すとき、切断ごとにその切断に含まれる頂点が誘導する森ができる。実次元差の半分には連結成分数の負と法束の次数の負が現れる。円板には新たなjet条件を課さないので、付着点に正の補正が生じない。これはPS Definition 5.8で必要な負次元の補助空間を排除する議論である。

補題6.4では共通の商にある極小模型間の同型の各係数だけを持ち上げる。持ち上げたbar写像で共役して未知の積を定義すれば、二つの既知の変形が同型になることを仮定せずに済む。補題6.5では四切断の組を同時に動かして固定し、共通の襟の内側でのみHamiltonianを使う。基準複素構造を固定するPS §8の範囲を越える点をこの方法で処理した。従って定理6.6は命題4.8と第5節を経由しない。

**同じ摂動を使わない比較。** [補題6.7・命題6.8](../papers/sections/compact-coordinate.tex) の近似では、端の Hamiltonian と弦は固定する。参照データで正則でなければならないのは比較する零次元の解だけでよい。負の追加交点数は極限の全成分での非負性に反する。追加交点数がすべて零なら非定数球面を排除でき、球面木に集まる標点は円板の接触条件に変わる。固定したデータの解の閉包に入ることを前提にせず、PS の次元式で各成分の接触と境界節点を調べる。

系6.9の未知の多変数模型では、同じ弦列に対する指数の差が $\mathbb Zw$ にあり $w_0=1$ であることが決定的である。環全体での代入 $r_i=1$ は定義されない。各入力、出力と $q$ 次数を先に固定して読み替える。任意の有限部分の多項式条件が解けるので、各範囲での正則データの間に互換性は要求しない。模型の一意性も得ていない。

**自己弦の固定。** [第7節](../papers/sections/compact-absolute.tex) では、自己対の Hamiltonian を零に近付けると端のスペクトルの隙間が消える。先に帯の最小長を面積上界から選び、次に切断関数の微分まで含む曲率積分を抑えるよう自己対の係数を一度だけ小さく取る。同一ラベルの内部節点を持たない順序付き列で非斉次項が残るなら、長い帯で区切られた一方には外部の角がなく標点がある。短い断面で閉じた類の交点数が矛盾する。従って零次・一次で検出に必要な解では内部標点を忘れても同じ $J$ の方程式が残る。これを適用するのは参照極限であり、絶対圏のCF摂動に内部標点の忘却との可換性を課さない。

**滑らかな対の移送で使う切断。** [補題6.5](../papers/sections/compact-coordinate.tex) では $D$ をMoser同定用に固定し、補助系は別に $mD$ に近い四枚とする。相対類の組 $(1,m,m,m)$ は $m>1$ で二つの類のどちらも四枚条件を満たさない。四枚とも $m$ なら相対錐・双対の整数格子は不変で、標点の数が $4ma_0$ でも指数は $a_0$ である。各分割点では同じ凸領域で第三の系を介する。混合圏への包含が随伴次数で準同値となり、有限個のcompact exact braneとその全ての $c$-unital な解を道に沿って運べる。これは小相対圏どうしの結果である。

### 有限群商からの非分岐延長

[主稿第8節](../papers/sections/compact-stack.tex) の定理8.1では中心での三次積の代わりに、相対対角の引き戻しの $H^{-3}$ への全射を使う。特殊化で零になり得る類にも適用でき、四重点と全空間の正則性を要しない。法 $t^n$ の代表をまず一様に短くしてから、有限複体の $H^{-2}$ のtorsion分だけ精度を落とす。逆極限で長さが発散する問題、転送後の長さと幾何的なbarの長さを混同する問題を避ける。全射だけなら法 $t$ までの近似と中山の補題でも足りる。一般fiberでの対角の分裂は全空間の生成にも使える。狭義半安定な場合に相対対角の最小の冪を求めた定理3.14とは結論が異なる。

六次・十次で使うのはBrieskorn–Phamの消滅球面の有向代数である。単純加群をずらすと次数零に集まるが、一方向で隣接する矢の二次積は零であり、道代数とそのまま同一視しない。双対因子数ごとのSerre関手のtraceは導来Morita同値で移せる。これが命題3.22を適用する箇所である。商を解消するのは一般fiberだけでよい。十次の重み一の線形系の基点は補助切断を高い倍数に移して扱う。面積の変数は変わらない。

**中心の別証。** 命題8.6は [Lekili–Uedaの変形分類](https://arxiv.org/abs/1806.04345) から二例の中心を同定する。十次で $p=x_0x_2x_3x_4$ とすると、$x_1^2+px_1$ の平方完成と $x'_0=\sqrt{-1}x_0/2$ によって $(u_2,u_{10})=(1,-1024t)$ となる。射影錐は $HH^2$ の次元で除外できる。非零パラメータの通常二重点は十分高い偶数次数のHochschild群が一次元であり、球面側の下界 $b_2(D)\ge3$ に合わない。十次で二乗の変数を最後に取ると、二群の臨界値を結ぶmatching pathが下のvanishing pathの二重被覆になり、一群のcocoreと交点を比較できる。全ての変異後の基底に同じcocoreを使えるとはしていない。

### 有限族で得た絶対圏を同時に実現する

[主稿第9節](../papers/sections/compact-global.tex) では、有限族の和集合が許容されるとは限らないことが出発点となる。固定した有限個の生成球面の組では覆えない。各組に一点ずつ接するHamiltonian像が作れるからである。組全体を一つのHamiltonian写像で動かした可算個の組を用意し、どの有限リストにも新しい共通の横断的な組を選ぶ。これで上位の族の順序の神経が可縮になる。二つの許容族に共通の上界がなくても、両者を扱う比較の道が得られる。

**剛性を使う場所。** 生成する族での比較関手は $HH^1=0$ により自然同型類として一意になる（補題9.1・9.6）。入力数について有限段の行列と可算個の例外値を使うのは、形式自然変換やその原始元の付値が入力数について一様に制御できないためである。自然同型の類の一致だけから全ての高次整合性は出ない。そこで各台に関してbounding cochainの全解を入れた本質像を同じdg圏で取り、full部分圏の包含で整合する図式を作り直す。個別の解は擬イソトピーで輸送して用いる。この同時実現と、付値環上で全補助データを同時固定する問題は区別する。

**非横断な二対象。** 両方に横断する生成系上の二つの制限Yoneda加群の導来Homを使える。さらに他の模型で各許容有限族のfull部分が既知なら、任意の対象と生成系を結ぶ中間の生成系を選び、二回の生成を合成すればよい。この最後の主張は $HH^1$ の消滅を要しない。二つの圏を比較する $\sigma_\chi$ は付値と先頭係数を保つが、これだけでは変数を固定する結論にならない。

**局所移動と解の指定。** [主稿補題9.15–命題9.18](../papers/sections/compact-global.tex) で重要なのは、Hamiltonian経路の台をこの組が丸ごと避ける点である。時間が短いだけでは交点の向きの線と次数がそのまま固定されるとは言えない。小球の外の生成系なら両方が固定される。全解の本質像の等式から個別の解の対応は決まらないため、基準模型から生成系を含む模型までの包含と逆輸送を選ぶ。この選択により、接する複数の台を別々に動かし、全入力数の演算を同じ一つの有限族で計算できる。小相対圏からの比較では、定理10.14の台と接続の仮定を使う。

**零面積で固定できるもの。** [主稿命題7.5の証明](../papers/sections/compact-absolute.tex) では、定数三角形の摂動で変わり得る積を残した。比較の零、一入力のホモトピー項が面積零で消えればよい。異なる接続を持つ同じ台の境界標点を動かすときは、局所係数の縮約を積分の中で取る。解ごとに指数を追加する前の面積は、有限族の全ての枝を除いた開集合上のコンパクト台の二形式で一様に評価できる。

### 規格化された変数変換をどう計算するか

[定理9.11・系9.12](../papers/sections/compact-global.tex) の $HH^1=0$ は特殊fiberの条件であり、一般fiberの補題9.3とは証明が違う。比較を二つ合成しても中心で恒等になるとは限らない。有限長・有限精度で半線型自己同型の冪単部分を取り、底の変化だけを残せば、対数が取れて式(9)に帰着する。中心上の比較を指定しなくても、消滅球面を指定して一次係数を一にした $\chi$ は一意となる。

精度 $N$ で入力数を増やし、各 $1\le n\le N$ で式(9)の係数行列と拡大行列の階数が違うことを確認する。その長さまでの関手方程式に線型項の逆も未知数として加える。解があれば $\chi$ の $N$ 次までの値は一通りである。例9.13の四本の道の複比はこの手順を検査できる。四例では高次の幾何的演算の計算がなお必要で、注意7.16の単一の積の測定だけでは決まらない。任意のMorita同値、体上だけの比較、周期に合わせた座標選択に対する一意性は含まない。

**四例に共通の短縮方法。** 命題9.14では二項積の内部次数 $2-d$ の $d$ 入力cochainを、内部次数 $d+1$ の鎖に双対化する。生成の計算に使った $f(l)\le4$ が $f(l)\le0$ に替わるので、最大の双対因子数は $h+1$、入力数の上界は $3h+2$ になる。法 $q^{N+1}$ でも同じ二項積の消滅が使え、各精度で長さを取り直す必要がない。生成に用いる鎖長の上界 $51,60,78,96$ と変数の一意性に使う入力数 $17,20,26,32$ を区別する。

### 二つの演算と平滑化座標

[主稿第10節](../papers/sections/compact-two.tex) の $U,V$ は二項積を固定した後の係数であり、中心の圏は普遍族の形式的原点ではなく $(1,0)$ の軌道にある。幾何での一次変形の空間は一次元、二項積だけの代数の変形空間は二次元である。後者の重みは $e,h$ で、入力数は $3e+2,3h+2$ に換算する。両側の双対部分を独立に単元倍できるので、未規格化の $P$ の二次係数の差は不変量にならない。

四例では $Q_n$ の球面族を使うと、$W_h$ の真部分列では線型項以外の関手成分も演算も次数と端点から零である。従って極小模型の二項積を合わせた時点で最高入力数の一つの値 $P$ を読める。式(11)には両側で同じ規格化の $U$ と $P$ だけが必要で、ミラーの単項式に対する較正定数は不要である。$e=2$ では五入力の完全項を消す基底変更を八入力に反映させる。元の道代数でのshuffle和に同じ真部分列消滅を仮定しない。

**低い方の双対鎖。** 補題10.7の立方体モデルでは、直線箙の双対を一つの区間か点として記録する。隣の始点までの矢の個数が負になるセルを相対部分に入れると、多重barの積で残るのはちょうど両端の面である。命題10.8の外積は $e=1$ で16対象・120語、$e=2$ で27対象・2520語となる。後者では同じ27対象に限って $[\mu^2,H]=\mu^5$ を解き、$\mu^8+\tfrac12[H,\mu^5]$ を評価する。局所解の差による寄与は完全項になる。

**基底の整合。** $W_h$ の頂点だけを選ぶと、矢の倍率の周回積が一である根拠が失われる。定理10.9では逆向きの対角移動を座標番号の降順に分けた後、閉路を一点に射影する。正方形の各二経路の積が同じことで周回積を決め、辺と双対の積で全頂点の次数三の倍率をそろえる。追加対象には二項積の情報だけが要る。58・64・92・96は十分な個数で、最小性や生成は主張しない。

**残る計数。** $P$ には表の語を使えるが、鎖レベルの真部分列は極小模型と違い消えるとは限らない。法 $q^3$ での実際の比較には交点数二の寄与と交点数一を二回使う移送の項をともに含める。第7節の一次の検出列と混同しない。開閉写像を使う別案では、絶対圏の指数による微分と因子挿入の比較、負巡回開閉写像と接続の整合が要る。特殊fiberでのtraceの一致だけでは級数の単元倍を固定できない。

### 曲率を残してから解を移す

[主稿補題10.10–系10.15](../papers/sections/compact-supports.tex) の順序が重要である。$H^1(L)$ が消えない台では、二つの変形を比較する関手の零入力が $q$ の一次から現れ得る。初めに解を固定しておくと、生成部分へのHochschild制限の核の非輪状性から得られる原始元のうち、この成分を使えない。曲率を残して生成部分だけで形式同型を指定し、全体で延長してから解を移す。必要な一次の幾何的検出は元の球面の列に限られる。

離散係数の解を先に選ぶ場合と、$q_\mathrm{sm}=\chi(T^\lambda)$ を代入してから全ての正付値解を加える場合は、生成球面を介して体上のperfect包絡が一致する。個々の解が離散係数に降りるとは限らない。移動による同型の持ち上げには各解ごとに付値の刻みを小さく取る。交点の基底を作用で変える段階には体が要る。

有限族ごとに存在する比較の間の自然変換を全て選ぶ必要はない。生成球面を固定した体上の同値の自然同型類が有限なら、各台の全解の本質像を保つという条件に有限交叉性が使える。この方法で選んだ同値は各解の対応を一意にしない。非自明な定数接続を加えるには、零面積の積を局所系込みで比較し、中心の生成も保たれることを示す必要がある。

### 相対円板の交点数と生成元の選び方

[主稿第11節](../papers/sections/compact-periods.tex) では $D\cdot\pi_2(X,L_i)\subset d\mathbb Z$ を使う。一枚の台への円板と球面を排除するにはこの条件で足りる。相異なる台をたどる多角形も全部 $d$ の倍数にしてしまうと、生成部分の相対一次類が消えて非分岐性を検出できない。meridian の指標の制限が各台で自明でも、平坦枠の交点での比は交点によって異なり得る。一つの指標が同時に取れるかは全ての $H_1(L_i)$ の像の和で割った群で確認する。

五次で超平面 $H$ の切断の $d$ 乗を少し動かすと、古い構成領域全体で根が取れ、元の256球面の交点での比を全て一にできる。命題11.7の $HH^4$ の次元差は包含を保つ中心のHMSのもとでの障害である。定理11.8はこの仮定を外す。新たに作る球面対は二交点で異なる倍率を持ち、局所系を対象に加えずに非生成を示せる。二球面の往復の積は $q$ 倍の単元なので、中心で同型でない二対象が一般点では同型になる。この値は自己弦のゲージ変更で消せない。

定理11.11で重要なのは、中心を生成する有限族、一次類を検出する二球面、一般fiberを生成する256球面の役目を分けることである。前者には解がなくてもよい。補題11.10により線束族を加えて曲率を許したまま構造を延ばし、両側で実際の持ち上げがある部分に戻す。一般鏡では256球面の部分圏が非零でsmoothなので、右随伴と三次元CY双対性により生成する。新しい中心が生成されるとの逆向きの推論は定理11.8に反する。

**交点数一を許す場合の未解決点。** 単一の台に境界を持つMaslov零の単純円板の仮想次元は無標点で零、境界に標点を置くと一である。評価鎖が境界であることから、その鎖が零とは言えない。絶対側の解の一次補正の原始元を相対側でも作るには、同一ラベルの帯の両端に無摂動の長い区間を置き、中央だけ固定したHamiltonianを使う方法が考えられる。中央区間の長さを変えて、対角と自己弦を経る分裂の間の鎖を作る。評価と符号、接着の検証は未完であり、第11節には使わない。

### 高次切断と分岐基底変更

[主稿第12節](../papers/sections/compact-subdivision.tex) で使うのは五次と $D\in|dH|$ の滑らかな切断である。超平面の系を $W_H$ に置いた後、$D$ を $H$ の $d$ 乗の近くに取り、外側 $W_D$ を切る。内側に支持を固定した共通の四補助因子による比較では、各相対指数 $a$ は $da$ になる。四枚分の総交点数を使うと誤ってさらに4倍になる。一般の滑らかな切断には対を運ぶ。小相対と絶対の変数変換の関係を保つには、$\psi_H$ の一次係数の同じ $d$ 乗根を両方に選ぶ。$q=T^{\lambda_H/d}$ で、$s$ の付値は $\lambda_H/d$、旧 $t$ は $\lambda_H$。元の球面族上での同値は一般fiberで生成まで与えるが、中心での像は真部分圏である。

[定理12.5・命題12.6](../papers/sections/compact-graph-chain.tex) と命題12.7は、中心の同値を探す際の試験になる。$d+1$ 個の球面と線束の各列で、単調な経路は基底、隣接する往復は変数倍である。どの中間対象も残りと旧部分からは生成されない。両端が旧同値で対応するかは別途調べる必要がある。列を一つ付けただけのA側には各超平面の独立な一次類がある。中心の同値が存在するなら、全体の $HH^2$ の制限はそのうち同時に動く一次類の直線に限られる。これは単に対象数や $K$ 群の階数を増やすより強い検査になる。

二次切断では双対複体の面数は $(15,55,80,40)$。旧256対象を含めて768対象以下の線束による捻りがB側の生成系を与える。第14節ではこれとは別に、各列で実現できる中間の線束を用いた生成系を与えた。$HH^4$ は138次元、$HH^3$ は341次元、次数二の元で消える部分が204次元である。[第13節](../papers/sections/compact-subdivision-hh.tex) の全次数の計算と [指標付きcup環](../papers/sections/compact-subdivision-cup.tex) は全ての $d\ge2$ で必要条件を満たす。特に二次では指標から次数三同士の積を零と結論できないが、再細分して旧中心への直像を用いると解決する。この環同型が特定の関手と両立するか、BV作用と両立するかは未確認である。

### 形式円板上の列と複数の列の問題

[定理14.9](../papers/sections/compact-chain-formality.tex) は列だけなら全高次積を比較できることを示す。対称性は中心だけあればよい。双対加群を両端から解像すると、入力数 $3l-1$ の障害群を挟む二項は往復代数の導来traceの双対の $l-1,l$ 次になる。一方が零、他方が $q$ 倍で消えるので、法 $q$ の形式性が形式円板まで延びる。この計算では積だけからの無条件の形式性や、変数変換の決定は得ていない。

[定理14.10・系14.11](../papers/sections/compact-chain-mixed.tex) は、旧部分に一列を付ける操作で混合射を独立に仮定する必要をなくす。絶対側では旧対象との交点の重みが二つだけなので、$t=q^d$ に沿う係数制限後の中間対象の右・左Yoneda加群は、第零対象から $d-i$ 個、最終対象から $i$ 個の表現可能加群に分かれる。鏡側では $\pi_*$ の付値で同じ分解を得る。中心でも導来テンソル積による合成が擬同型となる。ただし旧同値と列の同値を貼るには、両端の二対象への制限のgraph両側加群を同定する必要がある。個々の像や二項積だけの一致では足りない。

[二次での十組の生成](../papers/sections/compact-cap-window.tex) は、四重点上の対角に対応する $\mathbb P^1\times\mathbb P^1$ で非連続な二元集合が必要になる。三次以上では旧三重開交叉上の六角形のファンの曲面に、全ての一組ずつの捻りからの非零右直交がある。[定理14.12](../papers/sections/compact-cap-algebra.tex) の二次の模型は、旧全空間上での
\[
 \mathcal T_{IJ}=\mathcal O(-E_{I\setminus J})\oplus s\,\mathcal O(E_{J\setminus I}),\qquad s^2=t
\]
という射を有理関数として掛ける。空集合と二元集合十個を取り、旧全空間の同じ相対非常豊富束の四冪の自己準同型層を掛けてから導来大域切断を取る。中心では代数自体を $s$ で導来還元する。異なる三つの中間対象の次数零の合成がちょうど一次になる必要がある。同じ一つの列を十回使うだけでは、この条件を検査できない。

[定理14.14](../papers/sections/compact-sphere-span.tex) で旧球面とその移送が張る格子は、meridianの剰余指標と超平面類の積の核である。二次で追加する85球面は中間ホモロジーの有理基底を取るための個数である。これらの像から候補を選ぶときには、一般fiberで同型になる必要がある対象に対して出発球面を揃え、補空間では異なる像を選ぶ。三対象の合成だけでは端点の過不足を検出できない。

### 旧端点を検査する理由と根線束による比較

一列の場合、[定理14.19](../papers/sections/compact-endpoint-trace.tex) は旧同値で対象が合うときに、両端のgraphの整合を導く。極小な二対象代数の高次自己同型で残る二方向を旧円板の一次変形と弱いCY traceで区別する。後者にはGanatraのcompact exact圏のtraceを和集合に使う。円板の比較には、旧変数の上での同値を先に取る。分岐後だけで与えた自己同型は、係数環を $q^d$ で割ったところに中心から見えない自由度を持つ。

[21球面の配置](../papers/sections/compact-sphere-tree.tex) では、実五次の実成分の十個の球冠を別々に越えるグラフを取る。共通始点と十個の中間対象は三つの相異なる中間対象での一次係数も含めて二項積を再現する。しかし球面の終点どうしにも二交点しかない。[補題14.21](../papers/sections/compact-endpoint-obstruction.tex) では旧端点 $12,34,25$ の間に少なくとも $10,8,8$ 次元が必要になる。さらに共通二切断・終点上の共通対数・中間が片方で終点と同型という条件が揃う限り、終点を合わせると中間一対で少なくとも8次元になる。球冠の形だけを変える方法はこの制約を受ける。別々の切断で作った列の移送ではこのフィルトレーションを仮定できない。候補の検査は中間だけでなく終点の射から始める。

[定理15.1](../papers/sections/compact-root-tilting.tex) の $A_\alpha(v)$ は全指標を同じ半安定細分上に載せる。単体上で最小値を取った関数をそのまま細分上の線型補間とすると、四成分上の八面体の中心で誤る。三対角の欠損のうち非零なのは高々一つなので、符号が変わるときの負のリンクに錐点がある。これで全ての対の高次直像が消える。中心に移る際には、$s^d=t$ の各直和因子を残して $s$ 倍の直前の因子の像で割る。[定理15.5](../papers/sections/compact-root-windows.tex) の法 $s$ の射では、$j$ 番目の成分の台は $\alpha_i-\beta_i=j\bmod d$ の成分の和になる。

[定理15.8](../papers/sections/compact-root-windows.tex) により、まずこの中心の代数を旧部分の対応ごと補空間の有限個の対象で実現すればよい。有限個の実際の台で像を作り、和集合へ曲率付きで延ばして像の側に戻す。逆向きの生成は使わない。変数の一次非零性をここで仮定すると、分岐後にしか旧球面の変形が見えない場合を取り落とす。未知の級数を先に比較で作り、旧球面上の最初の非零次数を比較して位数を確定する。一般fiberでは旧球面族が生成する。この議論自体は中心での生成を使わない。指定した旧比較を保つときの生成は第18節で扱う。

### 旧部分の四対象と八つの捻り

[主稿第16節](../papers/sections/compact-root-ladder.tex) の判定では、旧部分への制限加群を各候補のデータとして一から構成する必要もなくなった。十分高い偏極 $H$ を固定し、旧四対象 $H^{-b-j}$（$0\le j\le3,\ b\ge2$）からの射を指標別に取り、隣接する旧対象との二項積を比較する。Koszul複体を使うと次数零への集中と切断の作用が全ての負の捻りに伝わり、重み付きの層が決まる。非零指標ごとに用意する八つの対象では、自己射と前向きの射の次元・次数に加えて、隣接射が旧対象からの射に忠実に作用することを調べる。既知の相対変形の存在と旧比較は使うが、新対象間の三入力以上の演算を比較の独立な入力としない。

この判定は旧部分への制限だけを使うと壊れる。[例16.12](../papers/sections/compact-root-kernel.tex) の二次の場合、$T_J$ を旧対象との三角で取り替えると左右の制限が同じまま、別の指標からの射の直像が構造層から特異 locus のイデアルに変わる。[定理16.1・16.3](../papers/sections/compact-root-defect.tex) の余錐では通常の内部Homへの移行で増える項も追える。逆に定理16.13の各指標の関手が先にあれば、十分大きい正の差の混合射について次数の集中だけで核を復元できる。

定理16.15で使う要点は、特異な中心のperfect圏について、制限加群に作用する平滑化類が冪零であればその加群がperfectになることである。全忠実な像が旧比較を保つ場合、平滑化類の作用は周囲のproper圏での自己射から来る。解がない対象にも適用できる。系16.11を球面で実現できれば、像は球面のsplit閉包に等しい。補空間全体の生成については、系16.16で残した直交因子を系18.8で除く。

### 端点と移送の制約

[主稿第17節](../papers/sections/compact-tube-form.tex) により、超平面切断で一般点が同型となる二対象の差は、中心に台を持つconeの射の交代長で比較できる。原始格子上の形式は負の交叉形式である。次数 $d$ では旧部分上で両辺が $d$ 倍となる。全原始空間への拡張には旧比較を保つ全忠実な像を仮定する。

[二重被覆](../papers/sections/compact-double-transport.tex) の反不変部分では旧部分の直交補が84次元、その中の根基が52次元、商が種数16の曲線の一次コホモロジーである。各枝を別々に移送しても旧部分への射を保てるが、系17.8の共通の移送の異なる冪は指標別Euler数を変え、中間球面の同時比較を妨げる。一般の移送の排除や、各指標を表す候補の選択はまだできていない。

### 旧比較を保つ全忠実性からwrapped圏へ

[主稿第18節](../papers/sections/compact-proper-generation.tex) では、compact exact圏をwrapped圏の局所的にperfectな部分 $\mathcal P$ に含める。ここでの条件は、全てのcocoreからの射の総次元が有限であること。二球面の往復積で検出した相対一次類を、第5節の円筒の比較によりwrapped圏のHochschild類の制限とする。指定された旧比較を保つ全忠実な像は二球面を含むので、定理16.15を今度は $\mathcal P$ の中で使える。$\mathrm{HH}^0(\mathcal P)=\mathbb C$ により直交因子を除ける。

この次数零の計算で使う [命題18.7](../papers/sections/compact-proper-cover.tex) の要点は、$f_5=0,\ g_d=1$ の被覆にcocoreを持ち上げ、追加したhandleで閉じた後に球面捻りの三角を使うことである。制限は追加のcocoreで割る操作で、両端は同じlinking diskの $2d$ だけ異なるshiftになる。被覆から降ろすのは射の積の計算だけである。消滅球面の射影が埋め込みである必要はない。また、各cocoreの周期射が一つのclosed–open類から同時に来ることは使っていない。

制限右加群によるwrapped圏の有界連接圏への全忠実関手の後、定理18.3を使う。平滑化の次数二の作用で各対象に対して有限個の射を選べるので、perfect部分に一様な生成段数があれば、同じ上界が有界連接圏で使える。単純切断からの極限では有限次元性が必要である。これにより旧比較を保つ全忠実関手の構成が、補空間の両圏と平滑化を同時に扱うための次の課題となった。一般の最大退化に対して同じ周期射が得られるとは結論していない。

### 旧加群の実現と球面性を分ける

[主稿第19節](../papers/sections/compact-meridian.tex) の二つの段階を区別する。次数 $d\ge2$ の切断を超平面切断の $d$ 重化近くに取る。旧部分からの射を取る関手 $V$ は旧領域へのViterbo制限であり、巻数一の類 $m$ はその上で零になる。一方で [固有部分による商](../papers/sections/compact-meridian-period.tex) では $m$ が可逆になる。従って $\operatorname{fib}(m_L)$ は右properで、その制限は $V(L)$ と $V(L)[1]$ の和になる。この和に対してだけ制限後の射のconeを使ってよい理由は、分母のconeが制限の核にある屋根を、核内の右properなconeを持つ屋根に取り替えられるためである。冪等射の持ち上げは使わない。

制限後の全ての重みでこれを行うには、各重みを一つずつ持ち上げられることが必要になる。[補題19.6](../papers/sections/compact-meridian-basis.tex) で超平面補空間のwrapped圏の整数基底を計算したため、直和因子を外したViterbo商が使える。各指標の旧加群はこれで実現できる。[定理23.6](../papers/sections/compact-lift-generation.tex) によって、得た固有対象は全てcompact exact球面から有限coneと直和因子で作れる。

二次で一つの二元集合 $I$ を固定する。次の二つの計算は同じ旧加群を目指す。

1. 旧制限が $H^k|_{E_{I^c}}$ であるwrapped対象 $L$ を取る。命題19.8では自己射の負次数と一次が零、零次が単位、二次が $m_L$ で生成され一次元であることが必要十分である。これは $L$ 自身が球面であるという条件とは異なる。例19.9で対応する鏡の層は $v_I=0$ の成分の和の構造層の捻りである。$\operatorname{fib}(m_L)$ は必ずcompact exact球面でsplit生成されるので、ここで作った対象を第16節の候補にできる。
2. [一交点の消滅円板](../papers/sections/compact-thimble-branch.tex) の特異圏での像を $H^k(E_I)|_{E_I}$ と比較する。この同型だけで [定理20.7](../papers/sections/compact-singular-replacement.tex) の二つのconeを使える。自己射の比較には特異圏の二周期性と三次元双対性を合わせて使う。異なる捻りの混合射には系20.8で商の射から特異圏の射への写像が必要である。

[旧端点の直交条件](../papers/sections/compact-tube-orthogonal.tex) の上限四は共通の始点を持つ特定の木の旧端点に対するもの。四枝の実在も保証しない。特異圏での一対象の比較や個別の移送を排除しない。[指標別Euler数](../papers/sections/compact-character-lattice.tex) も交代和だけであり、候補間の次数零の積の決定は別に必要である。

### 一つの旧比較で追える対象と捻りの区別

[補題25.1・25.2](../papers/sections/compact-point-component.tex) の解消への同値は、最初の壁で構造層と固定点のKoszul複体を一緒に移す。最終の扇は最初の星状細分を細分している必要がない。選んだ例外成分が全て同じ面に入るよう支持式を保てば十分である。[定理25.3](../papers/sections/compact-component-twists.tex) の相対核は第五成分を加えるときにも使える。[定理25.5](../papers/sections/compact-single-root.tex) では終点を $V_{\mathbf0}$ に選び、商への射の次数から円板の相対shiftを決める。一般の旧自己同値の変更では $\psi_H,\psi_{\rm abs,H}$ がともに変わり得る。$\chi_H$ は変わらない。

[定理25.7](../papers/sections/compact-meridian-action.tex) の節点を回る作用は全空間の四次球面対象の捻りから来る。[補題25.9](../papers/sections/compact-pair-loops.tex) の移送と [定理25.11](../papers/sections/compact-rotation-action.tex) の回転を使うと、同じ旧比較で旧固定点の125指標と、それらの捻りによる軌道を調べられる。[定理25.12](../papers/sections/compact-point-ideals.tex) では一つの指数を一ずつ増やす非分裂拡大が逆球面捻りになる。各指数が1以上4以下で一つが1のときに、全空間上のKoszul分解で余分な同変射を除ける。商と核は旧制限の重み一と零に対応する。

**旧特異圏の整数群。** [補題26.1・定理26.3](../papers/sections/compact-point-reflections.tex) で、冪等完備化前の特異圏の $K_0$ は数値群と一致し、点の反射だけで平方二の全ての元を得られる。鍵は $e=2r_0+\sum_i r_{\chi_i}$ の直交補の整数基底である。隣接する点の反射で一つのEichler変換を基底全体に伝え、二つの双曲平面を使って整数行列を簡約する。

**高さの移送。** [補題26.4・定理26.5・系26.6](../papers/sections/compact-point-heights.tex) では台が次元一以下の部分の飽和を使う。五成分とその上の曲線のEuler対は重み付きグラフのLaplacianで階数四である。高さの移送は四つのEichler変換の積で書ける。非常に豊富な線束では一つのEichler変換で同じ作用を得られず、平方二の反射で書くと少なくとも十個を要する。一つの旧比較で十指標の各初期値を選んだ後、同じループを反復して全ての高さで両重みの類を実現する。

**次の検査。** 定理25.5で $N_{I,0}$ を一つの旧円板に合わせ、系26.6の高さの移送で得た像と $N_{I,1}$ を特異圏で比較する。[定理26.8](../papers/sections/compact-point-detection.tex) により、候補を固定点の自明指標の剰余体 $P$ に戻す同値で、指定層を $B$ に移す。$\operatorname{Ext}^n(P,B)$ 上に四方向の一次の射の積を前合成する。全空間でのExtが消える上限以降の偶数 $n$ を一つ使えば十分である。$B$ が層なら全空間が正則な四次元で第一変数が点に台を持つので、$n=4$ でよい。移送後に複体になればその上側のコホモロジー次数も加味する。命題26.9では節点の二周で整数作用を変えずに、別の円板から入る偶奇の射の次元をともに一ずつ増やせる。式(108)が零になる場合は、同じ整数作用の別の語を試す余地がある。

[定理25.14](../papers/sections/compact-marked-chain.tex) は、選んだ両端を保ったまま $d$ 枚の切断を挿入して旧部分と一列を比較する。補助切断には全グラフを避けるpencilの別の滑らかな一枚を取る。一般ファイバーで全体を生成する一方、中心では $I$ の同じ側の二成分の交叉上にある例外曲線の $\mathcal O(-1)$ が右直交に残る。

### 消滅円板からの生成と残る混合射

[第23節の生成](../papers/sections/compact-lift-generation.tex) では上の被覆で一般線型関数 $p=h/w$ を取り、下では $t=g_d/h^d$ を使う。上の外向き半径は $t=p^{-d}$ で下の節点から零への内向き半径になる。軸は固定される。二次切断では下に425本、上に850本の円板を取れる。内側の一枚の円板 $L$ の $HW$ は $\mathbb C[m]\oplus\mathbb C[m][-4]$ で、巻数一の作用のfiberは実際の二球面の間の射のconeになる。被覆での全ての持ち上げを同じWeinstein模型のcocoreにすることで、下でもそれらの円板が生成する。二つの切断に対する高さ付き候補の同時実現はこの議論には要らない。

[定理22.9](../papers/sections/compact-meridian-lifts.tex) により、二次切断で必要なのは、適切な80対象について高さの低い側からの零次の射が旧層間の射に一致し、一次が消え、二次が零次を旧線束を経由する射で割ったものになること、負次数と逆向きの二次以下が消えること、各自己射が命題19.8を満たすことである。二次への商写像は巻数一の作用で指定される。選んだ一組でこの条件が破れても他の選択の不可能性は従わない。[定理22.8](../papers/sections/compact-lift-mirror.tex) の等高の異なる二指標では持ち上げの間の射は全て零でも、旧制限の間では一次や二次が残り得る。旧層の全Extをそのまま使うことはできない。

[超平面での一円板の同定](../papers/sections/compact-thimble-skyscraper.tex) では、旧同値を選べば一つの消滅円板を商の固定点の自明指標の剰余体にできる。この段階では指標を替えるときには同値も動かした。下記第25節では移送の計算により一つの同値に固定できる。先頭52指標は数値群の整数基底を与える。[定理24.1](../papers/sections/compact-root-grothendieck.tex) の計算はこれと別に、高次切断の全中心での整数群を決めている。

### 局所操作と標識付き変形

最初の一般目標は、境界内の曲線のblow-upを、境界切断・Orlov成分・cup・restriction・全strataに適合するWeinstein操作として実現することである。例外因子を境界に入れない操作では開補空間も変わるため、一律の不変性を求めない。正種数中心ではOrlov成分 $\operatorname{Perf}(C)$ を保持し、通常のtilting代数の存在を一般論の仮定にしない。

固定したambient $A$ と $P$ に対する $\theta_s$ の分類、非標識の幾何的moduli、非標識の圏の変形は別問題である。Seidel Lemma 2.12によるobject-level uniquenessだけからderived deformation functorの同値を推論しない。$H^0(-K_V)=\mathbb C^{30}$ は切断空間であり、scalar・ambient automorphism・marking忘却の同一視を整理する。smooth K3切断を含む全切断空間を一様なexact stop変形で実現したとはしない。非自明な族を扱うには係数・B-field・bulk・curvature等の対応する構造を指定する。現在のpencil $s_\tau$ は $\tau\ne0$ で対が同型となるため、それだけで非自明な幾何学的mirror mapを構成したとはしない。

### Hodge理論の目標

族の相対HMSから、次数と完備化を整えたcyclic realizationについて、Getzler–Gauss–Manin接続とhigher-residue pairingを鏡のGauss–Manin接続とpairingへ対応させる。その後log extension、nearby cycles、整数markingを加えて、

$$
\bigl(H^3_{\lim}(\mathcal Y_\eta;\mathbb Z)/\mathrm{tors},
F^\bullet_{\lim},W_\bullet(N),N,Q\bigr)
$$

を比較する。鏡の周期、整数周期の標識を固定したmirror map、Yukawa結合と種数0の数え上げを到達点とする。正規化の選択を忘れてcanonical座標を主張しない。

Fukaya圏のcyclic realizationが自然に与えるのはA-modelのquantum VSHSであり、元の複素多様体の古典的Hodge filtrationではない。シンプレクティックな圏が一定のまま元の複素構造を動かせるため、裸のwrapped圏から元の一般のMHSを復元する定式化は採用しない。比較対象は、指定した相対構造・変形・整数markingを伴う圏から構成するミラー側のHodge理論である。

特異中心の $\operatorname{Perf}(Y_0)$ やその通常のperiodic cyclic homologyだけで、選択した平滑化のLMHSは定まらない。平滑化の族とlog nearby-cycle realizationを別に構成する。複素化で消えるtorsionをcyclic homologyから復元せず、整数K理論等の比較は別に扱う。

[Ganatra–Sheridan, arXiv:2511.04498](https://arxiv.org/html/2511.04498v1), Theorems 1.15–1.17は、同論文の構成条件とsmooth subcategory・grading等の仮定のもとで接続・pairingを保つVSHS比較を与える。本研究の未解決点は、その一般原理ではなく、NC貼り合わせから得る実際の相対圏への適用、log極限・整数構造との互換である。[Iritani, arXiv:0903.1463](https://arxiv.org/abs/0903.1463)のK理論・Gamma classによる整数構造は設計の模型であり、そのtoricの定理を一般CY3へ直接用いない。

局所LGの値、反標準切断、CY3の平滑化変数を区別する。局所Fano/LGの消滅格子は最終的なコンパクトCY3の $H^3$ と同じものではない。K3のType IIIモノドロミーと、CY3の最大指数のモノドロミーも区別する。

### 公表単位と一般性

最初の完成目標は、現在の $V=\operatorname{Bl}_{\mathbb P^1}\mathbb P^3$ と指定非toric四成分境界に対する相対HMSである。次に曲線blow-upの操作定理と一つの実際の大域適用をまとめ、最後に族・周期・整数・log極限へ進む。五次は構成全体の検証例とし、[GHHPS, arXiv:2406.05272](https://arxiv.org/abs/2406.05272)等の既存compact HMSと比較する。一般係数、非Fermat表示、高Picard数だけで新しい適用範囲とはしない。

Gross–Siebert側の壁越えとFloer側の接着の比較は、上記構成をさらに強める課題である。Argüzのmirror equationsとAAK比較を既知入力とし、指定コンパクト化の相対関手と大域平滑化を保つHMSへ持ち上げる。文献の仮定と適用限界は [文献比較](literature-review.md) を参照する。

## 三次元の相対HMSと貼り合わせ

### 目標と局所境界

研究全体の第一目標は、滑らかな射影CY3 $X$ と滑らかな豊富因子 $H$ に対し、指定した鏡の最大退化中心 $Y_0$ を構成して

$$
\mathcal W(X\setminus H)\simeq\operatorname{Coh}(Y_0),\qquad
\mathcal F(X\setminus H)\simeq\operatorname{Perf}(Y_0)
$$

を証明することである。$\operatorname{Coh}$ は有界導来圏のdg強化を表し、Fukaya圏には必要な導来化とsplit closureを施す。係数と整数gradingは比較ごとに明記する。CY4の整数不変量・復元結果は独立した成果として保持するが、それだけではこの幾何的HMSを構成したことにならない。

SNC中心を $Y_0=\bigcup_iY_i$、$D_i=\sum_{j\ne i}Y_i\cap Y_j$ と置く。$\omega_{Y_0}\simeq\mathcal O_{Y_0}$ なら随伴により $K_{Y_i}+D_i=0$。双対複体が閉PL三次元多様体なら、頂点のlinkである $\Delta(D_i)$ は $S^2$ となる。最初はrational surface strataを持つこの最大境界を扱う。元の $H$ は $K_H=H|_H$ が豊富な一般型曲面であり、$D_i$ とは異なる。

境界には、Lutzのlog CY3の文脈のtype III surface、すなわち $\omega_{D_i}\simeq\mathcal O_{D_i}$ と球面状双対複体を持つSNC曲面を含める。**各 $D_i$ 自体が滑らかな全空間を持つKulikov退化の中心であることは課さない。** HK25 §2のmaximal normal crossing Calabi–Yau surfaceを用い、§3の狭義のtype III条件とは区別する。

滑らかな三次元多様体 $V$ 内のSNC因子 $D$ では、超曲面のconormal sequenceから

$$
\mathcal T_D^1=\mathcal E xt^1(\Omega_D,\mathcal O_D)
\simeq\mathcal O_V(D)|_{\operatorname{Sing}D}.
$$

二重曲線 $C=D_a\cap D_b$ への制限は

$$
N_{C/D_a}\otimes N_{C/D_b}\otimes
\mathcal O_C(\text{三重点})
\simeq\mathcal O_V(D)|_C.
$$

四座標平面の和 $D\subset\mathbb P^3$ では右辺は各二重線上で $\mathcal O_{\mathbb P^1}(4)$ であり、$d$-semistableではない。各側の自己交叉 $1+1$ は、二つの三重点を持つKulikov中心の三重点公式 $-2$ と異なる。Fano三次元多様体の反標準SNC境界に一律にこの追加条件を課すと、自然なトーリック出発点まで除いてしまう。

### 貼り合わせる関手の図式

境界 $D_i$ の整数混合Hodge構造がsplitなら、HK25 Theorem 2.22から四実次元Weinstein鏡 $F_i$ を得る。次の局所課題は、これを六実次元のstopped Weinstein多様体／sectorの境界に実現して、次の図式を自然準同型まで可換にすることである。

$$
\begin{array}{ccc}
\mathcal W(F_i)&\xrightarrow{\ \cup_i\ }&
\mathcal W(M_i,\mathfrak f_i)\\
\downarrow{\scriptstyle\simeq}&&\downarrow{\scriptstyle\simeq}\\
\operatorname{Coh}(D_i)&\xrightarrow{\ i_*\ }&
\operatorname{Coh}(Y_i).
\end{array}
$$

$F_i$ は境界のLiouville hypersurfaceとして指定し、sectorではそのcollarによる安定化を用いる。stop removalと $\operatorname{Coh}(Y_i\setminus D_i)$ への局所化も対応させる。同じsurface・curve・point stratumを異なる $Y_i$ から見た図式を、grading、normal data、高次の整合性込みで揃える。境界の圏同値だけから、この埋込みや関手は決まらない。

これはHK25 Lemma 2.18、Definition 2.20、Theorem 2.22の証明を一段上げる方針である。この構想自体、toric boundaryの関手的HMS、GPSのsectorial descent、適切な有限型SNC閉被覆のCoh descentは既存の入力である。B側はGaitsgory–RozenblyumのIndCoh descentとGammage–Shendeの適用を用い、pushforwardの図式・Ind-completion・compact objectsを明記する。B側の一般的な貼り合わせ定理そのものを未解決課題にしない。残るのは指定した部品・重なりを実際のWeinstein sectorial coverとして実現し、それらの圏同値を自然に比較することである。

特にHlavinka, arXiv:2611.12751v1, Theorems 4.4, 4.10, 4.16は、そのcluster modelの範囲で全strata、境界全体のpushforward、stop removalまで比較する。従って上の形式の図式の存在自体を本研究の新規性としない。同論文の対象はquasi-affineで、Proposition 2.35では $K_0=\mathbb Z$ となる。射影的な本例 $V$ はそのまま対象ではない。局所chartでの利用には被覆・重なり・normal dataの照合が必要である。

関手の規約は $Li^*\dashv i_*\dashv i^!$ に固定する。滑らかなstrata間の余次元 $c$ の正則埋込みでは $i^!(-)=Li^*(-)\otimes\det N_i[-c]$、従って $(Li^*)^L=i_*(-\otimes\det N_i)[-c]$。Hlavinka Remark 2.33の個別stratumでは法束が自明なのでshifted pushforwardとなるが、Theorem 4.16は正規化した境界全体の $i_*$ を与える。cupの左右どちらのadjointをcapと呼ぶかを指定せずに $i^*$ と $i^!$ を交換しない。

滑らかな全空間を持つsemistable退化では、二重曲面 $S_{ij}=Y_i\cap Y_j$ とその上の三重曲線の和 $C_{ij}$ は

$$
N_{S_{ij}/Y_i}\otimes N_{S_{ij}/Y_j}
\otimes\mathcal O_{S_{ij}}(C_{ij})\simeq\mathcal O_{S_{ij}},
\qquad K_{S_{ij}}+C_{ij}=0
$$

を満たす。前半は中心ファイバーのprincipal divisorを $S_{ij}$ に制限した式である。これは各 $D_i$ 単独の $d$-semistabilityとは別であり、全体のlog smoothingの十分条件とも扱わない。

貼り合わせによる $\mathcal W(M)\simeq\operatorname{Coh}(Y_0)$ の後には、**$M$ を特定の $X\setminus H$ とLiouville幾何で同定する工程**が残る。圏同値やBetti数の一致はその代用にならない。compact Fukaya圏と $\operatorname{Perf}(Y_0)$ の比較にも別の生成・対象同定が必要である。HK25でもTheorem 2.52および§3は別工程である。

### 最初の具体例：幾何と整数Hodge構造

**本項の幾何・コホモロジー計算は以下で証明する。三次元の相対HMSは未構成であり、計算の初出性は主張しない。** 複素数体上で

$$
\bar V=\mathbb P^3,\quad
\bar D=\{x_0x_1x_2x_3=0\},\quad
C=\{x_0=0,\ x_1+x_2+x_3=0\}
$$

とし、$\pi:V=\operatorname{Bl}_C\mathbb P^3\to\mathbb P^3$、$E$ を例外因子、$D$ を四平面のstrict transformの和とする。$E$ は $D$ に含めない。中心は一つの境界面内の直線で、他の三面と相異なる三点で横断的に交わり、三重交点を避ける。

余次元二のblowup公式から

$$
K_V=\pi^*K_{\mathbb P^3}+E,\qquad
D=\pi^*\bar D-E,\qquad K_V+D=0.
$$

中心を含む面はCartier中心のblowupなので $D_0\simeq\mathbb P^2$、他は $D_i\simeq\operatorname{Bl}_{p_i}\mathbb P^2$（$i=1,2,3$）。$D$ はSNC、$\omega_D\simeq\mathcal O_D$、双対複体は四面体の境界 $S^2$ である。$V$ 自身はトーリック多様体と同型だが、指定された対はトーリック対ではない。Picard数二の滑らかな完備トーリック三次元多様体の全境界は五成分を持つのに対し、$D$ は四成分だからである。

#### 開部分とGysin列

$x_1x_2x_3\ne0$ で $x=x_1/x_3$、$y=x_2/x_3$、$v=x_0/x_3$ と置くと、中心のidealは $(v,1+x+y)$。blowupの斉次座標 $[v:1+x+y]$ の第一座標が非零のchartが、strict transform $\{v=0\}$ の補集合である。従って

$$
U:=V\setminus D\simeq
\{uv=1+x+y\}\subset
\mathbb A^2_{u,v}\times(\mathbb G_m)^2_{x,y}.
$$

これは入力のlog CY3の開部分である。その鏡は次項に別に記す。
例外因子の開部分とその補集合は

$$
E^\circ=\{v=0\}\simeq
\mathbb A^1_u\times
(\mathbb P^1\setminus\{0,-1,\infty\}),\qquad
T=U\setminus E^\circ\simeq(\mathbb G_m)^3.
$$

Gysin列

$$
\cdots\to H^{k-2}(E^\circ)(-1)\to H^k(U)
\to H^k(T)\xrightarrow{\operatorname{Res}}
H^{k-1}(E^\circ)(-1)\to\cdots
$$

を使う。$\operatorname{Res}(d\log v)=1$ なので $H^1(T)\to H^0(E^\circ)(-1)$ は全射。$d\log v\wedge d\log x,d\log v\wedge d\log y$ の留数は三点を除いた直線上の基底 $d\log x,d\log y$ になるので、$H^2(T)\to H^1(E^\circ)(-1)$ も全射。従って

$$
H^0(U;\mathbb Q)=\mathbb Q,\quad
H^1(U;\mathbb Q)=\mathbb Q(-1)^2,\quad
H^2(U;\mathbb Q)=\mathbb Q(-2),\quad
H^3(U;\mathbb Q)=\mathbb Q(-3),
$$

それ以上は零である。留数は整数係数でも基底を与えるので、整数コホモロジーにtorsionはなく、$\chi(U)=-1$ となる。

#### 境界の整数split MHS

HK25 Lemma 2.19のsplit性は $\mathbb Z$ 上の条件である。成分のPicard群を

$$
\operatorname{Pic}(D_0)=\mathbb Z h_0,\qquad
\operatorname{Pic}(D_i)=\mathbb Z h_i\oplus\mathbb Z e_i
$$

とする。$D_0\cap D_i$ の $D_i$ 内のクラスは $h_i-e_i$、$D_i\cap D_j$（$i,j\ge1$）は $h_i$。従って

$$
K=\ker\left(\bigoplus_iH^2(D_i;\mathbb Z)
\longrightarrow\bigoplus_{i<j}H^2(D_i\cap D_j;\mathbb Z)\right)
$$

の元 $(l_0h_0,l_1h_1+r_1e_1,l_2h_2+r_2e_2,l_3h_3+r_3e_3)$ は

$$
l_1=l_2=l_3=l,\qquad r_1=r_2=r_3=l_0-l
$$

を満たし、$K\simeq\mathbb Z^2$ となる。$H=\pi^*\mathcal O_{\mathbb P^3}(1)$ と $E$ の制限は

$$
(h_0,h_1,h_2,h_3),\qquad(h_0,e_1,e_2,e_3)
$$

であり、座標 $(l,l_0)$ では $(1,1),(0,1)$。行列式一なので $\operatorname{Pic}(V)\to K$ は整数格子の同型である。SNCのcohomological descentの列

$$
0\longrightarrow H^2(\Delta(D);\mathbb Z)
\longrightarrow H^2(D;\mathbb Z)
\longrightarrow K\longrightarrow0
$$

において、左端は $\mathbb Z(0)$、右端は $\mathbb Z(-1)^2$。上の二つの大域的直線束のChern類が整数MHSのsectionを与えるため、

$$
H^2(D;\mathbb Z)\simeq\mathbb Z(0)\oplus\mathbb Z(-1)^2.
$$

有理係数では、$H_c^2(U)=0$、$H_c^3(U)=\mathbb Q(0)$、$H^3(V)=0$ による
$0\to\mathbb Q(-1)^2\to H^2(D)\to\mathbb Q(0)\to0$
と、重みfiltrationのstrictnessからも独立に確認できる。

以上で、$D$ はHK25 Theorems 2.22, 2.52の仮定であるprojective maximal NC CY surface、球面状双対複体、整数split MHSを満たす。**既知定理を適用して**

$$
\mathcal W(F_D)\simeq\operatorname{Coh}(D),\qquad
\mathcal F(F_D)\simeq\operatorname{Perf}(D)
$$

となる四実次元Weinstein多様体 $F_D$ を得る。この境界HMSは三次元の相対HMSの証明とは区別する。

### 既知のopen mirrorと、指定境界の相対HMS

Gammageの局所模型

$$
X_{n,m}=\{z_0\cdots z_n=1+u_1+\cdots+u_m\}
\subset\mathbb A^{n+1}\times(\mathbb G_m)^m
$$

では $U=X_{1,2}$。*Local mirror symmetry via SYZ*, Theorem 1.2により、同論文のstable polarizationと複素係数のもとで

$$
M=X_{2,1}=\{abc=1+t,\ t\in\mathbb G_m\}
\simeq\mathbb A^3\setminus\{abc=1\},\qquad
\mathcal W(M)\simeq\operatorname{Coh}(U)
$$

というopen HMSは既知である。同論文は *Bull. London Math. Soc.* 56 (2024), 3181–3195に掲載され、2026年の [Corrigendum, DOI:10.1112/blms.70463](https://doi.org/10.1112/blms.70463) がKähler potentialの誤りを修正している。skeletonのTheorem 1.6の証明を標準potentialで修正し、HMS定理を撤回していない。本論と訂正文を組で引用する。Abouzaid–Sylvan, arXiv:2107.05068, Theorem 1.2も局所SYZ模型の独立したHMS入力であり、in preparationとして扱わない。指定した境界のgrading・関手との整合は別途確認する。

Argüz §5、式(5.2)も $\mathbb P^3$ の境界内の次数 $d$ の曲線をblowupした対に対し

$$
\vartheta_1\vartheta_2\vartheta_3\vartheta_4
 =t^L(1+t^{-E}\vartheta_1)^d
$$

を与える。$d=1$、曲線変数を $1$ に特殊化すると
$\vartheta_1(\vartheta_2\vartheta_3\vartheta_4-1)=1$
であり、再び上の $M$ となる。theta関数の和は

$$
W=a+b+c+\frac{1}{abc-1}
$$

というpotential候補を与える。**この方程式・open HMSは既知であり、本研究の新規成果としない。** potentialの提示だけから、compactな $V$ と指定された四成分境界を含む相対HMSは従わない。

第一の目標定理は、この具体的な $M$ に $D$ に対応するstopを構成し、あるいは上の $W$ を適切なLG模型に整備し、境界のWeinstein鏡を $F_D$ と同定して、cup–$i_*$と全strataの互換を証明することである。既知のtoric/cluster相対HMSから今回の指定コンパクト化へ移す比較が課題である。この対と関手を直接扱う完成定理は今回の調査では確認できなかったが、不在を証明したわけではなく、その相対主張の初出性は確定しない。

#### 既知のトーリックLG模型との正確な関係

鏡のトーラス開集合 $T_M=\{ab\ne0\}\subset M$ 上で

$$
z=(abc-1)^{-1},\qquad c=\frac{z+1}{abz}
$$

と置くと $T_M\simeq(\mathbb C^*)^3$ となり、

$$
W|_{T_M}=a+b+z+\frac1{ab}+\frac1{abz}.
$$

五つの指数は $e_1,e_2,e_3,-e_1-e_2,-e_1-e_2-e_3$。これは $\mathbb P^3$ のfanを二次元coneに沿ってstar subdivisionした $\operatorname{Bl}_{\mathbb P^1}\mathbb P^3$ の五本のrayである。従ってトーラス上のLG多項式は標準的なtoric Fanoのものであり、新しい鏡の発見とは扱わない。Katzarkovの2008/2009年のLNP版 §4, Example 4.4にも同じ線blowupの五項potentialが現れる。Hanlon–Hicks, Corollary DとRemark 1.1のtoric HMSはこの出発点を与えるが、$T_M\subset M$ の相対的な比較を省略しない。

実際、$M\setminus T_M$ は二つの $\mathbb A^2$、$\{a=0\}$ と $\{b=0\}$ の和であり、$\mathbb A^1$ で交わる。ファイバー $F_s=W^{-1}(s)$ に付け加わるのは

$$
\{a=0,\ b+c=s+1\}\simeq\mathbb A^1,\qquad
\{b=0,\ a+c=s+1\}\simeq\mathbb A^1
$$

で、交点は $(0,0,s+1)$。加法性から $\chi_c(F_s)-\chi_c(F_s\cap T_M)=1$。また

$$
\frac{da\wedge db\wedge dc}{abc-1}
=-\frac{da}{a}\wedge\frac{db}{b}\wedge\frac{dz}{z}
$$

であり、右辺のgrading用volume formは左辺として $M$ 全体に非零に延びる。これは座標による直接計算であり、Liouville構造、stop、Fukaya–Seidel圏の同値までは示さない。Seidel, arXiv:1504.06317v2, §1(a), Question 1.1, Remark 5.3はfiberwise compactificationによる圏の不変性を一般原理とすることへの反例を説明する。そこでのTheorem 1.2はanticanonical Lefschetz pencilと適切なbulk termに関するformalな主張であり、当該稿では主結果の証明を省略している。本例の係数1・bulkなしの同値に直接適用しない。

#### toric thimble比較に使う有限fan証明書

Hanlon, [arXiv:1809.06001v2](https://arxiv.org/pdf/1809.06001), Proposition 4.17は、Fano、互いに十分近い正係数、Lefschetz性に加え、標準moment map $\mu=\operatorname{Log}$ に対する $k_\alpha=1$ のadapted monomial divisionを仮定して、各線束のmonomial sectionをthimbleで表す。本例の係数は全て1だが、元の標準metricでは $r_4=(-1,-1,0)$ 上に $r_5=(-1,-1,-1)$ の最大領域が接するため、このadapted条件は成立しない。

定係数Kähler metricについては、次の有限証明書を得ている。rayを $r_1=e_1,r_2=e_2,r_3=e_3,r_4=(-1,-1,0),r_5=(-1,-1,-1)$ とし、maximal conesを $123,125,134,145,234,245$ と書く。

$$
Q=\begin{pmatrix}2&0&-1\\0&2&-1\\-1&-1&3\end{pmatrix},\qquad
\mu=Q^{-1}\operatorname{Log},\qquad
G=(r_i^{\mathsf T}Qr_j)=
\begin{pmatrix}
2&0&-1&-2&-1\\
0&2&-1&-2&-1\\
-1&-1&3&2&-1\\
-2&-2&2&4&2\\
-1&-1&-1&2&3
\end{pmatrix}.
$$

$Q$ の主小行列式は $2,4,8$。各cone $\sigma$ と $\alpha\notin\sigma$ に対し、$\sigma$ のrayの凸結合 $\beta$ が全 $j\in\sigma$ について $(\beta-r_\alpha)^{\mathsf T}Qr_j>0$ を満たせば、$\sigma\setminus\{0\}$ 上で $r_\alpha$ は最大monomialにならない。四つの代表は次の通りである。

| $\sigma$ | $\alpha$ | $\sigma$ 順の凸結合係数 | 各ray上の正の差 |
| --- | --- | --- | --- |
| $123$ | $4$ | $(0,0,1)$ | $(1,1,1)$ |
| $123$ | $5$ | $(1/3,1/3,1/3)$ | $(4/3,4/3,4/3)$ |
| $134$ | $2$ | $(5/7,2/7,0)$ | $(8/7,8/7,8/7)$ |
| $134$ | $5$ | $(3/10,0,7/10)$ | $(1/5,21/10,1/5)$ |

$r_1\leftrightarrow r_2$ と $r_3\leftrightarrow r_5$ は $G$ とfanを保つため、六coneそれぞれの二つの除外ray、計十二caseを覆う。unit sphere上のcompactnessにより、最大monomial領域を固定幅だけ厚くしても十分遠方では対応するstarの内部に入る。従ってこのmetricには $k_\alpha=1$ のadapted divisionがある。**この有限fan条件は証明済みだが、Hanlon Proposition 4.17の解析的構成を標準metricからこの定係数metricへ移す部分は未証明である。** その拡張が得られても、六本を後述の同じdouble-star pathsへ同時に対応させること、grading・Cox weight、$T_M\subset M$ の比較は別に残る。

#### potentialの有限臨界点

この候補の有限臨界点は直接計算できる。$q=abc-1$ とすると

$$
\partial_aW=1-bc/q^2,\quad
\partial_bW=1-ac/q^2,\quad
\partial_cW=1-ab/q^2.
$$

従って $bc=ac=ab=q^2\ne0$ より $a=b=c=t\ne0$、かつ

$$
(t^3-1)^2=t^2,\qquad
(t^3-t-1)(t^3+t-1)=0.
$$

二つの三次式の判別式は $-23,-31$ で、共通根はない。六つの臨界点は相異なる。Hessianは対角成分 $2t^4/(t^3-1)^3$、非対角成分 $t(t^3+1)/(t^3-1)^3$ を持ち、固有値は

$$
\frac{t}{(t^3-1)^2}\quad(\text{重複度 }2),\qquad
\frac{2t(2t^3+1)}{(t^3-1)^3}.
$$

後者が零なら $t^3=-1/2$ と $t^2=9/4$ が同時に必要となり矛盾するので、六点は全てMorseである。

臨界値 $z$ は二群ごとに

$$
P_+(z)=z^3+z^2-18z-43,\qquad
P_-(z)=z^3+z^2+18z-11
$$

の根である。これは $t^3\mp t-1=0$ と $z=3t\pm1/t$ から消去して得られる。各判別式は $-23^3,-31^3$、二式のresultantは $1255616\ne0$ なので臨界値も相異なる。

臨界点数六はOrlovのblowup公式による $\operatorname{rank}K_0(V)=4+2=6$ と整合する。[相対模型の証明ノート](relative-threefold-model.tex) は境界の同時解消、有限の追加topological bifurcationの不存在、canonical algebraic Stein class内のcomplete finite-type構造、完全なexact平行移動とcompact Lefschetz coreを与える。二つの追加因子を保つ別の模型では任意の六distinguished pathsのthimbleを全て $T_M$ 内に置ける。対称な模型では三巡回作用と固定四sheet被覆を用い、同じdouble-star pathsのdirected代数がPBW候補に属すれば補正が消えることまで得た。**そのPBW比較の三つのFloer入力、指定open-HMS stopとの比較、生成、相対HMSは未証明である。**

トーリック相対HMSにはGammage–Jeffs Proposition 3.4.1およびGHHPS §4.2 Theorem 4.14があり、cup–$i_*$だけでなく法束に対応するmonodromyも比較できる。一方、Hanlon–Hicks Theorem B/5.1のLagrangian correspondenceの主張は $K_0$ 上で、完全なfunctorialityは同論文Remark 5.2では追加の期待される構成に依存する。この差を混同しない。$V$ 単独のトーリックHMSを非トーリック境界 $D$ の相対HMSへ自動的に延長しない。$C^\circ\simeq\mathbb P^1\setminus\{3\text{点}\}$ はsubtorusではなく、binomial中心の定理を直接引用するだけでは足りない。

### 明示的fiberと相対比較の到達点

完全な証明と既知入力は [relative-threefold-model.tex](relative-threefold-model.tex) に置く。ここには再開に必要な結論と参照をまとめる。

| 対象 | 結論・証明箇所 |
| --- | --- |
| 正則fiber | 四次曲面 $(abc-d^3)(a+b+c-sd)+d^4=0$ の $3A_2+3A_3$ 解消K3から19成分SNC境界を除く。`prop:k3-boundary` |
| 境界格子 | rank18、signature $(1,17)$、判別群 $\mathbb Z/9$、$q=4/9$。$IV^*$ のtorsion specializationで原始性を証明。`prop:lattice`, `thm:primitive` |
| 基本群と整数homology | 全正則値で $\pi_1(F_s)=\pi_1(M)=\mathbb Z$, $H_2(F_s)=\mathbb Z^7$。torus fiberの基本群は $\mathbb Z^3$、$H_2=\mathbb Z^8$。包含は二つのmeridianを殺す。`thm:fiber-homology`, `sec:vanishing-lattice` |
| 楕円構造 | $Y^2+z(s-z)XY+z^2(z+1)Y=X^3$。通常は $IV^*+I_9+I_3+4I_1$、$s=-1$は $IV^*+I_9+IV+3I_1$。`prop:elliptic` |
| Hodge構造 | $H^2(F_s)$ のweight2は $H^2(S_s)/L_\mathbb Q$、Hodge数 $(1,2,1)$、weight4は $\mathbb Q(-2)^3$。拡大のsplitを主張しない。`cor:hodge` |
| 相対群 | $H^*(M,F_s;\mathbb Z)\simeq H^*(T,F_s\cap T;\mathbb Z)$、MHS・monodromy整合。`thm:relative-comparison` |
| 積分消滅格子 | $K=\ker(H_2(F_s)\to H_2(M))\simeq\langle0\rangle\oplus U\oplus N$、$N=\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$。格子の $U$ は双曲平面。実際の包含が $K_T\to K$ の整数等長同型を与える。非退化商の判別群は $\mathbb Z/9$、形式は $-4/9$。`thm:vanishing-isometry` |
| 消滅サイクルとmonodromy | 六つでrank5の原始部分群を生成し、原始整数関係は一つ。六座標へのpullback形式は $\langle0\rangle^{\oplus2}\oplus U\oplus N$ と整数合同。$H_2(F_s)$ のmonodromy不変部分はrank3のrim-torus群、$K$ではそのradical。実際の順序付き交叉行列・関係係数・Floer積は未同定。`sec:vanishing-lattice` |
| 境界の数値的比較 | $\ker(K_0(V)\to K_0(\operatorname{Perf}D))=\mathbb Z[\mathcal O_p]$、六線束基底の原始点関係は $(-1,1,2,-2,-1,1)$。rank5のrestriction像の負のEuler格子は $K$ と抽象的に等長。順序付きvanishing basisの同定は含まない。`prop:boundary-kzero` |
| 完全なexact transport | 正係数ample境界からcomplete finite-type convex構造を構成し、標準の代数的Stein構造とのdeformationを与える。正則値の有限経路に沿う平行移動は完全かつexactで、六つのcompact exact $S^2$ とthimble $D^3$ を得る。`thm:exact-transport` |
| compact exact Lefschetz core | 六thimbleとtransport traceの全体を含むcompact集合を固定し、その外のcofinal endのみを積にして切り取る。convex Lefschetz completionの存在まで得るが、指定open-HMS模型の全completion・stopとの比較は含まない。`prop:compact-lefschetz-core` |
| 二因子を保つtransport | $\Phi=(a,b,W,r,ra,rb,rc)$、$r=abc$ の閉埋込みと凸再パラメータ化から構成。任意のdistinguished pathsの六thimble・sphereは全て $T_M$ 内にあり、$a,b,z$ のlogarithmを選べる。`lem:adapted-affine-embedding`, `lem:adapted-relative-finite-type`, `thm:all-thimbles-in-torus` |
| 対称な模型とbrane | 別の $S_3$ 不変模型で各sphereは置換表現の単位球面。$C_3$ に対し整数grading、零spin profile、自明な実局所系を整合できる。二因子適合模型との同一視はしない。`prop:symmetric-thimbles`, `cor:cyclic-branes` |
| 正実thimbleとopen HMS | $L_+=\{a,b,c>0,abc>1\}$ は最小実臨界点のthimbleであり、ASの正実生成対象と一致する。既知open HMSで $\mathcal O_U$ に対応するが、compact directed対象の $\mathcal O_V$ との同定は含まない。`prop:positive-real-thimble` |
| 固定被覆と係数消滅 | 四sheet被覆に $(01),(01),(02),(02),(03),(03)$ のpathsがある。同じpathsのdirected cohomology代数を次数零の $A_{c_a,c_b}$ と頂点を保って同定できれば $c_a=c_b=0$。`prop:fixed-cover-double-star`, `cor:four-traces-from-sheets`, `thm:cyclic-directed-rigidity` |
| HKとの比較 | HK §2.3.4のhandlebodyから $\pi_1(F_D)=\mathbb Z,H_2(F_D)=\mathbb Z^7$。Weinstein同定は未証明。`prop:hk-homology`, `sec:vanishing-lattice` |
| B側の通常代数 | 境界pencil $s_\tau=uyz(ev-\tau(y+z))$、六直線束のtilting代数 $A$ は16矢・14関係・84次元。境界Koszul dg模型 $B_\tau$ のcohomologyは $A\ltimes A^\vee[-2]$。`sec:pencil`, `sec:dg`, `prop:cox-quiver` |
| 非零の $m_4$ と非形式性 | 一つのdual入力を持つ $m_4$ のbar類は $\theta_{s_\tau}=s_\tau\in\operatorname{Ext}^3_{A^e}(A^\vee,A)\simeq H^0(-K_V)=\mathbb C^{30}$。非零切断ではこの類を消せず、境界代数は非formal。`thm:section-m4`, `thm:nonformal-boundary` |
| 境界高次構造の一意性 | 固定した $A,P=A^\vee[-3]$ 上の $\mathbb Z$-graded、uncurved、strictly unitalなnoncommutative divisorはsection classで標識を保つ同型まで決まる。Seidelの既知定理の仮定を確認した適用である。`cor:boundary-uniqueness` |

自然なtorus inclusionには小さなholomorphic diskが入り、標準toric primitiveの積分が $2\pi\log\varepsilon+O(\varepsilon^2)$ となるため、smoothな $M$ のprimitiveとのexact inclusionにはならない。新しいsector embeddingやdeformationを排除する主張ではない。六thimbleを $T_M$ 内に配置しても、この標準primitiveとの障害は消えない。また二因子を保つconnectionと $S_3$ 不変connectionは同一にできない。両方を要求すると三因子を保存することになり、正則点 $(0,0,0)$、$W=-1$ で非零horizontal vectorが存在しなくなる（`rem:divisor-symmetry-incompatibility`）。従って同じpathsとbraneを保つ模型間の比較、指定stop・polarization、HKのhandlebodyとのWeinstein同定、生成を別々に確認する。

境界の高次積については、graded Ext代数に加えて何を同定すべきかが明確になった。$P=A^\vee[-3]$、$I=P[1]=A^\vee[-2]$ を固定すると、bimodule三角 $P\xrightarrow{\theta_s}A\to B_s$ の類は切断 $s$ であり、一つの $I$ 入力を持つ $m_4$ のbar類がこれを表す。Cox次数

$$
\deg u=\deg v=F,\qquad \deg e=H-F,\qquad \deg y=\deg z=H
$$

において、指定境界 $\tau=1$ の比較標的は

$$
\theta_D=euvyz-uy^2z-uyz^2\in H^0(V,3H+F).
$$

[開部分による境界認識](sections/relative-open-recognition.tex) は第一・第二のSNC軌道に加え、非SNCの第三代表 $euv(yz-e^2u(u+v))$ を与える。後二者は例外因子を含む。[正確トーラスの局所系](sections/relative-torus-characters.tex) で得た開鏡の単元格子上の三巡回作用は非自明であり、境界に延びれば第一軌道を強制する。[相対関手の認識](sections/relative-cup-recognition.tex) の条件下で文字の像は $U\setminus E$ となる。そこで $eu$ が非消滅でも $U$ 全体で可逆とは言えない。

Seidelの一意性を使うには、Fukaya側のdirected代数と $A$ の同定、quotientと $P[1]$ の同定、およびnoncommutative divisor構造を先に構成する。この条件のもとでsection classが一致すれば、全高次積の各構造定数を列挙せずに境界の $A_\infty$ 構造を比較できる。directed代数については、下記の三つのFloer入力を同じdouble-star pathsとbraneの移送を保って構成すれば、三巡回対称性から二係数の消滅が従う。定理22.1の仮定が得られれば、随伴からquotientとsectionを復元できる。全体scalarは規格化に依存する。全境界圏の生成、cup–$i_*$、stop removal–restriction、全strataの自然性はこの代数的判定とは別の課題である。

ここでの一意性は固定した $A,P$ の標識を保つ同型についてのもので、canonicalな同型・cyclic pairing・Calabi–Yau類の比較や、非標識の圏のmoduliを主張しない。quotientの標識だけを忘れるとその自己同型は $\mathbb C^\times$ であり、section classはscalar倍までになる。異なる $\tau$ の $s_\tau$ は比例しない一方、全ての $\tau\ne0$ の幾何学的な対は $e$ のscaleで同型となる。この同型は $A$ に非自明に作用するので、固定した $A$ の比較と矛盾しない。

DHKOP, arXiv:2307.15607v2, §5.2/B.33は同じtoric Laurent polynomialとK3格子鏡対称性を扱う。B.33の判別形式は今回と一致する。§5.2の直交分解表示とB.33の形式には符号の不整合があるため、当該直交分解は使用しない。研究ノートの直接計算と一次資料比較を参照する。今回の開模型に関する主張の初出性は未確認である。

### directed Floer代数の交叉重み付き分類と三巡回判定

証明は [relative-floer-comparison.tex](sections/relative-floer-comparison.tex) の `thm:directed-two-parameter` に置く。二つの追加因子 $C_a=F_s\cap\{a=0\}$、$C_b=F_s\cap\{b=0\}$ と、$z=(abc-1)^{-1}$ に対し、境界上でlogを選べるholomorphic polygonは

$$
\eta_{\mathrm{out}}-\sum\eta_{\mathrm{in}}
=(u\cdot C_a,u\cdot C_b,0)\in\mathbb N^2\times\{0\}
$$

を満たす。これはargument principleによる式であり、perturbed Floer模型のコンパクト性・flat性・転送の互換は別に必要である。体積形式は追加因子を越えて延びるため、二つの変数 $q_a,q_b$ は次数0となり、Maslov次数だけで補正を排除できない。

固定頂点 $R=\mathbb C^6$ 上の、Cox重みに整合する $\mathbb C[[q_a,q_b]]$-双線型の平坦な結合積を考える。係数 $q_a^rq_b^s$ が重み $(r,s,0)$ を増やすとき、矢印を固定し $q=0$ で恒等となる同型まで、全ての補正は二つのcubic関係

$$
u_i e_{i+1}v_{i+2}-v_i e_{i+1}u_{i+2}
=u_i(c_aq_a y_{i+1}+c_bq_b z_{i+1}),\qquad i=0,2
$$

で記述できる。他の12関係は変わらず、両位置の係数は重なり関係から一致する。二定数は一意である。具体的なPBW積は $h_q=c_aq_ay+c_bq_bz$ として

$$
f\star g=\sum_{k\ge0}\frac{h_q^k}{k!}(\partial_e^kf)(\partial_v^kg)
$$

で与えられる。84個のnormal monomialが自由基底となり、本例の正重みのboundにより変形・同型・逆同型は次数二以下で有限となる。従って代数的には $q_a=q_b=1$ に特殊化できる。これはFloer理論におけるその特殊化の正当性を代替しない。

特に

$$
\dim HH^2(A)_{(1,0,0)}=\dim HH^2(A)_{(0,1,0)}=1,
\qquad HH^2(A)_{(r,s,0)}=0\quad(r+s\ge2)
$$

であり、非負交叉重みだけではrigidityは得られない。有限bar複体と198個の合成可能な三入力でこれを独立検算した。三つのminimal $m_2$ の係数差から $c_a,c_b$ を抽出する `eq:two-floer-coefficients` は、一般の模型を調べるための有効な式として保持するが、同じdouble-star pathsでの比較では以下の対称性判定が消滅を与える。抽出式や有限bar計算をraw polygon countと同一視しない。

三巡回置換の固定曲線上では $W$ は次数四の被覆 $R_1(t)=3t+(t^3-1)^{-1}$ となる。[三巡回判定](sections/relative-cyclic-symmetry.tex) の `prop:fixed-cover-double-star` は、$R_\tau$ の分岐判別式と $\tau\to0^+$ の局所被覆から、順序付きtranspositionが $(01),(01),(02),(02),(03),(03)$ となる六pathsを構成する。このdouble-star表示は固定被覆の $\widetilde H_0$ の記述であり、full fiberの $H_2$ の交叉行列やCox基底の同定ではない。

同じpathsを対称なexact模型で使い、`cor:cyclic-branes` のbraneを選ぶ。四つの射空間 $(0,1),(1,2),(2,3),(1,3)$ が次数零に集中し、次元が $2,1,2,4$ なら、共通固定sheet数とmodulo $3$ のsupertrace合同からtraceは $2,1,2,1$ に決まる（[固定点の幾何](sections/relative-cyclic-geometry.tex)、`lem:cyclic-fixed-sheet-trace`, `cor:four-traces-from-sheets`）。この四つのtraceを持つ頂点固定 $C_3$ 作用が $A_{c_a,c_b}$ にあれば、二次元商表現に不変vectorがないため $c_a=c_b=0$ となる（`cor:order-three-trace-criterion`）。従って **同じpathsのdirected cohomology代数が次数零のPBW候補と頂点を保って同定されれば、補正は消え、directed圏は $A$ と対象を保つ $A_\infty$ 同値を持つ**（`thm:cyclic-directed-rigidity`）。この結論は条件付きであり、実際の代数がPBW候補に属すことは未証明である。

残る `cor:conditional-directed-floer` の三入力は、全てこの同じdouble-star pathsについて構成する。

1. $q=0$ のtoric directed模型を、六対象の順序・整数grading・Cox character weightを保って $A$ に同定する。
2. 二つの追加因子との交叉を記録し、argument-principleのweightとCox weightの符号・基底を照合した、平坦なrelative minimal Floer模型を構成する。
3. $q=(1,1)$ の特殊化をcompact coreの六thimbleのdirected圏へ移し、因子適合模型と対称模型の間で同じpaths・brane・積を保つ比較を与える。

三入力が得られれば、四traceや二つのraw polygon countをさらに独立の仮定として要求しない。単に両模型が同じalgebraic Stein deformation classにあることでは、三番目の対象付き比較の代用にならない。また $C_3$ は $T_M$ を保たないため、作用を二変数formal族へ無条件に持ち上げず、特殊化後のdirected代数に適用する。全Hochschild変形が二次元という主張でもない。

通常代数としての障害も保持する。`prop:pbw-two-unmarked-types` により、特殊化後にweight・矢印標識を忘れても、$h=0$ と $h\ne0$ はちょうど二つの同型型を与える。Jacobson radicalの三乗の次元はそれぞれ $38,40$ である。非零補正は単なる矢印の取り直しでは消えないが、この計算は導来Morita同値の分類ではない。

さらに無条件の代数命題 `prop:nonzero-pbw-s3-trivial` は、$h\ne0$ のPBW型への任意の頂点固定 $S_3$ 作用が、交代部分群 $C_3$ 上で全代数に自明となることを示す。従って全 $S_3$ のbrane作用を構成できれば、非自明な三巡回作用を検出することで、double-star基底との一致を要求しない消滅判定へ進める可能性がある。現状で構成済みなのは $C_3$ のspin brane作用であり、向きを反転するtranspositionを含む全 $S_3$ 作用、Pin／spin profile、grading liftと既存 $C_3$ 作用へのrestrictionは未完成である。この追加の方向によって上の三Floer入力を解決済みとしない。

### ASのcup計算を使う相対構成の次の手順

Abouzaid–Sylvan [§3.2, Lemma 3.9](https://arxiv.org/html/2107.05068v1) は、product potentialのcup transformationを零fiberの各成分との交叉数で分け、各成分のdisk countを1、合計を $1+x+y$ と計算する。次はこの局所計算に二成分の重みを付けて $1+q_a x+q_b y$ を得る模型を作り、sectorial gluing・restrictionとの互換を保って、上の同じ六対象と境界切断へ移す。この成分別の計算は具体的な着手点だが、重み付きgluingと本件の全cup関手は未構成である。cupの係数1をPBW commutatorの $c_a,c_b$ と同一視しない。

族の比較を検査する補助的な標的として、$U_q=\{uv=1+q_a x+q_b y\}$ の $(q_a,q_b)$-adic completionでは右辺がunitなので $u,v$ が可逆になり、環は $\mathbb C[u^{\pm1},x^{\pm1},y^{\pm1}][[q_a,q_b]]$ となる。この形式的な可換性はweighted wrapped localizationとの互換を調べる手掛かりであり、単一fiberのopen HMSからその互換を推論しない。

### Orlov生成元と曲線blow-upの相対公式

[relative-orlov-generators.tex](sections/relative-orlov-generators.tex) は

$$
Q_1=\operatorname{Cone}(\mathcal O(F)\xrightarrow e\mathcal O(H)),\qquad
Q_2=\operatorname{Cone}(\mathcal O(H+F)\xrightarrow e\mathcal O(2H))
$$

と、$\mathcal O(3H)$ を六線束で表す三項Koszul複体を与える。これにより
$(\mathcal O,\mathcal O(H),\mathcal O(2H),\mathcal O(3H),Q_1,Q_2)$ はfull exceptionalとなる。$\operatorname{Ext}^1(\mathcal O(3H),Q_1)=\mathbb C$ なのでstrongではない。cross RHomは $R\Gamma(\mathbb P^1,\mathcal O(j-k))$ であり、整数基底変更の行列式は $-1$、点関係は $(-1,3,-3,1,0,0)$ となる。これは四対象と曲線二対象の実際の複体・射の記述であり、thimbleのHurwitz変換は未構成である。

[relative-blowup-compatibility.tex](sections/relative-blowup-compatibility.tex) はより一般の滑らかな射影三次元対 $(V,D)$ を扱う。$D\in|-K_V|$ はreduced SNC、$C\subset D_1$ は滑らかな曲線で、二重曲線と横断し三重点を避ける。$\pi:V'\to V$ をそのblow-up、$D'$ をstrict transform、$r:D'\to D$、$c_D:C\to D$ とする。例外因子 $E$ は $D'$ に加えない。$\Phi(G)=j_*(p^*G\otimes\mathcal O_E(-1))$ とおくと、全ての $Q\in\operatorname{Perf}(D)$ に自然な三角

$$
\Phi(Lc_D^*Q\otimes K_V|_C)
\longrightarrow L\pi^*i_*Q
\longrightarrow i'_*Lr^*Q
\longrightarrow[1]
$$

がある。total transform $\widehat D=D'+E$ の完全列から証明し、strict transformの正方形がCartesianだとは仮定しない。さらに $Rr_*Lr^*\simeq\mathrm{id}$、境界切断 $s'=\pi^*s/e_E$ の $E$ への制限は $s$ のfirst normal jetとなる。$E\cap D'$ は法束のsectionと二重曲線との各交点上のfiberの和であり、この和へのrestrictionが全strataの補正を決める。そのpushforwardは

$$
Rr_*Li'^*\Phi(G)\simeq c_{D*}(G\otimes K_C)
$$

となる。右辺は一般には $D^b\operatorname{Coh}(D)$ の対象であり、perfect性を追加していない。種数・Fano・tilting仮定なしのB側公式であり、一般Orlov定理とKoszul計算の帰結として位置付ける。Weinstein操作の構成とこれらの自然変換の鏡側比較が次の課題である。

### 反標準切断から圏の変形への写像

[relative-section-deformations.tex](sections/relative-section-deformations.tex) の `thm:section-ks-kernel` において、最初の $V$ の任意の非零切断 $s\in H^0(-K_V)=\mathbb C^{30}$ に対し、実際のKoszul族を微分して

$$
\kappa_s^{\mathrm{cat}}:H^0(-K_V)\longrightarrow HH^2(B_s),\qquad
\ker\kappa_s^{\mathrm{cat}}=\mathbb Cs+\{\mathcal L_\xi s:\xi\in H^0(T_V)\}
$$

を得た。非標識の任意のgaugeを許した場合にも、一dual入力のarity4成分をbar複体で調べることでこの核を証明した。singular・nonreduced境界も含む。固定した $A,P$ の標識を保つ変形では全30方向を検出し、任意のArtin環への切断のliftはflat Cartier族を与える。ただし全非可換変形の形式的smoothnessや全derived deformation groupoidの同値は証明していない。

| 切断 | kernelの次元 | 切断族の $HH^2$ 内の像 | 解釈 |
| --- | ---: | ---: | --- |
| $s_0=euvyz$ | 9 | 21 | toric五成分境界。$\tau$ の方向は非標識でも非零。 |
| $s_\tau=uyz(ev-\tau(y+z))$, $\tau\ne0$ | 11 | 19 | 指定四成分境界。$\tau$ の方向はambient自己同型で消える。 |
| 滑らかなK3切断 $S$ | 12 | 18 | $H\vert_S,F\vert_S$ のPicard格子を保つ幾何的変形。 |

Cox微分作用は13生成元と二つのEuler関係から計算した。pencilは $\tau\ne0$ で対が同型でも、$\tau=0$ の接ベクトルは非零という区別が必要である。滑らかなK3ではnormal sequenceとHodge理論から

$$
0\longrightarrow\mathbb C^{11}\longrightarrow\mathbb C^{29}
\longrightarrow H^1(T_S)\simeq\mathbb C^{20}
\longrightarrow\mathbb C^2\longrightarrow0
$$

を独立に得る。固定する格子の行列は $\left(\begin{smallmatrix}4&3\\3&0\end{smallmatrix}\right)$。ここはBeauvilleのFano–K3変形論の具体化であり、$HH^2(S)$ 全体は22次元である。表の19・21をsingular境界の全 $HH^2$ の次元として読まない。cyclic pairing・整数構造・log nearby cyclesとの比較はなお未構成である。

### 一般化の障害と五次模型

滑らかな曲線 $C$ を中心とする三次元blowupでは

$$
H^3(\operatorname{Bl}_C\bar V)\simeq H^3(\bar V)\oplus H^1(C)(-1).
$$

Orlovのblowup公式は、$j:E\hookrightarrow V$、$p:E\to C$ に対し

$$
D^b\operatorname{Coh}(V)=
\left\langle
j_*\bigl(p^*D^b\operatorname{Coh}(C)\otimes\mathcal O_E(-1)\bigr),
\pi^*D^b\operatorname{Coh}(\bar V)
\right\rangle.
$$

$g(C)>0$ では曲線の非零の $\operatorname{HH}_{\pm1}$ が残り、有限full exceptional collectionだけでは生成できない。これはHMSの不存在ではなく、有限個の例外対象／thimbleだけによる構成を一律に一般化する際の障害である。non-Tateな純Hodge部分と、MHS拡大の非分裂も区別する。

現行 [幾何模型論文](../papers/fermat-mirror-models.tex) の五次の定理を試験対象とする。既存稿の候補中心
$Y_0=Y_{\rm str}\cup E_1\cup E_2\cup E_3\cup E_4$
は、成分・二重曲面・三重曲線・四重点が $5,10,10,5$ 個で、双対複体は $\partial\Delta^4\simeq S^3$。既存稿の主張を用いた作業対象であり、その長い一般証明を本節で再検証したとの意味ではない。

二次元のgraph構成を参考にすると、$[q_1:\cdots:q_4]=[x_1^5:\cdots:x_4^5]$ に関し

$$
C_i=\{q_i=0,\ q_1+q_2+q_3+q_4=0\}\subset\mathbb P^3
$$

という四直線を中心とする重み $(1,5)$ のblowupがstrict transformの候補となる。各 $C_i^\circ$ は三点を除いた直線で、四直線は六点で二つずつ交わる。**このweighted graphと現行stack／crepant解消の完全な同定は未証明**。まず既存fanから実際の成分と境界法束を取り出す。

単一の曲線中心の相対HMS、交わる曲線中心を含む実際の五成分のstrata図式、sectorial gluing、特定の補空間との同定の順に進める。五次自体の既知BP型HMSの再証明だけでなく、非トーリック局所操作の相対定理またはBP型を越える例を新規成果の達成基準とする。

### 一次資料と適用範囲

版、定理番号、仮定、訂正、既知部分と今回の残存課題の比較は [先行研究調査](literature-review.md) を正本とする。HK25 の境界、Gammage＋訂正文とASの開鏡、Gammage–Jeffs/GHHPSのtoric相対関手、Hlavinkaのcluster全境界、GPS/GR/GSのdescentを区別した。積分格子にはNikulin、compact convex Lefschetz構造にはMcLean、標識付き高次構造の一意性にはSeidelの一次資料を用い、具体的な仮定の照合は相対模型ノートの各証明に置く。先行性の確定や全証明の独立再検証とはしない。

正種数中心の障害に使うOrlovのblowup公式は同調査のOrlov・生成元の項、幾何的gluingとhybrid LGは§5、大域HMSの既知範囲は§6、未証明の具体的な相対比較目標は§8を参照する。

単一のLG potentialを使うこと自体は妨げられない。ただし境界strata、normal data、monodromyを保持する。単一LGにsectorの標識を付ける方法、hybrid LG chart、sector図式を比較する。境界成分数は三次元を越え得るので、成分数だけのpotentialを持つ大域写像 $M\to\mathbb C^r$ を最初から要求しない。

## 全次元の復元とその限界

滑らかな連結射影 $n$ 次元多様体 $X$、$K_X\simeq\mathcal O_X$、滑らかな豊富因子 $D$ を取り、$n\ge2$、$U=X\setminus D$、$S=S(N_{D/X})$ とする。strict性、単連結性、偏極の原始性はここでは不要である。

主稿の `thm:all-dim-log-degeneration` は、既知の乗法的logスペクトル系列と境界単位の整数closed liftを入力とし、SteinのCW次元から任意可換係数環での $E_1$ 退化を導く。結論はwinding filtrationのassociated graded代数の記述であり、整数拡大の分裂や全cup環とlog環の同型は含まない。

標数零の体上で $s_j=\dim SH^j(U)$ とおくと、`thm:all-dim-betti-reconstruction` は

$$
b_j(X)=s_j\quad(0\le j<n),\qquad
b_{n-1}(D)=s_{n+1},\qquad
b_n(X)=s_n-s_{n+1}+s_{n-1}
$$

を与える。残りは弱LefschetzとPoincaré双対性で決まり、次数 $0,\ldots,n+1$ だけで $X,D$ の全Betti数を復元できる。

`thm:all-dim-socle` は、次数二の冪零元がPSSによる $H^2(U)$ の像に一致することと、正次数部分を消すsocleが原始中間コホモロジー $P^n(X)$ の像であることを示す。このsocleは非零で次数 $n$ にだけ存在するため、`cor:all-dim-intrinsic-dimension` により次元自体も次数付きcup環から復元できる。既知のclosed–open同型を適用する場合、これらは次数付きHochschild cup環についても成り立つ。原始交叉形式、Hodge filtration、特定のmeridian元の一意な復元は主張していない。

整数係数では、追加仮定 $H_1(X;\mathbb Z)=0$ の下で、`cor:all-dim-integral-divisibility` が

$$
\operatorname{Tors}SH^2(U;\mathbb Z)\cong\mathbb Z/m,
\qquad m=\operatorname{div}([D])
$$

を与える。整数Hochschildコホモロジーへ移すには、整数closed–open比較を別途確認する。

### CY4の原始偏極による非復元例

主稿の `thm:cy4-hilbert-collision` は、任意の滑らかな

$$
X=(2,2,4)\subset\mathbb P^1\times\mathbb P^1\times\mathbb P^3
$$

上の原始な非常に豊富な直線束

$$
L_k=\mathcal O_X(1,7k-1,1),\qquad
M_k=\mathcal O_X(3k-2,6,1),\qquad k\ge2
$$

を扱う。滑らかな境界のEuler数は共に $-2520k-208$ であり、補空間の次数付き加法的 $SH$ は標数零で全次数同じ次元を持つ。一方、

$$
\chi(X,M_k^{\otimes m})-\chi(X,L_k^{\otimes m})
=\frac{62m^4+22m^2}{3}(k-1)
$$

である。$k=2$ では偏極の四乗が $736,1232$、境界の幾何種数が $111,139$ となる。従って標数零の加法的Hochschild不変量から偏極Hilbert多項式や境界のHodge数は決まらない。

これに対して、`prop:cy4-integral-sh-six` はwinding filtrationを忘れた整数 $SH^6$ で両者を区別する。$H=aA+bB+C$、$a,b\ge1$、$N=12ab+2a+2b+1$ とおくと、

$$
\operatorname{Tors}SH^6(X\setminus D;\mathbb Z)
\cong(\mathbb Z/2)^2\oplus\mathbb Z/(8N),\qquad D\in|H|
$$

である。法円周束のGysin写像のSmith標準形は $(2,2,8N)$ であり、その後のfiltrationの商が自由なので、このtorsionは全 $SH^6$ にも残る。$k=2$ の群はそれぞれ $(\mathbb Z/2)^2\oplus\mathbb Z/1480$ と $(\mathbb Z/2)^2\oplus\mathbb Z/2472$ で、位数は $5920,9888$ となる。従って整数gradingを保つLiouville同値は存在しない。整数Hochschildへの移送には整数closed–open比較を別途確認する。

この $(a,b,1)$ 族では、torsion群の位数と $\operatorname{rank}SH^5$ から偏極Hilbert多項式を復元できる（`cor:cy4-integral-hilbert`）。$t=|\operatorname{Tors}SH^6(U;\mathbb Z)|$、$s_5=\dim SH^5(U;\mathbb Q)$ と置くと、

$$
d=H^4=t/8-4,\qquad e=\chi(D)=8-s_5,\qquad
c_2(X)H^2=\frac{11d-10e-1552}{31},
$$

したがって $\chi(X,\mathcal O_X(mH))=dm^4/24+(c_2(X)H^2)m^2/24+2$ が決まる。抽象群の構造も使えば、次項の通り同じ $X$ 上の全ての正のmultidegreeへ拡張できる。

### 全正multidegreeの整数復元

`thm:cy4-general-integral-reconstruction` は、原始性を仮定せず全ての $H=aA+bB+cC$、$a,b,c>0$ を扱う。

$$
G=\operatorname{Tors}SH^6(U;\mathbb Z),\qquad s_5=\operatorname{rank}SH^5(U;\mathbb Z)
$$

だけから $c$ と非順序対 $\{a,b\}$、従って可除度とHilbert多項式が決まる。核心は `prop:cy4-sh-six-splitting` の非原始境界での分裂である。$m=\gcd(a,b,c)$ とすると

$$
G\cong\operatorname{coker}Q_H\oplus\mathbb Z/m.
$$

中央のfiltration商はtorsionを持つが、整数境界単位の持上げ $s$ と $r^*:H^2(U;\mathbb Z)\simeq H^2(S;\mathbb Z)$ を使った $\alpha\mapsto\operatorname{PSS}((r^*)^{-1}\alpha)s^2$ が真のsectionを与える。全cup環の分裂は使わない。

原始 $H_0=H/m$ のSmith因子を $d_1\mid d_2\mid d_3$ とすると全て偶数であり、$G$ の非自明な不変因子列は $m=1$ なら三つ、$m>1$ なら $(m,m^2d_1,m^2d_2,m^2d_3)$ である。従って $m$ も $G$ だけから読める。原始化後の $\Delta_2=d_1d_2$ は、$c_0$ の二進付値と $a_0b_0$ の偶奇に応じて $4c_0^2,16c_0^2,32c_0^2,64c_0^2$ のいずれかとなり、四場合の二進付値は交わらない。これで $c_0$、従って $c$ が決まる。完全なgcd証明と逆公式は主稿に置く。

ここで $T=|G|/m=\det Q_H$ とすれば $H^4=T/(8c^2)-4c^4$、$\chi(D)=8-s_5$ である。原始行列の行列式は $|G|/m^7$ であって、$T$ と混同しない。一般の固定 $X$ が二つの $\mathbb P^1$ を交換する自己同型を持つとは限らず、偏極対の同型類は復元していない。整数HHへの移送も別問題である。

### 有限標数と高次Bockstein

`prop:cy4-characteristic-jump` は $(a,b,1)$ 族の全標数を計算する。$N=12ab+2a+2b+1$ に対し、$\tau_2=3$、奇素数 $p$ では $p\mid N$ のとき $\tau_p=1$、ほかは零とする。このとき

$$
\dim_{\mathbb F_p}SH^j(U;\mathbb F_p)-\dim_{\mathbb Q}SH^j(U;\mathbb Q)
=\begin{cases}0&j\le4,\\ \tau_p&j\ge5.\end{cases}
$$

補空間の整数コホモロジーが自由であることを原始Gysin像のunit minorで示し、法円周束の次数3・4の変化と任意係数log退化から導く。一般 $c$ での補空間の自由性は主張していない。

$N_L=98k-11$、$N_M=3(74k-45)$ なので、$k\ge2$、$k\not\equiv1\pmod3$ では標数三の全 $j\ge5$ のHH次元に差1が生じる。最小の $k=2$ のHH⁵は $5256,5257$。GanatraのConventionsは任意標数の体を許し、CDRGGのWeinstein生成が非退化性を与える（`prop:all-field-closed-open`）。従って体線型・整数次数付きenhanced Morita非同値まで結論できる。複素係数での非同値は未解決である。

さらに $74k-45\equiv3^{e-1}\pmod{3^e}$ と選ぶと、$E_k$ 側の整数Floer複体の三進Bocksteinは次数5から6で初めて第 $e$ 頁に非零となる（`prop:cy4-delayed-bockstein`）。$D_k$ 側では全頁零である。これは整数鎖複体の追加構造であり、標数三の圏だけのMorita不変量とは主張しない。全次数の整数加法群も `prop:cy4-all-integral-groups` に記載した。

さらに、`prop:cy4-borel-volume` は巻数一の法円周作用を標識したBorel不変量から $D^4$ を、`prop:cy4-weight-five` は $\operatorname{Gr}^W_5H^4(X\setminus D;\mathbb Q)\simeq H^3(D;\mathbb Q)(-1)$ から異なるHodge数を取り出す。これらをwrapped圏の内在的不変量へ移す比較は未構成である。最初の冪零部分のcup積は両例で同じ双曲型になる（`prop:cy4-low-cup-coincidence`）。複素wrapped圏の同値・非同値、全cup–BV環による識別は未解決である。

### 最高モノドロミーの等号剛性

幾何模型論文の `thm:mr-extremal-support` は、相対次元 $n\ge1$ の射影strictly semistable退化、$\operatorname{rank}N^n=1$、最高モノドロミー像の指数 $\kappa$ を扱う。$\kappa=2$ なら原始最高cycleの支持は二つの $n$ 単体を境界全体で貼った複体となる。$n$ が奇数で $\kappa=n+2$ なら支持は $(n+1)$ 単体の境界となる。いずれも整数最高edge写像は全射である。

これを双対複体**全体**の同定へ強めるには、向き付け可能な連結閉PL多様体という追加仮定を用いる（`cor:mr-manifold-rigidity`）。球面とホモトピー同値という条件だけでは、最高cycleの支持外の単体を排除できない。最高pairingの公式自体はStewart–Vologodskyの既知結果であり、本稿の等号条件の初出性は未確認である。

## 一般CY3の数値と偏極の問題

滑らかな射影strict CY3を $X$、滑らかな豊富因子を $E$、$U=X\setminus E$ とし、

$$
r=b_2(X),\quad e=\chi(X),\quad d=E^3,\quad c=c_2(X)E,\quad q_E=d+c=\chi(E)
$$

とする。strictは $K_X\cong\mathcal O_X$ と $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$ を意味し、単連結性を定義に含めない。

複素BV環・加法的円周作用が失う情報を、実原始形式・整数格子・高次calculusのどこで回収できるかが復元問題である。原始交叉形式の正方向の次元を $P=2p_g(E)$ とすれば、

$$
d=6P-q_E+12=12\bigl(p_g(E)+1\bigr)-q_E,\qquad c=q_E-d.
$$

$P$ と $p_g(E)$ を同じ記号で扱わない。一般論の詳細は論文Iに置く。

主要な試験例は $X=(2,2,3)\subset\mathbb P^1\times\mathbb P^1\times\mathbb P^2$ 上の滑らかな因子

$$
E_1\in |(1,2,3)|,\qquad E_2\in |(1,8,1)|
$$

である。両者の $(r,e,q_E)=(3,-144,450)$ は等しく、

$$
(d_1,c_1)=(270,180),\qquad(d_2,c_2)=(198,252)
$$

となる。論文Iは整数・有理・実係数での識別と複素BV環の一致を扱う。複素wrapped圏そのものの同値・非同値は、これら加法的・BV計算だけからは決まっていない。

## 整数五次鏡の現在の入力と核心

五次鏡のfull fine graded MF圏では

$$
W=x_1^5+x_2^5+x_3^5+x_4^5+x_0x_1x_2x_3x_4,\qquad
H=(C_5)^4,\quad M=I(C_5)^{\otimes4}
$$

を用いる。対角coinvariant $P=M_T$ とinvariant $A=M^T$ は各階数52で、norm $N:P\to A$ のSmith型は $(1^{51},5)$。ordinary格子・Connes作用と、実際の高次mixed構造を区別する。

論文IIIは、原始有理三次係数 $-j^3/5$、整数 $E_4$ 退化、偶数負巡回群、最初の奇数拡張、五を可逆にした全broad mixed因子、文字格子の不可分性とrank106下界、Pham markingにおけるnorm–交叉写像の比較を収録する。これらの証明依存は本文に残してある。独立な二つの内容群を一つの現行原稿へ統合し、片方の資料だけを新しいものとみなして他方の成果を落としていない。

次の未知量は明示的である。

- 固定した $\kappa\in A/NP$ に関する二次係数 $c_j\in\mathbb F_5$、特に $c_5$。補助係数との積 $c_j\rho_j=j^3\bmod5$ だけでは個々の値は決まらない。
- 五進接着、残余の三次係数 $\tau_j$、深い奇数巡回群の精密な整数拡張。最初の五torsionの候補群 $T_5=(\mathbb Z/5)^a\oplus(\mathbb Z/25)^b$、$b\in\{0,1\}$、$50\le a+b\le52$ の正確な指数は残る。
- ordinaryのrank106模型をactualなmixed射影へ持ち上げること、文字作用の一次homotopy補正、$(V_j,W_j)$の幾何的marking、actual cyclic pairing、整数CY/period格子の比較。
- 整数HMS、形式基底上の全相対生成、および別のabsolute Fukaya圏との比較。

次の具体的な計算には、原始markerを保つactualなbar/Koszul SDRの有限転送を使う。通常の $d_2$ の標的への係数変更で $j=5$ を検出するにはmod25が必要であり、mod5で零になることは $c_5=0$ の証明ではない。高次文字作用の補正を保持する別の検出法と、この精度制約は区別する。

## 再現資産と資料の由来

[verification/README.md](../verification/README.md) に、70本の実行入口、共用計算モジュール、六つの独立なfan証明書、依存関係、再生成方法を記した。CY4の多項式恒等式・一般偏極復元・有限標数は `new_math` の3本で再計算できる。結果JSON・組版生成物・作業ログは `build/` に作り、Gitでは追跡しない。必要な入力はすべて本repo内にある。

内容の異なる二つのv21資料から、有効な証明・例・反例・計算入力を現行原稿へ統合した。正確な資料識別子、ZIPとSHA-256の確認範囲、今回の計算の成功件数は [検証状態](verification.md) に記す。来歴の確認と数学的証明の検証は別である。旧資料の再取得を再開の条件にはせず、元の保存資料も削除していない。
