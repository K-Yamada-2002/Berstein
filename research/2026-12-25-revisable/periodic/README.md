# 片腕次元は絶対連続である

Berstein `688bf3a709898625e204203ef38fb0f0be33118f` を基点とし、[四通りの継続](../sieve/grid.md)までの証明は `b123bc0` にある。以下、三数字を使い、開区間 $J=(4,4.4)$ で考える。証明は紙上で完結する。小数の定数は全て有限小数のまま使う。

## 結論

$h_i$ を位置 $i$ での高さ、$X_t$ を両側無限列のうち全ての $h_i$ が $t$ 以下のもの、$d(t)$ を $X_t$ に現れる右無限語の小数連分数値の Hausdorff 次元とする。$L$ 自体を $t$ で切った集合の次元とは区別する。

**定理**　任意のコンパクト区間 $I\subset J$ に対し $\eta>0,\ p>1$ が存在して
$$
 \boxed{\quad d(b)-d(a)=\int_a^b D(t)\,dt\quad (a<b,\ a,b\in I),\qquad
 D\ge0,\quad D\in L^p(I) .\quad} \tag{1}
$$
さらに $D$ の平行移動は $L^1$ で正のべきの連続度を持つ。
$$
 \int_{I\cap(I-h)} |D(t+h)-D(t)|\,dt\ll_I |h|^\eta . \tag{2}
$$
指数の数値の大きさは追わない。$D$ はほとんど至る所での $d'$ を表す。

これにより、[挿入定理](../interpolate/README.md)の範囲で任意の開区間 $U\subset (4.082,4.32)$ について、次は同値になる。

