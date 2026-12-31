# Returns that reduce to two items after earlier misses

Unreviewed AI-assisted research draft. The asymptotic
conjecture remains open. We give two conclusions, potentially
on different paths. The second combines adaptive openings
and a lower bound on the returns of those very openings.

## 1. Results

Reduce a query by deleting the union of all earlier negative
pools on its path. This uses information available to the
strategy. It does not use the eventual input to choose padding.

* In [Star returns](STAR_RETURNS.md), all M >= 2.57 S selected
  returns can be required to have reduced size **exactly two**,
  with one of those two items the assigned defective in the
  opening triple, the other outside. All the previous ordering
  and identity guarantees persist. As there, the tree has d
  defectives on 3d items, height at most 3d-S and sufficiently
  large S.
* For a separate result take the same height bound, S>=0,
  d large, and put k=floor(.54 d). Use the opening procedure
  below. On some path the number a of actual openings and the number J of assigned returns
  from those openings satisfy

      .4552 J + 1.4552 (k-a) >= S + .0357 d.

  All opening triples here are disjoint. All J returns reduce
  to pairs and the J by J matrix of actual return pools against
  the assigned defective witnesses is the identity. Each return
  hits its triple exactly once, and no intervening miss touches
  that triple. An earlier assigned return avoids the whole
  triple of a later assignment. The openings need not precede
  all the returns.

In particular, if the k openings are completed on this path,
there are at least .0784 d + S/.4552 such pair returns. No
forest, degree or ordering restriction on intervening tests
is necessary. Contrast [Interleaved triples](INTERLEAVED_TRIPLES.md),
which proves an actual depth obstruction for a more specialized
prefix. Here the forced pairs need not be crossings between
two live blocks. This distinction prevents a direct contradiction.

## 2. Wide hits need no assignment

We strengthen the finite score lemma in Star returns. Use
its notation, including exterior positive constraints.
Require an assigned hit to reduce to a pair meeting the
assigned mark and its exterior. Keep the score and right
side unchanged with the following smaller mass U. In addition
to the three old options in the minimum, include

    2^(-.9) (u A + v H + w C)

for each of the three rows K_j=(u,v,w) in this table.

| j | u | v | w |
|---|---|---|---|
| 0 | 1 | 5 | 2 |
| 1 | 3/2 | 3 | 1 |
| 2 | 2 | 3 | 1 |

Here A,H,C are U(b-1,r-i) for i=0,1,2. These options are
positive on support and do not increase U.

The new case is a mixed hit taking one member x of just
one mark and at least two exterior members y,z. Require
x or y or z defective, retain positivity of the triple,
and move the whole triple to the exterior. Assign nothing.
We show child mass at least 2^.9 times parent mass, enough
with one query to retire one mark.

Fix all old exterior bits except y,z. The allowed patterns
on y,z before imposing the remaining weight form an upward
family. If 00 is absent, each allowed pattern already hits.
Its triple contributes 3A+3H+C, covering its own row K_j
where j is the pattern weight. Otherwise all four patterns
are allowed. Write K_j(X)=u+vX+wX^2. Count the new exterior
words by total weight in the five bits minus one. The exact
polynomial is

    (1+X)^2 + ((1+X)^2-1)(3+3X+X^2)
      = 1+8X+10X^2+5X^3+X^4
      = K_0(X)+2X K_1(X)+X^2 K_2(X).

The first term on the left is for 00 with x defective.
Each coefficient of degree i multiplies the same remaining
mass U(b-1,r0-i), where r0 was the parent residual for 00.
Off-support masses vanish. Thus fractional redistribution
is exact even at fixed weight. For each parent pattern the
corresponding row in the minimum now gives the claimed
factor. No independence assumption on the exterior is used.

At P=.38 the new options preserve the lower bound

    log2 U(b,round(Pb)) >= b H(P) - O(log(b+2)).

In the entropy proof of Star returns, sample shifts 0,1,2
with probabilities .64,.34,.02, of mean .38. For each row
the sum of p_i log2(K_ji/p_i) exceeds H(P)+.9. This is the
weighted Jensen bound, also valid for nonintegral weights.
Near P transfer x-P from shift zero to one for current density
x. Away from P use a Bernoulli shift of mean x. The same
bounded-loss martingale estimate applies since every new
gap is strict and these shifts decrement b by one.

## 3. Why the width condition lifts

In the induction delete goods on misses, and skip queries
containing a fixed defective. Keep other forced tests when
needed. When a hit takes two or more members of one marked
triple, require a queried pair positive, project it and
**leave the third member free**. The projected slot and that
third member contribute A+2H+C, at least A+H as required.
This changes the older convention of fixing the third member
good without a miss. For a pure singleton miss use the
usual residual pair projection. If that miss consumes the
last good the one-good exception in Slot mass suffices.

