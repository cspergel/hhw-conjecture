# Three reserve levels for mixed returns

Unreviewed AI-assisted research draft. The asymptotic problem remains
open. This is a deterministic alternative to [Pair tilt](PAIR_TILT.md)
at the one-third boundary. It needs neither entropy nor a probability
estimate. Compare the initial reduction in [No opening](NO_OPENING.md)
and the different, larger multipliers of S at n=3d for sufficiently large S in
[Narrow returns](NARROW_RETURNS.md). The new restriction concerns
which queries count along one disjoint-group policy.

## Result

Let d<n<=3d and suppose a correct adaptive noiseless OR tree for exactly
d defectives has height H<=n-2. Write S=n-H and D=3d-n. On a single
legal input the policy below selects at least

    S + ceil(D/2) - 3

different returns, each with its own earlier opening. Both tests hit.
All these test indices are distinct. An opening takes at least three
then-free items, of which three become a pending positive triple. The
return takes one member of that triple, fixes it defective and removes
the triple. The witness defectives are distinct and absent from all
later selected openings and returns. In particular the return matrix
on its witness columns in return order is upper triangular with unit
diagonal. No miss touches a selected triple between opening and return. Other
hits may touch it. Triples are disjoint while pending, but labels
released later may be reused.

More precisely, delete the goods already fixed by the policy, including
any fixed without a negative test. At each selected return there is no
pending pair contact. Each touched triple contributes exactly one
label. For a touched triple count a and free label count f, the only
charged cases are

| Reserve R | a=1 | a>=2 |
|---|---|---|
| 0 | f=2,3 | f=0,1,2,3 |
| 1 | f=1,2 | f=0,1,2 |
| 3 | f=1 | f=0,1 |

At R=0 the f=3 entries require exactly three free labels in the
entire state. There is no charge at R=2 or R>=4. These are sufficient exceptions
for this policy, with no claim of necessity for other moves. Even a
query with arbitrarily many labels can qualify through a large a.
All other queries pay for themselves in the accounting below.

Thus sublinear counts of these cases on the specified paths would
exclude savings at any fixed density strictly above a third. That
count estimate is missing. For trees entirely avoiding the cases the
result already excludes any saving when D>=3.

## State and feasibility

Keep permanently fixed bits and v active labels with k remaining
defectives. Active labels are free or in disjoint positive pairs
and triples with counts b and h respectively. Initially all are free.
Keep

    R = 3k-v-2b-h >= 0,      g = v-k >= 1.

Every assignment satisfying the restrictions and remaining weight
lifts to the actual path. Indeed our moves either fix a witness for
a hit, impose a positive subgroup in the tested labels, or make the
whole query good. Discarded positive groups are always certified by
a fixed defective or a smaller retained positive group. If a query
contains a fixed defective, simply answer hit without changing the
state. Ignore fixed goods. Empty queries now miss. Count all original
tests in t, even if forced. Break choices by the original label order.

With v>0 we have 3k>=4(b+h), so the minimum weight b+h is feasible
and every larger weight through v is feasible. There are multiple
completions when g>=1. A partially defective group permits permutation.
With only full groups one can move a defect to a free good, or if no
groups are present use 0<k<v. Thus the tree cannot already have ended.
At g=1 all v possible good locations are feasible and a test can
separate at most one from the others, so v-1 additional tests are
necessary.

## Initial reserve

Until R<=1, stop at g=1 or use the following rules in order. Handle
fixed bits as above. A pair contact fixes one queried endpoint
defective and releases its mate free. This leaves R unchanged. A
free singleton misses, increasing R by one. Otherwise impose a
positive pair on two queried items, reducing R by two. Each pair
creation raises t+v by one and the other steps do not decrease it.
A stop at one good would force H>=n-1, impossible here. Hence this
phase ends with at least floor(D/2) pair creations, and

    t+v >= n + floor(D/2).

## Rounded potential

Now use

    C(R)=min(2,ceil(R/2)),       V=t+v+C(R).

At entry V>=n+ceil(D/2). Indeed if i singleton misses and j pair
creations occurred, then R=D+i-2j is zero or one. Hence
j+C(R)=ceil((D+i)/2).

Stop at g=1 or just before a paid miss would exhaust the goods.
Apply the following rules in order. Forced answers by fixed bits and pair contacts work as before.

* If two or more members of any triple are tested, retain two queried
  members as a positive pair, fixing the remaining member good.
  This costs one label, preserves R and forces a hit.
* Otherwise each touched triple contributes one item. If R>=2 and
  f>=2, impose a pair on two free queried labels. If R=1 and f>=3,
  impose a positive triple on three free queried labels. These hit
  moves reduce R by two and one respectively, losing at most one
  unit of C.
* If R=0, f>=3 and at least four free labels exist, impose a positive triple on three queried free
  labels and fix a fourth free label good, possibly outside the query. This leaves R
  unchanged and costs one label. The fourth label is a restriction
  imposed by the adversary. The tree is told just the hit.
* If a>=1 and R belongs to {2,4,5,6,...}, fix a queried
  triple member defective and release its two mates free. This reduces
  R by one and leaves C unchanged.

For the remaining cases consider a full miss. Fix all a+f queried
labels good and turn each touched triple into a positive pair.
The reserve rises by f, giving potential change

    1-a-f+C(R+f)-C(R).

Take this move if the expression is nonnegative. For R>=4 only a
free singleton can remain here. Otherwise substituting R=0,1,2,3
gives the table above with its f=3 proviso for negative changes. For example at
R=0 the change is 1-a-floor(f/2) for f<=3. A paid miss fixes at
most three goods. If this would use at least g goods, stop instead.
All other moves before stopping use at most one good.

In each table case select a touched triple. Fix its queried member
defective and release the two mates free, except at R=0 where one
mate is instead fixed good. At R=0 the reserve stays zero. At R=1,3
it falls by one and C falls by one. In every case V loses exactly
one unit. These are the selected returns. Only the two fresh triple
rules create triples. Each selected opening is distinct from the
returns since the latter never create a triple. A miss touching a
triple would permanently end that occurrence. A query containing a
previous witness is handled before the selection rules, proving the
ordering claims.

All moves preserve the state inequalities. The finite tree forces a
stop. With J selected returns we have V>=n+ceil(D/2)-J. At one good
V<=H+3 by the remaining search cost. The only other stop is
before a paid miss using at least g>=2 goods. The formula above
requires either R=0 with (a,f) among (0,2),(0,3),(1,1), or R=1
with (a,f)=(0,2). Write F=v-2b-3h. Since

    3g+R = 2F+2b+5h,

for R=1 the left side is seven and F>=2 forces an impossible
odd remainder below five. For R=0 and g=2 the right side is six,
so F>=1 implies h=0 and F+b=3, with F>=2. For R=0 and g=3,
F>=3 leaves an impossible odd remainder below five. Thus v is
three or four with respectively three or five feasible words.
Binary counting requires at least v-1 further tests. Choose a
completion on a deepest feasible continuation at either stop.
This proves the result.

Run python -B -m unittest test_three_levels. The tests check the
arithmetic of the rules and small concrete restrictions. They do
not prove a sublinear bound on J.
