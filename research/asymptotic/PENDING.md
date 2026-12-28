# Deferring entire components through arbitrary delays

Unreviewed AI-assisted research draft. This is a different terminal
comparison from [Shared budget](SHARED_BUDGET.md). Its local part is
a finite mathematical certificate checked by test_pending.py. Its
transfer to the original problem also needs the earlier prefix,
projection, layer and network lemmas.

**Scope.** Starting with disjoint positive triples and free items,
one can pay for every query that meets just one pending component
and any number of still free items. The order of visits to components
can be adaptive. Even extensions of arbitrarily long duration do
not need a limiting argument. The proof places no restriction on
queries using only already assigned items. A query combining
components or using already assigned padding can still incur a
loss. Such padding can arise from the procedure itself. Thus even
a starting family consisting solely of positive triples and free
items is not solved for arbitrary tests.

## 1. Bound

Use the prefix of [Deep cut](DEEP_CUT.md) with the stopping mean
mu=1/2+4p per isolated triple, p=(3-sqrt(5))/4 and q=1-p.
Keep the arm charge A and path surplus S of Shared budget.
Subject to the dependencies above, every saving tree satisfies

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S
        <= A + E[sum of discharge charges] + O(sqrt(n)).

Only premature discharge in section 6 has a charge. There is
no cost for time spent pending or the number of local tests.
Different choices of policy can give different histories.

After opening the specified cycles and contracting bookings,
start with the constrained exterior already assigned on its
near-mean layer as in Joint draws. Each remaining isolated triple
is pending. The unconstrained slots, including available spares,
start free. The logical family always uses one exact total.
An assignment here is hidden data for the entropy proof. It
does not impose a new public restriction. All public comparisons
use a deterministic first optimal query of the current full
family, skipping forced tests, with immediate re-optimization.

## 2. Inventory and prices

Each pending component is a disjoint set of unassigned positions
with only its listed positive clauses. A free slot is unassigned
and has no clause. All other unfixed slots are assigned. There
are no clauses crossing this partition. The permission to carry
a component means that the rest of the proof owes it

    W(s) = a M + B (v-M) - H,

where v is its size, M its target weight, H its price and
a=-log2 p, B=-log2 q. A free slot uses M=p and H=0.

Let A_m be a triple x,b,c with a path of m pairs starting at x
through distinct y1,...,ym. P_m is just a path of m pairs on
m+1 vertices. Masks below use bit 0 for the first label and
ordinary decimal notation. Each mask is a positive clause.

| Component | M | H |
|---|---:|---:|
| A_0 | mu | 1 |
| A_1 to A_5 | 1.730, 2.440, 3.060, 3.658, 4.303 | m+1 |
| A_6 through A_56 except 54,56 | .618m+1.2 | m+1 |
| A_54 | .618(54)+1.35 | 55 |
| A_56 | M(A_54)+1-p | 57 |
| P_2 | 1.520 | 2.132 |
| P_3 | 2.410 | 3.285 |
| P_4 | 2.944 | 4.230 |
| P_5 | 3.630 | 5.288 |
| P_6 | 4.267 | 6.286 |
| P_7 | 4.900 | 7.303 |
| P_8 through P_27 | .618m+.61 | m+.311 |
| (5,9,14) | 2.220 | 2.890 |
| (5,38,56) | 2.530 | 2.960 |
| (3,6,20,152,224) | 3.690 | 4.933 |
| triangle (3,5,6) | 2+p | 2.777 |

The triangle is cleared immediately. Use the first-touch rotation
of Zero cycles, then the isolated pair lemma. Two defectives
and two depth units leave one free slot. The required price
2(a-1) is less than 2.777. No assigned slots are part of either
projection. As throughout this comparison we do such operations
only with ample count slack, as specified in section 7.

## 3. One local move

Suppose an exact query meets one pending component and j free
positions and nothing else. We may also use just a subset of
any proposed query if our answer on that subset is always a hit.
In this case ignore all extra positions. A subset hit certifies
the actual answer and pays one depth unit. No private negative
answer is needed.

Use a public random choice between two options independent of
earlier hidden data given the public history. The choice itself
is free in the lower-bound comparison. For each option the
minimum height of the old family dominates the earned depth
plus the minimum height of the new family. Thus it dominates
their average. In particular two options may use the same OR
answer. There is no claim that the actual tree makes this
random choice or learns its value.

