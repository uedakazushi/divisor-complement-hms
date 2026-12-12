# 研究ノートの入口

2026-12-12 / v0.3

最初に [研究方針](../00_research_plan.md) を読む。本書は現行の数学的資料と証明の所在を示す。再開に旧bundleや過去の会話は必要ない。研究の主目的・優先課題は研究方針、実際に確認した範囲は [検証状態](verification.md) を正本とする。

## 原稿の分担

| 現行原稿 | 内容と再開箇所 |
| --- | --- |
| [divisor-complement-hms.tex](../papers/divisor-complement-hms.tex)（主稿） | 全次元のlog退化・Betti復元・socle、CY4の全正multidegreeの整数復元、有限標数の圏の非同値、高次Bockstein。`sec:all-dimensional-log`、`thm:cy4-general-integral-reconstruction`、`subsec:cy4-finite-characteristic` が入口。 |
| [fermat-mirror-models.tex](../papers/fermat-mirror-models.tex)（幾何模型・論文II） | 四つの滑らかな重み付きFermat CY3、八種類の座標境界、有限商とKummer変更、fan・SNC中心・整数モノドロミーと全次元の等号剛性。`sec:BP`、`sec:DM`、`sec:octic-nine-flops`、`thm:mr-extremal-support` と証明書付録へ進む。 |
| [hochschild-polarization.tex](../papers/hochschild-polarization.tex)（論文I） | 一般のstrict CY3に対するHochschild環・BV構造、整数・有理・実係数の偏極復元、複素係数での情報消失、有限Borel/Thom模型、変形障害。序論と「Calabi–Yau類の指定を要しないBV不変量」の節から必要部分へ進む。 |
| [integral-mirror.tex](../papers/integral-mirror.tex)（論文III） | 五次鏡の整数生成・分岐変形・全Hom、ordinary HHとConnes作用、整数負巡回群、文字格子、高次作用、相対HMS・自然鏡座標。未解決の係数を扱う入口は `v20:sec-finite-windows`、`v21:sec-finite-bar-model`、`v21:sec-character-coherence`。 |
| [research-notes.tex](research-notes.tex) | 論文を使うための辞書、反例・障害、位相的K理論の適用限界、整数模型、未構成の比較関手、算術データだけからは決まらない高次作用の実現例。論文IIIと重なる完全証明は論文を参照する。 |

四つの論文と一つの研究ノートは、本文と文献を持つ独立した日本語LuaLaTeX原稿である。論文I・II・IIIは上表の現行ファイルを指し、全次元の主稿とは分担している。定理の識別子は参照の安定性のため固定している。

## 主張の状態を読む際の注意

既存資料の証明と再現資産は現行原稿へ統合している。**原稿中に証明があることを、2026-12-12にその全件を再検証したことと同一視しない。** 個別に今回点検した定理・計算・一次資料と未検証範囲は [検証状態](verification.md) に明記する。外部査読・形式証明・先行性の網羅的確認は、それぞれ別の状態である。

HMSの既知入力では、整数grading、有限群への同変性、compact部分圏、wrapped圏、相対Fukaya圏、係数環を区別する。体上の比較から整数HMSを推論しない。Gammageの2-periodicの結果と整数次数付きの比較は別に適用条件を確認する。単一の滑らかな豊富因子とtoric SNC境界の比較も自動ではない。

原稿内の新規性表示は現行の一次資料調査に合わせて判断する。有限計算はfanの整数条件や有限行列恒等式を検証するものであり、解析的なFloer構成、圏同値、全次数の定理を代替しない。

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

これはHK25 Lemma 2.18、Definition 2.20、Theorem 2.22の証明を一段上げる方針である。局所模型を実際にWeinstein sectorial coverへ貼れればGPSのdescentを適用する。B側でも採用する閉被覆のCoh descentの仮定と図式を検証する。任意のSNC閉被覆における通常の交叉の圏の素朴なhomotopy colimitを、無条件に $\operatorname{Coh}(Y_0)$ と同一視しない。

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

というopen HMSは既知である。指定した境界のgrading・関手との整合は別途確認する。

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

第一の目標定理は、この具体的な $M$ に $D$ に対応するstopを構成し、あるいは上の $W$ を適切なLG模型に整備し、境界のWeinstein鏡を $F_D$ と同定して、cup–$i_*$と全strataの互換を証明することである。その相対主張の新規性も未確認である。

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

臨界点数六はOrlovのblowup公式による $\operatorname{rank}K_0(V)=4+2=6$ と整合する。**有限臨界点と臨界値の計算だけでは、無限遠の挙動、LGのtameness、Fukaya–Seidel圏の生成、相対HMSを証明していない。** 次に調べる対象は $W$ の適切なsectorial/LG完成と、その境界fiber・vanishing cyclesである。

