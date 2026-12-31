# Defective witnesses for mixed returns

Unreviewed AI-assisted research draft. This strengthens
[Local cuts](LOCAL_CUTS.md), using its state and path lifting.
The asymptotic conjecture remains open.

## Statement

For all sufficiently large S, if a tree identifying d defectives
among 3d items has height at most 3d-S, then on one input it
has at least 1.19 S opening-return pairs as in Local cuts.
All test indices are distinct. Both tests hit. The opening
contains a selected positive triple and the later return takes
one member and at least one outside label. No intervening miss
touches the triple.

Moreover, in chronological order of the returns, each return
contains a defective absent from all later selected returns.
Thus the return pools restricted to these defective columns
form an upper triangular incidence matrix with unit diagonal.
The witness may be outside its assigned triple. We do not
assert disjoint triples or first contacts.

## Strengthening the continuation score

In [Slot mass](SLOT_MASS.md) section 1 require the unique
queried member of each assigned marked triple to be defective
and absent from all later assigned queries. Retain the earlier
contact conditions. The same score inequality holds.

Here are the details where the input matters. In the isolated
pair projection outside the marks, trim terminal suffixes only.
On a path avoiding the pair both its members must be defective
by symmetry. A single leaf is impossible by exchange with a
good. Otherwise take any sibling input at the last query.
It has an exterior defective z absent on the avoiding path,
since total weight is fixed. Add z and remove one pair member.
This preserves all previous answers (both paths avoided z on
earlier misses) and all positive constraints. A final hit
would still hit, contradicting identification. For a final
miss the exchanged word must go to the hit sibling, since it
cannot reach the original leaf. The sibling is internal,
since a second leaf avoiding the pair would also have both
members defective. Follow the exchanged word there. Every
previously assigned witness remains defective, and no match
used the final miss. Thus we gain a full test without losing
any score, even for a fractional matching credit.

On touching paths the skipped hits in pair projection contain
an outside fixed defective. They preserve earlier-contact
eligibility and are left unassigned. The projected matching
lifts with its marked labels unchanged. This proves the same
one-unit reduction in maximum score. In the mixed-hit induction
step fix the queried marked member defective and skip every
later query containing it. This gives the required order,
and the skipped hits again have an outside label for all
remaining marks. A hit taking two members of a retired triple
also has an outside label for any other touched mark. Exterior
splits and singleton misses leave the surviving marks unchanged.
The mass recurrence, base cases and entropy estimate therefore
apply without changing their constants.

## A cut for all isolated fractions

Run Local cuts on completed moves, keeping the stops m>=2.5S
and G>=4K but changing the row stop to

    t >= 1.266 K - .2915 G.

Here K,G are residual defectives and goods, t counts triples
and links, m counts charged links. The previous bounded
overshoot and feasibility arguments still work since now
t<=.683K+O(1), G>=2K-4 and before stopping
3.601K>=.0025S-O(1). The separate upper-boundary contradiction
in [Layer transfer](LAYER_TRANSFER.md) still applies because
at R=G/K=4 the threshold is unchanged and t/K<=.10+o(1).
For a smaller row fraction interpolate with the empty family
at fixed R=4, where 5H(1/5)>3.601.

At the row stop put c=1.266-.2915R, B=b/t for b isolated
triples, W=S-.399m. Use P=.27 and gamma=.30. Binary entropy
satisfies 2H(P/2)-H(P)>.30. In the slot sum use just r
nearest Pb, with unit slot mass when b=0. The exterior has
defective and good counts per K, up to bounded rounding
in the counts,

    D=1-cB(1+P),    E=R-cB(2-P).

The number of defectives beyond one per exterior row is at
least (1-.683*1.27)K-O(1). Projection removes a higher
defective fraction than the initial density, up to rounding.
Thus the mode interval of Layer transfer lies within [.01,.4]
for large K.