An option specifies the answer, fixes d defectives and g goods
including forced positions, and claims b extra depth units by
contracting b isolated pairs. Include the reserved defective
of each such pair in d. It may hold one resulting independent
component u pending with its table parameters M',H', zero if
absent. Draw the remaining N positions as assigned data.
Write c_k for their admissible assignment counts by weight.
Draw proportional to

    p^k q^(N-k) t^k

per assignment for a specified positive tilt t. Write Z for
the sum and w for the mean. In particular v+j=d+g+N+size(u).
The two coordinates of this option are

    L = d + M' + w,
    G = 1 + b + d log2 p + g log2 q - H' + log2 Z - w log2 t.

Choose the probabilities so that average L is M+jp. The required
second inequality is average G >= -H. Indeed the new assignment
entropy is aw+B(N-w)+log2 Z-w log2 t. Substitute it and W(u),
add 1+b, and subtract W(s)+j W(free). The mean terms cancel
in expectation and the difference is H plus average G.

## 4. The tight extension and the finite cap

The exact query y_m plus a new free item extends A_m, using
x for y_0. On a hit keep A_(m+1). On a miss use the following.

* For m=0 contract b,c and leave the spare free.
* For m=1 fix x defective and leave b,c free.
* For m>=2 fix y_(m-1) defective and keep A_(m-2).

Every miss uses two goods. Every option pays exactly by
a+2B=3 and the prices in section 2. Mix the two answers.
The desired M(A_m)+p lies between the miss weight and the
hit weight, checked for every m<56. For m=56 take just the
miss, whose weight is **exactly** the target by the special
choice of M(A_56). Thus the method can process further
extensions without holding a chain longer than 56. This is
a restriction of the adversary's selected histories only.

## 5. Coverage of local queries

Run python -B -m unittest test_pending in this directory. The
file is self-contained. Small states use inclusion-exclusion.
For A_0 through A_5, P_2 through P_6 and the three nontriangle
mask entries, enumerate every nonempty component submask,
excluding pools containing an entire clause. Try j from 0 to 7.
First try a private hit. If successful every superset is covered.
Otherwise check the exact two-answer menu or the extension rule.
At j>=8 one can use just eight fresh items, leaving the pending
component unchanged. The free-only hit calculation uses target
8p and zero old price.

For the small menu erase tested goods on a miss, or add the
pool on a hit. Delete duplicate and nonminimal clauses.
Fix singleton clauses, contract isolated pairs, then use either
the full remaining distribution or hold the entire nonfree
part when it is isomorphic to a table state. The code tests
isomorphism by matching clauses and comparing the multisets
of position incidence vectors. Free bits including any new
spares outside the held state may be assigned immediately.

For long A_m use the following complete menu up to exchange
of b,c. Put e=y_m.

* Private hits on x, each internal y_i, b+c or b+e.
* Private hits on b or e with three fresh bits.
* Exact b with 0, 1 or 2 fresh bits, and e with 0 or 2.
* The extension rule for e with one.

For long P_m use private hits on an internal vertex, both
endpoints, or one endpoint with two new bits. Otherwise test
an endpoint with zero or one new bit exactly. These lists
cover all nonempty contacts by containment or equality.
The path counts are computed by appending bits, retaining
the last bit, whether the pool has hit and the weight.

Long rows may simply draw the entire resulting group.
The extra choices in the code follow from these reductions.

* A hit on y_(m-2) leaves A_(m-3) and an isolated final pair.
  Fix that tested defective and contract the pair before drawing.
* A miss on b plus one free bit leaves P_(m+1) starting at c.
* A singleton endpoint hit on P_m leaves P_(m-1).
  An endpoint miss, with or without one extra free bit,
  forces its neighbor and leaves P_(m-2).

The code tries finitely many tilts and uses a floating-point hull
only to propose two options. It checks bracketing and the
cross-multiplied payment with fractions. For clarity, P in the
code differs from p by less than 10^-19 by squaring. All counts
involve at most 67 positions, so replacing the
product parameter changes each nonzero weight by a relative
factor within 10^-16 of one and a normalized mean by less than
10^-12. Tilts lie in [.1,6]. The logarithm routine normalizes
to [1,2) and performs 44 squarings with 120 fractional bits.
Each truncation loses less than 2^-119 in logarithm before the
remaining rescaling, since its input is at least one. Undoing
the successive doublings gives error below 2^-43 including
the final discarded fraction. Thus each option coordinate is
within 10^-11, including the table proxies. The checked gaps
10^-8 in the means and 10^-7 in the cross product suffice
(the absolute scores are below 500 and the mean gaps below 70). The exact zero-margin extension is separate.

