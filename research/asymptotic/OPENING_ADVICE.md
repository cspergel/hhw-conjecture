# Counting positive openings by exceptional test indices

Unreviewed AI-assisted research draft. This extends
[Trimmed pairs](TRIMMED_PAIRS.md) to arbitrary disjoint
openings. The positive count needs no bound on entropy
slack, uncovered goods or the number of initial clauses.
A deduction about negative tests still uses entropy slack.

## 1. Finite statement

Use a uniform fixed-size virtual word D satisfying initial
positive clauses, then a uniform fixed-size subset Y of
its complement. The tree identifies D union Y and has
height H. It may also have to identify other inputs.
Include initial clauses and positive tests in one list,
using their actual defective incidences. Let C* be its
length minus the number of distinct sole witnesses.
Thus a multi-defective row or any protection of the
same item after its first sole row adds one.

Choose openings by any public rule as before. Their
reduced pools have size at least two and are disjoint
across all openings, including misses. Let h count the
positive openings. With A_s=sum_{i=0}^{min(s,H)} binom(H,i),

    Pr[C*<=s and h>s+log2(A_s/eta)] <= eta.                 (1)

Here s is any nonnegative integer and 0<eta<1.

## 2. Encoding a path

For each tracked opening keep a live set, initially the
whole reduced pool. It contains exactly one actual
defective. Store the following exceptional test indices.

* Skip a positive opening with several defectives. For a
  positive single, try deleting all opening members from
  every earlier stored clause that contains some but not
  all of them. If any clause would become false, skip
  this opening too and make no deletions. Record every
  skip. Otherwise perform the deletions permanently and
  track the opening. Store the new positive clause in
  either case. Initial clauses are evaluated on D, all
  test clauses on D union Y.
* At a test partially meeting one or more live sets, if
  it tests the defective in any partially met set, record
  this test and ignore the hit as a constraint. Leave the
  sets unchanged. Otherwise all partially tested members
  are good. Delete them from their live sets and require
  them good privately, even on a positive answer. Record
  no exception. At a nonignored test enforce the actual
  answer and store any new hit. A whole live set can
  force a hit without being partially met.

Openings cannot partially meet earlier live sets. Thus the
public history and one set of indices distinguish the
two instructions. A live member cannot be earlier miss
padding. Initial clauses and nonignored hits each keep
one descendant, with no deleted names restored.

Every exception has a distinct charge in C*. An ignored
hit is multi or repeats its opening protection. A skipped
multi pays for itself. For a blocked single, one earlier
descendant has its only witness in the new opening.
That witness is frozen by skipping and cannot be deleted
later. Hence this descendant cannot block again. Its
original actual row either was multi, paying itself, or
protected that same witness, so the new opening pays as
a repeat. An ignored hit was never stored. A skipped
multi opening cannot be a blocker since all its defective
labels are permanently used and cannot be trimmed. This
proves the count even for a virtual blocking clause:
its D witness is also an actual defective.

## 3. A mass estimate for one advice set

Fix the exceptional indices in advance. Drop inconsistent
public instructions. Do not require proof that a skip
was necessary or an ignored hit contained a particular
witness. At an ignored hit send all incoming mass down
the hit child with no new constraint. At a skipped opening
just require the hit. At a nonskipped positive opening
retain only singles passing the trimming rule. Elsewhere
follow the rules above. A missed opening always takes
the ordinary negative restriction.

At each ordinary partial contact multiply the retained
mass by the product of old live sizes divided by new live
sizes for the affected sets. Total outgoing mass does
not increase. Indeed the current measure on latent words
is invariant under independent permutations within each
live set. The single location in each is uniform and
these locations are independent. The probability of all
the private good requirements is exactly the reciprocal
of the multiplier, before splitting on the public answer.

For the invariance, all enforced clauses contain a whole
live set or none of it. This holds at birth by trimming.
Later partial contacts either impose no constraint or
shrink the set before the new clause is stored. Private
good positions are outside current live sets. A new
opening cannot reuse them. The original equal weights
on latent pairs persist up to path-dependent multipliers.
Earlier tests of whether trimming succeeded impose no
extra restriction, since each final descendant implies
all earlier versions. The fixed indices remove any need
to condition on why an exception occurred.

The product along a path telescopes to the product of
opening size divided by final live size over tracked
openings. Each live set ending at size one supplies a
factor at least two. Each set ending larger needs a
distinct ignored hit in which its defective is sole.
Otherwise move that defective, preserving its latent
membership in D or Y, to another live member. Every
enforced clause and miss persists, and the ignored hits
would persist too. This contradicts identification.
A sole hit can account for only one such set.

Thus on genuine paths with C*<=s at least h-s tracked
openings end at size one. For each fixed advice set the
total weighted mass is at most one. Summing over at most
A_s advice sets gives (1).

## 4. Consequences and limits

If H=O(N) and s=o(N), linear positive counts on C*<=s
are exponentially unlikely. If also H+log2 pmax=o(N)
for the largest actual atom pmax, fair answer strings
give h=n/2+o(N) in probability for n openings. Indeed
the centered hit count at predictable opening times has
exponential tails at every fixed linear deviation under
fair answers by the bounded increment inequality. Transfer
to actual leaves costs at most 2^H pmax. Hence the
total opening count is sublinear on that event, in the
sense of [Trimmed pairs](TRIMMED_PAIRS.md).

Greedily take every reduced pool of width 2 through W
disjoint from all previously taken pools. Their union
meets every such pool. Reduced misses are disjoint,
so at most W n misses have these widths. This handles
arbitrary overlap when the two slack conditions hold.

In the ordinary suffix of [Reserved replay](RESERVED_REPLAY.md)
the earlier row sources give a way of interpreting C*.
Keep a distinct unused hit index for each live marked or
exterior clause, whose original pool contains that clause.
At the cut use the row openings. A new exterior hit gives
its own index, a miss shortens clauses and deleting a
clause releases its index. A wide retirement keeps the
old opening and adds the new hit for its new clause.
A two-mark retirement similarly retains both openings and
adds one index. At a marked miss the spent opening is
no longer live. Assigned double hits are spent separately.
Thus at ordinary entry the surviving row indices and the
ordinary test hits are disjoint from the groups used in
Paid misses (4).

Under lifting, inserted hits use separate indices. An
untouched-pair exchange cannot remove a defective in a
surviving support. A clause predating the projection
avoids the isolated pair, and a later clause using the
released slot would require a touch. The same holds for
ordinary hit supports. Enlarging each nonempty defective
incidence set can only lose sole witnesses. Consequently
this group adds at least C* to the excess-hit bound, so

    R+u+N_designated >= S+M+C*-2.

Do not add [Inspection](RESERVE_INSPECTION.md)'s suffix
multi-hit estimate again. Those hits already enter C*.
The inequality does not force C* to be small or give
near-entropy height. The asymptotic conjecture remains open.

Run python -B -m unittest test_opening_advice. The tests
check finite cases, not the lifting or limiting arguments.
