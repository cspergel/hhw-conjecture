# Mixed openings with an overlapping follow-up

Unreviewed AI-assisted research draft. The asymptotic cutoff remains open.
This extends [the interval argument](INTERVAL_QUEUES.md),
[its entropy correction](INTERVAL_ENTROPY.md) and [the five-label rule](FIVE_LABELS.md).
Use their priorities and stopping convention. The rules below are optional.
The companion [rational checker](test_private_service.py) contains the complete
tables. All weights are for the adversary, who selects one feasible outcome.

## Immediate overlap

Start with a reduced ordinary mixed pair or triple containing j old and f
fresh labels. Here (j,f) is (1,1), (1,2) or (2,1). Old means ordinary
exterior, fresh means an ordinary unbooked slot. Exclude waiting endpoints,
deferred labels and other protected groups from the queries. Inspect the
immediate hit child before selecting the first action. Its query must reuse
r old and s fresh labels of the first query and introduce t other old and h
other fresh labels, all classified at entry. Require r+s and t+h positive,
and r+s+t+h either two or three. Ignore only already fixed goods. Do not
simplify the intermediate state or change priorities midway.

Use the key jfthrs. The table named data has key, maximum low service,
probability p of two hits and probability q of hit then miss. The remaining
probability goes to the first miss. These probabilities certify a comparison.
A miss actually ends the block at the indicated test. Impose all answers
raw on the labels used, fixing missed goods and retaining all positive clauses.
On an initial miss leave the h unused fresh slots untouched.

* All 28 triple continuations offer at least one unit of low service.
* Of 12 pair continuations, 110110 and 111010 offer two, and 120110 and
  121010 offer zero. On all these blocks there are no new requests.
* The remaining eight keys are 110101, 111001, 120101, 121001, 210101,
  211001, 210110 and 211010. There is a three-test rule below.

The earlier [direct mixed-pair rule](RATIONAL_PAIRS.md) already covers
the mixed-pair openings with an immediate triple. The present table includes
them for the uniform service computation.

**Proof.** Set x>0, u=1+x, w=2x^(1/3), v=(10x)^(1/30), y=(4x)^(1/30).
Freeze the exterior outside the j+t old labels, including waiting
orientations, before applying the common multiplier. The remaining old
words form an increasing family F, possibly correlated. Skip empty fibers.
Weight a word by x to the power of its number of defectives. Define

* A as the weight of F and B as the weight with the first j old bits good.
* C and D as the weights on all j+t+f+h labels extending F, with outcomes
  hit-hit and hit-miss respectively.

For every such F and every actual service i from zero through the table
entry the required inequality is

    2(1-p-q) B w^h + 4p C + 4q D >= A w^(f+h) v^i.

The code enumerates all increasing families on at most four bits (2, 5, 19,
167 nonempty families for dimensions one through four). Order bits with
reused ones first in each class. The same probabilities work across all
fibers for a key. The test substitutes x=v^30/10 and rounds the coefficient
of v^10 in w down on the left and up on the right. Rational Bernstein
subdivision after mapping the positive axis to the unit interval certifies
both service endpoints. Intermediate exponents follow by monotonicity at
each v. This gives 1,131 checks including endpoint and family multiplicities.

**Wider hit child.** When the second pool contains a reused label and
two additional fresh labels, select those three and ignore all other
padding in the pool. Use p=.72 and q=0 for all six choices of opening
type and reused label type. The same checks give two low service units.
The first miss never takes the second test. On the other exit the selected
triple is positive, which implies the full positive answer. Keep only
the selected positive clause from that test. Apply this at a block entry
where the first test still meets the stated exact conditions.

## Three tests on the eight remaining keys

Require the hit-hit child to include one of the j+t+f+h labels with
two additional fresh labels. Select those three and ignore extra padding
on this last test by the same hit-only reasoning. Keep the first and
second tests exact. The table third_data gives key, zero-based
label number k, probability p of three hits and probability q of hit-miss.
Number first old, additional old, first fresh, additional fresh in that order,
again numbering reused labels first within each original class. There are
30 choices, including symmetries.

Use no service or requests. Extend C to count all three hits, including the
two new labels. A, B and D retain their earlier meanings. Check

    2(1-p-q) B w^(h+2) + 4q D w² + 8p C >= 1.005 A w^(f+h+2).

If bit k is good, the two additional bits contribute 2x+x² to C for each
two-hit word. Otherwise they contribute u². This gives the enumeration
in triples. All 241 fiber checks use exact w=2z, x=z³. In particular the
block gains log2(1.005) bits before multiplier error, even on the selected
path where only a prefix may be taken. Count the gain once per selected
block. No third miss is needed. A nonempty fiber admits all ones, so the
all-hit history is a legitimate formal branch. Require the indicated nodes
in the given tree or skip the rule.

**Why look ahead?** For key 120101 take abc with old a, followed by bd.
The three raw exits alone cannot work uniformly even with zero service.
Evaluate the free fiber at x=.622³ and divide the comparison by 2w.
Write A2=u²-1 and D4=xu³+xA2. The target and the three scores in order
first miss, hit-hit, hit-miss are

    uw²/2 ; 1, 2D4/w, 2A2/w.

Add .056 times the forced-a fiber evaluated at x'=.183, normalized by
dividing out the forced defect and the factor 2. With z=1+x' this adds
.056 times

    4x' ; 0, 2z(z²-1), 2z.

The combined target exceeds each combined score by exact arithmetic.
This separates that particular menu. Other reservations or different
blocks are still possible.

## One-test service with a private clause

