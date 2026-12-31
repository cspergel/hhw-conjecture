# Projecting a pair to spend one reserve label

Unreviewed AI-assisted research draft. We replace the
two-defective conversions of [Reserve inspection](RESERVE_INSPECTION.md)
by a positive pair and a projection. We also postpone ordinary
entry, including when no active marks remain. This gives a
larger payment without trying to infer worst-case behavior
from a typical input. The asymptotic conjecture remains open.

## 1. Statement

Use [Paid misses](PAID_MISSES.md). In a pruned tree for d
defectives on 3d items of height at most 3d-S, for sufficiently
large S, one path has M=X+J disjoint double returns with

    2.78 M >= S + .14 N,
    (1-1/5000) V >= S + M - O(log(d+2)),                      (1)

where V=R+N+u. Here N counts designated free pair misses
only after the quota below. R counts the remaining excess
width outside N and the prefix and marked-miss group E0.
The cumulative width bound (2) of
[Reserved replay](RESERVED_REPLAY.md) still holds on that
path. All logs in this note are base two.

The new excess hits in this proof are **not** added to M.
An opening and a first touch sharing a defective can pay
one excess hit without either test having two defectives.
The fraction in (1) replaces the much smaller fraction
in Reserve inspection, not its separate multi-hit conclusion.

## 2. Cut and counts

Use the prefix of [Double returns](DOUBLE_RETURNS.md).
Let K,G,t be the actual remaining defective, good and row
counts. Stop at the first completed move with

    X>=.55 S,   G>=4.19 K,   or   t>=c(G/K) K,

where c is affine through (2,.53) and (4.19,.025).
The residual height budget is now

    2.39 K + .305 G - t - S + 1.78 X + O(1).                (2)

Indeed 2.39+2(.305)=3 and 2(2.39)-3=1.78. In
[Cross clocks](CROSS_CLOCKS.md) section 3 the short cycles
still balance, deleting one defective and at most two goods
costs at most three, and a double crossing spends one test
and deletes two rows for two defectives. As before G>=2K-4.
Before the crossing stop S-1.78 X>.021 S, so nonnegative
budget and the upper ratio bound give K=Omega(S). Changes
in these counts per move are bounded. Thus at the cut
G<=4.19K+O(1), t<=.53K+O(1), and the same one-witness
feasibility argument applies throughout the prefix.

Fix the following counts using the cut values, even if
the crossing stop came first:

    j1=floor(10^(-8) K),   q=floor(G/5000),   j0=j1+q.

Start with K-j0 virtual defectives and G+j0 virtual goods
on the same positions. This is feasible even at a crossing
stop since j0<.001 K and there are at most .53K+O(1) rows.
The reserve j starts at j0 and equals the difference between
actual and virtual defective counts. Current virtual goods
are denoted by g. Thus actual goods number g-j.

At a crossing stop take all rows as exterior and b=0 marks.
Otherwise mark the b isolated triples as in Double returns.
Use [Wide timing](WIDE_TIMING.md) with the score per mark
raised from 1.834 to 1.8343. Replace the discount 2^(-.834)
by 2^(-.8343) on the three wide rows and the mixed row.
Keep the other options, support and assignment price 2.78.
The numerical check below verifies the strict entropy gaps
with the same laws. Pure and two-mark steps still require
at most the earlier 1.9 per mark. The adjacent ratio proof
is independent of the discounts. In [Wide cost](WIDE_COST.md)
the changed discount and score cancel in the comparison
with ordinary counts. Thus a width-ten-or-larger majority
miss still permits release before answering with loss at
most five bits. We will use this only after q conversions.

## 3. Before the quota

Until j=j1, use the marked induction including when b=0.
Do not stop for ordinary counting, even on a wide test.
Use the unchanged marked-touch rules. At every exterior
test follow a larger virtual mass child, without the
special free pair rule, with one change below. Check
g<=j+9 before each step and finish on any actual input
if this guard is reached.

Whenever the chosen exterior child would miss at width
at least two, take any two queried items. Delete their
names from every exterior clause, keeping the shortened
clauses. Require their pair positive on the actual layer,
take the hit, and project the isolated pair. Leave its
partner as a free slot on both layers. This is one
conversion. Decrease g and j by one each. No actual good
has been removed and no virtual defective has been spent.

Here is the mass and feasibility check. Every virtual
word on the proposed miss has both chosen bits zero.
Map these two zeros to a single zero on the released slot.
The map is injective and preserves the residual index and
weight. It witnesses all shortened clauses, so none became
empty. No requirement is imposed on the other tested items
beyond the retained clauses. The projected virtual family
therefore has at least half the parent mass. The slot
is unrestricted in the full child family. Fixing one
actual pair member defective and adding the remaining
j-1 reserve labels to any projected virtual word satisfies
all old constraints and the initiating hit. As usual the
orientation is chosen at first touch. There is a real good
for projection. All other steps remove at most two goods
on a miss before the quota.