* $U\subset L$。
* 全ての空でない開部分区間 $V\subset U$ で $|\{t\in V:d'(t)>0\}|>0$。

$|\cdot|$ は Lebesgue 測度。$d'$ が正の点が一つずつあるという条件でも同値である。既に $d'(4.1)=0$ を[示した](../pressure/README.md)。一点での導関数が 0 でも、近傍に関する条件とは両立する。正の導関数がどの開区間にも現れることは未証明である。

## 1. 周期語で測度を作る

語 $w$ の前置写像 $F_w$ の行列は $M_w=\left(\begin{smallmatrix}a_w&b_w\\c_w&q_w\end{smallmatrix}\right)$、一桁 $i$ の行列は $\left(\begin{smallmatrix}0&1\\1&i\end{smallmatrix}\right)$。$x_w=b_w/q_w,\ r_w=c_w/q_w=x_{w^{\rm rev}},\ \ell_w=q_w^{-2}$。$\bar w$ を周期列とし
$$
 H(w)=\max_i h_i(\bar w),\qquad
 \lambda(w)=-\log|F_w'([0;\bar w])|=2\log(q_w+c_w[0;\bar w]).
$$
対数は自然対数。$\lambda(w)$ は周期の起点に依存せず、長さ $n$ に関して $\lambda(w)\asymp n$。

全ての長さ $n$ の語をそのまま数える。原始語の制限も回転による同一視もしない。
$$
 T_n(t)=\sum_{H(w)\le t}e^{-d(t)\lambda(w)},\qquad
 B_n(t)=\frac1n\sum_{H(w)\le t}\lambda(w)e^{-d(t)\lambda(w)} .
$$

以下の二つを別々に証明する。定数は $I$ より少し大きいコンパクト区間でも取る。

* [周期和の正規化](blocks.md)　$n=4^j$ のとき、ある $c>0$ と正で局所 Hölder 連続な $B$ があって
$$
 |T_n(t)-1|+|B_n(t)-B(t)|\ll e^{-c\sqrt n}. \tag{3}
$$
* [周期語の最大値分布の平滑化](frequency.md)　$\theta$ を $J$ にコンパクトな台を持つ滑らかな関数とし
$$
 P_n=\frac1n\sum_{H(w)\in J}e^{-d(H(w))\lambda(w)}\delta_{H(w)}
$$
とする。$\psi$ は Fourier 変換が $1/2\le|\xi|\le2$ に台を持つ Schwartz 関数で、$\psi_R(x)=R\psi(Rx)$。任意に固定した $0<a<b<\infty$ に対し、$a(\log R)^2\le n\le b(\log R)^2$ のとき、ある $\epsilon>0$ について
$$
 \|\psi_R*(\theta P_n)\|_1\ll R^{-\epsilon}\qquad(R\ge 2). \tag{4}
$$
この部分には[分母を組に分ける振動積分](oscillation.md)を使う。

## 2. 有限和を微分する

$\nu$ を $d(t)$ の Lebesgue–Stieltjes 測度とする。[四通りの継続による定理 2](../sieve/grid.md)から $d$ は連続。各項が $H(w)$ で増え、その後は指数関数に $d(t)$ を代入した連続関数になるので、測度として $J$ 上で厳密に
$$
 \frac1n\,\mathrm d T_n=P_n-B_n\,\nu . \tag{5}
$$
連続単調関数の変数変換だけで、$d$ の絶対連続性はまだ使っていない。ジャンプの点に $\nu$ の質量はない。

(5) に $\theta$ を掛けて $\psi_R$ と畳み込み、$T_n-1$ の部分を部分積分する。$n=4^j$ とすれば (3) より
$$
 \|\psi_R*(\theta B\,\nu-\theta P_n)\|_1
 \ll_{\theta,\psi} (1+R)e^{-c\sqrt n}. \tag{6}
$$
実際、$B_n-B$ の項は $\nu$ の有限な質量で抑え、$\theta(T_n-1)$ を微分する項には $\|\psi_R'\|_1=R\|\psi'\|_1$、もう一つの項には $\theta'$ を使う。$a$ を十分大きく固定し、$a(\log R)^2$ 以上で最小の 4 のべき $n$ を採る。(4) の $b$ は $4a$ で足りる。従って (4) の結論が $\theta B\,\nu$ にも成り立つ。

## 3. 密度と平行移動

$\sigma=\theta B\,\nu$ とする。Fourier 変換が $[-1,1]$ で 1、$[-2,2]$ の外で 0 となる滑らかな切断を $\widehat\phi$ とする。$\phi_{2^k}*\sigma$ と一つ前の近似との差の $L^1$ ノルムは (4), (6) により $O(2^{-\epsilon k})$。従って $L^1$ 極限が存在し、弱極限と一致する。これが密度である。各差の $L^\infty$ ノルムは $O(2^k)$ なので $p>1$ を $p-1<\epsilon$ と取ると $p$ 乗積分は $O(2^{(p-1-\epsilon)k})$。ノルムの和も収束する。

二進の $R$ に対して低域近似との $L^1$ 距離は $O(R^{-\epsilon})$ である。低域近似の平行移動による差は $O(R|h|)$ なので、$R\asymp |h|^{-1/(1+\epsilon)}$ とすれば正のべきの評価が出る。$\theta$ は $I$ の近傍で 1 にできる。$B$ はそこで正の下界を持ち Hölder 連続だから、$B$ で割っても指数を小さくすれば同じ結論を得る。これで (1), (2) が従う。

## 前提と範囲

有限言語の重みには [圧力と次元の直接証明](../pressure/README.md#2-重みの規約と切れ目を持たない部分の評価)と[四通りの継続](../sieve/grid.md)を使う。両者に必要な二数字の比較には [六つの端点で足りる別証明](digits.md)を付した。ここで使う解析は Fourier 反転、Plancherel、部分積分、双対性などであり、特定のシフトについて混合速度を外部から仮定していない。積の平均で和を平滑化する発想は [二数字の場合](../density/smoothing.md)で使った [Algom, Rodriguez Hertz, Wang](https://arxiv.org/abs/2609.36035) の方法に由来する。本節では閾値も語長も変わるため、別の有限和の証明を与えた。

## 4. 未知の次元を入力せずに密度を近似する

$n=4^j$ とする。$H(w)$ は $\big((a_w+q_w)^2-4\det M_w\big)^{1/2}$ を、全回転での $b_w$ の最小値で割ったものである。実際 $x=[0;\bar w]$ の二次共役を $x^*$ とすれば $-1/x^*=[0;\overline{w^{\rm rev}}]$、最初の高さは $1/x-1/x^*$。他の高さは回転で求められる。$\lambda(w)$ も $M_w$ の大きい固有値の対数の 2 倍で求まる。

$d_n(t)$ を
$$
 \sum_{H(w)\le t}\exp(-d_n(t)\lambda(w))=1
$$
の解とする。有限和は指数変数に関して厳密減少し、二数字語だけでも項がある。(3) と $\lambda(w)\asymp n$ から一様に
$$
 |d_n(t)-d(t)|\ll n^{-1} e^{-c\sqrt n}.
$$
実際、指数を変えたとき和の対数の傾きの絶対値が $n$ と同程度である。$B_n,P_n$ にも $d$ の代わりに $d_n$ を入れて $\tilde B_n,\tilde P_n$ とすれば、正の項の相対誤差は $O(e^{-c\sqrt n})$。コンパクト部分区間での $P_n$ の質量は (5) と (3) で有界となる。従って $I$ の近傍で $\theta=1$ として
$$
 \left\|
    \frac{\phi_R*(\theta\tilde P_n)}{\tilde B_n}-D
 \right\|_{L^1(I)}
 \ll R^{-\epsilon}+(1+R)e^{-c\sqrt n}
$$
が二進の $R$ について成り立つ。(6) の証明は低域の $\phi$ にも使える。例えば十分小さい定数 $\alpha>0$ に対し $R=2^{\lfloor\alpha\sqrt n\rfloor}$ なら右辺も $O(e^{-c'\sqrt n})$ となる。この誤差の定数の数値は出していない。有限計算だけである窓の積分が正と判定するには別の誤差評価が必要である。

[補助検算](check.py)は二数字比較の有理数不等式と、8 桁までの全 9,840 語について、回転、分割した分母の積、二次体内での微分の連鎖律を検査する。出力の最後の表は長さ、$H\le4.1$ の語数、$H>4$ かつ一周期内で最大位置が一つの語数の順である。この検算は極限の主張には使っていない。

```sh
cd research/2026-12-25-revisable/periodic
python3 -BS check.py | diff -u results.json -
```
