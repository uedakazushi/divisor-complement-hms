# 研究ノートの入口

2026-12-12 / v0.1

最初に [研究方針](../00_research_plan.md) を読む。本書は現行の数学的資料と証明の所在を示す。再開に旧bundleや過去の会話は必要ない。研究の主目的・優先課題は研究方針、実際に確認した範囲は [検証状態](verification.md) を正本とする。

## 原稿の分担

| 現行原稿 | 内容と再開箇所 |
| --- | --- |
| [divisor-complement-hms.tex](../papers/divisor-complement-hms.tex)（主稿） | 全次元のlog退化・Betti復元・内在的socle、およびCY4の偏極Hilbert多項式の非復元例と整数 $SH^6$ による識別。`sec:all-dimensional-log`、`sec:cy4-hilbert-obstruction` が入口。 |
| [fermat-mirror-models.tex](../papers/fermat-mirror-models.tex)（幾何模型・論文II） | 四つの滑らかな重み付きFermat CY3、八種類の座標境界、有限商とKummer変更、fan・SNC中心・整数モノドロミーと全次元の等号剛性。`sec:BP`、`sec:DM`、`sec:octic-nine-flops`、`thm:mr-extremal-support` と証明書付録へ進む。 |
| [hochschild-polarization.tex](../papers/hochschild-polarization.tex)（論文I） | 一般のstrict CY3に対するHochschild環・BV構造、整数・有理・実係数の偏極復元、複素係数での情報消失、有限Borel/Thom模型、変形障害。序論と「Calabi–Yau類の指定を要しないBV不変量」の節から必要部分へ進む。 |
| [integral-mirror.tex](../papers/integral-mirror.tex)（論文III） | 五次鏡の整数生成・分岐変形・全Hom、ordinary HHとConnes作用、整数負巡回群、文字格子、高次作用、相対HMS・自然鏡座標。未解決の係数を扱う入口は `v20:sec-finite-windows`、`v21:sec-finite-bar-model`、`v21:sec-character-coherence`。 |
| [research-notes.tex](research-notes.tex) | 論文を使うための辞書、反例・障害、位相的K理論の適用限界、整数模型、未構成の比較関手、算術データだけからは決まらない高次作用の実現例。論文IIIと重なる完全証明は論文を参照する。 |

四つの論文と一つの研究ノートは、本文と文献を持つ独立した日本語LuaLaTeX原稿である。論文I・II・IIIは上表の現行ファイルを指し、全次元の主稿とは分担している。定理の識別子は参照の安定性のため固定している。

## 主張の状態を読む際の注意

既存資料の証明と再現資産は現行原稿へ統合している。**原稿中に証明があることを、2026-12-12にその全件を再検証したことと同一視しない。** 個別に今回点検した定理・計算・一次資料と未検証範囲は [検証状態](verification.md) に明記する。外部査読・形式証明・先行性の網羅的確認は、それぞれ別の状態である。

HMSの既知入力では、整数grading、有限群への同変性、compact部分圏、wrapped圏、相対Fukaya圏、係数環を区別する。体上の比較から整数HMSを推論しない。Gammageの2-periodicの結果と整数次数付きの比較は別に適用条件を確認する。単一の滑らかな豊富因子とtoric SNC境界の比較も自動ではない。

原稿内の新規性表示は現行の一次資料調査に合わせて判断する。有限計算はfanの整数条件や有限行列恒等式を検証するものであり、解析的なFloer構成、圏同値、全次数の定理を代替しない。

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

この $(a,b,1)$ 族に限れば、整数情報を加えることで偏極Hilbert多項式を復元できる（`cor:cy4-integral-hilbert`）。$t=|\operatorname{Tors}SH^6(U;\mathbb Z)|$、$s_5=\dim SH^5(U;\mathbb Q)$ と置くと、

$$
d=H^4=t/8-4,\qquad e=\chi(D)=8-s_5,\qquad
c_2(X)H^2=\frac{11d-10e-1552}{31},
$$

したがって $\chi(X,\mathcal O_X(mH))=dm^4/24+(c_2(X)H^2)m^2/24+2$ が決まる。一般のCY4や任意の偏極へ範囲を広げる主張ではない。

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

[verification/README.md](../verification/README.md) に、回収した68本の数学的計算ソース、67本の実行入口、六つの独立なfan証明書、依存関係、再生成方法を記した。新しいCY4の多項式恒等式・整数Smith形は [verify_cy4_collision.py](../verification/verify_cy4_collision.py) で再計算できる。結果JSON・組版生成物・作業ログは `build/` に作り、Gitでは追跡しない。必要な入力はすべて本repo内にある。

内容の異なる二つのv21資料から、有効な証明・例・反例・計算入力を現行原稿へ統合した。正確な資料識別子、ZIPとSHA-256の確認範囲、今回の計算の成功件数は [検証状態](verification.md) に記す。来歴の確認と数学的証明の検証は別である。旧資料の再取得を再開の条件にはせず、元の保存資料も削除していない。