## 6. Nonlocal queries

Take real observations on assigned slots alone. A free item
can always be assigned as a p-bit with no charge before a
query. Give local moves priority to preserve the free supply.
If there is an eligible private hit in a nonlocal query one
may use it. Otherwise a simple fallback is to assign one
contacted pending component without claiming a test and
reconsider the query. Use the same two-option calculation,
now with just the unmodified assignment counts, no new slots,
no earned depth and the following permitted loss.

| Prematurely assigned component | Charge |
|---|---:|
| A_0 | .096 |
| A_1 | .036 |
| A_m for m>=2 | .070 |
| P_3 | .165 |
| Other P_m | .105 |
| (5,9,14) | .177 |
| Other nontriangle mask states | .025 |

The test subtracts the unearned unit and adds this charge.
Always clear triangles first. Fallback assignments can only
decrease the number of unassigned slots. Thus after finitely
many such operations the query can be processed. They leave
the logical family unchanged. These deliberately conservative
charges are not asserted to improve all earlier bounds.

## 7. Fixed count and entropy

Here are details because a pending component can survive many
other tests. Keep all assigned bits in a hidden list Y, including
any subsequently determined by public observations. Keep a
public debt sum W over all unassigned components and free slots.
Public data include the choices of moves, answers, projections
and the stop decisions below. At any history the part of the
logical family on assigned slots has only public restrictions,
independent of the pending clauses before imposing the total.
The hidden list is a sample consistent with those restrictions,
not a restriction of the logical family.

After subtracting known defectives and the actual weight of Y,
let R be the remaining required weight on unassigned slots.
Their feasible interval is [l,u], the sum of minima through
the sum of sizes, since all clauses are increasing. Stop as
soon as R lies within 100 of either endpoint. Announce only
the stop decision, not R. Until then any option and every
assignment in its support can be completed, since it affects
at most 67 slots. This gives ample goods for all projections.
If a triangle arises clear it as part of its creating option.
A singleton family cannot be reached while well inside the
interval. For example any one component can take two different
weights while the others absorb the difference. All component
means are at least .01 from each endpoint, checked in the code.
For A_m the minimum is 1+floor(m/2), achieved by taking x
and alternating down the remaining path. For P_m it is
ceil(m/2). This argument includes the one-slot free type.

The difference between R and the sum of target means starts
bounded by the exterior layer rounding. It is a stopped
martingale with bounded increments, using the filtration
including the hidden data. On a local move the public mixture
is sampled independently of Y given the public past, and
the first coordinate identity gives zero conditional drift.
Clearing a triangle subtracts exactly two. A discharge or free
assignment has its designated mean. A test of Y does not
change the difference. Fixed assigned bits may simply remain
in Y, so they are not subtracted twice. There are O(n) steps
since every paid test drops minimum height, and each zero-depth
assignment uses a previously unassigned slot permanently.
Consequently the expected absolute final difference is O(sqrt(n)).
Since every type has at most 59 positions and a fixed positive
distance of its mean from both endpoints, the expected number
of slots unassigned at stop is O(sqrt(n)).

For the height bound telescope conditional entropy of Y plus
W. A public random choice independent of Y costs no entropy of
Y. The new assignment adds its entropy conditional on that
choice. For a local step the branch is specified by the option,
so no further answer entropy is lost. Section 3 then pays the
old debt out of the new debt, the assigned entropy increment
and the depth drop, in expectation. The same holds for
discharges with the stated allowance. An assigned-only test
can reduce conditional entropy by at most its one depth unit.
The sequence of stop decisions can cost at most O(log n) in
total by the entropy chain rule since it encodes one index
among O(n) possibilities. At stop the logical height dominates
the conditional entropy of Y. Indeed every distinct such list
has a completion and distinct lists differ on a retained or
publicly determined bit. The remaining W costs O(sqrt(n)) in
expectation. This proves the claimed transfer after adding the
initial exterior entropy and the prefix estimate.

The finite test checks the numerical obligations of this local
argument. It does not check the martingale proof, the earlier
dependencies or the size of the nonlocal term. Controlling
collisions between pending groups and tests with old padding
remains necessary for this approach.
