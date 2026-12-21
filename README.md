# 複素アフィン三空間の log Calabi–Yau 開部分

2026-12-22 / v0.3

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy.tex) → [研究ノート](01_research_notes.md)。

滑らかな射影 SNC 対で対数標準束が自明となる開部分を抽象同型で分類する。単元階数二以上、階数一で可約ファイバーを持つ場合、階数一の楕円型を分類。輪型で一変数について一次となる場合、アフィン化の分類と余次元二以上の除去が可能な単元値の判定を収録した。さらに、無限遠が三角形または直線と円錐曲線の横断和で射影閉包がそこで滑らかな三次式について、厳密性と全ての同型を判定した。二直線型の特殊値での全ての除去と一般の輪型の分類は未完成。正本はこのリポジトリの main。作業時は [AGENTS.md](AGENTS.md) を参照。

## 原稿の読み方

- [第9節](papers/sections/elliptic-base.tex)で一般ファイバーの境界による二分を導き、[第10節](papers/sections/reconstruction.tex)で楕円型を三次式に戻す。
- [第11節](papers/sections/reduction.tex)から第15節で、一変数について一次の輪型を扱う。[第12節の同型判定](papers/sections/recovery.tex)には根の比を与える整数周期、[第14節](papers/sections/winding.tex)の重根排除には原始トーラス類を用いる。
- [第16節](papers/sections/markov.tex)は一次の変数を持たない Markov 型の二族を扱う。一般ファイバーの格子と消滅サイクルの格子の間の指数が、零ファイバーの特異点の排除に効く。

## 組版と検証

LuaTeX-ja と和文フォントを含む TeX Live または MacTeX、latexmk、BibTeX が必要。リポジトリ直下で次を実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy.tex"
```

出力は build/a3-logcy.pdf と build/a3-logcy.synctex.gz。VS Code ではこのディレクトリを開いて LaTeX Workshop の既定レシピを使う。PDF は追跡しない。証明は理論的で外部データや数値計算は使わない。

任意の検算として Python 3 と SymPy（1.14.0 で実行）で `python checks/formulas.py` を実行できる。第12節の単項式の反転（次数1〜10）と一次式の反転、第13節の一列の係数変更（各次数1〜5）、第16節の対合と境界の交叉行列、二列の格子の行列式を検算する。一般の証明は本文にあり検算に依存しない。

v0.3 は LuaLaTeX・BibTeX で全45頁を組版し、SyncTeX、参照と引用、全頁の概観、上記検算を確認した。新しい証明の主要箇所を論理点検した。形式証明、VS Code UI での実行、査読、独立の新規性確認は未実施。
