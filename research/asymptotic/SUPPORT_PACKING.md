# Using earlier positive clauses to pay for mixed tests

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
This supplements [One queue](ONE_QUEUE.md). See the
[exact checks](test_support_packing.py).

There are three ways to reduce the load in that argument.

* A local packing of earlier positive clauses allows an ordinary mixed
  test to be answered raw immediately. It need never create a pending
  group. In particular two positive pair neighbors with one blocker
  each suffice for M. Three can remove six units of existing load.
* A packing found only at a later satellite contact can eliminate its
  charge. For J1 even one supporting triple with unrestricted leaves
  suffices. No support at opening is needed in this version.
* If restrictions on the two hit subfamilies allow pruning a level
  of the residual tree, a J1 opening can remove one unit even with
  no supporting clauses. The deleted tests may have different depths
  on different paths.

All are optional. Choose a rule before the comparison, and never
combine its payment with a different rule on the same test.

## 1. A conditional bound from the exterior

As in One queue write x=z^30>0, u=1+x, w=2z^10 and v=(10x)^(1/30).
Work before exact-count extraction. In a mixed test choose one old
anchor a. In a pending contact choose a from its anchors and omit
that group's own clause from the exterior. Keep the other clauses.
A support is an earlier positive clause consisting of a and a set
e of one or two ordinary old labels called leaves.

Choose at most 30 distinct leaves in total. For each leaf b, choose
a set of k=0,1 or 2 ordinary old labels outside the leaves and
the group's or opening's anchors. Each exterior clause containing b
but not a must meet that set. These labels are called blockers since
setting all of them defective removes every such restriction on b.
Blocker sets may overlap. For k=0 every clause on b contains a.
Use only ordinary x-weighted labels, never fixed goods or another
group's anchors. In particular this is a bounded witness even when
the number of exterior clauses is large.

Freeze all other labels apart from the anchors, leaves, blockers
and any ordinary companion needed by the test. Freeze other groups
including their anchor words. Empty fibers can be dropped. Let F0,F1
be the exterior masses at a good and defective, excluding a's own
weight. Sum over the second anchor if present. All constraints are
increasing in defect indicators.

With a defective, condition on all other leaves in any possible way.
Given b defective too, the probability that all k blockers are
defective is at least (x/u)^k. Indeed each coordinate conditional
on fixing earlier ones defective has probability at least x/u by
flipping it from good to defective. On those words flip b good.
This is injective and divides the weight by x. Thus the conditional
probability that b is good is at least

    g_0=1/u,    g_1=1/(u+1),    g_2=x/(x+u²).

The same lower bound holds given only earlier leaves. Sampling one
leaf at a time with independent uniforms couples the actual defect
indicators below independent bits with defect probabilities 1-g_k.

When a is good every support must be hit by its leaves. Flipping a
defective embeds that family into the same event under F1. This
event is increasing, so the independent model gives an upper bound.
Assign nonnegative weights t_e to the supports with sum at most one
at each leaf. Then

    F0/F1 <= product_e (1 - product_{b in e} g_{k(b)})^t_e.

