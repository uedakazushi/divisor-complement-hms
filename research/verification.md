# 現行資料の検証状態

2026-12-12 / v0.1

本書は現行の主張について、何がどの方法で確認されたかを示す。作業履歴や過去の成功ログの集積ではない。数学の方針は [研究方針](../00_research_plan.md)、証明の入口は [研究ノート](notes.md)、計算の再現方法は [verification/README.md](../verification/README.md) を参照する。

## 状態の区別

| 対象 | 現在確認した状態 | この確認に含まれないこと |
| --- | --- | --- |
| 原稿の存在と内容の統合 | 全次元の主稿、三つの独立論文、一つの研究ノートへ、有効な証明・例・反例・必要な再現資産を整理した。 | 長い既存原稿の全証明を今回再検証したこと。 |
| 数学的な証明の点検 | 下記の全次元結果、CY4例、モノドロミーの等号条件について、仮定と論理を点検した。担当と独立性の範囲は各節に記す。 | 外部査読、形式証明、先行性の確定。 |
| 既存計算の実行 | 回収した既存67本と `restart` の8本を実行し、すべて成功した。現在の `all` の登録数は追加CY4を含む68本である。 | 検算が扱わないFloer解析、圏同値、全次数の証明。 |
| 新しいCY4計算 | 独立な有限Chow環・Hilbert計算が一致し、整数 $SH^6$ のGysin列・Smith形・自由拡大も独立に点検した。Smith検算を含む強化版も `new_math` 1/1の実行成功を確認した。 | $SH$ との比較定理を計算機だけで証明すること。 |
| 形式証明器 | 未実施。 | Python・SymPyのassert成功を形式証明として扱わない。 |
| LuaLaTeX組版 | 五原稿のLuaLaTeX・latexmk組版に成功。主稿13頁、幾何模型85頁、論文I 111頁、論文III 125頁、研究ノート83頁。最終ログに未解決の参照・引用、重複ラベル、欠落文字、overfullはない。 | ソースの存在や参照検査だけを組版成功と扱わない。 |
| GitHub mainへの反映 | **未確認：最終コミット・pushとリモート内容の確認待ち。** | ローカルファイルの作成をmainへの保存と扱わない。 |
| research-hubの更新 | **未確認：対象repo保存後の反映確認待ち。** | 対象repoの保存とhub更新を同じ状態として扱わない。 |

## 既存資料の根拠と再検証の限界

実際に取得して内容を確認した移行元は、同名で内容が異なる二つの `cy3_divisor_complement_hms_research_v21.zip` である。

| 資料識別子 | 資料の完全性の確認 |
| --- | --- |
| `libfile_30a3365af9d48191a2ecd5385f0cc5e8` | ZIP全体のCRC検査と、manifestに載る320件すべてのSHA-256照合に成功。 |
| `libfile_fde3_f-87f40d1770d881918ac71202d24cd557_49a37d1227488191afb5740001f38c05` | ZIP全体のCRC検査と、manifestに載る316件すべてのSHA-256照合に成功。 |

一方には文字格子・coherence・Pham比較、他方には一般Schur補題・五を可逆にしたbroad因子・有限bar転送などの固有内容があるため、片方だけで代用していない。現行原稿には両者の有効な内容を統合した。旧ZIP・旧PDF・監査ログを再開に必要なファイルとして収録してはいない。資料の完全性の検査は、そこで述べられた数学の正しさの検査ではない。v22の存在・内容は今回の証拠として用いていない。

回収した原稿には詳細な証明があるが、その全件を今回独立に読み直したわけではない。特に、既存の同変HMS・整数比較・相対生成・高次mixed転送の一般証明を、下記の有限計算の成功から再認証していない。主張を使用する際は本文の仮定と証明依存を確認する。

## 計算の実行範囲

回収した67本を対象とする検算と、その部分集合の再開用8本を実際に実行し、すべて終了コード0で完了した。現在の実行入口は追加CY4を含めて次の構成である。

```sh
python3 verification/run_checks.py --suite restart   # 8本
python3 verification/run_checks.py --suite new_math  # CY4の1本
python3 verification/run_checks.py --suite all       # 既存67本とCY4の計68本
```

`restart` の8本は既存67本の部分集合であり、独立な75種類の検算という意味ではない。CY4のSmith検算を含む強化版は `new_math` 1/1で実行成功した。従って既存67本と新しい1本を確認済みである。現在の登録数68本を一つの `all` 実行で再完走したという報告とは区別する。各suiteの出力は `build/verification/<suite>/summary.json` に生成される。元資料に付属した成功ログの転記ではない。

対象にはfan・格子・Kummer、整数BV・有限Borel、ordinary Hochschild・Connes、文字格子、巡回拡張、有限bar転送の式と証明書が含まれる。回収した68本の数学的ソースのうち `integral_hh_compute.py` は共用計算モジュールであり、実行入口は67本である。新しいCY4の1本はこれとは別に追加した。必要な六つのfan入力証明書を保持し、結果JSONは再生成する。回収ソースのPython構文と、回収した三論文・研究ノートのラベル・参照・引用キーの整合も点検した。新しい主稿と追加節を含む五原稿の最終組版の成否は、上表で別に扱う。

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