The multi-mark move and the new wide move assign nothing.
The remaining assigned case has exactly one marked and one
exterior member at the current node. The proof fixes the
marked member defective and skips all further tests containing
it. Thus no padding from a fixed defective is inserted in
a selected query. Exterior constraints may force bits but
these bits are not silently deleted. Only earlier misses
supply good padding.

In an isolated pair projection the first touch is an inserted
hit and the slot is named by the unfixed partner. Before that
touch neither pair member appears. Inserted hits do not change
the union of misses. In the no-touch exchange of
[Return witnesses](RETURN_WITNESS.md), the prefix before the
final miss is unchanged, and that final miss was unassigned.
Thus all previous reductions are unchanged even if the exchange
adds a defective to an earlier hit. Terminal completion adds
no earlier tests. These observations give the strengthened
score by the same induction. In the Cross clocks prefix of
Star returns the private pair rule likewise leaves the third
member free and every fixed good comes from a miss. The same
lifting argument proves the first assertion of section 1.

## 4. Matching openings through an adaptive permutation

Use k disjoint canonical positive triples and 3d-3k exterior
positions, with total weight d. Simulate the given strategy
on this restricted problem, assigning actual labels to
canonical positions on demand by a deterministic rule.

Until k openings or exhaustion, call a label fresh if it
has not been mapped. If a query contains at least three
fresh labels, map three to the next canonical triple, take
a hit and skip the query. Do not map extra fresh padding.
Otherwise map all fresh labels of this query to unused
exterior positions and perform the query. If insufficient
exterior positions remain, declare exhaustion **before**
performing that query. At exhaustion or after the kth opening
complete the bijection arbitrarily and simulate all remaining
queries. Complete it also at any early terminal node.

This is a genuine decision tree for the canonical family.
All past performed queries had fully mapped pools. Each
skipped hit is guaranteed by its permanently mapped triple.
At a terminal node the completed permutation is determined by
the simulation history, so identification in the original
tree identifies the canonical word too. In fact there can
be no terminal node before completion or exhaustion while
an unmapped mark remains, whenever its bits can vary. For
the numerical bound below we allow even an early termination.

Apply the strengthened finite score to this tree at entry.
With r nearest .38k the exterior count is

    binom(3d-3k,d-k-r).

Write J0 for the canonical assignments. At c=.54 the entropy
comparison is

    c(2.9+H(.38)) + 3(1-c) H((1-1.38c)/(3(1-c))) - 3
        > .0357.

Hence L+.4552J0+k >= 3d+.0357d for large d, absorbing all
logarithmic losses in the strict gap. On this very path L+a
is the original length. Discard assignments of unopened
triples, at most k-a. Every remaining assigned return is
after its actual opening since no performed test could use
the unassigned canonical triple. Reinserted openings are
hits and preserve all reductions. Substituting L+a<=3d-S
gives the second assertion.

If the exterior runs out, at least 3d-3k-1 labels were first
mapped by queries introducing only one or two fresh labels.
Thus at least (3d-3k-1)/2 such queries occurred. This is a
real escape from the complete-opening conclusion. If a leaf
is reached with an unopened mark before exhaustion, all still
unmapped positions must be defective. Indeed an unopened
mark contains a defective, and swapping it with any unmapped
good preserves the actual transcript, including the skipped
hits. This contradicts identification in the original tree.
Since opened triples contain at most 2a goods in total, at
least 2d-2a goods were mapped into the exterior by these
small introductions, requiring at least d-a such queries.

Consequently on the selected path either J>=.0784d+S/.4552
or there are at least .46d queries mapping one or two new
exterior labels, for large d. This refers to the mapping rule,
not necessarily the full width of those queries. Neither
case alone forces a budget violation.

## 5. A restriction on the prefix in the first result

The first path can additionally be chosen as follows. Keep
an integer B initially zero, in place of m in the Star returns
budget and the crossing stop. A recorded crossing increments
B. While B>0, on a wholly free singleton or pair take a miss
and decrement B, pausing both short-test cycles. On a hit
fixing a shared item or projecting a private pair in a triple,
also decrement B if positive. Use the old rules otherwise.

Indeed the extra short miss spends one test for at most
two goods, earning at least 1-2(.3055)=.389. The two other
decrement moves spend three units including erased rows for
one defective, earning .611. The drift G-2K stays at least
2B-4 since crossings add two, the extra misses remove at most
two and paused clock errors stay bounded. Thus feasibility,
stopping and the row comparison persist, giving either
B>=2.57S or S<=.389B+.3889J. Retain all crossing assignments,
or only the B unmatched increments together with J. Since
the last zero of B, crossings exceed these three kinds of
decrement moves combined by exactly B, when B>0. These are
counts in the simulated prefix. A private item paired with
a free item can still escape this accounting.

Run python -B -m unittest test_narrow_returns. The tests
check the polynomial allocation for every upward family on
two bits, entropy gaps, the opening constant and the score
for splitting trees through six items without exterior
constraints, plus adaptive permutation examples at six and nine items. The proofs for arbitrary sizes remain unreviewed.
