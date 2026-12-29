# A credit for each clean assigned triple

Unreviewed AI-assisted draft. This strengthens section 5 of
[Assigned tail](TAIL_PROJECTION.md). There is no bound on how
often these credits must occur in comparison with the losses.

## Statement and counting convention

Use the same comparison, with the changes below. A clean triple
is a positive clause isolated on three ordinary assigned slots
with no other constraints on them before imposing the total.
At the start mark each clean triple. Mark a newly clean triple
whenever it appears. Keep its mark until used. A discarded
restriction on extra positions does not use a mark.

At a private move count only selected participants. At a real
observation count all participating clean triples. Remove their
marks. If one becomes clean again, including immediately after
a test, mark the new occurrence. Use the same public clause
simplifications as in Assigned tail. An untouched mark persists
since the clauses on that triple are independent of all others
before imposing the count. No action marks a new occurrence
merely because the triple stayed clean without participating.

Let B count marks created, including the initial ones. Use N
for the one-position losses of Shadow on ordinary singleton
padding with t>.665856. Then

    n-T+(3d-n+F)/2+max(-D0,.001 D0)+S+.080 C_full
       + .027 E[B] <= lambda E[N] + O(sqrt(n log(n+2))).    (1)

Retain the convention of Assigned tail when the initial number
of fresh triples is small, with no terminal counts claimed.
Credits of earlier drafts can be kept on operations not spent
here. In particular the same test or projection cannot also
contribute its old gain if used to pay a mark.

## 1. Three clean triples at once

First take the private J or K rule on fresh triples if applicable.
Otherwise, if at least three clean triples are touched, select
three and one tested position of each publicly. Require the OR of
the three selected positions to hit. Ignore all extras, including
any fresh member. Replace the hidden configurations on these
three triples as follows.

Keep each old triple weight exactly. Conditional on those three
weights draw uniformly among all labeled configurations satisfying
the new clause and the old triple positivities. Do not disclose
the weights. This is a new hidden assignment. It need not match
old orientations since the logical family has no other constraints
on these triples. Every new list still has an exact completion,
including after the cutoff. All public restrictions are preserved.

Given weights w_i, at least a fraction

    1 - product (1-w_i/3) >= 19/27

of the product of the three weight classes remains. Indeed this
is the exact fraction by independent uniform orientations.
The old orientation entropy conditional on weights and everything
else was at most the log size of that product. The weights are
recoverable from the new assignment. Thus the gain including
the test is at least 1+log2(19/27) independently of the old law.
This replaces the usual new-assignment entropy calculation on
this step. The change in residual count is zero.

Classify all nine assigned positions as special from then on.
Allow an arbitrary joint base measure on special slots in the
auxiliary process, independent of the ordinary product before
imposing the remaining positive clauses. This suffices for
Shadow. Conditional on the special slots, ordinary bits still
satisfy the increasing-event bound. An isolated ordinary pair
or triple still factors from the rest. At the new move the
three clean triples were independent of the rest in the
auxiliary law. Their new joint measure can therefore be
incorporated into the special base measure. Subsequent
conditioning on public zeros can be absorbed into that measure
when applicable. Leave special positions out of ordinary
projections. The public probability comparison of Assigned
tail applies to the new kernels on complete trajectories
including discarded orientations.

The charge for all omitted contacts on special slots is now
at most lambda/.38 per created special slot, up to the same
error. Each miss in those contacts permanently fixes at least
one such slot good. Newly special slots are never counted
again as newly special. Since

    1 + log2(19/27) - 9 lambda/.38 > 3(.027),

this private move pays for three marks.

## 2. One or two clean triples

Use the prior real rules when no private rule applies. Increase
the cap .04 in g(t) to .09. The proof in Shadow gives this
immediately. In its clipped case the numerator before division
by ln 2 is at least 2(.27)^2-11(.041)^2.

At an assigned-only query let k=1 or 2 count the participating
marks. When two labels from one marked triple are touched,
y<.325 and G(y)>.054. Otherwise a miss leaves k isolated
ordinary pairs. Project them with priority. This can fail
for lack of any good only at the end, costing at most two
credits altogether. As in Assigned tail use the public
probability comparison to count the misses, with expected
charge available G(y)+.055 k y up to the aggregate error.

* For k=1 and y in [.3,.7] this is at least
  .055/2-(.055)^2 ln(2)/8>.027 by completing the square.
  Outside that interval G alone suffices.
* For k=2 use y<.406 since the triples factor in the
  auxiliary law. Below .3 use G alone. Otherwise use
  2(.094)^2/ln 2 + .11(.3) > .054.

At a real test of a fresh member with assigned padding, the
presence of at least one clean triple implies t<.637. This
turn is never omitted for special padding. If two marks are
touched then t<.406, and if two members of a marked triple
are touched then t<.325. The increased cap gives more than
.054 in either case. For just one tested position of one
marked triple, also use its residual pair on a miss. Its
auxiliary miss probability is t S(z)>.58 t for t>0. Thus the
available score is at least

    -lambda + .98 min(.09,(t-t0)^2) + .055(.58)t.

The capped portion suffices alone. The uncapped expression
is decreasing up to .637 and exceeds .027 there.

## 3. Unused marks

The cutoff fixes fresh triples only. Continue through the
assigned tail as before. At identification the real remaining
list is determined by the public past. In the auxiliary law,
each still marked triple is independent of the rest, with
every word probability below .6. Indeed the largest word
mass is at a singleton. The ratio of any other singleton
mass to it is at least (.184/.816)/(.222/.778).

Append the final assigned list to the public record for the
relative entropy comparison only. The same O(log(n+2)) bound
holds by data processing on full trajectories. Conditional on
a real final public history, the relative entropy of that last
point mass from its auxiliary law is at least log2(1/.6)
per unused mark. Hence the expected number of unused marks
is O(log(n+2)). This proves (1).

Run python -B -m unittest test_clean_count test_tail_projection.
The tests check all 27 triples of weights and the numerical
margins, including the special-slot fee. The entropy transfer
and the persistence of the marks are analytic arguments.
