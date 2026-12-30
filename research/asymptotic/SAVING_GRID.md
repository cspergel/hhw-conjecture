# From the cutoff to the density of forced large openings

Unreviewed AI-assisted research draft. This converts the
fixed-ratio question into an average question about optimal
first tests. It gives a finite bound and a limitation of
the numerical method. It does not prove the cutoff.

## 1. Result

Use integer instances with exactly d defectives and d<n<=3d.
Write N(d) for the last population where M(d,n)=n-1 and
A(d)=3d-N(d). We use the [project paper](../../paper/HHW.typ),
Section 5, including monotonicity, restoration, downward
transfer, two more items and the step bounds. In particular
A starts at zero and its increments are zero or one.

In rows 1<=d<=D mark a cell (d,n) if d>=2, d+3<=n<=3d
and the following six values occur for some integer t.
The two rows line up by number of good items.

| | g-2 | g-1 | g |
|---|---:|---:|---:|
| d-1 defectives | t-2 | t-2 | t-2 |
| d defectives | t | t | t |

Here g=n-d and each entry is M(defectives,defectives+goods).
The upper row can extend beyond its own 3(d-1) boundary.
Count marked **bottom right** cells only. Let T(D) count
these marks. On the same triangle let W(D) count instances
where every optimal strategy starts with at least three
items. Let B(D) count instances where in every optimal
strategy both the first test and the next test on its
hit have size at least three and intersect in at most
one item.

Then, with a=A(D),

    floor(max(a-1,0)^2/4) <= T(D) <= B(D) <= W(D) <= D a.     (1)

Consequently the following are equivalent.

* For each fixed real ratio below three, individual testing
  is optimal up to that ratio for all sufficiently large d.
* A(D)=o(D).
* T(D)=o(D^2).
* B(D)=o(D^2).
* W(D)=o(D^2). Equivalently a uniformly sampled instance
  in the triangle admits some optimal opening of size one
  or two with probability tending to one.

There are D(D+1) instances. Only existence of one optimal
small opening matters in the last criterion. No requirement
is imposed on the rest of that strategy. The same equivalence
holds if one omits the diagonal n=3d from the density tests,
since this removes at most D cells.

## 2. The change of coordinates

Set S(d,n)=n-1-M(d,n). At fixed offset c>=0 use

    h_d(c) = max(0,S(d,3d-c)-1).

Extend by zero when d=0 or 3d-c<=d. Subtracting the first
unit is important because a single saving can appear
without forcing a large opening.

**Local fact.** The increment h_d(c)-h_(d-1)(c) is at
most one. It is positive exactly at a mark.

Indeed positive h_d(c) requires d>=2 and n>=d+3 since
M(d,d+1)=d and M is nondecreasing in n. On the six entries
above let the savings be x,y,z on top and a,b,s below.
Each step to the right increases savings by zero or one.
Downward transfer gives z>=s+1 if s>0, and x>=a+1 if
a>0. Thus x>=s-1 for s>=2. A positive increment requires
x=s-1 and z=s+1, forcing y=s. Also a<=s-2 by transfer
when positive and trivially when zero. Since a>=s-2,
the bottom row is s-2,s-1,s. These are exactly the
displayed costs. Conversely the display implies s>=2,
x=s-1 and an increment of one. In particular the increment
compares (d,n) with (d-1,n-3), not (d-1,n-1).

This gives an exact identity even if large savings can
decrease along an offset. With (u)_+=max(u,0),

    T(D) = sum_c h_D(c)
         + sum_{d=1..D,c>=0} (h_(d-1)(c)-h_d(c))_+.

Indeed telescope the signed increments for each c. All
sums have finite support. Discarding the second term gives
a lower bound without assuming persistence of larger savings.

The last row has a positive-saving suffix of length A(D).
Number its positions i=0,...,A(D)-1 in increasing order
of population. At the first one the saving is one. Adding
two items raises it by at least one by the two-more-items
lemma. Thus h_D is at least floor(i/2) there. Summing
gives the left side of (1), including zero for an empty
suffix. More locally, at least floor(i/2) marks must lie
on that very offset in the preceding rows including D.

## 3. Meaning in an actual decision tree

At a mark, any first test of one or two items has a feasible
miss leaving cost t. Thus every optimal opening has size at
least three. The hit is feasible. Let Q be the first pool
and R the next pool on a hit.

