# A worst-case lower bound from adaptive pair resolutions

Unreviewed AI-assisted research draft. The asymptotic cutoff remains open.
For exact-count noiseless adaptive OR testing, put

    p=.2794, q=1-p, y=.6017, a=1+y/2, R=1/2+ap=.86345749.

For d=pn+O(1) we claim M(d,n) >= Rn-O(1).
All constants may depend on the bounded rounding allowance.
This changes the experiment in [Layer average](LAYER_AVERAGE.md).
A positive pair has no preselected defective endpoint. The first
singleton inspecting it gets a favorable hit probability y regardless
of the orientation chosen by the tree. We need only produce legal
paths, so there is no claim here for average cost on uniform inputs.

## Simulation

Take a correct deterministic tree of height at most n (larger heights
already suffice). The public record for the analysis refines what the
tree sees. Remove publicly fixed goods, answer publicly forced tests
for free and retain all original queries in the tree's history.
Here forced means by the following constraints alone, ignoring weight.
There are f free items, b positive pairs and t positive triples, all
disjoint, initially just n free items. These active objects have no
sampled bits. All other labels have permanent bits Y, possibly private.
The constraints on Y are fixed bits and positive clauses. Each active
completion respecting positivity together with the actual Y must
reproduce all reported answers, before imposing weight.

Split large queries into batches, taking six while at least twelve
remain. Stop on the first hit. Charge one per batch less one on a
nonfinal miss, even if interrupted there. The net charge never exceeds
the number of original tests begun. Within one query earlier misses
fix only their own labels good, though they may force a later hit.
A forced batch can simply end the query at zero charge. In particular
no processed batch includes a whole pending object. The tree sees only
the completed OR. Check for stopping after each active change.

Use a public parameter u close to p specified below. Maintain a public
predictor Dhat for the number D of defectives in Y, both initially zero.
Count newly fixed bits exactly in Dhat except where specified. Never
count a label twice.

* Two free labels alone become a pending positive pair with probability
  2u/(1+yu), else both are fixed good. A singleton in a pending pair
  hits with probability y, fixing it defective and freeing its mate.
  A miss fixes it good and its mate defective.
* A free singleton is fixed defective with probability u, good otherwise.
* Three free labels alone become a pending positive triple with probability
  1-(1-u)^3, else all are fixed good. A singleton in a pending triple
  hits with probability mu(u)/3 where mu(u)=3/(3-3u+u^2).
  A hit fixes it defective and frees its mates. A miss fixes it good
  and transfers both mates to Y as independent Bernoulli(u) bits
  conditioned jointly on positivity. Add their mean 2/(2-u) to Dhat.
* Ordinary batches are all other cases. Transfer each touched active
  object in full to Y independently before reporting the OR using Y.
  Draw a free bit with probability u of defect, a pair with double
  defect probability yu and the remaining mass split equally between
  mixed orientations, and a triple by product Bernoulli(u) conditioned
  on positivity. Add the unconditional transfer means to Dhat even
  if the OR reveals some bits. An exterior-only query reuses Y.

These rules preserve the answer invariant by inspection. Let J count
active changes other than the two pair rules, counting a batch once.

## Ending with exactly d defectives

Put W=2f+3b+5t. Each active change reduces W by 1 to 55.
At the initial checkpoint and after each change solve

    Dhat + f u + b(1+yu) + t mu(u) = d.

