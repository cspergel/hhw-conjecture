# Forcing bounded pooled misses on an actual path

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. This changes the responses in
[Interleaved record](INTERLEAVED_RECORD.md). We allow overlap
and control the cost of removing labels from earlier pools.
No record assumption, random input or upper bound on query
size is needed.

## 1. The alternative

Let a tree for d defectives among 3d items have height at
most 3d-S. For any integer W>=7, either

    S <= 4d/(W-6),                                           (1)

or there is an actual path where the negative tests of
reduced widths 3 through W satisfy

    sum (w-1) >= S-2W.                                       (2)

In (2) the construction examines a prefix with no miss
wider than W. The path can be completed arbitrarily. Width
deletes labels covered by earlier misses. Every counted miss
uses at most one member of each current row, no shared
positions, and no positions in small rows as defined below.

For S>=delta d choose W=7+floor(4/delta). For large d at
least delta d/(2(W-1)) such misses are required. In particular
arbitrary interleaving cannot evade this worst-case test by
using only pairs and pools wider than W. Unlike
[Pooled ledger](POOLED_LEDGER.md), the conclusion is about
a deliberately chosen path. There is no claim that the two
paths coincide.

## 2. State

Maintain i fixed defectives, z fixed goods from misses, and
t live rows, each required positive. Initially all are empty.
The rows use remaining labels only. Small rows have size
two or three and are isolated. Large rows have size at least
four, with each label in at most two rows. A shared label
belongs to two rows. Keep i+t<=d. The remaining family is
the whole exact layer subject to these restrictions. The
original strategy sees only answers.

Stop if i+t=d or if G=2d-z<=W. Otherwise remove earlier
missed positions from the test and use the first applicable
rule. Write L for elapsed tests.

1. On an empty test or a test containing a fixed defective,
   answer as forced and change nothing else.
2. If a shared label is queried, hit by fixing it defective
   and erase both rows.
3. If a small row is touched, hit by fixing a queried member
   defective and erase that row.
4. If two members of one large row are queried, hit and
   replace that row by a positive pair on two such members.
   Both members were private.
5. If width exceeds W, hit and keep any W+1 queried positions
   as a new positive row. Even positions from older rows
   may be used. They were private before the move.
6. In all remaining tests take a miss, except on every
   second width-two test reaching this rule. On those pair
   hits require the queried pair positive and keep it as
   a new small row. On **both** answers remove all queried
   positions from the earlier rows. A miss fixes those
   positions good. A pair hit does not fix their statuses.

In rule 6 each touched row loses exactly one label and
has size at least three afterwards. While a resulting
three-item row has a shared label, fix one such label
defective and erase the two rows it meets. Call this a
repair. Each repair spends no test. Any remaining size-three
row is now isolated and becomes small. Erasing a row never
deletes labels from another surviving row.

The new constraints imply the entire earlier history and
the answer just chosen. On a pair hit we have deliberately
strengthened earlier clauses to avoid both pair members.
The new family is nonempty. A test increases i+t by at
most one, and repairs decrease it. Before each move there
is room for one more row and more than W goods. After the
move choose a witness in every row and fill to d arbitrarily
outside the fixed goods. Before stopping there are multiple
completions since d-i-t and G are positive. Thus the actual
tree must reach a stop. There is no projection of the tree.

## 3. Two depth comparisons

Put

    A=3i+2t-L,                 B=i+z-L.

The changes, before repairs, are as follows.

| move | change in A | change in B |
|---|---:|---:|
| forced | -1 | -1 |
| shared hit | -2 | 0 |
| small hit | 0 | 0 |
| shrink to pair | -1 | -1 |
| new large row | 1 | -1 |
| alternating pair hit | 1 | -1 |
| miss of width w in rule 6 | -1 | w-1 |
| each repair separately | -1 | 1 |

Write D for the sum in (2) up to the stop. The pair clock
starts with a miss, so the number of clock misses exceeds
clock hits by zero or one. Each repair removes at least
one row created in rule 5 and each such row is removed
at most once. Thus

    B <= 1 + D.                                              (3)

To bound A let U count surviving large rows and J count
the original large rows reaching size three by losing
positions in rule 6, including those immediately erased.
Then

    A <= U + J.                                              (4)

Indeed each unit from creating a large row is canceled on
a shared hit or direct shrink. In a repair erase the charge
of the other row with the repair unit and allow the size-three
row in J. If both have size three this overcounts harmlessly.
The alternating pair terms sum to at most zero. Other
uncanceled rows either survive large or entered J.

## 4. At the stop

If i+t=d, call U8 the number of surviving rows of size
at least eight. Simultaneously assign four distinct labels
to each such row and two to each other row, disjointly.
For large rows alone, every subfamily has union size at
least half the sum of its sizes by the degree bound. This
covers the requested multiplicities. Apply Hall's theorem
to copies of each row. Small rows are isolated.

Choosing exactly one defective from each assigned set
gives 2^(t+U8) completions. Therefore

    S <= 3d-L-t-U8 = A-U8 <= U-U8+J.

Every row on the right started with W+1 labels and lost
at least W-6 positions in rule 6. These losses use private
positions only. Each miss costs at most its width in losses,
for total at most 2d. Each alternating pair hit costs at
most two, and there are at most d of them since each
requires an earlier two-good miss. This proves (1).

Otherwise G<=W. We still have G>=1 because each actual
miss consumes at most W goods starting from more than W.
Choose one feasible completion and fix G-1 of its remaining
goods. Every newly singleton row forces its last label
defective. Each new good can affect two rows, so at first
sight this could cost 2(G-1) labels. In fact the number
of newly singleton rows is at most G-1. Each such large
row uses at least three fixed goods and each good belongs
to at most two large rows. Each such small row uses at
least one fixed good and is isolated.

After fixing those defectives there is one good left.
Every other surviving row has size at least two and holds
automatically. All possible positions of the last good
are allowed. Finding it costs at least d-i-(G-1) tests
since only singleton tests can distinguish them. Hence

    S <= i+2d-L+G-1 = B+2G-1 <= D+2W,

as required. These are height comparisons at a reached
node. The final worst-case continuation need not maximize
any of the preceding counts.

## 5. Why another argument is needed

The deadline in Interleaved record alone leaves room for
many short resolutions. Here is an arithmetic example.
For even d repeat a block of two disjoint fresh triple
hits, one crossing miss on their first members and one
singleton hit on each remaining pair. This follows the
ordinary response rules of that earlier draft. It also
allows the optional extension there since z=2B at block
boundaries. At the boundary after j openings, k=d-j,
B=j/2 and no active pools remain. The literal family
has binom(3k+j,k) words. Evaluating the binomial polynomial
at 1/3 bounds the log count by

    2k + (2k+j) log2(4/3).

The remaining depth before deducting savings and one is
3k+j/2. Its slack above this log count is at least
(.5-log2(4/3))d. Within a block at most five tests are
spent and the family can only shrink, on either answer.
Thus even a hypothetical saving floor(d/20) passes all
these capacity checks for large multiples of twenty.
The artificial profile s_n=floor(n/20) also passes the
opening deadlines along this path since B<=floor(j/2)
and s_d-s_(d-j)=ceil(j/20). This is no construction of
short sibling subtrees.

The present policy can take the wide misses themselves
instead. What remains is to rule out a linear contribution
from widths three through W, or use other branches to
charge it. A fixed cutoff for each delta is not a proof
that such contributions are impossible.

Run python -B -m unittest test_capped_misses. These tests
enumerate local restrictions at several small states, check
two simultaneous repairs, and check sample slot and loss
calculations. They do not formally verify the induction.
