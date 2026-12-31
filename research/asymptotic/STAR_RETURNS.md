# Ordered returns with the witness inside the triple

Unreviewed AI-assisted research draft. This replaces the
1.19 S conclusion of [Return witnesses](RETURN_WITNESS.md)
for the purpose of counting actual returns. It uses the simpler
[Cross clocks](CROSS_CLOCKS.md) path, which need not be the path
in the link-forest construction. The asymptotic question is open.

## Guarantee

Suppose a tree on 3d items with d defectives has height at most
3d-S. For all sufficiently large S, one path admits M >= 2.57 S
pairs of distinct test indices, all 2M indices different.
In each pair the earlier hit contains a selected triple, the
later hit meets that triple in just one item and has an outside
item, and no intervening miss touches the triple. The unique
item of intersection is defective. In chronological order of
returns, each such witness is absent from all later returns.

There is a split into m prefix returns and J later returns.
Among the J, each earlier assigned return even avoids the whole
triple of each later assignment. Thus the J by J incidence
matrix on these witnesses is the identity. For all M it is
upper triangular, and a principal identity submatrix has order
at least ceil(M/2). Indeed a prefix return contains at most
two defectives, since it is a pair padded only by goods. Join
its index to the index of any later witness present in the
return. Each vertex has at most one forward neighbor, so
there is no undirected cycle (consider its earliest vertex).
Take the larger color class. No disjointness of all opening
triples is claimed.

## Counting only assignments that avoid future marks

Use [Slot mass](SLOT_MASS.md) section 1 with b marked triples,
including the strengthened ordered witness requirement in
Return witnesses. Additionally, no assigned hit may touch
any later assigned triple. There is a path with

    L + .4552 J >= 1.9 b + log2 Z - 1.

For each allowed exterior word of weight w contribute U(b,r)
to Z with r equal to total defectives minus b minus w. Use the
same support 0<=r<=b, zeros off support, U(0,0)=1. Write
A,H,C for U(b-1,r-i) at i=0,1,2 respectively. Take U to be
the minimum of

    A+H,
    2^(-.4448) (A+2H+C),
    2^(-2.8) sum_i c_i U(b-2,r-i),    c=(5,14,14,6,1),

omitting the last option if b<2.

The proof follows the induction there. Exterior splits and
the no-mark base case are unchanged. For a pure singleton
or a query taking at least two members of one mark, spend
two units including pair projection with mass at least A+H
per word, enough for 1.9. The one-good exception there still
works. Projection preserves the new condition since inserted
hits remain unassigned, surviving marks keep their labels
and the no-touch exchange retains the assigned prefix.

In the remaining mixed case, if just one mark is touched,
assign that hit. Fix its queried member defective, skip all
later hits containing it and release both partners. This
earns 1+.4552+.4448=1.9 including mass growth. The query
avoids every other surviving mark. If at least two marks are
touched, choose two and require their queried pair positive.
Retire both to the exterior, retaining both triple constraints
and the pair constraint there. Do not assign this hit. Every
other touched mark sees an outside hit. Among these six bits
the counts by excess weight over two are exactly c, obtained
by counting words meeting both triples and the queried pair.
This yields 1+2.8=3.8 for two marks. The induction covers all
possibilities, allowing arbitrary positive exterior constraints.

## Entropy for a two-mark move

At P=.38 and r nearest Pb,

    log2 U(b,r) >= b H(P) - O(log(b+2)),

where H here denotes binary entropy. Follow the minimizing
action as in Slot mass section 2. At density x=s/n close to P,
the one-mark rewards are H(x) and 2H(x/2)-.4448. For the last
option distribute probability among i=0,...,4 as

    (.422,.418,.139,.020,.001)

at P, moving 2(x-P) from position zero to position one near P.
Choose uniformly among the c_i words at i. This law has mean
2x. At P its entropy exceeds 2H(P)+2.8. Also
2H(P/2)>.4448+H(P). Both inequalities are strict.