Stop if W<=K, |u-p|>=delta or |D-Dhat|>=.01 W. Take delta sufficiently
small and then K sufficiently large. Small initial sizes can be
absorbed into constants. The root starts at p+O(1/n). In the doubled
neighborhood the derivative is comparable to W. At the old root the
new equation has bounded residual L of conditional mean zero even
given the private history. Indeed the active means in the equation
are conserved in expectation by each rule, including the triple split
by conditioning on its first bit. Thus a new root exists in that
neighborhood even on the last move. Writing W' for the new clock, the new absolute discrepancy
is at most .01(W'+55)+33 < .02 W' for K>=3500. Throughout, including at exit, d-D is strictly inside
[b+t,f+2b+3t] with linear margins, since each object's mean has
distance greater than .02 times its clock weight from either endpoint
near p. All intermediate integer totals occur. There are multiple
completions (permute any partially defective pair or triple, or vary
which free bits are defective when only free bits remain). If all
pending objects are full one can move a defect to an available free
good or use a partial object instead. Thus the tree cannot terminate
prematurely. Exterior-only steps do not affect feasibility.

Writing Z=D-Dhat, the stopped process Z is a martingale, since transfers
use fresh draws. Its expected terminal square is O(E J) by orthogonality,
as only the indicated nonpair changes can add noise. Hence the expected
exit W contributed by discrepancy stops is O(sqrt(E J)).

For the root, a Taylor expansion gives the increment

    -L / (old derivative) + O(W^(-2))

using the pre-change W, since the derivative changes by O(1) at fixed u
and the second derivative is O(W). Up to changes starting with W>=s
the accumulated error is O(1/s) and the sum of squared increment bounds
for the martingale part is O(1/s), since visited levels are distinct.
More explicitly, index by descending integer levels with zero increments
on skipped levels, exposing each change only when its level is reached.
Given private bits, intermediate exterior answers are deterministic.
Maximal Azuma therefore bounds the probability of a density exit at
W>=s by O(exp(-Omega(s))) for large s. In particular for terminal W*
we have

    E W* = O(1+sqrt(E J)).

## Reference probabilities

First ignore private stopping. For a public history let Q be the
conditional distribution of Y in this reference simulation. It is
the product of the transfer laws frozen at introduction, restricted
by the reported clauses and fixed bits. This follows inductively
since feedback uses Dhat and all new draws use public parameters.
Each unfixed exterior bit given the others has defect probability at
least p-delta. Positive constraints can only force a hit, and for a
transferred pair the smaller conditional probability is 2yu/(1+yu)>=u
near p. Thus s exterior bits miss together with probability at most
(q+delta)^s by successive conditioning.

To quantify selection by stopping, also let the reference draw an
independent target level with the actual law of W*, stopping at its
first checkpoint there or on public exit. Record only stop or continue, never the
private reason. The reference never checks private feasibility.
Terminate on publicly invalid histories and cap at the original
height in queries. Every realized full stopped path at level w has
reference probability at least Pr(W*=w) times its true probability,
by choosing that target and making identical draws. Target information
does not change Q given public history since checkpoint levels are
public and visited once. Thus by projection and the chain rule for
relative entropy in bits,

    E sum_i K_i + E KL(law(Y | stopped public record) || Q_final)
        <= H(W*) <= log2(e(1+E W*)).

Here K_i compares actual and reference binary answer laws conditional
on the continuing public prefix for ordinary batches. The sum omits
other nonnegative terms including stop decisions. The last bound uses
comparison with a geometric distribution of the same mean.

## Paying for the queries

Use bits, binary entropy h, c=.033 and E0=.02336. At parameter p put

    P=1+yR=a(1+yp)
    T=H3-c(3-mu(p))+E0
    F=R-h(p)+cq
    B=P-h(yp)-(1-c)(1-yp),

where H3 is the joint entropy of a product triple conditioned positive.
Let G count actual goods in Y still uncovered by reported misses. Use

    V=a(d-D)+f/2+t(T-a mu(p))-log2 Q(Y)-cG.

Initially V=Rn+O(1). Consider charge plus change in V. Both pair
rules have zero conditional mean cost in this accounting for every u.
Opening gives zero pathwise. Resolution gives 1.5-a on hit and 1-a
on miss. For the other rules first compute at p. Conservation of
means lets us equivalently price active objects at R,P,T in expected
changes. Free singleton slack is 1-R. Triple opening and singleton
resolution give respectively

    1-h(q^3)+3c q^3-3F+(1-q^3)E0
    1-h(v)+cv-E0+2(1-v)F,   v=1-mu(p)/3.

Indeed opening replaces a product triple by a positive one on hit.
On resolution the conditional triple entropy splits into h(v) and
the weighted entropies of two free bits on hit or a positive pair
on miss. Only the missed singleton earns a good-bit refund.

For ordinary batches of width w touching k free labels, l pairs and
j triples, write v for reference miss probability. Transfers add
their sampled surprisal, then conditioning adds the log reference
probability of the answer. A miss covers w previously uncovered goods.
Thus with reference answer probabilities the expected slack is at least

    1-h(v)+(cw-[w>=6])v-kF-lB-jE0.

The bracket overcharges possible continuations. At p,

    v <= q^(w-l-j) ((1-yp)/2)^l (1-mu(p)/3)^j.

A second contact in a triple costs a further factor at most q.
For w=1 only an exterior singleton is ordinary. For w=2,3 with no
pending contact take k<=w-1. Otherwise k<=w-l-j. The accompanying
rational test checks strictly positive margins for all widths through
11. It uses the global quadratic entropy deficit bound for widths
one and two without pending contacts. Else the displayed upper bound
is below .4 and the expression decreases up to that bound. Since
F>0 only maximal k is needed. All margins persist for sufficiently
small delta by continuity, replacing exterior factors q by q+delta
and evaluating transfer expectations at current u with fixed V.
In particular no continuity of the entire exterior posterior is needed.

Under actual public conditioning transfers still have the specified
fresh laws. Replacing v by the actual miss probability in the answer
terms costs at most K_i+C sqrt(K_i). Indeed expected log reference
probability is minus actual entropy minus K_i. Both entropy and the
linear refund are Lipschitz in square-root coordinates on the binary
simplex (differentiate -x^2 log2 x^2), and squared Hellinger distance
is bounded by a constant times divergence. Absorb the square-root
term using half the uniform positive margin and a constant times K_i.
Summation therefore gives expected charge plus expected potential
change at least eta E J-O(H(W*)) for some eta>0.

At exit the remaining original tree must separate all possible Y
given the public record. Each has an exact-weight completion, and
distinct permanent assignments cannot share a leaf. Include the
original test if interrupted on a nonfinal miss. The charged prefix plus
this remaining depth is at most the height (allowing one extra
test also suffices). Hence expected remaining depth pays the terminal
conditional entropy of Y. This cancels the reference surprisal up to
the terminal divergence above. The other terminal terms are bounded
above by O(W*). Consequently height is at least

    Rn+eta E J-O(1+sqrt(E J)+log(1+E J))
       >= Rn+(eta/2) E J-O(1).

## Propagation

For g>=1 goods and d>=ceil(1397g/3603), downward transfer from
[the source note](HHW_SOURCE_NOTE.md) gives

    M(d,d+g) >= min(d+g-1, 2d + ((R-2p)/q)g - O(1)).

Indeed if there is a saving, decrement d at fixed g until the
ceiling, losing at least two tests per step and preserving a saving.
The ceiling case has bounded rounding error. The coefficient is
about .42278, versus 181/431 from applying the same transfer to
the .276 endpoint of Layer average. At d=n/3 the new expression
gives only about .94852n before the additive constant. This alone does not reach individual optimality near
one third.

## Why tuning these constants cannot finish the proof

Consider two disjoint fresh pairs, both positive, then a batch taking
one endpoint of each. Freezing u=p for the local comparison, there is no exterior
uncertainty beforehand. The miss probability is exactly v=(1-yp)^2/4.
Even without the width relaxation, the expected slack of this batch is

    1-h(v)-2(yR+yp-h(yp))-2c(1-yp-v).

As p approaches 1/3 and R approaches 1, the relation R=1/2+(1+y/2)p
forces y to approach 1. The constant part tends to -1/3 by
h(1/9)=2 log2(3)-8/3 and h(1/3)=log2(3)-2/3.
The coefficient of c tends to -10/9. Thus no choice of c>=0,
even varying with p, makes this local calculation work up to the
target. The pair openings themselves supply no surplus.

Even joint transfers preserving the total mean cannot fix this
particular entropy comparison. At the limit each pair costs P=2,
so one test plus the conditional entropy of the four bits given
the answer must pay four. The good-bit penalty can only reduce the
payment. Of nine legal assignments, one misses and eight hit.
Three bits of conditional entropy require a uniform law on the
eight hits with zero miss probability. Its mean count is
(9*8/3-2)/8=11/4, exceeding the required 8/3. Compactness and
continuity give a strict gap nearby. This obstruction concerns immediate
transfer of both pairs to the exterior.

## Bypassing the crossing

There is a simpler alternative to such transfers. Compare
[Small components](SMOOTH_INVENTORY.md) for the first-touch rule.
For ANY processed batch touching a pending pair, choose one such
pair and a queried member deterministically. Report hit and fix that
member defective. Independently release the mate as free with
probability y and otherwise publicly fix it good. Leave every other
object untouched. Include this coin in the public record for analysis
only, and exclude the publicly fixed good from G permanently.

The expected mean after the move is 1+yu. The predictor counts one
defect, the discrepancy is unchanged, and the clock falls by one
or three. Charge plus expected change in V is exactly 1-a+y/2=0.
The coin is a fresh public draw in both experiments. This preserves
all earlier constraints, including on queries also touching Y,
since the fixed defective certifies the hit. A publicly fixed good
is removed from all future batches. Consequently the proof works
also with this rule replacing all pair contacts, excluding them from
J and dropping all ordinary inequalities with l>0. In this version
no transferred pair law or B is needed.

There is still a separate obstruction. At p=1/3 and R=1 the
ordinary test on four fresh labels has slack

    1-h(16/81)-4(1-h(1/3)) + c(64/81-8/3).

The constant part is below -.04 and the coefficient is negative.
This is the exact local comparison, since all four bits are fresh.
So even after resolving crossings we need another change to reach
the cutoff.

Run python -B -m unittest test_pair_tilt. The finite checks do not
verify the stopping argument or the general theorem.
