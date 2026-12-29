# Presenting the two approximations

Use the [three scales](windows.md), the constants there, and take
$L$ sufficiently large in what follows. For either sign we construct
a finite directed graph $G_\pm$ with $O(r^{-\delta})$ vertices
**and edges**, one digit per edge. It presents a bilateral shift $Y_\pm$.

## Intervals of digits between marked words

Some disjoint consecutive blocks, called selected words here,
are elements of $\mathcal B_\pm$ with the indicated center 3.
They can be absent or finite in number. The intervening intervals
of ordinary digits, including any infinite intervals, obey these rules.

1. A finite interval between selected words has at least $5L$ digits.
2. Enlarge each interval by adjoining the closest
   $m=2\lceil eL\rceil+3$ digits of each adjacent selected word.
   Throughout this enlarged interval ban every occurrence **wholly
   contained in it** of $F_u$. For the inner graph additionally
   ban $D_u$ words wholly contained in it **only when the last
   digit is in the added ends or in the first or last $24L$
   digits of the ordinary interval**. An infinite end imposes
   no such condition. The enlarged intervals are disjoint.
   Each word tested here has length at most $m$.
3. At any digit of the original interval with at least $20L$
   interval digits strictly before it and $20L$ strictly after it,
   forbid all words in $F_v\cup D_v$ **ending at that digit**.
   These words are automatically contained in the interval.

A complete digit sequence is admitted if there is such a choice.
At rule 2 we will need the coarse test at noncentral sites in
the outermost $b$ positions of a selected word. This is valid,
since each arm of the test is of length at most $\lceil eL\rceil+1$
and $b+\lceil eL\rceil+1\le m$.

## A graph with linear cost in the number of finest words

Here are details of a presentation, to account also for any memory
of the boundaries. A finite dictionary can be monitored by storing
the longest suffix which is a proper prefix of a dictionary word,
including the empty suffix. On each digit output all completions,
with their types, before updating this suffix. This requires at
most one plus the total written length in vertices, with at most
three labelled transitions per vertex before adding any choices.
Starting in an arbitrary state does not affect the suffix after
reading the maximal word length. If only a subdictionary is
needed subsequently, its state is obtained by taking the longest
allowed suffix of the old state.

* Through the ordinary interval use this one monitor for both
  dictionaries with counters to locate the end pieces. For a
  finite interval between $5L$ and $48L$ guess the exact length
  and count the digits to the end. For longer intervals read
  the first $24L$, a positive arbitrary number of further digits,
  and exactly $24L$ final digits. The uncounted part can extend
  indefinitely at an infinite end. Thus one knows when to apply
  each test, including the overlap from $20L$ to $24L$.
  Use $O(L^2)$ counter states, with $O(L)$ choices at entry and
  bounded branching thereafter. Including transitions the size is
  $O(L^4v^{-\delta})=O(r^{-\delta})$.
* On entering a selected word discard the larger dictionary.
  Read its first $m$ digits remembering the digit string and the
  smaller monitor. Continue rule 2 until all $m$ have been read.
  There are $O(3^m L u^{-\delta})$ possibilities. This is
  $o(r^{-\delta})$, since $2e\log_2 3+e\delta<\delta$.
  Transfer to the prefix tree at the vertex given by this string.
* For the left arms, in physical reading order, use one vertex
  per distinct prefix from length $m$ on. At the central digit,
  for each listed word use a 3-edge from the end of its left arm
  to its complete right arm in the suffix tree. Read right arms
  by removing the leading digit of this stored suffix, continuing
  until its length is $m$. This realizes exactly the listed
  choices. The [factor bound](windows.md#two-useful-consequences)
  gives $O(r^{-\delta})$ vertices. The tree and central edges
  also satisfy this bound. No clock or previous dictionary state
  is kept in the two trees.
* From each suffix of length $m$ emit that suffix and start a
  fresh combined monitor on it. Check rule 2 as it is emitted.
  The suffix is known so at most $O(m3^m)$ vertices and edges
  are needed, including the transition into the ordinary interval.

The transitions between these parts can all be made on digits.
For instance at the last ordinary digit of a finite right end,
use the next monitor state to initialize the small monitor before
the next digit. At the last digit of the first $m$ transfer
directly to the indicated tree vertex. At the last digit of
the suffix enter the first counter state. Use distinct states
for the ordinary initial, middle and final phases. The only
unbounded phase between two selected words is the middle.
In a bilateral path without selected words no counted end can
occur. Thus it stays in the middle, with all required tests.
Repeatedly updating the monitor on the genuine past gives a lift
of an infinite ordinary interval with no left end. These observations
prove both inclusions in the description of $Y_\pm$.

## Inclusions

At the center of a selected word in the inner graph the strict
upper test succeeded. Elsewhere away from its $b$ end positions
the uniform guard holds. At remaining sites the coarse test
cannot reject. If it stays open, its end must be outside both
$24L$ end pieces by rule 2. The site is therefore inside the
ordinary interval with at least $24L-m$ digits on each side.
The test at $v$ must accept by rule 3 since its length is at
most $3L$. For fixed $L$ there are finitely many
accepting windows, hence the maximum in $Y_-$ is strictly below
$q$ if $Y_-$ is nonempty.

Given a sequence in $X$, take an inclusion-maximal collection of
centers of $D_v$ separated by at least $10L$ digits in index.
One can process the integers in any enumeration, keeping a
center if eligible. Continue the test at each chosen center to
get a member of $\mathcal B_+$. They have length at most $3L$
and leave at least $5L$ ordinary digits between them. No $F_u$
or $F_v$ word occurs anywhere. A $D_v$ word ending at a position
covered by rule 3 would have center farther than $10L$
from any chosen center, by its length. Thus rule 3 holds.
This proves $X\subseteq Y_+$.

## Every high site in the outer graph

Every site of height $>q$ in $Y_+$ has a $D_u$ window.
At a selected center this follows from its $D_v$ window and
the identical initial part of the reading. At other sites it
follows from the uniform guard and rule 2, since the upper
bound cannot be strictly below $q$.

More precisely, a high site is either the mark of a $D_r$ word,
or it is at distance at most $30L$ from a **different** center
of a selected word. For a high selected center the leaf must
be open. For a high site within a selected word the assertion
then follows from its length. If a high site in an ordinary
interval were farther than $30L$ from any selected center,
the scale $v$ test at that site would fail or stay open.
Its window would end at a position covered by rule 3.
This includes the case without any selected center.