For large n near P these laws stay on support. Elsewhere use
a single Bernoulli bit of mean x (pad if needed), or for the
two-mark action sample the number of ones in two slots without
replacement from n containing s ones, then choose a word at
that count. Stop at n<=2, paying bounded loss. Jensen gives
the expected sum of entropies less the respective discounts
as a lower bound up to that loss. To track density at every
integer n, hold it unchanged for the first of two steps in a
double move and reveal the draw on the second. Split the
conditional reward equally over those steps. This is a
martingale with increments O(1/n), frozen after stopping.
The mean is P+O(1/b) and the second moment about P is O(1/n)
by summing squared increments. Each per-step reward is at least

    H(P)+H'(P)(x-P)-C0 (x-P)^2

for a fixed C0, by smoothness and the strict gaps locally,
and boundedness away from P. A bounded number of small final
sizes can be absorbed separately. Summing gives the estimate.

## Prefix and cut

Use precisely the priority rules of Cross clocks section 2,
including the short-test cycles. Keep upper budget

    2.389 K + .3055 G - t - S + .389 m + O(1).

The two prices add to three for one defective and two goods.
Each full clock cycle therefore balances. Each uncharged
deletion removes one defective and at most two goods for
three units of tests plus rows. New triples cost one test.
A recorded crossing spends one test and deletes one row while
fixing one private member defective, incurring .389. Assign
that return immediately to the deleted triple. No other
opening is used for it. A miss touching a retained triple
erases it, projections do not rename surviving triples, and
skipped hits on fixed defectives are never assigned. This
gives the claimed ordering on lifting, including across the
cut. In particular there is no need to recover a matching
from historical links.

Stop at the first completed move with

    m >= 2.57 S,    G >= 4.12 K,    or    t >= c(R) K,

where R=G/K and c is affine through (2,.53),(4.12,.025).
All overshoots are bounded in counts. As before G>=2K-4.
Before stopping S-.389m>.00027 S and t<=.53K+O(1), so
nonnegative budget forces K to grow at least linearly with S.
These bounds persist across each bounded move, justifying
feasibility inductively by one defective per row and arbitrary
filling. At the first stop type complete any feasible path.

At either other stop let B=b/t be the isolated fraction (zero
if empty), c=t/K, W=S-.389m. Apply the new score to the b
isolates. For the exterior use [Layer transfer](LAYER_TRANSFER.md)
on the other rows. Only ordinary stars are needed, since there
are no links. At r nearest Pb the exterior counts per K are

    D=1-cB(1+P),    E=R-cB(2-P)

up to bounded rounding in counts. Beyond one per exterior
row at least (1-.53*1.38)K-O(1) defectives remain. The mode
interval lies inside [.01,.4] for large K by Layer transfer.

On a subinterval [l,h] let q=1-l, f=1-q^2, g=1-q^3 and
L=min over i=1,2,3 of 1+log2(g^i-q^3 f^i)/(1+i).
The rational certificate checks

    -D log2 h - E log2 q + c[(1-B)L+B(3+H(P))]
      > 2.389+.3055 R + c[.1665 B + .0002(1-B)].

Use the actual increasing product success probability at l
before applying the star bound. Check both B endpoints at
the two row endpoints, then use separate affinity. At the
upper G stop also interpolate at R=4.12 to c=0, using the
strict empty-family margin 5.12 H(1/5.12)>2.389+.3055*4.12
pointwise via the entropy minimum. Thus a uniform positive
margin times K absorbs rounding and logarithmic losses even
when t is small. The comparison displays 3 instead of 2.9
for the isolated rows, so subtract .1 b when applying it.
The 2.9 consists of 1.9 from the score and one row credit.

    .4552 J >= W + .0663 b + .0002 t,
    W <= .3889 J.

Here J<=b. Consequently S<=.389m+.3889J, proving the claim
since .389 times 2.57 is .99973.

Run python -B -m unittest test_star_returns. Checks cover 585
rational intervals, the two-mark law and small splitting trees
through six items without exterior constraints. The general
induction and lifting are hand arguments.
