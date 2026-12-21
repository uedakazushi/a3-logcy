# 複素アフィン三空間の log Calabi–Yau 開部分

2026-12-22 / v0.1

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy.tex) → [研究ノート](01_research_notes.md)。

滑らかな射影 SNC 対で対数標準束が自明となる開部分を抽象同型で分類する。単元階数二以上、階数一で可約ファイバーを持つ場合、最高次部分が滑らかな一因子の場合に証明を収録した。全分類は未完成。正本はこのリポジトリの main。作業時は [AGENTS.md](AGENTS.md) を参照。

## 組版と検証

LuaTeX-ja と和文フォントを含む TeX Live または MacTeX、latexmk、BibTeX が必要。リポジトリ直下で次を実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy.tex"
```

出力は build/a3-logcy.pdf と build/a3-logcy.synctex.gz。VS Code ではこのディレクトリを開いて LaTeX Workshop の既定レシピを使う。PDF は追跡しない。証明は理論的で外部データや数値計算は使わない。

原始性の降下、境界での単項式付値、二次式の例外、非アフィン型の二点分離について論理点検を行った。形式証明ではない。LuaLaTeX と BibTeX による組版、SyncTeX 出力、参照と引用、PDF の全頁の概観を確認。VS Code UI での実行、査読、独立の新規性確認は未実施。
