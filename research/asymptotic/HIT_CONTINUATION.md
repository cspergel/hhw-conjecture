# Following the positive branch of a narrow contact

Unreviewed research draft with AI assistance. This extends
[Padding odds](PADDING_ODDS.md) without changing its prefix or
stopping mean. We use up to two further queries after a narrow
contact. The ceiling in section 5 there applies only when the
continuation receives no credit.

## 1. Which contacts remain

Write the first narrow query as x plus P, where x belongs to
an untouched positive triple {x,b,c} and P is a pool of old
positions. Lowercase letters denote single items. In the table
P means the whole pool, treated as one OR. Use deterministic
optimal continuations on the full restricted families as in
[Packets](PACKETS.md). All queries below refer to this
comparison, including the re-optimization after a restriction.

Inspect the next query on the hit branch. If it is exactly b+P
or c+P, name the new triple item b and inspect the third query
on the hit-hit branch. Select a matching row of section 3 or 4 if
available, using a fixed tie break. Otherwise use the original
one-query rule. Missing queries require no special convention
beyond falling back when the chosen row would need one.

* A second query containing x works even with arbitrary extras.
  So does a second query containing both b,c and all of P.
* Every nonempty second query using only x,b,c and either all
  or none of P is covered directly except b+P and c+P.
  For these two cases every nonempty third query on the same
  four units works. Some third queries permit arbitrary extras.

Call the numbers of selected two- and three-query rows L2,L3.
Count a row once at selection even if the first answer misses.
Write N0 for the other narrow contacts. In the bound of Padding
odds section 1 replace .0191 E[N] by

    .0191 E[N0] - .012 E[L2] - .002 E[L3].

Use the new law and comparison process for all expectations.
Selection is made before assigning the fresh packet. It depends
only on the observable history, including the determined laws,
and the optimal queries in the indicated full families. Thus it
does not condition on the future answers. No follow-up step in
a selected row spends another packet. This is a conditional
reduction using the same exterior and inventory lemmas as before.
It does not bound N0 or eliminate the exposed-arm term.

## 2. Height and entropy on the selected block

Observe each listed query only after all preceding ones hit.
End the block at the first miss or after the last observation.
A real observation earns one depth unit. A private final
observation uses just the listed subset of the proposed query.
Its hit earns one unit since the real answer must be positive.
Its miss earns zero since the family is merely restricted.
Re-optimize immediately in either case. Ignored extras, even
fresh marked triples, are not inspected or constrained on a
private miss. A private hit is already certified by the subset.

Use these isolated-pair contractions, with at most one per block.

1. On the first miss x is good and P misses. The remaining
   pair b,c is isolated and positive.
2. On a hit of the exact second test b+c, the positive pair
   b,c implies the old triple. The other new clause x+P is
   disjoint from it.
3. After hits of x+P and b+P and a miss of the exact singleton
   x, the pool P must hit. Both earlier query clauses then hold
   regardless of b,c. The original triple requires b+c.

In case 3 the roles of x and b may be exchanged, including
the pair to contract. The earlier **first** miss still uses
b,c. Each contraction yields the double indicator as a credit
above entropy since a single loses at most one orientation bit.
Use the no-goods exception of Packets section 3 once globally.
All outside constraints remain increasing on unfixed positions
before the total is imposed.

## 3. Rational certificate

Use bits 1,2,4 for x,b,c and bit 8 for the OR of P. The first
query has mask 9. Each listed cut is the numerator divided by
the common denominator in that row. A private mask need only
be contained in the actual final test. An exact mask must equal
it. Positions outside P and the triple are allowed only as
ignored extras. The second mask 10 of a three-query row is exact.

| Masks | Cut numerators | Denominator | Last step |
|---|---|---:|---|
| 9,1 | 1,1 | 16 | private |
| 9,14 | 11,1 | 16 | private |
| 9,2 | 1,31 | 32 | exact |
| 9,6 | 16,16 | 32 | exact |
| 9,8 | 1,23 | 32 | exact |
| 9,10,1 | 28,4,14 | 40 | exact |
| 9,10,4 | 8,8,14 | 16 | exact |
| 9,10,3 | 10,7,1 | 16 | private |
| 9,10,5 | 10,7,1 | 16 | private |
| 9,10,8 | 12,6,2 | 16 | private |

Exchange b,c freely before the block. For the third query only,
one can also exchange x,b. To justify this last symmetry in the
numerics, on the hit-hit event the product of the first two
multipliers is constant, the event is symmetric in x,b and the
orientations in each weight class are summed uniformly before
tilting. Earlier miss terms are unchanged.

Here is how to read the certificate. For each old padding result
and each of the seven labeled positive triple orientations,
multiply factors along the observed block. At a cut z use

    hit              2(1-z)
    real miss        2z
    private miss     z.

Multiply by another two on a contracted double. Call the
product W. Its logarithm is a lower bound in expectation on
the query and contraction credits above entropy. Indeed on a
real query the expected log factor is the supporting line to
1-h2(y) at z evaluated at the conditional miss probability y.
For a private step subtract y for the lost depth on a miss.
Apply this conditionally at each reached node. Equivalently
the cuts prescribe a comparison distribution on the stopping
leaves, and cross entropy dominates the actual answer entropy.
No assumption that the answer probabilities equal the cuts is
needed.