[verify_cy4_collision.py](../verification/verify_cy4_collision.py) は厳密多項式恒等式と整数Smith形を扱う。Smith検算を含む強化版全体が `new_math` 1/1で成功し、終了コード0と出力 `build/verification/new_math/cy4_collision_exact.json` のSmith型・例を確認した。独立検算はこのスクリプトの出力の読み替えではなく、別実装の打切りChow計算と直接Hilbert計算による。有限個の $k$ の試行だけを一般式の根拠としていない。

等しいと結論するのは標数零における次数付き加法的 $SH$ と、それに対応するHochschild次元である。その部分は全次元退化定理に依存する。

### 整数 $SH^6$ の識別と拡大の確認

所在は [cy4-enriched-detectors.tex](../papers/sections/cy4-enriched-detectors.tex) の `prop:cy4-integral-sh-six`。証明作成担当とは別の読み手が、次の整数の議論を独立に確認した。

- 整数弱Lefschetzから $H_1(D;\mathbb Z)=0$、$H_2(D;\mathbb Z)=\mathbb Z^3$。普遍係数定理により $H^3(D;\mathbb Z)$ は自由であり、Poincaré双対性により $H^4(D;\mathbb Z)$ は $H^2(D;\mathbb Z)$ の整数双対となる。
- Gysin列は $0\to\operatorname{coker}Q_H\to H^4(S;\mathbb Z)\to H^3(D;\mathbb Z)\to0$ を与える。右端の自由性によりtorsionは余核と一致する。
- 行列 $Q_H$ の成分の最大公約数は2、二次小行列式の最大公約数は4、行列式は $32N$、$N=12ab+2a+2b+1$。従って全ての $a,b\ge1$ でSmith型は $(2,2,8N)$ である。二次小行列式の証明は、16と $4(4b+1)^2$ の最大公約数が4であることによる。
- 全次数六では $H^6(U)=0$ で、正のwindingの項は $H^4(S)t$、$H^2(S)t^2$、$H^0(S)t^3$ だけである。後の二つの商は、それぞれ $\mathbb Z^2$ と $\mathbb Z$ で自由なので加法的拡大は分裂する。これによりassociated gradedのtorsionを、filtrationを忘れた実際の $SH^6$ のtorsionと同定できる。

従って $(\mathbb Z/2)^2\oplus\mathbb Z/(8N)$ という群は、単なるlog頁の観察ではない。$k=2$ の二群の位数 $5920,9888$ も独立に確認した。この結論は整数gradingを保つLiouville同値を排除するが、整数Hochschildへの移送には整数closed–open比較の確認を要する。

`cor:cy4-integral-hilbert` の復元式も別々の読み手が代数的に確認した。この $(a,b,1)$ 族では $d=48ab+8(a+b)$、$e=-96ab-264(a+b)-304$ なので $c_2(X)H^2=(11d-10e-1552)/31$ である。$d=|\operatorname{Tors}SH^6|/8-4$ と $e=8-\dim SH^5(U;\mathbb Q)$ を代入すれば、族内のHilbert多項式が決まる。一般の四次元偏極を復元する定理として扱わない。

同節のBorel不変量は指定した法円周作用を用い、混合Hodge不変量は代数的な構造を用いる。Hodge部分の一次資料は数学担当がDeligne『Théorie de Hodge II』Theorem 3.2.5、Corollary 3.2.13を確認した。これらの幾何的不変量を複素wrapped圏から内在的に回収する比較は未構成であり、複素圏の同値・非同値、全cup–BV環による識別を結論していない。

## 最高モノドロミーの等号条件

所在は [幾何模型論文](../papers/fermat-mirror-models.tex) の `thm:mr-extremal-support` と `cor:mr-manifold-rigidity`。文献担当が [Stewart–Vologodsky, arXiv:1101.0874v4](https://arxiv.org/abs/1101.0874v4) のTheorem 2(c)、Lemma 2.7、§2.2、特に式(2.12)–(2.13)を一次資料で確認した。整数weight spectral sequenceの存在と有理 $E_2$ 退化を区別し、一般の整数edge全射性を仮定していない。最高pairingの単体ごとの係数が1で階乗因子を持たないことも確認範囲に含む。

当該節の作成担当が、大域頂点ラベルを持つ整数cycleの最小二乗ノルムと等号時の面の貼り合わせ、rank-one整数格子の計算、$\kappa=q s^2$ の適用条件を点検した。一般に得られるのは最高cycleの**支持**の同定である。双対複体**全体**を同定する系は、向き付け可能な連結閉PL多様体という追加仮定を明記している。単なるホモトピー球面条件でこの仮定を置き換えていない。

最高pairing自体は既知結果である。そこから得る等号剛性の初出性は未確認であり、形式証明器による確認も行っていない。

## 組版・参照の確認

現行の五原稿を、同梱の `.latexmkrc` を指定するLuaLaTeX・latexmkで組版した。この環境では標準TeX LiveにLuaTeX-ja・Harano Ajiと必要なfont mapを補った実行環境を使用した。これらは組版依存であり、リポジトリ固有の非公開入力ではない。PDFとSyncTeXは `build/` に出力される。VS Codeの設定は同じrecipeを指すが、VS Code UIの操作は今回行っていない。

五原稿をinput展開した802個のラベルについて、重複と参照切れがなく、189件分の各原稿内引用キーにも欠落がないことを静的に確認した（文献は原稿間で重複する）。主稿13頁の全頁と、別稿・ノートの選択頁を画像化して表示を点検した。表示の確認範囲を、数学的証明の再検証範囲と同一視しない。