For an ordinary mixed query let f be its fresh count and j the number of
old query labels in a positive k-clause. Require all other k-j members
to be ordinary old labels in no other clause, outside the query. Let e
count the remaining queried old labels. These letters are local to this
section. The dictionary rows gives (low, high, hit probability p) by
(f,j,e) and k. For example, with two fresh and one old the services are

| k | low | high |
|---|---:|---:|
| 2 | 7 | 13 |
| 3 | 5 | 12 |
| 4 | 4 | 11 |
| 5 | 2 | 11 |

Choose a service offer before the answer. Either column can be used,
or integer offers i and m with i/low + m/high <= 1. A zero column
requires zero offer and contributes zero to the sum. Use actual clipped
services on each counter. Do not take both full columns.

Write C=u^k-1, D=u^(k-j)-1. Answer raw except on a miss for
(f,j,e,k)=(1,1,0,3), when the two private survivors form an isolated
positive pair. Book them by the previous pair rule. Set R=D except
R=2xw in that case. Freeze outside the clause and the e extra old
labels. If all queried old labels can be good subject to the other
clauses, those clauses impose no further restriction here by monotonicity
and privacy. The required check is

    2[p(C u^(e+f)-D)+(1-p)R] >= C u^e w^f v^i y^m.

Otherwise the hit is forced and it suffices to check

    2p u^f >= w^f v^i y^m.

The code checks the origin and axial endpoints with the two substitutions
v and y, bounding w in the appropriate direction. These are 114 checks.
Every admissible factor is at most the maximum of 1 and the two axial
factors by weighted geometric averaging. Clipping only moves the service
point further inside the triangle.

## Entropy on unblocked openings

Use the interval entropy proof for all remaining rules. Keep the M and
high classes unchanged. For J1 and J2 forecast the complete action with
reference probabilities in order raw hit, deferred hit, miss

    J1   .52914   .07780   .39306
    J2   .56000   .14970   .29030

The low divergence now uses the full three outcomes in each of those
classes. The previous low allowance 5 log2(n+1)+1 per interval suffices.
Indeed use counts plus 1/2 in each ternary predictor and normalize by
the total plus 3/2. Its sequential product at counts a,b,c totaling N is

    (1/2)_a (1/2)_b (1/2)_c / (3/2)_N,

with rising factorials. This is at least the empirical maximum likelihood
divided by 2N+1. To see it, let g(k)=(1/2)_k/k^k, g(0)=1. Its successive
ratios decrease. The derivative of the log ratio at real k>0 is
1/(k+1/2)-ln(1+1/k)<0 by averaging the convex reciprocal, with the
continuous limit for the ratio at zero. Thus g(a)g(b)g(c)>=g(N).
The two regret factors multiply to at most (N1+N2+1)² by AM-GM,
and M costs at most another n+1. Keep the same prior over intervals.
This strengthens the comparison on the newly selected path.

For a class with N attempts and D deferred hits write R for .057 or .171
bits per miss, respectively. Its low contribution before overhead satisfies

    R (# misses) - N KL_2(empirical || reference)
           <= D - a N,           a=.0336 or .0563 respectively.

In fact tilt the three reference weights by factors 1, 1/2, 2^R.
Their sum is below 2^(-a) by the exact power checks. Nonnegativity
of divergence from the normalized tilt gives the inequality. With zero
deferrals omit the middle term in the normalizer, giving a=.09 or .17.
These are bounds on class contributions, not on a whole interval with
other classes. At the J2 reference frequencies, 10,000 attempts give 2,903
misses and 1,497 deferrals. Resolving each deferral by an ordinary U would
leave 3(2903-1497)=4218 low units in the relaxed counts with zero J2
divergence. This arithmetic does not assert a realizable transcript.

## Integration and limits

Select a block or one-test rule at an eligible entry before forecasting.
Skip other rules on its tests. For the selected service use the negative
offered increments on the first test, zero elsewhere. None of these new
actions needs a forecast class. The mixture proof on other actions uses
the real test clock as before. Multiply each local comparison by the
common kernel before maximizing over actions. There are finitely many
comparisons, and all shifts per block are bounded independently of n and
capacity. Increasing the fixed multiplier constants if needed preserves
the O(n^(1/3)) total error. A positive endpoint supplies a legal lift of
the entire chosen prefix. No intermediate exact-count substitution or
assumption of independence of old labels is used. Apply conversions
afterward under the previous rules.

A block removes at most five ordinary slots. The one-test booking replaces
two exterior bits by a booked pair. Use the five-label stopping margin
of 30 and check the stop at block boundaries. No additional pending
group has been introduced. The excursion bound still uses the same
maximum positive requests and the same terminal counting term. Thus
the interval inequality holds with the above policies and the revised
divergence. The three-test gains can be added to its left side.

The ideas of tracking first interactions and testing repeated outcomes
were prompted by the [Thorp shuffle papers](https://github.com/openai/math/blob/main/CONTENTS.md#family-238)
and [threshold repetition](https://github.com/openai/math/blob/main/CONTENTS.md#family-277).
The inequalities here are self-contained. Independent repetitions cannot
be assumed for a tester choosing the next query from earlier answers.
The [returning profiles work](https://github.com/openai/math/blob/main/CONTENTS.md#family-388)
suggested comparing sensitivity to initial conditions, but no general
stability result from that work is used.

Run python -B -m unittest test_private_service test_interval_entropy
test_interval_queues test_five_labels on one line. These tests certify
local comparisons and check small forecast examples. The global path
argument is a mathematical draft. Nothing forces the tester to present
an overlapping query immediately, or the right third test after a pair.
The long-interval obstruction is still open.
