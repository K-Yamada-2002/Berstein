# Fibers at endpoints of genuine Markov gaps

Independent mathematical audit and expanded proof, 2026-12-26 JST.
Source in review: [PR #131, head d20e84e](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/zero.md), with its [endpoint argument](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/endpoints.md). This proof does not use the proposed pressure asymptotic, renewal theorem, local absolute continuity, or #127's numerical computations. No literature-priority assertion.

## Theorem and scope

Let $(a,b)$ be a bounded complementary component of the classical Markov spectrum, so $a,b\in M$ and $(a,b)\cap M=\varnothing$. Write
$$h_i(u)=u_i+[0;u_{i-1},\ldots]+[0;u_{i+1},\ldots],\qquad X_t=\{u:\sup_i h_i(u)\le t\}.$$
All witnesses of height $\le b+r$ for $0\le r<1$ sufficiently small use the alphabet $\mathcal A=\{1,\ldots,A\}$, $A=\lfloor b\rfloor$.

1. $X_a$ is an SFT. The family of centered witnesses $u\in X_a$ with $h_0(u)=a$ is finite, and both arms of each are eventually periodic.
2. At the right endpoint define
$$D_b(r)=\{(x,y):u\in X_{b+r},\ |h_0(u)-b|\le r, x=[0;u_{-1},\ldots],\ y=[0;u_1,\ldots]\}.$$
Then $N_r(D_b(r))=r^{-o(1)}$, with balls in the maximum norm. In particular the exact centered pair fiber at $b$ has upper box dimension zero, and so do its two individual projections.
3. Every invariant probability measure of $X_b$ supported on $X_b\setminus X_a$ has entropy zero. More generally, this holds for the conditional probability given that set whenever it has positive mass.

Here the global height bound matters. An equality fiber of sums of arbitrary exterior CF Cantor sets need not have dimension zero. This argument establishes necessary conditions for a genuine gap, not a new gap in the Berstein interval.

## 1. A finite local marker and the left endpoint

Work throughout in the compact full bilateral shift on $\mathcal A$. For $r$ sufficiently small, every relevant witness uses this alphabet because $u_i<h_i(u)\le b+r<A+1$. The same alphabet suffices for $X_a$. Let $T$ denote the shift $(Tu)_i=u_{i+1}$.

Choose $\eta>0$ with $3\eta<b-a$. By uniform continuity of $h_0$, choose radius $k$ such that two words agreeing on $[-k,k]$ have heights differing by less than $\eta$. Declare a centered window marked if its height has minimum strictly greater than $a+\eta$ over every extension in the full shift. Let $F$ be the clopen set of marked centered windows. This definition is reflection invariant. Then
$$
 u\in F\Rightarrow h_0(u)>a+\eta,\qquad
 u\notin F\Rightarrow h_0(u)<a+2\eta<b .
$$
The shift forbidding all marked windows is exactly $X_a$: one inclusion is immediate; for the other, a word avoiding every marker has supremum at most $a+2\eta<b$, and that supremum belongs to $M$, hence is at most $a$. Thus $X_a$ is an SFT, represented by its finite overlap graph on length-$2k$ windows.

Fix a centered edge of this graph which extends to a bilateral path. Its central label and left and right choices are independent. If a word in $X_a$ has central height $a$, each outward fractional value must be the maximum afforded by that edge separately; otherwise replacing only that arm by a larger admissible value would give a word of $X_a$ with central height greater than $a$. A maximum exists by compactness. Maximizing a fractional continued fraction is alternating lexicographic optimization: among possible continuations use the largest or smallest next digit as required by parity, retaining precisely the reachable states from which an infinite tail still exists. In a finite graph the pair (set of possible states, parity) evolves deterministically. It eventually repeats, so its maximizing digit tail is eventually periodic. Each edge gives at most one pair of maximizing tails because CF expansions of irrational tails are unique. Finitely many edges prove part 1. In particular the endpoint is a sum of two quadratic irrational tails and an integer (algebraic degree at most four).

## 2. Uniform prediction at marked windows

For a finite positive-digit word $w$, let $F_w$ be the composition, in word order, of $z\mapsto 1/(d+z)$; let $Q_w$ denote the bottom-right entry of the associated product of matrices $\begin{pmatrix}0&1\\1&d\end{pmatrix}$ and $\ell_w=Q_w^{-2}$. For the empty word $\ell=1$. We repeatedly use, for $z\in[0,1]$,
$$
 \ell_w/4\le |F'_w(z)|\le\ell_w,\quad
 \ell_v\ell_w/4\le\ell_{vw}\le\ell_v\ell_w,\quad
 \ell_w\le 2^{1-|w|},\quad
 \ell_{wd}\ge c\ell_w,\quad c=(A+1)^{-2}.
$$
The denominator recurrence gives the last two bounds. Also $\ell_{w^{\rm rev}}=\ell_w$ by transposition.

Set $S=\bigcup_{j\in\mathbb Z}T^jF$. By the characterization of $X_a$, restricted to $X_b$ this is exactly $X_b\setminus X_a$. For a word with every $h_i<b$ define
$$
 \rho_-(u)=\inf_{i\le0}\frac{b-h_i(u)}{\ell_{u_{i+1}\cdots u_0}},\qquad
 \rho_+(u)=\inf_{i\ge1}\frac{b-h_i(u)}{\ell_{u_{i-1}\cdots u_1}}.
$$
The two conditions $\rho_\pm=0$ are each shift invariant on this subset: moving the cut a fixed finite distance multiplies the relevant denominators by factors bounded away from zero and infinity (the quasiproduct estimates), and removes or adds only finitely many strictly positive terms.

Let $\mu$ be an invariant probability on $X_b$ with $\mu(S)>0$ and normalize its restriction to $S$. First, on the subset having any finite position of height $b$, recurrence applied to the set $h_0=b$ gives almost surely infinitely many such positions (shift the null exceptional set over all integers). The elementary three-equal-heights identity gives periodicity. For completeness, at two distinct centers $i<j$ write the matrix of the intermediate word as $(p\ q;r\ s)$, determinant $\sigma=\pm1$, and outer tails as $x=[0;u_{i-1},\ldots], y=[0;u_{j+1},\ldots]$. With $U=u_i+x+q/s$, $V=u_j+y+r/s$, one has
$$h_i=U+\sigma/(s^2V),\quad h_j=V+\sigma/(s^2U),\quad h_i-h_j=(U-V)(1+\sigma/(s^2UV)).$$
The factor is strictly positive. Three equal centers imply that both further exterior tails are rational translates of the first exterior tail. Between consecutive centers the tails are related by a nonconstant CF fractional-linear map with positive denominator slope. This gives a genuine quadratic equation, so the word is eventually periodic in both directions. Repeatedly visiting a cylinder of one's own word then forces bilateral periodicity. Alternatively use the [stronger three-height theorem](../../research/2026-12-25-height-multiplicity/README.md) already on main.

Consider the remaining invariant set, on which all $h_i<b$. For any $\gamma>0$, the set $F\cap\{\rho_-,\rho_+\ge\gamma\}$ has measure zero. Otherwise choose $N>k$ with $2\cdot2^{1-N}<\gamma$ and a positive-measure subset fixing the entire window $[-N,N]$. Recurrence gives a member $u$ returning to that subset after $n>2N$. Replace $u$ by bilateral periodic repetitions of $u_1\cdots u_n$. For $1\le i\le n$ its height at $i$ differs from that in $u$ by at most
$$
 2^{1-N}(\ell_{u_{i-1}\cdots u_1}+\ell_{u_{i+1}\cdots u_n}).
$$
This follows by transporting the discrepancies at the two cuts through their common finite CF words; the fixed seam neighborhoods agree for at least $N$ digits. At the two cuts $\rho_+(u)\ge\gamma$ and $\rho_-(T^nu)\ge\gamma$ give the lower bound $\gamma$ times the maximum of these two $\ell$s for the original deficit $b-h_i(u)$. Thus all new heights are strictly less than $b$. The marked window at $n$ persists because $N>k$, so the new periodic Markov value exceeds $a$, a contradiction. Taking the union over $\gamma=1/m$ and shifts shows that almost surely at least one of $\rho_-=0,\rho_+=0$ holds on the remaining set in $S$.

For fixed infinite past through position 0, the constraints $h_i\le b$ for $i\le0$ restrict the future real value $z=[0;u_1,\ldots]$ to a closed interval $J\subset[0,1]$ (each is a one-sided inequality of a strictly monotone fractional-linear function). If $z$ is interior to $J$, let $d>0$ be its distance to the endpoints. The lower derivative bound gives $b-h_i\ge (d/4)\ell_{u_{i+1}\cdots u_0}$ for every $i\le0$: move distance $d$ towards the endpoint increasing that height. Thus $\rho_->0$. On $\{\rho_-=0\}$, only the two endpoints of $J$ can occur as future values, and consequently at most two future digit sequences can follow the same past. This assertion is measurable: the endpoints are suprema and infima of countably many continuous-in-the-past constraints. At $\rho_+=0$ the reverse claim holds. For a stationary finite-alphabet process, the conditional entropy of a future block of length $L$ given the entire infinite past is $Lh$, where $h$ is its entropy rate (the chain rule and convergence of finite-past conditional entropy prove this identity). If there are at most two possible futures, $Lh\le\log2$ for every $L$, hence $h=0$. The same applies in reverse, since block entropies are unchanged by reversal. Periodic words likewise have conditional entropy zero (their past determines their future). Disjointly partition the invariant set into the finite-height-attaining part and the two alternatives just proved. A finite mixture of zero-rate processes has zero rate because the component label costs at most $\log 3$. This proves part 3.

Here is the uniform finite prediction consequence used below. For any finite union $H$ of shifts of $F$, any positive integer $L$ and $\epsilon>0$, there exist finitely many prediction tables, each mapping a finite block immediately preceding a cut to a proposed next $L$ digits, and numbers $r_0>0,N_0<\infty$, with the following property. For every $0\le r<r_0$, $u\in X_{b+r}$ and $N\ge N_0$, one of the tables makes fewer than $\epsilon N$ wrong predictions at cuts $j\mid j+1$ with $1\le j\le N$ and $T^ju\in H$.

Indeed, for each invariant probability on $X_b$, restrict to $S$ if its mass there is positive. The conditional block entropy at finite past length tends to zero as that length increases; the maximum-probability block predictor has error probability at most that entropy ($1-p_{\max}\le-\log p_{\max}$). Pick a table with total error on $H\subset S$ less than $\epsilon/2$. If $S$ has measure zero any table works. The error event on $H$ is clopen, so the measures with error less than $\epsilon$ form a weakly open neighborhood. The compact set of invariant probabilities on $X_b$ admits a finite subcover. If the asserted uniformity failed, choose $r\to0$, $N\to\infty$, and violating words $u\in X_{b+r}$. Their empirical probabilities $N^{-1}\sum_{j=1}^N\delta_{T^ju}$ have a limit point that is invariant and supported on $X_b$ by continuity and compactness. It is in one of those open neighborhoods, contradicting the violating sequence. This proves the claimed simultaneous bounds; it is not an assertion of a single table working for all invariant measures.

## 3. Stopping scales and why simultaneous changes fail

Choose an integer $K$ large enough that $\gamma=2^{-K}<c$. Put $R_j=2^{-Kj}$. In each outward arm, stop at the *first* prefix with $\ell\le R_j$, so its actual scale lies in $(cR_j,R_j]$. From step $j$ to $j+1$ each outward prefix grows by at least one digit and by at most $L=K+2$ digits: the first fact follows from $R_{j+1}<cR_j$, the second from the upper quasiproduct bound and $\ell_w\le2^{1-|w|}$. At a fixed scale $R_j$ all stop cylinders meeting an interval of length $C R_j$ number at most $C_A(1+C)$, uniformly in $j,K$. To see this, fractional values use the invariant hull
$$J_A=[1/(A+1),(A+1)/(A+2)].$$
Images $F_d(J_A)$ for adjacent digits are separated by a positive gap (the hull has diameter less than 1). Two distinct first-stop words have a maximal common prefix of scale strictly greater than $R_j$; the lower derivative estimate transports the one-digit gap to separation at least a fixed positive multiple of $R_j$. This proves the bound, including for singleton intervals. Each stop cylinder itself has diameter at most $R_j$.

Take a pair in $D_b(r)$ with an actual witness $u$, $r>0$. Its central digit $e$ lies in $\mathcal A$, and $|x+y-(b-e)|\le r$. At the current stage let the left stop length be $m$, right $n$. Choose an integer $I$ so that $2^{1-i}<\gamma c/8$ for $i>I$, and require
$$r\le c\gamma R_j/16. \tag{1}$$
An initial finite number of stages (depending only on $K$, the given gap and the prediction tables later used) may be discarded from this discussion. Thus assume $m,n>\max(I,2k)$ and $r+2R_j<b-a$.

Call the right change possible if, holding the entire left arm and right prefix through $n$ fixed, there exists a replacement tail such that:

* The new right arm value is $y'\le y-r$, with no marked center at $i>n$.
* For $I<i\le n$ the new heights satisfy
$$b-h'_i\ge\gamma\ell_{u_{i+1}\cdots u_n}.\tag{2}$$
Use the reflected definition on the left.

Set $B=4c^{-I}+4$. If
$$b-h_i>B R_j\quad(0<|i|\le I),\tag{3}$$
then both changes cannot be possible. Suppose they are, and perform both independently determined tail replacements simultaneously. The marked-window status outside $[-m,n]$ is unaffected by the opposite replacement because its radius-$k$ window is disjoint from the digits beyond the opposite cut ($m,n>2k$). In the middle, neither replacement changes the fixed digits $u_{-m}\cdots u_n$. Consequently every height outside is at most $a+2\eta$. At the center the new height is at most $b-r$ and at least $b-r-2R_j>a$. For $0<i\le I$, the opposite-side perturbation is transported by $F_{u_{i-1}\cdots u_0}(x)$, where $x$ is the entire left fractional arm from the origin. Its value changes by at most $R_j$ at the origin because the left stopped word is unchanged. Thus the change at $i$ is at most $R_j\ell_{u_{i-1}\cdots u_0}\le R_j$. The same-side perturbation is transported by $F_{u_{i+1}\cdots u_n}(z)$, where $z$ is the exterior right value after the cut, changing by at most 1; it costs at most $4c^{-I}R_j$, since $\ell_{u_{i+1}\cdots u_n}\le 4c^{-I}R_j$ follows by removing the first $i$ digits of the right stopped prefix. Indeed its scale is at least $c^i$, and the lower product bound gives $c^i\ell_{u_{i+1}\cdots u_n}/4\le\ell_{u_1\cdots u_n}\le R_j$. Reflect this for $-I\le i<0$. Thus (3) ensures these central neighbors remain strictly below $b$. At $I<i\le n$, (2) supplies slack after the right change, and the subsequent left change alters height by at most
$$R_j\ell_{u_{i-1}\cdots u_0}\le R_j2^{1-i}<\gamma cR_j/8
\le\gamma\ell_{u_{i+1}\cdots u_n}/8.$$
For the final inequality, a suffix of a stopped word has scale at least that of the whole word, by the upper product estimate, and the stop scale exceeds $cR_j$. Thus these positions are strictly below $b$ too; reverse for the other side. We have constructed a full bilateral word with center above $a$, finitely many central heights strictly below $b$, and uniform outer height bound $a+2\eta<b$. Its supremum lies in the gap, contradiction.

If (3) fails, the *total* number of possible stop pairs at this stage over all violating actual words in $D_b(r)$ is bounded by a constant depending on $K$ only (and the fixed gap/alphabet). Indeed some second position with $0<|i|\le I$ is within $O_K(R_j)$ of height $b$, as is the central site by (1). Fix the sign and position of that second center and all intervening digits, a finite number of choices. Use the two-center formula from Section 2. Since $U,V\ge 1+1/(A+1)$, the coefficient in the difference identity is bounded below by a positive constant. Hence $|U-V|=O_K(R_j)$ and
$$U+\sigma/(s^2U)=b+O_K(R_j).$$
The derivative of the left-hand side is bounded away from zero on this range. Therefore the two extreme exterior tails each belong to intervals of length $O_K(R_j)$, for the fixed intervening digits. Applying the finite connecting CF maps (Lipschitz on $[0,1]$) returns to the original two centered arms and preserves these upper length bounds. The stopping-cylinder separation bound now gives $O_K(1)$ pairs. For any actual word, once (3) becomes true it stays true because $R_j$ decreases. This observation will let us skip all earlier stages by recording the last failure.

## 4. The three alternatives for a non-changeable arm

The two stopped prefixes are known. Suppose the right change is impossible, and write $z=[0;u_{n+1},\ldots]$. Approximate the original left tail by the known left stop word followed by infinite ones. The resulting height at $I<i\le n$ is a computable fractional-linear function of a candidate right exterior $v\in[0,1]$, denoted $g_i(v)$ (the left contribution is constant). The error of the left approximation is at most $\gamma\ell_{u_{i+1}\cdots u_n}/8$ by the preceding transport estimate. Hence the true $z$ belongs, by (1), to the closed interval
$$Q=\bigcap_{I<i\le n}\{v\in[0,1]: g_i(v)\le b+\gamma\ell_{u_{i+1}\cdots u_n}/4\}.$$
This interval depends only on the two known stopped prefixes. Each constraint is monotone; if it is vacuous, include the whole interval.

We have at least one of the following:

(A) $z$ lies within $10\gamma$ of one of the endpoints of $Q$.

(B) Let $Q'$ be $Q$ trimmed by $8\gamma$ at both ends; let $E$ be the set of fractional values in $Q'$ of infinite right exteriors that have no marks at any $i>n$. Then $E\ne\varnothing$, and $z$ lies within $2\gamma$ of its endpoint in the direction that minimizes $F_{u_1\cdots u_n}(v)$ (smallest or largest depending on parity).

(C) Some marked center occurs at a position $n+l$ with $1\le l\le M+V$, where $M$ is fixed with $2^{1-M}<\gamma$ and $V=A^{2k}+1$.

Here $E$ is compact and depends only on the known stopped words: when $n>2k$, checking these marks uses the fixed terminal digits of the right stopped word and the right continuation, not the left unknown tail. Every $v\in Q'$ satisfies (2). For each $i$, moving towards the endpoint of $Q$ which increases $g_i$ by a distance at least $8\gamma$ ensures a decrease of at least $2\gamma\ell_{u_{i+1}\cdots u_n}$ in the direction back toward $v$, by the lower derivative bound. Combining this with the slack $+\gamma\ell/4$ and left approximation error $\gamma\ell/8$ proves (2) even near an endpoint where some other constraint is active.

Suppose (A) and (C) both fail. In the overlap graph reading the windows centered at $n+1,\ldots,n+M+V$, every edge is unmarked. After the first $M$ centers the path visits at least $V$ vertices; two coincide because the number of vertices is at most $A^{2k}$. Following the path until the first of these repeated states and then repeating the loop gives an infinite unmarked right continuation, preserving the first $M$ exterior digits. Its fractional value is within $\gamma$ of $z$. Since $z$ is farther than $10\gamma$ from the endpoints of $Q$, the resulting value belongs to $Q'$ and thus to $E$. In particular $E$ is nonempty. If its extremum in the minimizing direction were farther than $2\gamma$ from $z$, the existence of this nearby point forces the extremum to lie on the decreasing side of $z$. Using it would decrease $y$ by more than $2\gamma cR_j/4>r$ by (1) and the lower derivative bound, satisfy (2), and create no outer marks by definition of $E$. This would be a possible right change, contradiction. Therefore (B) holds. This proves the three alternatives. No infinite search of $E$ is needed for the counting theorem; the set is used as a uniquely determined mathematical object once the stopped words are fixed, not claimed to be effectively computed.

## 5. Counting stopped prefixes uniformly

Fix $K$ and use the finite predictions of Section 2 for $H=\bigcup_{l=1}^{M+V}T^{-l}F$, $L=K+2$, and $\epsilon=L^{-2}$. By reflection use the same method on the left. For each actual word in $D_b(r)$ choose one successful table per direction. Let $j_*$ be the last stage satisfying (1), and put $J_*=j_*+1$. For sufficiently small $r$ this is well-defined, tends to infinity, and
$$16r/c\le R_{J_*}<16r/(c\gamma).$$
The omitted first finitely many stages account for a constant number of stop pairs; take enough stages that every known stopped prefix includes any table's finite input length. Apply the uniform prediction claim to length $N=LJ_*$ in each direction, since every positive cut length through stage $J_*$ is at most that number. The actual sequences use both tables with at most $2\epsilon LJ_*=2J_*/L$ error-bearing cut positions in total over the two directions. Within each arm successive cuts are distinct. Thus among stages using a prediction at most $2J_*/L$ can require a correction. These assertions refer to actual infinite words; intermediary candidate stop pairs need not all extend to actual witnesses.

After (3) holds, at least one side is non-changeable (Section 3). Record the choice of side and one of (A),(B),(C) for that arm, a bounded amount of information per stage. For (A) and (B), $v$ is in one of at most two intervals of length at most $20\gamma$ determined by the recorded stopped words. Its current outward fractional value is thereby in an interval of length at most $20\gamma R_j=20R_{j+1}$. The other fractional value is consequently confined by the relation $|x+y-(b-e)|\le r$ to an interval of length at most $20R_{j+1}+2r$. By (1) and the stopping-cylinder separation bound, there are at most $C_A$ next stop pairs, a constant **independent of $K$ and $r$**.

For (C), the cut qualifies for the chosen table by its definition. If the table is correct, knowing the next $L$ digits uniquely determines the next stopped word on that arm; its cylinder has diameter at most $R_{j+1}$, so the other arm again has at most $C_A$ possibilities. If the table is wrong, encode the actual next $L$ digits in at most $A^L$ ways and apply the same bound. Record whether the prediction is right or wrong; the two choices multiply the bound per stage by only 2. The resulting constant per stage is independent of $K$ despite the tables and their context lengths depending on $K$.

If (3) was not true initially at the retained stages, skip through the final failing stage (if any). Record its index and one of the $O_K(1)$ stop pairs from Section 3. The one step after that stage can be recorded in at most $A^{2L}$ ways, a constant for fixed $K$. Once (3) holds it remains true, and the preceding stage encoding applies. This includes the case where the final stage fails (nothing further is needed), and the case with no failure (record the initial retained pair).

Fixing also the central digit, the total number of possible stop pairs at stage $J_*$ is consequently at most
$$C(K)(1+J_*)C_0^{J_*}(A^L)^{2J_*/L},$$
with $C_0$ independent of $K,r$. The finite number of prediction tables and of initial choices for each fixed $K$ is absorbed into $C(K)$. To justify the count concretely, first enumerate the finite table choices and last-failure data, and use a rooted tree of stage encodings. Include the success/failure bit in the fixed alphabet of constant-size choices at each stage; each path then has at most $2J_*/L$ correction symbols, costing at most $A^L$ each. No independent choice of correction positions is omitted. At each leaf the final paired cylinder lies in a square of side $R_{J_*}$, which costs only $O_K(1)$ balls of radius $r$. Thus
$$\limsup_{r\downarrow0}\frac{\log N_r(D_b(r))}{\log(1/r)}
\le\frac{\log C_0+2\log A}{K\log2}.$$
Let $K\to\infty$. The ratio is nonnegative in the limit: $D_b(r)$ is nonempty since a maximizing subsequence of a Markov witness of height $b$ has a centered subsequential limit of the same height (compactness). This proves $N_r(D_b(r))=r^{-o(1)}$. The exact centered fiber is contained in each near-height fiber; its projections are 1-Lipschitz. The upper box, packing and Hausdorff dimension conclusions follow, completing part 2.

## 6. Additional analytical corollary: the equilibrium measures at the bottom of a right-end fiber

The entropy result has a simple thermodynamic consequence, independently of the quantitative pressure-window estimates in the draft stack. For $u\in X_b$, put $x(u)=[0;u_1,u_2,\ldots]$ and use the one-step geometric potential $\varphi_s(u)=2s\log x(u)$. For $s>0$ it satisfies
$$\varphi_s\le -s\kappa_A<0,\qquad\kappa_A=-2\log((A+1)/(A+2)).$$
It is continuous. For any invariant probability supported in $S=X_b\setminus X_a$, part 3 gives $h+\int\varphi_s\le-s\kappa_A$. The variational principle on the compact shift, and affinity of metric entropy under invariant measure decomposition, give
$$P_{X_a}(\varphi_s)\le P_{X_b}(\varphi_s)
\le\max(P_{X_a}(\varphi_s),-s\kappa_A).$$
Consequently whenever $P_{X_a}(\varphi_s)>-s\kappa_A$, the pressures agree, and all equilibrium measures for $X_b$ at that potential are supported on $X_a$ (and are exactly the equilibrium measures there). To check the equality of measures, decompose each invariant probability into its normalized restrictions to the two invariant sets; a positive weight on $S$ gives a strict loss under this hypothesis.

If $d(a)>0$ is the dimension of the fractional CF tail projection of $X_a$, the standard pressure formula gives $P_{X_a}(\varphi_{d(a)})=0$. This formula follows directly from CF cylinders and bounded distortion: length-$n$ cylinder diameter is comparable to $Q_w^{-2}$, potential sums have weights comparable to $Q_w^{-2s}$, and the usual stopping-cylinder cover/mass argument yields the pressure zero. The comparison above proves $P_{X_b}(\varphi_{d(a)})=0$ as well, hence $d(b)=d(a)$ and equality of equilibrium sets at the common dimension. In fact the pressures agree in an open neighborhood of $s=d(a)$ by continuity in $s$. This corollary is consistent with known continuity of the arm dimension; it gives a direct description of the absence of *new positive-pressure equilibrium states* at a right gap endpoint, not a novelty claim for continuity itself. In our target range $a>4$ the full alphabet $\{1,2\}$ already has positive dimension and height below 4, so $d(a)>0$.

## Audit decisions and reproducibility

This is an independent paper proof: no numerical experiments, floating-point approximations or imported certificate results are used. It expands the essential compactness and counting details of the pinned draft: (i) the strictly uniform finite predictor family is for a finite union of shifts of the marker, (ii) stopping lengths and constants are separated from the variable $K$, (iii) the possible change comparison needs the pair *and* the global $b+r$ bound, (iv) the second-near-maximum case is counted over all witnesses collectively rather than multiplying $O_K(1)$ choices at every scale, and (v) the correction positions are charged among the constant per-stage symbols. The entropy proof is self-contained except standard recurrence and stationary-process entropy facts, and the pressure corollary uses the standard variational principle.

In the Berstein repository, the exact positive-dimensional fibers at $4.1$ and $4.3$ already independently established are incompatible with being either endpoint of a genuine Markov gap (finite representation at a left endpoint, box dimension zero at a right endpoint). This agrees with the independent two-sided spectral accumulation for the matched-return rational witnesses; it does not assert these points are interior or exclude gaps accumulating at them. No assertion is made here about arbitrary compact CF sumsets, analogous arbitrary Lagrange-only gaps, the unverified #130--134 analytical chain, or the full Berstein conjecture.
