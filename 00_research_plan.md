# 因子補空間のHMS・圏論的復元・整数構造

2026-12-13 / v0.44

## 研究固有の目標

**最大退化の局所幾何からCalabi–Yau三次元多様体のミラーを関手的に構成し、因子補空間HMS、平滑化後のコンパクトHMS、整数構造を含む退化Hodge理論を一つの構成として結び付ける。** 中心となる主定理は因子補空間HMSとその平滑化への延長であり、最初の一般定理として、境界内の曲線のblow-upと両立する射影的log CY3対の相対HMSを目指す。

| 段階 | 目標と完成条件 | 現在の状態 |
| --- | --- | --- |
| 局所の一般定理 | toric対と境界内の曲線のblow-upから得る幾何的なクラスについて、指定境界の鏡、cup–pushforward、stop removal–restriction、全surface/curve/point strataを比較する。正種数の中心にはdg ambient圏を許す。 | 任意種数の横断的な曲線blow-upに対するB側の補正三角・全strata restrictionを証明。最初の例では六thimbleのtorus内配置と、double-star経路のFloer代数がPBW型であれば無補正となる剛性を証明。停止付き圏と商等を仮定した境界・cup復元判定を得た。相対HMSは未証明。 |
| 研究の中心 | 最大NC CY3中心 $Y_0$ から実際のWeinstein空間 $M(Y_0)$ を貼り、指定された $X\setminus H$ と同定する。wrapped/coherentとcompact/perfectの同値を証明する。 | 局所相対関手、実際のsector cover、補空間同定が未完成。 |
| 平滑化と族 | 相対Fukaya変形とlog smoothing $\mathcal Y/R$ のKodaira–Spencer類・障害・高次変形を比較し、基底変更と生成のもとで $\mathcal F(X;\Lambda)\simeq\operatorname{Perf}(\mathcal Y_\eta)$ へ延長する。 | 五次・二重八次の指定SNC模型で小相対圏の分裂閉包を $\mathbb C[[q]]$ 上で比較（定理4.1）。定理3.18で非分岐性と生成を同時判定。定理3.21で次数付き代数から一般fiberの生成を導く。第5節に巻数一の比較、二例と条件付き一般形の非分岐延長の証明案。定理6.6では二例で全座標因子の既知計算を入力とし、共通の摂動と一語の検出により非分岐延長を証明。第5節には依存しない。補題6.7–系6.9で、指定した有限範囲で一因子の通常の正則データを使う別証と全精度の多変数模型を得た。定理7.11で二例の絶対圏に対し、横断的な有限族の意味で非分岐延長を論証。定理7.15で二つの変形を一次まで恒等な基底変更で比較した。定理8.5では六次・十次にも延長し、定理9.8・9.10では普遍Novikov体上で四例の全許容有限族を同時実現した。系9.12は四例で指定生成系を保つ規格化された基底変更の一意性を示す。定理9.16–命題9.18ではHamiltonian同位で各対象を別々に動かした有限族での計算と、出発球面族からの独立性を示した。定理10.5・10.9で生成系の一部から二つの係数を取り、この基底変更を復元。定理10.14で四例の連結な埋め込み型exact braneの台ごとに、自明な定数接続を持つ全解の本質像を同時に比較した。定理11.4で交点数に制約がある場合の延長を判定し、定理11.11では五次の高次切断の中心のHMSから平滑化後の生成までを導いた。定理12.4は超平面の鏡の指定した半安定化について高次切断の中心のHMSを使わず一般点で比較する。第6・7節の解析的比較の精査、一般の貼り合わせ、二次以降の幾何的計算が残る。 |
| Hodge理論 | cyclic realizationの接続とpairingを比較し、整数markingとlog nearby cyclesを加えてミラーの周期・monodromy・LMHS・mirror map・Yukawa結合を記述する。 | 未構成。compact relative VSHSの既知一般定理と、NC貼り合わせ・整数・極限への拡張を区別する。 |