Write L(p) for the actual nonisolated charge per row at p
(zero contribution for B=1). Throughout this interval we
have, in bits,

    -D log p - E log(1-p) + c[(1-B)L(p)+B(3+H(P))]
       > 2.399+.3005R+c[.260B+.00025(1-B)].

The accompanying rational certificate checks R=2,4 and B=0,1
by subdivision into 600 intervals. More precisely on [l,h]
use -log h, -log(1-l) and the Layer transfer lower bound at l respectively, bounding the
actual product probability by its value at l as in Layer
transfer. This suffices for the comparison with the actual
row charge, without assuming the lower bound is increasing. The endpoint
checks extend by separate affinity. The slot estimate loses
O(log(b+2)) by the strict entropy gap. Counting the exterior
loses O(log K). The term 3b combines 2b from the score and
b from moving the isolated rows out of the height budget.

Comparing with the height budget 2.399K+.3005G-t-W+O(1)
now gives a continuation with

    .70 J >= W + .260 b + .00025(t-b) - O(log K).

Since t>=.10K-O(1) and K tends to infinity with S, absorb
the error into .00025t. Using J<=b gives W<=.44025 J.
At the charge stop use J=0 and no continuation estimate.

## Counting prefix returns

For each occurrence v deleted by the stop let k_v count
its live incident links just before its deletion move,
before any erasures in that move. Then

    sum_v min(2,k_v) >= m.

Indeed every charged link has a deleted endpoint. When all
deleted degrees are at most two, assign each charge to one
such endpoint. Degree three leaves no private or shared
nonport label. Such a root can be deleted only by querying
a port, with at most one charge after the waiver.

For each deleted occurrence select min(2,k_v) different
then-live ports. Trace each slot to its first link creation
in that occurrence, even if this was an earlier link.
These first links have all been destroyed by the stop.
By Local cuts section 4 each incidence gives an actual
mixed return. No link uses two slots of the same occurrence.
The bipartite graph on deleted occurrences and first link
creations thus has at least m edges and maximum degree two
on both sides.

Reserve the J survivor returns first, using the first link
of each matched survivor ever linked before the cut and
its continuation assignment otherwise. These are distinct
as in Local cuts. Each reserved link has a surviving endpoint
and removes at most one graph edge. Alternating edges on
paths and even cycles match at least half the remaining
edges. The total number M of selected pairs satisfies

    M >= max(J,(m+J)/2).

## Ordering the witnesses on lifting

Every selected prefix return is a destroyed link. Designate
the endpoint fixed defective upon erasure. For a projected
pair this means the endpoint fixed at first touch, choosing
the added defective in the no-touch lift. For a four-cycle
the two opposite fixed defectives cover the link in exactly
one endpoint, also choosing an opposite pair on an untouched
lift. These choices are made along the final lifted path.

While the link is live neither port can participate in another
link creation, by priority of the port rule. After erasure
the fixed endpoint is unavailable to later retained queries.
In a delayed projection neither candidate is used before
first touch, that touch is skipped, and later tests containing
the fixed defective are skipped too. This argument lifts
through earlier projections because the possible name sets
of distinct positions are disjoint and a queried position
has its physical name resolved at that query. Restored good
padding cannot contain the witness. Inserted hits are never
selected as later returns. Thus each such witness is absent
from all later selected returns, including retained continuation
assignments. For those assignments only never-linked survivors
are used, with original names, so the continuation ordering
proved above suffices. The opening and intervening-miss
properties follow from Local cuts section 4.

At the charge stop M>=1.25S. Otherwise

    S <= .399m + .44025J <= .798M + .04125J <= .83925M.

Since 1.19 times .83925 is less than one, the result follows.
In particular the number of distinct defective witnesses
exceeds the proposed saving. This does not bound how much
the strategy can save per witness. Even a linear number of
such returns is compatible with the available d defectives.

Run python -B -m unittest test_return_witness. Besides the
interval check, the tests enumerate degree-two incidence
graphs through four vertices per side with reservations,
and search for violations of the ordered score on splitting
trees through six labels without exterior constraints.
These checks do not verify the general lifting argument.