If R meets Q twice, restrict to the hit of a pair in their
intersection. Both answers are then positive. By the
positive-pool lower bound of [Leu, Lemma 2.7](https://doi.org/10.1017/S1446181108000175)
the remaining height is at least 1+M(d-1,n-1)=t-1,
exceeding the remaining t-2. This proves the intersection
bound. If |R|=j<=2, take its miss. Q outside R still has
at least two items. The residual family is precisely the
full layer on n-j items subject to that positive pool.
Here n-j>d>0 and the branch is feasible. The same lemma
gives at least 1+M(d-1,n-j-1)=t-1, again impossible.
This proves the inclusion in B. A forced test at either
of these steps cannot evade the restrictions.

The first-opening condition alone also has an exact test.
For n>=d+3 it is M(d,n)=M(d,n-2). Necessity follows
because if there is a saving and M(d,n-2)<M(d,n),
the pair recurrence and downward transfer give a pair
opening within the optimum. With no saving individual
testing works. Sufficiency follows from the miss argument.
For n=d+1 or d+2 a singleton or pair always suffices
(use the same recurrence if there is a saving at d+2).
Finally W counts only instances in the positive-saving
suffixes, so W(D)<=sum_{d<=D} A(d)<=D A(D). This proves
(1). The fixed-ratio equivalence now follows directly
from N(d)=3d-A(d) and the initial interval of individual
optimality.

## 4. An additional test on the smaller instance

Every mark requires the following property of the full
exterior problem E=(d-1,n-3). Let h be its minimax height,
so h=t-2. On three extra labels put exactly one defective
whose identity is unknown. Require both answers, the
exterior set and the identity. Queries may mix labels.
This enlarged problem must have height **exactly h+1**.

Indeed take any three members of the first test. Restrict
to one defective there and an arbitrary exterior input.
The first hit is fixed and the continuation has height
at most t-1. The lower bound holds for every nonempty
exterior family, even with only two orientations. With
two orientations, on the first probe of either one fix a
queried orientation to give a hit regardless of the exterior.
This skips a test in an exterior simulation. Every path
must touch an orientation to identify it. Hence the depth
was at least h+1.

This also forces a property using only ordinary optimal
trees of E. Some optimal tree of E has its all-positive
path strictly shorter than h. Here is a proof for general
nonempty exterior families with the enlarged height h+1.
A singleton family cannot have this property of enlarged
height since three possibilities need two tests.

At a root of such a product strategy at most one of the
three extra labels can be tested. Otherwise two orientations
survive a guaranteed hit, exceeding the budget by the
binary lower bound. Split the exterior family by the
exterior part alone. On its hit side all three orientations
are possible in the positive child. On its miss side at
least two are possible in the negative child. Thus each
nonempty exterior side has height at most h-1. Neither
can be empty, or the other would have height h. This is
an optimal exterior split. If the positive side has height
at most h-2 we are done. If it has height h-1 it again
admits the ternary enlargement with just one extra test.
Recurse there and attach any optimal subtree on the
negative side. The recursion must stop before a singleton
positive side would need to fit three orientations into
one test. Thus the all-positive path is short. Its
first split, for the original mark, has at least two
exterior labels by section 3.

This one-sided condition comes from the actual hit branch.
The ternary enlargement is a genuine restriction beyond
blindly allowing one extra test. For example one defective
among four items cannot absorb a ternary choice in one
extra test by counting. One among five can, as in the
positive branch of [Mixed rank](MIXED_RANK.md). The
condition is necessary here, with no converse asserted.

## 5. A barrier to using scalar inequalities alone

A numerical table satisfying the following familiar
comparisons can still have a positive density of marks.
Take the actual M. For integers Q>=100, C>=1, let

    f(g) = floor((1/2+1/Q)g),
    R(d,n) = 2d + g - 1 - f(g) + C,    g=n-d,
    M'(d,n) = min(M(d,n), R(d,n))       for 0<d<n.

Keep the trivial cases unchanged. No decision trees
realizing this artificial cap are asserted. It agrees with
any prescribed finite portion of M for sufficiently large C.
At n=3d its saving is at least floor(2d/Q)-C. Thus it
violates the fixed-ratio conclusion, since restoration
allows at most one extra unit of saving per added item.

Here is a check that the cap preserves the inputs to the
numerical argument.

* Its increments in n are zero or one. At fixed n it
  increases with d. Taking minima preserves these inequalities
  for the nontrivial layers and preserves the individual
  upper bound.
* It even preserves the binary counting lower bound.
  R>=2d+.49g, and 2^(-2)+2^(-.49)<1. The binomial
  expansion gives binom(n,d) <= 2^(2d+.49g). In particular
  the exact d=1 row remains unchanged.
* If a saving uses the cap, R(d-1,n-1)=R(d,n)-2 for d>=2.
  Also R(d,n+2)<=R(d,n)+1 since f(g+2)>=f(g)+1.
  If the old value is used its original bounds suffice
  since the comparison targets only got smaller. This
  proves transfer and the two-more-items rule.
* In the pair recurrence, if the miss child is capped
  then 1+R(d,n-2)>=R(d,n). If the hit child is capped,
  2+R(d-1,n-1)=R(d,n). If neither changes use the old
  recurrence. Only nontrivial children can change.
* The strict upper bound beyond 3d is preserved. The
  strict one-good endpoint M(d,d+1)=d is unchanged.
  The step criterion and the bounds on A follow from
  these same inequalities as in Section 5 of the paper.

One can make the cap inactive throughout any fixed
n/d<=3-delta strip, delta>0, by taking Q large enough
that (1/2+1/Q)(2-delta)<=1. Thus even adding exact
agreement well inside the triangle does not remove this
barrier. A proof using the density criterion needs some
further input, for example constraints on the positive
branches of actual trees. The cap is no counterexample
to the mathematical conjecture.

## 6. Sources and verification

The idea of summing across fixed offsets was prompted by
the shifted differences in GLN's [TelescopingIntegrals](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/Places/RunBound/TelescopingIntegrals.lean)
and the finite sums in [StepSums](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/HarderNarasimhan/LevelIncrements/StepSums.lean).
Here only elementary discrete identities are needed.
No GLN result or code is imported. No priority claim.

Run lean SavingGrid.lean under Lean 4.37.1. It checks
the local arithmetic and a square lower bound k^2 from
any 2k+1 final columns with the stated floor bounds.
It does not formalize the decision-tree inputs, the whole
equivalence or the cap. Run python -B -m unittest
test_saving_grid. This checks the local rule, independently
solves all nontrivial layers through seven items for the
first-opening test, checks small ternary enlargements, and exercises the nonvacuous counting
identity on a synthetic table through row 320. The synthetic
test uses the ordinary pair bound as a base with the exact
one-defective row. It is not an exact computation of M on
large instances.
