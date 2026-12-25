# 先行研究と分類問題の対応

2026-12-25 / v0.16

[研究方針](00_research_plan.md)・[主原稿](papers/a3-logcy.tex)・[Introduction の文献比較](papers/sections/literature.tex)・[曲面表示の照合（付録B）](papers/sections/pr-isom.tex)・[書誌](papers/references.bib)

## トーリック模型とチャートの比較

[Ducat, §2.2.1, Definition 2.6](https://doi.org/10.1007/s00229-023-01497-0) の余次元二の中心とトーリックな吹上げを区別する。第30節は各中心の開部分の種数・穿孔数と、部分トーラスの平行移動を用いる模型の存在を調べる。交換行列付きの cluster model を与えるとは限らない。[Alves da Silva–Figueroa–Moraga, Theorem 5.1, Proposition 5.7](https://arxiv.org/abs/2411.03506) が扱う指数一、coregularity 零、可約四次境界との重複は (7) の三次表示など。第30節では次数に依らない二閉点の障害と、一枚のグラフを除く双有理座標を使う。除く素因子の数は射影次数ではない。

[Blanc–Dolgachev, Example 3.4, Remark 3.6, Proposition 3.7, Lemma 5.1](https://arxiv.org/abs/1306.0753) は標準多角形の分解と特別な係数の曲面の自己同型を扱う。定理30.9は各チャートの二閉点から多角形を作り、一般の係数でもチャートの像のグラフを決定する。自己同型が全頂点に推移的に作用するという主張は含まない。既存の種の交換グラフと形が一致することと、全開埋め込みの像を尽くすことを分ける。

調査対象は複素数体上で、滑らかな射影 SNC 反標準対の内部として **ちょうど** 表される $\mathbb A^3$ の開部分。抽象代数的同型で比較し、単元・体積形式・埋め込みは固定しない。この全範囲を尽くす既存定理は確認できなかった。以下の「候補」は文献上の差分を指し、優先権や本稿の証明全体の正しさの認定ではない。

## 結論と適用範囲

| 主原稿 | 既知の範囲・既知定理からの帰結 | 別に必要な議論、貢献の候補 |
|---|---|---|
| §2–3 | 階数上界・最大階数、階数二の作用。階数二のアフィン性は ELY 序論にも記述。下記の短い導出で円錐曲線束まで | 三空間に入る判別曲線の制限、根集合による同型判定 |
| §4–5, 9–10 | 三次鉛筆の構成、楕円境界の対への曲面同型の延長、一般複素ファイバーの有理性 | 内在的な楕円型から次数三と多項式座標を復元。零ファイバーの制限、三次元での同型の延長 |
| §6–8 | 三空間上の乗法群作用の線形化、モデルの一部の弱い log CY 性 | 因数分解からの作用の延長、指定した不変函数でのグラフ化、アフィン化ごとの除去の分類 |
| §11–13 | 平面曲線補集合の分類、固定した二列曲面の相当部分、標識付き周期と点の比 | 指定形式の極、動く根と底の反転、特殊値を含む三次元の同型判定 |
| §14–15 | 巡回被覆・Lefschetz 数の公式・有理係数の重みの一般論 | 巡回和の原始性による非零重根の禁止、除去可能な値の限定 |
| §16 | 無限遠の標準形と Betti 数、固定多項式の群、交叉格子、開トーラスの非存在 | 特異な零ファイバーを含む異なる補空間間の同型、飽和と整数巡回和による厳密性判定 |
| §17–18 | Kollár の次数三の対合、Kollár–Villalobos-Paz の相反変換 | 既約節点型の射影的 SNC 模型の排除、相反変換の特殊値での正則性と商の特異性、除去曲線の軌道、三次表示の分類 |
| §19・付録B | Blanc–Dolgachev の五角形、Gross–Hacking–Keel のトーリック模型 | 曲面表示の同型と群、幾何学的単元・捩れ・境界の降下、第二 Betti 数一での環の復元 |
| §20 | Harpaz の五角形の降下、二列曲面の相反変換、曲面の角の吹上げと縮約 | 中心曲線の端と整数巡回和を結ぶ復元。第二 Betti 数三以下での全空間の分類、四での模型と次数の制限 |
| §21・付録A | 曲面の相反変換、アフィン変形、平面曲線の交点数 | 三空間の三形式を使った位数の障害、中心の極位数の有限性、第二 Betti 数四の分類、(2,4) の十二候補の消去、(1,5) の巡回商の捩れと横断切片のノルムによる決定 |
| §22・24 | 曲面のトーリック模型、円錐曲線束の判別二重被覆 | 基礎体上での三分、非分裂型のアフィン性、無限遠から来る原始類と分岐値一定の場合の二表示 |
| §25–28 | [Milnor, Singular Points of Complex Hypersurfaces](https://doi.org/10.1515/9781400881819), Theorems 2.10, 5.11, 6.5（局所円錐構造、近接ファイバー、球面の一点和）と §14,16 の比較対象 | 三角形の辺の類による階数の損失、符号付き置換と整数巡回和、コンパクト台での特殊化による分岐値の変動の排除と全次数の分類 |
| §23 | §14 の巡回和、§21 と付録Aに関連する局所交点数と差商 | 二中心の同時処理、導手の貼り合わせ、消滅球面による重根の分解と全次数での復元 |
| §29 | del Pezzo 曲面の幾何基底、例外型の指標公式、局所 Picard–Lefschetz 公式、Newton 多面体 | 有限点での降下、根の極限と判別式の極、比較鉛筆による方向の決定、重み付き極の障害 |

原典の定理番号は以下で指定した版に従う。対象の一致、仮定を確かめた上での系、ここで追加した推論を分けた。[SL₂ 草稿](https://github.com/uedakazushi/sl2-logcy/tree/941937df53407b0f9ab85baf11e2d69edd89a8ec) との重複は主原稿 §1 末を参照。§9–10 の鎖・切断・末端での極は [elliptic-logcy v0.3](https://github.com/uedakazushi/elliptic-logcy/blob/main/papers/elliptic-logcy.tex) 命題3.1・補題4.1・系4.2と第4節の局所計算を用いる。§16 の三角形型で異なる係数を持つ曲面間の同型を扱うのは [d4-logcy v0.3](https://github.com/uedakazushi/d4-logcy/blob/main/papers/sections/algebraic/fricke-model.tex) 補題6.1・系6.4である。これらの関連草稿は外部文献による独立な検証には数えない。

## 同じ開部分でも定義により異なる結論

[Gross–Hacking–Keel, Birational geometry of cluster algebras, Definition 1.1, Lemmas 1.2, 1.4](https://arxiv.org/pdf/1309.2573) は各正整数 $m$ に対する対数多重標準空間が、開部分上で消えない同一の体積形式 $\Omega$ の $m$ 乗で生成されることを要求する。射影 dlt 対で $K_Y+D$ が自明な場合、補集合の滑らかな開部分で余次元一が一致すれば十分である。この条件は余次元二以上を無視できる。主原稿は $Y$ 自体の滑らかさ、被約 SNC 境界、$Y\setminus D=U$ と $K_Y+D\sim 0$ の全てを要求する。

Y. Liu, [Special valuations and automorphisms of affine log Calabi–Yau varieties](https://arxiv.org/pdf/2609.22737.pdf), arXiv:2609.22737v1, Definitions 2.3–2.4, Theorem 1.4, §5 冒頭、Lemma 5.3, §5.2。$f=xyz+x^2+y^2+z^2$ の $D(f)$ 自体が対象である。Liu の affine log CY は射影 lc 対 $(X,D)$、$D$ 被約、$K_X+D\sim_{\mathbf Q}0$、$D$ 全体を台とする豊富因子の存在と $X\setminus D$ が klt という条件である。ここでは $(\mathbf P^3,\overline{V(f)}+H_\infty)$ を用い、原点の一つの $A_1$ 特異点を許す。三頂点で重み $(1,1,2)$ の吹上げを施して得るのは dlt 模型である。三つの Vieta 対合が生成する自由積を自己同型群の部分群として、special skeleton への作用を記述する。§16 の主張は、この具体例に関しては厳密な滑らかな射影 SNC 模型の非存在と、自己同型群全体の生成に踏み込む。両者の log CY 判定は定義の差によって両立する。

具体的な方程式は主原稿 §1.2 にある。開トーラスを含むアフィン多様体でも非零重根があると厳密性が壊れる。逆に滑らかな Markov 型は厳密だが開トーラスを含まない。[Keel–Yu の Frobenius 構造定理](https://arxiv.org/pdf/1908.09861) は開トーラスを仮定する。

## 単元・準 Albanese 写像と作用

- [Brown–McKernan–Svaldi–Zong, A geometric characterisation of toric varieties, Theorem 1.2, Corollary 1.3](https://arxiv.org/pdf/1605.08911) は proper、log canonical、$-(K_Y+D)$ nef で非負性と $c<1$ での toric 判定を与える。従って $\ell\le3$。$\ell=3$ では得られる toric 境界が被約 $D$ を含み、余りは有効かつ線形自明なので一致する。
- O. Fujino, [On quasi-Albanese maps](https://arxiv.org/pdf/2402.04595), Theorem 10.1, Corollary 10.2 は滑らかで $\bar\kappa=0$ のときの川又の定理。本稿では有理性から $\alpha:U\to\mathbb G_m^\ell$ が単元の基底で与えられ、優勢・一般ファイバー既約、$\ell\le3$ となる。第6節の Stein 分解後の曲線を底とする議論には同論文 Theorem 6.1（p.29）が合致する。滑らかな多様体間の優勢射で一般ファイバー既約、底が対数的一般型なら対数小平次元は加法的。Theorem 6.3 の曲線条件はファイバー側。
- M. Mendes Lopes, R. Pardini, S. Tirabassi, [A footnote to a theorem of Kawamata](https://arxiv.org/pdf/2210.11776), Theorem A, Corollary B、および O. Fujino らの [Erratum](https://www.math.kyoto-u.ac.jp/~fujino/footnoteII8.pdf), Theorem 1.1, §3 を併読する。$\bar q=\dim U,\bar\kappa=0$ なら準 Albanese 写像は双有理で底の余次元二以上を除き固有。滑らかなアフィンの場合はトーラス。Fujino, Theorem 1.3, Corollary 1.4 も参照。本稿では当初の $U$ は準アフィンなのでアフィン性を仮定した系だけでは穴を除けない。
- Y. Zhu, [On quasi-Albanese morphisms for log canonical Calabi-Yau pairs](https://arxiv.org/pdf/2511.14580), v2, pp.2–4, Theorems 1.2–1.4, Lemma 1.5, Theorem 1.6(4)。射影 lc 対の klt locus で $\kappa(K_Y+B)=0$ なら準 Albanese 写像は優勢かつ一般ファイバー既約。$K_Y+B\sim_{\mathbb Q}0$ なら余次元一で全射、局所安定、従って平坦で各ファイバーは被約かつ slc。これは $U$ での主張で、$X\setminus U$ や $f=0$ には自動的には及ばない。標準完備化への射も crepant な dlt 模型上で得られる。同論文の complexity は境界成分が生成する部分群を用いる。本稿では $\operatorname{Cl}(U)=0$ と有理性により通常の complexity と一致して $3-\ell$。階数三で対そのものが toric となることは同定理の帰結。
- 同著者 [同題 II](https://arxiv.org/pdf/2610.32782), v1, pp.2–3, Corollary 1.2 は準 Albanese 多様体と全空間が等次元のときの lc CY 対自体のトーリック完備化定理。Theorem 1.1 の積分解には底の余次元二以上を除く固有性が必要で、$\ell<3$ の準アフィン $U$ は正次元の一般ファイバーを持つため使えない。Theorem 1.3 の join による記述は dlt 模型・有限被覆後の双対複体のホモトピー型に関する。

### 階数二

- J. Enwright, J. Li, J. I. Yáñez, [Complexity one varieties are cluster type](https://arxiv.org/pdf/2504.17369), v2, Theorems 2, 6。通常の complexity が一なので $Y$ は Fano type。有理連結、指数一、fine complexity が一以下なので cluster type。さらに **p.3 の Theorem 6 直後** に、指数一、通常の complexity 一、$\mathbb Q$-factorial なら補空間はアフィンで余次元二以上を除き二つのトーラスで覆えると明記されている。これは別の番号付き定理ではなく Theorem 2 と既存の議論による指摘であり、本稿第2節の独立な証明を保つ。Lemma 2.53 は cA 型の頂点をもつ Cox 環の斉次表示で、与えた境界と変数の対応まで一律に与える補題ではない。
- J. Enwright, F. Figueroa, J. Moraga, [Log Calabi–Yau pairs of birational complexity zero](https://arxiv.org/pdf/2404.05878), Theorem 1.3(3),(4), Lemma 3.1 の証明。cluster type なら有限個の almost tori が余次元一で覆う。(4) で実際のトーラス被覆に移る仮定は $\mathbb Q$-factorial Fano。Fano type との区別が必要。
- J. L. Enwright, [Varieties and Pairs of Small Complexity](https://escholarship.org/content/qt39b037tg/qt39b037tg.pdf), UCLA 学位論文（2026）, §2.3.2 Theorem 18、証明 §6.2 pp.119–120。指数一かつ complexity 一の log CY 対について任意次元で $\mathbb G_m\hookrightarrow\operatorname{Aut}(Y,B)$ を得る。トーリック模型で係数零の例外因子を抽出し、境界成分に自明に作用する部分トーラスの作用を降下する。従って作用の存在は既知。本稿の縮約式は単元を保つ特定の作用を与え、階数一の可約ファイバーにも応用できる。同論文 Theorem 15 のトーリック超曲面模型は $c=\widehat c=1$ かつ境界被約という追加条件がある。

**円錐曲線束の表示の別証**

ここでは $\ell=2$ とする。cluster type のチャート $T^\circ\subset U$ は $T=\mathbb G_m^3$ の余次元二以上を除いたものとする。$\operatorname{Cl}(U)=0$ と単元の完全列より、補集合の素因子はただ一つ $E$ で、指標の $\operatorname{ord}_E$ は全射。単元の基底 $p,h$ に $\operatorname{ord}_E A=1$ の指標を加えると $T$ の指標基底になる。体積形式をチャートに制限すると、余次元二の延長とトーラスの対数多重種数一により、定数倍を除いて座標の対数微分の積となる。式 $\eta=c\,d\log p\wedge d\log h\wedge d\log A$ の $E$ での正則性より $(p,h)(E)$ は稠密でない。一点なら $p-p_0,h-h_0$ がともに $A$ で割れ、$\eta$ が $E$ で消える。従って像の閉包は既約曲線 $F=0$。一般点で底の局所座標を $s,F$ として $B'=F/A$ と置くと、$\eta$ は単元倍を除き $ds\wedge dB'\wedge dA$。ゆえに $B'|_E$ は曲線の函数体上超越的。$\sum a_i(p,h)A^i$ の $\operatorname{ord}_E$ は $\min_i(\operatorname{ord}_F a_i+i)$ で、最低位の相殺はない。正規性より

$$
\Gamma(U,\mathcal O)=\mathbb C[p^{\pm1},h^{\pm1},A,B']/(AB'-F).
$$

これはアフィン化の表示までを与える。$\mathbb A^3$ 内への埋込条件から判別曲線を $h=P(p)$ に制限し根集合の同型判定に至る部分は上記の一般定理の記述範囲を超える。

### 階数一の可約ファイバー

- S. Kaliman, M. Koras, L. Makar-Limanov, P. Russell, [C*-actions on C³ are linearizable](https://ftp.gwdg.de/pub/misc/EMIS/journals/ERA-AMS/1997-01-009/1997-01-009.html), ERA AMS 3 (1997), 63–71 は証明の予告。S. Kaliman, [Actions of C* and C+ on affine algebraic varieties](https://www.math.miami.edu/~kaliman/library/seattle.paper.pdf), Theorem 4.1 が Koras–Russell の線形化定理を記載。作用が $\mathbb A^3$ 上に構成できた後に座標を取り直す段階で適用可能。本稿ではその前に $f-a=pq$ から作用を作り延長する。さらに指定した $p,q$ に関する固定曲線の次数の互いに素性、グラフ表示、$P$ の単根性、根集合の倍率と許される直線除去の同型判定が要る。一般の線形化定理だけでこれらは決まらない。

## 双有理分類・トーラスと開部分

- [Moraga–Yáñez, Calabi–Yau pairs of complexity two, v2, Theorem 1.4](https://arxiv.org/pdf/2412.18830v2) は Fano type、指数一、$c=2$ のもとで、crepant 双有理モデルに次数二以下の cluster type からの有限 crepant 被覆があるか、strict conic fibration の列と toric 対への相対次元二の束に分かれる。$\ell=1$ で数値は合うが、任意の $Y$ の Fano type は未確認。モデル変更が $U$ を保つことも保証されない。
- [Mauri–Moraga, Birational complexity and dual complexes, Theorem 1.6](https://arxiv.org/pdf/2402.10136) は $K_Y+D\sim0$ の対について $c_{\rm bir}=0$ と標準 toric 対からの crepant 双有理写像の存在の同値を示す。[Moraga, Birational complexity of log Calabi–Yau 3-folds, Theorems 1.2, 1.3](https://arxiv.org/pdf/2405.18516) により指数一・coregularity 零の三次元では $c_{\rm bir}\in\{0,2,3\}$ で、対応する射影空間の toric 対への crepant contraction を持つモデルがある。従って階数一で coregularity 零を確かめれば $c_{\rm bir}\in\{0,2\}$。$c_{\rm bir}=2$ の場合も contraction が所与の開部分の単元写像を与えるかは別に確認する必要がある。
- [Enwright–Figueroa–Moraga, Log Calabi–Yau pairs of birational complexity zero, Theorems 1.2, 1.3](https://arxiv.org/pdf/2404.05878) では指数一・$c_{\rm bir}=0$ から、トーラスの**開部分**と同型な有限個のアフィン開集合で余次元一まで覆える。トーラスを丸ごと含むにはさらに条件がある。[Corti, Cluster varieties and toric specializations of Fano varieties, Definitions 1–4, Theorem 23](https://arxiv.org/pdf/2304.04141) もトーラスからの余次元二以上の不定性を許す写像を使い、有限個の chart を mutation により得る。三次元で余次元二の穴を分類する問題とは射程が異なる。
- [Ducat, Quartic surfaces up to volume preserving equivalence, Theorem 1.2 と §3.4](https://doi.org/10.1007/s00029-023-00890-7) は $\mathbb P^3$ の log CY 四次曲面対のうち coregularity 零または一に対し、$\mathbb P^1\times\mathbb P^2$ 上で $\{0,\infty\}\times\mathbb P^2+\mathbb P^1\times E$ を境界とするモデルを与える。前者で $E$ は座標三角形、後者で滑らかな平面三次曲線。従って主原稿の滑らかな Markov 型は toric モデルを持ち、滑らかな無限遠を持つ三次曲面型は楕円曲線を含むモデルを持つ。この同値で同じ類に入る開部分の係数の復元が主原稿の別の問題となる。

### 四次曲面対への適用

[Alves da Silva–Figueroa–Moraga, Algebraic tori in the complement of quartic surfaces, v2, Definition 2.8, Theorems 2.9, 5.1 と Proposition 5.7](https://arxiv.org/pdf/2411.03506v2)（[雑誌 DOI](https://doi.org/10.1112/jlms.70427)）が最も直接的である。指数一・coregularity 零・可約な境界 $B$ を持つ $\mathbb P^3$ の log CY 対が cluster type でない必要十分条件は $B=H+C$、$H$ は平面、$C$ は $H$ に沿って特異点を持たない三次曲面、である。Theorem 2.9 によりこの場合、補集合が開三次元トーラスを含まない。序論 Theorem 1.2 の nodal cubic の表現は可約の場合も含み、引用には本文 Theorem 5.1 が明快である。

主原稿の $f_\triangle,f_{LQ}$ の零ファイバーが滑らかなら、$H$ を無限遠超平面、$C$ を零ファイバーの射影閉包とすると仮定に合う。実際、$C$ は $H$ に沿い滑らかで、無限遠の輪の辺を用いた crepant SNC 化で三重点を持つため coregularity は零。従って $D(f)$ は開トーラスを含まない。一方、主原稿の一次変数を持つ二つの標準形では $t=f$ と $(u,v)=(y,yz-1)$ または $(y,z)$ が $tuv\ne0$ で開トーラスを与える。これで**滑らかな場合の両群の非同型性**が既存定理からも分かる。二つの Markov 型相互の区別、全自己同型、特異な零ファイバーを含む同型判定、厳密な境界の必要条件は別途検討を要する。

零ファイバーが特異でも、次の補足で AFM の適用を拡大できる（ここでの補足）。無限遠で滑らかな三次曲面 $C$ は整で特異点が孤立する。三重点なら錐になり、無限遠の節点から特異直線が生じ矛盾。二次部の階数二以上の孤立二重点は正則な splitting lemma により $A$ 型。階数一の場合の式を $x^2+F_3(x,y,z)$ とする。点の blow-up は曲面について crepant で、座標 $x=ta,y=tb,z=t$ の chart では狭義変換は $a^2+tF_3(a,b,1)=0$。$h(b)=F_3(0,b,1)$ は恒等零でない（そうなら可約）。従って例外上の特異点は $t=a=h=0$ の有限集合である。各点で $F_{3,a}$ または $h'$ が非零、さもなければ斉次性から元の曲面がその方向の直線に沿って特異となる。狭義変換は各点で二次部の階数が二以上。もう一つの chart も同じで、変換後に $A$ 型しかなく、$C$ は canonical。従って有限部分で反転随伴から対は lc となる。無限遠の節点における coregularity 零の議論も保たれる。

AFM Theorem 1.3 は指数一・coregularity 零の三次元対から $(\mathbb P^1,0+\infty)$ への crepant fibration で両端の逆像が境界に含まれる場合に cluster type と底上の cluster type の同値を与える。輪型の残りを扱う際にはこの仮定を確認した上で使える。[Moraga–Oda, Cluster type boundaries on $\mathbb P^3$, arXiv:2611.35850](https://arxiv.org/abs/2611.35850) の Theorem 1.3(1) にも同じ可約の場合が整理される（[本文ミラー](https://borowiecki.dev/pdf/2611.35850)で確認、公開元の版との突合は未了）。

### 同じトーラスから作る開三次元多様体との違い

[Ducat, *The 3-dimensional Lyness map and a self-mirror log Calabi–Yau 3-fold*, Lemma 4.1, Proposition 4.2](https://arxiv.org/pdf/2105.07843#page=28) の $U_{\lambda,\mu}$ は座標三平面上の中心を吹き、平面の狭義変換を除く。$\lambda=1$ または $\mu=1$ なら内部に節点がある。他の場合にも次の理由で三空間の開部分にはならない。

滑らかな場合、各座標平面の中の中心には他の二平面を避ける滑らかな一般点がある。例外因子の一般点で当該座標だけが一位で消え、他の二座標は単元である。稠密トーラス上で単元は単項式の定数倍なので、三つの例外因子での位数から単元は全て定数となる。三空間に開埋め込みがあれば補集合は余次元二以上で、アフィン性から全空間と同型になる。仮にそうだとすると、三空間の標準体積形式のトーラスへの制限は座標の対数微分の積の単項式倍である。対数微分の積は上の三つの因子で正則かつ零点がない。実際、中心の一般点で局所座標を $x,h,s$、中心を $x=h=0$ とすれば $d\log x\wedge dh\wedge ds$ は $h=xh'$ のチャートで $dx\wedge dh'\wedge ds$ になる。上の三つの因子で標準体積形式も零点・極を持たないので倍率は定数に限られる。対数微分の積は任意の因子的付値で高々単純極であり、三空間の標準体積形式の無限遠の四位の極に矛盾する。この除外は同論文の主張に加えた議論である。

## 補空間問題と楕円型

- [Blanc–Furter–Hemmig, Theorem 1](https://arxiv.org/pdf/1609.06682) は平面の幾何既約曲線の補集合に関する制約。例外的同型があると曲線はアフィン直線の開部分となる。次元を上げる操作には注意が要る。補集合にアフィン直線を掛けたものではその無限遠で体積形式に二位以上の極がある。
- [Poloni, Theorem 1.1, Notation 2.1](https://arxiv.org/pdf/1605.05169) の三次元の例も同じ理由で厳密な対象から外れる。主原稿 §1.4 の極の計算を参照。一般の補空間問題では、除去曲面の同型、周囲の自己同型による対応、与えられた補空間の同型の延長を区別する。
- [Blanc–Poloni–Van Santen, *Complements of hypersurfaces in projective spaces*, Theorems A, C](https://jep.centre-mersenne.org/item/10.5802/jep.264.pdf#page=4) の射影三空間の三次曲面に対する結果は、既約な超曲面一枚を除いた場合に区分同型や滑らかさの一致を与える。非有理な三次曲面なら射影同値も得る。本稿で除くのは三次曲面と平面の和なので Theorem C を直接使えない。Theorem A の反例も既約超曲面で、次数・次元とも三の場合を除外する。

### 既知の鉛筆と再構成の違い

滑らかな平面三次曲線 $E=V(f_3)$ を無限遠に持つとき、$S_t=\{f^h=tw^3\}\subset\mathbb P^3$ は既知の鉛筆 $\langle S_0,3H\rangle$（$H=\{w=0\}$）である。有限パラメータ上のグラフと定境界 $E\times\mathbb A^1$ 自体に新規性を求めるべきではない。

- A. Dubouloz–T. Kishimoto, [Explicit biregular/birational geometry of affine threefolds: completions of $\mathbb A^3$ into del Pezzo fibrations and Mori conic bundles](https://arxiv.org/pdf/1508.01792), Adv. Stud. Pure Math. 75 (2017), 49–71, Proposition 6, Theorem 7. 次数 $1,2,3$ の滑らかな del Pezzo 曲面の反標準模型と重み一の超平面の倍数で生成した鉛筆について、good resolution からの相対 MMP は $\mathbb A^3$ を保ち、切断が既約なら元の次数の del Pezzo ファイブレーションを与える。可約切断の場合には次数の変化や Mori conic bundle も現れる。
- A. Dubouloz–T. Kishimoto–K. Palka, [Completions of affine spaces into Mori fiber spaces with non-rational fibers](https://arxiv.org/pdf/2010.05884), J. Lond. Math. Soc. 106 (2022), 1257–1290, Theorem 1.1. $\mathbb P^n$ の次数 $d\le n$ の整超曲面 $F$ と超平面 $H$ で $F\cap H$ が既約かつ $F_{\rm sm}$ に入るとき、$\langle F,dH\rangle$ の $dH$ 以外の全メンバーがファイバーになる Mori 完備化がある。アフィン部分に二重点を持つ三次曲面も楕円錐もこの射程に入る。
- A. Dubouloz–T. Kishimoto–M. Nagaoka, [Completions of the affine 3-space into del Pezzo fibrations](https://arxiv.org/pdf/2401.02857), [Ann. Univ. Ferrara 70 (2024), 731–759](https://doi.org/10.1007/s11565-024-00499-4). Theorems A, B は閉ファイバーの実現を扱う。特に B は次数 $1\le d\le6$ ごとに任意の整平面三次曲線を水平境界の**ある**閉ファイバーに実現する。より直接には Theorem 14 が所定の $H$-special pencil で $mH$ 以外の各メンバーと被約基底の対を保持し、§2.1.1, Proposition 15 が三次曲面と素反標準因子の任意の対を実現する。三次鉛筆で水平境界の有限各ファイバーは同一の $E$ である。§§2.1.2–3, Propositions 16–17 には重み付き四次・六次の対応物がある。
- M. Nagaoka, [On compactifications of affine homology 3-cells into quadric fibrations](https://arxiv.org/pdf/1906.10626), Theorems 1.3, 1.7, 1.8. 二次曲面族とその境界から $\mathbb A^3$ を認識し、境界の双有理変換を扱う。これも完備化される開集合は $\mathbb A^3$ である。

なお M. Nagaoka, [Fano compactifications of contractible affine 3-folds with trivial log canonical divisors](https://arxiv.org/pdf/1708.02713), Problem 1.1, Theorem 1.1 は、可縮なアフィン三次元多様体の滑らかな Fano 完備化で $b_2=2$, $K_V+D_1+D_2\sim0$ となる周囲の $V$ の変形型を扱う。$D_1+D_2$ の SNC 性は仮定していない。実際、開部分が $\mathbb A^3$ の場合は $\bar\kappa=-\infty$ なのでこの境界は SNC になり得ない。

ここで問うのは、さらに有限の一ファイバーを除いた開集合に **滑らかな射影 SNC 反標準コンパクト化** がある条件である。特に上記 Mori 完備化の存在から二重点の場合を許容する結論は出ない。原稿に特有の主張の候補は、単元階数一の厳密な log CY 開部分の一般ファイバーが楕円境界を持つという内在的条件から出発し、(i) 境界の両端を用いて次数三を強制し、(ii) 周囲の多項式座標を復元し、(iii) 除くファイバーを滑らかなものと楕円錐に絞る点である。上記文献にはこの逆向きの定理や、得られる開三次元多様体の抽象同型判定は見当たらない。網羅的な新規性の確定は保留する。

重み付き鉛筆の具体例と次数の障害は主原稿第10節末に収録した。

### 曲面の仮定と三次元で使う定理

- Y. Harpaz, [Geometry and arithmetic of certain log K3 surfaces](https://arxiv.org/pdf/1511.01285), Theorem 1.0.3, Proposition 3.4.5。標数零、幾何学的 Picard 群が零の ample log K3 曲面の分類は五角形の Galois 作用による。自明な類の式 $(xy-1)z=x-1$ は §20 の曲面と一致する。三空間に入る族について捻りを消すこと、有限点を越えた環の復元、幾何学的 Picard 階数が正の §21 の議論は別に必要である。

- H. Kojima, [Open algebraic surfaces with $\bar\kappa=\bar p_g=0$ and $\bar P_2>0$](https://ir.library.osaka-u.ac.jp/repo/ouka/all/10009/ojm48_04_1063.pdf), Osaka J. Math. 48 (2011), 1063–1084, Theorem 4.2, p. 1082. 対数小平次元零の滑らかなアフィン曲面の有理性を含む。従って原稿の一般複素ファイバーの有理性は既知で、本文の短い証明は特殊な状況での直接証明である。
- G. Freudenburg–H. Kojima–T. Nagamine, [Smooth factorial affine surfaces of logarithmic Kodaira dimension zero with trivial units](https://arxiv.org/pdf/1910.03494), Theorem 5.1 は Gurjar–Miyanishi の二例という主張に反例を与える。T. Pełka–P. Raźny, [Classification of smooth factorial affine surfaces of Kodaira dimension zero with trivial units](https://arxiv.org/pdf/2002.10995), Theorem 1.1 は複素数体上の訂正された分類を述べる（一意性には下記の反例がある）。原稿での階乗性は局所化による $\mathbb C(f)$ 上の性質であり、幾何学的階乗性とは違う。実際、一般複素ファイバーが三次曲面の楕円切断補集合なら、その Picard 群は階数七の群を切断類一つで割った階数六の群である。上の分類を直接適用できない。
- O. Fujino–Y. Gongyo, [On the moduli b-divisors of lc-trivial fibrations](https://arxiv.org/pdf/1210.5052), Definition 3.2, §3.4, Theorem 3.6. 連結ファイバー・一般点上 sub-lc・切上げた $\mathbf A^*$ の直像の階数一・対数標準因子の有理線形引戻しが必要。原稿の被約 SNC 対で $\lceil\mathbf A^*\rceil$ の高い模型上の跡は有効例外因子、従って階数一。底が滑らかな完備曲線ゆえ b-nef からそのまま次数非負が従う。
- O. Fujino, [Foundation of the minimal model program](https://www.math.kyoto-u.ac.jp/~fujino/foundation1.pdf), Theorems 3.2.9, 4.5.5. 前者の消滅には滑らかな始域、固有全射、相対ネフ・ビッグと小数部分の正規交叉性が必要で、切断の持上げに用いる $R$ は端での小摂動によりこれを満たす。後者は相対ネフ Cartier 因子、対数標準因子との差の相対豊富性と非 lc 軌跡での生成性を要求する。原稿の摂動後の対は klt なので最後の条件は空である。

## 二列の曲面と動く点

以下、定理番号はリンク先の本文による。$W(R,T)$ は原稿の $vX=C_R(u),\ uY=C_T(v)$、$n=|R|,\ m=|T|$ とする。$R,T$ は空でない相異なる非零点の集合で、両多項式の定数項は 1 である。

### 平面曲線とアフィン変形

- H. Kojima, *Some results on open algebraic surfaces of logarithmic Kodaira dimension zero*, J. Algebra **547** (2020), 238–261, [DOI](https://doi.org/10.1016/j.jalgebra.2019.11.021), [著者稿](https://www.researchgate.net/publication/336846109_SOME_RESULTS_ON_OPEN_ALGEBRAIC_SURFACES_OF_LOGARITHMIC_KODAIRA_DIMENSION_ZERO) §6, Lemmas 6.2–6.5 と Theorem 6.6。代数閉体上で $\bar\kappa(\mathbb A^2\setminus V(g))=0$ の被約曲線は、座標変換と定数倍の後 $g=y^\epsilon(y^m z+p(y))$。二成分なら $\epsilon=1,m\ge0$、既約なら $\epsilon=0,m\ge1$。$m>0$ で $p(0)\ne0,\deg p<m$、$m=0$ で $p=0$。**6.6 単独の仮定に注意**。同定理は二成分で補集合がトーラス、一成分の補集合の対数小平次元が $-\infty$ という場合を扱う。直前の補題群がこの場合に帰着し、既約の場合には直線を一本補う。同稿序論は標数零の先行分類として Iitaka (1983) と Aoki (2000) を挙げる。両者の原文は未照合。
- Sh. Kaliman–M. Zaidenberg, *Affine modifications and affine hypersurfaces with a very transitive automorphism group*, [arXiv:math/9801076v2](https://arxiv.org/pdf/math/9801076), Proposition 1.1(a)–(c) と Theorem 1.1。$f=xg-h$ に対し $D(f)$ は $S=\mathbb C[y,z,t^{\pm1}]$ から作る $\operatorname{Spec} S[(h+t)/g]$。この環とブローアップのチャートの同一視はアフィン変形の標準構成に含まれる。単元写像で $t$ を復元し、その値ごとの中心を比較する部分には別の議論が要る。 同論文 Theorem 3.1 は変形前後の因子が位相多様体であることなどを仮定して整数ホモロジーを比較する。§22 の $uY=T^p$ は $p>1$ でこの仮定を満たさず、リンクの捩れから行列式の制約を得る。

### Mordell–Schinzel 型とクラスター曲面

三変数と四変数の相互変換は主原稿第12節に明記した。以下 $A=C_R,B=C_T$ とし、$A_*(u)=(A(u)-1)/u$ とおく。

- J. Kollár–D. Villalobos-Paz, *Cubic surfaces with infinite, discrete automorphism group*, Rend. Lincei Mat. Appl. **36** (2025), 563–590, [DOI](https://doi.org/10.4171/RLM/1083), [掲載版](https://ems.press/content/serial-article-files/52564), Definition 16, Paragraphs 26–27, Theorem 28。上の表示で $u\mapsto B(v)/u=Y$ は $A$ を $u^n A(1/u)/\operatorname{lc}(A)$ に替える既知の同型で、ちょうど一列の反転に当たる。**両方が三次**なら、整域上で定数項と最高次係数が単元という仮定の下、全同型を線型同型とこれらの反転で生成する。従って $(3,3)$ は $\mathbb C(t)$ 上でも適用できる。Theorem 3 の高次の無限位数元の存在と区別する。
- A. de Saint Germain–R. Zhang, *Positive integral points on Mordell–Schinzel surfaces*, [arXiv:2611.03036](https://arxiv.org/abs/2611.03036) (2026), [本文ミラー](https://arxiv.cnoctave.top/pdf/2611.03036)。§2.4 式 (2.2) と Remark 2.9 は二列の単純根での平面・四辺形のブローアップ表示を与える。Lemma 2.12(1) は整数係数で共通定数項 $c$ を可逆にした四変数表示で、上の式は $c=1$ で複素係数にしたもの。§4.1 には係数を動かす一般化クラスター代数の設定もある。
- de Saint Germain–Zhang §2 の Propositions 2.1, 2.5, 2.6(1) は標数零で任意次元の幾何整な $Y_G=\{x_0x_1\cdots x_d=G(x_1,\ldots,x_d)\}$ を扱い、滑らかなら GHK の意味で log CY とする。実際に原稿の $g=xyz-A(y)-B(z)-a$ に $r=1/g$ を加えると $xyzr=1+r(A+B+a)$ で $r$ は自動的に可逆、同様に $V_P$ では $pABr=1-rP(p)$ となる。従って**三次元のアフィン部分自体**も同結果の適用範囲である。内部で消えない体積形式と全対数多重種数 1 までが同論文の結論で、原稿の SNC 反標準コンパクト化、非零重根の障害、直線を除く操作、同型判定とは区別する。
- J. Blanc–I. Dolgachev, *Automorphisms of cluster algebras of rank 2*, Transform. Groups **20** (2015), [DOI](https://doi.org/10.1007/s00031-014-9289-2), [arXiv:1306.0753](https://arxiv.org/pdf/1306.0753), Theorem 1, Proposition 7.1。$A=1+u^n,B=1+v^m$ の場合は自己同型群および順序なし次数対による分類が既知。D. Rupel, *Greedy bases in rank 2 generalized cluster algebras*, [arXiv:1309.2567](https://arxiv.org/pdf/1309.2567), (2.1), Theorem 2.4 とその証明はモニックな相反多項式での四つの連続する変数による生成を含む。任意の根配置は相反性を満たすとは限らない。T. Mandel, [*Classification of Rank 2 Cluster Varieties*](https://sigma-journal.com/2019/042/sigma19-042.pdf), SIGMA **15** (2019), 042, Theorems 4.4, 4.7 と §5.4 の変形を許した分類も、各配置の双正則同型を区別するものではない。

### 既知の分解から引き出せる範囲

以下は Blanc–Dolgachev の定理をこの族に適用する別証の案で、同論文の明記した二項式の場合より広い。原稿の周期による証明は小さい次数にも一様に適用でき、退化時のモノドロミーにも使える。

1. $n,m\ge2$ なら境界の自己交叉数列は $(0,0,-n,-m)$。同論文 Definition 3.1, Example 3.4, Proposition 3.7 により標準四角形どうしの開部分の同型は、対の同型と境界の隅で行う fibered modification の合成となる。二本の自己交叉零曲線の線型系は $u,v$ の射影で、残る二辺はそれぞれ零ファイバーに含まれる。よって対の同型は変数の定数倍と交換を誘導する。$u'=B(v)/u$ で $v=\beta\in T$ の不定点は既に行った一点のブローアップで解消し、$v=0$ 上では $R$ を $R^{-1}$ へ送る。無限遠で $s=1/v,q=1/u$ とすると $1/u'=s^m/(q\,s^m B(1/s))$ で括弧内の $s^m B(1/s)$ は単元。これは隅で $m$ 回吹き、反対側を順次縮約する同論文 Example 3.4 の変換である。もう一つの向きは列交換で得られる。この対応を用いる別証を公表する際には、各中間対への持ち上げと分解の一意性の必要範囲を再点検する。
2. $m=1,n\ge4$ なら $T=\{-1\}$ と正規化して $(uY-1)X=A(u)$ と書く。$(u,Y)$ の両無限遠辺と $uY=1$ を境界とし、最後の曲線上で $u\in R$ の点を吹けば $(0,0,2-n)$ の標準三角形になる。同論文 §4 の模型に当たる。対の同型は二つの射影と双曲線を保つので、定数倍と交換によって $R$ に定数倍と反転を誘導する。$v\mapsto X=A(u)/v$ による変換では $Y'=(Y+A_*(u))/(uY-1)$。$u=\alpha\in R$ の不定点は既に解消し、$s=1/u,q=1/Y$ での基点イデアルは $(s^{n-1}+q s^{n-1}A_*(1/s),s^{n-2}(1-sq))=(q,s^{n-2})$ となる。従って標準の $n-2$ 回の変換を与え、もう一方は二射影の交換で得る。

### 曲面のパラメータの一意性に関する問題

参照したのは Pełka–Raźny, [arXiv:2002.10995v2](https://arxiv.org/pdf/2002.10995v2) の Theorem 1.1、Construction 1.3、Theorem 1.6(a)。両多項式が定数 1 の場合も本文に含む。次の二点は同版の式から直接検証できる。

- $S_{1,s}$ と $S_{1,s-1}$ は同型である。モニック多項式の順序なし対は異なる。詳細な環の計算は主原稿注意B.1、任意次数の同型と群の決定は[定理B.2](papers/sections/pr-isom.tex)にある。
- $S_{1,1}$ は $W(\{-1\},\{-1\})$ で、位数五の自己同型を持つ。[Blanc–Dolgachev, Proposition 5.2](https://arxiv.org/pdf/1306.0753#page=12) の位数十の二面体群の記述と一致する。一般の $W$ はトーラスの補集合にある $n+m$ 本の直線に対し $u,v$ の主因子が独立な二関係を与え、単元の完全列から Picard 階数が $n+m-2$ になる。階乗性は $(1,1)$ に限られる。

[掲載誌の書誌](https://doi.org/10.2140/pjm.2021.311.385) は Pacific J. Math. 311 (2021), 385–422。[出版社索引](https://msp.org/index/ail.php?jpath=pjm&l=P)にも記載がある。掲載版の書誌は確認したが、DOI から本文を取得できなかった。掲載版の該当箇所との異同、既出の訂正、反例の新規性はいずれも未確認。訂正の有無は推測しない。

### 周期と動く根の比較

- M. Gross–P. Hacking–S. Keel, *Moduli of surfaces with an anti-canonical cycle*, [DOI](https://doi.org/10.1112/S0010437X14007611), [arXiv:1211.6367](https://arxiv.org/pdf/1211.6367), Proposition 2.9 は標識付き周期でトーリック模型のブローアップ中心を復元する。同一辺の例外類の差では標識点が相殺し、向きの選択を除き二点の比となる。Theorem 1.8 の Torelli は境界成分、錐、根などを保つ完備対の格子同型についての主張。開曲面の同型が初めからこの完備化に延びるとは仮定できない。
- R. Friedman, *On the geometry of anticanonical pairs*, [arXiv:1502.02560v2](https://arxiv.org/pdf/1502.02560v2), Proposition 3.12 と直前の構成は、$H_2(Y\setminus D)\to H_2(Y)$ の核をトーラスの類で記述し、管の積分を指数化した指標と制限による周期を同一視する。原稿の二列の指標はこの特殊化である。動く根の相対一次ホモロジーを使うと、各根が元に戻る閉路で管のずれが二点の巻き数の差になる。置換だけを見るとこの情報が失われる。
- $X_P$ の一般ファイバーは $R_t=\{P(u)+t=0\},T=\{-1\}$、二直線型では $R_t=\{A(u)+a+t=0\},T_t=\{B(v)+a+t=0\}$ である。固定ファイバーで許される反転や定数倍には $t$ ごとの自由度がある。特に単項式の列は一般の $t$ で全て同じ配置に正規化できる。単元による $t\mapsto ct^{\pm1}$、係数比較、特殊ファイバーや整数モノドロミーを併用して三次元の式を復元する主張と、非零重根が厳密なコンパクト化を妨げる主張について、上記原著中に同じ定理は確認できなかった。これは新規性の確定ではない。

## 三次曲面の境界と同型

J. Kollár, [Log K3 surfaces with irreducible boundary](https://arxiv.org/abs/2407.08051v1), Theorems 1, 2, 36, Lemma 18, ¶¶4, 19, 23. 幾何既約な境界をもつ滑らかな log K3 対の内部が同型なら対も同型（Thm 1）。これは**ある**対の同型の存在であり、与えられた同型の延長可能性とは異なる。

- §5 では境界が滑らかなので、延長しない同型には節点が必要という Lemma 18 から与えられた一般ファイバーの同型が延長する。原稿の例外曲線の種数による証明も短い。$A(t)$ の射影類の定数性、臨界点の対応と有理函数が三乗となる条件から $D(f)$ の同型が一意にアフィン線形に延長する部分は別に必要。特異な零ファイバーを除く仮定は不要。
- §16 の $B=L+Q$ では、幾何的一般ファイバーで $L$ を縮約して $\pi:S_t\to T$ とすると $T$ は滑らかな次数4 del Pezzo 曲面。$\pi^*(-K_T)=Q+2L$、$Q$ は $L$ と異なる二点で横断するので、$N=\pi(Q)$ は既約な分裂節点反標準曲線である。開曲面は同じ。Thm 36 により**異なる二曲面間でも**同型に標的の二つの Geiser 型対合が生成する群の元を合成すれば対の同型へ延長する。節点を吹き直せば元の対の同型である。Thm 2(2.4) の二つの対合は無限二面体群を生成する。¶23 の次数4での二度の吹上げは節点を吹いてから $L\cap Q$ の一点を吹く操作で、反標準系による二重被覆は三次曲面上のその点からの射影。よってデッキ変換は §16 の $y,z$ の Vieta 対合である。従って曲面上の分解自体は既知定理の帰結であり、原稿の共通解消による議論は直接証明として位置づけられる。
- 第17節の既約節点三次曲線 $B$ では Thm 2(2.2), ¶19 により次数3の追加部分は位数二。節点を一度吹いて狭義変換を縮約する対合である。Thm 1 と併せて異なる対の間にも適用できる。厳密な log CY コンパクト化の存在性を与える定理ではない。

### 三角形と一般ファイバー

- W. M. Goldman, D. Toledo, [Affine cubic surfaces and relative SL(2)-character varieties of compact surfaces](https://arxiv.org/abs/1006.3838), Thms 1–3, 特に §1。三つの相異なる直線が三角形を作り無限遠に沿って滑らかな場合の標準形が既出。$S_t^\circ$ のパラメータは右辺に線形項を置く流儀で $(-p,-q,-r,t-d)$。四孔球面の相対指標多様体との関係がある。
- M. H. Èl’-Huti, [Cubic surfaces of Markov type](https://doi.org/10.1070/SM1974v022n03ABEH001696), Math. USSR-Sb. 22 (1974), 333–348, Thms 1, 2, §2 Lemma 2.1 と ¶2.2。固定曲面の三つの反射の自由積と射影変換による生成。最小解消の中心が境界の交点に限られる議論も既出。§2 の設定は $V=V'$ である。
- S. Cantat, F. Loray, [Holomorphic dynamics, Painlevé VI equation and Character Varieties](https://arxiv.org/abs/0711.1579v2), §3.1, Thm 3.1 と証明（版の番号はプレプリントによる）。任意の固定パラメータで三つの Vieta 対合は自由積、全自己同型群で指数は高々24、一般には1。射影部分が置換と偶数個の符号変更のうち方程式を保つものになる係数比較も明記される。異なるパラメータ間の同型を述べた定理としては引用しない。
- A. Yu. Perepechko, [Automorphisms of Surfaces of Markov Type](https://doi.org/10.4213/mzm13263), Mat. Zametki 110 (2021), 744–750, Thm 3.3, Remark 3.8（[英訳](https://doi.org/10.1134/S0001434621110109)）。$x^2+y^2+z^2-xyz=c$ の自己同型群と双対グラフによる証明。一般形に関する言及は Remark 3.8。全パラメータの同型問題とは区別。
- M. Abboud, [A dynamical characterisation of smooth cubic affine surfaces of Markov type](https://arxiv.org/abs/2512.10455), Thms A, B。滑らかで有理曲線の輪による完備化をもち自己同型群が非初等的なアフィン曲面を、トーラスまたは Markov 型に絞る。固定曲面の力学的特徴付けであり、三次元での係数比較を与えない。
- N. R. Ribeiro, [Classification at infinity of polynomials of degree 3 in 3 variables](https://www.centerofmath.org/journalofsing/volume25/ribeiro.pdf), J. Singul. **25** (2022), 377–392, DOI 10.5427/jsing.2022.25r, Theorem 3.4(f),(g) は直線と横断二次曲線、三角形の両型で平行移動後の式を与える。Theorem 4.2, Tables 5, 6 の先頭行は無限遠が滑らかな場合の一般ファイバーの $b_2=6,5$ を与える。節点を持つ既約平面三次曲線の場合は Theorem 3.4(b) 参照。これは無限遠での分類であり、指定した零ファイバーの補空間の同型判定は別問題である。
- W. M. Goldman–W. D. Neumann, [Homological action of the modular group on some cubic moduli spaces](https://arxiv.org/pdf/math/0402039#page=5), Proposition 3 は三角形型の一般アフィンファイバーの整数交叉行列を既に計算している。対角が $-2$ の拡大 $D_4$ 型で、根基は $(1,1,1,1,2)$ の張る直線、根基商は負の $D_4$。§4 末尾には節点の吹上げと対辺の収縮、Theorem 5.2 には固定した多項式を保つ多項式自己同型群の記述もある。E. Colombo–B. van Geemen–E. Looijenga, [Del Pezzo moduli via root systems](https://arxiv.org/pdf/math/0702442), §§4–5 も反標準三角形と $D_4$ を扱う。O. Bergvall–F. Gounelas, [Cohomology of moduli spaces of Del Pezzo surfaces](https://arxiv.org/pdf/1904.10249#page=15), §5.1 p.15 は直線と二次曲線の横断和の直交格子を $D_5$ と明記し、Theorem 5.1 では標識付きモジュライを配置の補空間で記述する。

### 零ファイバーの整数モノドロミー

- N. A’Campo, [La fonction zêta d’une monodromie](https://www.e-periodica.ch/cntmng?pid=com-001%3A1975%3A50%3A%3A27), Comment. Math. Helv. **50** (1975), 233–248, p.235, Théorèmes 1–3 は特異点解消から局所モノドロミーの冪の Lefschetz 数とゼータ函数を求める。本稿の $\Lambda(n)=\sum_{m_i\mid n}m_i\chi_c(V_i)$ は水平境界も除いた開ファイバー版。Y. Matsui–K. Takeuchi, [Monodromy zeta functions at infinity, Newton polyhedra and constructible sheaves](https://arxiv.org/pdf/0809.3149), Proposition 2.9, (3.28)–(3.36) は構成可能層での固有直像と無限遠の境界の処理の先例。台条件が異なるので、本稿の $Rj_*$ に対する局所計算を残す。点を通る水平成分が一つでもあれば局所トーラスに円因子が残り交代トレースは零になる。
- J. Denef–F. Loeser, [Lefschetz numbers of iterates of the monodromy and truncated arcs](https://arxiv.org/pdf/math/0001105#page=5), Topology **41** (2002), 1031–1040, §2.3 は単項式表示の単元 $u$ から被覆 $z^{m_I}=u^{-1}$ を貼り合わせる。本稿の $t_m(\nu)=1$ は一成分の開層への制限に一致する。§2.6 は A’Campo 公式との関係。P. Achinger–A. Ogus, [Monodromy and Log Geometry](https://arxiv.org/pdf/1802.02234#page=3), 導入 pp.3–4 の対数的近接サイクルでは射の飽和性を仮定しており、一般点で特性群の写像が $1\mapsto m>1$ の場合にそのまま適用できない。
- J. Kollár–C. Xu, [The dual complex of Calabi–Yau pairs](https://arxiv.org/pdf/1503.08320#page=12), ¶33 は $K+\Delta\sim0$ の射影的 dlt 対で maximal intersection を仮定し、次元三では双対複体が球面となることを示す。A. Harder, [Torus fibers and the weight filtration](https://arxiv.org/pdf/1908.05110), Theorem 1.1(1) は SNC log CY 対の深い交叉層の小トーラスへの制限で有理コホモロジーの最高重み部分を検出する。いずれも巡回和の整数係数までは決めない。
- P. Engel–R. Friedman, [Smoothings and Rational Double Point Adjacencies for Cusp Singularities](https://arxiv.org/pdf/1609.08031#page=6), pp.6–7, Theorem 0.5(ii) は負定値の反標準輪を持つ有理曲面の Type III 退化で $0\to\mathbb Z\gamma\to H_2(Y-D;\mathbb Z)\to\Lambda\to0$ と $T(x)=x-\langle\lambda,x\rangle\gamma$ を扱う。Definition 9.4 では非原始的な根部分格子も許す。中心ファイバーは被約で、商格子上の作用は恒等。本稿の三次曲面では輪の張る格子は不定値で、商格子上の有限位数の作用と重複成分を扱う。
- J. Martinet, [On the index system of well-rounded lattices](https://arxiv.org/pdf/1202.2295#page=5), Theorem 3.2 と証明によれば、最小ベクトルで生成される階数 $h$ の格子と、その独立な最小ベクトル $h$ 本の張る部分格子の指数は $h\le3$ で一、$h=4,5$ で高々二。符号を変えた $M^{\rm sat}$ と $M$ に該当する。本稿の平均法は $h=4$ の等号から直交性も導く。

巡回被覆、交代トレース、三次曲面の格子、低階数の指数制限は既知。本稿で区別すべき点は、垂直成分の開層のトーリック模型の各中心から自己交叉 $-2$ の類 $\alpha$ を作り、留数の $1/m$ と被覆の次数を比較して $N_m\alpha=\pm\tau$ を整数係数で示す段階である。ここで $N_m=1+T+\cdots+T^{m-1}$。これは本研究が参照する SL₂ の原稿にも依存する。さらに $(T-1)H_2\subset M$ なら $m\alpha\in M\pm\tau$ であり、$k\alpha\in M+j\tau$ から $mj=\pm k$ が従うので、商への像の $M^{\rm sat}/M$ における位数は正確に $m$ である。この議論で非零根の衝突と三次曲面の特異な零ファイバーを排除する定理は、確認した外部文献には見当たらない。新規性の確定は留保する。

## 二重切断と円錐曲線束

- A. Beauville, [Variétés de Prym et jacobiennes intermédiaires](https://www.numdam.org/article/ASENS_1977_4_10_3_309_0.pdf), Ann. Sci. École Norm. Sup. (4) 10 (1977), 309–391, §3、特に Remarque 3.1.9。射影平面の開集合上で、判別曲線が滑らかで各退化ファイバーが特異点を一つ持つ奇数次元二次曲面族に対して、生成空間の族からのサイクルの写像の全射性と核を記述する。
- Y. Prokhorov, [The rationality problem for conic bundles](https://arxiv.org/pdf/1712.05564), §§3.8–3.9, Theorem 7.6。滑らかな射影有理曲面上の標準円錐曲線束に対する許容二重被覆と中間 Jacobian の比較を扱う総説。
- 本稿 §24 の底はアフィン平面で、節点における二重直線も許す。上の定理をこの場合に延長して仮定する必要はない。補題24.3は無限遠の補集合が三空間であることを使い、直線族への制限の原始性を整数係数で証明している。定理24.2の二表示に一致する既存分類は今回確認した範囲では見出していない。

## 原典確認と保留事項

- arXiv の本文、出版社・大学の論文、学位論文および著者稿で、上記の結論に関係する定理と仮定を照合した。近接する分類については曲面か三次元か、固定方程式か族か、開部分を変えるか、指定した体積形式を保つかを比較した。引用一覧は[主原稿の書誌](papers/references.bib)を基準とし、本ノートでは周辺の文献も扱う。
- Kojima の §6 が指す標数零の先行研究は、S. Iitaka, *Birational geometry and logarithmic forms* (1983) および H. Aoki, *Étale endomorphisms of smooth affine surfaces* (2000)。この二点については Kojima の導入と書誌からの情報で、元の分類の正確な範囲は原典で未照合。別証は本文を確認した Kojima の結果だけを使う。
- de Saint Germain–Zhang および Moraga–Oda は上記の本文ミラーで該当箇所を確認した。引用時には公開元で改訂と番号を照合する。Pełka–Raźny の異同は上記参照。
- SL₂ 草稿と共有する整数巡回和、三次元での大域化、非アフィン型の判定について、同じ結論を与える外部文献は今回の範囲で確認できなかった。公表前には一般の log CY の用語に加えて、開曲面族、対数的退化、アフィン変形の各文献を追う。

## 節点反標準曲線を持つ例外型

- Dolgachev–Iskovskikh, [Finite subgroups of the plane Cremona group](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/manin09.pdf), §6.1, Lemma 6.1。幾何基底の変更と Weyl 群の同一視を命題29.3で使用。
- Etingof–Oblomkov–Rains, [Generalized double affine Hecke algebras of rank 1 and quantized Del Pezzo surfaces](https://arxiv.org/pdf/math/0406480), v3, pp.41–43。掲載誌は Adv. Math. 212 (2007), 749–796, [DOI](https://doi.org/10.1016/j.aim.2006.11.008)。ページ番号は arXiv 版に従う。E₆, E₇, E₈ の曲面の係数と基本指標の明示的な対応がある。本稿は標識付きのトーラス商を吹上げから導出し、個々の指標の式や番号付けには依存しない。
### 第23・29節の適用条件

- [Gross–Hacking–Keel, Proposition 1.3](https://arxiv.org/pdf/1106.4977v3) は、有理的な反標準輪の対に角の吹上げを加えてからトーリック模型を取れるという主張である。第14・29節では開層を変えずにこの操作を行う。完備曲線がないこと、内部吹上げ中心の数、被覆の連結性や周期の原始性は原典の命題そのものではない。
- [Ebeling, Theorems 2, 3](https://arxiv.org/pdf/1905.12435) の局所 Milnor 格子での整数消滅基底・Picard–Lefschetz 公式を再確認した。第29節で全空間の可縮性と境界に沿う自明化を要するのは、これらの局所結果を一般アフィンファイバー全体へ移すためである。
- [Matsui–Takeuchi, Theorem 3.6(i), (3.8)–(3.9)](https://arxiv.org/pdf/0809.3149) は Newton 多面体の座標部分空間ごとの面の格子距離と体積を使う。比較鉛筆は convenient（全座標軸に交わる）かつ無限遠で非退化であり、条件 (*) を満たす。三角形と辺の寄与には逆符号が付く。厳密な族にこの公式を直接当てはめているのではない。
