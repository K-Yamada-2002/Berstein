# 有限個の点を射影変換で補間する条件

2026-12-26 independent review of [PR #129, original §1](https://github.com/K-Yamada-2002/Berstein/blob/38c77d7c4b53edadf7f2d4be3238e7e284e1043b/research/2026-12-25-revisable/alternation/README.md). [Independent proof audit](alternation-audit.md). The full equivalence with (H) in the original draft is not adopted here.

## 1. 有限の補間定理

$0<e\le10^{-3}$ とする。相異なる $x_1<\cdots<x_n$ は $[0,1]$ 内にあり、$0,1/2,1$ を含む。各点に
$$
 x_i-e\le L_i<U_i\le x_i+e
$$
が指定されている。$a<b<c<d$ に対して
$$
 C(a,b,c,d)=\frac{(b-a)(d-c)}{(c-a)(d-b)} .
$$

**補間定理**　$[0,1]$ 上で有限かつ増加する射影変換 $g$ で
$$
 L_i<g(x_i)<U_i\qquad(1\le i\le n)
$$
となるものが存在するための必要十分条件は次の三つである。

* $i<j$ なら $L_i<U_j$。
* $i<j<k<l$、$A=(L_i,U_j,L_k,U_l)$ が狭義増加なら
  $C(x_i,x_j,x_k,x_l)<C(A)$。
* $i<j<k<l$、$A=(U_i,L_j,U_k,L_l)$ が狭義増加なら
  $C(x_i,x_j,x_k,x_l)>C(A)$。

成立するとき $g(x)=(a x+b)/(1+c x)$ で $|a-1|,|b|,|c|<24e$ とできる。

必要性は複比の不変性と単調性から従う。$C$ の各座標についての偏微分の符号は順に $-,+,-,+$ である。二つの狭義増加な四つ組の間を線分で結んでも狭義増加なので比較は有効である。

十分性の証明では $|a-1|,|b|,|c|\le1/4$ の閉箱で
$$
 \sigma=\min_i\{g(x_i)-L_i,\ U_i-g(x_i)\}
$$
を最大にする。箱内では $a-bc>0$ である。恒等写像で $\sigma>-e$ だから、最大点で $|g(x)-x|<2e$ が $x=0,1/2,1$ で成り立つ。$E(x)=(a-1)x+b-cx^2$ と書くとこの三点で $|E(x)|<2.5e$、$|b|<2e$。従って
$$
 |c|=|4E(1/2)-2E(1)-2b|<19e,\qquad |a-1|<24e.
$$
こうして最大点は箱の内部にある。$\sigma>0$ なら完了。

$\sigma\le0$ と仮定する。最小値を取る制約が下端なら記号 L、上端なら U を付け、他の点は消す。$L_i<U_i$ なので同じ点に二つの記号は付かない。もし L,U の交替が 2 回以下なら、L の点で正、U の点で負の二次以下の多項式を作れる。単に各交替の間に零点を置けばよい。一方、$g$ の係数の微小変化の一次部は
$$
 \frac{(\dot a x+\dot b)(1+cx)-(a x+b)\dot c x}{(1+cx)^2}.
$$
分子には二次以下の任意の多項式を指定できる。定数、一次、二次の順に、定数は $\dot b$、残る二元の係数行列の行列式は $-a+bc\ne0$。従って全ての有効な制約を同時に改善でき、最大性に反する。

よって L,U,L,U または U,L,U,L の四点が順に取れる。最初の場合、$g(x_i)\le L_i,\ g(x_j)\ge U_j,\ g(x_k)\le L_k,\ g(x_l)\ge U_l$。$U_j<L_k$ は増加性から従い、$L_i<U_j,\ L_k<U_l$ は第一条件である。したがって $A$ は狭義増加で、複比の不変性と単調性から $C(x_i,x_j,x_k,x_l)\ge C(A)$。第二条件に反する。他方の交替でも $U_i<L_j,\ U_k<L_l$ が増加性から、$L_j<U_k$ が第一条件から従う。第三条件に反する。これで補間定理を得た。
