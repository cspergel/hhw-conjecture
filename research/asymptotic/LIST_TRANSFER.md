# Moving tight lists and a stronger bound from split and overlap

Unreviewed AI-assisted research draft. These restrictions complement
[Forcing excess three](AFFINE.md). They leave the cutoff open.

## 1. Adding an item to a pool

At base (k,g), k,g>=1, write F(k,g)=M(k,k+g). A list of q
disjoint positive pools of sizes at least two on k+q defectives
and g goods has height at least F(k,g)+q by pair contraction.
Equality means tight. All tests are OR tests, and multiple
defectives in one pool are allowed.

Suppose the height is at most h+q. Increase g by one. We may
also enlarge any one pool by one and still achieve h+q+1.

Induct on q. With no pools use ordinary restoration. Otherwise
test the added label inside the selected pool. Its miss returns
the original problem. Its hit removes that pool constraint and
one defective, leaving the other q-1 pools at (k,g+1). At
(k,g) those other pools cost at most h+q-1 by requiring a pair
in the selected pool positive and contracting. By induction at
(k,g+1) they cost at most h+q. An optional enlargement can
always be undone by requiring the smaller pool positive, leaving
the extra label free.

Conversely we may introduce a disjoint positive pair when there
is room, paying one test above the budget without it. Test one
member, remove a known defective and keep the other as a free
label, ignoring any known good status. We use the
[project paper](../../paper/HHW.typ) for contraction, restoration,
downward transfer and two more items.

## 2. Removing a defective

Let k>=2, t=F(k,g)<=k+g-2. Given a tight list with all sizes
at least three, there exists a list at (k-1,g) with q' pools
solvable in t-2+q' tests. Its positive excess parts (size minus
two) are obtained by grouping the original parts and summing
within groups. In particular total excess is unchanged.

Induct on g. The empty list uses ordinary downward transfer.
A saving requires g>=3 since F(k,1)=k and F is nondecreasing.
At an optimal root no pool can be touched twice, since requiring
the two queried members positive retains the lower bound after
a certain hit. For any nonsingleton opening require a queried
pair positive. If disjoint, contract it. With one or two contacts
apply [Star lift](STAR_LIFT.md) at each. With one contact this
replaces one member of a pool. With two contacts sizes r,s merge
to r+s-2. Counting the hit and projections costs two tests in
the first two cases and three in the last, exactly as claimed.

On a singleton miss the height at (k,g-1) is at most t-1+q.
One pool may have shortened. Since F(k,g-1)>=t-1, the new list
is tight, the ordinary cost equals t-1 and still saves. Contract
a resulting pair if necessary. Apply induction at (k,g-1).
Restore one good by section 1. If a shortened part survived,
enlarge its resulting group. If a triple disappeared, add its
unit of excess to any surviving group. If none survived, first
introduce a pair at (k-1,g-1), then enlarge it. There is room
since k>=2 and g>=3. If nothing shortened use plain restoration.
This gives the desired budget and grouping in every case.

Consequently along any vertical run of cost drops exactly two
the list stays tight up to grouping. Also whenever adding one
good raises ordinary cost by one, a tight list can gain a unit
of excess and remain tight, introducing a pair first if empty.
For example the maximum tight excess at fixed g cannot decrease
along a saving run of two-test drops. This does not cover jumps
of three.

## 3. Single triples and four-item pools

For r=3 or 4 let T_r(k,g) denote the height with one positive
r-pool. If t=F(k,g) saves and T_r(k,g)=t+1, then

    T_r(k,g+2) <= t+2.

Induct on k. Test two fresh labels outside the pool. A miss
uses the old strategy. On a hit spend a second test to remove
one defective, keeping the other label. We need T_r(k-1,g+2)<=t.
For k=1 binary search inside the pool costs at most two, and
t>=2. For k>=2 write u=F(k-1,g)<=t-2. If u=t-2, section 2
gives tightness there and induction suffices. If u<=t-3 then
F(k-1,g+2)<=t-2 by two more items. Find one defective in the
pool in two tests by halving and solve the ordinary problem.
Thus a one-test ordinary rise over two goods preserves tightness.

A useful exclusion follows for g>=r. If F(k+1,g)=t+3 and
T_r(k,g)=t+1, then F(k+1,g-r)>=t+2. Otherwise an opening of
size r would cost at most t+2 on both branches.

## 4. Improving the exponential rate

Andreas Allemann, [Improved Upper Bounds for Several Variants
of Group Testing](https://publications.rwth-aachen.de/record/59084/files/59084.pdf?version=1#page=49),
Theorem 3.14 and Corollary 3.16, gives for n=k+g>=38k

    2^F(k,g) / binom(n,k) < 2^5.5 sqrt(k) 2^(.187k) = C_k.

We invoke his stated results, without independently certifying
the split and overlap algorithm. Apply [Bounding the total
excess, section 2](EXCESS_BOUND.md) with C_k in place of B_k
on this range. Below it use E<n. Thus every tight list obeys

    E <= max(20,38k,2(k+1)C_k) = O(k^(3/2) 2^(.187k)).

Also each Jensen factor is at least f(3)>=57/40 on this range,
so q<=log2(C_k)/log2(57/40). When k and n/k both tend to
infinity the minimum factor tends to 3/2, giving
limsup q/k <= .187/log2(3/2) < .320.

At fixed k eventually E<=floor(2C_k-2) by the same finite-list
argument. One may take the minimum with the earlier bounds.
This improves the exponential base from 4/e to below 1.139.
Near n=3k this argument still gives only the trivial space bound.
Allemann's Conjecture 3.18 also asks about the optimal asymptotic
loss per defective over the interval of ratios from two to four.
It is a conjecture and is not used here.

Run python -B -m unittest test_affine for small exact checks.
