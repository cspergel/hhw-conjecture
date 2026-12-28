# A delayed comparison with exponential decay for repeated pivot tests

Unreviewed research draft with AI assistance. Use [Pending](PENDING.md)
and [Collisions](COLLISIONS.md) with [Full ports](FULL_PORTS.md).
This handles a triple pivot tested with arbitrary assigned padding.
There is an explicit cost if the triple is released early. The
argument does not force pivot tests to repeat.

## 1. Scope

Start at a pending A_0 with positions x,b,c. Call x the pivot on
the first test of exactly x plus a pool R of already assigned slots.
Take the real test. A miss closes this comparison and a hit
permits further tests of x with any assigned pools. They can
overlap earlier pools, refer to newly assigned slots and have
arbitrary delays. A singleton x counts too. Other moves can
interleave, but do not use an unresolved triple as assigned
padding. Several comparisons can run concurrently, even with
shared assigned slots. All choices are public.

Here is one quantitative version. At selection fix an integer
h>=1, the desired number of pivot tests including the first.
Choose it before the answers. Define

    C_0=.0951,    C_(i+1) = p C_i + .694 C_i^2 / (8 c^2),
    p=(3-sqrt(5))/4, q=1-p, c=4pq.

Replace the ordinary A_0 discharge by an opening charge C_h.
There is no further charge if x misses, or h pivot tests occur
before release. If the triple needs to be released after j<h
hits, add

    (C_0-C_(h-j)) beta,

where beta is the current public probability that **all**
earlier padding pools on this triple hit. This is a probability
under the proof's law, not a logical implication of the observed
answers. Sum the charges in expectation on the right in Pending.
An entry still open at cutoff needs no release charge.

| h | Opening charge less than |
|---|---:|
| 1 | .02022 |
| 2 | .00396 |
| 3 | .00077 |
| 4 | .00015 |
| 5 | .00003 |

More generally C_h <= .0951 times .213^h. These are amortized
charges. A policy may instead choose another rule at the outset.
In particular h=1 is not an improvement over the separate
.0192 estimate in Shared budget. The benefit is in repeated
contacts, without having to know future tests.

## 2. A conditional obligation

Keep the triple unassigned. In the logical family keep its
positive clause and all observed positive clauses x+R. Here
a plus in a query denotes OR. For a realized hidden list Y
of assigned bits put U=1 if every such R hits, initially true.
Conditional on Y there are two possible obligations.

* U=1 leaves the whole positive triple, target mu=1/2+4p,
  price 1.
* U=0 forces x defective and leaves b,c free, target 1+2p,
  price a=-log2 p. Its debt is just twice the free-bit debt.

Use W of Pending with these conditional parameters, averaged
over Y. Keep the logical family separate. In particular the
policy cannot decide between moves by inspecting U. The two
types have the same attainable weight interval [1,3].

At a pivot test x+R, condition for analysis on all assigned
bits. The following answer law is used.

1. When U=0 the answer is a hit. Nothing changes.
2. When U=1 and R hits, the answer is a hit. Nothing changes.
3. When U=1 and R misses, choose a miss with probability
   c=4pq and a hit with probability 1-c=2p. A hit changes
   U to zero. On a miss fix x good, impose the negatives
   on R and contract b,c, leaving the spare **free**.

The miss is a public observation. All earlier x+R clauses
then become clauses on assigned positions alone. None touches
b,c. The pair is isolated even in the full logical family,
and its outside constraints are increasing on the remaining
positions. Only public fixed zeros have been removed.
No answer exposes which hidden case produced a hit.

For case 3 the conditional mean identity is

    c(1+p) + (1-c)(1+2p) = mu.

In cases 1 and 2 there is no change in target. Thus even
conditionally on all prior hidden data the weight deviation
used in Pending has zero drift. Other observations can change
the public posterior of U, but not its value on the hidden
list. Bits appended to that list leave all old indicators
unchanged.

