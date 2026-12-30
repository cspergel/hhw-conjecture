# Adaptive blocks that consume pending triples

Unreviewed AI-assisted research draft. This extends the
[conditional entropy comparison](FIBRE_KRAFT.md) to blocks
in which the set of assigned labels changes. It uses the
targets and debts of [Two originals](TWO_ORIGINALS.md).
The asymptotic conjecture remains open.

## 1. A test for a block

Look ahead in the actual decision tree before committing to
the block. Choose the plan from the public history. It may
depend on answers as they arrive, never on private values.
Use identical plans at a common public prefix. A node can
stop, spend a real test, or assign a group silently. The
moves below never erase an old assignment. They may draw
new ones. There is no reoptimization, report or change of
plan inside the block. At a stop resolve all outstanding
marks as specified below. Resume the usual comparison on
the restricted family.

Give a stop value 1. At an ordinary assigned observation use
the average of the two child values. At a one-child step
multiply the child value by the indicated factor. These
operations run backwards up the plan. An impossible branch
can simply be given value 1 with no further action. A value
C at the start earns at least -log2 C bits, in place of
all other credits and charges for the processed operations.
In particular C <= 1 suffices. The averages are arithmetic,
not assumptions on the actual distribution of answers.

Each observation is a test of already assigned labels,
including ones assigned earlier in the block. To avoid
changes to other pending states, exclude any current partner
of a retained group from observations. One may first assign
the corresponding ordinary group. A guaranteed hit on a
subset can ignore arbitrary extras including pending members
and partners, recording only that subset. Double groups need
not change. Use actual tests only. In particular, a forced
test counts only if present in the original tree.

| Step | Factor |
|---|---:|
| Silently assign a fresh triple | 1.069 |
| Silently assign an ordinary waiting triple | 1.160 |
| Mark a fresh member at a test containing it, taking a hit | 1.342 |
| Mark the original x of an ordinary waiting triple at a test containing x, taking a hit | 1.391 |
| Real test containing an already fixed defective | .500 |
| Resolve a fresh mark by a singleton companion test | .613 |
| Resolve a waiting mark by a singleton companion test | .653 |
| Resolve a fresh mark by testing just its two companions, ending the block | .910 |

A mark fixes the named member x defective, removing the
positive triple and satisfying any old x OR y. No partner
value changes. Its companions b,c remain undrawn and
unconstrained until resolution. A mark is local to this
block. Use one of the special resolution rows only while
both companions are undrawn. Otherwise use the default
resolution before their first observation, or at stop,
with factor 1. A hit guaranteed on a different subset can
ignore them. The fixed x can still pay any actual later
test containing x. A test used to mark x cannot also take
the .500 factor. Each triple is consumed just once.

## 2. Laws and entropy

Write h for binary entropy in bits, p=(3-sqrt(5))/4,
mu=1/2+4p, W=-mu log2 p-(3-mu) log2(1-p)-1.
For an ordinary waiting triple with its old partner defective
use target and debt (1.335,2.78), otherwise (1.42,1.452)
with x required defective. Use (mu,W) for fresh. Denote
the chosen target and debt by m,w and put s=m-1.

For silent fresh assignment, choose weights 1,2,3 with
probabilities 2-m+t, m-1-2t, t at t=.021. Use the same
law at t=.033 for waiting with defective partner. At each
weight use uniform words. At waiting with good partner
take x defective and two independent .21 bits. The factor
covers 2^(w minus entropy of the draw).

For a mark, set x defective and defer the draw of b,c.
Default resolution uses independent Bernoulli(s/2) bits.
With a singleton companion query, instead fix the tested
companion good, take the miss and draw the other at s.
The two costs including the mark test, in bits, are

    w-1-2h(s/2)       default,
    w-2-h(s)          singleton.

The factors for the mark and for the product of mark and
singleton respectively dominate two raised to these costs
for each possible old state. This is a comparison of the
products: in the waiting case do not apply the singleton
factor to a separately optimized price for a known state.
No new answer entropy is needed for these one-child tests.

For a fresh mark with both companions tested together,
choose 00 with probability 1-s, and 01 or 10 with probability
s/2 each. The draw has entropy h(s)+s. Its terminal answer
costs at most h(s) bits since the fresh s is fixed, so the
combined cost is w-2-s. Collapse this terminal pair test
to one edge of the plan, accounting for its answer separately.
No further moves may depend on that answer inside the block.

Throughout, all draws have the stated laws conditional on
the entire earlier private record. In particular a delayed
pair has expected weight s even when other groups have been
processed before it. The choice of when to draw a pair
cannot depend on its undrawn bits.

## 3. Why adaptive averaging works

Let Y be the incoming hidden list, T the path of ordinary
observations, and J the extra terminal pair answer if any.
Include fixed labels and keep identities when appending
new bits. The full old list and ordered draws recover the
new list and transcript. Conversely those two outputs
recover the old list and the draws, since the public path
identifies the groups, their order and any deferred pairs.
No random auxiliary coin is needed beyond the draws.
Consequently

    H(new list | T,J) - H(Y)
       = E[sum of conditional draw entropies] - H(T) - H(J|T).

This is the chain rule, padding shorter lists of draws with
deterministic symbols. It includes information about the old
list disclosed by a test of newly assigned labels. There is
no independence assumption on the old partner states.