The hit plus projection supply two depth units against
a loss of at most one bit. This is one bonus unit in the
score, even at b=0. Independently they supply one excess
hit. They share a defective on first touch or the opening
is already multi-defective on a lift keeping both. In the
avoiding exchange use the post-exchange first touch as in
Paid misses. The strengthened earlier clauses avoid the
projected pair. Only one projection is processed on any
one inserted hit, including when several pairs are touched.
This is the usual isolated-pair lifting argument, not a
claim about the length of every possible continuation.

### Why the quota must be reached

Before the guard and with j>j1, the actual tree cannot
already identify the input. A supported virtual word has
multiple extensions by j labels. The simulation has finite
depth. If the guard wins before quota, at most nine actual
goods remain. Until then no exterior miss had width above
one after the cut. The only other misses throughout the
prefix and simulation belong to E0. Thus V is bounded by
an absolute constant after lifting. Indeed the terminal
part consumes at most nine goods and an earlier final-miss
exchange can restore at most two more. Further exchanges
in the appended part reuse the same supply. This contradicts
V>=S+M-2 from Paid misses, which only uses disjoint excess
credits and the height bound, independently of the score
comparison. Hence all q conversions occur.

## 4. After the quota

With j=j1 use the ordinary stops and the free pair rule
of Reserved replay from the current state. In particular
the nine-good guard now permits the small terminal loss,
and an exterior majority miss of width at least ten stops
the marked induction before answering. Use the ordinary
mixture and replay there. The universe never exceeds 6K
and the losses in Reserved replay (4)-(7) involve only
j1, not j0. No virtual layer-to-layer thinning cost (3)
from that note is needed because section 5 below estimates
the starting layer directly. The terminal losses including
the guard are below .000001 K for large K.

All conversions have indices separate from the groups in
Paid misses (4). Consequently excess hits number at least
E0-1+M+q. The last-swap bound yields

    V >= S + M + q - 2.

Moreover V<=G+O(log(d+2)). Earlier misses were in E0,
and the only extra goods from terminal lifting are bounded
as in Reserved replay. Its cumulative estimate applies
because misses before the quota are narrow and its suffix
has the same lower reserve density. This proves the second
part of (1). At the crossing stop we need no designation
or score comparison. Set N=0 there, treating all subsequent
exterior misses as R, and use X>=.55 S. At that stop one
can go directly to ordinary replay once the quota is met.

## 5. Shifted cut certificate

Suppose the crossing stop did not occur. Put r=G/K,
c=t/K, B=b/t (zero if empty), and

    alpha=r/5000+10^(-8),    P=.38,
    D=1-alpha-cB(1+P),       E=r+alpha-cB(2-P).

D,E are the exterior virtual counts per K at the cut,
with isolated residual index nearest Pb and bounded count
rounding. The exterior has a linear surplus over one
defective per remaining row. The mode bounds in
[Layer transfer](LAYER_TRANSFER.md) give the same [.01,.4]
interval for large K. For example D-c(1-B)>.26 and
D+E<=5.2, while D/(D+E)<=1/3 since the removed marks
have defective fraction 1.38/3 and r>=2 up to rounding.

For a certified interval [l,h] put y=1-l, f=1-y^2,
v=1-y^3 and

    L=min_{i=1,2,3} 1+log2(v^i-y^3 f^i)/(1+i).

The check in test_projected_reserve.py proves

    -D log2 h - E log2 y + c[(1-B)L+B(2.8343+H(P))] + alpha
         > 2.39 + .305 r + .000005,

where H is binary entropy. As in [Star returns](STAR_RETURNS.md)
use the increasing probability bound at l before applying
the star estimate. Check both B endpoints and both ends
of the affine row boundary. For r=4.19 interpolate down
to c=0 using the empty endpoint entropy minimum, which
also passes. These are affine interpolations at fixed
trial probability. Bounded overshoots only affect o(K).

The term alpha includes the projected depth bonuses:
q=alpha K-j1+O(1). The mark term includes one row credit.
The virtual cut potential plus q thus exceeds (2) by at
least

    S-1.78 X + .000005 K - j1 - o(K).

After the terminal costs we obtain
1.78 X + 2.78 J >= S+.14 N, proving the rest of (1).

## 6. Why change the path?

As a diagnostic, take disjoint pairs and resolve every
positive pair completely. Test the first member and, if
positive, the second. This is a variant of the splitting
step in [Aldridge, Algorithms 4-5](https://arxiv.org/pdf/1901.09687).
On inputs 00,01,10,11 the costs are 1,2,3,3. The excess
hits are 0,0,1,1. At independent density 1/3 the mean
cost is 17/9 per pair and the mean excess hits and excess
width are 1/3 and 4/9. For population n divisible by six
the uniform n/3 layer has the same limiting averages in
probability. Independent pair counts have exponential
tails at each fixed proportional deviation, and conditioning
on total n/3 costs at most n+1. Thus even with repeated
protections the ratio tends to 3/4 on typical inputs.
This example is a complete tree before forced-test pruning,
not a worst-case upper bound beating individual testing.

The new path pays a larger fraction, but the quota only
accounts for G/5000 up to rounding. A linear number of
remaining narrow misses can still exceed these payments.
No resolution of the asymptotic conjecture is claimed.

Run python -B -m unittest test_projected_reserve. The
tests check the cut, local mappings and arithmetic, not
the general path induction or the inherited projections.
