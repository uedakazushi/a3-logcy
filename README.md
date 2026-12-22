# 複素アフィン三空間の log Calabi–Yau 開部分

2026-12-22 / v0.11

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy.tex) → [研究ノート](01_research_notes.md) → [文献ノート](02_literature.md)。

滑らかな射影 SNC 対で対数標準束が自明となる開部分を抽象同型で分類する。単元階数二以上、階数一で可約ファイバーを持つ場合、楕円型、一変数について一次の表示を持つ場合、補集合の因子的部分の被約方程式が三次以下の場合を非アフィン型も含めて分類した研究草稿。三次の一覧は[定理18.7](papers/sections/cubic-list.tex)。単元階数一で全 f−a が既約の輪型は、一般ファイバーの第二 Betti 数が三以下なら三次の表に入り、四でも Laurent 型と二直線型で尽くされる。五では [定理28.7](papers/sections/conic-classification.tex) の四型で尽くされる。二重切断を持つ円錐曲線束型は全次数で分類した。[定理29.12](papers/sections/split-rigidity.tex)で分裂トーリック型も全次数で分類した。残るのは第二 Betti 数七から九の節点 del Pezzo 型。正本はこのリポジトリの main。作業時は [AGENTS.md](AGENTS.md) を参照。

## 文献との比較

[Introduction の比較と注意1.1](papers/sections/literature.tex) に、対数多重標準形式、対数標準模型、滑らかな射影 SNC 模型の違い、既知の作用・曲面の同型・三次式の格子と本稿の関係を記した。特に Liu の Markov 三次曲面補空間は厳密性の違いを示す例になる。隣接する曲面分類について Pełka–Raźny の arXiv 第2版の一意性・自己同型群の二記述に対する具体例も示した。本稿の分類はこの二記述を用いない。定理別の対応表と原典のリンク、別証と未照合の範囲は[文献ノート](02_literature.md)にある。

## 原稿の読み方

- [第9節](papers/sections/elliptic-base.tex)で一般ファイバーの境界による二分を導き、[第10節](papers/sections/reconstruction.tex)で楕円型を三次式に戻す。
- [第11節](papers/sections/reduction.tex)から第15節で、一変数について一次の輪型を扱う。[第12節の同型判定](papers/sections/recovery.tex)には根の比を与える整数周期、[第14節](papers/sections/winding.tex)の重根排除には原始トーラス類を用いる。
- [第16節](papers/sections/markov.tex)は一次の変数を持たない Markov 型の二族を扱う。一般ファイバーの格子と消滅サイクルの格子の間の指数が、零ファイバーの特異点の排除に効く。
- [第17節](papers/sections/nodal.tex)の次数評価で既約節点型を排除し、[第18節](papers/sections/axis-holes.tex)で二直線型の除去曲線を決める。
- [第19節](papers/sections/pr-isom.tex)は隣接する曲面の同型分類。[第20節](papers/sections/pentagon.tex)は幾何学的単元と Picard 群、第二 Betti 数一の復元と二の一般点ファイバーを扱う。
- [第21節](papers/sections/split-model.tex)で、一般点上の二つの閉点から三空間の座標を復元する。第二 Betti 数三以下の分類、四での模型の存在と次数の制限、極位数の最小候補の中心の記述を含む。
- [第22節](papers/sections/weights.tex)で第二 Betti 数四の分類を完結し、五のうち二中心の次数が (3,3) または (2,4) の場合も決める。(1,5) は巡回商曲面の捩れ、横断切片の交点数とノルム、中心の局所展開により定理22.22で Laurent 型に帰着する。中心の次数を固定したときの極位数の有限性も示す。
- [第23節](papers/sections/cycle-models.tex)は一般点上の模型の三分と、分裂トーリック模型がない場合のアフィン性を扱う。
- [第24節](papers/sections/cycle-family.tex)は円錐曲線束の二重切断の分岐値を規格化し、これが一定なら三空間の式を二種類に絞る。続く四節で分岐値の変動を排除し、これらを分類する。
- [第25節](papers/sections/varying.tex)は有限点での係数の正則性と、第二 Betti 数五で分岐値が一定となる射影の存在を示す。
- [第26節](papers/sections/strictconic.tex)は無限遠での符号付き置換と整数周期で二つの表示を一つの多項式族に絞る。
- [第27節](papers/sections/conicpoly.tex)でこの族の厳密性と同型を判定する。次数四以上の H では判別式の零ファイバーを定数倍と変数の符号を除いて比較すればよい。
- [第28節](papers/sections/conic-classification.tex)はコンパクト台コホモロジーと無限遠の境界を使って円錐曲線束型の分類を完結する。定理28.1で第二 Betti 数 b が七以上の同型類を、直線上の b−1 点の集合の同時符号変更による商で記述する。定理28.7で b=5 の一覧を与える。
- [第29節](papers/sections/split-rigidity.tex)では二中心を同時に扱い、特殊ファイバーの消滅球面の両端で交点行列を分解する。次数別の有限計算に依存せず、分裂トーリック型を一変数について一次の表示へ帰着する。

## 組版と検証

LuaTeX-ja と和文フォントを含む TeX Live または MacTeX、latexmk、BibTeX が必要。リポジトリ直下で次を実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy.tex"
```

出力は build/a3-logcy.pdf と build/a3-logcy.synctex.gz。VS Code ではこのディレクトリを開いて LaTeX Workshop の既定レシピを使う。PDF は追跡しない。外部データは使わない。定理22.10、22.22は整数の有限列挙と有理数体上の厳密計算を含む。

定理22.10の計算は Python 3 と SymPy（1.14.0 で実行）で `python checks/quartic.py` を実行する。十二候補と八組の終結式の最大公約数の指数を出力し、独立に Gröbner 基底も計算する。いずれの検算も Python の最適化は無効にする。

定理22.22の証明に必要な検査は同じ環境で次の三つを実行する。後二つは最初のファイルの関数を使う。作業ディレクトリにデータは不要。

```sh
python -B checks/quintic.py
python -B checks/splitrows.py
python -B checks/jets.py
```

命題22.17で非分裂節点三候補を排除し、分裂節点 1,845 候補と滑らかな場合 49 候補を得る。命題22.18と定理22.19では二枝の表四行と接触イデアルを、命題22.21と定理22.22では局所展開の条件で残る三行と交点行列を検査する。残る各行の幾何的な排除は本文を参照。

その他の検算として `python checks/formulas.py` を実行できる。注意1.1の二表示の一致と位数五の自己同型、二列の曲面の三変数表示、第12節の単項式の反転（次数1〜10）と一次式の反転、第13節の一列の係数変更（各次数1〜5）、第16節の対合と境界の交叉行列、二列の格子の行列式に加え、第17節の対合と次数不等式（3〜100）、第18節の対合（1〜6次）、第19節の打切り（1〜10次）、第20節の座標関係、第21節の三次式の差商、第22節の二次・三次の不等式（p≤200）と例外型の相反変換（k≤100）、第23〜27節の行列式、変数変換と偶奇別の扇の全次元錐の行列式を検算する。このスクリプトの有限範囲の検算は本文の一般証明を補う。

v0.11 は LuaLaTeX・BibTeX で全141頁を組版し、SyncTeX、参照と引用（Introduction 69件、全体74件）、上記検算を確認した。交点行列の分解、導手、巡回和と位数の評価を重点的に点検した。全証明の再検証、形式証明、VS Code UI での実行、査読、独立の新規性確認は未実施。
