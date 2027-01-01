# Posterior stability and repeated tests of a positive pair

Unreviewed AI-assisted research draft. This strengthens
[Early prices](EARLY_PRICES.md) on its own conditional law.
It leaves the asymptotic conjecture open.

## 1. Comparing two answer laws

Let Q be the product law with odds z conditioned on the cut
triples, P the same law further conditioned on count K, and
alpha=Q(count K). Put R=1+z, so alpha>=1/(K+G+1) by the mode
argument there. At each reached node let b and c be the
conditional miss probabilities under P and Q respectively.
Use natural logs and let u count uncovered goods at the leaf.

For the binary relative entropy D, we have

    E_P[sum D(b||c) + u ln R] <= ln(1/alpha).

Indeed expanding the log likelihood ratio by answers gives
the sum in expectation. At a P-leaf there is just one exact
word. Its additions on uncovered goods all reach the leaf,
so the leaf likelihood ratio P/Q is at most 1/(alpha R^u).
Use this on the original continuation, keeping both laws
on the same tree, including any impossible branches under P.

There is also a path bound. With P-probability at least 1-eta,

    sum (b-c)^2 + u ln R <= ln(1/alpha) + 2 ln(1/eta).        (1)

Set A=sqrt(bc)+sqrt((1-b)(1-c)). Multiply at each answer
by the square root of its conditional Q/P ratio divided by A.
The conditional expectation under P is one. Markov and the
same leaf bound give (1) with -2 ln A replacing the square.
Cauchy-Schwarz applied to the difference and sum of square
roots of the two binary laws gives (b-c)^2<=1-A^2<=-2 ln A.
Thus even for repeated tests at most logarithmically many
visited nodes have a fixed positive discrepancy, with inverse
polynomial failure probability. This says nothing about the
size of c itself.

For context, the equality argument in GLN's
[Independence.lean](https://github.com/constantterm/gln/blob/HEAD/AbcConjecture/Foundations/Preliminaries/Entropy/Independence.lean)
compares entropy and cross entropy on a finite space.
Here we bound the cumulative discrepancy instead of assuming
equality, using the square-root product from
[Reserved replay](RESERVED_REPLAY.md) with a different second
law. No GLN code or theorem is required.

## 2. A bound when the other endpoint has been reused

Under Q delete missed labels from earlier positive clauses,
including the initial triples, and discard redundant supersets
and duplicates. Suppose a live positive pair {x,y} meets the
new pool in x alone. Among clauses containing y but not x,
remove y and call the resulting sets B_i. Define

    q=1/R,    p=1-q,    l=product_i (1-q^|B_i|).

An empty product is one. With w the reduced pool width,

    c <= q^w/(1+q l).                                       (2)

To prove it, condition first on all clauses containing neither
x nor y. The two bits remain independent p bits and the others
have only positive restrictions. When y=0 the probability
that all B_i hit in those other bits is at least l. Expose the
requirements in succession. Each earlier restriction is
increasing, so setting the next set to zero can only reduce
the probability of those restrictions in the original product
measure. This proves the claimed lower bound even for
overlapping sets.

Let B be the probability, under this preliminary conditioning,
of satisfying all remaining requirements with x set to zero.
Then B<=p since y must hit. With x set to one the corresponding
probability A is at least p+q l. Given x=0, a miss on the other
w-1 positions and satisfaction has probability at most
q^(w-1) B by the same increasing-event comparison. Thus

    c <= q^w B/(p A+q B) <= q^w/(1+q l).

The second inequality follows by increasing B to p and
decreasing A to its lower bound. No independence of the two
endpoints under the posterior was presumed.

## 3. Consequence at the early cut

Call a non-first-contact test of width one through four
certified if some live pair gives l>=.54. This includes a
partner appearing in just one other clause of size at least
three, as well as a private partner. The criterion uses
clauses before the answer and may be repeated.

In (1) of Early prices exclude all certified misses from
the right side and add .02 times their number to the left.
Indeed use the improved inverse probability R^w(1+q l) in
the ordinary multiplier at those nodes. Eventually
1.495<=R<=1.501 and .665<=q<=.67. For w=1,...,4,

    1.495^w (1+.665 times .54) > 1.501 w + .03.

The logarithmic price thus exceeds Rw+.02 for large G,
uniformly by the bounded-argument estimate in Miss prices.
All other steps are unchanged. The two high-probability
estimates can be intersected by adding their failure
probabilities. In particular narrow misses must still occur
linearly often outside both excluded classes. Fresh tests
and highly entangled pairs can escape this argument.

Run python -B -m unittest test_posterior_pairs. Local tests
enumerate additional clauses on four positions and check
likelihood inequalities numerically on small adaptive trees.
They do not verify the whole asymptotic proof.
