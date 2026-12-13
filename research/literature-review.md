# 三次元の因子補空間HMS：先行研究と具体的な残存課題

2026-12-13 / v0.44

本書はlog Calabi–Yau三次元対の相対HMS、最大NC曲面境界、全strataの貼り合わせ、指定した滑らかな豊富因子補空間との同定に関する現行の文献比較である。[研究方針](../00_research_plan.md)を入口とし、具体例の証明は[研究ノート](notes.md#三次元の相対hmsと貼り合わせ)に置く。本書は独立したCY4不変量論文の初出性全体を認証するものではない。

一次資料の定理文・仮定・関連する証明箇所と訂正を照合した。「既知」はその資料に定理として記載されているという意味であり、全証明を独立に再証明したという意味ではない。2026年の最新結果には未査読preprintが含まれる。使用する版を明記し、原稿への最終引用時に更新を確認する。

## 0. 調査から得られた判断

**境界の鏡を持つ三次元部品を作り、相対関手を保って貼る方針は適切である。ただし、その一般構想、候補のopen mirror、toric/clusterの全境界HMS、categorical descentには先行結果がある。貢献候補は、指定された射影的log CY3対に対してそれらを実現する比較定理と、その実際の大域適用である。**

| 工程 | 利用できる先行結果 | 今回の対象に残ること |
| --- | --- | --- |
| 境界の4実次元鏡 | HK25 Theorems 2.22, 2.52 | 整数split MHS等を確認し、6実次元ambientのstopとして実現する |
| 開3次元鏡 | Gammage＋Corrigendum、Abouzaid–Sylvan | 指定コンパクト化と境界を含む関手の選択 |
| toric相対HMS | GS、Gammage–Jeffs Proposition 3.4.1、GHHPS Theorem 4.14 | 非toricな四成分境界への移行 |
| cluster相対HMS | Hlavinka Theorems 4.4, 4.16 | quasi-affineの特定模型からproperな本例への適用 |
| 圏の貼り合わせ | GPS、GR、GS fanifold | 実際のsector cover、全strataの鏡関手とcoherence |
| 大域very affine HMS | MSZ、Koževnikov | 単一smooth ample divisor complementへの変更と整数gradingの整合 |
| compact/intrinsic HMS | LU、GHHPS＋Ganatra–Sheridan基礎論、Bai–Haney等 | その定理のboundary/divisor systemを今回のものと比較する |
| supportsによるdescent | AGV Theorem 1.4 | 局所圏の鏡同定、global objects・Novikov ringとの比較 |

最初の対は $V=\operatorname{Bl}_{\{x_0=0,\,x_1+x_2+x_3=0\}}\mathbb P^3$、$D$ は四座標平面のstrict transforms。$V$ はabstractにはtoricだが、この $D$ はそのtoric boundaryではない。候補 $M=\mathbb A^3\setminus\{abc=1\}$、$W=a+b+c+(abc-1)^{-1}$ のtorus chartでは、$z=(abc-1)^{-1}$ により

$$W=a+b+z+\frac1{ab}+\frac1{abz}.$$

これは既知のtoric Fano LG模型である。$\{ab\ne0\}\subset M$ の外には各fiberに交わる二本の $\mathbb A^1$ が加わる。したがって、未知の中心は方程式の発見よりも**この部分コンパクト化と指定境界の相対的な比較**である。この完全な指定図式を直ちに与える文献は今回確認できなかったが、文献の不存在や初出性を証明したとはしない。

本例では、二因子を保存して六thimbleをtorus内に置く模型と、$S_3$ 不変な模型をそれぞれ構成した。後者の固定四sheet被覆からdouble-star型の六pathsを選び、同じpathsのdirected代数が次数零の二係数PBW候補に属せば、三巡回作用によって両補正係数が消えると証明した（`thm:all-thimbles-in-torus`, `prop:fixed-cover-double-star`, `thm:cyclic-directed-rigidity`）。既知のtoric HMSからその対象・順序・weightを保つPBW比較はまだ得られていない。以下では、この条件付き消滅と相対HMSの完成を区別する。

## 1. 二次元で完成した構成と境界の意味


### Lekili–Ueda 2111.06541

- [arXiv:2111.06541v1](https://arxiv.org/abs/2111.06541v1), 2021-11-12, *On homological mirror symmetry for the complement of a smooth ample divisor in a K3 surface*。
- **Conjecture 1** は $K3\setminus H$ と、次数・divisibility に対応する type III K3 中心ファイバーの HMS。成分 Looijenga 対の distinguished complex structure と、境界の toric gluing が指定される。
- **Theorem 2** は次数 2, 4。証明の中心入力は LU 1806.04345 Theorem 1.7 の Milnor fiber/quotient-stack HMS と crepant resolution であり、任意の NC 中心ファイバーを一般 gluing する定理ではない。

### Hacking–Keating 2005.05010

- [arXiv:2005.05010](https://arxiv.org/abs/2005.05010), *Homological mirror symmetry for log Calabi–Yau surfaces*。
- Theorems 1.1, 4.7, 4.9 は maximal boundary と distinguished complex structure を持つ Looijenga 対の HMS。boundary bimodule と restriction / cup の比較が HK25 の局所入力となる。
- surface ごとの抽象圏同値だけでなく、その比較関手を次元上昇時にも保存することが必要。

### Hacking–Keating 2503.05680

- [arXiv:2503.05680v1](https://arxiv.org/abs/2503.05680v1), 2025-03-07, *Homological mirror symmetry for projective K3 surfaces*。
- **Definition 2.20, Lemma 2.21**：最大 NC CY 曲面 $Y=\bigcup Y_i$、split integral mixed Hodge structure のもと、各 Looijenga 対 $(Y_i,D_i)$ の Weinstein sector と特異境界の graph sector を collar に沿って貼る。結果は Weinstein 多様体で、向き付けられた曲面である双対複体への singular Lagrangian fibration を持つ。
- **Theorem 2.22**：$\mathcal W(M)\simeq\operatorname{Coh}(Y)$。この定理には各 $Y_i,D_i$ および全特異境界の HMS と、sector inclusion / closed pushforward の互換性が含まれる。
- **Theorem 2.52**：さらに $Y$ が projective、双対複体が $S^2$ の三角形分割なら、$\mathcal F(M)\simeq\operatorname{Perf}(Y)$、wrapped 同値と互換。
- **Proposition 3.22, Corollaries 3.46, 3.48**：構成した $M$ を Kähler K3 の滑らかな ample divisor complement と同定する。Corollary 3.48 は genus $n+1$、divisibility $k$ と、type III 側の triple point 数 $2n$・Friedman–Scattone index $k$ の対応を用い、LU の一般予想を処理する。

したがって CY3 への拡張で再現すべき核心は、(i) 境界を含む相対関手、(ii) strata の高次整合性、(iii) 貼合せ後の実際の補空間同定である。HK Theorem 2.22 は境界 CY 曲面への入力として有効であるが、その境界を持つ三次元成分の HMS を主張していない。

### Lutz 2412.06925v2

- [arXiv:2412.06925v2](https://arxiv.org/abs/2412.06925v2), 2026-09-14, *A generic Torelli theorem for certain log Calabi–Yau threefolds*。
- **Definition 2.12** の type III surface は reduced SNC、$\omega_D\cong\mathcal O_D$、双対複体が $S^2$ であり、定義自体に d-semistability を入れない。
- **Definition 2.2 / Remark 2.3** の toric model は interior blowup からなる morphism という比較的強い意味。他文献の crepant birational map を許す意味と混同しない。
- **Lemma 2.4**：三次元の interior blowup 中心は、double curve 内部の点、または一つの成分内の滑らかな曲線で、double curves と横断し triple points を避けるもの。
- **Theorem 3.7** は境界曲面の Torelli。**Theorem 1.2 = Corollary 4.12** は、すべての曲線 blowup 中心が smooth rational である toric model を持つ log CY3 の smooth family において、very general な二点で parallel transport が $H^3(U;\mathbb Z)$ の MHS を保てば対の同型を得る。
- rational-center 条件は $H^3(Y)=0$ に関わり、本質的である。maximal boundary があることから、この意味の toric model が存在するとは限らない。

これは強力な幾何学的識別入力だが HMS 定理ではない。MHS split と境界 HMS から interior sector が得られるとも述べていない。

## 2. 局所模型・potential・部分コンパクト化

### Gammage

Benjamin Gammage, **Local mirror symmetry via SYZ**, [arXiv:2105.12863v2](https://arxiv.org/html/2105.12863v2), 2024-07-22; *Bull. London Math. Soc.* **56** (2024), no. 10, 3181–3195, DOI [10.1112/blms.13126](https://doi.org/10.1112/blms.13126)。

Theorem 1.2 は $X_{m,n}\leftrightarrow X_{n,m}$ の wrapped HMS、Theorem 1.6 は skeleton、Proposition 4.1 は blowup/delete realization。compact $V$、theta-sum $W$、四成分境界の functor を指定した relative HMS は主張していない。

同著者, **Corrigendum to ‘Local mirror symmetry via SYZ’**, *Bull. London Math. Soc.* **58** (2026), no. 8, e70463; first online 2026-07-24, DOI [10.1112/blms.70463](https://doi.org/10.1112/blms.70463), [PDF](https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/blms.70463)。全文を確認。$\varphi_1=\sum_i(|z_0|^2-|z_i|^2)^2$ の perturbation を Kähler potential とした点を訂正し、標準 $\varphi_0=\sum_i|z_i|^2$ と $\varphi_2=\sum_j(\log|u_j|+\ell)^2$ で証明を修正する。Theorem 1.6 の旧証明に影響するが、主定理の撤回ではない。原論文と訂正を併記する。

### Abouzaid–Sylvan とそれ以前

Mohammed Abouzaid and Zack Sylvan, **Homological Mirror Symmetry for local SYZ singularities**, [arXiv:2107.05068v1](https://arxiv.org/abs/2107.05068), 2021-07-11, 39 pp.; [PDF](https://arxiv.org/pdf/2107.05068)。arXiv metadata は Zachary Sylvan。journal publication は今回未確認。

Theorem 1.2 は同じ open HMS を独立に証明。Theorem 1.4 は skyscraper と immersed Lagrangian。Proposition 3.1 と §3.1 は local sectorial gluing、cup/Orlov と algebraic pullback/pushforward を比較する。この局所的な関手比較を、本例の compact $V$、指定された $W$、四成分境界の全 cup の定理と同一視しない。

Theorem 1.2直後、Definition 2.12、Lemma 2.13、Remark 2.17と§3は、正実Lagrangianのwrapped endomorphismと生成、およびstructure sheafへの対応を与える。本例の $L_+=\{a,b,c>0,abc>1\}$ はその $L^+_{2,1}$ であり、[正実thimbleの同定](sections/relative-cyclic-geometry.tex)、`prop:positive-real-thimble` により、同じ実構造を保つ模型で $W$ の最小実臨界点のthimbleでもある。従って既知open HMSで $\mathcal O_U$ に対応する一対象を具体的に固定できる。正実toric thimbleの一般論自体はHanlon §4.4にも現れ、この接続の初出性は主張しない。compact directed対象の $\mathcal O_V$ との同定や残り五対象の標識は含まない。

§3.2、Lemma 3.9の証明は、product potential $\prod x_i$ のcup transformationを零fiberの成分 $\{x_i=0\}$ との交点数で分解し、各成分のdisk countを1、合計を $1+\sum y_i$ と計算する。これは成分別に重みを付けた $1+q_a x+q_b y$ を構成する直接の入口である。次に必要なのは、この局所計算の重み付きsectorial gluingとrestrictionの互換を示し、本例の同じ六thimble・境界切断に接続すること。この拡張は未構成であり、cupの係数1をPBW commutatorの係数 $c_a,c_b$ と同一視しない。[研究ノート](notes.md#asのcup計算を使う相対構成の次の手順)に再開手順を置く。

**それ以前の結果：** AS Introduction は Chan–Pomerleano–Ueda と Pomerleano の先行研究を挙げる。CPU, *Lagrangian torus fibrations and homological mirror symmetry for the conifold*, [arXiv:1305.0968v4](https://arxiv.org/abs/1305.0968v4), Comm. Math. Phys. 341 (2016), 135–178, Theorem 1.2 は指定した二対象の wrapped subcategory と resolved-conifold complement 側を比較し、Theorems 1.3–1.4 は球面と例外曲線を扱う。この幾何を今回の $U$ と未確認のまま同一視しない。

Pomerleano, [arXiv:2103.01200v1](https://arxiv.org/abs/2103.01200v1), **Proposition 1.5 = Proposition 5.30** は標数零で $uv=1+z_1+\cdots+z_{n-1}$ を扱い、§5.2.1 の式(5.20)から、鏡の環を

$$k[u_1,\ldots,u_n,w_1,w_2]/(u_1\cdots u_n-1-w_1,\;w_1w_2-1)$$

と記述する。$n=3$ では本例の $M$ であり、これは $\mathcal W(U)\simeq\operatorname{Coh}(M)$ の向きである。目標の $\mathcal W(M)\simeq\operatorname{Coh}(U)$ は AS / Gammage の添字交換を含む定理から用いる。Gammage のみを本例の最初の open HMS とする表現は避ける。

### Argüz

Hülya Argüz, **Equations of mirrors to log Calabi–Yau pairs via the heart of canonical wall structures**, [arXiv:2109.08664v3](https://arxiv.org/html/2109.08664v3), 2023-02-28; *Math. Proc. Cambridge Philos. Soc.* **175** (2023), no. 2, 381–421, DOI [10.1017/S030500412300021X](https://doi.org/10.1017/S030500412300021X)。

Example 5.1, (5.1)–(5.2) は $\mathbb P^3$ の一つの座標平面内の degree $d$ 曲線の blowup。Theorem 6.3 は指定された curve parameters を制限した Gross–Siebert mirror と AAK mirror の比較。§6 の compactification は $\mathbb P^1\times V_{\rm toric}$ の $0\times H$ に沿う blowup であり、同じ open conic bundle から任意の compactification の圏を同定する結論ではない。Example 5.2 後の CCGK potential 比較は二直線 blowup の例なので、本例の番号と混同しない。HTML の動的な日付表示より arXiv version date を優先する。

### Doran–Harder–Katzarkov–Ovcharenko–Przyjalkowski：K3格子鏡対称性

Charles Doran, Andrew Harder, Ludmil Katzarkov, Mikhail Ovcharenko and Victor Przyjalkowski, **Modularity of Landau–Ginzburg models**, [arXiv:2307.15607v2](https://arxiv.org/html/2307.15607v2), 2025-05-30, final version; *Proceedings of the Steklov Institute of Mathematics* **328** (2025), 157–295, DOI [10.1134/S008154382501002X](https://doi.org/10.1134/S008154382501002X)。v2のHTML本文の §5.2, Proposition 5.2, Appendix B.33を確認した。著者ページの252頁PDFはv1であり、現行v2と区別する。

- §5.2のMori–Mukai 2.33は直線を吹き上げた $\mathbb P^3$。標準多項式 $x+y+z+x/z+1/(xy)$ は $x=(ab)^{-1},y=a$ で今回の $W|_T$ と一致する。
- B.33は別のquartic compactification、解消曲線の交叉行列、rank18の格子と判別形式を明示する。K3コンパクト化とDolgachev–Nikulin型格子鏡対称性を本研究の新規成果としない。今回の19本の境界とopen fiberの整数homology・relative comparisonの証明は [相対模型ノート](relative-threefold-model.tex) に置く。
- **採用する格子表示。** B.33の $q_{L_{\mathcal S}}=16/9$, $q_{U\oplus\operatorname{Pic}(V)}=2/9$ は、今回の $4/9,-4/9$ と生成元の二倍で一致する。一方、v2 §5.2の表示 $E_8(-1)^{\oplus2}\oplus\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$ の判別形式は後者側に属し、B.33の格子とは一致しない。B.33の掲載交叉行列も独立に確認した。右下の符号変更で形式の差は解消するが、著者の意図した訂正は未確認であるため、当該直交分解を入力に用いない。これは全体の格子鏡対称性の反例を主張するものではない。

### 整数境界格子・dg模型の既知入力

Matthias Schütt and Tetsuji Shioda, **Elliptic surfaces**, [arXiv:0907.0298v3](https://arxiv.org/pdf/0907.0298), 2010-07-09。Corollary 7.2の $\mathrm{MW}_{\mathrm{tors}}=T^{\mathrm{sat}}/T$、Lemma 7.3の $IV^*$ component group $\mathbb Z/3$、Lemma 7.8の標数零torsion specializationの単射を原文で確認した。本例ではfull trivial latticeの判別式81、境界格子の判別式9からindex3を得て、原始性を証明する。Smith形だけから原始性を推論しない。

Dmitri Orlov, **Projective bundles, monoidal transformations, and derived categories of coherent sheaves**, *Russian Acad. Sci. Izv. Math.* **41** (1993), 133–141, [著者PDF](https://homepage.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf)。Theorem 2.6は射影束公式、Lemma 4.1・Assertion 4.2・Theorem 4.3はblowupのfully faithful functors・半直交性・生成を与える。余次元二の標準表示は $\langle j_*(p^*\operatorname{Perf}(C)\otimes\mathcal O_E(-1)),L\pi^*\operatorname{Perf}(V)\rangle$ である。これらと、正種数の中心では $\operatorname{Perf}(C)$ 全体が追加されることは既知である。

本例で固定した比較入力は次の二つであり、**この具体化の初出性は未確認**である。

- [四対象＋二対象の模型](sections/relative-orlov-generators.tex)、`thm:orlov-six-generators`：既存六線束から二つの例外因子coneと $\mathcal O(3H)$ のKoszul複体を構成し、cross RHom、整数基底変更、点の関係 $(-1,3,-3,1,0,0)$ を直接計算した。ここではtwist 0の曲線成分を右に置く。得られるcollectionはstrongではなく、$\operatorname{Ext}^1(\mathcal O(3H),Q_1)=\mathbb C$ を持つ。Orlovの一般公式だけから、これらと指定された六thimbleの対応が得られるとはしない。
- [境界曲線blowupの互換式](sections/relative-blowup-compatibility.tex)、`thm:blowup-section-compatibility`・`prop:blowup-boundary-strata`：中心が二重曲線を横断し三重点を避ける条件で、$s'=\pi^*s/e_E$、全 $Q\in\operatorname{Perf}(D)$ のboundary pushforward補正三角、追加成分の全strataへの制限と第一正規jetを明示した。これはOrlov・Cartier/Koszul列・adjunctionからの具体的導出であり、一般Weinstein surgery定理ではない。境界の $\operatorname{Coh}$ 全体への無条件なpullbackや、positive genusを有限個のexceptional objectsへ置き換える主張は含まない。

Alexei Bondal and Michel Van den Bergh, **Generators and representability of functors in commutative and noncommutative geometry**, *Mosc. Math. J.* **3** (2003), 1–36, [arXiv:math/0204218v2](https://arxiv.org/pdf/math/0204218), Theorems 2.1.2, 3.1.1, 3.1.7。compact/perfectの一致、split generator、dg Morita模型の既知入力として用いる。六直線束のstrong性、Cox Hom、境界Koszul微分は本例で直接計算する。

### CCGK

Tom Coates, Alessio Corti, Sergey Galkin and Alexander Kasprzyk, **Quantum periods for 3-dimensional Fano manifolds**, [arXiv:1303.3288v3](https://arxiv.org/abs/1303.3288), 2015-04-02; *Geom. Topol.* **20** (2016), 103–256; [PDF](https://arxiv.org/pdf/1303.3288)。§50, arXiv PDF pp. 56–57：Mori–Mukai 2–33 は直線 blowup、toric weight matrix と period を記載する。Introduction footnote 3 は period mirror と HMS の強さを区別する。

### Katzarkov

Ludmil Katzarkov, **Homological Mirror Symmetry and Algebraic Cycles**, in *Homological Mirror Symmetry*, Lecture Notes in Physics **757**, pp. 125–152, DOI [10.1007/978-3-540-68030-7_5](https://doi.org/10.1007/978-3-540-68030-7_5)。出版社 online 2008、印刷された chapter は ©2009。

§4.1, Example 4.4, pp. 133–134 に直線 blowup の五項 potential と六つの singular fiber。直前の blowup categorical gluing は **Conjecture 4.2** であって、この章から一般 blowup HMS の証明を引用できない。同名の別章が *Progress in Mathematics* **271** (2009) に存在するため、検索結果の同名・別番号の Theorem 4.2 と混同しない。

### Hanlon–Hicks

Andrew Hanlon and Jeff Hicks, **Aspects of functoriality in homological mirror symmetry for toric varieties**, [arXiv:2010.08817v3](https://arxiv.org/abs/2010.08817), 2022-03-02; *Adv. Math.* **401** (2022), 108317, DOI [10.1016/j.aim.2022.108317](https://doi.org/10.1016/j.aim.2022.108317); [PDF](https://arxiv.org/pdf/2010.08817)。

- Corollary D：smooth projective toric $X_\Sigma$ の FLTZ stopped partially wrapped category と coherent category。
- Remark 1.1：Fano で Laurent LG stop と関係する。古い定義の FS との比較に技術的留保があるので規約を省略しない。
- Theorem B / Theorem 5.1：toric divisor の Lagrangian correspondence と $K_0$ 上の対応。完全な derived pushforward functor は Introduction と Remark 5.2 で expected functoriality を仮定する。
- Proposition 6.8、Corollary 6.17：toric strata/blowdown に関する stop removal。本例の ambient inclusion $T\subset M$ への適用は自動ではない。

Corollary D、Theorem A、Corollary Cを合わせると、FLTZ模型のtropical sectionsと線束の比較・生成が得られる。Remark 1.1と脚注1はFanoの場合のpartially wrapped LG模型を扱い、従来のFukaya–Seidel模型との技術的比較を区別する。従って、この文献から本研究の**同じdouble-star pathsの六thimbleの順序、grading、Cox character weight**まで同定済みとはしない。[有限判定](sections/relative-floer-comparison.tex)、`cor:conditional-directed-floer`が要求する三つのFloer入力は、本例について未証明である。

### Hanlon：line bundleをthimbleで表す条件

Andrew Hanlon, **Monodromy of monomially admissible Fukaya–Seidel categories mirror to toric varieties**, [arXiv:1809.06001v2](https://arxiv.org/abs/1809.06001v2), 2019-03-16; *Adv. Math.* **350** (2019), 662–746; [一次PDF](https://arxiv.org/pdf/1809.06001)。

Theorem 4.5はadapted monomial divisionのsection部分圏でcoefficient monodromyを線束tensorへ対応させる。§4.4、Conjecture 4.12は一般のline bundleのthimble表現を予想として述べる一方、Proposition 4.17は **Fano、互いに十分近い正係数、Lefschetz性、標準 $\mu=\operatorname{Log}$ で $k_\alpha=1$ のadapted division** という仮定下でそれを証明する。正実sectionが正実方向の最小臨界点thimbleであることも同節に明記される。

本例では係数条件は満たすが、元の標準metricのadapted条件には障害がある。$Q=\left(\begin{smallmatrix}2&0&-1\\0&2&-1\\-1&-1&3\end{smallmatrix}\right)$ と $\mu=Q^{-1}\operatorname{Log}$ なら有限fan条件を満たすことを、四代表と二つの対称性で全十二caseについて厳密に確認した。完全な証明書は[研究ノート](notes.md#toric-thimble比較に使う有限fan証明書)に保持する。**Proposition 4.17の解析的構成をこの定係数metricへ拡張する部分は未証明であり、同命題を直接適用したとはしない。** 拡張後も、個々のthimble表現から六本の指定double-star paths・Cox weight・$T\subset M$ の比較までを推論しない。

### Cho–Hong：有限群作用と本例のtrace判定

Cheol-Hyun Cho and Hansol Hong, **Finite group actions on Lagrangian Floer theory**, [arXiv:1307.4573v1](https://arxiv.org/abs/1307.4573v1), 2013-07-17; *J. Symplectic Geom.* **15** (2017), no. 2, 307–420, DOI [10.4310/JSG.2017.v15.n2.a1](https://doi.org/10.4310/JSG.2017.v15.n2.a1); [一次PDF](https://arxiv.org/pdf/1307.4573)。

Definition 6.1とDefinition–Theorem 6.3は、共通spin profileと不変gradingを持つexact branesの有限群作用を構成する。Lemma 6.11は一般のFloer dataからcontinuationを介したcohomology圏の作用を与え、同変regular dataの存在を一律に仮定しない。§13.1、Lemma 13.1は不変exact Lefschetz fibrationの同じpath上のthimbleへの作用を扱う。

本例では [対称な幾何模型](sections/relative-cyclic-geometry.tex) の `prop:symmetric-thimbles`・`cor:cyclic-branes` が、$C_3$ に対しこれらのbrane条件を確認する。$S_3$ 全体はsphereの向きを反転する元を含むので、同じspin版の作用を無条件に要求しない。固定sheetのsigned countによるsupertrace、modulo 3の合同、double-star pathsに対する四traceは本例の直接計算である（`lem:cyclic-fixed-sheet-trace`, `cor:four-traces-from-sheets`）。四射空間の次数零への集中と次元 $2,1,2,4$ は未構成のPBW比較から得る入力であり、Cho–Hongの一般構成がその次元やCox対応を与えるわけではない。

### Yekutieli：HKRと二係数分類の適用範囲

Amnon Yekutieli, **The Continuous Hochschild Cochain Complex of a Scheme**, *Canad. J. Math.* **54** (2002), no. 6, 1319–1337；[著者の出版版PDF](https://www.math.bgu.ac.il/~amyekut/publications/diagonal/cjm.pdf)、[arXiv:math/0111094v1](https://arxiv.org/abs/math/0111094v1), 2001-11-08。Theorems 0.3, 0.4とCorollary 0.6を確認した。後者は、smooth separatedな相対次元 $n$ のschemeで $n!$ が基礎環上可逆という仮定のもと、global Hochschild cohomologyをpolyvectorのsheaf cohomologyへ分解する。Remark 0.7により、証明にgapのあった旧論文 *Decomposition of the Hochschild Complex of a Scheme in Arbitrary Characteristic* の代わりにこの論文を用いる。

本例では $H^1(V,T_V)=H^2(V,\mathcal O_V)=0$ とtilting Moritaにより $HH^2(A)=H^0(V,\wedge^2T_V)$ とし、二つの正weight方向を $y\partial_e\wedge\partial_v$、$z\partial_e\wedge\partial_v$ に対応させる。これは[有限判定](sections/relative-floer-comparison.tex)、`cor:directed-positive-hh`の幾何的な照合である。**HKRは、`thm:directed-two-parameter`の直接のPBW・normal form証明の代用ではない。** 二係数による全積の分類、84次元の自由性、結合則、同型と逆の多項式性はquiver関係と明示的star productから証明する。特に代数模型内の $(q_a,q_b)=(1,1)$ への特殊化と、その値を実際のFloer圏へ移す解析的入力を区別する。

### Seidel：非可換因子・pencilと部分コンパクト化

Paul Seidel, **Fukaya $A_\infty$-structures associated to Lefschetz fibrations. II**, [arXiv:1404.1352v6](https://arxiv.org/abs/1404.1352v6), 2017-06-01, [PDF](https://arxiv.org/pdf/1404.1352)。Definition 2.9は、固定した $A$ と可逆bimodule $P$ に対する $B=A\oplus P[1]$ の非可換因子構造と、三角 $P\xrightarrow{\theta}A\to B$ の切断類を定める。式(2.55)–(2.59)、Lemma 2.12、Lemma 2.14、§2(h)を原文で確認した。

- Lemma 2.12の一意性仮定は **全ての $r\ge1$** に対する $H^{<0}\operatorname{RHom}_{A^e}(P^{\otimes_A r},A)=0$ である。一階のExtだけでは足りない。
- 本例では $P=A^\vee[-3]$ がFourier–Mukai kernel $\Delta_*K_V$ に対応し、全tensor冪は $\Delta_*K_V^r$ に対応する。二つのsheaf間の負Ext消滅により全仮定を満たす。切断類は $H^0(-K_V)=\mathbb C^{30}$、Koszul模型の類はその反標準切断である。
- §2(h)の有限直積の半単純基底環への拡張を用い、六objectの $\mathbb Z$-graded代数として扱う。2-periodic化して負Ext条件を省略しない。Remark 2.11のcyclic symmetryは別条件であり、canonicalなCalabi–Yau enhancementまで一意と主張しない。
- Lemma 2.14は二つの切断類が非可換pencilを同型まで決める。本例では共通Čech–Koszul模型の有限homological perturbationによりpencil構造を構成した上で用いる。

これは本研究のhigher-product比較の既知基盤である。今回具体化したのは16矢印・14関係の $A$、30個のCox単項式、$m_4$ のone-dual bar類としての $s_\tau$、nonformalityと固定marking下の一意性。Floer側のdirected代数には同じpathsのPBW比較を仮定する条件付き同定があるが、その比較と境界切断類の同定は未完成である。この文献から相対HMSが完成したとはしない。

切断族のKoszul模型によるArtin基礎上の実現と、標識を忘れた一次Hochschild classの核は[切断変形](sections/relative-section-deformations.tex)で別に証明する。Seidelの同型類の一意性だけから、全変形groupoid・derived moduli・cyclic構造の同値を推論しない。

Paul Seidel, **Fukaya $A_\infty$-structures associated to Lefschetz fibrations. II 1/2**, [arXiv:1504.06317v2](https://arxiv.org/html/1504.06317v2), 2015-11-11; *Adv. Theor. Math. Phys.* **20** (2016), no. 4, 883–944, DOI [10.4310/ATMP.2016.v20.n4.a5](https://doi.org/10.4310/ATMP.2016.v20.n4.a5)。

Question 1.1、Remark 5.3 は fiberwise compactification の formal deformation の自明性が一般原理でないことを明示する。Theorem 1.2 / 4.1、Corollary 4.2 は anticanonical Lefschetz pencil と GW 不変量から選ぶ bulk term のもとで formal deformation を自明化する。本文は主結果の完全証明を別途とする。この論文だけで $T\subset M$、bulk 未指定、parameter 1 での実際の圏、boundary functor の整合性まで得ることはできない。後続完全証明と本例への適用は未照合。

### 反標準切断の圏論的記述との関係

Songtao Ma, **Reconstruction of Fano manifolds from the orthogonal to an exceptional coherent sheaf**, [arXiv:2610.21904v2](https://arxiv.org/abs/2610.21904v2), 2026-10-21, [PDF](https://arxiv.org/pdf/2610.21904)。Corollary 2.2、Lemmas 3.1, 3.2で、反標準切断をSerre functorからidentityへの自然変換として捉える記述と、その積との整合を確認した。主定理はvery ample反標準束を持つFano多様体のexceptional coherent sheafの直交からの復元であり、今回の特異境界のHMSを述べるものではない。反標準切断の圏論的解釈自体を今回の新規性としない。本例のExt同定はproduct tiltingと対角kernelから本文中で直接証明する。

### Beauville・Toda：K3の変形と圏的Kodaira–Spencer写像

Arnaud Beauville, **Fano threefolds and K3 surfaces**, [arXiv:math/0211313v1](https://arxiv.org/abs/math/0211313v1), 2002-11-20；[一次本文HTML](https://arxiv.org/html/math/0211313v1)。Proposition 1.1は滑らかな対の変形とforgetful tangent mapを $T_V\langle S\rangle$ で記述する。Proposition 1.4はPicard部分格子 $R$ を保つK3変形の非障害性と、$c_1(R)$ の直交補空間による接空間を与える。§3、特に式(3.3)–(3.5)はFano–K3対から格子偏極K3への写像がsmoothで、相対次元が $b_3(V)/2$ であることを証明する。これらの一般的な偏極K3変形論を本研究の新規成果とはしない。

Yukinobu Toda, **Deformations and Fourier–Mukai transforms**, [arXiv:math/0502571v3](https://arxiv.org/abs/math/0502571v3), 2007-04-06；[一次PDF](https://arxiv.org/pdf/math/0502571)。Theorem 2.5のHKR、§4の一次変形の構成、Theorem 1.1のFourier–Mukai同値との互換を確認した。$HH^2$ の $H^2(\mathcal O)$、$H^1(T)$、$H^0(\wedge^2T)$ は、それぞれtwisting、複素構造、非可換の一次方向として扱われる。任意次数の変形の同値を、この一次変形の定理だけから引用しない。

本例の[切断変形](sections/relative-section-deformations.tex)、`thm:section-ks-kernel`は、滑らかな場合も特異な場合も

$$\ker\kappa_s^{\mathrm{cat}}=\mathbb C s+H^0(V,T_V)\cdot s$$

をsection–$m_4$模型から具体的に証明する。滑らかな $S=D_s$ では`thm:smooth-section-ks`により圏的classと通常のKS classを比較し、$H|_S,F|_S$ を保つ18方向を得る。**18次元という偏極K3の幾何は上の既知理論の具体化であり、$HH^2(S)$ 全22方向や30次元の標識付き切断空間と同一ではない。** 非零 $\tau$ のpencilは実際にisotrivialで、非標識の接classは零となる一方、$\tau=0$ のclassは非零である。標識付き検出、標識を忘れた核、滑らかなK3との比較を区別する。この具体的比較の初出性は未確認であり、滑らかなK3 locusへの移行から最大NC境界の同一stop・log平滑化・nearby cycles・鏡写像の存在は推論しない。

### AAK

Mohammed Abouzaid, Denis Auroux and Ludmil Katzarkov, **Lagrangian fibrations on blowups of toric varieties and mirror symmetry for hypersurfaces**, [arXiv:1205.0053](https://arxiv.org/abs/1205.0053); *Publ. Math. IHÉS* **123** (2016), 199–282, DOI [10.1007/s10240-016-0081-9](https://doi.org/10.1007/s10240-016-0081-9); [著者 PDF](https://people.math.harvard.edu/~auroux/papers/slblowup.pdf)。

Assumption 1.4：$c_1(V)\cdot C>\max(0,H\cdot C)$。Theorem 1.5 は $\operatorname{Bl}_{H\times0}(V\times\mathbb C)$ の SYZ mirror、Theorem 1.7 は open conic bundle の SYZ mirror。Remark 1.3 は SYZ と HMS の区別。Theorem 1.6 の generalized SYZ statement は未証明の FS category の性質への依存を明示する。同じ open conic bundle を持つ $\operatorname{Bl}_{\rm line}(\mathbb P^2\times\mathbb C)$ と compact $\operatorname{Bl}_{\rm line}\mathbb P^3$ の compactification を混同しない。

### Auroux と Hori–Vafa

Denis Auroux, **Special Lagrangian fibrations, wall-crossing, and mirror symmetry**, [arXiv:0902.1595](https://arxiv.org/abs/0902.1595); *Surveys Differential Geom.* **13** (2009), 1–47; [著者 PDF](https://people.math.harvard.edu/~auroux/papers/slagjdg.pdf)。§3.3, Propositions 3.3–3.4 は local conic bundle/hypersurface complement の SYZ 原型。p. 29 の $\operatorname{Bl}_{\rm line}(\mathbb P^2\times\mathbb C)$ の potential、§5 の relative framework は本例の compact relative HMS の証明ではない。

Kentaro Hori and Cumrun Vafa, **Mirror Symmetry**, [arXiv:hep-th/0002222v3](https://arxiv.org/abs/hep-th/0002222), 2000-03-31。toric superpotential の物理的導出の一次資料であり、categorical HMS の定理としては引用しない。

### Mutation

David Nadler, **Wall-crossing for toric mutations**, [arXiv:1806.01381v2](https://arxiv.org/abs/1806.01381), 2018-06-06; *Proceedings of the Gökova Geometry-Topology Conferences 2018/2019* (2020), 67–89; [PDF](https://arxiv.org/pdf/1806.01381)。Theorem 1.5、Corollary 1.6 は product potential の local schober と mutation。同形の $\{\prod z_i\neq\epsilon\}$ が現れても、本例の theta-sum potential の FS invariance を主張する結果ではない。

James Pascaleff and Dmitry Tonkonog, **The wall-crossing formula and Lagrangian mutations**, [arXiv:1711.03209](https://arxiv.org/abs/1711.03209); *Adv. Math.* **361** (2020), 106850; [PDF](https://arxiv.org/pdf/1711.03209)。Theorem 1.1 は monotone manifold の divisor complement に埋め込まれた Liouville domain、grading 等の条件、非零 HF を持つ exact Lagrangians の disk potentials の比較。Theorems 1.2 / 4.20 は del Pezzo mutation、§5 は高次元例。ambient partial compactification の一般的 FS equivalence ではない。

### Exact Lefschetz構造と部分コンパクト化の条件

Kenji Fukaya, Paul Seidel and Ivan Smith, **Exact Lagrangian submanifolds in simply-connected cotangent bundles**, *Invent. Math.* **172** (2008), 1–27, DOI [10.1007/s00222-007-0092-8](https://doi.org/10.1007/s00222-007-0092-8), [一次PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/fusesm.pdf)。§1a / Lemma 2はample line bundleのpencilで、分母の零因子がSNC、分子の零因子が境界近傍でsmooth reducedかつ全strataに横断する仮定からparallel transportの完備性を得る。Remark 18は接続をinfinityでtrivialに変更し、compact exact Lefschetz模型へ移す工程を明記する。

Mark McLean, **Lefschetz fibrations and symplectic homology**, *Geom. Topol.* **13** (2009), 1877–1944, DOI [10.2140/gt.2009.13.1877](https://doi.org/10.2140/gt.2009.13.1877), [出版社PDF](https://msp.org/gt/2009/13-4/gt-v13-n4-p02-p.pdf), [arXiv:0709.1639v4](https://arxiv.org/abs/0709.1639v4)。Definition 2.12のhorizontal collar、Definition 2.14、Theorem 2.15の大きなbase formによるconvex性、Lemma 8.6の証明Step 1を一次資料で確認した。本例ではpositive ample boundaryから $\psi=e^\phi$ とcomplete transportの評価を直接構成し、Step 1のprimitive cutoffを**cofinalなend上だけ**で再現する。変更しないcoreは全六thimbleを含み、それらのconnectionを保つ。Theorem 8.5のample-pencil仮定をgraph compactificationに未確認のまま適用しない。

本例の [因子を保つtransport](sections/relative-divisor-transport.tex) は、$r=abc$ として $\Phi=(a,b,W,r,ra,rb,rc)$ の閉埋込み、相対解消上の正のlog-pole係数、凸再パラメータ化を直接使う。`thm:all-thimbles-in-torus` は任意の六distinguished pathsのcompact exact thimbleを $T$ 内に配置する。この証明は上記の一般的なcomplete transport/cutoffの方法を具体化したもので、標準toric模型とのexact比較を主張するものではない。

実際、$(0,1,s)\in F_s$ の小さなholomorphic diskは、境界が $F_s\cap T$ にあり中心が追加divisorに入るので、自然な包含についてTheorem 1.3のno-escapeをそのまま使えない。標準toric primitiveもsmoothな $M$ のprimitiveにexactには延びない。また二因子を保つconnectionと $S_3$ 不変connectionを同時に要求すると、三重交点 $(0,0,0)$、$W=-1$ で矛盾する。このため因子適合模型と対称模型の同じpaths・braneを保つ比較が必要である。全空間completionと指定open-HMS stop・polarizationの比較、HK鏡とのWeinstein同定も残る。Lemma 8.6の全statementやStein deformation classの一致でこれらを一括して解決済みとはしない。

### 消滅格子の整数同定

V. V. Nikulin, **Integral symmetric bilinear forms and some of their applications**, *Math. USSR Izv.* **14** (1980), 103–167, DOI [10.1070/IM1980v014n01ABEH001060](https://doi.org/10.1070/IM1980v014n01ABEH001060), [原典PDF](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1677&what=fullteng)。Proposition 1.6.1 / Corollary 1.6.2で原始直交補の判別形式の符号反転、Corollary 1.9.4でsignatureと判別形式によるgenus、Theorem 1.14.2でindefinite latticeのgenus内一意性を確認した。本例の直交補はsignature $(2,2)$、判別群 $\mathbb Z/9$、形式 $-4/9$。rank4が各奇素数でlength+2を超え、2-primary群は零なので一意性を適用でき、$\mathbb U\oplus\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$ に同定する。

Daniel Huybrechts, **Lectures on K3 surfaces**, [著者draft](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), Chapter 7, Proposition 5.5の証明（draft pp.137–138）で、局所Picard–Lefschetz反射と消滅球面の平方 $-2$ の符号を確認した。draftの頁を出版版の頁と扱わない。Rim torusの整数全射、torus chartからの消滅格子の実際の等長同型、境界restrictionの $K_0$ 像との比較は、本研究ノートで個別に証明している。抽象格子の一致からWeinstein同型を推論しない。

## 3. 相対HMSと境界関手

目標は enhanced/split-closed categories における

$$
\begin{array}{ccc}
\mathcal W(F_D)&\xrightarrow{\cup}&\mathcal W(M,\mathfrak f_D)\\
\downarrow\simeq&&\downarrow\simeq\\
\operatorname{Coh}(D)&\xrightarrow{i_*}&\operatorname{Coh}(V)
\end{array}
$$

および quotient $\mathcal W(M,\mathfrak f_D)\to\mathcal W(M)$ と $\operatorname{Coh}(V)\to\operatorname{Coh}(V\setminus D)$ の対応。抽象的な boundary HMS から、指定した $M$ の stop ribbon としての埋込みは従わない。

標準 adjunction は $Li^*\dashv i_*\dashv i^!$。GHHPS Corollary 4.16 は cup の右 adjoint と $i^!$ を対応させる。cap とだけ書いて左／右 adjoint を混同しない。HK25 Lemma 2.18 の証明には pushforward を pullback の left adjoint とする一文があるが、直後の cup/right-adjoint の記述と標準 adjunction を合わせれば前者は right の誤植と読むのが整合的。主張する図式自体は cup と $i_*$ である。

**Benjamin Gammage–Vivek Shende, Mirror symmetry for very affine hypersurfaces**, Acta Math. 229 (2022), 287–346；arXiv:1707.02959v3 (2021-01-19)。一次資料：<https://arxiv.org/pdf/1707.02959v3>。

Theorem 7.4.1 は smooth toric variety/対応する toric stack の全 toric boundary と FLTZ boundary の wrapped microlocal category の同値。§7.2 の orbit closure restriction–microlocalization を adjoint 化し、§7.4 で全 strata の colimit を比較する。証明は GR descent を affine から étale descent で globalize する。ambient variety が abstract toric というだけでは任意の anticanonical divisor に適用できない。

**Ganatra–Hanlon–Hicks–Pomerleano–Sheridan, Homological mirror symmetry for Batyrev mirror pairs**, arXiv:2406.05272v2 (2024-11-17)。一次資料：<https://arxiv.org/pdf/2406.05272v2>。

Theorems 4.12–4.13 は cup–microlocalization の左 adjoint–toric boundary $i_*$ を比較し、**Theorem 4.14** で $D^b_{dg}\operatorname{Coh}(\partial Y^*)\to D^b_{dg}\operatorname{Coh}(Y^*)$ と $\operatorname{Perf}\mathcal W(F)\xrightarrow{\cup}\operatorname{Perf}\mathcal W(S)$ の自然準同型まで可換な図式を得る。Corollary 4.16 の右 adjoint は $i^!$。Appendix A Theorem A.3 は arclike negative pushoff の partial cap。

§3.2 の脚注は、任意の sector inclusion に対する Künneth functoriality が GPS で示されているわけではないと注意し、一つの stabilization を固定する。全選択に無条件の canonical 性を付けない。global compact Batyrev theorem と toric local functor theorem の仮定は分ける。

**Josephine Hlavinka, Functorial Homological Mirror Symmetry for Acyclic Cluster Varieties**, arXiv:2611.12751v1 (2026-11-09)。一次資料：<https://arxiv.org/html/2611.12751v1>。

- Definition 2.10のreally full rank は full rank で、さらに exchange columns が saturated な整数部分格子を生成するという条件。等価に rows が $\mathbb Z^n$ を生成し、単なる rational full rank より強い。
- §2.2 の standing convention は RFR・acyclic。Construction 2.24 の restricted independent-set fan と binomial centers の affine blowups が対象。導入で全モデルのquasi-affine性を述べ、Proposition 2.35では $K_0=\mathbb Z$ を示す。
- **Theorem 4.4**：全 inactive strata の poset 上の functors の同値。個別 stratum の end pushforward は $(k^*)^L\simeq k_*[-\operatorname{codim}]$ に対応（Remark 2.33：normal bundle trivial）。
- **Theorem 4.16**：全境界 $\operatorname{Fuk}(\partial\mathcal X)\simeq\operatorname{Coh}(\partial\mathcal A)$、boundary inclusion $\leftrightarrow\partial k_*$、全 stop removal $\leftrightarrow\operatorname{Coh}(\mathcal A)\to\operatorname{Coh}(\mathcal A\setminus\partial\mathcal A)$。個別 strata の shift と全境界図式の正規化を区別する。
- Theorems 4.6, 4.7：microlocalization、freezing と stop/handle removal の自然性。
- **Ansatz 1.8** は constructed mirror と元の affine cluster variety を Weinstein 同一視する追加仮定。§5 全体の self-mirror 応用の条件付き部分と無条件の constructed-mirror HMS を混同しない。

今回への判断：最も近い先行定理。ただし proper V はそのままquasi-affine classに入らず、compactification と全境界の追加検証が必要。別の cluster chart が使える可能性は未検証。

**Mingyuan Hu–Vivek Shende, On sinks and mirrors**, arXiv:2611.11660v1 (2026-11-08)。一次資料：<https://arxiv.org/html/2611.11660v1>。

Theorem 1.3 は full-rank sink-recurrent skew-symmetrizable seed の実際の cluster A variety に Weinstein structure を与え、dual cluster stack X との wrapped HMS と tori restriction の互換性を証明する。RFR/unimodular/full-rank は別条件。Appendix A の直接 skeleton 計算は unimodular acyclic case、Appendix B は affine Liouville structure との比較。

Theorem 2.1 の Sylvan–Orlov–Viterbo descent は、Weinstein domains $O\subset V$ の共通 stop F に swappability、spherical twist による $\ker q$ の保存、$J_0c=0\Rightarrow Jc=0$ を要求して pullback square を得る。Lemma 2.2 の正の exact circle action は十分条件。任意 SNC に無条件ではない。Hlavinka の引用時には未公表でも現在は一次本文がある。ただし全 self-mirror Ansatz が自動解消するとは今回確認していない。

**Si-Yang Liu–Kyungmin Rho, Local Homological Mirror Symmetry**, arXiv:2611.07202v1 (2026-11-04)。一次資料：<https://arxiv.org/pdf/2611.07202v1>。

Theorem 1.4 は既知 HMS pair $(X,Y)$（X Weinstein sector、Y smooth quasi-projective）と line bundle tensor の mirror である graded exact symplectomorphism を入力に、projective line bundle と stopped mapping cylinder を対応させる。Corollary 1.5 の証明で zero/infinity-section pushforward と Orlov cup を同定し、line bundle／punctured line bundle への stop removal。Corollaries 1.6, 1.7 は projective bundles の chain/cycle gluing。

法束を含む collar に有力だが、基底 HMS と tensor-monodromy は追加入力。任意の log CY3 対の定理ではない。line bundleは $\operatorname{Pic}(Y)$ の元として扱う。

**Benjamin Gammage–Maxim Jeffs, Homological mirror symmetry for functors between Fukaya categories of very affine hypersurfaces**, arXiv:2210.03227v2 (2025-01-02), J. Topology 18 (2025), e70012, DOI:10.1112/topo.70012。一次資料：<https://arxiv.org/html/2210.03227v2>。

Proposition 3.4.1はtoric boundaryのcup–$i_*$とcounterclockwise monodromy–anticanonical tensorの対応を与える。§1.3 は nonzero exponents が Newton boundary、unimodular maximal triangulation、constant exponent が全 maximal cells の vertex 等を仮定し、mirror toric variety を smooth Fano とする。Remark 2 は non-Fano 一般化の未処理点を明記。Theorem 3.4.4(2)：$\alpha_0\leftrightarrow i_{X*}$。Theorem 4.2.1：$\alpha_\infty\leftrightarrow\pi_X^*[1]$。Theorems 4.2.5/4.3.6：restriction–singularity quotient の mod-2／equivariant graded 版。Theorem 5.0.2：別の inclusion functor。$\Omega$ と $\Omega/f$ の grading、canonical twist、shift を落とさない。任意 compactification の全境界 theorem ではない。

**Gammage–Ian Le, Mirror Symmetry for Truncated Cluster Varieties**, SIGMA 18 (2022), 055；**現行 arXiv:2103.12232v5 (2026-08-05)**。一次資料：<https://arxiv.org/html/2103.12232v5>；<https://sigma-journal.com/2022/055/sigma22-055.pdf>。

現行版冒頭の改訂注は、旧 §5 の誤りにより §5.2–5.3 の証明が無効となり、§5 全体を削除したと明記する。旧版のその節をsmooth divisor complementや指定compactificationの同定に使わない。

Theorem 4.12のtruncated cluster HMSでは、Remark 2.2・Example 2.4で高余次元boundary strataを除き、Construction 2.6と§4のseedに指定されたsubtori/binomial centersとWeinstein handle attachmentを用いる。pants $1+x+y=0$ は元のchartでこのseed条件を満たさない。Remark 2.7はexactな構成で切断定数を $-1$ に固定する理由も述べる。一方、**Theorem 4.13の代数的blowup-and-delete pushoutは、smooth variety/DM stack・因子・その内部のsmoothな余次元二中心に対する一般命題として述べられ、toric seedに限定された定理ではない。** この一般代数的入力と、Theorem 4.12の鏡側構成の適用範囲を分ける。

本研究の境界曲線blowupでは、射影ambientに残した全SNC境界、section natural transformation、Orlov補正三角、法束と全strataのrestrictionを指定している。これらのB側の式を、同文献の既知pushoutを越える完成HMSと扱わない。特異な全境界の $\operatorname{Coh}$ にderived pullbackを使う場合には有界性も別途必要であり、本研究の命題は $\operatorname{Perf}$ 上で証明した。compactificationの鏡を加える課題は現行 §1.2、高次元toric geometryとの関係は §1.3 に残されている。

## 4. Categorical descentと基本部品

**Gaitsgory–Rozenblyum, A Study in Derived Algebraic Geometry**, Vol. II, Chapter 8, Appendix A, **Theorem A.1.2**（旧章番号による引用との対応に注意）。一次資料：<https://people.mpim-bonn.mpg.de/gaitsgde/Book/Vol2.pdf>；<https://people.mpim-bonn.mpg.de/gaitsgde/Book/algebroids.pdf>。

almost finite type affine derived schemes の pushout で vertical closed embeddings / horizontal finite のとき、IndCoh の !-pullback square が pullback。adjoints を取って proper pushforward の IndCoh pushout、compacts に戻して適切な coherent Morita pushout。Corollary A.2.2 の Perf は pullback であり Coh の covariant pushout と別。通常の有限型 SNC union は affine locally にこの finite closed-pushout を持つ。globalization と全交叉の coherent diagram を指定して使う。GS §7.4、HK25 Theorem 2.22 が実際の使用例。

**Ganatra–Pardon–Shende, Sectorial descent for wrapped Fukaya categories**, JAMS 37 (2024), 499–635；**arXiv:1809.03427v4** (2023-08-27)。03472 は別論文。一次資料：<https://arxiv.org/pdf/1809.03427v4>。

Definition 1.32 は characteristic foliations の orthogonality、互換 defining functions と Poisson commutation を要求し、Weinstein cover は全 strata reductions の convexification が Weinstein up to deformation。Theorem 1.35 は有限 Weinstein sectorial cover の全多重交叉の W の hocolim を pre-triangulated equivalence とする。stopped 版は mostly Legendrian stop が全内部境界と外部境界近傍から離れる条件。Theorem 1.20 は差が mostly Legendrian の stop removal を linking disks の quotient とする。Example 1.23 では Weinstein fiber LG model の kernel は cup image が生成する。

これらは既に存在する sector cover/stop に適用する定理であり、任意の algebraic SNC decomposition から sectors を無条件に作る定理ではない。

**David Nadler, Wrapped microlocal sheaves on pairs of pants**, arXiv:1604.00114v1。<https://arxiv.org/pdf/1604.00114v1>。Theorem 1.13 (=Corollary 5.28) は tailored pants の wrapped microlocal category と monomial LG matrix factorizations の Z/2-graded 同値。指定 Liouville structure の Z-graded Fukaya theorem と無条件に同一視しない。

**Yankı Lekili–Alexander Polishchuk, Homological mirror symmetry for higher-dimensional pairs of pants**, arXiv:1811.04264v6 (2020-02-11), Compositio Math. <https://arxiv.org/pdf/1811.04264v6>。Theorem 1.1.1 は適切な grading/stops と categorical resolution、Corollary 1.1.2 は fully wrapped category と $D^b\operatorname{Coh}(x_1\cdots x_{n+1}=0)$。局所 building blocks は既知だが、任意の gluing automorphisms・法束・ambient stop の整合が自動で付くわけではない。

**Fang–Sun–Zhou, Homological Mirror Symmetry for Conic Bundle**, arXiv:2605.16040v1 (2026-05-15)。<https://arxiv.org/html/2605.16040v1>。Theorem 1.2 は compact toric Fano orbifold S、その Givental polynomial から作る conic bundle の RSTZ skeleton L に対する Weinstein neighborhood と $\mu\mathrm{Sh}^w(L)\simeq\operatorname{Coh}(K_S\setminus\{w=-1\})$。導入と Remark 1.4 は一般次元で W(conic bundle) を主張しないと明記。stopped LG relative HMS も扱わない。S=P1 は Proposition 1.1 で wrapped HMS。Theorem 1.6/6.4 の cap formula は characteristic cycles であり全 A-infinity functor ではない。

## 5. 鏡の方程式・退化・幾何的gluing

### Argüz–Gross 2007.08347

- [arXiv:2007.08347v2](https://arxiv.org/abs/2007.08347v2), 2021-12-16; *The Higher Dimensional Tropical Vertex*, Geom. Topol. 26 (2022), 2135–2235。
- smooth toric variety の境界内の hypersurface blowup で得られる log CY 対を中心に扱う。
- **Theorem 1.1**：initial widgets を含む consistent scattering diagram の存在・同値を除く一意性。**Theorem 1.2 = Theorem 6.1**：この計算的 diagram が適切な PL 変換のもと canonical punctured-GW diagram に一致。
- mirror algebra の構成・計算を与えるが Fukaya 圏や stop、全 relative functor を構成しない。複数中心の交差条件を個別モデルで再確認する必要がある。本監査では一般の五次退化の交わる曲線中心へそのまま適用できるとは確認していない。

### Gross–Siebert 2105.02502

- [arXiv:2105.02502v2](https://arxiv.org/abs/2105.02502v2), 2022-05-06; *The canonical wall structure and intrinsic mirror symmetry*, Invent. Math. 229 (2022), 1101–1202。
- **Assumptions 1.1 / 1.2** の absolute/relative 条件に注意。absolute 条件には good cones の最大次元、good 一次元 strata の接続条件、高次元 strata の good boundary の連結性がある。「任意の log CY 対」は定理の正確な仮定ではない。
- **Theorem 5.2**：canonical wall structure の consistency。**Theorem 6.1**：broken-line theta multiplication と intrinsic punctured-GW multiplication の一致。
- formal/algebraic mirror construction の結果であり、HMS、stop 同定、指定 $X\setminus H$ の Liouville 同定を結論しない。

### Argüz 2109.08664

- [arXiv:2109.08664v3](https://arxiv.org/abs/2109.08664v3), *Equations of mirrors to log Calabi–Yau pairs via the heart of canonical wall structures*。
- **Theorem 4.6**：heart による theta ring が mirror coordinate ring を与える。**Theorem 6.3**：一つの境界 hypersurface blowup に対し、例外曲線パラメータを残す specialization が Abouzaid–Auroux–Katzarkov の鏡と一致。
- **§5, equation (5.2), $d=1$** は現行 toy model の $M\cong\mathbb A^3\setminus\{abc=1\}$ を与える入力。theta 和 $a+b+c+(abc-1)^{-1}$ は LG 候補だが、指定 HK boundary mirror との同定や stopped relative HMS は追加問題。
- **Theorem 3.9** の relevant curve cone と Mori cone の一致は dimension 2。Remark 3.10 は高次元の一般化への注意を与える。これを log CY3 に無条件で移さない。

### topological SYZ

- Argüz, [arXiv:2003.11589v1](https://arxiv.org/abs/2003.11589v1), *Topological torus fibrations on Calabi–Yau manifolds via Kato–Nakayama spaces* は関連する topological SYZ 構成の解説。topological torus fibration と、exact Liouville/Weinstein mirror の同定は異なる。

### Doran–Harder–Thompson 1601.08110

- [arXiv:1601.08110v3](https://arxiv.org/abs/1601.08110v3), 2016-11-07; *Mirror symmetry, Tyurin degenerations and fibrations on Calabi–Yau manifolds*, String-Math 2015, PSPM 96 (2017), 93–131。
- smooth anticanonical divisor を共有する二つの quasi-Fano の Tyurin degeneration が主題。LG regular fibers と monodromies を照合して端を貼り、球面上の滑らかな fibration を得る。
- **Theorem 2.3**：仮定された mirror/topological gluing データのもと Euler characteristic の鏡関係。一般の HMS / holomorphic reconstruction / arbitrary SNC dual complex を証明する定理ではない。

### Doran–Kostiuk–You 1910.11955

- [arXiv:1910.11955v3](https://arxiv.org/abs/1910.11955v3), 2023-01-23, *The Doran–Harder–Thompson conjecture for toric complete intersections*。
- **Theorems 1.1 = 5.11, 1.2 = 5.12**：nef partition の refinement から得る toric complete intersection の Tyurin degeneration に対して、period / full I-function の Hadamard・residue gluing。
- §4 の quintic は具体的な試験例。generalized functional invariant により特定 K3-fibration の幾何も制御するが、Fukaya 圏や closed pushforward に対応する relative functor は対象外。

### Doran–Kostiuk–You 2112.12891

- [arXiv:2112.12891v2](https://arxiv.org/abs/2112.12891v2), 2026-01-01, *Degenerations, fibrations and higher rank Landau–Ginzburg models*。
- **Theorem 1.2 = 2.8**：relative Euler relation。**Theorems 1.3 = 5.4, 1.4 = 5.5**：relative periods / I-functions の gluing。
- rank-2 LG models を貼る基本構想は **Conjecture 1.1**。反復退化・higher rank を扱うが、一般 semistable degeneration と higher-dimensional base への fibration は **Conjecture 1.6 = 7.3**。SNC gluing の一般形も Conjectures 1.7, 8.2 として残る。
- §7 の quintic 反復分解は実例設計に有用だが、全 strata 相対 HMS を既知扱いする根拠にはならない。

### Barrott–Doran 2105.02617

- [arXiv:2105.02617v1](https://arxiv.org/abs/2105.02617v1), 2021-05-06, *Towards the Doran–Harder–Thompson conjecture via the Gross–Siebert program*。
- **Theorem 0.5 = 2.12**：log toroidal family 内の transverse な strict complete intersection CY subvariety を同時に formal smoothing する。
- **Corollary 2.14** は適合する toric–Tyurin degeneration から mirror CY fibration。**Theorem 3.8** の reconstruction には fiber の一次元複素 moduli と surjectivity 条件などがある。
- DHT の幾何的構成を進める結果だが一般の HMS ではなく、toric compatibility を確認する必要がある。

### Sukjoo Lee 2304.10625

- [arXiv:2304.10625v1](https://arxiv.org/abs/2304.10625v1), 2023-04-20; published: *Semistable degenerations of Calabi–Yau manifolds and mirror P=W conjectures*, Forum Math. Sigma 12 (2024), e94, [DOI:10.1017/fms.2024.79](https://doi.org/10.1017/fms.2024.79)。
- v1 の主設定は $X_c=\bigcup_{i=0}^{N}X_i$ の incidence が **standard $N$-simplex** 型。これを無条件に任意の triangulated $S^3$ 全体へ拡張した定理と読まない。
- **Hypothesis 4.6**：交差 strata に対応する hybrid LG の regular fibers の symplectomorphism、potentials の整合、三重交差の cocycle が identity と homotopic になる条件。さらに line-bundle/monodromy Ansatz 3.7 に依存。
- **Proposition 4.7**：これらを用いる symplectic fibration $Y\to\mathbb P^N$。**v1 Theorem 4.8 / published Theorem 4.9**：Euler relation。**v1 Theorem 5.1**：local strong mirror P=W を仮定した大域 P=W。
- 構成はそれ自体では complex structure を与えないと本文が明記する。HMS 定理ではない。
- published **Remark 6.14** には smooth toric variety の moment-polytope 型への拡張の議論がある。本監査ではこの remark の全文再取得に失敗したため、主定理と同等の完全一般定理とは扱わない。
- quintic の五成分、10 double、10 triple、5 quadruple、fivefold empty の図式は $\partial\Delta^4$ 型であり、standard $\Delta^4$ の主設定へ直接代入してはいけない。disconnected strata による nerve と真の dual complex の差も確認すべきである。

## 6. 既知の大域HMSと2026年の進展

### Gammage–Shende 2104.11129

- [arXiv:2104.11129v2](https://arxiv.org/abs/2104.11129v2), 2022-08-12; *Homological mirror symmetry at large volume*, Tunis. J. Math. 5 (2023), 31–71。
- 入力は contractible strata を持つ **fanifold**。toric varieties を toric boundary strata に沿って貼る側 $\mathbf T(\Phi)$ と、FLTZ normal model を持つ Weinstein 側 $\mathbf W(\Phi)$ を組にする。
- **Theorem 4.1**：Weinstein manifold / relative skeleton の構成。**Theorem 5.3**：coherent diagram と microlocal sheaf の sheaf-level equivalence。**Theorem 5.4**：$\operatorname{Coh}(\mathbf T(\Phi))\simeq\operatorname{Fuk}(\mathbf W(\Phi),\partial\mathbb L(\Phi))$。
- 記法は presentable IndCoh / Fukaya-module categories であり、小さい圏を使う場合は compact objects を取る。**Corollary 5.8** の functoriality は Viterbo restriction と Zariski-open restriction。§6 は smooth-fan 条件を緩め stacky fans を扱う。
- arbitrary non-toric log CY3 components は直接の入力ではない。得た Weinstein 多様体が指定 $X\setminus H$ かどうかは別途証明する。

### Morimura–Sibilla–Zhou 2303.06955

- [arXiv:2303.06955v3](https://arxiv.org/abs/2303.06955v3), 2024-05-18, *Homological mirror symmetry for complete intersections in algebraic tori*。
- **Theorems A, B**：十分一般な Laurent hypersurfaces / complete intersections in $(\mathbb C^*)^n$ の wrapped Fukaya category と toric LG matrix factorizations。regular triangulations から pants / finite covers of products of pants に分割し、local restrictions と大域 descent を整合させる。
- 一般形は **$\mathbb Z/2$-graded / 2-periodic**。Definition 2.18 の MF は $\mathbb Z_2$-dg、Remark A.12 は整数次数版との folding 関係を明示する。一般の整数次数 HMS をこの定理だけから主張しない。
- very affine CI の貼合せは全次元で既知。toric boundary の全除去と、compact CY から単一 smooth ample divisor の除去は異なる問題。

### Koževnikov 2510.23418v2 — 2026 年の重要進展

- [arXiv:2510.23418v2](https://arxiv.org/abs/2510.23418v2), 2026-07-21, *Lagrangian skeleta of very affine complete intersections*。
- irreducible Batyrev–Borisov nef partition と二つの refined star triangulations を入力とする。**Theorem 1.1**：actual very affine CI の Liouville structure、FLTZ 型 skeleton、toric charts と inclusions の互換性。
- **Theorem 1.3**：$\mathbb Z$-graded $\mathbb C$-linear $\operatorname{Perf}\mathcal W(Z)^{op}\simeq\operatorname{Coh}(\check Z)$。$\check Z$ は dual toric stack 内の codimension-$r$ toric strata の union。
- **Theorem 1.4**：ambient toric HMS と derived closed pushforward を含む可換図式。しかし introduction / **Remark 9.17** は上側 functor の明確な Floer-theoretic description がないことを指摘している。これを実際の cup functor の同定と同一視しない。
- この結果は global skeleton の存在について MSZ 執筆時の限界を一部解消する。入力補空間は compactification の **全 toric boundary** の除去である。

### Lekili–Ueda 1806.04345

- [arXiv:1806.04345v5](https://arxiv.org/abs/1806.04345v5), 2022-03-18, *Homological mirror symmetry for Milnor fibers via moduli of $A_\infty$-structures*。
- **Theorem 1.7(i),(ii)** は全次元の Brieskorn–Pham 系列
  $\sum_{i=1}^{n}x_i^{n+1}=1$ および
  $x_1^2+\sum_{i=2}^{n}x_i^{2n}=1$ を扱い、compact / wrapped Fukaya と projective hypersurface quotient stack の Perf / Coh を同定する。
- $n=4$ は affine quintic threefold と affine double octic。したがってこの滑らかな ample divisor complement の抽象 HMS は既知。
- **§1.5** は Seidel/Sheridan 型 large complex structure limit との違いを説明する。そちらは追加 coordinate divisors を除く very affine limit を使い、mirror reducible toric central fiber も異なる。三者（smooth single divisor / toric boundary / NC mirror model）を混同しない。

### Sheridan–Smith 1709.08937

- [arXiv:1709.08937v2](https://arxiv.org/abs/1709.08937v2), 2020-10-30, *Homological mirror symmetry for generalized Greene–Plesser mirrors*。
- §1.6 の **Theorem C** は $\dim_{\mathbb C}X\le2$、embeddedness と MPCS のもとで HMS。**Theorem D** は MPCS と §2.5 の Fukaya-category properties を仮定して Conjecture A を導く。PDF pp.10–11で番号を確認した。no-bc条件があればbounding cochainsを外せる。
- **現在の評価は後続基礎論を含める。** Ganatra–Sheridan 2511.04498 と同論文の引用する PS23・She25 により、relative Fukaya 圏版に必要な基礎論は確立したと明記される。Ganatra–Sheridan Remark 1.18脚注2では、generalized Greene–Plesserへの適用に **MPCSとembeddedness** を要求する。古い条件付き定理文だけで現在の状況を記述せず、幾何学的仮定も落とさない。
- SS Remark 1.17のrelative-specialization と任意のclosed-manifold Lagrangiansを許すabsolute Fukaya category は区別する。後続論文から一般absolute比較が未証明だと断定する根拠も今回得ていない。

### Ganatra–Hanlon–Hicks–Pomerleano–Sheridan 2406.05272

- [arXiv:2406.05272v2](https://arxiv.org/abs/2406.05272v2), 2024-11-17, *Homological mirror symmetry for Batyrev mirror pairs*。
- **§1.5, Theorem B**：dimension $\ge3$、指定 characteristic、B-side fan smooth、A-side MPCS、connectedness condition のもと relative Fukaya への fully faithful functor。原文の quasi-equivalence の追加条件は SS §2.5 の foundational properties。
- その **relative Fukaya 圏の基礎条件は後続の Ganatra–Sheridan 2511.04498 が解消を明記する**。従って「Batyrev relative HMS は基礎論待ち」として残さない。これは幾何学的条件を取り除いたり、指定境界との相対関手を自動的に追加したりする結果ではない。
- very affine toric-boundary limit から deformation する手法であり、任意の smooth ample divisor complement に対する指定相対図式の定理ではない。
- 関連 [2312.01949v3](https://arxiv.org/abs/2312.01949v3), *Integrality of mirror maps and arithmetic homological mirror symmetry for Greene–Plesser mirrors*, 2024-06-05, は arithmetic/positive-characteristic 方向。主稿第6節では §§2–3 の被覆圏と積を使用。以下に示す標数零の計算に限って照合し、算術版HMSの全仮定は監査していない。

### Ganatra–Sheridan 2511.04498 と relative Fukaya の基礎論

- [arXiv:2511.04498v1](https://arxiv.org/html/2511.04498v1), 2025-11-06, *The cyclic open–closed map and variations of Hodge structures*。
- 前提は Perutz–Sheridan, *Constructing the relative Fukaya category*, [2203.15482v2](https://arxiv.org/abs/2203.15482v2), 2023-04-02 と、Sheridan, *Constructing the big relative Fukaya category, and its open–closed maps*, [2511.01656v1](https://arxiv.org/abs/2511.01656v1), 2025-11-03。前者はsmall relative category、後者はbig category、CO/OC・Cardy・generationを構成する。
- Introduction はこれらと本稿を合わせて SS21 §2.5、Batyrev HMS と arithmetic HMS の relative Fukaya 基礎条件が証明されたと明記する。旧条件付き結果の現在の確実性を評価する必須入力。
- **Theorems 1.13, 1.15, 1.16** は big negative cyclic open–closed map、pairing と connection との整合。**Theorem 1.17** は semi-positive relative setting、$\mathbb Z$-grading、connected $X$、homologically smooth subcategory の存在のもと、polarized VSHS の同型を与える。
- §1.5 はこの構造から genus-zero GW theory を回収する。compact relative Fukaya 圏の VSHS と、開補空間の wrapped 圏からその古典的な mixed Hodge structure を回収する問題は同じではない。
- GSのShe25参照番号と取得したShe25v1の番号にずれがある。She25を直接引用する場合は同稿自身のTheorems 1.12–1.15等と照合する。基礎論の全解析的証明を独立に再検証したわけではない。

### Pomerleano 2103.01200

- [arXiv:2103.01200v1](https://arxiv.org/abs/2103.01200v1), 2021-03-01, *Intrinsic mirror symmetry and categorical crepant resolutions*。
- 入力は **positive CY pair**：smooth projective $M$ と ample を支える SNC anticanonical $D$。**Theorems 1.1,1.2** は $SH^0$ の有限生成、$SH^*$ と wrapped Floer の有限性、associated graded Stanley–Reisner ring、標数零 theta basis。
- **Corollary 1.4**：homological section と smooth $\operatorname{Spec}SH^0$ から HMS。**Propositions 1.6,1.7**：標数零、maximal degeneration、全 strata connected、homological section のもと categorical crepant resolution。
- ordinary compact CY から非零 smooth ample divisor を除く対は anticanonical compactification ではない。現行 toy log CY3 への可能な入力と、元の $X\setminus H$ への直接適用を区別する。

### Bai–Haney 2609.21720v1

- [arXiv:2609.21720v1](https://arxiv.org/abs/2609.21720v1), 2026-09-18, *On intrinsic homological mirror symmetry for toric degenerations*。
- **Theorem 1.6**：strict CY の maximally unipotent degeneration、bad primes を除く係数体、fixed-point Floer ring の可換性 **Assumption C**、rational-homology-sphere tropical Lagrangian section **Assumption L** のもと、構成された mirror の Perf から Fukaya への fully faithful functor。$n\ge3$ では stabilizing divisor system に対する **relative Fukaya**。
- **Corollary 1.7**：generic mirror fiber smooth なら同値。**Theorem 1.15** は低エネルギー Stanley–Reisner limit。**Theorem 6.21, Assumption 7.1, Proposition 7.2, Lemma 7.4** は positive real gluing、strong semisimplicity、log smooth minimal resolution などから tropical section を作る BB / CY3 toric-degeneration クラスを扱う。
- **§1.4** は split-generation を満たす「正しい divisor system」を一般に識別する方法がない、と明示する。指定 $X\setminus H$ と NC boundary の相対幾何同定が自動的に得られるわけではない。

この結果は一般化の周辺状況を大きく変えるため Introduction で必ず比較すべきだが、本研究の全目標が直ちに包含されたとも、全く関係しないとも書けない。

### Abouzaid–Groman–Varolgunes 2609.35565v1

- [arXiv:2609.35565v1](https://arxiv.org/abs/2609.35565v1), 2026-09-28, *Fukaya category with supports*。
- **完成した基礎 preprint が存在する。** closed symplectic $M$ の compact $K$ ごとに $\operatorname{Fuk}_K$。objects は装飾された global Lagrangians で、tautological unobstructedness / classical transversality の範囲。Novikov **ring** 上の構成。
- **Theorem 1.2** は inclusion に反変な strict restriction functors、triple inclusion の strict compatibility。**Theorem 1.3** は morphisms の completed telescope 記述。**Theorem 1.4** は weakly involutive cover に関する Čech descent。
- これは一般相対 HMS の実装に有力な新基礎だが、arbitrary log CY3 / type III boundary の鏡同定をこの論文だけで証明していない。
- Gao–Varolgunes の formal scheme、projectivity、Gross–Siebert degeneration 同定、HMS までの構想は 2026 年講演紹介に現れる。本監査ではそれら全体を証明する別の完成 preprint を特定できなかった。AGV の基礎 preprint と講演上の計画を一括して「未公表」と書くのも不正確。

## 7. 一般構想の先行例と周辺の入力

**Sheel Ganatra, Structural Approaches to Fukaya Categories and Mirror Symmetry**, ICM2026, Vol.4, pp.312–332, DOI10.1137/25M1810143。一次資料：<https://epubs.siam.org/doi/full/10.1137/25M1810143>。

§4.1 は Auroux–Ganatra–Hanlon–Jeffs の進行中研究として、SNC divisor 成分の multi-potential から sectors with corners、sum-potential fiber の sectorial decomposition、全 strata に対応する HMS naturality を挙げる。sectorial orthogonality を得る難しさを明記。Reference[13] は in progress で、使用可能な一般定理ではない。§3.4 arclike gluing の Theorems 3.9/3.11 は in preparation、Conjecture 3.12 は予想。GPS wrapped descent と compact/arclike descent を混同しない。§4.2 は ample divisor complement から deformation で compact CY HMS に進む既存戦略を説明する。

### 関連する入力と、直接適用できない範囲

| 一次資料 | 確認した内容と今回の位置付け |
| --- | --- |
| Nohara–Ueda, *Homological mirror symmetry for the quintic 3-fold*, [arXiv:1103.4956](https://arxiv.org/abs/1103.4956) | compact quintic の先行 HMS。今回の調査では書誌・abstract の範囲で参照し、個々の仮定を本例へ転用しない。五次三次元多様体の HMS 自体を新しい目標としない。 |
| Gammage, *Mirror symmetry for Berglund–Hübsch Milnor fibers*, [arXiv:2010.15570v3](https://arxiv.org/abs/2010.15570v3) | Theorem 1.8 は Conjecture 4.21 を仮定する 2-periodic 結果。Fermat の Example 1.10 は無条件。整数次数化は Conjecture 1.13 / Appendix A を区別する。local SYZ 論文の stable polarization とこの条件を混同しない。 |
| Katzarkov–Pandit–Spaide, *Calabi–Yau Structures, Spherical Functors, and Shifted Symplectic Structures*, [arXiv:1701.07789v2](https://arxiv.org/abs/1701.07789v2) | Theorem 3.3 は relative CY structures の categorical gluing。抽象的 CY 構造の貼り合わせと、指定された実際の Weinstein sectors の存在は別である。 |
| Gao, *Fukaya A-infinity structure near infinity and the categorical formal completion*, [arXiv:2409.14966v1](https://arxiv.org/abs/2409.14966v1) | Theorem 1.4 は stop removal・bounded Reeb dynamics・smoothness 等の仮定のもと、negative wrapping の圏と categorical formal completion を比較する。Theorem 1.5 は制限関手の互換。formal neighborhood を含む相対問題に有用だが、任意の sector で無条件ではない。 |
| Varolgunes, *Homological Mirror Symmetry for Affine Log Calabi–Yau Surfaces*, [arXiv:2608.13779v1](https://arxiv.org/abs/2608.13779v1) | Theorem 1.10 の rational eigenray diagram と HMS、Theorem 1.12 の実際の affine surface のモデル同定。任意体上の整数次数 HMS を扱う。三次元 ambient の構成は含まないが、HK 境界の各 surface 部品の幾何同定に関連する。 |
| Nam-Hoon Lee, [arXiv:1708.02489](https://arxiv.org/abs/1708.02489) | quasi-Fano threefold の mirror pairs に関する数値的・Hodge 理論的研究。書誌・abstract の範囲で確認し、relative HMS 定理として使用しない。上記 Sukjoo Lee とは別著者である。 |

## 8. この調査後の具体的な研究課題

### 最初に目指す相対比較定理（未証明）

前述の $(V,D)$ と既知 open mirror $M$ に対し、次の三つを同時に構成する。

1. **境界の実現。** HK25 から得る $F_D$ を、指定した $M$ の infinity にある stop の Weinstein ribbon として実現する。候補 $W$ の regular fiber を用いるなら、その fiber の Liouville 構造と grading を $F_D$ と比較する。
2. **相対図式。** $\mathcal W(M,\mathfrak f_D)\simeq\operatorname{Coh}(V)$ と $\mathcal W(F_D)\simeq\operatorname{Coh}(D)$ を選び、cup と $i_*$、stop removal と $V\setminus D$ への restriction を同時に対応させる。
3. **全 strata の整合性。** 各境界 surface、double curve、triple point の inclusions を一つの homotopy-coherent diagram として比較する。法束、monodromy、grading の shift を保存する。

正則埋込み $i:Z\hookrightarrow V$ の余次元が $c$ なら

$$i^!=Li^*(-)\otimes\det N_{Z/V}[-c],\qquad
(Li^*)^L=i_*(-\otimes\det N_{Z/V})[-c].$$

したがって、単に「境界関手が対応する」と書くのでなく、採用する adjoint と grading を指定する。全境界の cup–$i_*$ の規約と、Hlavinka の個別 strata の shifted end functor はそのまま同じではない。

相対MHS・整数消滅格子・complete transport・compact convex Lefschetz模型・B側の切断類による一意性を基礎に、比較に使う現在の結果を次のように整理する。

| 現行の証明 | 既知の基盤と、完成していない比較 |
| --- | --- |
| 六線束を四対象＋二対象へ移すcone・Koszul模型とcross RHom | Orlov公式の具体化。新基底と実際の六thimbleの対応は未構成。 |
| 許容境界曲線blowupのsection・補正三角・全strataの互換 | OrlovとCartier/Koszulの導出。一般Weinstein surgery、stop、Floer sectionへの対応は未証明。 |
| 切断族の圏的KSの核と、滑らかなK3での18方向の比較 | Beauville・Todaの既知変形論との具体比較。derived moduli全体やfamily mirror mapの同値は未証明。 |
| 正weightを持つ84次元代数の二係数PBW分類 | normal formとstar productによる直接証明。HKRは一次方向の照合。Floerへの適用は下記三入力を仮定する。 |
| 二因子を保つ完全なtransportとtorus内の六thimble | 閉埋込みと凸再パラメータ化による本例の直接構成。標準toric primitiveとのexact比較は含まない。`thm:all-thimbles-in-torus` |
| 正実thimbleと既知open HMSの生成対象 | ASの正実Lagrangianを本例の $W$ のthimbleとして認識する。compact directed対象・全六対象の同定は含まない。`prop:positive-real-thimble` |
| 三巡回固定被覆と条件付きdirected rigidity | double-star pathsとbrane作用を構成し、四traceからPBW補正を消す。同じpathsのPBW比較は未証明。`thm:cyclic-directed-rigidity` |

次に証明すべきFloer入力は、**全て同じdouble-star paths**について、(i) toric模型の六対象と $A$ の順序・grading・character weightを保つ同定、(ii) 二つの追加因子との交叉を記録し、そのweightに従う平坦なrelative minimal Floer模型、(iii) $(q_a,q_b)=(1,1)$ への特殊化と指定compact coreの六thimbleとの比較、の三つである。三番目には因子適合模型から対称模型への同じpaths・brane・積を保つ移送を含める。**三入力はいずれも未証明だが、それらが得られれば $c_a=c_b=0$ は対称性から従い、別途二つのraw polygon countを求める必要はない。**

この条件付き消滅は `prop:fixed-cover-double-star`、`cor:cyclic-branes`、`cor:four-traces-from-sheets` と代数的な `cor:order-three-trace-criterion` を組み合わせたものである。四つの次数集中と次元をPBW比較から得ればtraceは決まり、追加の独立なtrace仮定は要らない。$C_3$ は $T$ を保たないため、作用は特殊化後の代数に用い、formal二変数族への作用は仮定しない。通常代数として非零補正が矢印の取り直しで消えないことも、$\dim J^3=38,40$ の二型として確認した（`prop:pbw-two-unmarked-types`）。導来同型の分類ではない。

directed代数を $A$ と比較した後には、quotient bimoduleと境界切断類 $s_1=euvyz-uy^2z-uyz^2$ を同定し、Seidel Lemma 2.12を全高次構造の比較に用いる。AS Lemma 3.9の成分別cup計算を重み付きgluingへ移すことが、その具体的な着手点となる。生成・stop・HK境界鏡・cup関手は別途必要であり、六臨界点、整数格子、固定被覆、一次HKR方向の一致だけから相対HMSを結論しない。上の具体結果の初出性は未確認である。

### 境界認識と延長判定で使う入力

- [CDRGG v4](https://arxiv.org/abs/1712.09126v4) Theorems 1.1, 1.4 と Remark 1.3 は有限型Weinsteinでのcocore生成、open–closed、局所系の扱いを与える。[Ganatra v1](https://arxiv.org/abs/1304.7312v1) Theorems 1.2–3, Corollary 12.1 の非退化条件と合わせると、全wrapped fiberの弱いsmooth CY双対を得る。[Brav–Dyckerhoff](https://arxiv.org/abs/1606.00619v1) Example 2.12 (2.13) はlocally perfectな対象に使える。停止付き全空間がCYという仮定は使わない。
- [Sylvan](https://arxiv.org/abs/1908.02317v1) Definition 1.1, Theorem 1.3, §4.1 はswappableでstop removalを満たすstopの球面関手を扱う。正のwrap-onceはcounitのconeの逆。monodromyはdual cotwistの $[-2]$。商には [GPS v4](https://arxiv.org/abs/1809.03427v4) Theorems 1.13, 1.20 と Example 1.23、負のpushoffでの右随伴には [GHHPS v2](https://arxiv.org/abs/2406.05272v2) Theorem A.3, Proposition A.29 がある。後者は同じ拡張定義関数のarclike対象に適用する。正確なstopとcompletionは本例で検証を要する。
- [Bondal–Orlov](https://arxiv.org/abs/alg-geom/9712029v1) Theorem 3.1 と GHHPS Lemma 4.8, Theorem 4.9 のsmooth Fanoにおけるdg自己同値の記述を、[相対模型第22節](sections/relative-cup-recognition.tex) ではcounitのconeに適用する。反標準類の数値決定と開鏡の巡回作用による軌道選択は本例での議論である。
- [Keller §4.6(b),(c)](https://webusers.imj-prg.fr/~bernhard.keller/publ/dih.pdf) のgraph bimodule判定にGorenstein双対を使う。特異中心のperfect圏がcoherent圏を生成するとは仮定しない。[Bondal–Van den Bergh](https://arxiv.org/abs/math/0204218) Theorems 2.1.2, 3.1.1 は準連接導来圏のcompact生成に使う。
- [Sheridan v2](https://arxiv.org/abs/1709.07874v2) Remark 1.26、(6–3)、Lemma 6.4、Corollary 6.5 と [Perutz–Sheridan v2](https://arxiv.org/abs/2203.15482v2) §9.4 を照合した。smooth divisorの巻数一と相対一次類について前者はsketch、後者はAssumption 5.2の証明を省略している。[主稿第3節](../papers/sections/compact-smoothing.tex) は一次比較を入力とする。一般fiberの生成は [Ganatra–Sheridan v1](https://arxiv.org/abs/2511.04498v1) Remark 1.1、Definition 1.2、Theorem 1.12 の連結・整数grading・small relative Novikov圏のsmooth full subcategoryの範囲である。

- [Lieblich, Moduli of complexes on a proper morphism, v2](https://arxiv.org/abs/math/0502198v2) §3 の平坦有限表示の設定、Theorem 3.1.1、Corollary 3.1.2 と Proposition 3.6.1 の証明を確認した。主稿命題3.12では完備Noether局所環上の射影平坦族に使う。後者の互換性は証明に即して上の次数の複体を下の次数に導来制限する向きに読む。自己 $\operatorname{Ext}^2$ 消滅が持ち上げの存在を与える。生成の各射と冪等元の障害は別に扱う。

### 五次・二重八次の一変数族

- [Lekili–Ueda v5](https://arxiv.org/abs/1806.04345v5) Theorem 1.7(i),(ii)、Theorem 4.1 と (4.11) 直前、Theorem 6.11、§8 を確認した。普遍族の生成対象、総自己射代数、中心の $(1,0)$ と消滅球面の比較を用いる。二重八次では §8 の方程式は平方完成後のものである。個々の球面と特定の剰余体の指標捻りを一対一対応させる記述は使わない。
- [Baranovsky–Pecharich v2](https://arxiv.org/abs/0907.3717v2) Theorem 3.1 はトーリックな相対積の上の対象から押し出した核を与える。論文IIの射影的crepant細分と反標準束の降下を使用。[Ben-Zvi–Francis–Nadler v5](https://arxiv.org/abs/0805.0157v5) Corollary 3.22、Theorem 4.7 によりperfect stackの準連接圏を相対tensorで基底変更し、Koszul解像によって導来積と通常の積の一致を確認する。特殊fiberの有界連接性は閉埋込みへの直像で調べる。
- [Perutz–Sheridan v2](https://arxiv.org/abs/2203.15482v2) Definition 1.1 の $n+1$ 枚の条件を、単一因子に対して定義のまま適用することはできない。主稿命題4.8は Lemma 3.4 の含有曲線の正値性を比例する面積類で置き換え、§§3–7 の証明を使用する。特に Definitions 5.4–5.5、Lemmas 5.9, 5.11–5.16、Definition 6.2、Proposition 7.1、Lemmas 7.22–7.32 の摂動・球面木・忘却写像を照合した。追加因子を保つ f-regular な一標点模型である。任意の予指定摂動での一致は主張しない。
- 同論文 §9.4 の注記が挙げる [Sheridan](https://arxiv.org/abs/1709.07874v2) Lemma 4.9 は nice または amb-nice の場合であり、Remark 4.10 に単一の滑らかな因子に必要な変更がある。円筒端を導入する (6–3) は別の比較である。[GHHPS v2](https://arxiv.org/abs/2406.05272v2) Proposition 6.11 の証明も Corollary 6.4 により他の因子との交叉を利用する。単一因子で同じ排除を仮定できない。主稿・論文I・IIIの非分岐結論の解析的入力をこの点に合わせた。既知のBatyrev対の定理の適用範囲を変更するものではない。

### 一標点と巻数一の比較

- [Ganatra–Pomerleano 1611.06849v3](https://arxiv.org/abs/1611.06849v3) Lemma 4.14 と (4.38)–(4.45) は因子側の面積評価と球面の境界項を扱う。Lemmas 4.24–4.25、Remark 4.26 で基本cycleに対して法線方向を忘れ、補正なしに定義できる。[1811.03609v2](https://arxiv.org/abs/1811.03609v2) §2.2、Lemmas 2.10, 2.15–2.18、Corollary 2.19、(3.39)–(3.49)、Theorem 4.30、Theorem 5.30の証明 (5.38) を使用する。主稿補題5.1では円板を接着したまま有限長で評価する。
- [Ganatra 1304.7312v1](https://arxiv.org/abs/1304.7312v1) §§3.2–3.3、Remark 4.1、Definitions 4.6–4.13、Lemma 4.4、§5.4、Appendix B.3 と Sheridan Appendix B.3, B.6 を照合した。式(4.8)のHamiltonianの引き戻しを採用し、解と境界条件はLiouville流の逆像を用いる。主稿命題5.5の有限個のcompact対象での二重化および式(3.43)の次数符号の移送は別に記述した。
- [Rabah 2607.03234v2](https://arxiv.org/abs/2607.03234v2) Theorem 1.2 は Definition 2.1 の正単調性を仮定する。今回の $c_1(X)=0$、正の面積類には適用できない。主稿第5節の目標は一次の非零性で、全変形の同型をこの文献から導いていない。

### 全座標因子の一次計算と一因子への移送

- [Sheridan–Smith 1709.08937v2](https://arxiv.org/abs/1709.08937v2) §1、Remark 2.2、Lemmas 3.2, 3.7、(3–40), (3–48)–(3–51) から被覆、grading、埋め込み、全座標因子での一次計算を照合した。[Sheridan 1709.07874v2](https://arxiv.org/abs/1709.07874v2) Definitions 3.20, 3.39 の面条件は正象限と絶対類の半直線で確認する。
- [Ganatra–Hanlon–Hicks–Pomerleano–Sheridan 2312.01949v3](https://arxiv.org/abs/2312.01949v3) §2.4 の全liftとshift、(2–1)、Lemma 3.4、Proposition 3.5、§3.4 の引き戻しを使用。主稿の符号は $y_p$ の記号を経由せず、SS (3–9) から $|r_i|=(2-2d_i,d_i e_i)$ とする。$\Xi$ の $z_0^h$ 成分を取ると一語だけが残る。鏡写像全体と主稿の $\psi$ の一致を引用していない。
- [Perutz–Sheridan 2203.15482v2](https://arxiv.org/abs/2203.15482v2) Definitions 5.4–5.5 の摂動は標点の切断への割当てに依存しない。主稿命題6.3は同じデータを異なる領域で正則に選ぶ。Lemma 3.10、§4.2、式(15), (23)、Definition 5.8 と Lemma 5.9 を照合した。追加切断に含まれる球面は実際の含有層で数え、円板へのjet条件は元のままとして負次元の補助空間の消滅を示す。これは本稿での議論。§7 は同じ領域での補助データ変更に使い、異なる領域の全構造写像を同定するためには使わない。
- 補題6.7・命題6.8で同論文の (17)、§5.3、Definitions 5.4–5.5 と脚注8、Lemmas 5.6, 5.9、(23)、Lemmas 5.12, 5.14–5.16 と Corollary 5.13 を使用。内部節点の複数の枝に対する同時延長は本文に補った。Lemma 5.16 の主張は固定したデータの解の閉包についてである。動かしたデータの極限には同補題の接触次数の議論を使い、成分ごとの次元を改めて評価する。非正則な参照データに同補題を直接適用していない。系6.9の可算な多項式系は本稿の議論。
- 主稿補題6.5と定理8.5では同論文 Definition 1.1 の同一相対類ごとの枚数条件を使う。$D$ と別に四枚の $mD$ 類を取れば、十次で重み一に基点があってもよい。Definitions 2.5–2.11、Theorem 2.12、Proposition 7.1 と §7.6 の二重化を確認した。$q$ 進随伴次数での準同値を確認してから、正付値の $c$-unital な解の圏へ進む。
- 同論文 Proposition 8.1 は基準複素構造を固定する。補題6.5は四切断を保つ局所同定の後、式(6)–(7)の座標、Lemma 3.2 の襟での面積評価を用いて二つの組を比較する。独立の絶対圏への比較は同論文 Conjecture 1.7 と区別する。
- [Ganatra 1304.7312](https://arxiv.org/abs/1304.7312) (2.2)–(2.3), Remark 2.1 と Sheridan (A–1) は右・左作用を合わせると同じ挿入符号を与える。入力の記載順を変えるだけでKoszul反転を追加しない。行列式線の交換は別に追跡する。

### 大域化の達成基準

局所定理の後に、実際の NC 中心 $Y_0=\bigcup V_i$ の全交叉に適合する sector cover を作る。double surface $S=V_i\cap V_j$ では triple strata の和を $C$ として

$$N_{S/V_i}\otimes N_{S/V_j}\otimes\mathcal O_S(C)\cong\mathcal O_S$$

という smoothing に必要な法束条件も確認する。この局所条件だけで大域 smoothing が存在するとはしない。GPS/GR の descent により圏を貼った後も、構成した Weinstein 多様体を指定 $X\setminus H$ と同定し、compact Fukaya と $\operatorname{Perf}(Y_0)$ の比較を別途証明する。

五次は既知の LU / Nohara–Ueda 等と比較する検証例として用いる。公表価値の候補は、**指定された非toric境界を保つ相対比較、非toricな部品への拡張、または既知の特殊族を越える補空間への適用**に置く。文献に同じ主張が存在しないとの確定はまだ行っていない。

### 射影的半安定中心の対数モノドロミー

Taro Fujisawa, [Polarizations on limiting mixed Hodge structures, arXiv:1305.4811v2](https://arxiv.org/abs/1305.4811v2) の Theorem 5.9 (5.9.1)–(5.9.6)、Theorem 5.21、Remark 5.22、Theorem 5.29、Corollary 8.12 を使用する。標準log点上のproperなlog deformationで各既約成分がKählerであり、偏極には射影性を使う。[主稿命題3.20](../papers/sections/compact-maximal-example.tex) の中心では交叉の $H^0$ の交代複体が双対複体の複体となる。$H^3$ 上の同文献の $W$ の添字 $-3$ は重み零に対応し、$N_K^3$ は添字 $3$ から $-3$ への同型である。形式族に解析的円板の存在を仮定しない。補題3.15の留数による単元性はこの比較から独立に証明した。相対対角の分解イデアルと有限長の生成判定を同文献の定理として引用していない。これらの初出性は未確認である。

### 独立の絶対圏での生成と有限球面系の比較

- M. Abouzaid, K. Fukaya, Y.-G. Oh, H. Ohta, K. Ono, [Quantum cohomology and split generation in Lagrangian Floer theory, arXiv:2606.12257v1](https://arxiv.org/abs/2606.12257v1)。Theorem 1.1、Remarks 9.24, 9.29、Proposition 12.9、Theorem 12.11 が横断的な有限族の絶対側の入力である。背景とbulkを零にし、CY3の次数付きspin球面を使う。Theorems 20.8, 23.2、Remark 23.6 のCardyとsmoothな部分圏での単射性、Theorems 1.7–1.8 の有限拡大における生成を用いる。p.12 の相対圏との比較は期待として記されている。
- 同文献Definitions 9.11–9.14 とPropositions 9.18, 9.20 で安定写像の類、境界分解、仮想摂動を確認した。Definition 9.43 の順序、Remarks 9.53–9.54 の初期段階の固定、Propositions 9.55, 12.10 と (12.27) の擬イソトピーを用いる際、主稿命題7.5ではもとの類に交点数を付ける。各仮想摂動の出力に正値性を課していない。相対側との向きの比較には同文献Theorem 9.26 と (9.28)–(9.33)、[FOOO, arXiv:0907.2122v1](https://arxiv.org/abs/0907.2122v1) Theorem 6.7, (6.13)、[Sheridan, arXiv:1709.07874v2](https://arxiv.org/abs/1709.07874v2) (B–32)–(B–52)、PS §5.2, (26)–(27) を区別する。
- K. Ono, [Sign Convention for $A_\infty$-Operations in Bott–Morse Case, SIGMA 21, 030 (2025)](https://arxiv.org/abs/2504.20489v1)。Proposition 3.1 の出力を分けた同型、(3.2)–(3.4)、Proposition 4.1 の証明 pp. 9–11 にある並進と境界符号を、AFOOO (21.1)–(21.3) と Sheridan (B–11), (B–32)–(B–38), (B–104) に照合した。横断点での直接の比較は本稿命題7.10の議論である。AFOOO §14.1 (14.1) のCF摂動の積分、Proposition 24.1 の生成と Theorem 1.14 の帰結も区別する。
- K. Fukaya, [Rationality and Galois symmetries in open-closed Gromov-Witten-Floer theories, arXiv:2612.16486v1](https://arxiv.org/abs/2612.16486v1) §5.4 の Conjecture 5.13 と Remark 5.14 は有理係数の関手とopen–closedの両立を含む。主稿第7節では複素係数の有限生成系に対する零次・一次の比較へ問題を絞り、この予想を引用して結論を得ていない。
- A. Perrier, [arXiv:1808.01849v1](https://arxiv.org/abs/1808.01849v1) Corollary 1、Propositions 9, 23–26、Remark 4 は実次元6の横断的かつ三重点なしの有限族で参照する。相異なる境界条件と繰り返しを含む条件を区別する。変分の台の制限は追加の議論であり主稿補題7.7で部分的に重なる像を扱う。補題7.8では同文献 Theorem 3、Propositions 3, 4, 6, 11(i)、Corollary 3 を使う。分解片は一般の有境界面としてよい。動く標点を領域座標で固定して境界評価に内部評価を加える。PS (17) の薄い部分の自由度を使い、長い帯のある領域だけに自己対由来の項を局所化する。命題7.14の一因子での近似は通常のPSの正則データで行い、追加因子を保つのは参照データである。定理7.15の一次規格化に対応する結論を原典から直接引用してはいない。
- [Seidel, arXiv:math/0310414v4](https://arxiv.org/abs/math/0310414v4) §8c、Propositions 9.4–9.5 のprojectiveな議論はCY曲面、[Mak–Wu, arXiv:1509.08028v2](https://arxiv.org/abs/1509.08028v2) Theorem 1.3 はexactnessまたはmonotonicityの条件下である。閉じたCY3の絶対圏における関手の三角をこれらの直接の帰結とはしていない。

小野 Proposition 3.1(2)–(3) と Proposition 4.1 の証明冒頭の交換 $\mathrm{Sw}$ は入力順を与える。逆順に書かれた Anchored (6.13) は閉じた円板の向きの確認に限る。Sheridan (B–46)–(B–48) の貼り合わせと Remark B.7 の共通符号を照合し、主稿補題7.9と命題7.10では交点の基底を合わせた後の一致を用いる。AFOOO §14.1 (14.1) 直後の安定化の向きに従い、絶対側の正則孤立点の局所次数を読む。

AFOOO Remark 9.22 と (18.5) 直後では、内部標点忘却に対するCF摂動の互換性を仮定できない。主稿第7節で内部標点を外す操作は相対側の幾何的な極限写像で行う。絶対側の孤立点では Remark 14.2 の分割の独立性、標準模型では Definition 12.1(10) を用いる。(9.42) は §6.1 に合わせて非負実数内のモノイドで正元への分解を取る。零の加数を許すと最長分解長が無限になる。Perutz–Sheridan Definition 5.5 脚注8の各fiberでの延長に加えて、内部節点近傍での一様性を主稿で指定する。同じ切断での標点の衝突は Lemma 5.16 の局所交点数の議論と照合した。

小野 p.4 の $Z^-$ の端は座標で正半stripであり、AFOOO (9.18) へ $I(s,t)=(-s,1-t)$ で移す。(9.30) の左端は直前の逆capの引き戻しにより $\lambda_{p^\circ}(1-t)=\lambda_p(t)$ と読む。主稿の基底変更は演算の比較に使う。巡回内積の同一視までは含めない。

### 有限群商の平滑化と消滅球面

- [Futaki–Ueda, 0912.0316v2](https://arxiv.org/abs/0912.0316v2) Theorem 1.1 と §3 のdistinguished basisを使う。各因子は隣接矢の次数が一で長さ二の積が零となる有向代数。主稿命題8.4でshiftした外積単純加群を通じて道代数への導来Morita比較を行う。
- [Lekili–Ueda, 2406.15915v2](https://arxiv.org/abs/2406.15915v2) Conjecture 3.2、Theorem 4.1（[刊行版](https://doi.org/10.5802/crmath.791) Theorem 6）、Proposition 4.4 および [1806.04345](https://arxiv.org/abs/1806.04345) §§1.4, 4、(6.14)–(6.19)、Theorem 6.11 と §8 を使用。追加重みは一。六次・十次を旧論文Theorem 1.7の直接の例とはしていない。新論文の定理文は全ての非Calabi–Yau型Brieskorn–Phamを含む一方、arXiv版Proposition 4.3直前には指数が二より大きいという制限がある。命題8.4の最初の経路では定理文を外部入力とし、命題8.6では十次についてこの引用を置き換えた。
- 命題8.6で [Lekili–Ueda, 1806.04345](https://arxiv.org/abs/1806.04345) Theorem 1.6、(2.17)、(3.12)–(3.13)、Definition 3.3、Theorem 4.1、Corollary 6.4 を使用。tilting対象にはFutaki–Ueda Theorem 1.2 の最大次数群の例外列を使う。十次のwrapped側で [Yin Li, 2104.10050v5](https://arxiv.org/abs/2104.10050v5) §2.1 (16)–(24) のハンドル表示を使う。条件は全指数が一より大きく、逆数和が一と異なること。二乗の変数を最後にしてFutaki–Ueda §§2–3 の二枝のmatching pathと比較し、Lekili–Ueda Theorem 6.11の(6.50)をこの基底で使った。
- [Baranovsky–Pecharich, 0907.3717](https://arxiv.org/abs/0907.3717) Theorem 3.1 を固定点を除いた共通のトーリック粗空間上で使用。補題8.3では非分岐の中心に同じ細分を要求しない。補題8.2の障害と代数化にはLieblichの定理を被覆スキームで使い、商での線型化は別に示す。

### 絶対圏の有限族の変更と同時実現

[Abouzaid–Fukaya–Oh–Ohta–Ono, arXiv:2606.12257v1](https://arxiv.org/abs/2606.12257v1) の Condition 9.1、Remark 9.29、Theorem 9.9 と Remark 9.57、Proposition 12.9、Theorem 12.11 を有限族とその補助データの独立性に使う。(6.20)、(6.28)–(6.29)、(6.39)、Proposition 6.11、Lemma 6.21、Remark 6.22 を解の輸送に用いる。Definition 6.7(3) で全ての $c_{k,0}=0$ とすれば (6.20) により零面積の積は一定となるが、Example 9.35 の $m_{2,0}$ の形式は摂動に依存する。主稿第7節では $c_{0,0}=c_{1,0}=0$ だけを使う帰納にした。Definition 7.16 と Remark 11.8 のゲージを考慮し、球面では正付値のゲージで選んだ代表に戻す。一般の台では全解の本質像を比較する。各台での個別解の経路独立性を引用していない。[Fukaya, arXiv:1706.02131v6](https://arxiv.org/abs/1706.02131v6) §18.1(A)、Remark 3.51 も参照。各有限集合での離散性と、無限集合に一つの離散モノイドを課すことは区別する。

Remark 1.2(1)(2)、(9.25)、(9.32)、(9.36)、(11.1)、Condition 12.2 と §12.3 の適用では、自己交点の生成元と同一台上の異なる接続を含める。対角標点が動く場合、個別の弧での平行移動を標点を忘れた類のスカラーに引き出せない。主稿第9節では平坦枠での縮約と、複素接続のHermite随伴に共役双対接続を使う点を明記した。§9.5 の面積モノイドは許容有限族ごとの相対格子を使って構成した。定理9.16の小球外に生成系を選ぶ比較は本文で証明し、別の全対象版への同値を同文献から引用していない。

同じ AFOOO の (5.14)、(5.25)、(24.5) では両端の懸垂に注意する。Theorem 20.8 と Remark 20.9(1)、Theorem 23.2 と Remark 23.6 に加えて、Assumption 20.1 を満たす横断対でも単位を検出する別証を主稿第7節に記した。(23.9)–(23.23)、Lemma 23.9 の証明中の (23.40)、Lemma 25.9 を使う。横断的な同型コピーがあるときの両方向の評価と、perfectな対角に対する tensor と導来 Hom の交換を先に示す。この別証では単位の像への所属を仮定していない。先に任意の有限拡大を取り、それ全体に横断的なコピー側で単位を得て、(23.40)、(24.4)–(24.5) で拡大の各対象を分裂させる。従って四例の生成では Remark 20.9(1) の非横断対への拡張を使わずに済む。

[Lurie, Higher Topos Theory, arXiv:math/0608040v4](https://arxiv.org/abs/math/0608040v4) Theorem 4.1.3.1 と Proposition 4.1.1.8 を、主稿補題9.7と定理9.8の余終性の判定と余極限の計算に使う。比較の同型類から基本亜群を経て台ごとの像を定め、固定したdg模型で包含の図式を作った後に適用する。任意の比較の高次の整合性をこの文献から得るわけではない。

### 曲率付きの比較と同じ台の全解

[主稿補題10.10–系10.15](../papers/sections/compact-supports.tex) では [AFOOO, arXiv:2606.12257v1](https://arxiv.org/abs/2606.12257v1) の Theorems 9.3, 9.6, 9.9(3)–(6)、Definitions 7.14, 9.5、Lemmas 11.1, 11.3–11.4 と (11.1) により、単位を補う前の de Rham 演算と、解を入れた後の単位を補った模型を区別する。整数次数で potential が零なので解に $f$ の補正は不要で、包含の商に残るのは自己射の可縮対である。Definition 12.1(10)、(12.8)、(12.11)、Lemma 12.3、Remark 12.5、Proposition 12.6、Corollary 12.7、Remark 12.15 による標準模型との比較は、解の挿入後の同じ模型を介する。主稿で使う曲率付きの分解と同文献の巡回構造のための転送の一致は仮定しない。

[Perutz–Sheridan, arXiv:2203.15482v2](https://arxiv.org/abs/2203.15482v2) §1.4、Definitions 2.5–2.11、Theorem 2.12、Lemma 2.19 では、各解に合わせて正の付値の刻みを取る。brane の範囲は Definition 5.3、補助系や凸領域の変更には Proposition 7.1 と Lemma 8.3 の比較を使う。主稿定理10.14は四例で付値を保つ体自己同型を許し、埋め込み型で定数接続が自明な台について、正付値解の本質像を保つ。同文献 Conjecture 1.7 全体を証明したという主張は含まない。

### 相対円板の交点数と有限精度の比較

[主稿第11節](../papers/sections/compact-periods.tex) は [Perutz–Sheridan, arXiv:2203.15482v2](https://arxiv.org/abs/2203.15482v2) Definitions 5.4–5.5、Lemmas 5.14–5.16、(26)–(27) と [AFOOO, arXiv:2606.12257v1](https://arxiv.org/abs/2606.12257v1) §§9–12 の比較に、主稿第6・7節の固定弦と横断的な有限族の議論を使う。相対円板に課した交点数の制約で同一ラベルの帯と標点の合流を排除する部分、有限局所環上の順序付きコピーの復元、指標による変数の制約は主稿で論証する。定理11.4は中心の包含を保つHMSと定理3.18の鎖を仮定し、系11.5では巻数一の比較に依存する別の十分条件を示す。

定理11.8の実球面とグラフ、命題11.9の二種類の交点数を使った積の先頭の決定には、高次切断での中心のHMSを使わない。定理11.11は超平面に対する定理9.10の入力と高次切断での中心のHMSを区別する。一般鏡での右随伴の議論の後、[Ganatra–Sheridan, arXiv:2511.04498v1](https://arxiv.org/abs/2511.04498v1) Theorem 1.12 を、非零かつsmoothな、実際に解を入れた小相対部分圏に適用する。高次切断の中心の同値は既知結果として引用していない。初出性は未確認。

### 高次切断での相対圏の比較と細分した中心の計算

- [Perutz–Sheridan, arXiv:2203.15482v2](https://arxiv.org/abs/2203.15482v2) Definition 1.1、Lemma 3.2、Definitions 5.4–5.5、§5.3、Proposition 7.1 と Lemma 8.3 の証明を主稿補題12.3で使う。二つの完備化の同型は要求しない。共通の対象上の数え上げを比較し、交点数の写像が単射であることから無標点の帯を内側に閉じ込める。
- [Sheridan, arXiv:2511.01656v1](https://arxiv.org/abs/2511.01656v1) §§1.2–1.3、4.2、4.7、5.2 の整数次数、bulk変数を零とした小相対圏、単純球面木と強い正則性を区別する。[Ganatra–Sheridan, arXiv:2511.04498v1](https://arxiv.org/abs/2511.04498v1) Remark 1.1、Definition 1.2 と Theorem 1.12 は、一般点の非零なsmooth部分からの生成に使用する。高次切断の中心での生成は従わない。
- [Deligne, Théorie de Hodge III](https://www.numdam.org/item/PMIHES_1974__44__5_0/) §§8.1–8.2、とくに (8.1.9)、Proposition 8.1.20 と [Kerr–Laza, arXiv:1901.01896v4](https://arxiv.org/abs/1901.01896v4) Theorem 5.3、(5.11)、Proposition 5.5(i) を固有な中心の重みと特殊化の核に用いる。[Antieau–Bhatt–Mathew, arXiv:1909.11437v2](https://arxiv.org/abs/1909.11437v2) §3(a) のHKR濾過について、主稿第13節では標数零の単体的多項式解像で分裂を記した。一次類の作用と全環の比較は同節の対角の二拡大、グラフ上のSerre双対性、分岐と再細分による。既存のHMSを高次切断に仮定していない。これらの計算の初出性は未確定である。

### 球面列と中間ホモロジーの格子

[主稿第14節](../papers/sections/compact-chain-formality.tex) では、第3節の導来traceの分解と第9節のFrobenius双対の鎖上の符号を使う。双対加群の両端による解像、列の形式性、異なる順序の共通細分の比較は本文中に証明を記した。[混合射の比較](../papers/sections/compact-chain-mixed.tex) は第12節の多変数交点数模型を使う。異なる列の同時実現はこの議論から従わない。

[Deligne, La conjecture de Weil. I](https://www.numdam.org/item/PMIHES_1974__43__273_0/), Publ. Math. IHÉS 43 (1974), 273–307, (4.1), (5.1)–(5.4) の複素数上のPicard–Lefschetz公式と消滅類の符号を除く共役性を [定理14.14](../papers/sections/compact-sphere-span.tex) に使う。消滅類が原始格子を整数で張ることは、軸のblow-upと局所相対群から別途確認する。旧超平面のBrieskorn–Pham消滅球面には前記のFutaki–UedaとLekili–Uedaを使う。新しい整数格子の初出性は未確認である。

### 旧部分への貼り合わせと有限次数の根

- [Ganatra, arXiv:1912.13510v2](https://arxiv.org/abs/1912.13510v2) Theorem 2、§3.3.2 (3)、Remarks 34, 43、§5.6.2、§6 Lemma 15 を確認した。Liouville多様体内のcompact exact braneの圏にはproper Calabi–Yau構造があり、通常のHochschild鎖への制限が非退化となる。主稿の [定理14.19](../papers/sections/compact-endpoint-trace.tex) では和集合の球面が全て命題11.3の円板条件を満たすので、中心の比較後にこの結果を使う。必要なのはこの一つの中心のtraceを二つの充満部分に制限できることだけで、形式変形の巡回性は仮定しない。両端の自己同型の余鎖とshuffle鎖の検出は本文で証明した。
- [Scherotzke–Sibilla–Talpo, arXiv:1612.08961v3](https://arxiv.org/abs/1612.08961v3) Proposition 4.12 は局所で任意の単模三角形分割について導来McKay対応を記す。Propositions 5.5, 6.12 では指定された整合的な細分列での大域化とfiberへの制限を扱う。Theorems 3.8, 6.6 は極限での比較である。[定理15.1](../papers/sections/compact-root-tilting.tex) は五次鏡で固定された各次数の細分と、積を自明化した根の商を比較する。根線束の像の指定、合成と旧部分の同定、全ての非被約な $s^n=0$ 上の比較を直接証明した。同文献のFourier–Mukai核と本稿の関手の一致は主張しない。

[定理15.8](../papers/sections/compact-root-windows.tex) は中心に旧球面族を含む全忠実な像があるとき、主稿の曲率付き比較、超平面での入力および定理12.4を使う。一般の最大退化からこの像を与える先行定理を確認したという主張は含まない。十列の共通二切断による構成とその適用限界、指標の被覆数、基底変更の位数の判定についても初出性は未確定。

### 前向きの圏の商と球面の移送

- [V. Drinfeld, DG quotients of DG categories, arXiv:math/0210114v7](https://arxiv.org/abs/math/0210114v7), Main Theorem 1.6.2。三角包絡でのVerdier商と準関手についての普遍性を [補題16.5](../papers/sections/compact-root-ladder.tex) で使う。底が体でないので導来テンソル積による記述を使う。冪のKoszul複体を使って商の射を計算する部分は本文で証明する。
- [P. Seidel, Graded Lagrangian submanifolds](https://www.numdam.org/item/BSMF_2000__128_1_103_0/), Bull. Soc. Math. France 128 (2000), 103–149, §2.d (i), (ii), (vi), pp.115–116。gradingの変更、Maslov指数と向きの関係を [定理17.1](../papers/sections/compact-tube-form.tex) に使う。絶対符号を要しないよう、横断平面対上での比が共通であることだけを使う。
- [P. Deligne, La conjecture de Weil. I](https://www.numdam.org/item/PMIHES_1974__43__273_0/) (4.1), (5.1)–(5.5)。超平面で原始部分の非退化性を確認して既約性を使う。[定理17.7](../papers/sections/compact-double-transport.tex) では曲線のpencilでの共役性と、二重被覆の三次元節点のPicard–Lefschetz公式を区別して用いる。直交補の次元と十枝への同時の制約は本文で計算する。

### 局所的にperfectな対象と完全交叉被覆

- [Lekili–Ueda, v5](https://arxiv.org/abs/1806.04345v5) Proposition 6.5 と (6.27)–(6.44) の塔、Lemma 6.6 の周期的な弦の次数を参照した。同論文の斉次超曲面の球面捻りの積の公式を五次の高次切断に直接適用することはできない。[補題18.1](../papers/sections/compact-proper-generation.tex) では有限個の生成元ごとに正次数の射を取って左加群を復元する。Keller の制限判定と、上記のGanatra、Brav–Dyckerhoffの双対性を併用する。
- [Seidel, Graded Lagrangian submanifolds](https://arxiv.org/abs/math/9903049v2) Lemmas 4.15–4.16、[A long exact sequence for symplectic Floer cohomology](https://arxiv.org/abs/math/0105186v2) (1.2), Proposition 1.15、[Homological mirror symmetry for the quartic surface](https://arxiv.org/abs/math/0310414v4) (6.34), Proposition 9.1 を確認した。最後の命題の証明末尾で *Fukaya categories and Picard–Lefschetz theory* (2008), Corollary 17.17 との同値が明記される。書籍の番号はこの相互参照による。閉じたexact球面への三角を使用し、非コンパクトなcocoreへの拡張を文献から仮定しない。
- [Ganatra–Pardon–Shende, v4](https://arxiv.org/abs/1809.03427v4) Theorem 1.10、(7.7)–(7.9)、§§9.1–9.2、Corollary 9.2、(11.4)–(11.5)、Proposition 11.2 を [命題18.7](../papers/sections/compact-proper-cover.tex) に使用。新しいhandleの外側の商と、安定化後にstopと一回交わる弧を用いて、coneの固有性と両端の次数を別々に調べる。
- [Abouzaid, v3](https://arxiv.org/abs/1005.0358v3) §6.1 の被覆での弦と積の記述を参照した。今回の標数零の比較では、引き戻したSpin構造と線型化の同定を使う。被覆からの一般のpushforward関手は主張しない。

### 高さ零で旧端点を保つ窓

[定理31.10](../papers/sections/compact-window-sphere.tex) は第27節で用いた窓の移動と球面捻りのうち、内部四点の有限群の指標で全空間上の作用まで分解できる部分を用いる。補題31.9では自明指標を固定点へ移す語に、自明線束も同時に保つ性質を持たせた。一般の壁で特異圏上の作用が一致しても、有界連接圏上の一致は従わない。[命題31.11](../papers/sections/compact-window-pair.tex) の入力は第22節の周期射の二つの完全列と定理22.10の完成円板である。追加の外部定理や初出性の主張はない。

### 三切断の族による判定と解消の選択

[主稿第31節](../papers/sections/compact-chow-section.tex) の可除性には、三切断の共通零点があるという曲面のChow形式の多重次数だけを使った。[補題31.1](../papers/sections/compact-chow-open.tex) は最初の二切断を一般にして第三の切断に対する超平面の個数と重複度を求め、有限零点条件の余次元と合わせて証明する。Chow形式の一般定理やUlrich束の存在定理を仮定していない。Koszul複体を旧部分に移す入力は第28節の系28.1の証明による。

[次数表](../papers/sections/compact-chow-table.tex) は [第27節で選んだ扇](../papers/sections/compact-star-fan.tex) に対する値である。第27節より前の [三つの旧端点の例](../papers/sections/compact-endpoint-obstruction.tex) では、成分の交叉数に別の扇を用いた。Riemann–Rochによる式は共通に使え、交叉表の値は個別に求め直す必要がある。今回の追加分の初出性の確認や、既存の解析的比較の外部検証は行っていない。

### 交代形式の消滅格子と二乗の像

[主稿第30節](../papers/sections/compact-shear-group.tex) では二次切断上の鏡映と三次元の二重被覆上の交代形式を区別する。[W. A. M. Janssen, *Skew-symmetric vanishing lattices and their monodromy groups*](https://gdz.sub.uni-goettingen.de/id/PPN235181684_0266), Math. Ann. 266 (1983), 115–133 の §1 と p.118, Theorem (2.9) を確認した。根基を許す消滅格子で、消滅類 $x$ に対し交叉の値が $\mathbb Z$ を生成し法二で $x$ に等しい元も消滅類になることを用いる。特に $x\pm2r$ を根基の任意の整数元 $r$ で使える。交代形式の引数の順序を入れ替えると変換は逆元になる。[W. Ebeling](https://arxiv.org/abs/1905.12435v1) §7, pp.31–34 の Theorem 31(i) を非退化な商で用い、Theorem 33(ii) は境界の平方 $-2$ の元を選ぶ箇所で用いた。

[D. Witte Morris, *Introduction to Arithmetic Groups*](https://arxiv.org/abs/math/0106063v6) の Theorem 5.1.11 (p.88) と Theorem 17.1.1 (p.347) を確認した。実階数16の実シンプレクティック群で整数点から格子を取り、横断小円の二乗で生成される正規部分群が無限であることから有限指数性を得る。根基方向に残る整数変換と、旧作用が一致する二つの変換の共通冪を比べる議論は主稿に記した。Borel–Harish-Chandra と Margulis の原論文は今回照合していない。これらの引用からFloer積の同定や新規性は主張しない。

### 二次切断の消滅格子と高さの実現

[第29節の格子](../papers/sections/compact-deck-lattice.tex) では [A. V. Sutherland, MIT 18.782, Lecture 11 (Fall 2013)](https://math.mit.edu/classes/18.782/2013fa/LectureNotes11.pdf) の定理11.12で有理二次形式のHasse–Minkowskiの定理の記述を確認した。五変数での各素点の等方性と整数格子での双曲平面の分離は本文で示す。[分岐曲線の移送](../papers/sections/compact-deck-vanishing.tex) では [Deligne, La conjecture de Weil I](https://www.numdam.org/item/PMIHES_1974__43__273_0/) の (4.1), (5.1), (5.4) の証明の横断小円の議論を確認した。アフィンの族の全空間から整数生成を得る部分は別途証明する。

[W. Ebeling, Distinguished bases and monodromy of complex hypersurface singularities](https://arxiv.org/abs/1905.12435v1) の著者自身による解説で、定理8、例11、§4（18–20頁）、定理17、系20、§6（28–29頁）、§7（31–34頁）の消滅格子と実スピノルノルムの規約、定理33・34を確認した。1984年の論文そのものは未照合。[局所模型](../papers/sections/compact-deck-local.tex) は $x^5+y^5+v^2$ の局所格子である。定理34(ii)で $2U\perp(-A_2)$ 内の全ての根が局所消滅類になることを先に確認する。[定理29.5](../papers/sections/compact-deck-group.tex) では、この根の条件と整数生成・単一軌道をそろえて大域格子に定理33を適用する。二次式だけで得る変形を半普遍と仮定しない。この文献照合には結果の新規性の判定を含めない。

### 二次切断での外側の三項複体と高さの移送

[第28節](../papers/sections/compact-outer-section.tex) の二つの商のうち、外側で加えたcocoreを殺す商には第19節で確認した [Ganatra–Pardon–Shende, v4](https://arxiv.org/abs/1809.03427v4) §11.1, Proposition 11.2 を使う。旧perfect部分を殺す商から外側の加群への全忠実性は [補題28.3](../papers/sections/compact-outer-restriction.tex) で両側bar、固有対象との双対性、巻数一の作用から導く。後者の商の射を有限個の交点を使って判定する [定理28.5・28.7](../papers/sections/compact-outer-test.tex) には、さらに第20・22節の一列の比較を用いる。

[定理28.9](../papers/sections/compact-outer-height.tex) で使う $D\to H_*$ の二次元の類は、[定理28.10](../papers/sections/compact-outer-monodromy.tex) の $\bar X\to X$ の三次元の類と異なる。後者の共役と交叉公式には第17節で確認した [Deligne, La conjecture de Weil. I](https://www.numdam.org/item/PMIHES_1974__43__273_0/) (4.1), (5.1)–(5.4) と第17節の節点の局所計算を用いる。外側の交叉形式には根基があるので、この空間に非退化な場合の既約性を適用せず、横断小円の作用の整数冪から軌道の閉包を直接求めた。旧側の作用から消滅を満たす持ち上げを特定する結果はここには含まれない。

### 五次の星状細分で窓を動かす作用

[第27節](../papers/sections/compact-star-section.tex) も下記の Ballard–Favero–Katzarkov の釣り合った壁の状況を扱う。必要なのは窓を一つ動かしたときの自己同値と、特殊fiberの特異圏に誘導する作用である。[定理27.1](../papers/sections/compact-star-window.tex) ではこのトーリックな場合に、窓の制限、随伴の単位の三角、評価のconeを計算する。[補題27.2](../papers/sections/compact-star-factor.tex) では固定部分が平坦な場合、例外列が特殊fiberの特異圏を分裂生成することから、残りの射影が特異圏で零になることを導く。全空間での充満例外列をこの場合の仮定にしていない。さらに[補題27.6–27.7](../papers/sections/compact-star-points.tex) と[補題27.8–定理27.12](../papers/sections/compact-star-transport.tex) ではどの点と曲線の層を元の剰余体から得られるかを追う。一般の窓同値からこの軌道の同定や二次切断での混合射の消滅までは従わない。

### 五次の点の反射が生成する整数作用

[第26節](../papers/sections/compact-point-reflections.tex)の等方ベクトルに沿う変換と二つの双曲平面での簡約は、古典的なEichlerの判定法に属する。この格子で必要な範囲を整数行列の操作から証明した。全直交群の生成や特異圏の自己同値群の記述は用いない。本稿で特定するのは、幾何的に得た125個の点の反射がこの簡約に必要な変換を生成することと、[線束による作用](../papers/sections/compact-point-heights.tex)がその部分群に入ることである。整数上の結果から二周期圏の関手の同定は導けない。

### 五次の消滅円板の像と移送

[商の固定点と例外因子](../papers/sections/compact-point-component.tex)に関係する一般論は Ballard–Favero–Katzarkov, *Variation of geometric invariant theory quotients and derived categories* [arXiv:1203.6643v4](https://arxiv.org/abs/1203.6643v4) Proposition 5.1.4 と Theorem 5.2.1(b) である。壁の両側の重みの和が釣り合う場合の同値だけでは、指定した剰余体の像は決まらない。補題25.1では使う指標の区間を指定し、Koszul複体の最後の微分を変更して像を計算する。共通の台をもつ二つの扇の間で高さを動かす議論と、基底上での線型性も証明に含めた。

[回転の作用](../papers/sections/compact-rotation-action.tex)では Seidel [arXiv:math/0310414v4](https://arxiv.org/abs/math/0310414v4) §9d の (9.7) と Theorem 9.8、Futaki–Ueda [arXiv:0912.0316v2](https://arxiv.org/abs/0912.0316v2) Theorem 2.1、Lekili–Ueda [arXiv:2406.15915v2](https://arxiv.org/abs/2406.15915v2) Proposition 4.3 の証明末尾と (4.36) を参照した。隣り合う端点を結ぶ道と一つの端点を共有する道を区別する。五本目を錐で表す際に必要な次数を追うことで、一つの旧比較で全ての回転の像を求める。これに対し、[一列の指定](../papers/sections/compact-marked-chain.tex)には列に応じた比較の選択を許している。

### 五次の高次切断での消滅円板と生成

[主稿第23節](../papers/sections/compact-lift-generation.tex)で使う生成定理は Chantraine–Dimitroglou Rizell–Ghiggini–Golovko [arXiv:1712.09126v4](https://arxiv.org/abs/1712.09126v4) Definition 2.4、§2.2、Theorem 1.1 と Remark 1.3 による。完成の同定を変えた際の円筒状のexact同位には Ganatra–Pardon–Shende [arXiv:1809.03427v4](https://arxiv.org/abs/1809.03427v4) Remark 2.30 を用いた。本例では、個別に完成した消滅円板が同じWeinstein構造の臨界cocoreに移ることが必要となる。[共通の原始形式の構成](../papers/sections/compact-lift-lefschetz.tex)では、因子の近くでの切断と擬勾配条件、指数三の臨界点の尽くし方、完成を同定する道のホモトピーを扱う。円板の次数の規約は Seidel, *Graded Lagrangian submanifolds*, §2.d(ii),(v) による。

[一つの旧消滅円板の像](../papers/sections/compact-thimble-skyscraper.tex)では Futaki–Ueda [arXiv:0912.0316v2](https://arxiv.org/abs/0912.0316v2) Theorems 1.1, 1.2, 2.1 と §§2–4 の基底、Lekili–Ueda [arXiv:1806.04345v5](https://arxiv.org/abs/1806.04345v5) §4 の (4.3)–(4.10) および [arXiv:2406.15915v2](https://arxiv.org/abs/2406.15915v2) (4.36) 直後の消滅路を用いる。四つの因子の端に対応する単純右加群を両側で計算し、同値の選択を含めて固定点の自明指標の剰余体を得る。第25節ではこの比較を固定し、回転による像と、一列ごとに解消の同値を選んだときの根の加群を同定した。

[主稿第24節](../papers/sections/compact-root-grothendieck.tex)では Abramovich–Karu–Matsuki–Włodarczyk [arXiv:math/9904135v4](https://arxiv.org/abs/math/9904135v4) Theorem 0.1.1 の弱分解を用いる。滑らかな射影的有理三次元多様体の偶数次コホモロジーの代数性に用いる範囲と、整数の連接層の群の計算を区別した。弱分解からChow群とコホモロジーの同型は仮定しない。

### 旧領域への制限、二周期性と固定部分

[主稿第19節](../papers/sections/compact-meridian.tex) の制限には Ganatra–Pardon–Shende [arXiv:1809.03427v4](https://arxiv.org/abs/1809.03427v4) §11.1 の (11.4)–(11.6)、Proposition 11.2 を用いる。内側と差の両方にWeinstein性が必要で、商はtwisted complexesで述べられる。内側の全ての直和因子を得る点は [補題19.6](../papers/sections/compact-meridian-basis.tex) で別に証明した。Li [arXiv:2104.10050v5](https://arxiv.org/abs/2104.10050v5) §2.1 (16)–(23) と図1直後のmatching球面とcocore、Lekili–Ueda の (6.50) と第8節を使う。整数生成元数の上界は最大退化の有限群商を層別化して計算する。商の対角の完全三角は Drinfeld のdg商の語の表示を使う。巻数一の作用の可逆性には、固有部分へのHochschild制限と次数零での次元評価も必要である。

[第20節の消滅円板](../papers/sections/compact-thimble-branch.tex) は同じ Ganatra–Pardon–Shende の Definition 2.11、Proposition 2.17、Lemma 2.18 と、旧入力だけを持つ多角形の境界積分を用いる。[第21節](../papers/sections/compact-character-fixed.tex) では Ben-Zvi–Francis–Nadler [arXiv:0805.0157v5](https://arxiv.org/abs/0805.0157v5) Propositions 3.21, 3.24、Corollaries 3.22, 4.8, 4.10、Theorem 4.7 を対角と自己同型のgraphの交叉に使う。非恒等元のため基底方向の差が可逆な係数を持ち、固定部分の計算を滑らかな全空間で行える。通常のHochschild環の指標分解とは異なる。

### 変数変換の一意性

主稿定理9.11は線型障害、有限長のJordan分解、代数群の接空間の議論を本文で証明する。四例で系9.12に使う特殊fiberの $HH^1=0$ は、中心の包含の同定と主稿のGorenstein制限、閉開同型、低次のBetti数の公式の帰結である。既知の変形の存在定理から比較関手の一意性を引用していない。命題9.14は主稿命題3.22・8.4の導来traceの下界を次数三の対称積による双対化に適用する。基底の一意性と有限個の式に関する初出性は未確認。

### 二つの重みと検出列

[Futaki–Ueda, arXiv:0912.0316v2](https://arxiv.org/abs/0912.0316v2) Theorems 1.1–1.2、§§3–4 の有向消滅球面と最大次数群の例外列を使う。主稿第10節では五次、二重八次も同じ選択に統一し、直線箙の長さ二の道を零にした代数の積で単一の検出列を構成した。もとの道代数とは対象の選択が異なる。

[Lekili–Ueda, arXiv:1806.04345v5](https://arxiv.org/abs/1806.04345v5) Theorem 1.6、(2.20)、Corollary 3.2、(3.12)–(3.14)、Theorems 4.1–4.2、(4.12)、§5 では普遍族のパラメータの重みと内部次数を区別する。錐の重み $-r$ は内部次数 $-3r$ に対応する。正の重みを演算の入力数に換算する際は (1.15) の $t$ に対して (2.20) の作用のパラメータを $t^3$ とする。二重八次の通常二重点の軌道は (3.132) の方程式で $(u_2,u_8)=(-4,1)$ なので $u_8/u_2^4=1/256$ となる。§8末の座標順には依存せず、主稿命題8.6の高次局所計算と併用した。原点の変形分類を使い、非零点で二項積を固定する基底変更、最上位の鎖、変数の復元と切断の最小性は主稿で示した。

AFOOO Remark 9.22、§12.4、(12.19)–(12.24) のbulk変形から、可変な因子挿入を交点数による係数微分へ置換する等式は用いていない。§27 の負巡回側での有限打切りの同型と接続との両立も区別する。Ganatra–Sheridan Theorem 1.17 は相対圏での主張であり、これらだけから絶対圏との変数変換を恒等とはできない。

## 9. 確認範囲と、残している照合事項

主要入力について原文の定理・仮定・引用先・訂正文を確認した。abstract のみを参照した周辺資料はその旨を各項に記した。全掲載論文の全証明の独立検証、将来の改訂の予測、文献の不存在の証明はしていない。

本研究で引用するときは、次を別々に扱う。

- mirror equation / SYZ、圏同値、境界関手の比較。
- single smooth ample divisor の補空間と、SNC toric boundary 全体の補空間。
- $\mathbb Z$-grading と $\mathbb Z$-coefficients。整数次数で複素数体上の定理は整数係数定理ではない。
- wrapped / compact / relative Fukaya、microlocal sheaves、categorical formal completion。
- 圏の descent と、実際の sectors の構成・Liouville 同定。
- 証明された定理、条件付き定理、conjecture / ansatz、講演中の進行中研究。

残る文献照合は、(a) 今回の proper pair が別の cluster/toric presentation で既存相対定理に包含されるか、(b) Sukjoo Lee の published Remark 6.14 の正確な拡張範囲、(c) 交わる曲線中心を持つ実際の五次退化への Argüz–Gross 等の適用、(d) relative compact HMS と採用する absolute Fukaya 圏の比較、(e) Koževnikov の上側 functor と実際の cup の比較、(f) Gao–Varolgunes の formal mirror 構想全体を証明する完成論文の有無、である。これらは本研究への適用に必要な確認事項であり、各問題が数学的に未解決だとの断定ではない。
