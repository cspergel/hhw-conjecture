# Exact one-step scores for retiring small groups

Unreviewed AI-assisted research draft. This gives a common
formula and matching examples for a local optimization in
[Revisit](REVISIT.md). In particular, its one remaining
four-item case costs at most .006385 bits. A free helper
removes that cost. The theorem does not bound how often
helpers are available or prove the asymptotic conjecture.

## 1. Game and results

Use the hidden inventory and conditional restrictions of
Revisit. Contact g groups, one member each, plus k assigned
positions. Allow the rule to redraw all k but leave the rest
X of the old assigned list fixed. Force the g groups to be
assigned in full. The public mode can give the real test
answer at one unit of depth, or assign silently at zero depth.
No group projection or additional depth is included. A silent
assignment can be followed by an ordinary assigned observation
in the tree. That later step is outside this optimization.

Use the change of assigned entropy plus depth plus change of
pending debt as the score, averaged given the public history.
Match expected assigned weight plus pending targets, also
given this public history. Include all information lost to
the public mode. The theorem takes the worst starting law
of this local game. The upper examples need not occur in any
particular tree.

Here is the **optimal uniform score in bits**. Each displayed
entry rounds down with error below .000001. The bound applies
to any mixture of the pair and triple states, including
assigned padding that controls other groups. The matching
examples use only pairs.

| g | k=0 | k=1 | k=2 | k=3 |
|---|---:|---:|---:|---:|
| 1 | -.138037 | -.078609 | -.037915 | -.006385 |
| 2 | -.105443 | -.047162 | .001360 | |
| 3 | -.059913 | .006486 | | |
| 4 | .010270 | | | |

For g=1,k=3 one extra free position assigned in this step
raises the entry to **.006905**. It can be outside the test,
or it can replace one of the three assigned partners. In the
latter convention k still counts that tested helper. A free
position here is unassigned, in no clause, with target p
and debt h(p). If the rule can also leave the helper unused,
the same lower bound still applies. The upper example is for
mandatory assignment.

For lower bounds one may include extra queried members of
the selected groups. In fact each extra member may count
towards k in place of an assigned partner in the table.
This extension is only a sufficient bound. The upper examples
test exactly one member per group with the stated padding.
Choose the desired rule before the step and do not count its
depth or losses elsewhere. For instance, keep any available
zero-cost pair hit or ordinary single-member probe of Hidden
triples. For larger queries one may use Revisit as before.

If waiting free positions are used, leave them unassigned
until selected. Any others needed for an ordinary operation
can simply be assigned at p just before that operation. Use
the same buffer and feedback estimates as Revisit. Only a
bounded number of partners and groups is changed here except
for dependencies controlled by the same incidence cutoff.
The guarantees are in expectation, not realized gains on
each branch.

## 2. Formula

Take p=(3-sqrt(5))/4, q=1-p, mu=1/2+4p. For z>0 put

    r=pz, F=q+r, a=(F+q)/2, B=F/z^p, A=a/z^p,
    m=(q/z^p)^g (q/F)^k,
    v=(B^g-A^g)/(2m(1-2^(-g))),
    gamma=((2A)^g-B^g)/(2^g-1).

Let h=1 in the helper case and zero otherwise. The result is

    log2 C,   C = min_{z>0, v<1} B^h gamma/(1-v).           (1)

After cancelling common powers of z, v is a positive
polynomial with zero constant term. Indeed F^g-a^g has
strictly positive coefficients except for the constant
term, and it is multiplied by (F/q)^k and a constant.
The numerator of (1) is a positive polynomial times
z^(-(g+h)p). Thus the log objective is strictly convex
in log z, by log-sum-exp and the increasing strictly convex
function -log(1-v). It tends to infinity at both ends.
The unique stationary point is enough. All rows have
.35 < z* < 3.10, 0 < v(z*) < 1/2 and C < 1.008.

## 3. Two elementary profiles

Use the mass comparison in Revisit section 3. At multiplier
log2(pz/q) an unassigned block of size b, expected weight t
and debt W has factor D=2^W r^t q^(b-t). Write U for the
sum of allowed full word masses, with each one weighted r
and each zero q, and V for the part missing the selected bit.
The two elementary profiles are a pair with untested member
forced (P) and an active positive pair (A).

| Profile | D | U | V |
|---|---|---|---|
| P | r z^p | r F | q r |
| A | 2r z^p | r(F+q) | q r |

A completely free pair is P scaled by F/r on the output
side, with actual D no larger than scaled D by B>=1.
More generally a nonactive group with a free selection
is P scaled by r^(f-1) F^(b-f-1) where f is the number
of forced members. Its D is bounded the same way.

The key identity for a single selected bit of an active
triple is

    (U,V)_triple = F (U,V)_P + q (U,V)_A,
    D_triple <= F D_P + q D_A.

The first line expands the positive word counts. For the
second line the right side is r z^p (F+2q). Its value and
logarithmic slope at z=1 are 1/2 and mu. Indeed
2p(1+2q)=1 and 1+p+2p^2=mu. Log convexity gives the
bound against D_triple=z^mu/2 at every z. This reduction
uses a linear identity, not a public choice of profile.

## 4. A common prediction

Work first on .35 <= z <= 3.10. Use a public reference
hit probability (1+L)/2 with

    L = min(1,v/(1-v))  if v<1,
    L = 1 otherwise,
    beta=C/((1+L) B^h).

Equivalently use a silent assignment of reference weight
1-L and a private hit of weight L. Both give the same
weighted sum (1+L)U-2L V when the selected padding misses.
The second formulation can ignore arbitrary extras on a hit.
Here beta<=gamma by (1) if v<=1/2. Otherwise use
gamma>.51 on this interval. Also beta<=1 since v>.01
and C<1.008. Bounds used here are checked in section 7.

