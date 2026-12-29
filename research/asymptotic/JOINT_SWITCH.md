# Paying a switch by drawing the whole triple across three tests

Unreviewed AI-assisted research draft. This bypasses the local
obstruction of [Pair exit](PAIR_EXIT.md) in a particular adaptive
pattern. It changes the draw at the opening, so it cannot be
applied retroactively after observing the first two answers.

## Paid pattern

Start with an ordinary pending positive triple x,b,c in
[Pending](PENDING.md). Inspect deterministic optimal queries of
the public families, skipping forced tests as usual.

1. Test x plus assigned padding R. On a miss contract the
   isolated positive pair b,c and finish this move.
2. On a hit test b plus assigned padding V. On a hit finish.
3. On hit then miss require a test containing x with arbitrary
   extras, or a test of c alone. In the first case take a hit.
   In the second case take a miss.

The roles of b,c can be chosen at step 2. Between 1 and 2 and
between 2 and 3 allow arbitrary intervening tests confined to
the previously assigned list Y. Padding can overlap, and choices
can depend on intervening answers. Fixed goods can be dropped.
Require this pattern throughout the relevant public continuations,
not merely on one observed path. In particular the third query
must actually earn depth. There is no re-optimization after a
private restriction on the triple to obtain a desired query.

The entire move closes the triple with a surplus of at least
.070 bits for every law of Y. In particular no bound on the
posterior forcing probability of the residual pair is needed.

## Joint draw

Given Y, simulate the intervening queries on the putative hit
and hit-miss routes. Their answers depend only on Y there.
Let r,v be the indicators that R,V hit on this list. When v=1
the hit-miss route is unused. All routes needed for the simulation
exist before cutoff. For example x=1,b=0 supports hit-miss
when V misses, independently of the padding of the first query.
Use the spare count slack of Pending for completions.

The following are the allowed encodings at fixed Y.

* First miss. Require r=0 and x=0. Encode b,c by one reserved
  defective and a spare. Use one word of weight one and one of
  weight two. Depth two includes the isolated pair reduction.
  Only the old assigned slots occur in R.
* Hit-hit. Use every labeled positive triple with (r or x)
  and (v or b). Depth two.
* Hit-miss. Require v=0. Use only x=1,b=c=0. This certifies
  the selected answer in step 3. Depth three.

The depths here omit intervening queries. Retain the real public
constraints, including any answered test on x with extras.
If such a hit creates a crossing clause into other components,
restrict publicly on that route to x=1, b=c=0, so the clause
is redundant. The selected word is constant on the route.
For a c miss the same restriction works. No hidden row is
announced. The first miss and hit-hit leave no new crossing
constraints on pending positions.

Predict first miss with probability u=.38, and second miss
given first hit with probability t=.385. Predict the selected
third answer with certainty. Use fair predictions at intervening
tests. The three route factors without intervening tests are
u, (1-u)(1-t), (1-u)t, respectively. These predictions are
public, independent of Y at each fixed history.

For each allowed word of original weight w, route factor f and
listed depth j give it coefficient

    2^(j+1) f p^w q^(3-w).

Here p=(3-sqrt(5))/4 and q=1-p. Let C_w sum the coefficients
at that weight. Draw weight probabilities

    (2-mu+z, mu-1-2z, z),    mu=1/2+4p,

then proportionally to the coefficients within each weight.
Use the following z.

| r | v | z | score exceeds |
|---|---|---|---|
| 0 | 0 | .0304 | .070 |
| 0 | 1 | .0159 | .070 |
| 1 | 0 | .0303 | .070 |
| 1 | 1 | .0215 | .070 |

## Justification

Let A be the actual transcript and Z the appended encoding,
including the route if needed. Given Y each word determines
its transcript. Given the transcript the encoding retains no
extra information beyond the assigned bits and public constants.
In particular there is no hidden orientation on first miss.
Thus the gain is expected earned depth plus

    Ent(Z | Y) - Ent(A) - W,

where W=-mu log2 p-(3-mu) log2 q-1. As in
[Switch exit](SWITCH_EXIT.md), lower bound minus transcript
entropy by expected log predicted probability. The predictions
give a prefix code probability bound by the public decision tree,
even with variable numbers of intervening tests. Each intervening
test cancels one fair prediction. At fixed Y the resulting score
is sum_w mass_w log2(C_w/mass_w), as checked in the table.
The extra unit in the exponent is the old triple price.

Use one stopped martingale step for the whole draw. Its original
weight has mean mu given the incoming hidden data. No conditional
mean constraint at either intermediate answer is needed. Even
with intervening tests only three unassigned positions change,
so the starting cutoff slack suffices throughout. Every chosen
assignment admits a completion, and the remaining intervals and
targets of other components stay unchanged. Intervening queries
consume ordinary depth and cannot extend the total depth budget.
Count the gain once in place of the opening and all included
steps. In particular do not apply the separate pair exit as well.

## Padded third test

Also allow c plus assigned padding W3 at step 3. Choose one
public prediction of hit or miss there, possibly depending on
the public path. Predict miss only if W3 certainly misses on
the relevant lists. In that case use the original word. For a
predicted hit use the original word when W3 hits. When it misses
use c=1,b=0 and x=1-r. The actual positive clause is retained,
with all its positions now assigned. Do not reveal the chosen
word on this route. At r=1 this just replaces one weight-one
word by another. At r=v=0 with W3 missing and hit predicted
the hit-miss word has changed to weight two. In this exceptional
row use z=.0078 and the score exceeds -.652.

Let e be the probability of this exceptional row over **incoming**
Y, evaluating W3 along the simulated hit-miss route. It is not
a posterior after sampling the triple. The gain is at least

    .070 - .722 e.

Thus e<=.096 suffices. The test containing x still uses the
original constant word. These conditions do not cover arbitrary
mixed queries, intervening work on other pending groups, or
switches following an unrestricted sequence of pivot repeats.

Run python -B -m unittest test_joint_switch test_switch_exit test_pair_exit.
The tests enumerate the encodings, bound the table by directed
logarithms, and check the sufficient threshold. They do not
certify the adaptive argument or force the pattern.
