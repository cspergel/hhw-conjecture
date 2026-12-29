# Reconsidering padding in the hidden triple comparison

Unreviewed AI-assisted research draft. This uses
[Public mean](PUBLIC_MEAN.md), [Hidden triples](HIDDEN_TRIPLES.md)
and the entropy comparison of [Reopening](REOPEN.md).
It changes the policy. The asymptotic conjecture remains open.

## 1. Result

Drop publicly fixed goods from tests. A test with a publicly
fixed defective can simply be answered. Count distinct labels
including the remaining assigned padding, even when the assigned
values are strongly correlated. Call this count the size of a
test. It differs from the number of unfinished groups it meets.

In the necessary inequality of Hidden triples we can restrict
all charged tests as follows, with terminal error O(n^(4/5)).

* No test of size five or larger is charged.
* At size four only a test of one member of a two-position
  remainder and three assigned labels can be charged. It must
  be possible to have a forced member in this remainder.
* At smaller sizes keep the original rules, including the
  paid pair and private hit rules. In particular the joint
  test causing a silent split in the two-label exception has
  size at most three.

Count the gains of Hidden triples only on tests still using
those rules. Tests replaced here earn at least zero. The
Public mean gains can be kept when there are at least four
distinct unfinished groups. All recorded active events refer
to the current assigned values. After a redraw these may
differ from the values at an earlier test. In the exception
the privately good split member is good at charging time.
Past public answers never change.

The proof gives a little more. When one tested position of
an intact triple meets three assigned labels and there has
been at most one previously visited member of that triple,
the entire group can be assigned. Thus a positive answer
there need not leave a new group of interest.

## 2. Logical representation and policy

Keep the original positive triples, all positive answers and
fixed goods. A hit guaranteed on a subset may be recorded
just on that subset. Every constraint other than an original
triple is on assigned positions, or is one member of a group
together with assigned positions. The latter is called a
trigger. It forces the member precisely when its assigned
part misses. A silent split first assigns the pivot and hence
leaves a two-position group. Its original triple now requires
the other two to be positive exactly when the pivot is good.
A public miss also assigns the removed member as a fixed good.
Retain a pivot in the list even if its value is public.

Given the assigned list, a nonempty set of forces suffices
for the original positivity. Otherwise a group is active if
its original positivity is still required, or consists of two
free positions. This is exactly the conditional description
of Hidden triples. In particular increasing assigned bits
can only relax the group requirements. The assigned-only
conditions form an increasing family after removing fixed
bits. These descriptions refer to the logical constraints
before the common total, not the support of a sampling law.
Do not freeze a privately sampled bit just because a law gave
it probability one.

At the start of each test count the contacted groups.
With none use an assigned observation, with four or more
use Public mean. A test containing an entire intact triple
can be answered positively without changes. For one to three
groups the following table gives paid moves. Choose subsets
of the tested positions publicly. The first column lists
how many positions to select per contacted group, up to
permutation. Select k distinct tested assigned labels too.
All contacted groups will be assigned. Any extras may be
ignored on a hit. On a silent assignment the same query is
then on assigned values only, so observe it normally.

| Selections | k | Restriction |
|---|---|---|
| 1 | 4 | None |
| 2 | 2 | None |
| 1,1 | 2 | None |
| 1,2 | 1 | None |
| 2,2 | 0 | None |
| 1,1,1 | 1 | None |
| 1,1,2 | 0 | None |
| 1 | 3 | Intact triple with at most one previously visited member |
| 1 | 3 | Pair with no possible forced member, including after allowed redraws |

For the last row use only pairs with no remaining trigger
capable of forcing a member on the logical family. If a
trigger is logically incapable of forcing, it can be removed.
All restrictions here are public. Use the table whenever
applicable and Hidden triples otherwise. On a test with only
one unassigned member of an intact triple, the ordinary test
never charges it, even when the table does not apply.
These cases give section 1 by counting labels. The table
also ensures every new trigger has at most three assigned
labels. This includes ordinary tests following silent steps
because those tests started with size at most three if they
touched multiple groups. Earlier arbitrary assigned clauses
do not count as triggers.

