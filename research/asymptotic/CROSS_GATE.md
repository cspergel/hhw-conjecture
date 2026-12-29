# Paying a later contact with a second untouched triple

Unreviewed AI-assisted research draft. This is an alternative
opening to [Pivot gate](PIVOT_GATE.md). It does not need to know
which other triple will be touched or when. A charge remains
if the opening hits and the expected contact does not occur.

## Rule

At an ordinary pending positive triple T=(x,b,c), test exactly
x plus any assigned pool R. On a miss contract b,c and close.
On a hit keep T pending. Allow arbitrary intervening paid work
that leaves this entry intact, as in Pivot gate. At a proposed
query touching **any member** of T and **any member** of a
different ordinary pending positive triple U, close both by
a private hit. All extra positions in that query are allowed.
The other triple must still have the ordinary A_0 inventory.

In the comparison of [Pending](PENDING.md) add at least .002
credit at each such opening and .005 at each such closure.
If releasing an open T instead, charge at most .2201 times
the current probability that R hit on the assigned data.
All terms are in expectation. No extra release is charged
for an entry still pending at cutoff. Decide at opening which
rule to use. Do not claim other credits for the same tests.

## Different conditional targets

Use p,q,mu and ordinary triple debt W from Pending, and h for
binary entropy. Put

    s=.68, z=.16, u=.54, m=(mu-s(1+z))/(1-s).

Predict the first miss with probability u. Given the old
hidden list Y the rules are as follows.

* R hits. Take the hit, keeping T with mean mu and debt
  W+.125. No member is forced by this test.
* R misses. Choose a miss with probability s. On a miss,
  x and R are good and b,c form an isolated positive pair.
  Project, reserve a defective and append a spare drawn as
  a z-bit. On a hit, x is forced given Y. Keep T with
  target m and debt 1.56.

Only the actual answer becomes public. On a hit keep the
positive clause x+R, not a public determination of x.
The mean equation holds separately for every Y.
In particular 1.48<m<1.49.

Subtracting the original debt, the lower bounds for the two
rows are respectively

    1+log2(1-u)+.125,
    1+h(s)+s(1+h(z)+log2 u)+(1-s)(1.56+log2(1-u))-W.

Both exceed .002. Here the conditional entropy h(s) offsets
part of the public answer entropy, which is bounded by cross
entropy with prediction u. The extra unit on a miss is from
the projection, not an orientation entropy. On a hit the
remaining debt is a potential and can exceed the entropy of
the bare component.

## Closure

Select one tested position from each triple publicly. Draw both
triples jointly, requiring positivity of each and a hit of the
selected pair. If R missed on Y require x defective as well.
The pair hit is imposed as a public restriction certifying the
actual answer. The restriction only uses the six slots being
assigned. Thus ignored padding creates no crossing clause.

Use uniform labeled words at each total weight. In the table
the last three probabilities are for weights 4,5,6.

| R | Total mean L | mass 4 | mass 5 | mass 6 |
|---|---:|---:|---:|---:|
| hit | 2 mu | .07741 | .00734 | .00027 |
| miss | m+mu | .12682 | .01313 | .00049 |

Take mass 3 equal to L-2 minus the sum of (w-2) times each
listed mass, and mass 2 equal to the remainder. With N_w
allowed words at weight w and masses v_w the gain is

    1 + sum_w v_w log2(N_w/v_w) - W - debt(T).

This exceeds .069 in the first row and .005 in the second,
including when x itself is selected. The answer is constant.
No hidden row or weight is announced. The total mean per Y
is what the stopped count argument needs. Neither triple
remains in the inventory after this move.

## Other continuations

On early release with R hitting, use the ordinary discharge
from Pivot gate, losing at most .0951+.125. When R misses,
append x defective and two independent bits of parameter
(m-1)/2. Their entropy exceeds 1.56 by more than .035.
This last surplus may be kept. Assign without announcing
the case. A gate can always be released before applying an
incompatible move. The shifted target does not permit using
the ordinary switched rule unchanged.

At most one member is forced given Y, so the feasible weight
interval is [1,3] in either case. The targets have fixed interior
margins. The force indicator is unchanged on the actual Y
by intervening observations, even though its public probability
may change. Conditional debts telescope by the tower property.
The steps touch at most six unassigned positions, and the
same cutoff and bounded increment proof as in Pivot gate
applies. There is no requirement to keep a particular U in
reserve or to predict an intervening transcript.

Run python -B -m unittest test_cross_gate.Gate test_pivot_gate.
The checks enumerate the six-bit restrictions and use directed
logarithms. They do not establish how often the closure occurs.
This is not a rule for two already opened triples.
