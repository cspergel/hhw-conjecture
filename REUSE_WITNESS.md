# What has to happen between two uses of the same padding bit?

**Unreviewed research draft.** This is a local result for the public
comparison experiment of [CHOICE section 4](CHOICE.md). It extends
that count to repeated assignments of one kind. It gives no bound
for an arbitrary fixed-weight law or for high fallback.

## A testable necessary condition

Take an ordinary attempt whose only padding is one live bit u.
The other tested bit i belongs to a fresh M with clauses xab and xy,
and is a wing a or pendant y. On a miss u disappears. On a hit,
wait until just before the next ordinary attempt padded by u,
possibly with additional padding. Work on this fixed public history.
Use the following explicit hypotheses.

* Flipping u from zero to one with all other labels held fixed
  preserves admissibility and multiplies mass by at least r. For
  a surviving free Gibbs bit use r = .235. For a general live bit
  use r = .147/.853 when the [MASKS](MASKS.md) flip guarantee holds.
* For the statement about intervening observations, M retains its
  original Gibbs factor. On setting u to one, if no observation
  has separately constrained M, the M factor is independent of
  the remaining restrictions. This holds for ordinary OR transcripts
  when every intervening observation touching M also contains u.
  Treat a private subtest, change of law, or other disclosure that
  breaks that factorization as a separate contact. Do not assume
  this property for a projected replacement bit.

Let q be the current public probability that u is zero. The first
hit implies i is one whenever u is zero. The flip maps those
configurations injectively into configurations with u and i both
one. Consequently

$$
 P(i=1\mid u=1,\text{history})\ge r q/(1-q).
$$

For a Gibbs bit, the next wing attempt requires q greater than
.639 and the next pendant attempt requires q greater than .739,
by [RENEWAL](RENEWAL.md). Thus the left side must exceed .415
or .665 respectively. In the absence of a separate contact the
left side is its initial probability, below .270 for a wing and
.367 for a pendant. **Every such reuse of a Gibbs bit requires
a separate contact with the previous recipient block.** Repeated
positive tests containing u cannot alone do this.

More generally if the first recipient has zero probability m,
absence of a separate contact gives

$$q\le (1-m)/(r+1-m).$$

At the general flip floor this is below .610 after a wing and
.681 after a pendant. Only pendant followed by wing escapes.
The argument allows arbitrary intervening evidence on other blocks.
It does not require a bound on the number of tests between uses.

## Counting repeated children

Retain CHOICE's predictable assignments, protections and transfer
assumptions. Allow repeated ordinary children of a live free source
when each preceding assignment of that bit used it as sole padding
and the above hypotheses hold. Other rules are unchanged. Assign
each child at most once. Let D count assignments after the first
per such source. For each extra child mark the first separate
contact since the preceding assignment. Count contacts by recipient
block incidence, not by query. Let I count all such incidences on
these singleton-padded recipients before their source disappears
or the window ends. Each preceding assignment has a distinct fresh
recipient, so the marks are distinct and D <= I pathwise. The
argument does not charge multiple preceding assignments to one
incidence. A query can supply many incidences.

Write E for the remaining exceptions, including discharges Q,
and J for ordinary weight as in CHOICE. Discard extra assignments,
keeping the first by the same predictable rule. The old exception
count is E + D. Hence, with expectations throughout,

$$1.097(E+I)\ge .007J+.876Q-o(H).$$

In particular under the same low-fallback hypotheses, either
exceptions or separate contacts must be numerous, with their
expected sum exceeding .000370 H for sufficiently large H.
This is a necessary condition. It does not bound I from above.
For a first implementation one can count every intervening
retained test of the recipient that omits u and every exceptional
law change as an incidence, even if it conveyed no useful evidence.

## Counterexamples to stronger local versions

* With an independent old bit of zero probability .835, the general
  flip bound holds. A pendant hit leaves enough probability for a
  wing attempt immediately. Both probabilities meet the ordinary
  numerical windows. This does not assert reachability by the
  rolling policy.
* With zero probability .66 a wing attempt fits. Revealing that
  wing positive separately restores .66, so a second wing fits.
* Two independent padding bits with zero probability .8 each
  suffice for a wing attempt. Reveal the companion positive.
  With a new independent companion the original bit works again
  without any new contact with the recipient. This is why the
  singleton hypothesis is on the preceding assignment.

[Exact tests](test_reuse_witness.py) check thresholds, extra ORs,
and these local examples. Run python -B -m unittest test_reuse_witness.
The main missing estimate is how many separate contacts can occur
cheaply, especially when pooled. Multiple uses of hit blocks and
the rolling fallback regime remain open.