## 3. Conditional mass comparison

Let B be the k assigned labels and X the rest of the assigned
list. Condition on the public history. Use base-two logs.
For z>0 write

    r=pz, F=q+r.

Give an assigned word mass r per one and q per zero. A
pending group with mean m, size b and debt W contributes

    D = 2^W p^m q^(b-m) z^m.

Thus the possible factors are

    active pair       2p z^(1+p)
    active triple     z^mu / 2
    f forced ones     r^f z^((b-f)p).

The last line includes a free pair. For each X sum the input
products over all allowed patterns on B. In the output one
can use these patterns afresh, assigning the contacted groups
subject to their restrictions at the **new** pattern. All
other groups keep their conditional description, recalculated
at that pattern.

Use two public modes with reference weights 1-L and L.
The first assigns without a test. The second earns a test by
requiring a hit within the selected positions. Multiply its
mass by two. It suffices that for every z there be common
weights for which the weighted output sum dominates the
input sum separately at every X. The weights may depend
on z and the public test shape, not on X.

For completeness, use the change of assigned entropy plus
depth and expected debt change as the score. If A is the
public mode and C the new word including the new B, the
assigned entropy change is

    H(C | X,A) - H(B | X) - I(X;A).

Bound the information cost above by the average divergence
of the conditional mode law from its reference. Add log(pz/q)
times the expected change of actual assigned weight plus
pending means. The old entropy and linear terms at fixed X
are bounded above by the log input sum, by log-sum. The new
terms including the reference cost can attain the log of
the weighted output sum by normalized weights. Common size
constants cancel. Thus at each multiplier a nonnegative
modified score is available. Use the true information cost
and the compact convex hull argument of Public mean to
obtain nonnegative score at zero expected change conditional
on the public history. Public randomization independent of X
and the old list realizes convex combinations. Zero reference
weight simply excludes that mode in the supporting argument.
The silent choice can always retain B and assign the groups
at their old means, so there is no feasibility issue.

## 4. Reducing the fibers to finite inequalities

First take -3/2 <= log z <= 13/8. On this interval relaxing
a group requirement never decreases D. Removing a force
while staying in the forced/free formula multiplies by
1/(p z^q). Going from one force to an active pair multiplies
by two, and to an active triple multiplies by
z^(mu-1-2p)/(2p). Dropping a positive pair to two free
positions multiplies by 1/(2p z^q). The decreasing factors
are above one at the right endpoint. Multiple changes follow
by transitivity.

For a contacted group let U be its full assigned mass and
V an upper bound for the mass missing its n selected members.
For an active group of size b use

    U=F^b-q^b, V=q^n(F^(b-n)-q^(b-n)).

With f forced use

    U=r^f F^(b-f), V=q^n r^f F^(b-f-n) if n+f<=b, else V=0.

If a selected member is forced the true miss mass is zero.
The upper bound covers every placement of the forces.
For a profile s of the contacted groups let D_s,U_s,V_s
be the respective products and put

    A_s=(1+L)U_s-D_s,   K=(1+r/q)^k-1.

For k=0 it suffices to check A_s >= 2L V_s. For k>0 check

    A_t >= 0 for all t,
    A_s - 2L V_s + K A_t >= 0 for every relaxation t of s,
    including t=s.

Indeed whenever B hits, its weighted surplus is A_t times
the mass of B and the other groups. If B cannot be all good,
this proves the claim. Otherwise all patterns are allowed by
monotonicity. Take s at the all-good pattern. Every hitting
pattern gives a relaxation and at least the old product D
for the untouched groups. Relative to the all-good pattern
the hitting pattern weights sum to K. Taking the least A_t
proves the second inequality is sufficient. This argument
allows the old padding to control other groups, even many
of them, without any independence.