This is [Finner's inequality, Theorem 2.1 here](https://arxiv.org/pdf/1511.07204#page=3)
applied only after the coupling. For completeness integrate out
each independent coordinate by Hölder with exponents 1/t_e on its
incident factors and a constant factor for any slack. Starting from
the product of indicator powers t_e, this replaces each incident
indicator by its conditional mean to the same power. Iterate and
use that the product of all indicators is bounded by the initial
product, omitting zero weights. No independence is assumed for the
original constrained distribution.

For pair supports alone the blockers may even include other selected
leaves, excluding b itself. Condition successively on earlier leaves
being defective. Any already fixed blocker is then defective. The
same flip gives the product bound for the event that every selected
leaf is defective. Use this extension only for the all-pairs case.

## 2. Packing thresholds

For each column use any supports with the indicated common k on the
leaves of each edge. Different edges may use different rows. With m_e
the entry for an edge in that column, require sum t_e/m_e >= 1.

| k | leaves per edge | raw M | raw J1 | pending M | pending J1 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 3 | 1 |
| 0 | 2 | 2 | 1 | 5 | 1 |
| 1 | 1 | 2 | 1 | 5 | 2 |
| 1 | 2 | 5 | 2 | 15 | 4 |
| 2 | 1 | 7 | 2 | 13 | 4 |

Indeed F0/F1 is bounded by the largest row value
r=(1-g_k^|e|)^m_e by taking the product with exponents t_e/m_e.
The maximizing row can change with x. Use the same action probabilities
for all rows and x. For example ten pairwise disjoint two-leaf supports
with k=1 and two one-leaf supports with k=1 on other leaves score
10/15+2/5 > 1 for a pending M.

Write R for exterior mass with all anchors good and V for mass
with some defective, including anchor weights. Up to scaling we
need check only the forced case R=0,V>0 and

    R=r,    V=x                   for M,
    R=r,    V=xu+xr               for J1.

For J1 the all-good mass satisfies uR <= F0 by flipping the second
anchor. Hence V >= xF1+xR >= (xu/r+x)R. The M case follows directly.
All comparisons below are linear in V,R. Clear denominators only
for checking signs.

**At opening.** With one fresh label, release raw with hit probability
.60. Impose the actual test, fixing all missed bits good. The check is

    2[.60 Vu + (.40+.60x)R] >= w(V+R).

This avoids creating M or J1. The hit leaves an ordinary positive
clause. Its labels can take part in later tests.

**At a pending satellite.** Write A,D for the nonempty and empty
anchor factors of that group from One queue. For a singleton or
with an ordinary old companion give both raw answers probability
one half. Their sum is unaffected by which old companion was tested,
even a leaf or blocker. Check

    V(u-A)+R(x-D) >= 0.

For M with a fresh companion give the rotation hit and miss equal
probabilities. The hit reserves M on the satellite and new label and
keeps the original pair raw. Check

    x(V+R)A + VD + V >= w(VA+RD).

This gives zero load in all charged columns of One queue when the
corresponding packing exists. J1 with fresh was already free.

## 3. Service on raw openings

With m distinct supporting pairs, each with at most one blocker,
one may offer the following units of service on both answers.
A dash means no claim. Each entry gives units followed by hit
probabilities in thousandths at zero and full service.

| m | M | J1 | J2 |
|---:|---:|---:|---:|
| 1 | — | 0 (634,634) | 1 (756,794) |
| 2 | 1 (656,697) | 6 (667,867) | 6 (780,967) |
| 3 | 6 (693,914) | 7 (695,930) | 7 (785,970) |
| 4 | 7 (716,953) | 8 (715,978) | 8 (785,989) |
| 5 | 8 (731,992) | use four | use four |

Only one anchor needs the supports. Use r=(u/(u+1))^m. For j old
anchors and h free labels the raw comparison with hit weight p and
actual service i is

    (2p u^h - w^h v^i)(V+R) >= 2(2p-1)R.

Here V+R=u^(j-1)(x+r) at the extremal ratio. The checker uses the
upper bound 1.079776z for v. Interpolate the endpoint probabilities
linearly in the fraction of service actually possible. Weighted
AM-GM gives the required intermediate power of v. Record the negative
of the offered units before clipping at zero.

## 4. A different rule using the remaining tree

Consider an ordinary M or J1 opening with fresh label b. Suppose
the current residual tree has height budget h. On its hit subtree
separately restrict to b defective and b good, retaining the test
answer and all previous constraints. Require that **in each of
the two restrictions** the tree can be pruned to height at most
h-2 by contracting forced tests. An empty restriction is harmless.
Here pruning concerns the actual feasible assignments of size d.

A sufficient condition is that every feasible path of length h-1
in the hit subtree contains at least one test whose answer is forced
at that node under the corresponding restriction. Shorter paths need
nothing. Indeed contracting unary nodes removes every such test and
preserves identification. The positions may differ across paths.
For example an eventual singleton b on every such path suffices.
On b defective even a pooled test containing b suffices. Just finding
one path with a redundant test would not justify this rule.

Use three candidate actions at the opening.

1. Miss and fix all tested labels good. Decrease h by one.
2. Hit and fix b defective. Use the pruned tree and decrease h by two.
3. Hit and fix b good. Retain a positive clause on the anchors.
   Use the other pruned tree and decrease h by two.

The two hit actions are adversarial restrictions. No future answer
is assumed. For probabilities p,q,1-p-q respectively check

    2pR + 4qx(V+R) + 4(1-p-q)V >= w(V+R)v^i.

With m supporting pairs as in section 3 (m=0 allows no information)
use the table below. Probabilities are in thousandths. Interpolate
as before.

| group | m | offered | (p,q) zero | (p,q) full |
|---|---:|---:|---:|---:|
| J1 | 0 | 1 | (358,76) | (328,95) |
| M | 1 | 0 | (319,77) | (319,77) |
| M | 2 | 4 | (270,125) | (149,256) |

This rule uses the height saved now. Continue in the contracted
tree, so the same removed test can never be counted again. Equivalently
score time by initial height minus remaining budget. The interval
sequence uses one entry per comparison, at most n entries in total.
The rule does not require a change in terminal margins or a pending
price for the satellite. It cannot be invoked retrospectively on
the basis of the path selected by the comparison.

## 5. A barrier to simply repricing J1

This separate negative result does not assume any supports. Consider
a universal zero-load J1 using nonnegative polynomials H,D in z
for the satellite factors on nonempty and empty anchor words.
Keep the original opening, a raw satellite singleton, and the three
fresh-partner actions of One queue (rotation hit, raw hit, raw miss).
Use constant mixing probabilities, common across fibers for each
query. Keep the M prices unchanged.

Require the usual forced raw hit on four separate J1 satellites,
and strict two-sided count margins for each monomial after lifting
a designated anchor when necessary. These imply

    H supported on degrees 8 through 29, D on degrees at least 31.

Indeed with all four anchor sets forced nonempty, the wide comparison
needs H^4 <= 2[(1+x)^4-1]. The lowest exponent must be at least
ceil(30/4). A free satellite with center i/30 must have i<30 for
the upper margin. After lifting an initially empty anchor set the
remaining center is (i-30)/30, requiring i>30 for the lower margin.

No prices in even this enlarged range pass all the comparisons.
To see this put U=u² and V=U-1. Write p for opening hit probability,
q for singleton hit probability, and a,b for the two fresh hit
probabilities in the order above. In the following rows use variables
p,Q=pq,A=pa,B=pb and the coefficients of H'=pH,D'=pD.

    open         2p - 2VH' - 2D' <= 2-wU
    open forced  -2H' <= -w
    alone        -2Vp + 2(V-xU)Q + VH' + D' <= 0
    fresh        -2Vp + 2(V-C)A + 2(V-E)B + w(VH'+D') <= 0

Here C=xU(.925w)+V(1.464 z^33) and E=xUu+Vx.
For fresh forced use the fresh row with U=V=1 and D'=0,
including these substitutions in C,E. Each row is necessary by
the raw and rotation mass formulas. Multiply and sum as follows.

| row | 1000z | multiplier |
|---|---:|---:|
| fresh forced | 946 | 2875 |
| open | 951 | 4529 |
| open | 952 | 35971 |
| fresh | 952 | 18890 |
| fresh | 953 | 25657 |
| alone | 984 | 8678 |
| alone | 985 | 273 |
| open forced | 1003 | 3128 |

The checker obtains a right side below -26 and coefficients above
24 for the first four variables, every H' coefficient and the
degree-31 D' coefficient. For degree i of D', divide its combined
coefficient by .952^i. All negative contributions occur at z<=.952
and all positive ones at z>=.952, so this ratio is nondecreasing
in i. Thus the left side is nonnegative, a contradiction. Changing
the available exits, conditioning on supports or replacing the
terminal argument lies outside this obstruction.

## 6. Scope and checks

Use the priorities, exact coefficient selection and stopping rule
of One queue. With the cap of 30 leaves and two blockers per leaf
the number of relevant labels is absolutely bounded. Arbitrarily
many clauses still induce only finitely many increasing families
on those labels. The common multiplier applies to the original
bounded polynomials for each family after proving their signs
pointwise, never to a different chosen row on each coefficient.
Compare the actions after summing all fibers. A positive selected
weight gives a legal lift by the same margin argument. Raw openings
and pruning steps remove at most two slots. The original terminal
count applies to the residual tree with its current height budget.
The inequality from One queue therefore continues to hold with
the loads of the selected actions.

This narrows which histories can sustain positive load if the rules
are used whenever available. Sparse neighborhoods, clauses without
small blocker sets and continuations escaping the pruning condition
remain possible. We have no global estimate ruling them out.

Run python -B -m unittest test_support_packing test_one_queue.
The tests cover rational polynomial signs, a shared-blocker example
over all increasing families on four bits admitting the stated flips,
and all depth-two trees with nonempty pools on three bits for every
nonempty input family. The tree checks test contraction and height
only. These checks do not formally verify the general proof.

For research context, the finite conditional quantities in
[GLN](https://github.com/constantterm/gln/blob/main/GaussianModel/FiniteCovers/Entropy/FiniteEntropies.lean)
and the local-to-global questions in
[OpenAI math, family 119](https://github.com/openai/math/blob/main/CONTENTS.md#family-119)
suggested examining which coordinates may be treated independently.
Neither is invoked as a theorem here. The key distinction is between
the actual constrained leaves and their independent upper bounds.