トーリック相対HMSにはGHHPS §4.2 Theorem 4.14があるが、$V$ 単独のトーリックHMSを非トーリック境界 $D$ の相対HMSへ自動的に延長しない。Hlavinkaの特定のcluster模型ではboundary strataとcup–pushforwardも比較されている。まずこれらの適用・局所被覆による帰着を調べる。$C^\circ\simeq\mathbb P^1\setminus\{3\text{点}\}$ はsubtorusではなく、binomial中心の定理を直接引用するだけでは足りない。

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

以下は2026-12-12に該当する主張を原文で確認した資料であり、全証明の独立再検証を意味しない。

| 文献・識別子 | 参照箇所と使う範囲 |
| --- | --- |
| Lekili–Ueda, *On homological mirror symmetry for the complement of a smooth ample divisor in a K3 surface*, [arXiv:2111.06541](https://arxiv.org/abs/2111.06541) | Conjecture 1、Theorem 2。二次元の目標、次数二・四と重み付きblowup。 |
| Hacking–Keating, *Homological mirror symmetry for log Calabi–Yau surfaces*, [arXiv:2005.05010](https://arxiv.org/abs/2005.05010) | Theorems 1.1, 4.7, 4.9。maximal boundary、distinguished complex structureの下のsurfaceの相対鏡。 |
| Hacking–Keating, *Homological mirror symmetry for projective K3 surfaces*, [arXiv:2503.05680v1](https://arxiv.org/abs/2503.05680v1) | Lemmas 2.18–2.19、Definition 2.20、Theorems 2.22, 2.52。整数split MHSを持つmaximal NC CY surface。Kulikov条件とコンパクト化は別。 |
| Lutz, *A generic Torelli Theorem for certain log Calabi–Yau threefolds*, [arXiv:2412.06925v2](https://arxiv.org/abs/2412.06925v2) | Definitions 2.1, 2.2, 2.12。toric model、interior blowup、広義type III。Theorem 1.2は仮定付きgeneric Torelliであり鏡構成ではない。 |
| Gammage, *Local mirror symmetry via SYZ*, [arXiv:2105.12863v2](https://arxiv.org/abs/2105.12863v2) | Theorems 1.2, 1.6、Notation 2.2、§2末尾のstable polarization。$X_{1,2}$ と $X_{2,1}$ のopen HMSを適用。 |
| Argüz, *Equations of mirrors to log Calabi–Yau pairs via the heart of canonical wall structures*, [arXiv:2109.08664v3](https://arxiv.org/abs/2109.08664v3), [doi:10.1017/S030500412300021X](https://doi.org/10.1017/S030500412300021X) | Theorems 1.2, 4.6、§5式(5.1)–(5.2)。上のmirror equationとtheta関数。full-boundary相対HMSとは別。 |
| Ganatra–Hanlon–Hicks–Pomerleano–Sheridan, *Homological mirror symmetry for Batyrev mirror pairs*, [arXiv:2406.05272v2](https://arxiv.org/abs/2406.05272v2) | §4.2 Theorems 4.12–4.14。同論文のトーリック設定のboundary HMSとcup–pushforward。 |
| Hlavinka, *Functorial Homological Mirror Symmetry for Acyclic Cluster Varieties*, [arXiv:2611.12751v1](https://arxiv.org/abs/2611.12751v1) | Theorems 1.6, 4.10, 4.16。really-full-rank quiverのcluster模型のstrata、境界pushforward、stop removal。指定したcompact対への適用・全証明の点検は未了。 |
| Gammage–Le, *Mirror Symmetry for Truncated Cluster Varieties*, [arXiv:2103.12232v5](https://arxiv.org/abs/2103.12232v5) | 現行truncated clusterの範囲を使う。2026-08-05のv5では旧§5が削除されており、旧版のcompactificationの主張を入力にしない。 |
| Abouzaid–Auroux–Katzarkov, *Lagrangian fibrations on blowups of toric varieties and mirror symmetry for hypersurfaces*, [arXiv:1205.0053](https://arxiv.org/abs/1205.0053) | hypersurface中心blowupのSYZ・conic bundle。positivity等を確認して使い、一般相対HMSとしない。 |
| Ganatra–Pardon–Shende, *Sectorial descent for wrapped Fukaya categories*, [arXiv:1809.03427](https://arxiv.org/abs/1809.03427) | sectorial coverを構成した後のdescent・stop removal。coverの存在の代用ではない。 |
| Sukjoo Lee, *Semistable degenerations of Calabi–Yau manifolds and mirror P=W conjectures*, Forum Math. Sigma 12 (2024), e94, [doi:10.1017/fms.2024.79](https://doi.org/10.1017/fms.2024.79) | Hypothesis 4.6、Proposition 4.7、Theorem 4.9。局所hybrid LGとmonodromyを仮定したstandard simplex型の位相的mirror。一般 $S^3$ のHMSではない。 |
| Orlov, *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*, [著者公開PDF](https://homepage.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf) | Theorem 4.3。blowup公式と正種数の曲線カテゴリーが残る障害。 |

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
