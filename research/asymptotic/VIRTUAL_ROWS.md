# Saving space for future hits and misses

Unreviewed AI-assisted research draft. We use [Linear triples](LINEAR_TRIPLES.md)
with the initial three positive triples, 2<=R=g/k<=4 and
the same height bound. This argument selects a mixed history
and gives no guarantee of hitting a particular query size.

Set T=floor((1.2-.275R)k) and Q=floor(.43k). Maintain a
restricted real family, initially the given one. A fresh label
has never been used in the restrictions, including the initial
triples. Ignore known miss labels in queries. Until T wide
hits have been selected, use these rules.

* At width at least three select three queried labels and
  require that triple positive, taking the hit. Prefer old
  labels. Unselected labels need not be marked used.
* At width one or two entirely fresh, if at least two units
  of Q remain, spend one per member to force a miss.
* On every other short query take a branch by the count below,
  keeping the answer on the entire residual query. Mark newly
  used labels. Call these charged queries.

Let B count fresh labels used in charged queries and J count
old labels selected in wide hits, with multiplicity. There
is a path reaching either

    B-J >= (1+R)k-3T-Q-O(1),

or T wide hits with at least two units of Q unspent.
The first threshold is at least .62k-O(1). Before the miss
allowance runs low, every charged query introducing a new
label is a pair with one old label. The second outcome
remains possible and is a limitation of this argument.

## Virtual count

Count completions satisfying the real restrictions and, on
fresh labels, one disjoint positive triple per remaining
wide hit, one good per remaining miss unit, and a permanent
extra good. Call this C. Permutation of fresh labels makes
their placement irrelevant. With t hits selected and q miss
units remaining, fresh labels used so far number
9+3t-J+Q-q+B. Thus the spare space beyond the virtual labels
is (1+R)k-3T-Q-7-B+J. Stop when fewer than three spares
remain or when T hits have been selected.

At a wide hit move virtual constraints away from the three
chosen members. Dropping one virtual triple and imposing the
chosen triple cannot decrease C. Splitting the chosen triple
back onto the vacated sites gives the old count by the
fixed-weight inequality in Linear triples (rename any already
private fresh occurrences). On a forced fresh miss place
virtual goods there, preserving C. For a charged query place
virtual constraints away from the query. The two virtual
counts partition the old one, so take the larger. The count
stays positive. A leaf cannot intervene while a virtual triple
remains, since in a virtual completion swapping one of its
defectives with the permanent fresh good gives a second real
completion.

## Capacity check

Initially pin one defective per initial triple for a lower
bound. At R=2 and 4 use respectively (728,245,27) and
(781,202,17) per thousand as the proportions of virtual
triples with one, two or three defectives. Fill free labels
at the remaining proportion. As in Linear triples interpolate
counts per k and round with the free labels. The endpoint
margins in log2 C + T + Q/2 above the initial height bound
exceed .002k asymptotically by test_stars_reserve.py.

At T hits and q<=1, at least (Q-1)/2 forced misses have
occurred. Each charged query has spent one test and lost
at most one bit. Thus log2 C exceeds the remaining height.
Since all virtual completions are real candidates, this is
impossible. This proves the stated alternative.

Run python -B -m unittest test_stars_reserve. The checks
verify arithmetic, not the adaptive proof.