For an ordinary path t let v_t be the product of its
one-child factors times 2^(-number of ordinary tests).
Then C=sum v_t by the backwards recursion. By section 2
and the entropy identity, expected depth plus assigned
entropy change less the debt removed is at least

    E[-log2 v_T] - H(T)
      = -log2 C + KL_2(law(T) || v/C).

For impossible paths include zero actual probability.
This argument allows the number and identities of newly
drawn groups to differ between paths. It also allows a
whole path to have product of one-child factors above one.
One must choose the plan at the start, not take a minimum
of the observed path charges afterwards.

## 4. Consequences

* **One shared return.** Mark two different triples at
  separate queries. On the resulting hit-hit branch let
  the next test contain either marked original. The whole
  block costs at most 1.391^2/2 < .968, even for two
  waiting originals. With two fresh groups the value is
  below .901. Extras on all three hits are unrestricted.
  It is enough that the real third test exists on this
  branch. No third test is needed on other branches.
* **All six charged types under a continuation condition.**
  Silently assign just the one or two waiting groups of
  a charged test in Two originals, then observe that test.
  With one group, suppose on just one answer the next
  test can mark a fresh member and on that hit the next
  test includes the mark. Stop on the other answer. The
  value is 1.160(1+1.342/2)/2 < .970. With two groups,
  require two successive such fresh mark and repeat
  sequences on one answer. The value is at most
  1.160^2(1+(1.342/2)^2)/2 < .976. These consume the
  indicated follow-up tests too. They are not credits
  to spend on a second block.
* **An escape is allowed.** Mark a waiting original and
  make three assigned observations. Of the eight answer
  strings let three lead to a test containing x, four
  to a singleton companion, and one to an immediate stop.
  The value is 1.391(3/2+4(.653)+1)/8 < .890.
  In the stop cell the mark by itself can lose. No claim
  of equal actual cell probabilities is needed.
* **Other groups between probes.** After a fresh mark
  silently assign and observe up to five other fresh
  triples, one per observation, then use a real test
  containing the mark. The value is at most
  1.342(1.069)^5/2 < 1. At six the displayed sufficient
  bound exceeds one. This is no obstruction to other
  plans. Arbitrary ordinary observations can be inserted
  if the continuation bound holds on both answers.

## 5. Exact count and length

In the comparison with a single common total, allow at
most B=ceil(n^(2/3)) newly consumed groups on any path
in a block. There is no additional length limit on assigned
observations beyond the actual remaining tree height.
Use a public stop buffer enlarged by 6B plus the previous
constant at both ends of the feasible weight interval.
A path changes at most 3B bits of pending inventory. For
each old hidden record, untouched groups retain their
intervals of feasible weights. The extra buffer therefore
suffices for all sampled completions. Marked pairs can be
completed first when checking a partial path. Assigned
observations in the block keep the same record.

Here is the accounting for the growing buffer under the
earlier [public mean](PUBLIC_MEAN.md) hypotheses. Treat a
whole block as one public step. Its weight discrepancy
increment is the sum, over groups, of target minus actual
weight. Count each difference at its draw, including the
deterministic one at a mark with the deferred pair draw.
Each difference is bounded by three and has mean zero
given the full private past just before the draw. Across
the entire comparison these draws contribute O(n) total
second moment by martingale orthogonality, since each
consumes a triple and the earlier policies make only O(n)
group changes. Zero padding after stopping is harmless.

For all other public steps retain the earlier bounded
increment report argument, using zero as their increment
on the new blocks. Report only those other increments,
not the new block sums. Their public conditional means
remain zero with the updated posteriors. The old reports
and errors still give O(n^(2/3)) expected absolute drift.
Add the new O(sqrt(n)) contribution by the triangle
inequality. The stop sequence still costs O(log n), and
a buffer O(B) leaves O(B + expected absolute drift) expected
pending positions by the same uniform interior margins.
Hence the previous O(n^(2/3)) error order is unchanged.
This is a conditional extension of that transfer, not a
new proof of the prefix or terminal lemmas.

## 6. Checks and limits

Run python -B -m unittest test_pending_kraft test_fibre_kraft.
The tests check the rates by rational logarithm enclosures,
the examples, the entropy inequality on small binary laws,
and legal OR histories at small fixed weights. They do
not imply that an optimal tree has those histories.

The research directory pins Lean 4.37.1 independently of
the published formal/lean-toolchain. From this directory
put the current directory on LEAN_PATH, then run

    lean -o FibreKraft.olean FibreKraft.lean
    lean PendingKraft.lean

[PendingKraft.lean](PendingKraft.lean) proves that the
recursion equals its sum of integer path weights, applies
the previous finite product theorem to encoded transcript
frequencies and checks the displayed schedule pass/fail
examples. For height h the denominator is 1000^h. A branch
edge contributes 500/1000, and a one-child step k/1000.
A terminal row with probability p and path weight v has
entries representing v/p times a common positive scale.
The product bound is the rational form of nonnegative
expected -log2(v/p) when the plan passes. Lean does not
check the law-to-entropy translation, admissibility of
the OR plans, transcendental rates or the transfer to
the exact count. These remain separate arguments.

This criterion is optional. It does not require all
strategies to exhibit repeated positions. Returning to
distinct companions with independent padding can avoid
the cheap branches above. The global frequency problem
is still open.