[Lekili–Ueda](https://arxiv.org/abs/2111.06541)と[Hacking–Keating](https://arxiv.org/abs/2503.05680)の二次元の構成が出発点である。元の因子補空間HMSの目標を中心に保ち、局所の数値的一致から実際の関手・空間・変形・整数構造の比較へ進む。大域目標を既証明の成果として扱わない。正値性、曲線中心、交叉、法束、log構造など、幾何的に検査できる条件で適用クラスを定める。双対複体が $S^3$ であるだけで鏡や平滑化を決めず、各境界にはHK25 §2のmaximal NC CY surfaceを使い、Kulikovのd-semistabilityは一律に課さない。

**当面は、五次・六次・二重八次・十次での非分岐延長を基準に、中心の同値を最大退化の幾何から作るため、指定された射影的非toric境界への相対HMSの実装を進める。** toric／clusterの全境界HMS、GPSとGRのdescent、Batyrev型compact HMS、Ganatra–SheridanのVSHS比較は既知入力である。五次は構成の検証例であり、一般係数や高Picard数だけで既存定理を越えたとしない。目標の精密化、切断の変形と幾何的moduliの区別、Hodge実現に必要なデータは [研究ノート](research/notes.md#研究全体の目標と達成基準) に置く。

最初の対象は $V=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,\ x_1+x_2+x_3=0\}$、$D$ を四座標平面のstrict transformの和とする対である。$U=V\setminus D\simeq\{uv=1+x+y\}\subset\mathbb A^2\times\mathbb G_m^2$ の開鏡は既知で、$M=X_{2,1}\simeq\mathbb A^3\setminus\{abc=1\}$、$\mathcal W(M)\simeq\operatorname{Coh}(U)$。Gammage, arXiv:2105.12863v2, Theorem 1.2は [2026年の訂正文](https://doi.org/10.1112/blms.70463) と組で使用する。Abouzaid–Sylvan, arXiv:2107.05068, Theorem 1.2も独立した入力であり、grading・Liouville構造・境界関手の同定は別に照合する。

[Argüz, arXiv:2109.08664v3](https://arxiv.org/abs/2109.08664v3), §5, equation (5.2)の $d=1$・曲線パラメータ1への特殊化も同じ開鏡を与える。theta和 $W=a+b+c+(abc-1)^{-1}$ は、$T_M=\{ab\ne0\}$ 上で $z=(abc-1)^{-1}$ とすると $a+b+z+(ab)^{-1}+(abz)^{-1}$ となり、既知の線blowupのtoric LG多項式そのものである。**対象となる相対問題は、このトーラス模型から $M$ への部分コンパクト化と、非トーリックな四成分境界 $D$ の比較である。** ファイバーには交わる二本の $\mathbb A^1$ が加わるため、単なる座標変換として扱わない。

具体的な幾何と比較標的の証明は [相対三次元模型ノート](research/relative-threefold-model.tex) にまとめた。$F_s$ は $3A_2+3A_3$ を持つ四次曲面のK3解消から19本の有理曲線を除いたもので、境界のrank18格子は整数 $H^2$ に原始的、判別群は $\mathbb Z/9$。全正則値で $\pi_1(F_s)=\mathbb Z$, $H_2(F_s;\mathbb Z)=\mathbb Z^7$、HK境界鏡にも同じ基本群・整数ホモロジーを得た。$T_M$ のfiberでは $H_1=\mathbb Z^3,H_2=\mathbb Z^8$ となるが、相対整数コホモロジー・MHS・monodromyは包含で同型となる。消滅格子 $K=\ker(H_2(F_s)\to H_2(M))$ は $\langle0\rangle\oplus U\oplus N$、$N=\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$ であり、torus fiberからの実際の包含は消滅格子の整数等長同型を誘導する。ここで格子の $U$ は双曲平面を表す。B側の境界restrictionの核は六線束基底で原始な点の類 $v=(-1,1,2,-2,-1,1)$ が生成し、その像の負のEuler格子は抽象的に $K$ と一致する。これは順序付き消滅サイクルや関手の同定ではない。K3の格子鏡対称性はDHKOPの既知結果と区別する。

境界の相対SNC解消と正係数のample境界から、標準の代数的Stein構造とdeformation同値なcomplete finite-type convex構造、正則値の有限経路に沿う完全なexact平行移動、六つの実際のcompact exact Lagrangian球面とthimbleを構成した。選んだthimble全体を保つcofinal endの修正により、compact exact convex Lefschetz coreも得た。全空間のcompletionを既知open HMSの指定されたstop・polarizationと比較すること、HK境界鏡とのWeinstein同定、Floer生成は未証明である。

B側では $s_\tau=uyz(ev-\tau(y+z))$ の境界pencil、六直線束のfull strong collection、16矢・14関係・84次元の代数 $A$、boundary Koszul dg模型を固定した。$H^*(B_\tau)=A\ltimes A^\vee[-2]$ の一つのdual入力を持つ $m_4$ のbar類は、$\operatorname{Ext}^3_{A^e}(A^\vee,A)\simeq H^0(-K_V)\simeq\mathbb C^{30}$ の切断 $s_\tau$ そのものであり、非零切断の境界代数は非formalである。Seidelの既知一意性定理の仮定を確認し、固定した $A,P=A^\vee[-3]$ 上ではsection classが全高次構造を標識を保つ同型まで決めることも示した。**次の中心課題は、停止付き圏の六対象が生成し、そのdirected代数が $A$ となることと、商における巡回作用の比較である。** canonicalなCalabi–Yau構造や標識を忘れた圏の分類は主張せず、相対HMS・cup・全strataの貼り合わせは引き続き未完成とする。

**停止付き圏からの境界復元。** [第13節](research/sections/relative-open-recognition.tex) で同じ開部分を持つ反標準境界を三軌道に分類した。[第21節](research/sections/relative-torus-characters.tex) のexactトーラスが検出する単元格子への三巡回作用が延びれば指定軌道だけが残る。[定理22.1](research/sections/relative-cup-recognition.tex) は停止付き圏の同値、fiberの弱いCY双対、cupの随伴とtwist、巡回作用付きの商を入力とし、cap像での境界同値とcupに整合する全fiber圏からの関手を導く。実際の幾何でこれらの入力を検証し、反復cotwistの消滅と像の生成を証明する必要がある。

**コンパクトHMSへの延長。** [主稿第3節](papers/sections/compact-smoothing.tex) でGorenstein中心におけるHochschild制限、包含を保つ中心の同値のもとでの変形次元 $b_2(X)$、有限線束族による射影平滑化の一次検出を証明した。$b_2(X)=1$ なら定理3.5の幾何入力のもとで高次変形の差を変数変換で除け、一般fiberのsmooth性からsmall relative圏での生成が従う。系3.6により自己Extの次数1,2が零で両fiberを生成する別の族も使える。通常の五座標超平面の和は105方向のため除外。[命題3.11の反例](papers/sections/compact-generation-example.tex) では六線束の生成が一般fiberで失われる。最大退化でなく、中心の $\dim HH^2\ge98$ なので定理の適用範囲外である。

**中心上で検査する十分条件。** 命題3.12は、自己 $\operatorname{Ext}^2$ が零の有限族から偏極の連続冪を作る際、coneの射と直和分解の交差項に $\operatorname{Ext}^1$ 消滅を課すと、どの持ち上げも全空間を生成することを示す。例3.13で六線束の反例の一次障害を特定した。[定理5.7](papers/sections/compact-neck.tex) は中心の同値、$b_2(X)=1$、基点自由な滑らかな豊富因子、一次非自明な族、自己 $\operatorname{Ext}^{1,2}$ が零で上記条件を満たす有限個の実際のbrane等を入力とする。一般の中心でこの入力の存在は未証明である。

**四重点を持つ狭義半安定退化。** [定理3.14–3.18](papers/sections/compact-diagonal.tex) は相対対角の恒等射のperfect複体を経由する倍数のイデアルを $(t^3)$ と決める。中心の同値、$b_2=1$、自己Ext条件を満たす実際の有限brane生成系等のもとで、通常の相対 $HH_3$ の鎖の還元が一次類の三乗を検出することは、非分岐性と一般fiberでの生成の必要十分条件となる。[命題3.20](papers/sections/compact-maximal-example.tex) は最大退化でも中心での生成だけからは一般には従わないことを示す。この例は変形次元が68以上である。[定理3.21・命題3.22](papers/sections/compact-bar-bound.tex) では、中心の二項積で長さを抑えて生成を証明した。五次・二重八次の鎖長の上界は51・78である。

**五次と二重八次の到達点。** [主稿第4節](papers/sections/compact-fermat.tex) は論文IIの五成分・四成分の最大退化と既知のMilnor fiber HMSを使う。商と解消を同時に導来基底変更し、256個・343個の消滅球面から $\mathbb C[[q]]$ 上で小相対圏全体を $t=\psi(q)$ の引き戻しと比較した。$\psi=0$ も許す。命題4.6で六対象の合成の余核は $\mathbb C[[q]]/(\psi)$ となる。分岐を許しても $\psi\ne0$ なら一般fiberの同値に進める。命題4.8で相対一次類を一標点の円板計数に移した。[主稿第5節](papers/sections/compact-neck.tex) では有限長のStokes評価、巻数一のcapと円板の接着、有限傾斜の入力とwrapped写像の比較から $\psi'(0)\ne0$ を導く証明案を得た。[主稿第6節](papers/sections/compact-coordinate.tex) では全座標因子の既知の積から、長さ5・8の列で一次類を検出した。共通の正則な摂動で追加交点のない部分を比較し、残る係数を決めずに極小模型へ移す。四枚の補助切断を保ったまま滑らかな組に移送し、定理6.6で $\psi'(0)\ne0$ と $t=\psi(T^\lambda)$ での一般fiberの同値を得た。定理5.6と定理6.6の左辺はbounding cochain付き小相対圏の分裂閉包である。論文I・IIIの周期座標の規格化は別に照合する。

**有限範囲での別証と全精度の模型。** [補題6.7–系6.9](papers/sections/compact-coordinate.tex) は、全座標因子の正則データを一因子側の参照データとして用いる。弦を固定して一因子の通常の正則化で近似し、指定した有限範囲で非負性と座標軸上の符号付き一致を示した。一次非零性の検出は $k\le h+1,\ a_0\le1$ で足りる。可算個の方程式を同時に解いて得る多変数模型では $r_1=\cdots=r_4=0$ で全次数が一致する。各有限範囲で異なる摂動を使ってよく、軸を離れた全ての演算の一致を仮定しない。

**独立の絶対圏との比較。** [主稿第7節](papers/sections/compact-absolute.tex) はAbouzaid–Fukaya–Oh–Ohta–Onoの普遍Novikov体上の絶対圏で、生成系を含む横断的な有限族を扱う。定理7.2、7.6の二入力のうち、零次は順序付きコピーの比較、一次は長さ5・8の列の最後を別コピーとした $0,e_0$ の比較である。補題7.7–7.8でPerrierの単純曲線への分解と局所変分、命題7.10で小野とSheridanの向きの規約を使い、自己弦を固定した参照データで同一ラベルの長い帯を排除した。定理7.11は $t=\psi_{\mathrm{abs}}(T^\lambda)$ での絶対圏の同値を与える。補題7.13で先頭の有限列を保持し、命題7.14で両圏の一次類を同じ射で評価した。定理7.15では中心の同定を選んで系7.12の $\chi=\psi^{-1}\circ\psi_{\mathrm{abs}}$ が一次まで恒等となる。二次以降の恒等性は未証明。全相対圏の自然な埋め込みを与えるものでもない。

**六次・十次の有限群商。** [主稿第8節](papers/sections/compact-stack.tex) では同じパラメータでの狭義半安定スキーム模型に整数障害があるため、商で全空間の比較を行う。定理8.1は中心の二項積の消滅条件から、有限長の鎖で一般fiberの対角の恒等射を得る。補題8.2の同変持ち上げと命題8.4で、250個・324個の消滅球面から生成を導く。定理8.5では非分岐に比較し、一般fiberで補題8.3の射影的解消へ移る。絶対側には第7節の有限族と解析的比較の範囲を引き継ぐ。命題8.6は二つのHochschild次元の条件で中心を選ぶ。十次の指数二に関する外部定理の適用を、変形分類と二乗の変数への射影を使って置き換えられる。

**絶対圏の全対象と係数変更。** [主稿第9節](papers/sections/compact-global.tex) は四例で生成圏の $HH^1=0$ と正付値の自己比較の剛性を使う。定理9.8では横断的な有限族を、全ての許容台の対象を含む一つの体上の圏で同時に実現する。系9.9は別の同時実現でも同じ生成が従うことを示す。定理9.10は小相対圏と絶対圏を結ぶ基底変更を $\sigma_\chi(T^r)=T^r(\chi(T^\lambda)/T^\lambda)^{r/\lambda}$ で普遍Novikov体へ延長する。各台のbounding cochainには比較に沿う輸送を含める。任意の比較関手を鎖レベルで固定する結果は含まない。

**非横断な有限族を個別に動かす。** [補題9.15・定理9.16](papers/sections/compact-global.tex) は、単独模型の全解を運ぶ比較を選び、局所的なHamiltonian同位の台を避ける生成系に制限して押し出しを同定する。系9.17により、各対象を別々に動かした一つの有限族で全ての高次積を準同値を通じて比較できる。命題9.18は生成球面族の変更と、gradingを保つ写像の押し出しの合成を自己同値の同型類で扱う。付値環上の同位不変性や、高次の作用の自明性は示していない。

**変数変換の有限次数での決定。** [定理9.11・系9.12](papers/sections/compact-global.tex) は、特殊fiberでの $HH^1=0$ と相対一次類の非零性から、四例の指定された球面を保つ二変形の比較に使う $\chi(q)=q+O(q^2)$ の一意性を示す。命題9.14は各精度で必要な入力数を五次17、六次20、二重八次26、十次32で一様に抑える。[補題6.5](papers/sections/compact-coordinate.tex) は滑らかな対の変形に沿って有限個のcompact exact braneの小相対圏を変数を保って移し、同じ球面族を運んだときの $\chi$ の不変性を与える。補助因子は $D$ と別に同じ相対類 $m[D]$ を四枚使う。

**平滑化座標を読む球面族。** [主稿第10節](papers/sections/compact-two.tex) では四例でFutaki–Uedaの消滅球面を使う。二項積を固定した後の独立な成分は入力数 $3e+2,3h+2$ の二つで、$e=1,1,2,2$。最上位の積を一つの指定列で評価できる。定理10.5は両側で得た比から $\chi$ を復元し、系10.6は指定した極小模型の関手方程式を入力数順に課す場合に $N\ge2$ での最小性を示す。命題10.8の相対立方鎖と二次補正により、低い方の係数は16または27対象で計算できる。二つの係数の基底を二項積で結び、定理10.9で必要な対象数を順に58・64・92・96まで減らした。

**生成球面以外の台を保つ延長。** [主稿補題10.10–系10.15](papers/sections/compact-supports.tex) では、曲率付きのまま中心の比較を持ち上げ、基底変更後に全ての正付値解を許す。有限族ごとに解を運んで形式的な制限Yoneda加群を比較する。定理10.14は指定球面を保つ自己同値の自然同型類が高々二つであることを使い、体上では同一の関手を全ての台に使う。台は補空間内の連結な埋め込み型のcompact exact graded spin braneで、接続の定数部分は自明とする。変数変換や解自体の恒等性、付値環での大域関手は結論に含めない。

**四例の高次積の表示を使わない延長。** [主稿第11節](papers/sections/compact-periods.tex) は、有限個の指定生成元を保つ自己同値が $HH^1=0$ のもとで自然同型を除き有限であることを示す。交点数が各 $\pi_2(X,L_i)$ で $d\ge2$ の倍数なら、埋め込み型有理ホモロジー球面の有限族上で法 $q^d$ の比較を得る。定理11.4は中心での包含・生成と定理3.18の鎖の条件を使う。系11.5の別判定には第5節の解析的比較を使う場合がある。五次の次数 $d\ge2$ の滑らかな切断では、定理11.8で元の256球面の補空間での非生成を示し、命題11.9で別の二球面上の二項積から一次類を検出する。定理11.11では中心のHMSと超平面での入力から平滑化と生成を導き、相対Hochschild鎖や球面による中心の生成は仮定しない。

**五次の高次切断での指定模型。** [第12節](papers/sections/compact-subdivision.tex) では $t=s^d$ 後に $d\partial\Delta^4$ を単模細分する。旧256対象上で $q_H=q^d$ という小相対圏の比較から、$\psi_d(q)^d=\psi_H(q^d)$、$\chi_d(q)^d=\chi_H(q^d)$ で一般点の生成と絶対圏への延長を得る。新中心のB側は引き戻しと高々三種類の追加の捻りで生成される。[球面の列](papers/sections/compact-graph-chain.tex) を加えただけでは $HH^2$ が少なくとも $d$ 次元である。[第13節の計算](papers/sections/compact-subdivision-hh.tex) と [定理13.10](papers/sections/compact-subdivision-cup.tex) で中心全体の $HH^*$ は補空間の $SH^*$ と分岐の指標を保つ次数付き環として一致する。中心の同値の構成は残る。

**各列の同値から旧部分へ。** [定理14.9](papers/sections/compact-chain-formality.tex) は任意の非自明な部分集合に対応する線束の列を球面の列と形式円板上で比較する。[定理14.10・系14.11](papers/sections/compact-chain-mixed.tex) は旧部分への貼り合わせを両端上の両立に帰着する。二次切断では [十組の捻りによる生成](papers/sections/compact-cap-window.tex) と [全ての混合射のB側の模型](papers/sections/compact-cap-algebra.tex) を得た。三次以上では一組ずつの捻りの冪だけでは足りない。[切断のモノドロミー](papers/sections/compact-sphere-span.tex) で得た球面は中間ホモロジーの指数 $d$ の格子を張る。分裂生成と異なる列の同時実現は未解決。

**旧球面族を含む全忠実な像の構成。** [定理15.8](papers/sections/compact-root-windows.tex) により、五次で高次切断の中心の全圏を比較する前に、鏡のperfect圏のこの像から平滑化へ進める。最初の非零変形が鏡上で次数 $k$ なら基底変更は位数 $d/k$、指定模型で旧同値を保てば非分岐となる。必要な混合射の全体は [定理15.1](papers/sections/compact-root-tilting.tex) と定理15.5で得た根線束の代数に明示した。二次で [共通始点の21球面](papers/sections/compact-sphere-tree.tex) は十中間対象の全二項積を再現するが、[命題14.22](papers/sections/compact-endpoint-obstruction.tex) の条件では旧終点も含めてこの代数を実現できない。

[主稿第16節](papers/sections/compact-root-ladder.tex) では旧部分に整合する全忠実性を、中心で各指標の八つの捻りと旧部分の四対象を使う有限の射・二項積の条件へ帰着した。旧比較を保つ全忠実な像は直交直和因子で、全ての実際の球面を含む。これらはいずれも実現に関する十分条件である。[第17節](papers/sections/compact-tube-form.tex) は旧端点の整数格子と [二重被覆での移送](papers/sections/compact-double-transport.tex) の制約を与える。

**高次切断での生成。** [主稿第18節](papers/sections/compact-proper-generation.tex) は、上の旧比較を保つ全忠実関手があれば中心で補空間全体の生成とwrapped圏の同定も従うことを示す。[被覆上のcocoreの周期射](papers/sections/compact-proper-cover.tex) による復元と、第5節の円筒の比較による二球面上での検出を用いる。従ってこの模型の目標は、中心の全忠実関手を実際に作ることである。

**候補の構成。** [主稿第19節](papers/sections/compact-meridian.tex) は、巻数一の作用、Viterbo制限、超平面補空間の256個の整数基底を用いて、各重みを指定した旧加群を右proper対象で実現する。二次では命題19.8で一つのwrapped対象の二次までの自己射から球面性を判定する。[主稿第20節](papers/sections/compact-singular-replacement.tex) は一列の中間球面の旧加群を一方の重みの特異圏での同型から補正する。これを使えばcompact exact球面による構成が保たれる。定理14.20の球面の木では十枝の旧終点は同時に高々四枝しか指定できず、[第21節の指標別格子](papers/sections/compact-character-lattice.tex) にも制約がある。両方法で得た対象が一致することは未証明である。

**固有部分の生成と全空間。** [主稿第23節](papers/sections/compact-lift-generation.tex) は、五次の滑らかな次数 $d\ge2$ の切断について、消滅円板とその持ち上げから $D^\pi\mathcal F_{\mathrm{ex}}=\mathcal P$ を示す。定理23.9で、実際に解を入れた小相対圏の離散付値環上の生成と球面上での絶対側との比較が従う。鏡との全空間の同値には旧比較を保つ全忠実関手が必要である。二次では [定理22.6・22.9](papers/sections/compact-meridian-lifts.tex) の巻数一の作用と低次数の射が、同変な中心の同値の必要十分条件である。[定理24.1](papers/sections/compact-root-grothendieck.tex) の整数群と指数はこの比較と独立に計算した。

**一列の構成と限界。** [定理25.5](papers/sections/compact-single-root.tex) で一つの節点から旧両端を指定する。任意の $d\ge2$ で [定理25.14](papers/sections/compact-marked-chain.tex) が旧部分と一列の比較を与え、小相対・絶対の両方で形式円板上に延びる。旧比較は一列ごとに選んだものであり、中心では右直交に非零の層が残る。[定理25.12と命題25.13](papers/sections/compact-point-ideals.tex) は一つの旧比較で点に台を持つ21875個の商とその核を実現し、同じ指標の異なる高さへの対応にはこの有限族だけでは足りないことを示す。

**二次切断での整数類の同時実現。** [定理26.3](papers/sections/compact-point-reflections.tex) で旧特異圏の整数格子の平方二の類は一つの消滅円板の移送軌道となる。[定理26.5・系26.6](papers/sections/compact-point-heights.tex) は、線束を掛ける作用を一つの旧ループにより整数上で実現する。一つの旧比較で十指標と全ての高さについて両重みの類を指定できる。[定理26.8・命題26.9](papers/sections/compact-point-detection.tex) は、特異圏での同型を四次の積で判定し、$K_0$ の等式だけでは足りない実例を与える。整数作用だけで選んだ移送にはこの積の非零性が保証されない。

**二次切断の八十対象と混合射。** [第27節](papers/sections/compact-star-section.tex) の星状細分で旧解消を選ぶ。論文IIの扇とは異なる。[定理27.10・27.12](papers/sections/compact-star-transport.tex) でトーリック線束を掛ける作用を特異圏上で移送により実現し、十指標と八つの高さについて同じ旧比較で両重みを指定する。旧対象との二回のconeの後には、有界連接圏での指定と球面性が成り立つ。[定理27.13](papers/sections/compact-star-mixed.tex) は混合射のEuler対を決定し、系16.11の残る条件を補正前の商での射の消滅に帰着する。

**二次切断での移送の選択。** [定理28.7](papers/sections/compact-outer-test.tex) で上の条件を、完成円板から三項複体への300組の射で判定する。必要な演算は三入力まで。[定理28.9](papers/sections/compact-outer-height.tex) で高さ零の境界球面十個の直交と、反不変部分で長さ三のJordanブロック十個が必要になる。[定理28.10](papers/sections/compact-outer-monodromy.tex) では同じ旧比較を保ちながら全700組で消滅を破る持ち上げがある。消滅を実現する持ち上げは未構成。

**境界交叉の実現と残る制限写像。** [定理29.5](papers/sections/compact-deck-group.tex) で分岐曲線の移送の像を決定し、[定理29.7](papers/sections/compact-deck-height.tex) で十分正な線束を四乗して全ての高さの境界交叉を実現した。四乗するのは高さを指定する線束である。[系29.8](papers/sections/compact-deck-excess.tex) により境界交叉が同じでも消滅は破れ得る。[定理29.9](papers/sections/compact-deck-test.tex) は定理28.7の条件を、補正前の球面から旧部分への制限が指定次数で単射、それ未満で同型となることに帰着する。

**二つの被覆での同時実現。** [定理30.3](papers/sections/compact-shear-group.tex) で境界格子の作用を保つ移送が、三次元の二重被覆で旧部分を固定する整数等長群の中で有限指数となることを示した。[定理30.11](papers/sections/compact-shear-parity.tex) で高さ零の45組の交叉を消し、[定理30.12](papers/sections/compact-shear-height.tex) で、さらに高さの線束の共通の正冪を取ると、一つの高さの移送で全十指標の重み別Euler数と三次差分の必要条件を同時に実現できた。冪の具体値と、各次数の射の消滅を実現する選択は未決定である。

**高さ零の選別と残る210組。** [命題31.3](papers/sections/compact-chow-family.tex) で三切断を動かし、高さの差が三の異なる指標への負次数の射に、次元の上界と可除性を得た。[定理31.4](papers/sections/compact-chow-test.tex) では高さ零の十対象を先に固定し、式(191)を満たす十分高い冪を取ると、差一と二の全指標対と差三の同一指標、計210組での零次への集中から混合射の全条件が従う。冪を取る前の集中は仮定しない。初期値の必要条件は [系31.5](papers/sections/compact-chow-test.tex) と [系31.6](papers/sections/compact-chow-disk.tex) にある。

**高さ零を補正なしで実現する。** [定理31.10](papers/sections/compact-window-sphere.tex) で高さ零の十球面の両重みと旧端点を指定した。全ての指標を同じ旧比較で扱う。5を含む四指標では線型化と端点順を交換する。[命題31.11](papers/sections/compact-window-pair.tex) で高さ零での式(192)を異なる球面間のFloer群の総次元が2であることに帰着した。5を含まない六指標の間では、対応する完成円板どうしの直交と同値である。

先行研究の版・定理・仮定・比較は [先行研究調査](research/literature-review.md)、具体的な幾何と証明は [研究ノート](research/notes.md#三次元の相対hmsと貼り合わせ) を正本とする。Hlavinka Theorem 4.16はcluster modelの境界全体のpushforwardとstop removalまで扱うが、そのquasi-affine模型に射影的な $V$ はそのまま入らない。Koževnikovのvery affine完全交叉、Bai–Haneyの条件付きintrinsic HMSも、指定した単一の滑らかな豊富因子補空間との同定を自動的には与えない。今回の対を直接扱う完成定理は調査では確認できなかったが、初出性を確定したとはしない。 Sheridan–Smith／GHHPSのrelative HMSの旧基礎条件はGanatra–Sheridan, arXiv:2511.04498とその前提文献により解消されている。MPCS・embeddedness等の幾何的条件と採用するrelative圏の範囲を保ち、古い条件付き表示を現在の未解決事項として残さない。

Brieskorn–Pham型のstack HMSと、五次・二重八次などの具体的な退化模型は既存の出発点として保持する。元の目標に対して残る核心は、これらの特殊模型を越える関手的な部品構成と大域的な貼り合わせである。全次元の復元、CY4の整数による偏極数値の復元、有限標数の非同値は有効な独立成果であり、本文のある主公表稿 [papers/divisor-complement-hms.tex](papers/divisor-complement-hms.tex) に保持する。不変量の計算は鏡およびHMS関手の構成を完了させないため、主たる研究の優先順位は相対HMSへ置く。本研究が目指す指定補空間の一般的な幾何学的HMS、整数HMS、変形・log構造を備えた圏からのミラー側のHodge実現は未構成である。元の複素多様体の古典的Hodge filtrationを裸のwrapped圏から復元する一般命題は目標にしない。compact relative Fukaya圏のVSHSについてはGanatra–Sheridanの既知結果と区別する。

## 再開の入口と正本

この方針と [AGENTS.md](AGENTS.md) を最初に読み、[研究ノートの索引](research/notes.md) から着手する証明へ進む。[検証状態](research/verification.md) は、本文の証明・今回の点検・計算・形式証明・組版・保存を区別する正本である。旧bundleや会話の取得は再開条件にしない。

現行ソースの正本は [divisor-complement-hms](https://github.com/uedakazushi/divisor-complement-hms) の `main`。全研究の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

## 主要到達点と確実性

| 内容 | 仮定・範囲と証明の所在 |
| --- | --- |
| 最初のlog CY3対と境界 | $Y=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,x_1+x_2+x_3=0\}$、$D$ は四座標平面のstrict transform。$K_Y+D=0$、境界の双対複体は四面体の境界。整数Picard格子による計算で $H^2(D;\mathbb Z)\simeq\mathbb Z(0)\oplus\mathbb Z(-1)^2$ の分裂を確認。研究ノート「三次元の相対HMSと貼り合わせ」。 |
| 既知の開鏡とopen HMS | $U=X_{1,2}$ に対して $M=X_{2,1}\simeq\mathbb A^3\setminus\{abc=1\}$。Gammage, arXiv:2105.12863v2, Theorem 1.2と2026 Corrigendumのstable polarizationのもとで $\mathcal W(M)\simeq\operatorname{Coh}(U)$。Argüz, arXiv:2109.08664v3, §5, equation (5.2)も同じ開鏡を与える。方程式とopen HMSは既知成果。 |
| 境界の既知HMSと残る相対比較 | Hacking–KeatingのTheorems 2.22, 2.52を境界 $D$ に適用できる。toric／clusterの全境界相対HMSとcategorical descentは既知。$W=a+b+c+(abc-1)^{-1}$ のcompact exact Lefschetz coreは構成したが、全空間のcompletionと指定されたstopの比較、cup–$i_*$、HK境界鏡とのWeinstein同定、全strataの互換、三次元の貼り合わせは未証明。この相対HMSの新規性も未確認。 |
| 正則fiberと整数境界格子 | `relative-threefold-model.tex` の `prop:k3-boundary`, `thm:primitive`, `thm:fiber-homology`。K3から19成分除去、原始rank18格子、$H_1=\mathbb Z,H_2=\mathbb Z^7$。`prop:hk-homology`でHK構成の同じ整数ホモロジーを確認。Weinstein同定は未証明。 |
| 相対群と積分消滅格子 | 同ノート `prop:no-finite-infinity`, `thm:relative-comparison`, `sec:vanishing-lattice`, `thm:vanishing-isometry`。有限の追加位相分岐なし、torus-to-M相対整数MHS同型。実際の包含が $K_T\simeq K\simeq\langle0\rangle\oplus U\oplus N$ を与える。六消滅サイクルはrank5・原始関係一つ。順序付き交叉行列・関係係数・Floer積は未同定。 |
| 境界の数値的比較 | 同ノート `prop:boundary-kzero`。$\ker(K_0(V)\to K_0(\operatorname{Perf}D))=\mathbb Z[\mathcal O_p]$、六線束基底で $v=(-1,1,2,-2,-1,1)$。rank5のrestriction像の負のEuler形式は $K$ と抽象的に等長。実際の消滅基底との対応やHMS関手は含まない。 |
| 完全なexact transportとcompact Lefschetz core | 同ノート `thm:exact-transport`, `prop:compact-lefschetz-core`。正係数ample境界によるcomplete finite-type convex構造は標準の代数的Stein構造とdeformation同値。六つのcompact exact球面・thimbleと、それら全体を保持するcompact exact convex Lefschetz coreを構成。指定stop・全空間のcompletion・HK・生成の比較は別問題。 |
| 六thimbleのtorus内配置 | 同ノート `thm:all-thimbles-in-torus`。明示的閉埋込みと凸再パラメータ化により二因子を保存する完全な接続を構成。全六thimbleが $T_M$ 内にありsmooth logarithmを持つ。標準toric primitiveとのexact比較や六線束の標識は含まない。 |
| 正実生成元・固定被覆・Floer trace | 同ノート `prop:positive-real-thimble`, `prop:fixed-cover-double-star`, `lem:cyclic-fixed-sheet-trace`。正実部分はactual thimbleで既知AS生成元に一致。$C_3$に整合するbrane、double-star経路、generic dataのcontinuationによる固定点supertraceを構成。degree-zeroとPBW次元が得られれば四traceが決まる。全六対象の対応とcup互換は未証明。 |
| 境界pencil・quiver・非零の高次積 | 同ノート `prop:boundary-pencil`, `prop:tilting`, `prop:cox-quiver`, `thm:section-m4`, `thm:nonformal-boundary`。toric五成分から非toric四成分へのpencil、16矢・14関係・84次元の $A$、境界Koszul dg模型。一つのdual入力を持つ $m_4$ のbar類は $s_\tau\in H^0(-K_V)=\mathbb C^{30}$、非零切断では非formal。 |
| 標識付き境界高次構造の一意性 | 同ノート `cor:boundary-uniqueness`。Seidelの既知定理の消滅仮定を全て確認し、固定した $A,P=A^\vee[-3]$ 上のnoncommutative divisorはsection classで標識を保つ同型まで決まる。canonicalなCY構造、非標識の圏の分類、Fukaya側の入力構成は含まない。 |
| Orlov生成元の明示化 | 同ノート `thm:orlov-six-generators`。二つのconeと三項Koszul複体により、六線束から $(\mathcal O,\mathcal O(H),\mathcal O(2H),\mathcal O(3H),Q_1,Q_2)$ へのfull exceptional collectionを構成。唯一の正次数cross Extは $\operatorname{Ext}^1(\mathcal O(3H),Q_1)=\mathbb C$。点関係は $(-1,3,-3,1,0,0)$。実際のthimble対応は未構成。 |
| 曲線blow-upの相対公式 | 同ノート `thm:blowup-section-compatibility`。滑らかな射影三次元対のSNC反標準境界内の曲線が二重曲線と横断し三重点を避ける場合に、境界pushforwardとambient pullbackの差をOrlov成分で表す自然な三角、法方向の一次jet、全strata restrictionを証明。種数・Fano・tilting仮定不要。既知Orlov・Koszulの帰結として整理し、鏡側のsurgeryは未証明。 |
| 切断族の圏論的KS核 | 同ノート `thm:section-ks-kernel`。最初の例の任意の非零反標準切断について、核は $\mathbb Cs+\mathcal L_{H^0(T_V)}s$。族の像はtoric境界21次元、指定境界19次元、滑らかなK3で18次元。smooth部分は固定Picard格子の幾何的変形。全HH変形空間の次元・一般のunobstructednessは含まない。 |
| 正交叉重みのPBW分類と巡回剛性 | 同ノート `thm:directed-two-parameter`, `thm:cyclic-directed-rigidity`。固定頂点・Cox重み・非負交叉重みを持つ平坦変形は二係数で分類。double-star経路のdegree-zero directed代数がこのPBW型なら、$C_3$固定点traceが $c_a=c_b=0$ を強制する。実際のPBW型との比較には三Floer入力が残る。重みだけによるrigidityではない。 |
| 全次元のlog退化 | 滑らかな連結射影 $X$、$K_X\simeq\mathcal O_X$、滑らかな豊富因子、$n\ge2$。任意可換係数環。主稿 `thm:all-dim-log-degeneration`。associated graded環を記述し、全cup分裂は主張しない。 |
| 次元・全Betti数の復元 | 標数零の次数付きHH cup環から次元と $X,D$ の全Betti数を回収。socleは原始中間コホモロジーのベクトル空間。主稿 `thm:all-dim-betti-reconstruction`、`thm:all-dim-socle`、`cor:all-dim-intrinsic-dimension`。 |
| 整数による識別 | $H_1(X;\mathbb Z)=0$ なら $\operatorname{Tors}SH^2=\mathbb Z/\operatorname{div}[D]$。CY4の $H=aA+bB+C$ では $\operatorname{Tors}SH^6=(\mathbb Z/2)^2\oplus\mathbb Z/(8(12ab+2a+2b+1))$。主稿 `cor:all-dim-integral-divisibility`、`prop:cy4-integral-sh-six`。整数HHへの比較は別途必要。 |
| CY4の全正multidegreeの整数復元 | 同一 $(2,2,4)$ 型CY4上の原始偏極の無限族が全標数零SH次元を共有し、Hilbert多項式は異なる。一方、全ての $a,b,c>0$ に対し $\operatorname{Tors}SH^6$ と $\operatorname{rank}SH^5$ だけから $c,\{a,b\}$ とHilbert多項式を復元。非原始偏極の可除度も同じ群から決まり、PSS積で整数拡大を分裂。主稿 `thm:cy4-hilbert-collision`、`thm:cy4-general-integral-reconstruction`。 |
| 有限標数の圏の非同値 | $(a,b,1)$ 族の全標数SH次元を決定。$L_k,M_k$ は標数三・$k\not\equiv1\pmod3$ で全 $j\ge5$ のHH次元に差1を持ち、整数次数付きenhanced Morita同値でない。任意体のclosed–open比較はGanatra/CDRGGの一次資料で確認。主稿 `prop:all-field-closed-open`、`prop:cy4-characteristic-jump`、`cor:cy4-characteristic-three`。 |
| 任意に高いBockstein検出頁 | 同じ族で任意 $e\ge1$ に対し、整数Floer複体の三進Bocksteinが次数5から6で初めて第 $e$ 頁に現れる例を構成。主稿 `prop:cy4-delayed-bockstein`。整数鎖複体の追加構造であり、標数三の圏のみからの復元は未主張。 |
| 最小モノドロミーの剛性 | 射影strictly semistable退化、$\operatorname{rank}N^n=1$。$\kappa=2$ または奇数 $n$ で $\kappa=n+2$ の最高cycleの支持と整数edge全射性。幾何模型論文 `thm:mr-extremal-support`。全複体の同定には連結閉向き付け可能PL多様体仮定。 |
| 既存CY3・整数五次鏡 | 三つの別稿に詳細な証明・例・反例・再現資産を保持。既存67検算を再実行したが、長い一般証明の全件再検証はしていない。個別の仮定・依存は本文と検証記録を確認する。 |

不変量に関する新しい結果は本文に完全な証明を記載し、主要な論理と一次資料の入力を今回点検した。CY4の交叉・Hilbert・Smith計算は独立な方法でも確認した。最初のlog CY3対の幾何と境界格子の確認、既知のopen HMSと境界HMSの適用は、未構成の三次元相対HMSと区別する。**初出性は未確定**であり、外部査読・形式証明器による検証とは区別する。一般の幾何的HMS、全cup/BV同型、圏論的Hodge復元を未証明のまま追加しない。

**現在の進路を選ぶ理由。** 二係数PBW分類だけでは非自明変形が残るが、巡回対称性と固定点traceを加えると、所定のPBW型への比較そのものが無補正を強制する。六thimbleをtorus内へ置く段階と一つのopen生成元の認識は進んだ。従って優先作業を、独立の二係数countから、同じ経路・brane・exact模型を保つ三Floer入力の構成へ置く。元の相対HMS、境界関手と大域gluingの目標は依然未完成である。

## 優先課題と具体的な着手方法

1. **絶対圏での非分岐延長。** 四例の生成は任意の拡大族全体に横断的なコピーを使い、同時実現は補題9.15–命題9.18で個別のHamiltonian移動を含めて検討した。定理10.14・系10.15では剛性のない埋め込み型の台を含めて全解の本質像を比較できた。補題11.1と定理11.4ではこのための有限性と延長を四例の積の表示から切り離した。次の優先は下記2–4の最大退化からの構成、とくに五次模型の各成分と交叉に対し、貼り合わせに使える境界関手を指定することである。五次では第25節で一列を貼り合わせた。二次切断ではまず定理31.10の高さ零の指標 $12,34$ で、完成円板どうしの直交を実現する持ち上げを探す。第29–30節の数値条件との同時実現はまだ示していない。式(193)の円板から三項複体への射には命題31.7の二次13次元の検査も使える。式(192)の必要条件を満たす初期値を選び、式(188)の210組を定理29.9の制限で検査する。$I=J=\{1,2\}$ の高さ零から一で、補正前の旧制限 $N(a),N(b)$ を求め、式(163)の予測と実際のFloer次数を比較し、式(161)の合成を計算する。二つの被覆のホモロジーで自明に作用するループによる変更も調べる。式(78)によるwrapped対象の比較は別経路である。系18.8の生成の議論では、周期射の被覆からの降下、Viterbo制限後の次数と第5節の解析的入力を独立に点検する。交点数一の自己円板を許す比較では、境界評価鎖の原始元が相対側の自己端の帯と絶対側の解の一次補正の双方に現れるか調べる。補題6.7の固定弦の近似と第7節の帯の排除には、境界型ごとの台の選択と安定極限を明記した。基底変更の具体化では、定理10.9の部分圏で法 $q^3$ の $U_*$ と $P$ の幾何的寄与を比較する。二次係数の数値決定は変数変換を許す同値の前提にしない。絶対側の座標の周期による特徴付けも未完了である。注意7.16のため単独の長い積の二次係数では足りない。行列式線と標準模型も独立に検証する。変形分類で中心を選ぶ方法を他の一変数模型に使うには、twisted sectorと高次の局所Hochschild群を先に調べる。新しい中心の候補ではまず定理3.21・8.1の次数の間隔と二項積での消滅を調べる。該当すれば一般fiberの生成を別途仮定せず一次類の非零性に集中できる。定理6.6を他の模型に移すには、追加の切断を同時に保つ条件、相対格子の核、残る変数を含む全ての完全項を消す入力列を特定する。一般の巻数一の比較については命題5.3の一標点円板からのパラメータ付き接着を零入力を含めて点検し、命題5.5では向きの線の順序と、二種類の開弦データを用いた混合円板の面ごとの整合を確認する。系4.7の $\ell M'(0)k$ の直接計算は独立した検査で、B側の $t$ 微分だけでは値を決められない。定理5.7の新しい適用には、指定した中心の同値で実際のcompact braneを認識し、偏極の連続冪までの各射と直和分解について命題3.12の消滅条件を検証する。
2. **同じdouble-star経路に対する三Floer入力。** [相対三次元模型ノート](research/relative-threefold-model.tex) の `thm:cyclic-directed-rigidity`, `sec:remaining` から始める。固定被覆の分岐transposition $(01),(01),(02),(02),(03),(03)$ を持つ経路を共通に選び、(i) toric六対象の順序・grading・Cox重みを同定し、(ii) 二因子への交叉で重み付けた平坦なminimal模型を作り、(iii) $q_a=q_b=1$ を対称なcompact coreへ移送する。二因子保存模型と対称模型のbrane比較も(iii)に含む。これができれば四つのtrace $(2,1,2,1)$ が二係数を消すため、個別のpolygon countだけに依存せずdirected代数を $A$ に同定できる。正実thimbleのopen image $\mathcal O_U$ を基準点とし、Hanlonのadapted divisionへの有限metric証明書を使って(i)を進める。標準toric primitiveの非exact性は未解消。指定stopと作用付き商を比較して定理22.1を適用する。fiberのcocore対で系22.2の消滅を検査し、像の生成、HK境界鏡、全strataの自然性へ進む。
3. **B側で得た曲線操作とKS公式の鏡側実現。** `thm:blowup-section-compatibility` の補正三角とfirst normal jet、全strata restrictionをWeinstein surgeryの比較目標にする。最初の例では `thm:orlov-six-generators` の二cone・Koszul複体・cross RHomを実際のthimble図式へ対応させる。`thm:section-ks-kernel` により固定markingの30方向と非標識の族の像21/19/18次元を区別できたので、鏡側でそのKS像を実現する。全derived変形の同値やcyclic pairingは別に構成する。正種数中心には曲線のdg圏を保持し、CY構造・normal data・整数marking・log平滑化方向を局所段階から指定する。
4. **実際の五次模型の部品と貼り合わせ。** 論文IIの五次節とfan証明書から、五つの三次元成分・十個の二重曲面・十個の三重曲線・五つの四重点を持つ $\partial\Delta^4$ の図式を抽出する。各成分の境界鏡を整合させ、sectorial descentで貼り、得られたWeinstein多様体を五次超曲面の滑らかな超平面補空間と同定する。座標平面内の四曲線に沿うweighted graph模型との同定は未証明であり、既存の幾何模型の検証と分けて扱う。
5. **Brieskorn–Pham・Batyrev型の既知定理と比較した三次元HMS。** 上の相対構成が扱える曲線中心・boundary修正・貼り合わせを定め、BP型の既知のstack HMSだけに依存しないクラスへ広げる。compact生成、有限群への同変性、grading、normal bundleと高重交叉の整合を確認する。五次・二重八次の模型と最小モノドロミーの剛性は比較に使うが、十次の指定局所模型のcrepant解消射の不存在を全大域Kulikov模型の不存在へ拡張しない。
6. **独立した不変量論文の公表準備。** 全次元復元・CY4整数復元・有限標数非同値の有効な証明と検算を保持し、先行性を照合する。GPのprimitive unitと係数変更、Ganatra/CDRGGの任意標数・spin・gradingの適用は確認済み。非原始境界の退化はGP既知、射影超曲面の超平面補集合のスペクトル分裂はBlakey既知という比較を維持する。複素wrapped圏による $L_k,M_k$ の識別、整数closed–open比較、この補空間の圏論的混合Hodge実現は独立した未解決課題として残す。Hodge側の $(4,1)$ 型 $56k-1,84k-29$ や、最初のcup積が両者で同じであるという障害を保存し、同じrank検査を繰り返さない。
7. **整数五次鏡のactual係数。** 論文III `v21:sec-finite-bar-model`、`v20:sec-finite-windows`、`v21:sec-character-coherence` から、原始markerを保つ有限bar/Koszul SDRで $c_5$ と整数mixed拡張を計算する。通常の二次微分の標的ではmod25を用い、mod5での零を $c_5=0$ の証明にしない。文字作用の一次homotopy補正を保持する。主たる三次元相対HMSの構成を、この独立課題の完了待ちにしない。

## 現行一式と再現

| パス | 役割 |
| --- | --- |
| `papers/divisor-complement-hms.tex` | 本文のある主公表稿。一変数平滑化への延長判定、五次・二重八次の六対象による判定、六次・十次の有限群商での延長、小相対圏と絶対圏の非分岐延長、全許容有限族の同時実現と体自己同型、台ごとの全解の比較、相対円板の交点数による延長、五次の高次切断での半安定化と中心のcup環、列の高次積と生成代数、球面の整数格子、十列の端点の障害、根線束の全混合射と全忠実な像からの延長、八つの捻りによる判定、直交分解と二重被覆の移送、全忠実性からの補空間の生成、固有対象と特異圏での補正、指標別交叉、球面での生成と離散付値環上の比較、星状細分での旧特異圏の対象と混合射の判定、全次元復元、CY4の全正multidegreeの整数復元、有限標数の非同値、Bockstein、Hodge情報を保持する。三次元相対HMSの完成稿ではない。 |
| `papers/hochschild-polarization.tex` | 論文I：CY3のHH・BV・偏極・曲率変形。 |
| `papers/fermat-mirror-models.tex` | 論文II：具体的鏡中心・有限商・Kummer・モノドロミー。五次の既存模型を相対HMSと貼り合わせの試験に使う。 |
| `papers/integral-mirror.tex` | 論文III：整数五次鏡・高次巡回・相対変形と自然座標。 |
| `research/relative-threefold-model.tex` | 主目標の証明ノート。K3開fiber・整数格子・exact Lefschetz幾何・境界高次構造に、Orlov生成元、曲線blow-upの補正三角、切断族のKS核、二因子保存接続、正実生成元、固定被覆・巡回trace・条件付きPBW剛性と残るFloer入力を統合。 |
| `research/research-notes.tex` | 論文外の有効な計算・反例・障害・着想と辞書。 |
| `research/literature-review.md` | 三次元の相対HMS・境界・貼り合わせの一次資料、版・定理・適用範囲と残る具体的な比較。 |
| `research/notes.md` | 現在の証明と課題の索引。「三次元の相対HMSと貼り合わせ」が主目標の再開先。 |
| `verification/` | 数学的Pythonソース98本（97実行入口＋共用モジュール）、driver、六つのfan証明書。 |

四論文・二研究ノートの全六原稿をLuaLaTeX・latexmkで組版する。リポジトリ直下で `latexmk -norc -r .latexmkrc`。LuaTeX-jaとHarano AjiまたはNotoを要し、PDF・SyncTeXは `build/` に出る。Python 3.10以降と `verification/requirements.txt` の依存を用い、`python3 verification/run_checks.py --suite all` で全計算を再実行する。詳細はREADME・検証記録を参照する。依存の導入以外に旧資料・外部サービスは不要。pushとhub更新にはGitHub書込認証が必要。

## 共通原則と保存許可

以下は上の研究固有の計画と区別した一般原則である。実行指示は [AGENTS.md](AGENTS.md) にも記す。

1. 数学的重要性・新規性・理解・応用・正確性・実現可能性から価値を最大化する。方針変更では現在の理由と元の目標の解決・未解決部分を簡潔に書き直し、変更履歴を蓄積しない。
2. 証明済み・追加仮定付き・未完成・予想・計算的観察を区別し、仮定・出典・証明所在・残る点を記す。原稿中の証明、今回の点検、計算、形式証明、初出性を混同しない。誤りは依存する本文・要約・方針・hubまで訂正する。
3. 公表原稿の重要な既知結果は一次資料を確認し、Introductionで本研究との関係を説明する。他研究の入力にも定理・仮定・出典を付す。未確認の文献情報を推測せず、外部PDFや検索結果を大量収録しない。
4. 別指定がなければ日本語LuaLaTeX。主稿のパスを守り、独立した論文の役割を明記する。research-hubのテンプレート・ビルド設定を参照する。現在の成果を理解しやすい順序に統合し、価値ある証明を軽量化のために削らず、重複本文や版ごとの補遺を増やさない。
5. ノートは有効な着想・計算・例・反例・失敗の本質的障害・再取得困難な情報を保持する。作業日誌・全試行履歴・更新ログは不要。論文の完全証明は重複せず参照する。
6. 方針を入口とし、現行資料だけで再開できるよう名前・記法・状態を整合させる。詳細todo・証明・文献は各repoを正本とし、hubに重複しない。研究外の日常todoは分ける。
7. 理解・検証・再生成に必要なソース・入力・証明書を保持する。旧版ZIP・旧原稿・バックアップ・ログ・キャッシュは現行一式に含めない。Git履歴は改変しない。容易な出力はコードと手順で代替し、不可欠な証明書・入力は残す。
8. **通常コミットとmainへのpushは追加承諾なく行う。** 長時間作業は15〜30分を目安に保存する。他者の変更を保持し、force push・GitHub Actionsは追加/起動しない。PDFは原則追跡せず、GitHub管理中のLibrary二重保存・ZIP作成は不要。push不能時の緊急保存または別指示時にLibraryを使い、既存ファイルは勝手に削除しない。GitHub管理前は区切りごとにPDF入り現行bundleを承諾なく保存し、移行時には有効内容の反映を確認する。
9. 日付・版を現行内容へ更新し、必要な組版・参照・計算を確認する。生成・論理点検・組版・保存を別に報告する。改名時はinput・文献・README・方針・エディタ/latexmk設定・root指定も同期する。
10. 区切りには本repoを先に保存し、最新のresearch-hubを読み、到達点・確実性・核心・次の一手・依存・正本/再開先・実際の資料確認日を通常コミットで反映する。他研究と並行変更を保ち、日付だけを形式的に更新しない。hub失敗時も成果を保存し、未反映事項と理由を報告する。
