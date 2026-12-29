# A terminal loss confined to one remaining position

Unreviewed AI-assisted research draft. This gives a different
terminal comparison from [Hidden triples](HIDDEN_TRIPLES.md)
and [Marked returns](MARKED_RETURN.md). The historical
conditions on the loss are new to this policy. Counts from
different policies cannot be combined. The asymptotic
conjecture is still open.

## 1. Statement

Use the starting conditions and constants of Hidden triples
section 1. For each row below there is a comparison giving
the following lower bound on height.

    H(Y) + I W + E[.195 J + .463 K + .28 D + P + g N - u B]
        - O(sqrt(n)).

Here J and K are the two private hits on fresh triples in
Hidden triples, D counts unpadded first probes, P sums
1 minus conditional answer entropy on assigned observations,
and N counts first probes of a fresh triple with assigned
padding. Publicly fixed goods may be removed first. The
comparison processes one probed member x of the fresh triple
in such a test. Write b,c for its two companions.

B counts only starts among N with **all** these properties.

* The probe answered positive. Its mark at x was never settled.
* Both b and c were later inspected by the comparison. Both
  were good. In particular x is the sole defective of its triple.
* No later test containing x has reached the processing of
  that mark by stop. A test covered by another earlier mark
  may skip x. In any test reaching ordinary processing no
  outstanding mark in the tested set can have been skipped.

Each such triple contributes at most once. Inspections must
use actual tested positions, but the two companions can be
inspected in the same test. They can serve as padding of later
probes. They are inspected only while computing the OR of
assigned or deferred positions, stopping at the first one.
No extra depth is charged for these inspections.

| ell | prediction r | g | u |
|---:|---:|---:|---:|
| .1 | .553394 | .00352 | .13751 |
| .2 | .582365 | .02764 | .26304 |
| .3 | .614522 | .05391 | .37852 |
| .5 | .690741 | .11419 | .58497 |
| .7 | .788397 | .18769 | .76554 |
| .9 | .917959 | .27943 | .92600 |
| 1 | 1 | .33450 | 1 |

For instance at ell=.5, even omitting all the other gains,
the terminal correction is nonnegative up to the error if
E[B] <= .195 E[N]. With the prefix hypotheses of Full ports,
substitute u E[B] on the right of the necessary inequality of
Hidden triples, and use the new gains on the left. No estimate
of that frequency for an arbitrary tree has been proved.
In particular the large gain in the last row comes with a
large charge and changes the distribution of histories.

## 2. What stays hidden

In addition to fresh groups, the inventory contains isolated
positive pairs as in Return probes, assigned values, and
triples on which a first probe has hit. On each such hit
specify a probability law on complete words xbc conditional
on the old assigned data. Do **not** draw the word yet.
Keep its entropy as debt and its expected weight as target.
These are properties of the private state before the common
total. Keep a public mark at x with private value equal to
the current conditional expectation of the following function.

    T(100) = log(1+ell)
    T(110) = T(101) = T(111) = 0
    T(0bc) = log(1-ell).

Logs are base two. In the last row no word with x=0 is
allowed. These values are separate from the entropy debt.

Inspecting a position means drawing just that bit under
the current conditional law, appending its value privately,
and conditioning the rest of the word on it. This costs
nothing by the entropy chain rule. The expected total of
assigned weight and targets is unchanged. The expected
mark value is also unchanged. A settled mark disappears,
but any uninspected companions still use their conditional
law. Never redraw old bits. The past clauses are satisfied
by every completion of these rules. There is no new
dependence on another unfinished group, since all the
padding ORs needed for the law are determined by assigned
values. A one seen in computing a padding OR allows the
rest of that OR to be skipped.

## 3. Processing a test

First visit the marks on included x positions in a fixed
public order, until one pays for the test or none remain.
At each such visit inspect x and settle the mark. On x=0
always continue. On x=1, with probability 2 ell/(1+ell)
answer positive immediately and count the depth. Otherwise
continue with the same test. Announce just the decision to
finish this test or continue. In particular continuing never
uses another unit of depth. For ell=1 always finish on x=1.

This operation pays the old mark value in expectation.
Indeed, after inspecting x let a be the private probability
of finishing. The public decision costs mutual information
with the updated list. This is bounded above by the mean
binary divergence to reference ell. The resulting depth
less that cost is bounded below on average by the mean of

    a - KL(a || ell) = log(1+ell) if x=1,
                       log(1-ell) if x=0.

For ell=1 use the deterministic case. These quantities
dominate T word by word. In particular we need no positive
waiting value on words where x and a companion are both
defective. Other marks retain their values on each list.

