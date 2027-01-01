# Negative tests that force several defectives

Unreviewed AI-assisted research draft. We extend
[Posterior pairs](POSTERIOR_PAIRS.md) to overlapping positive
pools of arbitrary sizes. The asymptotic conjecture remains open.

## 1. Result and tradeoff

Use the same prefix, contracted continuation and exact-layer
law as [Early prices](EARLY_PRICES.md). Keep the original
triples as initial positive tests. Track the live positive
clauses as in section 2. For a miss let r be the number of
distinct labels newly forced defective by shortening clauses
to singletons. Count only direct implications of the clauses,
without inference from the fixed total.

For each width w from two through five let A_w count misses
with r=0. Let B_w count misses with r=1 and the indicated
number l of additional live clauses met by the forced label,
beyond the one clause forcing it. Count only tests that are
not first contacts with a cut triple, as in Early prices.

| w | coefficient of A_w | coefficient of B_w | l allowed in B_w |
|---|---|---|---|
| 2 | .84 | .20 | 1,2 |
| 3 | 1.42 | .65 | 1,2,3,4 |
| 4 | 1.61 | .76 | 1,2,3,4,5 |
| 5 | 1.23 | .25 | 2,3 |

Let D be the weighted sum in the table. Let N count
non-first-contact misses of widths two through five with
r>=2, and m_w all misses of width w. With probability at
least 1-1/G,

    S + max(M+.056t, .00032 G) + .08 N
      + sum_{w>=6} (.005 + (w-6)) m_w
      <= D + O(sqrt(G ln G)).                                (1)

Thus even after removing every miss that directly forces
two or more distinct defectives, a linear number of misses
in the table remains necessary. The tradeoff is that width
five reappears. The bound in Early prices still holds on
the same law, so both can be imposed with failure probability
at most 2/G. Their two lists of required misses need not
have a large intersection.

## 2. Clause accounting

Keep a distinct index for each initial triple and each positive
test not already met by a fixed defective. Delete labels in
misses, and whenever a clause becomes a singleton fix its
remaining label defective. Process simultaneous singletons
together. Remove all clauses containing any newly fixed label.
Keep distinct indices even for identical clauses. A positive
singleton test fixes its label immediately by this same rule.
Skip empty tests and tests meeting fixed defectives, or count
their depth without using them. Prune at identification.

At a miss let Y be the set of r newly fixed labels. If r>0,
let r+l be the number of indices removed. Each y in Y has
its own forcing clause. Count a shared index just once.
The removed hits contribute at least l excess hits, since
all their sole witnesses belong to Y. This remains true for
indices whose original pools included earlier missed labels.
The sets of charged indices at different misses are disjoint.
Put l=0 for r=0.

Write H for remaining height, L for actual continuation
length, u for uncovered goods at its leaf and m for misses.
Use the prefix bound H<=K+G-t-S-Y0 of Early prices, renaming
its height surplus Y0. Then

    S+Y0 <= sum_misses (w-1-l) + u + 1.                      (2)

Indeed, count the t initial hits along with continuation
hits. If b defectives have no sole hit then t+L-m >=
K-b+sum l. For b>0 every good must have been missed, by
exchange. The final miss ends identification. Swap any one
unprotected defective for one fixed newly covered good of
that last miss. All initial clauses and earlier answers
persist. On the hit sibling these b possibilities require
at least b-1 further tests since any nonconstant OR test
can separate only one omitted label. Hence H>=L+b-1, also
valid for b=0. Now use sum w=G-u. This is the
[Last swap](LAST_SWAP.md) argument within the continuation.

## 3. A network bound before answering

Use the conditional product law of Early prices with free
bit probabilities p for defective and q for good, R=1/q.
At a node, earlier misses and singleton implications fix
bits. The rest are product bits conditioned on the live
clauses, since satisfied clauses impose no restriction.
For a proposed pool U of reduced width w consider the
hypothetical miss. If it is impossible there is nothing
to bound. Otherwise define Y as above. For each y in Y
let 1+a_y be the number of clauses meeting Y in exactly
y, including at least one forcing clause. Then

    sum a_y <= l,
    Pr(miss | history) <= q^w / (1 + q sum_y p^a_y).          (3)

