# Carrying branching networks of triples

Unreviewed research draft with AI assistance.  This extends
[Linked chains](LINKED_CHAINS.md) from skeleton degree two to degree three.
It pays exact branch-creation queries and retains the same `.844` bound on a
remaining fixed hit.  Padded branch-creation queries can still be unpaid, so
this is not a proof of the asymptotic conjecture.

## 1. Network and prices

Contract every maximal path of positive pairs to a skeleton edge or a
pendant.  Skeleton vertices are disjoint positive triples.  The three pair
paths incident with a triple, if present, use its three different positions.
All other pair-path vertices are distinct.  Let

* `h` be the number of triples,
* `m` the total number of positive pair edges, and
* `b` the number of triples of skeleton degree three, counting pendants.

For a connected component with `h >= 2`, use

    H = m + 1.324h + .412b,
    L = .40m + .50h - .070b.                       (1)

For `h = 0` use the old path and cycle prices.  For `h = 1` use T, D and E
from [Third arm](THIRD_ARM.md) and [Double arms](DOUBLE_ARMS.md).  Extend W to
three arms of arbitrary positive lengths and total length m, with

    H(W_m) = m + 1.736,    L(W_m) = .40m - .20.     (2)

This agrees with `(H,L)=(4.736,1)` for the original three-leaf W.  Extending
an arm of W costs at most one at H and `.40` at L.  Formula (1) agrees with
the chain and ring price when `b=0`.

The small subtraction in L is important.  With no subtraction, a pair
joining private positions of two degree-two triples leaves a narrow gap
between its hit and miss intervals.  A subtraction of `.025b` pays the
generic calculation but fails when the last two triples become a cycle.
The displayed `.070b` closes that boundary case.  The much larger
subtraction used for the isolated W state would make
the disappearance of the last branch expensive.  It is neither needed nor
used when `h >= 2`.

## 2. Terminal product bound

Assign each path between two triples to either endpoint, and assign a
pendant to its only endpoint.  The assigned event at a triple consists of
the positive triple and zero through three positive arms.  Put `A_r(x)` for
the probability that an arm of r edges is positive conditional on its root
bit x.  As in Double arms, `F_r(x)=2^r A_r(x)` satisfies

    F_(r+2) = 2p F_(r+1) + 4pq F_r,
    2p + 4pq = 1.                                  (3)

Consequently, for each arm separately, the least normalized mass occurs at
one of its first two lengths.  Exact rational checks at `p=.190983` give

    zero, one or two assigned arms:  mass >= 2^(-m-1.324),
    three assigned arms:             mass >= 2^(-m-1.736).       (4)

The true golden p is larger and these events are increasing.  Only a
degree-three skeleton vertex can receive three assigned arms.  There are at
most b of them.  The assigned events may share endpoint bits, but Harris
positive association for increasing events makes their intersection at
least the product of their probabilities.  Equations (3)--(4) therefore
give mass at least `2^(-H)` for every network in (1).  Equation (4) also
proves the terminal bound for every W_m in (2).

A skeleton loop starts and ends at two positions of the same triple.  Split
one endpoint into an independent copy and assign the resulting arm in the
same way.  Identifying the copy with the original endpoint cannot decrease
the probability: conditional on the other bits this is Harris association
for the two increasing endpoint requirements.  Thus loops need no extra
price.  The labeled tests include both an isolated loop with a pendant and a
loop inside a two-triple branching network.

This charge is deliberately conservative.  For example, two triples each
with two pendants and joined by one edge have normalized deficit
`.302734`, while (1) supplies `.824`.  The same example disproves the
stronger price `H=m+1.324h` without a branching correction.

The price also satisfies the structural bounds used by Smooth paths.  If e
is the number of paths joining two triples, the component has
`3h+m-e` slots.  Since `e <= 3h/2` and `b <= h`,

    slots - (H-L) >= .40m + .194h > 0.

Every item remains in at most two active clauses.  The independent mean,
layer and bounded-increment arguments therefore apply as before.

## 3. Creating branches

Consider a private position of a degree-two triple.

### One private position and one free item

On a hit require their pair.  This adds one pair edge and one degree-three
triple.  The excess at the low and high endpoints is at most

    hit:  -.670,  .412.

On a miss set both queried items good.  The triple becomes the positive pair
on its other two positions, suppressing that skeleton vertex and joining
its two incident paths.  Neighbor degrees do not change.  The excess is

    miss:  .900,  2B-1.324 <= -.712.

The paid intervals overlap: `670/1082 > 900/1612`.

### Two private positions

If the query consists of private positions of two degree-two triples, the
pair hit can create two degree-three vertices.  Its endpoints are

    hit:  -.740,  .824.

The full miss suppresses both triples and has endpoints

    miss:  .800,  2B-1.648 <= -1.036.

Again the intervals overlap, now with the smaller margin
`740/1564 > 800/1836`.  The test checks these inequalities exactly.  If
only zero or one endpoint becomes degree three the hit is cheaper.

These operations extend to components already containing branches.  Adding
one pair changes b by at most two.  Suppressing a degree-two vertex leaves
the skeleton degrees of its neighbors unchanged.  Each action changes only
boundedly many clauses even when its incident paths are long.

When suppression leaves a single degree-three triple, use W_m from (2).
Its H difference is the same as the general calculation because the input
already paid `.412` for that surviving degree-three vertex.  Its L difference
is smaller, so the displayed miss remains valid.  Outputs D and E are also
no more expensive.  If both triples of an `h=2` component are suppressed,
the output is an ordinary path or cycle.  The worst path endpoints are
`.370` low and `-.647` high; these still overlap the two-branch hit.  The
cycle endpoints are `.800` and `-.896`.  The latter is the tight reason for
the `.070b` term: `740/1564 > 800/1696`.  Thus the boundary case `h=2`
needs no separate loss.

## 4. Other local contacts

The old fixed-hit fallback remains within `.844z`.

* Cutting an internal pair-path vertex removes two pair edges and does not
  change b.
* Fixing a triple port defective removes its triple and one incident pair.
  If that triple had degree three, b also falls by one.  The `.070` change
  in L is dominated by the removed edge and triple.
* Fixing a pendant leaf defective removes one pair edge.  If its path has
  length one and the incident triple had degree three, b falls by one.  The
  endpoint excess is then at most `-.024` high and `-.330` low.  Without
  that degree change it is at most `.388` high and `-.400` low.
  The same statement holds in W_m.  Removing its last edge converts it to E;
  the L price is unchanged and the H price falls by `1.412`.
* Fixing a private triple position defective can leave two ordinary paths.
  Their combined high correction is at most `.778`, giving
  `1.3885+.778-1.324 < .844`.

Joining leaves, closing pair paths, and all chain and ring moves keep their
previous payments.  A query with a private degree-two position and suitable
padding can use the new pair hit when the complementary full miss is one of
the exact cases above.  With arbitrary old padding the miss may be too
expensive.  Such a query can still require the fixed-hit fallback, so the
number R of unpaid contacts remains uncontrolled.

## 5. Checks and limit

Run

    python -B -m unittest test_branch_networks test_linked_chains \
        test_double_arms test_third_arm test_smooth_paths \
        test_smooth_inventory test_packets

The new test verifies the arm recurrences and base masses, directly
enumerates representative labeled branching networks, checks the two
overlap margins with rational arithmetic, and preserves the `.844` fallback
ceilings.  Passing these tests certifies the displayed local calculations.
It does not bound R and does not establish `T >= n-o(n)`.