At each weight j choose an orientation with probabilities
proportional to W for the actual padding result. This is legal
since the entire block has already been selected and the only
old data needed for the listed observations is that result.
The orientation entropy plus expected log W equals the log
of the sum of W. Relative to uniform orientation this gives
the log of the **average** of W. With the base b0 of Padding
odds section 3, the independent comparison score is therefore

    b0 + sum over j of pi_j times
         [t log2 avg_j W(P misses) + (1-t) log2 avg_j W(P hits)],

where pi=(.757,.228,.015) and t is the original conditional
miss probability of P. The expression is affine in t. At both
.72 and .87 every two-step row exceeds .012 and every three-step
row exceeds .002. For example the exact b+c row uses fair cuts.
Only the two contraction bonuses tilt the weights. The two
branches contract the same pair, so every orientation with
b=c=1 receives the factor two exactly once.

The labeled assignment recovers the consumed packet by replay,
including privately observed outcomes. The transfer proof in
Padding odds section 4 applies to the block as one draw. Before
that draw the list of cuts is fixed. Orientation entropy and
log products are bounded on this finite menu, so replacing
the weight by its independent comparison costs a constant
times the same total variation error. The sum is O(sqrt(I)).
Do not separately count the follow-up queries in any other
payment. This proves the replacement in section 1.

## 4. Following up with unused free items

There is an additional family of two-query rows, included in L2.
Use the exterior law of [Layer](LAYER.md), the product law
conditioned on the exterior clauses and then on its assigned
weight within O(1) of the mean. A free item here means a slot
in no clause of this terminal exterior. Reserve unused free
items as described below. Write R for a pool of m of them,
disjoint from P. The following second tests are exact. The
first mask is always 9. Bit 16 represents R and the common
denominator is 32. The b,c exchange still applies.

| Second test | Mask | m | Cut numerators |
|---|---:|---:|---|
| b+R | 18 | 1 | 13,24 |
| b+c+R | 22 | 1 | 20,3 |
| b+P+R | 26 | 1 | 23,1 |
| R | 16 | 1 | 14,29 |
| R | 16 | 2 | 15,23 |
| P+R | 24 | 2 | 21,7 |
| b+R | 18 | 3 | 17,5 |

For the independent numerical comparison keep the law of P
and use independent p-bits in R. In the formula of section 3
average the **logs** also over R, with miss probability q^m.
Choose the orientation using both actual pool results. Only
a first miss uses contraction. The lower bound exceeds .014
at the endpoints in t and at both bounds on q^m obtained
from .809016 <= q <= .809017. The expression is separately
affine in t and the miss probability of R.

### Why the adaptive selection costs little

For bookkeeping reveal the constrained exterior first to a
hidden observer. Reveal free slots whenever their values are
first needed for an observation or an orientation rule. Reveal
all free members of P before using R. At selection of a row
reserve and reveal all of R to this observer, even if the
first test will miss. They are never again unused. No reveal
to this observer is a test or an observable restriction.
The row is chosen without knowing the unrevealed values.
Deterministic optimal subproblems refer to the full families.
In particular computing a conditional law from the observable
history requires no access to the sampled future bits.

Compare the actual exterior with the same law before conditioning
on its weight. Their relative entropy in bits is O(log(n+1))
by Layer, since it is minus the log probability of that layer.
Use identical independent random seeds and weight permutation
laws in both experiments. Run the same decision rules, including
the actual-law probability tables, with arbitrary deterministic
extensions on null histories. Finish by revealing the unused
slots. Under the reference law the next selected batch R always
has product distribution conditional on all preceding hidden
reveals and independent seeds. The chain rule for relative
entropy therefore bounds the expected sum of conditional
divergences for the selected batches by O(log(n+1)). In
particular the same holds if P has been fully revealed and
the next packet weight is known to the hidden observer.

For a fixed positive tolerance, the expected number of batches
with conditional total variation above tolerance is O(log(n+1))
by Pinsker's inequality. For instance use tolerance .0001.
The realized log multiplier has absolute value at most 10
for these rows, and the orientation entropy is in [0,2].
More directly the log of the average multiplier is in [-10,10].
Thus the conditional replacement costs at most .002 on a
good batch, leaving the claimed .012. Bad batches cost
O(log(n+1)) in expectation altogether. This slack is why
the table is checked at .014. Use the packet replacement
of section 3 as well, retaining the actual old data law
when doing that replacement. Equivalently bound the batch
variation after averaging out hidden seeds and unrevealed
weights by convexity. Both errors fit in the original
O(sqrt(n)) allowance. No independence of the actual free
items on the fixed layer has been assumed.

## 5. Scope

With a single padding item, a narrow contact requiring a loss
can therefore involve a follow-up that introduces outside
positions, or a missing continuation. For larger pools, using
only part of P is another possibility. In particular the
second query b plus a previously examined old item is not generally paid
by these rows. The table makes no claim that any such test
is optimal or that the surviving losses occur linearly often.

Run python -B -m unittest test_hit_continuation test_padding_odds.
The tests use rational logarithm bounds, enumerate the local
query masks and check the contraction implications. They do
not verify the global asymptotic argument.