For a product of g elementary profiles with j active pairs,
subtract beta times the input D from the full mass U. Upon
dividing by (r z^p)^g the result is

    (2A)^j B^(g-j) - beta 2^j >= B^g-gamma.

To see this replace beta by gamma. As a function of 2^j
the first term is concave since 1<=2A/B<=2. Both endpoints
after subtraction equal B^g-gamma. Hence, with
V=(qr)^g, the surplus satisfies

    U-beta D >= 2v V (q/F)^k.                           (2)

Indeed B^g-gamma = 2v m. The elementary reduction
extends (2) to every product with no selected forced bit,
using products of U,D,V. If any selection is forced it
suffices to have U-beta D>=0. This follows because each
group has U/D at least min(1,A) and gamma<=A^g.

## 5. Padding that changes other groups

Fix X as in Revisit and factor out any untested helper
or tested helper from the independent free positions. An
assigned pattern on the remaining k' padding labels has
a factor r per one and q per zero. Here k'=k in the basic
case. Each tested helper or extra group member counts once
towards k-k'. For each such bit a miss costs an additional
factor at most q/F relative to V for the first selections.
For a free bit this is exact. For a positive group of size
b the probability of missing another member conditional on
previous misses is at most q/F under the tilted positive
word law. For a forced selection it vanishes. A helper
contributes F in the output and z^p in the input, already
accounted for in beta.

For a fixed pattern all untouched group factors D are
retained on both sides. If the pattern hits then only
U-beta D>=0 is needed. If the all-good pattern on these
k' positions is impossible we are done. Otherwise every
pattern is allowed. Changing from all good to any hitting
pattern can only relax the restrictions. Untouched factors
can only increase on this range of z by Revisit section 4.
The miss mass V on the *first* selections can only increase
as well, by inclusion of word sets.

Write V0 for V at all good. By (2), after summing over
padding patterns and dividing out the all-good pattern
mass and its untouched factors, the surplus is at least

    2v V0 (q/F)^k (F/q)^k' >= 2L/(1+L) V0 (q/F)^(k-k').

This pays the entire miss subtraction in the prediction.
The argument also works with V0=0. Thus the weighted output
mass is at least C times input mass in every fiber.

On z<=.35 or z>=3.10 keep the old padding and ignore it
for private hits. At the low end take L=.01. Each group
with no forced selection has U/D>=1.025, by AM-GM for
free companions together with the endpoint and derivative
checks in section 7. Thus even the silent mass alone pays
.99 times 1.025. With any forced selection the hit is
certain and the factor is at least 1.01. At the high end
use L=.55 for one group and 1 otherwise. Each elementary
ratio U/D increases and V/U decreases there. For one group
the two elementary weighted ratios at 3.10 exceed 1.008.
For two to four groups use U/D>=.888 and V/U<=.59 per
group, giving at least 2(.888)^g (1-.59^g)>1.008.
A forced selection has zero miss mass and U/D>=1.
The helper can keep its original law.

This covers all multipliers. As in Revisit, normalized
output weights achieve the corresponding support bounds
on score plus multiplier times weight change. Public
mixtures and separation give the claimed gain log2 C at
zero mean change. With no redraw one need not optimize
over the assigned positions.

## 6. Matching examples

Fix z at the minimizer of (1). Let X consist of a flag y.
With probability rho all g groups are active pairs. Otherwise
all are pairs with untested member forced. This conditional
description can use a positive clause between y and each
untested member, taking y=1 for active. Use independent
assigned padding bits of parameter r/F, independent of y.
The rule can change their law but not the flag. Take

    rho=(2m-B^g)/(2m(1-2^(-g))-(B^g-A^g)).

The checks give 0<rho<1 in every row. No claim of frequency
or reachability in the global comparison is needed for the
local optimum over arbitrary input laws.

For a silent assignment, the output to input mass ratios
conditional on the flag are B^h A^g and B^h B^g, respectively.
For a miss including depth, they are B^h 2m/2^g and B^h 2m.
For a hit take twice the silent ratios minus the miss ratios.
This includes a helper in the word sum if required. The
chosen input padding law is exactly its normalized tilted
law, so there is no input entropy slack.

To bound any strategy, take its actual public mode marginal
as reference. The information penalty in Revisit then holds
with equality. Adding the common multiplier times mean
change costs nothing overall. The log-sum inequality bounds
the result by the expectation over y of the log of the
reference-weighted mass ratio. By Jensen this is at most
the log of the weighted average ratio. A restriction to a
smaller word support can only decrease it. By the formula
for rho, the average silent and miss ratios agree and so
does the hit ratio. Their common value is C, by substitution
or by equality at both endpoints j=0,g in section 4.
This proves optimality for this class. Partial splits,
changes to y and credits from other tests are outside it.

## 7. Arithmetic

Run python -B -m unittest test_exact_scores test_revisit
test_hidden_triples with assertions enabled. The first
test uses rational intervals with the bracket for p of
Hidden triples and base-two logs enclosed by the directed
log routine of Pending with 10^-12 allowance. For each
row it brackets the log derivative zero and bisects with
certified signs. It encloses the score, rho and v over the
resulting interval. It checks the lower bound on gamma by
subintervals of length .05 using the positive polynomial
numerator at the left and the power denominator at the
right. For v>.01 use k=0 at the left endpoint and
monotonicity. Tail checks use the logarithmic derivatives
of U/D and log convexity. At rational proxy points two extra tests enumerate full words to
check the triple decomposition and the matching mass identities.
The tests check these finite
estimates, not the entropy transfer or the conjecture.