## 5. Tails and verification

Outside this interval retain the old assigned labels. Below
the interval silently assign all contacted groups. U/D >= 1
for each group. For forced/free groups this is weighted AM-GM
on F >= z^p. For active groups the verifier checks the ratio
and its negative log derivative at the left endpoint. The
log ratio is convex in log z by the positive monomial sum.

Above the interval select one tested member in each contacted
group. Use L=.55 for one group and L=1 for two or three.
Ignore all assigned extras on the private hit. Check
(1+L)U_s-2L V_s >= D_s at the right endpoint. Each U/D
is now nondecreasing by the same derivative check and
convexity. Each V/U is nonincreasing, directly for free
selections, and for active groups because at weight a the
chance that a fixed position is missed is 1-a/b. The tilted
weight increases stochastically. Hence the inequality persists.

Run python -B -m unittest test_revisit test_public_mean
test_hidden_triples on one line with assertions enabled.
For each dyadic interval the verifier seeks one L on a
2^-30 grid that works at both endpoints for every row.
The numerator of the comparison is a positive sum of
monomials, since U-V has nonnegative coefficients and
K is expanded without its constant term. Its exponents
lie in [0,10]. The log base two has second derivative at
most 100 ln(2)/4 in log z and the log denominator is convex.
For interval length b<=1/8 a factor 1+10b^2 covers the
interpolation loss by the chord bound. Failed intervals
are bisected. Endpoint products use the proxy p of Pending,
the directed powers of Anchor and truncation to 64 fractional
bits. The extra factor 10^-8 covers rounding. For example
on this range all nonzero local masses exceed .0001,
the proxy exponent errors are below 10^-16, and the errors
in each factor are below 10^-14 relatively for the directed
approximations at these sizes. Even treating U and V errors
separately, 0<=V<=U and the comparison is against D.
The ratios U/D for individual groups are below 10 here by
the displayed formulas. These loose bounds suffice for the
at most three factors in a product and the positive sum
with K. The test also checks the full and worst missed masses by direct
word enumeration at three points and checks transitions by
inclusion of feasible word sets. The arithmetic checks are finite, not formal proofs
of the entropy or stopping arguments.

## 6. Controlling repeated changes

Use N for the original size and b=ceil(N^(1/5)). As soon
as an assigned label has accumulated b incidences in
trigger clauses or original triples with pending members,
reveal its value and keep it fixed. Count additions only,
even after an incidence ceases to matter. The total added
is O(N) since each new trigger has bounded size and each
silent pivot creates at most one additional original-triple
incidence. Earlier assigned-only clauses do not change group
descriptions. Thus the revelations cost O(N/b) bits.
When a label becomes assigned, old one-member triggers
at that label become assigned-only. Revealed goods may be
deleted and known hits may simply be answered.

A redraw changes at most four old bits and can affect at
most O(b) other groups. Conditioned on a list, feasible
weights still form an interval. Stop within 100(b+1) of
either endpoint. Every new word lifts before stopping
because the change in the required weight and the change
in feasible endpoints are bounded by the size of the
involved groups plus the old bits. The target discrepancy
changes by O(b) and has zero conditional mean given the
public past. Revealing a hub changes neither its actual
value nor the target. Every silent assignment consumes
pending positions, so there are O(N) operations as before.

Use the randomized block reports of Public mean with block
length b and encoding magnitude O(b^2). The two orthogonal
difference sums each have second moment O(N b^3).
Their expected absolute contribution is O(N^(4/5)) and
the reports cost O(N/b) bits. As in Hidden triples the
remaining debt is bounded in expectation by the discrepancy
plus the stop buffer up to a constant. Terminal assigned
entropy is still a lower bound on height because the list
uses actual positions and each supported list has a
completion. This proves the asserted error estimate.