After these decisions give priority to any isolated pair
in the query, requiring a hit at a tested member and giving
its spare the specified Bernoulli law. This uses the depth
and pays its debt exactly. Otherwise use K on a fresh group
with two or more members in the test, then J if two distinct
fresh groups are met, in that priority order. They ignore
all extras. If exactly one fresh position x remains with
no padding, answer negatively and leave a positive pair
of target mu and debt 1+h(mu-1). This gives
2+h(mu-1)-W > .28. For a padded first probe compute the
padding OR privately and apply section 4. With no fresh
position left compute the actual OR, reporting the answer
and earning its contribution to P. Each of these decisions
to use a rule is public. Padding includes deferred companions,
whether already privately inspected or not. One can keep
all labels except publicly fixed goods in the count.

In computing an OR check all values already on the
private list first, then inspect the rest in fixed order,
stopping privately at the first one. Thus if a companion
inspection occurs despite a positive computed OR, a new
one must have been inspected in that same scan.
Previously drawn positions use their stored value.
No outstanding marked x occurs here. A private decision to
skip a position is never announced. For ell=1 on a padded
probe there is no need even to compute the padding OR,
since x is always set to one. In this row both inspections
needed for B must occur in assigned observations.

Three additional nonnegative terms can be retained. All
are expectations over steps reached, using the current
posterior, not one conditioned on later success.

* At a settlement let t be the public probability of
  finishing by that decision. Keep KL(t || ell), by the
  divergence chain rule.
* Also keep log(1+ell) times the private conditional
  probability just before inspection of x that x=1 and
  some companion is defective. This is the excess above
  T on the other positive words.
* At a padded probe keep KL(v || r), where v is the
  public probability of a hit. This is the slack in the
  log prediction below. At deterministic endpoints the
  divergence to the matching point mass is zero.

## 4. Opening laws

Write e for the padding OR. For ell<1 use the following
finite actions and coefficients, with weights k equal to
numbers of defectives. An action on a hit determines the
word to be deferred in section 2.

* Positive answer, word w. Allow all positive words for
  e=1 and only x=1 words for e=0. Coefficient r times
  2^T(w), weight the Hamming weight of w.
* Negative answer, only for e=0. Allow weights one and
  two, each with coefficient 2(1-r). Fix x good and
  keep the isolated pair. The weight choice here is a
  device for specifying its mean, not a bit drawn now.

At tilt z>0 take action probabilities proportional to
coefficient times z^k. Mix two nearby such laws privately
to reach mean mu exactly at each e. On a miss let s be
the conditional probability of weight two in the mixed
law. Store the pair with target 1+s and debt 1+h(s).
No mixture coin or latent weight needs recording. Give
a hit its conditional word law. The only public observation
is the actual answer.

Use the hit prediction r to lower bound minus the public
answer entropy by the expected log prediction. At fixed
old data the resulting surrogate gain including the mark
is one minus W plus the entropy of the action law plus
the expected log coefficient. Indeed the entropy splits
into answer entropy given those data and the two conditional
entropies. The miss has the extra unit in the pair debt,
explaining its factor two. The expected log prediction
is used before conditioning on a future return or stop.

For a single tilt with normalizer Z and mean m the expression
is 1-W+log Z-m log z. Both endpoints used in the test give
at least g, hence so does their mixture by concavity. For
ell=1 set x defective and give bc probabilities a,b',b',v
on 00,01,10,11 with v=.028, b'=(mu-1)/2-v and a=1-2b'-v.
The gain is 1-W+H(bc)+a > .33450.

## 5. Stopping and the last position

Use the stop rule and entropy comparison of Hidden triples
section 6, with a buffer of 100. For precision, an inspection
and the random public decision settling its mark form one
step. An OR scan can use one private inspection at a time,
with deterministic skips, before its final answer step.
Check stopping between steps. If interrupted inside a test,
do not count that depth unless the answer was given. The
old node and all previously given answers still apply.
The stop index including the place in a scan takes O(log n)
bits since there are at most O(n^2) slots. No other scan
progress information is disclosed.

To see why the private list still gives a valid entropy
bound, regard unread labels as blanks. Given the public
path including comparison decisions and the inspected bits,
the scan order, skips and group laws are reconstructible.
Two distinct lists there have disjoint sets of completions.
Indeed replay on a common completion would inspect the same
positions and see the same values, inductively. Old lists
are recoverable after an append by the same replay up to
the previous slot. Thus no entropy of arbitrary private
bookkeeping is counted. The only new randomness on the
list is a value on a physical label. Private scans can be
padded by no-ops to fixed public slots per test.

Every deferred word has full support on the positive
triple or on the face x=1, conditional on inspections.
Its remaining possible weights form an integer interval.
If nonconstant, the target stays a fixed distance from
both endpoints because there are finitely many laws and
partial inspections. The same holds for fresh triples and
isolated pairs. Constant weight here for a deferred word
implies a unique remaining word. Thus before stopping all
local choices lift, and identification cannot occur in
the interior. The discrepancy increments have mean zero
given the private past. They are bounded, with O(n) actual
changes along any path, as each inspection appends a bit
and there are O(n) tests and settlements. Even for the
padded slots the sum of expected squared increments is
therefore O(n). As in Hidden triples the expected absolute
discrepancy and expected residual debt are O(sqrt(n)).
The number of deferred groups with nonconstant remaining
weight is also O(sqrt(n)) in expectation.

