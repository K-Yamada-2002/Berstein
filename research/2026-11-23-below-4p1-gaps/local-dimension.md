# Exterior local dimension at 18 endpoints

At every one of the 18 endpoints of the nine exact gaps below 4.1, the intersection of either full spectrum with **every neighborhood on the side opposite the gap** has Hausdorff dimension 1. In addition, a one-variable construction gives explicit Cantor subsets of dimension at least \(11/20\) in those neighborhoods without using an arithmetic-sum theorem.

The first 16 endpoints are recorded in the [gap proofs](README.md). The other two are the endpoints of the 4.080495 gap of [Erazo–Matheus–Moreira, Proposition 5.1](https://arxiv.org/html/2611.27731v1#S5). The replay uses their exact words, with outward prefixes rephased by moving some period digits into the prefix. This statement concerns **the spectra themselves**, not their topological boundaries, and implies neither positive Lebesgue measure nor interior.

## A free-tail Cantor set

Let \(K\) be the set of fractional continued fractions given by concatenations of the prefix-free code 1, 21, 22, 232, 2332, 23332. Each word begins and ends in 1 or 2. The language avoids 13 and 31, even on reversal; thus a digit 3 in a free tail has height at most \(3+2/(2+1/4)=35/9\), also when the free tail is joined at a code boundary to a separator 22.

The six Möbius maps leave \(I=[1/3,3/4]\) invariant, with disjoint images. For the 7,776 maps of five codewords, the minimum derivative magnitude \(m_j\) on \(I\) is \((4/(3c+4d))^2\), where \((c,d)\) is the bottom row of the forward matrix. Their \(11/20\)-powers have sum at least 1.004506036 by outward integer comparisons. This proves \(\dim_H K\ge 11/20\): use weights \(m_j^{11/20}/\sum_i m_i^{11/20}\). A cylinder then has mass at most its length to that power, divided by \(|I|^{11/20}\). The continued-fraction compositions have uniformly bounded distortion on \(I\): for nonempty words, \(0<c/d\le1\) and the derivative magnitude is \(1/(ct+d)^2\). Stopping at length \(r\), each disjoint stopping cylinder has length at least a fixed positive multiple of \(r\) by bounded distortion and the finitely many child ratios. Thus any interval of length \(2r\) meets only a bounded number, yielding the Frostman bound.

## Two independent splices

At an endpoint \(e\), keep the two original finite arms and increasingly long segments of their periodic parts, ending at the two certified phases. Call these words \(A,B\) in outward order. Append a separator 22 and an independently chosen element of \(K\) to **each** arm. For each endpoint the exact replay checks a rational floor strictly below \(e\) and strictly above the uniform upper bounds at all nonmarked 3-positions. There are 639 distinct core and pure-period windows of radius 29 and 509 tested 3-positions near the 36 splices. Splice checks allow arbitrary ternary continuations at their open ends. Each retained periodic section is at least twice the radius plus one period, so the core, pure-period, and splice window lists remain valid when complete periods are added. The core and two splices are separated by more than a window radius. All 1 and 2 heights are at most 3.6 and all free-tail 3 heights at most \(35/9\), below every floor.

Keep all original maximizing centers (two at the three tied endpoints identified in the gap proof). As both cuts recede in their checked phases, these heights converge uniformly in the free tails to \(e\). In particular they lie above the floor once the cuts are long enough. Thus the Markov value is the maximum over the same finite marked set.

For two free tails, truncate them at codeword boundaries to obtain words \(U,V\), and periodically repeat
\[
 {\rm rev}(U)\,22\,{\rm rev}(A)\,3\,B\,22\,V\,22 .
\]
The two certified splices remain safe by reflection and the universal tail bounds. The seam between the free words uses 22; it and both free words obey the same low-height estimate. Holding \(A,B\) fixed while the free truncations grow, the finitely many marked heights converge to those in the bi-infinite splice. The other heights stay below the floor. The periodic maxima therefore converge to the Markov value of the splice, which belongs to \(L\) by closedness. A one-variable variant leaves the opposite arm periodic, uses its certified splice only in periodic approximants with that arm also tending to infinite length, and gives the same conclusion.

## Dimension one

At fixed long cut lengths, each marked height is \(3+\phi_j(x)+\psi_j(y)\) on \(K\times K\), where \(\phi_j,\psi_j\) are nonsingular continued-fraction Möbius maps on \(I\). The closed sets where a given peak is a maximizer cover \(K\times K\). At least one has nonempty relative interior (a finite union of closed sets with empty interior cannot cover). It contains a product of two cylinders of \(K\). On that product the maximum equals a single marked height, even if some other peaks tie.

The [arithmetic-sum theorem and Proposition 1 of Moreira, §§2–3](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf) apply. The prefix-free complete-shift \(K\) is a non-essentially affine regular Gauss–Cantor set. Each cylinder and each Möbius image used here is smoothly conjugate to \(K\), hence is regular and non-essentially affine, with unchanged dimension. The image of the winning product is therefore a translated arithmetic sum of dimension \(\min(1,2\dim_H K)=1\). For every small neighborhood of \(e\), uniform convergence puts such a set inside the neighborhood and in \(L\cap M\). Removing the singleton \(e\) leaves dimension 1. The opposite half of a sufficiently small neighborhood lies in the gap, so the dimension-1 subset is entirely on the exterior side.

For the explicit one-variable lower bound, the finitely many closed winning sets likewise contain a cylinder on which the Markov value is a single bi-Lipschitz Möbius image plus a constant. A subcylinder can avoid the at-most-one preimage of \(e\), giving a compact Cantor subset strictly outside the gap of dimension at least \(11/20\).

For the eight lowest endpoints, this dimension-one conclusion also follows from nonisolation and [Erazo–Jeffreys–Moreira, Theorem 1.1](https://seis.bristol.ac.uk/~pk20963/pdf/d_loc_and_new_M-L.pdf#page=3) on their good interval [3.944054, 3.971606). The two-splice argument does not require that interval hypothesis and gives the same conclusion at the ten higher endpoints considered here.

## Reproduction

Run from this directory:

    node local-dimension.cjs
    node audit-local-splice.cjs
    node audit-local-ifs.cjs

The independent splice replay uses forward matrices with radius 33 (1,962 raw core/period positions and 588 splice positions). The independent IFS replay also checks disjointness and the integer pressure sum. The numerical routines certify the finite continued-fraction inequalities, not the cited arithmetic-sum theorem.
