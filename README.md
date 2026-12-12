# divisor-complement-hms

2026-12-12 / v0.3

**最初に [研究方針：00_research_plan.md](00_research_plan.md) を読む。** 現在の目標、主張の確実性、優先する次の課題をそこにまとめる。研究全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。本リポジトリのmainを、因子補空間HMSと圏論的復元に関する現行資料の正本とする。

## 現在の内容

**主目標は [Lekili–Ueda, arXiv:2111.06541](https://arxiv.org/abs/2111.06541) のCY三次元因子補空間への拡張である。** 最大正規交叉Calabi–Yau曲面境界を持つlog CY3対の相対HMSを構成し、境界pushforwardとcup関手、全strataの整合を保って部品を貼り合わせる。得られたWeinstein多様体と所望の豊富因子補空間を同定することまでを目標とする。既に得た不変量の成果は独立した論文として保持し、鏡の構成と相互に検証する。

- **三次元相対HMSの最初の部品。** $Y=\operatorname{Bl}_C\mathbb P^3$、$C=\{x_0=0,x_1+x_2+x_3=0\}$、$D$ は四座標平面のstrict transformの和。境界の整数格子から $H^2(D;\mathbb Z)\simeq\mathbb Z(0)\oplus\mathbb Z(-1)^2$ の分裂を確認し、Hacking–KeatingのTheorems 2.22, 2.52による境界HMSを適用できる。入力となる開部分 $U=Y\setminus D\simeq\{uv=1+x+y\}\subset\mathbb A^2\times\mathbb G_m^2$ の開鏡は既知で、$M=\{(a,b,c,t)\in\mathbb A^3\times\mathbb G_m:abc=1+t\}\simeq\mathbb A^3\setminus\{abc=1\}$。[Gammage, arXiv:2105.12863v2](https://arxiv.org/abs/2105.12863v2), Theorem 1.2のstable polarizationのもとで $\mathcal W(M)\simeq\operatorname{Coh}(U)$ を得る。
- **残る相対構成。** [Argüz, arXiv:2109.08664v3](https://arxiv.org/abs/2109.08664v3), §5, equation (5.2)の $d=1$・曲線パラメータ1への特殊化も上の $M$ を与え、theta和 $W=a+b+c+(abc-1)^{-1}$ がLGポテンシャル候補となる。指定した $D$ に対応するstopまたは適切なLG完成、境界鏡との幾何的同定、cup–$i_*$対応、全strataの互換、大域的な貼り合わせが未解決であり、相対構成の新規性は未確認。再開先は [研究ノート「三次元の相対HMSと貼り合わせ」](research/notes.md#三次元の相対hmsと貼り合わせ)。
- **五次模型への接続。** 既存稿の五つの三次元成分・十個の二重曲面・十個の三重曲線・五つの四重点を持つ鏡中心を、具体的な貼り合わせの試験例にする。weighted graphによる曲線中心blowupとの同定は未証明である。その相対図式を完成させ、BP型を越える対象へ広げることを次の優先課題とする。

- **全次元の復元。** $K_X\simeq\mathcal O_X$、$\dim_\mathbb C X=n\ge2$、$D$ が滑らかな豊富因子のとき、既知のFloer理論を入力として任意係数のlog退化を導く。標数零の次数付きHochschild cup環から、非零socleの次数により $n$ を、その後有限個の次数の次元により $X,D$ の全Betti数を復元する。
- **CY4での整数による偏極数値の復元。** 一つの滑らかな $(2,2,4)$ 型超曲面上に、標数零の加法的 $SH$ が同じでHilbert多項式が異なる原始偏極の組を無限個構成する。この超曲面上の全ての正のmultidegree $(a,b,c)$ について、原始性を仮定せず、$\operatorname{Tors}SH^6$ の抽象有限群と $\operatorname{rank}SH^5$ だけから $c$ と非順序対 $\{a,b\}$、従って偏極Hilbert多項式を復元する。非原始の場合のfiltration拡大はPSS積による明示的なsectionで分裂させる。winding filtrationの標識は不要である。
- **有限標数の圏の非同値。** 上の組 $L_k=(1,7k-1,1)$、$M_k=(3k-2,6,1)$ は、標数三では $k\ge2$、$k\not\equiv1\pmod3$ の全てでHochschild次元が異なる。従って整数次数付き・体線型のenhanced Morita同値は存在しない。$k=2$ の $\mathrm{HH}^5$ 次元は $5256$ と $5257$。体係数closed–open同型の任意標数への適用を一次資料で確認した。この族の整数Floer複体では、任意に高い頁で初めて非零になる三進Bocksteinも実現する。複素係数の圏の比較は未解決である。
- **幾何模型とモノドロミー。** 重み付きFermat CY3の鏡模型、有限商・Kummer変更、SNCスキーム／スタックの障害を保持する。全次元の最高モノドロミーの最小値について、最高cycleの支持の等号剛性を示す。双対複体全体の剛性には別途閉PL多様体の仮定を置く。

一般定理の初出性は文献照合を継続して確認する。既存原稿の証明をすべて今回再検証したわけではない。証明本文の存在、独立点検、計算、組版、GitHub反映は [検証状態](research/verification.md) で区別する。

## 原稿とノート

| ファイル | 役割 |
| --- | --- |
| [papers/divisor-complement-hms.tex](papers/divisor-complement-hms.tex) | **本文のある主たる公表用原稿。不変量についての独立論文。** 全次元のlog退化・Betti数・socle、CY4の全正multidegreeの整数復元、標数三の圏の非同値、高次Bocksteinを保持する。三次元相対HMSの完成稿ではない。 |
| [papers/hochschild-polarization.tex](papers/hochschild-polarization.tex) | 論文I。CY3のHochschild環・BV構造と、整数・有理・実係数での偏極復元、複素係数で失われる情報。 |
| [papers/fermat-mirror-models.tex](papers/fermat-mirror-models.tex) | 論文II。具体的なFermat鏡の幾何、fan、基底変更、整数モノドロミーと全次元の等号剛性。五次の既存模型を相対HMSと貼り合わせの試験に使う。 |
| [papers/integral-mirror.tex](papers/integral-mirror.tex) | 論文III。整数五次鏡、ordinary Hochschild／Connes、高次mixed作用、文字格子、整数巡回群と残る比較問題。 |
| [research/notes.md](research/notes.md) | 記法、主張の所在、現行の未知量をまとめたノートの入口。「三次元の相対HMSと貼り合わせ」が主目標の再開先。 |
| [research/research-notes.tex](research/research-notes.tex) | 論文外の有用な計算・反例・障害・未構成の比較を保持する研究ノート。 |
| [research/verification.md](research/verification.md) | 一次資料・証明点検・実行・組版・保存の実際の確認範囲。 |
| [verification/README.md](verification/README.md) | 検算コード、必要な証明書、依存関係、再現手順。 |

既知の開鏡とopen HMSを起点に、指定境界を伴う三次元相対HMSの構成を最優先とする。境界の既知HMSの適用、相対構造と関手の比較、大域的な貼り合わせを区別する。整数HMS、複素wrapped圏による偏極の識別、五次鏡のactualな係数 $c_5$ などの独立した未解決課題も保持する。詳細な着手方法は研究方針と研究ノート・各原稿に置く。

## LuaLaTeXによる組版

TeX LiveのLuaLaTeX、LuaTeX-ja、latexmkと日本語フォントを用いる。フォントは **Harano Aji** を優先し、利用できない環境では **Noto Serif CJK JP / Noto Sans CJK JP / Noto Sans Mono CJK JP** を用いる。原稿は日本語LuaLaTeXであり、組版設定とVS CodeのLaTeX Workshop設定を収録している。

リポジトリ直下で次を実行すると、四論文と研究ノートの五つを組版する。

```sh
latexmk -norc -r .latexmkrc
```

主稿だけを組版するときは対象を指定する。

```sh
latexmk -norc -r .latexmkrc papers/divisor-complement-hms.tex
```

PDF・SyncTeX・中間生成物は `build/` に出力する。PDFと組版生成物はGitで追跡せず、本文・分割ソース・文献・必要な入力を保持する。

## 計算の再現

Python 3.10以降と `sympy==1.14.0` を用いる。assertを有効にした通常実行が必要である。

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/run_checks.py --suite new_math
python3 verification/run_checks.py --suite restart
python3 verification/run_checks.py --suite all
```

`new_math` はCY4の厳密多項式・一般偏極復元・有限標数の3本、`restart` は整数巡回・文字格子などの8本、`all` は既存67本とCY4の計70本である。suite間には重複がある。実行入口はソースと必要な証明書を `build/verification/<suite>/` へ写し、そこで結果と終了コードを生成する。登録数と実際に確認した成功件数は区別し、現在の実行成否は [検証状態](research/verification.md) に記す。

現行資料だけから再開できる構成とし、旧bundleや過去の会話を取得する必要はない。保存・hub更新・並行作業の扱いは [AGENTS.md](AGENTS.md) に従う。
