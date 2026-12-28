# Every right endpoint of a Markov gap

There is a second argument without any hypothesis on ordered exits.
It uses a genuine gap of $M$ on the left. The saving is uniform
in the magnification, with no explicit rate in the dimension parameter.

**Proposition.** Let $(a,b)$ be any bounded complementary interval
of the classical Markov spectrum. For every $\alpha>0$,
$0\le\epsilon\le r<R\le1$ and every interval $I$ of length $2R$,
$$
 N_r\{(x,y)\in D_b(\epsilon):x\in I\}
             \le C(a,b,\alpha)(R/r)^\alpha.                    \tag{1}
$$
The reflected assertion holds as well. In particular the Assouad
dimensions of $D_b(0)$ and of both its projections are zero.

## Why the count localizes

Use the [previous endpoint-fiber theorem](../../theory/verified/gap-endpoint-fibers.md).
We give the details that change when the starting scale is variable.
Counting prefixes from the origin all the way down to $r$ would give
a loss depending on $1/r$, which need not be bounded by any fixed
power of $R/r$.

By inclusion take $\epsilon=r$. For small enough $r$ let $A=\lfloor b\rfloor$
be the alphabet bound. Write $c=(A+1)^{-2}$, choose a large integer
$K$ with $\gamma=2^{-K}<c$, put $L_0=K+2$ and $R_j=\gamma^j$.
Stop each arm at its first prefix $w$ with $Q_w^{-2}\le R_j$,
where $Q_w$ is the continuant. As in [Section 3 of the previous proof](../../theory/verified/gap-endpoint-fibers.md#3-stopping-scales-and-why-simultaneous-changes-fail)
the actual scale is in $(cR_j,R_j]$ (for $j>0$), a step adds
between 1 and $L_0$ digits, and only $O_A(1+C)$ stop cylinders
can meet an interval of length $CR_j$.

Fix the constants and finite prediction tables of that proof for
this $K$, in particular error frequency $L_0^{-2}$ and block length
$L_0$, with context lengths and required observation length $N_0$
depending only on $a,b,K$. We can start at any $j\ge j_{\min}$
with those contexts already present and the small-scale conditions
of Sections 3–4 in force, except for the condition involving $r$.
This single $j_{\min}$ can be fixed independently of $r,R,I$.

Take $J$ to be one more than the last step index satisfying
$r\le c\gamma R_j/16$. Thus
$$
                   16r/c\le R_J<16r/(c\gamma).
$$
For $r$ above the fixed smallness thresholds, including if
$J\le j_{\min}$, the bounded unit square costs only a constant
depending on $a,b,K$. Otherwise take
$$
           j_0=\max(j_{\min},\lfloor\log_{1/\gamma}(1/R)\rfloor).
$$
If $j_0\ge J$ then $R/r$ is bounded in terms of $a,b,K$ and
the claim follows directly by the relation
$|x+y-(b-e)|\le r$ for the finitely many central digits $e$.
If $j_0<J$, then each digit and the interval $I$ give only
$O_{a,b,K}(1)$ possible starting pairs. Indeed each arm is in an
interval of length at most $4R$, and $R/R_{j_0}$ is bounded by
a constant independent of the magnification.

## Predict only the new cuts

Put $n=J-j_0$. In either direction the cuts used for the $n$
transitions have distinct indices and lie in a consecutive block
of length $L_0 n$, starting at the first cut on that arm.
For $L_0n<N_0$ we may record every extension literally for a
bounded cost. Otherwise apply the [uniform finite prediction assertion](../../theory/verified/gap-endpoint-fibers.md#2-uniform-prediction-at-marked-windows)
to the word **shifted to start that block**. In particular the
length of the block supplied to the assertion is $L_0n$, even if
the preceding prefix is arbitrarily long. The reflected word is also
in $X_{b+r}$. Choose one table for each arm from the same fixed
finite family as in the previous proof. At the cuts qualifying for
the prediction test there are at most $2n/L_0$ wrong predictions
in total. The two starting cuts need not have equal indices.

For clarity, the [stopping and alternative argument](../../theory/verified/gap-endpoint-fibers.md#4-the-three-alternatives-for-a-non-changeable-arm)
gives the following encoding at a stage of this block.

* If there is another near-maximal site at one of the bounded
  distances tested in condition (3) of that proof, there are only
  $O_{a,b,K}(1)$ **pairs of complete stop prefixes** at this
  stage over all words failing that condition. This uses the
  two-center formula with error $O_{a,b,K}(R_j)$. Record the
  last such stage, **relative to $j_0$**, and its pair, then the
  next step literally if needed. The stage index costs a factor
  $n+1$, including no failure. The earlier prefix is recoverable
  by stopping the recorded word, so the translation of each
  prediction block is determined too.
* Otherwise at least one arm is not changeable. In alternatives
  (A) and (B) the selected fraction is known, from the two
  current prefixes, up to an interval of length at most
  $20R_{j+1}$. There are a constant number of choices of arm
  and endpoint. In (C) the cut belongs to the finite union of
  shifts of the marker window used for prediction. A correct
  prediction gives the next stopped word of the selected arm.
  For an error we can record $L_0$ digits. In every case
  $|x+y-(b-e)|\le r$ confines the other arm at precision
  $O(R_{j+1})$. Thus apart from corrections the branching
  per step is bounded by a constant $C_A$ independent of $K$.
  This bound includes the choice of case and whether a
  correction is needed.

These statements concern witnessed stop prefixes. In particular
the bound for a second near-maximum does not require independent
specification of all possible prefixes at the earlier scales.
At the end, a stop pair costs $O_{A,K}(1)$ balls of radius $r$.
We have the bound
$$
 C(a,b,K)(n+1) C_A^n (A^{L_0})^{2n/L_0},
 \qquad n\le 1+\frac{\log(R/r)}{K\log 2}.
$$
The last inequality uses $R_J\ge r$ and $R_{j_0}\le R/\gamma$.
Choosing $K$ large, then absorbing the linear factor in the
remaining power of $R/r$, proves (1).

The argument uses the Markov-gap contradiction in the simultaneous
change step. In a gap of $L$ alone a new word of smaller supremum
may still have a value in $M\setminus L$. For the weaker gap
hypotheses see the [two-cut argument](splits.md) and its
[extension](middle.md).
