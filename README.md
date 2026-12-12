# divisor-complement-hms

2026-12-12 / v0.2

**最初に [研究方針：00_research_plan.md](00_research_plan.md) を読む。** 現在の目標、主張の確実性、優先する次の課題をそこにまとめる。研究全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。本リポジトリのmainを、因子補空間HMSと圏論的復元に関する現行資料の正本とする。

## 現在の内容

滑らかな豊富因子の補空間から、そのコンパクト化と偏極のどの情報を回収できるかを調べる。出発点は [Lekili–Ueda, arXiv:2111.06541](https://arxiv.org/abs/2111.06541) の高次元化であり、具体的な鏡の構成と、HMS同値の構成に依存しない不変量の研究を分担する。

- **全次元の復元。** $K_X\simeq\mathcal O_X$、$\dim_\mathbb C X=n\ge2$、$D$ が滑らかな豊富因子のとき、既知のFloer理論を入力として任意係数のlog退化を導く。標数零の次数付きHochschild cup環から、非零socleの次数により $n$ を、その後有限個の次数の次元により $X,D$ の全Betti数を復元する。
- **CY4での整数による偏極数値の復元。** 一つの滑らかな $(2,2,4)$ 型超曲面上に、標数零の加法的 $SH$ が同じでHilbert多項式が異なる原始偏極の組を無限個構成する。この超曲面上の全ての正のmultidegree $(a,b,c)$ について、原始性を仮定せず、$\operatorname{Tors}SH^6$ の抽象有限群と $\operatorname{rank}SH^5$ だけから $c$ と非順序対 $\{a,b\}$、従って偏極Hilbert多項式を復元する。非原始の場合のfiltration拡大はPSS積による明示的なsectionで分裂させる。winding filtrationの標識は不要である。
- **有限標数の圏の非同値。** 上の組 $L_k=(1,7k-1,1)$、$M_k=(3k-2,6,1)$ は、標数三では $k\ge2$、$k\not\equiv1\pmod3$ の全てでHochschild次元が異なる。従って整数次数付き・体線型のenhanced Morita同値は存在しない。$k=2$ の $\mathrm{HH}^5$ 次元は $5256$ と $5257$。体係数closed–open同型の任意標数への適用を一次資料で確認した。この族の整数Floer複体では、任意に高い頁で初めて非零になる三進Bocksteinも実現する。複素係数の圏の比較は未解決である。
- **幾何模型とモノドロミー。** 重み付きFermat CY3の鏡模型、有限商・Kummer変更、SNCスキーム／スタックの障害を保持する。全次元の最高モノドロミーの最小値について、最高cycleの支持の等号剛性を示す。双対複体全体の剛性には別途閉PL多様体の仮定を置く。

一般定理の初出性は文献照合を継続して確認する。既存原稿の証明をすべて今回再検証したわけではない。証明本文の存在、独立点検、計算、組版、GitHub反映は [検証状態](research/verification.md) で区別する。

## 原稿とノート

| ファイル | 役割 |
| --- | --- |
| [papers/divisor-complement-hms.tex](papers/divisor-complement-hms.tex) | **主たる公表用原稿。** 全次元のlog退化・Betti数・socle、CY4の全正multidegreeの整数復元、標数三の圏の非同値、高次Bockstein。 |
| [papers/hochschild-polarization.tex](papers/hochschild-polarization.tex) | 論文I。CY3のHochschild環・BV構造と、整数・有理・実係数での偏極復元、複素係数で失われる情報。 |
| [papers/fermat-mirror-models.tex](papers/fermat-mirror-models.tex) | 論文II。具体的なFermat鏡の幾何、fan、基底変更、整数モノドロミーと全次元の等号剛性。 |
| [papers/integral-mirror.tex](papers/integral-mirror.tex) | 論文III。整数五次鏡、ordinary Hochschild／Connes、高次mixed作用、文字格子、整数巡回群と残る比較問題。 |
| [research/notes.md](research/notes.md) | 記法、主張の所在、現行の未知量をまとめたノートの入口。 |
| [research/research-notes.tex](research/research-notes.tex) | 論文外の有用な計算・反例・障害・未構成の比較を保持する研究ノート。 |
| [research/verification.md](research/verification.md) | 一次資料・証明点検・実行・組版・保存の実際の確認範囲。 |
| [verification/README.md](verification/README.md) | 検算コード、必要な証明書、依存関係、再現手順。 |

整数HMS、複素wrapped圏による偏極の識別、五次鏡のactualな係数 $c_5$ などは未解決である。詳細な着手方法は研究方針と各原稿に置き、READMEに重複させない。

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
