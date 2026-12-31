# Simultaneous swaps sharing a replacement item

Unreviewed AI-assisted research draft. This extends the prefix
argument in [Last swap](LAST_SWAP.md). It gives a cost even
when different defectives use the same good as a replacement.
The asymptotic conjecture remains open.

## Prefix inequality

Consider a feasible prefix of t tests in an identifying OR
tree of height T, and one compatible set D of d defectives.
Call x in D movable if some good z can replace it without
changing any answer so far. Equivalently z is uncovered by
misses and belongs to every hit in which x is the only
defective. Let a count movable defectives, f count hits
containing at least two defectives. Then

    T - t >= a - 7f/9.                                      (1)

Write m for misses, r for defectives without any sole hit,
and l for the number of sole hits beyond the first for
their respective defectives. When at least one good remains
uncovered, a=r+B where B counts movable defectives with
at least one sole hit. Thus

    T >= m + d + l + B + 2f/9.                              (2)

Indeed t=m+d-r+l+f. The bound holds for each prefix
separately. One cannot add the gains at different prefixes.
For r>0 and s uncovered goods the single-swap bound also
gives T>=m+d+l+f+floor(log2 s). Thus (2) improves it
when B>7f/9+floor(log2 s). It can also apply when r=0.

Example: suppose each of d defectives has a sole hit that
also contains the same uncovered good z, and other hits
contain multiple defectives. If all sole hits contain z,
the entire one-good search on d+1 labels survives. Our
construction below actually obtains T>=t+d in this case
before paying for any conflicts.

## From alternatives to groups

Choose one legal replacement z(x) per movable x. Form a
group for each used good z consisting of z and all x
assigned to it. Allow exactly one good in each group,
independently for now. The original good is the base
option. Changing to option x means replacing x by z.
All misses and all sole hits persist under these changes.

For each multi-defective hit, it suffices for at least one
original defective in it to stay defective. Ignore the hit
if one such item is immovable, or two belong to one group.
Otherwise choose any two of its original defectives and
forbid choosing their two options together. This only
restricts the continuation family. There are at most f
forbidden pairs. The base option of each group is never
in a forbidden pair.

We prove the following general statement for this model.
For groups of sizes s_i put N=sum(s_i-1). With p forbidden
pairs between groups, the remaining depth is at least

    N - 7p/9.                                               (3)

This implies (1) since N=a. Tests may mix groups freely.
An item in a group tests positive unless it is the good
option chosen in that group. All items outside are fixed.

If one option occurs in two or more pairs, delete it as a
possible good, making that item defective. This costs one
unit of N and removes at least two pairs. Hence it suffices
by induction to prove (3) when the pairs form a matching
on **items**. They may still have arbitrary degree and
parallel edges on **groups**.

## A bound for many conflicts

Let n count groups incident to an edge. We first prove
depth at least N-n. Isolated groups can be charged their
full s_i-1 by first-touch deletion: when touched with at
least two options remaining, fix one queried option
defective, take the hit and remove that option. No such
test needs to be answered by other groups.

For nonisolated groups keep at least two options in each
active group. The potential is the sum of size minus two
over active groups, using current sizes. Frozen choices
remain compatible with every remaining option. Any such
state can be completed, and if any active group remains
there are two completions. To see this restrict each to
any two options and discard edges using other options.
The resulting conflict multigraph has degree at most two.
On each path or cycle choose the option pointing along
one consistent direction. At the outgoing end of a path
choose the option unused by the path. The two directions
differ at every vertex and neither violates an edge. This
also works for a two-edge cycle and for an isolated vertex
with two unconstrained options.

A query touching an available option in a group of size at
least three can hit by deleting the queried option, lowering
potential by one. Otherwise if it touches a binary group,
take the component of that group in the binary induced
multigraph. Choose the direction making one queried option
defective and freeze the component. On a cycle no conflict
can point out. On a path only the outgoing end can choose
an option conflicting with a larger group. This includes
a one-vertex path. Delete that one conflicting option if
necessary. The larger group still has at least two choices.
Thus the potential drops by at most one and the answer is
a hit. Tests on fixed items alone cannot decrease it.
Identification requires zero potential. This proves N-n.

## A bound from stars

Take an inclusion-minimal edge cover on the n nonisolated
groups. It is a spanning star forest, since an edge with
both ends of degree at least two in the cover could be
removed. For each omitted edge fix one endpoint item
defective. Each omission loses one unit of N at most.
It cannot affect any retained edge because the original
conflicts matched distinct items.

It suffices to treat each remaining group with exactly its
incident options plus one spare. Every surplus option gives
one additional test of depth. Here is the simulation detail.
While there is a group with surplus, at any query touching
an available option there, take a hit and discard that
option. If it carried a conflict, transfer the conflict to
a spare, a further restriction. There were at least two
spares. This corresponds to embedding the group of minimal
size by keeping the original position of each incident
option until it is discarded, and then naming it by the
replacement spare. Previous skipped queries already hit
a permanently discarded item. No previously simulated test
could distinguish remaining options of a group still in
surplus. More explicitly, simulate the minimal problem,
deferring its labeling in each surplus group until it
reaches minimal size. At that point map its incident
options to the current conflict positions and its spare
to the remaining spare. This preserves every old conflict:
a transferred edge originally had a discarded endpoint.
All surplus must be spent before identification since
two available spares would still be interchangeable.
The same argument handles isolated groups down to size one.

For a minimal star with q leaves the center has q+1
options and each leaf two. Its initial N is 2q. Define

    A_q = max((q+2) 2^(q-1), max_j binom(q,j) 2^(q-j)).

Across disjoint stars the required depth is at least the
sum of log2 A_q. To prove this, choose the better construction
for each star before testing.

* The first term counts all words. The spare center allows
  any leaf choices. Each other center option forces one
  leaf choice.
* For the second term, retain all leaf words with exactly j
  blocked center options. Each has q+1-j available center
  choices. We can charge q-j tests on top of counting the
  leaf words, even though their available options differ.

Indeed take as exterior indices all full words of stars
using the first term and all retained leaf words of stars
using the second. For each exterior index the unresolved
centers have independent option sets with sizes common
across indices. When a query touches a center with more
than one choice, take a hit by discarding a queried option
for each index, or any option if that queried position was
already absent. Lower this center's common size by one.
Otherwise the answer splits exterior indices only, since
resolved center labels are functions of the index. Keep
at least half. At identification one index and one choice
per center must remain, proving the additive bound.

For every q>=1,

    log2 A_q >= q + 2(q+1)/7.

For q through 16 check A_q^7 >= 2^(9q+2) directly. For
q>=17 the second maximum is at least 3^q/(q+1), which
is at least 2^(4q/3) by checking q=17 and the successive
ratio 3(q+1)/(q+2). This suffices for q>=6.

Consequently a retained star earns at least 2(q+1)/7
over the bound obtained by paying one unit per edge.
Summing over the n covered vertices gives N-p+2n/7.
Together with N-n the gain over N-p is at least

    max(p-n,2n/7) >= 2p/9.

This proves (3). The proof is structural except for the
short list of integer inequalities. It provides no upper
bound on how many alternatives earlier negative tests
have already eliminated.

Run python -B -m unittest test_shared_swaps for star
constants, orientation checks and small exact searches.