## 3. The exact slack

Let y be the public probability of a miss. The expected
depth plus new debt minus old debt in cases 1 and 2 equals
one. In case 3 its average equals 1-h2(c), where h2 is
binary entropy. Indeed, with B=-log2 q and W_f=ap+Bq,
the miss leaves W_f with two depth units and the hit leaves
2W_f with one. Subtract W(A_0) and use the mean identity,
log2 c=2-a-B and log2(1-c)=1-a.

Conditioning Y on the observed answer loses h2(y) minus
the probability of case 3 times h2(c) in expected entropy.
Combining the two calculations leaves exactly

    f(y) = 1-h2(y)

above the required local payment. This cancellation uses the
conditional entropy of the answer. Charging the full public
answer entropy without adding back the conditional term would
lose the result.

If release is necessary, assign the triple without claiming
a test. Given U=0 take x defective and b,c independent p-bits.
Given U=1 use the tilted positive-triple law of mean mu. Its
loss is at most C_0 by test_pivot_gate.py and the argument of
Pending. In detail the two bracketing laws can be mixed
privately. Entropy of the mixture is at least the mean of
the two entropies. Nothing about U is announced. This costs
at most C_0 beta and preserves the conditional target. The
cross clauses now lie entirely among assigned slots.

## 4. Why the loss decays

Write beta=Pr(U=1) just before a pivot test and
s=Pr(U=1 and R misses). Then y=cs. The expected next beta
counting a closed entry as zero is beta-s. This follows by
following the event U=1 on the actual hidden list. At all
intervening observations the conditional expectation of beta
is unchanged by the tower property, including observations of
the very same old positions.

For any 0<=C<=.0951, the binary entropy second derivative gives
f(y)>=2(y-1/2)^2/ln 2. Hence

    C(beta-s)-f(cs)
        <= beta [ C(1-1/(2c)) + C^2 ln 2/(8 c^2) ].

To see the factor beta, first take beta=1 and maximize the
quadratic over real s. For smaller beta use C s + f(cs)>=0
and beta<=1. Since 1-1/(2c)=p and ln 2<.694, this is at most
beta times the next coefficient in section 1.

Thus reserve C_(h-j) beta after j hits, holding it at C_0 beta
once j>=h. One test's slack pays the expected increase in
this reserve. The initial reserve is C_h. On release it
covers the conditional loss except for the stated shortfall.
At cutoff discard any unused nonnegative reserve. One can
also count only the shortfall for an entry with beta=0,
which is zero. The proof uses a sum of public conditional
expectations, so it does not assume independence of the
pending entries or a deterministic time between tests.

## 5. Compatibility and limits

A gated triple is a separate kind of pending component.
Only apply Collisions to other, ordinary pending components.
Private hits on ordinary components may ignore gated positions.
If no rule applies, release a participating gated triple before
using its labels as assigned padding. A free position may
always be assigned first. A pivot miss provides a new free
spare and a hit never enlarges the unassigned population.

At each step retain the full set of positive OR requirements
and fixed goods. The only new edges across the partition in
Pending are x+R with R wholly assigned. Conditional on Y each
gated feasible interval and its target satisfy the same
fixed interior margins as before. Other pending components
are disjoint from all gates, so their projections and draws
still apply. The stop test, bounded increment proof and
entropy telescoping of Pending with cutoff distance 300 work
unchanged after including the conditional debts. Revealing
the stop index can still cost O(log n) in total. If all
unassigned positions are gated, a single group's weight can
still vary while the rest absorb the difference before cutoff.
The entropy of Y at termination remains a lower bound on
height under the full public restrictions.

Run python -B -m unittest test_pivot_gate test_pending.
The tests check the field identities, discharge bound, decay
constants and overlapping logical histories. They do not
verify the adaptive proof or give a bound on early releases.
The obstruction here includes queries that change to b or c
while the padding still has substantial probability of having
covered every previous hit.
