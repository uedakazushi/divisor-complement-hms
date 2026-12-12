# 因子補空間のHMS・圏論的復元・整数構造

2026-12-12 / v0.5

## 研究固有の目標

[Lekili–Ueda, arXiv:2111.06541](https://arxiv.org/abs/2111.06541) の二次元の因子補空間HMSを三次元へ拡張する。滑らかなCalabi–Yau三次元多様体 $X$ と滑らかな豊富因子 $H$ に対し、補空間 $X\setminus H$ のwrapped／compact Fukaya圏を、適切な最大退化の中心 $Y_0$ のcoherent／perfect圏と比較することが研究の主目標である。

**当面の中心課題は、射影的なlog Calabi–Yau三次元対の指定された最大正規交叉境界について、既知のtoric／cluster相対HMSを移す具体的な比較定理を構成することである。** その後、部品と全strataを実際のWeinstein sectorとして貼り合わせ、得られた空間を指定した $X\setminus H$ と同定する。Hacking–Keatingの二次元の構成は手本となるが、相対HMS・全strata・貼り合わせという構想そのものを新規成果としない。Gammage–Jeffsのtoric boundary、Hlavinkaのcluster model、GPSとGaitsgory–Rozenblyumのdescentは既知入力である。境界はHK25 §2のmaximal NC CY surfaceを用い、双対複体が $S^2$ の場合も各境界自身にKulikovのd-semistabilityを追加要求しない。

最初の対象は $V=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,\ x_1+x_2+x_3=0\}$、$D$ を四座標平面のstrict transformの和とする対である。$U=V\setminus D\simeq\{uv=1+x+y\}\subset\mathbb A^2\times\mathbb G_m^2$ の開鏡は既知で、$M=X_{2,1}\simeq\mathbb A^3\setminus\{abc=1\}$、$\mathcal W(M)\simeq\operatorname{Coh}(U)$。Gammage, arXiv:2105.12863v2, Theorem 1.2は [2026年の訂正文](https://doi.org/10.1112/blms.70463) と組で使用する。Abouzaid–Sylvan, arXiv:2107.05068, Theorem 1.2も独立した入力であり、grading・Liouville構造・境界関手の同定は別に照合する。

[Argüz, arXiv:2109.08664v3](https://arxiv.org/abs/2109.08664v3), §5, equation (5.2)の $d=1$・曲線パラメータ1への特殊化も同じ開鏡を与える。theta和 $W=a+b+c+(abc-1)^{-1}$ は、$T_M=\{ab\ne0\}$ 上で $z=(abc-1)^{-1}$ とすると $a+b+z+(ab)^{-1}+(abz)^{-1}$ となり、既知の線blowupのtoric LG多項式そのものである。**対象となる相対問題は、このトーラス模型から $M$ への部分コンパクト化と、非トーリックな四成分境界 $D$ の比較である。** ファイバーには交わる二本の $\mathbb A^1$ が加わるため、単なる座標変換として扱わない。

正則ファイバーの具体的な幾何は [相対三次元模型ノート](research/relative-threefold-model.tex) に証明をまとめた。$F_s$ は $3A_2+3A_3$ を持つ四次曲面のK3解消から19本の有理曲線を除いたもので、境界のrank18格子は整数 $H^2$ に原始的、判別群は $\mathbb Z/9$。全正則値で $H_1(F_s;\mathbb Z)=\mathbb Z$, $H_2(F_s;\mathbb Z)=\mathbb Z^7$、HK境界鏡にも同じ整数ホモロジーを得た。$T_M$ のfiberではそれぞれ $\mathbb Z^3,\mathbb Z^8$ となるが、相対整数コホモロジー・MHS・monodromyは包含で同型となる。境界の同時解消で有限の追加topological bifurcationを排除し、六つの消滅サイクルのrank5・一つの原始関係を証明した。B側は $s_\tau=uyz(ev-\tau(y+z))$ でtoric境界から指定境界へ移り、六直線束とboundary Koszul dg模型を固定した。K3の格子鏡対称性はDHKOPの既知結果と比較し、新規発見としない。**Weinstein同定、exact Lefschetz completionの比較、higher productsと相対HMSは未完成である。**

先行研究の版・定理・仮定・比較は [先行研究調査](research/literature-review.md)、具体的な幾何と証明は [研究ノート](research/notes.md#三次元の相対hmsと貼り合わせ) を正本とする。Hlavinka Theorem 4.16はcluster modelの境界全体のpushforwardとstop removalまで扱うが、そのquasi-affine模型に射影的な $V$ はそのまま入らない。Koževnikovのvery affine完全交叉、Bai–Haneyの条件付きintrinsic HMSも、指定した単一の滑らかな豊富因子補空間との同定を自動的には与えない。今回の対を直接扱う完成定理は調査では確認できなかったが、初出性を確定したとはしない。 Sheridan–Smith／GHHPSのrelative HMSの旧基礎条件はGanatra–Sheridan, arXiv:2511.04498とその前提文献により解消されている。MPCS・embeddedness等の幾何的条件と採用するrelative圏の範囲を保ち、古い条件付き表示を現在の未解決事項として残さない。

Brieskorn–Pham型のstack HMSと、五次・二重八次などの具体的な退化模型は既存の出発点として保持する。元の目標に対して残る核心は、これらの特殊模型を越える関手的な部品構成と大域的な貼り合わせである。全次元の復元、CY4の整数による偏極数値の復元、有限標数の非同値は有効な独立成果であり、本文のある主公表稿 [papers/divisor-complement-hms.tex](papers/divisor-complement-hms.tex) に保持する。不変量の計算は鏡およびHMS関手の構成を完了させないため、主たる研究の優先順位は相対HMSへ置く。本研究が目指す指定補空間の一般的な幾何学的HMS、整数HMS、wrapped圏からの混合Hodge実現は未構成である。compact relative Fukaya圏のVSHSについてはGanatra–Sheridanの既知結果と区別する。

## 再開の入口と正本

この方針と [AGENTS.md](AGENTS.md) を最初に読み、[研究ノートの索引](research/notes.md) から着手する証明へ進む。[検証状態](research/verification.md) は、本文の証明・今回の点検・計算・形式証明・組版・保存を区別する正本である。旧bundleや会話の取得は再開条件にしない。

現行ソースの正本は [divisor-complement-hms](https://github.com/uedakazushi/divisor-complement-hms) の `main`。全研究の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

## 主要到達点と確実性

| 内容 | 仮定・範囲と証明の所在 |
| --- | --- |
| 最初のlog CY3対と境界 | $Y=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,x_1+x_2+x_3=0\}$、$D$ は四座標平面のstrict transform。$K_Y+D=0$、境界の双対複体は四面体の境界。整数Picard格子による計算で $H^2(D;\mathbb Z)\simeq\mathbb Z(0)\oplus\mathbb Z(-1)^2$ の分裂を確認。研究ノート「三次元の相対HMSと貼り合わせ」。 |
| 既知の開鏡とopen HMS | $U=X_{1,2}$ に対して $M=X_{2,1}\simeq\mathbb A^3\setminus\{abc=1\}$。Gammage, arXiv:2105.12863v2, Theorem 1.2と2026 Corrigendumのstable polarizationのもとで $\mathcal W(M)\simeq\operatorname{Coh}(U)$。Argüz, arXiv:2109.08664v3, §5, equation (5.2)も同じ開鏡を与える。方程式とopen HMSは既知成果。 |
| 境界の既知HMSと残る相対比較 | Hacking–KeatingのTheorems 2.22, 2.52を境界 $D$ に適用できる。toric／clusterの全境界相対HMSとcategorical descentは既知。今回の対について未構成なのは、既知の $M$ 上で指定境界に対応するstopまたはLG完成、cup–$i_*$対応、境界鏡との幾何的同定、全strataの互換、三次元の貼り合わせ。$W=a+b+c+(abc-1)^{-1}$ はLGポテンシャル候補であり、この相対比較は未証明、新規性も未確認。 |
| 正則fiberと整数境界格子 | `relative-threefold-model.tex` の `prop:k3-boundary`, `thm:primitive`, `thm:fiber-homology`。K3から19成分除去、原始rank18格子、$H_1=\mathbb Z,H_2=\mathbb Z^7$。`prop:hk-homology`でHK構成の同じ整数ホモロジーを確認。Weinstein同定は未証明。 |
| 相対群・vanishing topology | 同ノート `prop:no-finite-infinity`, `thm:relative-comparison`, `cor:vanishing-relation`。有限の追加位相分岐なし、torus-to-M相対整数MHS同型、六消滅サイクルのrank5・一つの原始関係。Floer生成を含まない。 |
| 境界pencilとdg模型 | 同ノート `prop:boundary-pencil`, `prop:tilting`, `prop:boundary-dg`。toric五成分から非toric四成分へのpencil、局所node、84次元tilting代数と境界のKoszul dg模型。graded Ext代数は $A\ltimes A^\vee[-2]$、higher productsは未計算。 |
| 全次元のlog退化 | 滑らかな連結射影 $X$、$K_X\simeq\mathcal O_X$、滑らかな豊富因子、$n\ge2$。任意可換係数環。主稿 `thm:all-dim-log-degeneration`。associated graded環を記述し、全cup分裂は主張しない。 |
| 次元・全Betti数の復元 | 標数零の次数付きHH cup環から次元と $X,D$ の全Betti数を回収。socleは原始中間コホモロジーのベクトル空間。主稿 `thm:all-dim-betti-reconstruction`、`thm:all-dim-socle`、`cor:all-dim-intrinsic-dimension`。 |
| 整数による識別 | $H_1(X;\mathbb Z)=0$ なら $\operatorname{Tors}SH^2=\mathbb Z/\operatorname{div}[D]$。CY4の $H=aA+bB+C$ では $\operatorname{Tors}SH^6=(\mathbb Z/2)^2\oplus\mathbb Z/(8(12ab+2a+2b+1))$。主稿 `cor:all-dim-integral-divisibility`、`prop:cy4-integral-sh-six`。整数HHへの比較は別途必要。 |
| CY4の全正multidegreeの整数復元 | 同一 $(2,2,4)$ 型CY4上の原始偏極の無限族が全標数零SH次元を共有し、Hilbert多項式は異なる。一方、全ての $a,b,c>0$ に対し $\operatorname{Tors}SH^6$ と $\operatorname{rank}SH^5$ だけから $c,\{a,b\}$ とHilbert多項式を復元。非原始偏極の可除度も同じ群から決まり、PSS積で整数拡大を分裂。主稿 `thm:cy4-hilbert-collision`、`thm:cy4-general-integral-reconstruction`。 |
| 有限標数の圏の非同値 | $(a,b,1)$ 族の全標数SH次元を決定。$L_k,M_k$ は標数三・$k\not\equiv1\pmod3$ で全 $j\ge5$ のHH次元に差1を持ち、整数次数付きenhanced Morita同値でない。任意体のclosed–open比較はGanatra/CDRGGの一次資料で確認。主稿 `prop:all-field-closed-open`、`prop:cy4-characteristic-jump`、`cor:cy4-characteristic-three`。 |
| 任意に高いBockstein検出頁 | 同じ族で任意 $e\ge1$ に対し、整数Floer複体の三進Bocksteinが次数5から6で初めて第 $e$ 頁に現れる例を構成。主稿 `prop:cy4-delayed-bockstein`。整数鎖複体の追加構造であり、標数三の圏のみからの復元は未主張。 |
| 最小モノドロミーの剛性 | 射影strictly semistable退化、$\operatorname{rank}N^n=1$。$\kappa=2$ または奇数 $n$ で $\kappa=n+2$ の最高cycleの支持と整数edge全射性。幾何模型論文 `thm:mr-extremal-support`。全複体の同定には連結閉向き付け可能PL多様体仮定。 |
| 既存CY3・整数五次鏡 | 三つの別稿に詳細な証明・例・反例・再現資産を保持。既存67検算を再実行したが、長い一般証明の全件再検証はしていない。個別の仮定・依存は本文と検証記録を確認する。 |

不変量に関する新しい結果は本文に完全な証明を記載し、主要な論理と一次資料の入力を今回点検した。CY4の交叉・Hilbert・Smith計算は独立な方法でも確認した。最初のlog CY3対の幾何と境界格子の確認、既知のopen HMSと境界HMSの適用は、未構成の三次元相対HMSと区別する。**初出性は未確定**であり、外部査読・形式証明器による検証とは区別する。一般の幾何的HMS、全cup/BV同型、圏論的Hodge復元を未証明のまま追加しない。

## 優先課題と具体的な着手方法

1. **明示的fiberと境界関手の相対比較。** まず [相対三次元模型ノート](research/relative-threefold-model.tex) の `sec:remaining` から再開する。四次曲面のrelative SNC解消を基に、正係数のrelative ample境界とuniform Stein exhaustionを選び、compact exact Lefschetz coreと既知open HMSのLiouville模型との比較を完成させる。自然なtorus inclusionは標準primitiveに対してexactでないため、そのままstop removalを適用しない。次にHKのhandlebodyと $F_s$ のWeinstein比較、六つのvanishing cyclesの原始関係とintersection/Floer algebraを計算する。B側の六直線束・Cox乗法・$B_\tau$のKoszul dg模型を比較標的とし、graded Extの一致だけでhigher productsを省略しない。達成基準は $\mathcal W(M,\mathfrak f_D)\simeq\operatorname{Coh}(V)$、cup–$i_*$、stop removal–open restriction、全surface/curve/point strataの自然性である。位相的な無限遠制御は証明済み、symplectic admissibilityと生成は未完という状態を保つ。
2. **実際の五次模型の部品と貼り合わせ。** 論文IIの五次節とfan証明書から、五つの三次元成分・十個の二重曲面・十個の三重曲線・五つの四重点を持つ $\partial\Delta^4$ の図式を抽出する。各成分の境界鏡を整合させ、sectorial descentで貼り、得られたWeinstein多様体を五次超曲面の滑らかな超平面補空間と同定する。座標平面内の四曲線に沿うweighted graph模型との同定は未証明であり、既存の幾何模型の検証と分けて扱う。
3. **Brieskorn–Pham型を越える三次元HMS。** 上の相対構成が扱える曲線中心・boundary修正・貼り合わせを定め、BP型の既知のstack HMSだけに依存しないクラスへ広げる。compact生成、有限群への同変性、grading、normal bundleと高重交叉の整合を確認する。五次・二重八次の模型と最小モノドロミーの剛性は比較に使うが、十次の指定局所模型のcrepant解消射の不存在を全大域Kulikov模型の不存在へ拡張しない。
4. **独立した不変量論文の公表準備。** 全次元復元・CY4整数復元・有限標数非同値の有効な証明と検算を保持し、先行性を照合する。GPのprimitive unitと係数変更、Ganatra/CDRGGの任意標数・spin・gradingの適用は確認済み。非原始境界の退化はGP既知、射影超曲面の超平面補集合のスペクトル分裂はBlakey既知という比較を維持する。複素wrapped圏による $L_k,M_k$ の識別、整数closed–open比較、この補空間の圏論的混合Hodge実現は独立した未解決課題として残す。Hodge側の $(4,1)$ 型 $56k-1,84k-29$ や、最初のcup積が両者で同じであるという障害を保存し、同じrank検査を繰り返さない。
5. **整数五次鏡のactual係数。** 論文III `v21:sec-finite-bar-model`、`v20:sec-finite-windows`、`v21:sec-character-coherence` から、原始markerを保つ有限bar/Koszul SDRで $c_5$ と整数mixed拡張を計算する。通常の二次微分の標的ではmod25を用い、mod5での零を $c_5=0$ の証明にしない。文字作用の一次homotopy補正を保持する。主たる三次元相対HMSの構成を、この独立課題の完了待ちにしない。

## 現行一式と再現

| パス | 役割 |
| --- | --- |
| `papers/divisor-complement-hms.tex` | 本文のある主公表稿。不変量についての独立論文として、全次元復元、CY4の全正multidegreeの整数復元、有限標数の非同値、Bockstein、Hodge情報を保持する。三次元相対HMSの完成稿ではない。 |
| `papers/hochschild-polarization.tex` | 論文I：CY3のHH・BV・偏極・曲率変形。 |
| `papers/fermat-mirror-models.tex` | 論文II：具体的鏡中心・有限商・Kummer・モノドロミー。五次の既存模型を相対HMSと貼り合わせの試験に使う。 |
| `papers/integral-mirror.tex` | 論文III：整数五次鏡・高次巡回・相対変形と自然座標。 |
| `research/relative-threefold-model.tex` | 主目標の証明ノート。K3開fiber・整数格子・相対MHS・HKのhomology・境界pencil・tilting/dg模型・残る比較。 |
| `research/research-notes.tex` | 論文外の有効な計算・反例・障害・着想と辞書。 |
| `research/literature-review.md` | 三次元の相対HMS・境界・貼り合わせの一次資料、版・定理・適用範囲と残る具体的な比較。 |
| `research/notes.md` | 現在の証明と課題の索引。「三次元の相対HMSと貼り合わせ」が主目標の再開先。 |
| `verification/` | 数学的Pythonソース72本（71実行入口＋共用モジュール）、driver、六つのfan証明書。 |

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