Telescope entropy, debt and waiting values. At stop discard
negative marks for free. Marks on nonconstant groups cost
only the error just bounded. For a remaining positive mark
on a constant group the only possible word is 100. With
x unread both b and c must have been inspected, since an
unread companion could be changed to one. This is exactly
the event charged by B. Its cost is at most u. This proves
the stated bound.

Run python -B -m unittest test_last_singleton test_marked_return
test_hidden_triples on one line. The first test brackets mu
using tilts on a millionth grid, checks the gains both by
normalization and direct entropy using the directed intervals
of Exact scores, checks settlement and the last row, and
enumerates exposure orders and supports. These checks do
not certify the global tree argument or bound B.

## 6. Why a frequency bound alone is insufficient

For the .5 row the sufficient .195 fraction in section 1
is false as a universal bound under the terminal hypotheses.
Here is a family with E[B] > .47 m - O(sqrt(m)) and N<=m.
This example concerns the terminal comparison. It is not
a counterexample to any density conjecture.

Take m disjoint known positive triples and 8m exterior
labels, with total floor(mu m). Give the exterior the
point mass on all goods in the comparison, without fixing
them in the logical problem. This has initial discrepancy
less than one. Process triples in order. For each one test
x with a distinct previously unused exterior y. Next test b
and c separately. If both are good skip x, which is forced
by the original triple. Otherwise test x separately if the
first answer was positive. A first miss already fixes x
good. No later test in the tree uses this triple.

Finally identify all exterior labels by testing disjoint
pairs and testing both members separately on each hit.
There are at most floor(mu m)-m exterior defectives.
The tree therefore has height at most 8m+2(mu-1)m < 11m.
Redundant tests are allowed. The example does not require
the tree to be optimal. Every new y is logically available
on the comparison path before stop, since many exterior
labels are unused and the remaining target is interior.
Use the specified queries without any voluntary simplification.

Each reached opening has e=0. Both bracketing laws put
probability greater than .47 on the hit word 100. For the
calculation only, continue the sampling without the exact
total past stop. Each complete block on this word inspects
both companions in singleton tests, with no return to x.
Discarding the interrupted block costs at most one. The
expected number of wholly unstarted triples at stop is
O(sqrt(m)) by the residual debt estimate, since each
still owes W. This gives the stated lower bound on E[B].
The exterior has very low entropy. Its final tests can be
past stop. The earlier singleton observations already give
useful credit, as shown next. Any general argument must use more
than this crude frequency threshold, for example other
gains, a different policy or stronger prefix information.

## 7. Paying a singleton follow-up in full

Here is a different use of the .5 row, including for the
example above. Designate a start publicly before observing
its answer. On a hit wait for a singleton test on either
companion as the first subsequent processing of this triple.
Until then neither companion may be inspected and x may not
be settled. Other operations and posterior updates are
allowed. On a miss there is nothing to wait for.

For designated starts replace g by .046, omit their B
charges entirely, and omit the P term of the singleton
follow-up. Do not take the extra terms of section 3 for
their openings or settlements. Subtract one for each
interruption, including a still waiting hit at stop.
Interrupt before an incompatible move. These choices are
public. On interruption retain the modified rule below and
its remaining ordinary gains, with no B charge for that
start. The example in section 6 needs at most one interruption.

For the proof, keep the draws unchanged. Use the surrogate
of section 4 with opening prediction t=.752 instead of r,
and remove **all** mark credit for this triple. Replacing
T by zero costs at most u on word 100 and costs nothing
else for a lower bound. At a later settlement the depth
less information cost need not be positive on average for
an arbitrary mark law, so for these starts simply omit
the random settlement. Instead inspect x silently when
reached, then process the same query normally on assigned
data. This change applies also after interruption. It
preserves all clauses. Use this modified policy from the
start for the comparison, including the example when
applying this alternative estimate.

Predict a hit on the singleton with probability .211.
Let a be the opening hit probability, f the probability
of a hit with b defective and w the probability of word
100, all given the old list. Symmetry permits c instead
of b. The combined lower bound is

    g + a log(t/r) + (1-a) log((1-t)/(1-r)) - u w
      + a + f log(.211) + (a-f) log(.789) > .046.

The verifier checks both endpoint laws for each e. The
correction is linear in the law, so mixing preserves it.
To justify waiting, store on a hit the conditional mean
of one plus the singleton log prediction under the
deferred word law. This is the same for either companion
and unchanged on each private list until the follow-up.
There the inspection and observation pay it in expectation.
It is at most one, giving the interruption allowance.
Use a single bounded step for this inspection and answer.
No conditioning on eventual success is involved.
