# 二数字の連分数に対する一様な $L^1$ 評価

この補題は [Algom, Rodriguez Hertz, Wang, Absolutely Continuous Convolutions and Projections of Fractal Measures](https://arxiv.org/abs/2609.36035) の周波数分解と縮尺平均の着想を用いる。ここでは係数の動く場合に必要な形を、同じ著者の[指数誤差付き更新定理](https://arxiv.org/pdf/2306.01275v2#page=34)から直接示す。後ろに置く語の長さを別の停止規則で決め、前の語の重みは滑らかに望遠和にする。更新を使う元の IFS は一つしかない。

**補題**　$I=[1/3,3/4]$、$K\subset I$ を 1,2 だけの小数連分数の集合とする。$K$ に台を持つ確率測度 $\mu$ とある $\gamma>0$ が存在する。$0<m<M$ を固定し、$f,g:I\to\mathbb R$ を
$$
 m\le |f'|,|g'|\le M,\qquad |f''|,|g''|\le M
$$
を満たす $C^2$ 写像とする。このとき $f_\#\mu*g_\#\mu$ は密度 $p_{f,g}$ を持つ。同じ条件の $\tilde f,\tilde g$ に対し
$$
 \|p_{f,g}-p_{\tilde f,\tilde g}\|_1\le C_{m,M}
 \left(\|f-\tilde f\|_\infty+\|g-\tilde g\|_\infty\right)^\gamma . \tag{S}
$$
$f_\#\mu$ は $x\sim\mu$ のときの $f(x)$ の分布。以下の定数で、$f,g$ に関しては $m,M$ のみに依存してよい。各写像から定数を引いても周波数片の $L^1$ ノルムは変わらない。

## 固定測度と外部入力

二桁写像 $F_w,\ w=11,12,21,22$ は $I$ を内部の互いに離れた四区間に写す。正の微分の最小を $m_w$ とする。行列の下段を $(c_w,d_w)$ とすると
$$
 Z=\sum_w\sqrt{m_w}=\sum_w(c_w\cdot 3/4+d_w)^{-1}=6476/6435>1 .
$$
確率を $p_w=\sqrt{m_w}/Z$ としてベルヌイ測度を写したものを $\mu$ とする。$D>1/2$ を十分小さく $1/2$ に近づければ各 $p_w\le m_w^D$。合成の円筒に対し質量は長さの $D$ 乗の定数倍以下である。全ての連分数写像は微分の最大最小比が一様に有界で、子と親の長さの比には正の一様下界がある。初めて長さが $h$ 以下になった円筒は内部が交わらず、半径 $h$ の球に高々定数個しかかからない。従って
$$
 \mu(B(x,h))\ll h^D . \tag{6}
$$
同じ評価が一様な双 Lipschitz 像にも成り立つ。

この IFS は $C^2$ 変換によって極限集合上で線形にできない。実際、変換を $H$、正の行列式 1 の写像を $F$ とする。そのような共役があれば、共役後の各反復の二階微分も極限集合上で 0 なので
$$
 (\log (F^n)')'(x)=(\log|H'|)'(x)
       -(\log|H'|)'(F^n x)(F^n)'(x).
$$
極限は $F$ によらない。一方、反復の行列下段を $(c_n,d_n)$ とすると左辺は $-2/(x+d_n/c_n)$ であり、$-d_n/c_n=F^{-n}(\infty)$ は負の反発不動点に収束する。$F_{11},F_{22}$ の行列 $U,V$ は $\det(UV-VU)=4$ なので共通固有ベクトルを持たない。この判定は [主証明](README.md) で使う二つの正の帰還行列にも、区間・固定座標の変更を含めて有効である。

$I$ をアフィンに $[0,1]$ に移して [ARHW, Claim 2.1](https://arxiv.org/pdf/2306.01275v2#page=6) の固定世代の誘導系にし、元の区間に戻す。以後一文字 $i$ は誘導後の写像で、$F_v,p_v$ は語順の合成と確率の積を表す。$\mu$ は変わらない。$\sigma(v,z)=-\log F_v'(z)$ と書く。空語を含めて、固定された有界区間に時間変数の台がある非負テスト関数 $\Phi$ に対し、$k$ が十分大きければ
$$
 \sum_v p_v \Phi(F_v(z),\sigma(v,z)-k)
 =\chi^{-1}\int_I\int_{\mathbb R}\Phi(y,t)\,dt\,d\mu(y)
   +O\!\left(e^{-\varepsilon k}\|\Phi\|_{1,3}\right). \tag{7}
$$
ここで $\chi,\varepsilon>0$、$\|\Phi\|_{1,3}$ は位置微分 0,1 階と時間微分 0 から 3 階の全ての組合せの一様ノルムの和。$z$ について一様である。[同 Proposition 3.2](https://arxiv.org/pdf/2306.01275v2#page=34) を使う。変化するテスト関数の扱いのため位置微分もノルムに含めた。同論文 Theorem 3.1 と式 (26) で使う正則部分の作用素ノルムは縦線で $O((1+|\theta|)^{1+\alpha})$, $0<\alpha<1$。固定台のテストの時間 Fourier 変換の $C^1$ ノルムは同じ縦線で三回の部分積分により $O(\|\Phi\|_{1,3}(1+|\theta|)^{-3})$。積が可積分なのでこの一様形で使える。

## 周波数片と二つの縮尺

$\psi$ は Fourier 変換が $1/2\le|\xi|\le2$ に台を持つ Schwartz 関数とし、$\psi_R(x)=R\psi(Rx)$ とする。ある $\omega>0$ に対して
$$
 \|\psi_R*(f_\#\mu*g_\#\mu)\|_1\ll_\psi R^{-\omega},\qquad R\ge2 \tag{8}
$$
を示す。小さな $\beta>0$ は最後に決める。
$$
 R=e^{(2+\beta)k},\qquad \delta=e^{-k},\qquad H=R\delta^2=e^{\beta k}.
$$

第 2 変数は円筒幅が初めて $\delta^2$ 以下になる語 $p$ まで読む。条件付きで $g(F_p(y'))$ の分布となり、$y'\sim\mu$。固定した $x_0\in K$ に対し
$$
 Y_p(y')=\frac{g(F_p(y'))-g(F_p(x_0))}{\delta^2}
$$
は一様に有界な双 Lipschitz 写像である。

第 1 変数は先頭から語 $v$、一文字 $i$、その後に円筒幅が初めて $\delta$ 以下となる語 $s$、残りの無限尾 $x'\sim\mu$ と分ける。$s$ の円筒は $vi$ を取り除いてから測る。$v$ の長さの重複は次の重みで処理する。$\vartheta$ を 0 以下で 0、1 以上で 1 の滑らかな非減少関数とし、$u=F_s(x')$、$t=\sigma(v,F_i(u))-k$ とおいて
$$
 W_{i,u}(t)=\vartheta(t+\sigma(i,u))-\vartheta(t).
$$
この重みは非負で、時間変数の台は固定有界区間にある。無限語を固定して $|v|=0,1,\ldots$ と動かすと、前項の正の項が次の負の項と消える。微分は各接頭語の直後の**実際の尾**で測るからである。従って重みの和は 1。第 1 変数の測度は、各 $v,i,s$ について
$$
 p_v p_i p_s\,
 (f\circ F_v\circ F_i\circ F_s)_\#
 \left(W_{i,u}(\sigma(v,F_i(u))-k)\,d\mu(x')\right)
$$
を足したものである。

ここで $z=F_s(x_0)$ とし、**重みの中だけ**で $u$ を $z$ に置き換える。全変動誤差は $O(\delta)$ である。実際 $|u-z|\le\delta$、全ての $\sigma(v,\cdot)$ は同じ定数で Lipschitz であり、各重みの誤差が $O(\delta)$。さらに各 $i,s$ に対し、関与する $v$ は $|\sigma(v,F_i(z))-k|\le C$ を満たすので $p_v$ の総和が有界である。これには、固定点から独立な文字を一つずつ**外側に**付けると $\sigma$ が毎回正の定数以上増え、所定の幅には定数回しか入らないことを使う。各長さでの語の確率は $p_v$ である。

## 更新で一変数を平均する

$Z_s(x')=(F_s(x')-z)/\delta$ も一様に有界な双 Lipschitz 写像である。$y=F_v(F_i(z))$、$t=\sigma(v,F_i(z))-k$ とする。変更後の重みが非零の範囲で
$$
 f(F_v F_i F_s(x'))=f(y)+\delta^2 A(y,t)Z_s(x')+O(\delta^3),
 \qquad A(y,t)=f'(y)e^{-t}F_i'(z). \tag{9}
$$
これは $f\circ F_v\circ F_i$ の二階微分が $O(\delta)$ であることから従う。実際 $\max F_v'=O(\delta)$、$|F_v''|\ll F_v'$ である。

$\psi_R$ の平行移動の $L^1$ 誤差は移動量の $O(R)$ 倍であり、(9) の費用は $O(H\delta)$。定数平行移動を取り $\delta^2$ をくくると、各 $i,s,p$ で必要な $L^1$ ノルムの上界は三角不等式により
$$
 \sum_v p_v W_{i,z}(t)\,\mathcal N(A(y,t)),\quad
 \mathcal N(a)=\left\|\psi_H*
    \left((a Z_s)_\#\mu*(Y_p)_\#\mu\right)\right\|_1. \tag{10}
$$
その後の $p_i,p_s,p_p$ についての平均は定数を増やさない。

$\mathcal N$ は一様有界で Lipschitz 定数は $O(H)$。幅 $H^{-2}$ の非負の滑らかな近似単位で畳み込み、非負の $\widetilde{\mathcal N}$ に替える。誤差は $O(H^{-1})$、$j\le4$ 階の導関数は $O(H^{2j})$。従って
$\Phi(y,t)=W_{i,z}(t)\widetilde{\mathcal N}(A(y,t))$
は (7) に使えて $\|\Phi\|_{1,3}\ll H^8$。$f$ の二階微分までで足りる。$|\partial_t A|=|A|$ は固定正数以上、固定定数以下なので、(10) は
$$
 \ll H^{-1}+e^{-\varepsilon k}H^8+
  \int_{|a|\le C_1}\mathcal N(a)\,da . \tag{11}
$$

## Fourier 積分

(6) を満たす確率測度 $\tau$ について
$\int_{-B}^B|\widehat\tau(\xi)|^2d\xi\ll B^{1-D}$ ($B\ge1$)。
区間の指示関数を定数倍したガウス関数で上から抑えて Fourier 反転し、
$B\iint e^{-cB^2(x-y)^2}\,d\tau(x)d\tau(y)$ を距離ごとに足せば従う。

$\tau_1=(Z_s)_\#\mu,\ \tau_2=(Y_p)_\#\mu$ に同じ評価を使う。$a$ が有界のとき二つの和は固定有界区間内にあり、ひと回り大きい区間の外での $\psi_H$ との畳み込みの $L^1$ ノルムは任意のべきで減衰する。内部で Cauchy–Schwarz と Plancherel を用いれば
$$
 \left(\int_{|a|\le C_1}\mathcal N(a)\,da\right)^2
 \ll H^{-2}+
 \int_{H/2\le|\xi|\le 2H}|\widehat\tau_2(\xi)|^2
     \int_{|a|\le C_1}|\widehat\tau_1(a\xi)|^2\,da\,d\xi
 \ll H^{-2}+H^{1-2D}.
$$

結局、(8) の左辺は $O(\delta+H\delta+H^{-1}+e^{-\varepsilon k}H^8+H^{1/2-D})$ である。$0<\beta<\min(1,\varepsilon/8)$ とすれば (8) が従う。

## 測度の安定性

滑らかな Fourier 低域切断 $\widehat\phi$ を $[-1,1]$ で 1、$[-2,2]$ 外で 0 に取る。隣接する二進縮尺の切断の差に (8) を使い和を取ると、密度が $L^1$ に存在し、低域近似 $\phi_R*(f_\#\mu*g_\#\mu)$ との $L^1$ 距離は二進の $R$ で $O(R^{-\omega})$。実際低域近似は $L^1$ Cauchy で、測度としての弱極限は元の畳み込みである。二組の写像の一様距離の和を $d$ とすると、低域近似同士の距離は $\|\phi_R'\|_1 d\ll R d$。$0<d<1$ で $R\asymp d^{-1/(1+\omega)}$ を選べば (S) が $\gamma=\omega/(1+\omega)$ で従う。$d\ge1$ と $d=0$ は直ちに従う。