Here is a more general form explaining why overlap is safe.
Under the unconditioned remaining product measure, let E
require the clauses disjoint from Y with U set to zero.
This event depends only on positions outside U and Y.
The numerator for a miss and satisfaction is exactly

    q^w p^r Pr(E).

In the denominator, for each subset J of Y fix the labels
of J good and the rest of Y defective. Retain E, letting
U vary freely. This already implies all clauses disjoint
from Y. For clauses whose nonempty intersection with Y
lies in J, require a hit outside Y. Call this event F_J.
It is increasing. Its product probability conditional on
E is at least its unconditional probability by positive
association. For completeness, two increasing indicators
have nonnegative covariance by induction on independent
bits. Condition on one bit, apply induction to the two
slices, and use that both conditional means increase.

Summing the disjoint patterns on Y gives a denominator
at least p^r Pr(E) times

    sum_{J subset Y} (q/p)^|J| Pr(F_J).                     (4)

An impossible outside requirement has probability zero.
The empty term is one. For J={y}, hit each of 1+a_y
nonempty outside requirements by selecting one label per
requirement. This costs at most 1+a_y distinct defectives.
Thus Pr(F_J)>=p^(1+a_y), proving (3). Neither disjoint
query supports nor independent clauses are required.

For instance, with just the pairs xy and yz, testing x,z
forces y alone on a miss. Its exact probability is
q^2/(1+pq). Multiplying two separate one-endpoint
improvements gives q^2/(1+pq)^2, which is false. Grouping
by the distinct forced labels avoids this error.

## 4. Combining the two bounds

Use weight .7 on the probability estimate and .3 on (2).
In the ordinary multiplier proof of Early prices use inverse
miss probability bound

    x = R^w (1+q sum_y p^a_y)

at non-first contacts of widths two through five. One can
cap this at 16, so the approximation F_a(x)>=x-O(a)
is uniform. A capped term already gives strictly negative
combined deficit in this range, even at l=0. At width one
and all widths at least six use just R^w. As there, take
a=sqrt(ln(G)/G), v=exp(a)-1 and F_a(x)=ln(1+vx)/a.

At first contacts of widths one through five instead use
the multiplier 1/(1+1.27v), with additional factor
1+v(Rw+3(w-1)/7) on a miss. Here Rw means R times w.
The first-contact bound .791/R^w in Early prices makes
its conditional expectation at most one, since eventually

    .791 (1.501w + 3(w-1)/7)/1.495^w < 1.27

for w=1,...,5. Thus these contacts cost at most .27t
extra depth units up to the same error. Their combined
miss deficits are nonpositive up to O(a) per test.

Explicitly, if P_w is the logarithmic price F_a of the
chosen argument at each miss, the leaf calculation gives

    S+Y0 + t-K+(R-1)G - .27t
      <= sum (Rw-P_w) + u (R-ln(R)/a) + O(sqrt(G ln G)).

Use t-K+(R-1)G >= .35t-O(1). After blending, the uncovered
term has nonpositive coefficient and the left side is at
least S+Y0+.056t up to rounding. The prefix gives Y0>=M-O(1),
Y0>=Delta/2-O(1), Delta>=-O(1), and Delta+.65t=.004G+O(1).
This yields the left side in (1) before surplus terms.

At widths two through five, put f=q sum_y p^a_y. Without
capping the combined deficit is at most

    .7 (1.501w-1.495^w (1+f)) + .3 (w-1-l) + O(a).

For r=0 use f=0. For r=1 use f>=.665(.33)^l.
For r>=2 take any two of the labels. Their contribution
is at least .665 times the minimum of .33^i+.33^(l-i)
for 0<=i<=l. Checking l=0,...,5 gives the table and at
least .09 surplus for r>=2. For l>=6 even f=0 gives
surplus above .09. Width one costs only O(a).
At six the limiting combined surplus exceeds .01 and
its derivative exceeds one using ln(R)>=2(R-1)/(R+1).
Convexity as in Early prices gives the stated tail.
All O(a) terms sum to O(sqrt(G ln G)).

The remaining cases include fresh tests and misses that
shorten clauses without fixing any label. No contradiction
to linear saving has been obtained.

Run python -B -m unittest test_network_prices. The tests
check rational constants and local bounds over all live
clause families without duplicates on four positions and
up to three live clauses on five. They do not verify the
general path proof.
