# divisor-complement-hms

2026-12-13 / v0.44

**最初に [研究方針：00_research_plan.md](00_research_plan.md) を読む。** 現在の目標、主張の確実性、優先する次の課題をそこにまとめる。研究全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。本リポジトリのmainを、因子補空間HMSと圏論的復元に関する現行資料の正本とする。

## 現在の内容

**主目標は、最大退化から三次元の因子補空間HMSを構成し、平滑化後のコンパクトHMSへ延長することである。** 局所の一般定理として、境界内の曲線のblow-upと両立する射影的log CY3対の相対HMSを目指す。境界pushforwardとcup関手、全strataの整合を保って実際のWeinstein部品を貼り、得られた空間と指定された滑らかな豊富因子補空間を同定する。最終的には、族のcyclic realization・接続・pairingを整数markingとlog nearby cyclesへ延長し、ミラーの周期・モノドロミー・極限混合Hodge構造を比較する。これらは研究目標であり、現在の局所計算から証明済みとはしない。段階と達成基準は [研究方針](00_research_plan.md)、精密な定式化は [研究ノート](research/notes.md#研究全体の目標と達成基準) にある。

[Lekili–Ueda](https://arxiv.org/abs/2111.06541)とHacking–Keatingの二次元構成、既知のtoric／cluster相対HMSとdescent、Batyrev型compact HMS、Ganatra–SheridanのVSHSを入力として区別する。既に得た不変量の成果は独立した論文として保持し、鏡の構成と相互に検証する。

- **平滑化後のコンパクトHMSへの延長判定。** [主稿第3節](papers/sections/compact-smoothing.tex) では射影的Gorenstein中心の $\operatorname{Coh}\to\operatorname{Perf}$ へのHochschild制限を証明し、包含を保つ中心のHMSのもとで $\dim HH^2(\operatorname{Perf}(Y_0))=b_2(X)$ を得た。$b_2(X)=1$ では一次非自明な射影平滑化、有限生成族のbrane実現、相対一次類など定理3.5・系3.6の仮定から、変数変換後の一般fiberと全small relative Novikov圏の分裂閉包の同値が従う。一般の最大退化からの幾何的構成は未完成。別定義の絶対Fukaya圏との比較は含まない。
- **最大退化での生成と一次類。** [定理3.14–3.18](papers/sections/compact-diagonal.tex) は四重点を持つ狭義半安定CY三次元退化で相対対角の恒等射の分解に必要な冪を $t^3$ と決定し、有限長の相対Hochschild鎖で非分岐性と一般fiberの生成を同時に判定する。[命題3.20](papers/sections/compact-maximal-example.tex) は正則な全空間でも生成が失われる例を与える。[定理3.21–系3.23](papers/sections/compact-bar-bound.tex) は中心の二項積から生成が従う条件を与え、五次と二重八次では鎖の長さをそれぞれ51と78で抑える。
- **特殊fiberで検査できる生成条件。** [命題3.12・例3.13](papers/sections/compact-generation-example.tex) は生成に使う射と直和因子の持ち上げを判定し、六線束の反例で消えない非対角障害を計算する。[定理5.7](papers/sections/compact-neck.tex) は滑らかな豊富因子の線形系が基点自由で $b_2(X)=1$ のとき、中心の同値とこの条件を満たす有限個の実際のbraneから、形式基底上とNovikov基底変更後の同値を導く証明案である。
- **五次・二重八次の平滑化。** [定理4.1](papers/sections/compact-fermat.tex) は既知のMilnor fiber HMSと論文IIの解消を使い、256個・343個の消滅球面から小相対圏全体の分裂閉包を $\mathbb C[[q]]$ 上で比較する。[第5節・定理5.6](papers/sections/compact-neck.tex) に、相対一次類の非零性から $\psi'(0)\ne0$ と $t=\psi(T^\lambda)$ での滑らかなfiberへの同値を導く証明案を記した。有限長の円筒で因子上の軌道への分裂を排除し、compactな境界条件に制限してwrapped写像と比較する。新しい解析部分は接着と向き、混合データの整合を含め精査中。二例の中心の同値を局所貼り合わせから構成する課題は残る。
- **二例での非分岐延長。** [主稿第6節・定理6.6](papers/sections/compact-coordinate.tex) は全座標因子でのSheridan–SmithとGHHPSの計算を使う。一因子の圏の円板に追加の交点数を記録し、その全てが零の項だけを共通の摂動で比較する。長さ5・8の積で相対一次類の非零性を検出するので、定理4.1の $\psi$ は可逆である。$t=\psi(T^\lambda)$ で、指定した解消族の一般fiberとbounding後の小相対圏の分裂閉包の同値を得る。第5節の解析的証明案には依存しない。[検算](verification/verify_coordinate_word.py) は次数条件と球面木の次元式の有限部分を扱う。
- **端の弦を固定した比較。** [補題6.7・命題6.8・系6.9](papers/sections/compact-coordinate.tex) では、全座標の正則データを先に指定し、一因子の通常の正則化で追加交点数が零の部分を任意の有限範囲で再現する。全精度を一つの代数的な模型にもまとめた。一次非零性には四例で順に入力数6・7・9・11以下、交点数1以下で足りる。[第7節](papers/sections/compact-absolute.tex) では、自己弦が退化する極限を避け、相対側の参照データで長い帯を排除してから正則化する。
- **二例の絶対Fukaya圏。** [定理7.11–注意7.16](papers/sections/compact-absolute.tex) では五次・二重八次について、AFOOOの絶対圏で生成系を含む横断的な有限族を扱う。順序付きコピーで零次を比較し、6・9球面の列で一次を検出する。消滅球面がsplit生成し、$t=\psi_{\mathrm{abs}}(T^\lambda)$ で指定平滑化の一般fiberに対応する。定理7.15では中心の同定を選び、小相対変形との比較を $\chi(q)=q+O(q^2)$ とした。法 $q^2$ では変数を固定できる。正則性の局所化、標点の極限、向きの線の照合は新たに書いた証明であり、独立の精査を要する。一般の最大退化からの貼り合わせは残る。
- **六次・十次の平滑化。** [主稿第8節](papers/sections/compact-stack.tex) は有限群商上の対角とHochschild鎖から一般fiberの生成を示す。250個・324個の消滅球面を使い、商の中心で比較してから一般fiberの滑らかな射影的解消に移す。定理8.5は小相対圏と第7節の有限族の絶対圏で非分岐の基底変更を与える。命題8.6では変形分類から中心を選び、十次で指数二を含む場合の別証を与える。絶対側の解析的比較は第7節と同じ精査を要する。
- **四例での絶対圏の同時実現。** [主稿第9節](papers/sections/compact-global.tex) では生成圏の $HH^1=0$ から補助データによる自己比較の剛性を導く。定理9.8は普遍Novikov体上で全ての許容有限族を一つの圏のfull部分圏として実現し、系9.9は非横断な二対象の射を与える。定理9.10は四例で小相対圏の係数変更、絶対圏、滑らかな一般鏡の分裂閉包での同値を結ぶ。第6–8節の解析的比較に依存する。全対象を共通の付値環上の摂動で構成する問題、非自明な定数接続を含む相対braneの比較、一般の最大退化からの構成は残る。
- **非横断な有限族の高次積。** [補題9.15–命題9.18](papers/sections/compact-global.tex) では、局所的なHamiltonian同位の台を避ける生成系を選び、任意の有限族を個々に横断化して一つの絶対圏で比較した。適用条件を満たす出発球面族を変えても、台ごとの全解の本質像を保つ準同値を得る。[補題7.1直後](papers/sections/compact-absolute.tex) では四例の生成を横断対だけで導く。いずれも個別の解の輸送が経路によらないことまでは示さない。
- **規格化した変数変換の一意性。** [定理9.11・系9.12](papers/sections/compact-global.tex) では、四例の指定生成系を保つ比較で $\chi(q)=q+O(q^2)$ が一意で、各精度で有限個の関手方程式から決まることを示した。[補題6.5](papers/sections/compact-coordinate.tex) は滑らかな対の変形に沿って有限個のcompact exact braneの小相対圏を全次数で移し、この $\chi$ の不変性に使える。命題9.14により、全精度で使える入力数の上界は五次17、六次20、二重八次26、十次32である。
- **四例の平滑化座標。** [命題10.4・定理10.5・系10.6](papers/sections/compact-two.tex) では、球面族を選んで、入力数5または8で得る係数 $U$ と特定の一つの積 $P$ から $z=P/U^{h/e}$ を作る。小相対側と絶対側の $z$ の比較で $\chi$ を復元する。指定した極小模型で関手方程式を入力数順に課す場合、二次以上の精度で上記の上界は最小。[命題10.8・定理10.9](papers/sections/compact-two.tex) では $U$ を読む鎖も与え、四例で順に58・64・92・96対象に制限した両模型で変数変換を決定できることを示した。幾何的な演算を用いた二次以降の数値は未計算。
- **台を保つ比較。** [補題10.10–系10.15](papers/sections/compact-supports.tex) では四例で $q_\mathrm{sm}=\chi(T^\lambda)$ とした後に正付値の解を全て許す。連結な埋め込み型のcompact exact graded spin braneで接続の定数部分が自明なものについて、台ごとの全解の本質像を一つのNovikov体上の同値で同時に保てる。有限族では生成系に制限したYoneda加群も形式的に比較する。個々の解の級数の一致は主張しない。
- **相対円板の交点数による延長判定。** [主稿第11節](papers/sections/compact-periods.tex) では、各生成元 $L_i$ が埋め込み型有理ホモロジー球面で、$D\cdot\pi_2(X,L_i)\subset d\mathbb Z$、$d\ge2$ のとき、二つの変形を法 $q^d$ で比較する。定理11.4では $b_2(X)=1$、四重点を持つ狭義半安定退化、中心の包含を保つHMS・生成・定理3.18の鎖を仮定し、絶対圏への延長を示す。適合するmeridianの指標があれば $\chi(q)\in q(1+q^d\mathbb C[[q^d]])$。
- **五次の滑らかな高次切断。** [定理11.8–11.11](papers/sections/compact-periods.tex) は $d\ge2$ について、超平面での256球面を運んだ族が新しい補空間のcompact exact圏を生成しないことを示す。別の二球面の往復の積で一次類を検出し、一般fiberでの生成に256球面を使う。四重点を持つ狭義半安定退化について、指定の包含を保つ中心のHMSと超平面の場合の入力からコンパクトHMSを導く。高次切断での中心のHMS自体は未構成。
- **半安定化と一般fiber。** [主稿第12節](papers/sections/compact-subdivision.tex) で、五次の超平面の鏡を $t=s^d$ で基底変更し、射影的な単模細分で半安定化した。定理12.4は超平面での入力と第6・7・9節の比較を使い、高次切断の中心の同値を仮定せずに小相対圏・絶対圏とこの一般fiberを比較する。中心では旧256球面からの部分に限る。[追加の $d+1$ 球面](papers/sections/compact-graph-chain.tex) と垂直因子の線束で列内の二項積が一致する。この族を加えても中心のHMSの生成系には足りない。
- **中心のcup積。** 五次の次数 $d\ge2$ の滑らかな切断について、[定理13.1・系13.6](papers/sections/compact-subdivision-hh.tex) で細分した中心の全次数のHochschild次元と次数二の元による積を計算した。[定理13.10](papers/sections/compact-subdivision-cup.tex) は $\mu_d$ の分岐の作用を巻数の剰余に対応させ、補空間の $SH^*$ と同型な次数付き環を得る。中心の圏同値から誘導されることは未証明。
- **列の高次積と貼り合わせ。** [定理14.9](papers/sections/compact-chain-formality.tex) では球面と線束の各列で、中心と形式円板にわたる $A_\infty$ 準同値を得た。[定理14.10・系14.11](papers/sections/compact-chain-mixed.tex) は絶対側とB側で旧部分と一列の混合射を両端を経由する導来テンソル積で計算する。貼り合わせには両端上の準同値の両立を要する。
- **二次切断の鏡の生成代数。** [定理14.4](papers/sections/compact-cap-window.tex) は十組の捻りと旧対象による生成を与える。[定理14.12・系14.13](papers/sections/compact-cap-algebra.tex) は44線束の導来自己射代数を旧全空間上の行列代数で与え、異なる三つの中間対象で平滑化の一次類を検出する。A側での十組の同時実現は未解決。
- **球面の整数格子。** [定理14.14](papers/sections/compact-sphere-span.tex) では切断を動かした旧256球面が張る $H_3(X\setminus D;\mathbb Z)$ の部分群の商を $\mathbb Z/d$ と決定した。二次切断では85球面を追加して有理基底を取れる。これだけで圏の生成は従わない。
- **二次切断の十列をどこまで比較できるか。** [定理14.19](papers/sections/compact-endpoint-trace.tex) はGanatraのtraceを使い、旧同値で両端の対象が対応すれば一列を貼り合わせられることを示す。[定理14.20](papers/sections/compact-sphere-tree.tex) では21球面を構成し、共通始点と十個の中間対象で全二項積を合わせた。一方、[補題14.21・命題14.22](papers/sections/compact-endpoint-obstruction.tex) により、共通の二切断と対数等の条件下では旧終点を含む同時比較は不可能である。
- **全次数の鏡の生成代数。** [定理15.1](papers/sections/compact-root-tilting.tex) で、積を固定した旧成分の根と半安定細分の導来同値を指標ごとの線束で与えた。[定理15.5・系15.6](papers/sections/compact-root-windows.tex) は中心と法 $s^n$ の射と積を旧成分上で計算する。生成に使う線束は奇数 $d$ で $4d^3$ 個、偶数で高々 $6d^3$ 個でよい。
- **全忠実な像からの延長。** [定理15.8](papers/sections/compact-root-windows.tex) では、五次の高次切断で旧球面族を含む鏡のperfect圏の全忠実な像を仮定する。旧球面の鏡側の変形が初めて非自明になる次数を $k$ とすると、基底変更の位数は $d/k$。旧比較を保つ指定模型では $\psi(q)^d=\psi_H(q^d)$ となる。この像の構成が未解決である。
- **中心での有限判定。** [定理16.6・命題16.10・系16.11](papers/sections/compact-root-ladder.tex) は、五次の高次切断で、各非零指標の八つの捻りに対応する同変な球面の複体を仮定し、旧部分の四つの負の捻りからの射、指標、自己射と前向きの射の次数・次元、二項積から全忠実関手を構成する。旧比較を保つ像は直交直和因子となり、全ての実際の球面を含む。二次切断での80ラベルの構成は未証明である。[旧部分を通る合成](papers/sections/compact-root-defect.tex) と [指標ごとの関手からの別判定](papers/sections/compact-root-kernel.tex) では、旧部分への制限だけで混合射を決定できない理由も示した。
- **全忠実性から補空間のHMSへ。** [定理18.6・系18.8](papers/sections/compact-proper-generation.tex) により、五次の滑らかな次数 $d\ge2$ の切断で旧比較を保つ全忠実関手 $J\colon\operatorname{Perf}(Y_d)\to D^\pi\mathcal F_{\rm ex}(X\setminus D)$ があれば、その像は全体を生成し、wrapped圏も $D^b_{\rm coh}(Y_d)$ に同定できる。[命題18.7](papers/sections/compact-proper-cover.tex) は完全交叉の被覆から各cocoreに次数 $2d$ の射を作る。第5節の円筒の比較を二球面に使い、直交因子を除く。仮定した $J$ の構成が残る。
- **球面による生成と小相対圏。** [主稿第23節](papers/sections/compact-lift-generation.tex) は、五次三次元多様体の滑らかな次数 $d\ge2$ の切断で、中心のHMSを仮定せずに右proper部分が埋め込み型compact exact三球面でsplit生成されることを示す。[節点の消滅円板](papers/sections/compact-lift-inner.tex) と [巡回被覆上の射影](papers/sections/compact-lift-pencil.tex) を [共通のWeinstein模型](papers/sections/compact-lift-lefschetz.tex) で比較する。定理23.9は実際の小相対圏を $\mathbb C[[q]]$ 上で生成し、球面上で絶対側の交点数模型と全次数まで比較する。鏡の全空間との同値には旧比較を保つ中心の全忠実関手を仮定する。
- **旧部分と一列の貼り合わせ。** [定理25.14](papers/sections/compact-marked-chain.tex) は五次の任意の $d\ge2$ で、旧部分と指定した $d+1$ 本の線束の一列を、生成球面と一列の球面に対応させる。中心での像は真部分圏である。小相対模型と絶対側の交点数模型をそれぞれ形式円板上で比較し、一般ファイバーで全体を生成する。旧比較は列ごとに選ぶ。
- **旧消滅円板の像。** [商の固定点と例外因子](papers/sections/compact-point-component.tex) を同定し、[球面捻り](papers/sections/compact-component-twists.tex) により [二次の一つの指定](papers/sections/compact-single-root.tex) を両端と両重み込みで実現した。[節点を回る移送](papers/sections/compact-meridian-action.tex) と [五乗根の回転](papers/sections/compact-rotation-action.tex) を [二次切断に持ち上げ](papers/sections/compact-pair-loops.tex)、一つの旧比較で [固定点に台を持つ21875個の商とその核](papers/sections/compact-point-ideals.tex) を実現した。この有限族の特異圏のEuler対の絶対値は高々二であり、同じ根指標の異なる二つの高さには足りない。
- **特異圏の整数群での同時実現。** 五次の超平面切断で、旧特異圏の $K_0$ は階数52・行列式5の偶格子となる。[定理26.3](papers/sections/compact-point-reflections.tex) は点の反射の積により平方二の全ての類を一つの軌道として得る。[定理26.5・系26.6](papers/sections/compact-point-heights.tex) では一つのループが線束による捻りと同じ整数作用を持ち、二次切断の十指標と全ての高さで両重みの類が所定の類に一致する。[定理26.8・命題26.9](papers/sections/compact-point-detection.tex) は四次の積による同型判定と、整数類が一致しても特異圏で非同型となる消滅円板の例を与える。
- **二次切断での特異圏の対象の同時実現。** [星状細分](papers/sections/compact-star-fan.tex) で論文IIと異なる解消を選ぶ。[定理27.10・27.12](papers/sections/compact-star-transport.tex) で十指標と八つの高さの全てに対し、同じ旧比較で特異圏の二つの重みを同定する。二回のconeで補正すると有界連接圏で指定した層を得て、自己射は三次元球面のコホモロジーとなる。[定理27.13](papers/sections/compact-star-mixed.tex) では残る条件を旧部分による商での700組の射の消滅に帰着する。前向きには正次数、逆向きには四次以上、隣り合う100組ではさらに逆向きの三次が対象である。これらの条件は未証明。
- **完成円板からの混合射。** [定理28.5](papers/sections/compact-outer-complex.tex) は商の両向きの最高次数を、完成円板から三項複体への射の両端の次数で表す。[定理28.7](papers/sections/compact-outer-test.tex) で700組の条件を210組での零次への集中と90組での次数 $-2$ 以下の消滅に帰着した。[定理28.9](papers/sections/compact-outer-height.tex) では二次切断の交叉数と高さの移送の必要条件を得た。[定理28.10](papers/sections/compact-outer-monodromy.tex) は全700組が同時に失敗する持ち上げを与える。
- **全ての高さでの交叉の実現。** [定理29.5](papers/sections/compact-deck-group.tex) で二次切断の反不変格子に働く群を決定した。[定理29.7](papers/sections/compact-deck-height.tex) では十分正な線束を四乗し、十指標に共通の一つの移送で全ての高さの境界交叉を実現した。[系29.8](papers/sections/compact-deck-excess.tex) はこれらの交叉を全て保っても消滅を破れることを示す。
- **旧部分への制限による判定。** [定理29.9と系29.10](papers/sections/compact-deck-test.tex) で、補正前の球面と始点ごとに一つの旧perfect対象を使う判定と、全700組のFloer次数ごとの次元の必要条件を得た。条件を満たす移送の構成と実際の制限写像の計算は残る。
- **重み別Euler数と三次差分。** [第30節](papers/sections/compact-shear-section.tex) では境界作用を保つループを用い、[高さ零の45組の交叉を消去](papers/sections/compact-shear-parity.tex) した。[定理30.12](papers/sections/compact-shear-height.tex) により、高さの線束をさらに共通の正冪に替えると、全100組と任意の高さの差について、補正後の二つの重みのEuler数と三次差分を同時に実現できる。同じ指標の間では重み一のEuler数は零となる。この冪は平滑化の基底変更とは別であり、射の消滅とコンパクトHMSへの延長は未解決である。
- **混合射の判定を210組に絞る。** 高さ零の十対象を固定し、式(191)を満たす十分高い冪を選ぶ。[定理31.4](papers/sections/compact-chow-test.tex) では新しい高さの差が一と二の全指標対、三の同一指標で、円板から三項複体への射が零次に集中すれば足りる。証明は [三切断の族の行列式](papers/sections/compact-chow-family.tex) による。高さ零には [別の必要条件](papers/sections/compact-chow-disk.tex) があり、[命題31.7](papers/sections/compact-chow-table.tex) で全90組の予測値を決めた。指標 $12$ から $34$ では二次だけに13次元、逆向きには零次だけに13次元が必要である。210組の集中を満たす移送はまだ構成できていない。
- **補正を使わない高さ零の十球面。** [定理31.10](papers/sections/compact-window-sphere.tex) で旧部分への制限と旧端点を指定した。[命題31.11](papers/sections/compact-window-pair.tex) により高さ零の式(192)は、異なる二球面間のFloer群の総次元が2であることと同値である。指標 $12,34$ では対応する完成円板どうしの直交と同値であり、実際に直交を満たす持ち上げの存在は未解決である。
- **wrapped対象を使う別の判定。** [主稿第22節](papers/sections/compact-meridian-lifts.tex) は、[固有部分の変形](papers/sections/compact-proper-deformation.tex) を構成し、同変な中心の比較を80個のwrapped対象間の次数二までの条件に帰着する。[鏡側](papers/sections/compact-lift-mirror.tex) ではその条件を満たす層を指定できる。[一円板の幾何的な実現](papers/sections/compact-lift-geometric.tex) と [超平面の一円板の像](papers/sections/compact-thimble-skyscraper.tex) を得たが、式(78)を満たすwrapped対象の同時実現は未証明。
- **中心の整数群。** [主稿第24節](papers/sections/compact-root-grothendieck.tex) は $G_0(Y_d)$ が階数 $201+50d+5d^3$ の自由アーベル群であること、同変perfect複体の忘却後のEuler対とcocoreによる球面への評価が共通の指数 $d$ を持つことを示す。
- **各重みを指定した固有対象。** [主稿第19節](papers/sections/compact-meridian.tex) では五次三次元多様体で、[巻数一の作用](papers/sections/compact-meridian-period.tex) による局所化が固有部分による商のHochschild環を与える。滑らかな次数 $d\ge2$ の切断では、[旧wrapped圏の整数基底](papers/sections/compact-meridian-basis.tex) と巡回被覆上の制限から、全ての根線束の旧加群を各重み込みで右proper対象により実現する。二次では一つの持ち上げから得る対象の球面性を次数二までの自己射で判定する。球面での生成は第23節で従う。各候補の射の条件は別に必要である。
- **特異圏での補正。** [定理20.7・系20.8](papers/sections/compact-singular-replacement.tex) は、二次切断の一列で一方の重みが旧特異圏で一致すれば、旧対象との二回のconeで球面性を保ち旧加群を指定できることを示す。[一つの消滅円板](papers/sections/compact-thimble-branch.tex) と交わる旧球面からもその一列を作れる。一方、[定理20.4](papers/sections/compact-tube-orthogonal.tex) により十枝の木の旧端点を一つの旧比較で所定の線束に移せるのは高々四枝である。
- **巡回被覆。** [非恒等元で捻った対角](papers/sections/compact-character-fixed.tex) の射は三次に集中し、次元は $200+50d+5d^3$。[指標別交叉形式](papers/sections/compact-character-lattice.tex) の余核は二次では $(\mathbb Z/2)^{136}$ になる。
- **端点と移送。** [定理17.1・系17.2](papers/sections/compact-tube-form.tex) は、超平面で中心に台を持つ複体間の射の交代長から原始交叉形式の負と整数格子を得る。[定理17.7・系17.8](papers/sections/compact-double-transport.tex) は、二次切断の二重被覆で一つの中間球面の移送差が有理係数で旧部分の直交補84次元を張ることを示し、十枝を別々に移送した際の指標別Euler数を計算する。
- **六対象による判定。** 合成行列は五次で $5\times8$、二重八次で $6\times13$。余核が $\mathbb C[[q]]/(\psi)$ となるので、一般点で全射なら平滑化へ進める。[検算](verification/verify_fermat_smoothing.py) はB側の全極大小行列式を確認する。相対Floer積自体の計算は残る。[命題3.11](papers/sections/compact-generation-example.tex) は特殊fiberでの生成だけでは足りない理由を示す別のSNC例である。
- **五次の中心の選別。** 通常のスキームとして五つの座標超平面を合わせただけでは一次変形が少なくとも105方向あり、滑らかな五次と超平面切断に必要な1方向と矛盾する。有限群商・半安定化後の中心は対象外である。
- **三次元相対HMSの最初の部品。** $Y=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,x_1+x_2+x_3=0\}$、$D$ は四座標平面のstrict transformの和。境界の整数格子から $H^2(D;\mathbb Z)\simeq\mathbb Z(0)\oplus\mathbb Z(-1)^2$ の分裂を確認し、Hacking–KeatingのTheorems 2.22, 2.52による境界HMSを適用できる。入力となる開部分 $U=Y\setminus D\simeq\{uv=1+x+y\}\subset\mathbb A^2\times\mathbb G_m^2$ の開鏡は既知で、$M=\{(a,b,c,t)\in\mathbb A^3\times\mathbb G_m:abc=1+t\}\simeq\mathbb A^3\setminus\{abc=1\}$。[Gammage, arXiv:2105.12863v2](https://arxiv.org/abs/2105.12863v2), Theorem 1.2のstable polarizationのもとで $\mathcal W(M)\simeq\operatorname{Coh}(U)$ を得る。
- **先行研究から絞った相対構成。** 既知のtoric／clusterの相対HMSには、全境界pushforwardとstop removalまで含むものがある。候補 $W=a+b+c+(abc-1)^{-1}$ も、$T_M=\{ab\ne0\}$ 上で $z=(abc-1)^{-1}$ とすると標準toric LG多項式 $a+b+z+(ab)^{-1}+(abz)^{-1}$ に一致する。残る課題は $T_M\subset M$ の部分コンパクト化と指定した四成分境界を比較し、境界鏡の幾何実現・cup–$i_*$・全strata・指定 $X\setminus H$ の同定を証明すること。この対を直ちに扱う完成定理は今回の調査では確認できなかったが、新規性の確定とはしない。[先行研究調査](research/literature-review.md) に定理・仮定・版・適用限界をまとめる。
- **正則fiberと積分消滅格子。** $F_s$をK3から19本の有理曲線を除く模型として記述し、境界格子の原始性、$\pi_1(F_s)=\mathbb Z$, $H_2(F_s)=\mathbb Z^7$を証明した。HK境界鏡も同じ基本群・整数ホモロジーを持つ。torus fiberとの相対整数MHSは不変であり、実際の包含が消滅格子の等長同型 $K_T\simeq K\simeq\langle0\rangle\oplus U\oplus\left(\begin{smallmatrix}0&3\\3&4\end{smallmatrix}\right)$ を与える（格子の $U$ は双曲平面）。六消滅サイクルはrank5・原始関係一つ。B側では境界restrictionの核が六線束基底の点関係 $(-1,1,2,-2,-1,1)$ で生成され、その像の負のEuler格子が $K$ と抽象的に一致する。順序付きvanishing basisやHMS関手の同定は未証明である。
- **六thimbleをトーラス内へ置く完全な接続。** 相対SNC解消によるcomplete exact transportに加え、閉埋込み $(a,b,W,abc,(abc)a,(abc)b,(abc)c)$ から二因子 $a=0,b=0$ を保つcomplete finite-type構造を構成した。この模型では全六thimbleとvanishing sphereが $T_M$ 内にあり、各々に $a,b,z$ のsmooth logarithmを選べる。対称な模型では $S_3$ が各sphereを保ち、$C_3$ に対するgrading・spinを整合できる。ただし二因子保存模型と対称模型は別の選択であり、標準toric primitiveや指定stopとの比較は未完成である。
- **B側の比較代数と境界の非形式性。** $s_\tau=uyz(ev-\tau(y+z))$ はtoric五成分境界を指定四成分境界へ移す。六直線束のfull strong collectionから16矢・14関係・84次元の代数 $A$ を得る。境界Koszul dg模型の一つのdual入力を持つ $m_4$ のbar類は $s_\tau\in\operatorname{Ext}^3_{A^e}(A^\vee,A)\simeq H^0(-K_V)=\mathbb C^{30}$ で、非零切断では非formalである。Seidelの一意性定理により、固定した $A,P=A^\vee[-3]$ 上の全高次構造はsection classで標識を保つ同型まで決まる。canonicalなCY構造や標識を忘れた圏の分類は含まない。[相対模型の証明ノート](research/relative-threefold-model.tex) が再開先であり、既知のK3格子鏡対称性はDHKOPの成果と区別する。
- **境界の三軌道と単元格子。** [定理13.1・系13.3](research/sections/relative-open-recognition.tex) は補空間が $U$ となる反標準境界を、被約性・SNCを仮定せず三軌道に分類する。全て被約、うち二軌道がSNC。[定理21.1](research/sections/relative-torus-characters.tex) ではcompact exactトーラスの局所系から開鏡の単元格子を座標和零平面に同定した。非自明な三巡回作用が境界まで延びれば指定軌道が決まる。
- **停止付き圏からの条件付き復元。** [定理22.1・系22.2–3](research/sections/relative-cup-recognition.tex) は停止付き圏が $\operatorname{Perf}(V)$ で、fiberのCY双対、cupの随伴とtwist、巡回作用付きの商が指定条件を満たすとき、反標準切断、cap像の生成する $\operatorname{Perf}(D)$、cupと整合する全fiber圏から $\operatorname{Coh}(D)$ への関手を復元する。全忠実性は反復cotwistの消滅と同値。実際のstopへの適用、消滅と本質的全射性は未証明。
- **open HMSの生成元を実際のthimbleとして認識。** $L_+=\{a,b,c>0,\ abc>1\}$ は、$r^3-r-1=0$ の正根の臨界点から正実rayへ延びるthimbleである。log座標でのproper strict convexityによって証明した。Abouzaid–Sylvanの正実生成元と一致し、既知open HMSで $\mathcal O_U$ に対応する。六対象全体やcompact側の $\mathcal O_V$、cup関手の対応はこの結果に含まない。
- **三巡回対称性による二係数消滅。** 正交叉重みを持つdirected代数は二係数 $c_a,c_b$ の84次元PBW模型に分類される。固定被覆 $3t+(t^3-1)^{-1}$ のdouble-star経路を構成し、通常のgeneric Floer dataとcontinuationを使う固定点trace公式を証明した。同じ経路のdirected cohomology代数が対象を保ってこのPBW型に同定されれば、四つのHomの次元 $(2,1,2,4)$ とtrace $(2,1,2,1)$ が **$c_a=c_b=0$ を強制する**。これは条件付き剛性定理である。同じ経路でのtoric対象・順序・grading・Cox重みの同定、交叉重み付き平坦模型、対称なcompact coreへの特殊化・brane移送の三入力は未証明。停止付き圏の生成と商の比較はさらに必要となる。
- **曲線blow-upの相対的なB側公式。** smooth curveがSNC反標準境界の一成分に含まれ、二重曲線と横断し三重点を避ける場合に、ambient pullbackと境界pushforwardの差をOrlov成分で表す自然な三角を証明した。境界切断の変換は法方向の一次jetで決まり、全surface/curve/point strataへのrestrictionも記述した。種数やtiltingの仮定は不要である。最初の例では、六線束を $\mathbb P^3$ の四対象と曲線由来の二つのconeへ明示的に変換し、点関係を $(-1,3,-3,1,0,0)$ にした。これらは既知のOrlov・Koszul公式の具体化であり、鏡側のsurgeryは未構成である。
- **切断の変形と圏のKodaira–Spencer。** 任意の非零反標準切断に対し、$\kappa_s:H^0(-K_V)\to\operatorname{HH}^2(B_s)$ の核は $\mathbb Cs+\{\mathcal L_\xi s:\xi\in H^0(T_V)\}$。切断族の像の次元はtoric境界で21、指定四成分境界で19、滑らかなK3境界で18となる。後者は $H|_S,F|_S$ を固定する幾何的変形に一致する。これらは**族の像の次元**であり、$\operatorname{HH}^2$ 全体の次元や全非可換変形のunobstructednessを主張しない。
- **引用の訂正と最新結果。** Gammageのopen HMSは [2026 Corrigendum](https://doi.org/10.1112/blms.70463) と組で使用し、Abouzaid–Sylvan Theorem 1.2も独立入力とする。Gammage–Leは旧§5を削除したv5を参照する。 Sheridan–Smith／GHHPSのrelative HMSの旧基礎条件はGanatra–Sheridan, arXiv:2511.04498とその前提文献による解消を反映する。2026年のHlavinka、Hu–Shende、Koževnikov、Bai–Haney、Abouzaid–Groman–Varolgunesのpreprintを含め、既知定理・追加仮定・予想・進行中の構想を区別する。
- **五次模型への接続。** 既存稿の五つの三次元成分・十個の二重曲面・十個の三重曲線・五つの四重点を持つ鏡中心を、具体的な貼り合わせの試験例にする。weighted graphによる曲線中心blowupとの同定は未証明である。その相対図式を完成させ、BP型を越える対象へ広げることを次の優先課題とする。

- **全次元の復元。** $K_X\simeq\mathcal O_X$、$\dim_\mathbb C X=n\ge2$、$D$ が滑らかな豊富因子のとき、既知のFloer理論を入力として任意係数のlog退化を導く。標数零の次数付きHochschild cup環から、非零socleの次数により $n$ を、その後有限個の次数の次元により $X,D$ の全Betti数を復元する。
- **CY4での整数による偏極数値の復元。** 一つの滑らかな $(2,2,4)$ 型超曲面上に、標数零の加法的 $SH$ が同じでHilbert多項式が異なる原始偏極の組を無限個構成する。この超曲面上の全ての正のmultidegree $(a,b,c)$ について、原始性を仮定せず、$\operatorname{Tors}SH^6$ の抽象有限群と $\operatorname{rank}SH^5$ だけから $c$ と非順序対 $\{a,b\}$、従って偏極Hilbert多項式を復元する。非原始の場合のfiltration拡大はPSS積による明示的なsectionで分裂させる。winding filtrationの標識は不要である。
- **有限標数の圏の非同値。** 上の組 $L_k=(1,7k-1,1)$、$M_k=(3k-2,6,1)$ は、標数三では $k\ge2$、$k\not\equiv1\pmod3$ の全てでHochschild次元が異なる。従って整数次数付き・体線型のenhanced Morita同値は存在しない。$k=2$ の $\mathrm{HH}^5$ 次元は $5256$ と $5257$。体係数closed–open同型の任意標数への適用を一次資料で確認した。この族の整数Floer複体では、任意に高い頁で初めて非零になる三進Bocksteinも実現する。複素係数の圏の比較は未解決である。
- **幾何模型とモノドロミー。** 重み付きFermat CY3の鏡模型、有限商・Kummer変更、SNCスキーム／スタックの障害を保持する。全次元の最高モノドロミーの最小値について、最高cycleの支持の等号剛性を示す。双対複体全体の剛性には別途閉PL多様体の仮定を置く。

一般定理の初出性は文献照合を継続して確認する。既存原稿の証明をすべて今回再検証したわけではない。証明本文の存在、独立点検、計算、組版、GitHub反映は [検証状態](research/verification.md) で区別する。

## 原稿とノート

| ファイル | 役割 |
| --- | --- |
| [papers/divisor-complement-hms.tex](papers/divisor-complement-hms.tex) | **本文のある主たる公表用原稿。不変量と一変数平滑化への延長判定、二例の小相対圏と有限族の絶対圏の非分岐延長。** 全次元のlog退化・Betti数・socle、CY4の全正multidegreeの整数復元、標数三の圏の非同値、高次Bocksteinを保持する。三次元相対HMSの完成稿ではない。 |
| [papers/hochschild-polarization.tex](papers/hochschild-polarization.tex) | 論文I。CY3のHochschild環・BV構造と、整数・有理・実係数での偏極復元、複素係数で失われる情報。 |
| [papers/fermat-mirror-models.tex](papers/fermat-mirror-models.tex) | 論文II。具体的なFermat鏡の幾何、fan、基底変更、整数モノドロミーと全次元の等号剛性。五次の既存模型を相対HMSと貼り合わせの試験に使う。 |
| [papers/integral-mirror.tex](papers/integral-mirror.tex) | 論文III。整数五次鏡、ordinary Hochschild／Connes、高次mixed作用、文字格子、整数巡回群と残る比較問題。 |
| [research/literature-review.md](research/literature-review.md) | 三次元の相対HMS・gluingについての一次資料調査。定理・版・適用範囲と、今回の幾何に残る比較。 |
| [research/notes.md](research/notes.md) | 記法、主張の所在、現行の未知量をまとめたノートの入口。「三次元の相対HMSと貼り合わせ」が主目標の再開先。 |
| [research/relative-threefold-model.tex](research/relative-threefold-model.tex) | 主目標の証明ノート。K3開fiber・積分消滅格子・exact Lefschetz幾何・境界高次構造に加え、Orlovの具体的生成元、曲線blow-upの相対公式、切断族のKS核、二因子保存接続、正実生成元、固定被覆と巡回traceによる条件付きPBW剛性。 |
| [research/research-notes.tex](research/research-notes.tex) | 論文外の有用な計算・反例・障害・未構成の比較を保持する研究ノート。 |
| [research/verification.md](research/verification.md) | 一次資料・証明点検・実行・組版・保存の実際の確認範囲。 |
| [verification/README.md](verification/README.md) | 検算コード、必要な証明書、依存関係、再現手順。 |

次はdouble-star経路での三Floer入力により停止付き圏の生成元を同定し、巡回作用を保ったstop removalと反復cotwistを調べる。大域側では五次の変更済み中心のstrataと平滑化方向、有限生成族の実現を検証する。局所の反標準切断と三次元中心の平滑化変数を区別する。

## LuaLaTeXによる組版

TeX LiveのLuaLaTeX、LuaTeX-ja、latexmkと日本語フォントを用いる。フォントは **Harano Aji** を優先し、利用できない環境では **Noto Serif CJK JP / Noto Sans CJK JP / Noto Sans Mono CJK JP** を用いる。原稿は日本語LuaLaTeXであり、組版設定とVS CodeのLaTeX Workshop設定を収録している。

リポジトリ直下で次を実行すると、四論文と二研究ノートの六つを組版する。

```sh
latexmk -norc -r .latexmkrc
```

主稿だけを組版するときは対象を指定する。

```sh
latexmk -norc -r .latexmkrc papers/divisor-complement-hms.tex
latexmk -norc -r .latexmkrc research/relative-threefold-model.tex
```

PDF・SyncTeX・中間生成物は `build/` に出力する。PDFと組版生成物はGitで追跡せず、本文・分割ソース・文献・必要な入力を保持する。

## 計算の再現

Python 3.10以降と `sympy==1.14.0` を用いる。assertを有効にした通常実行が必要である。

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/run_checks.py --suite new_math
python3 verification/run_checks.py --suite relative_model
python3 verification/run_checks.py --suite smoothing
python3 verification/run_checks.py --suite restart
python3 verification/run_checks.py --suite all
```

`new_math` はCY4の厳密多項式・一般偏極復元・有限標数の3本、`restart` は整数巡回・文字格子などの8本、`relative_model` は境界格子・Orlov生成元・切断変形・PBW比較・巡回対称性の5本、`smoothing` は六対象の合成、射影の障害、座標因子での次数条件、対角と生成、絶対圏の順序付き比較、細分と指標、列の形式性と混合射、端点の交叉、根線束、合成の余錐、完全交叉の被覆、旧端点の直交、指標別交叉、持ち上げ、整数生成元、固定点の商、特異圏の整数格子、星状細分、外側の三項複体、二重被覆の高さ、重み別Euler数、三切断の検算22本、`all` は計97本である。suite間には重複がある。実行入口はソースと必要な証明書を `build/verification/<suite>/` へ写し、そこで結果と終了コードを生成する。登録数と実際に確認した成功件数は区別し、現在の実行成否は [検証状態](research/verification.md) に記す。

現行資料だけから再開できる構成とし、旧bundleや過去の会話を取得する必要はない。保存・hub更新・並行作業の扱いは [AGENTS.md](AGENTS.md) に従う。
