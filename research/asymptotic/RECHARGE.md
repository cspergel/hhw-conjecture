# Paying for repeated hits without spending the reserve

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. This path trades some of the disjoint double returns
in [Projected reserve](PROJECTED_RESERVE.md) for repeated hits.
It also postpones the first unpaid pooled miss, **including pairs**.
No change of the virtual layer is needed to pay for a repeated hit.

## 1. Result

Use a pruned tree on 3d items with d defectives, height at most
3d-S and S sufficiently large. Use the same cut, K,G,X, reserve
j0=q+j1, q=floor(G/5000), and groups E0 as in Projected reserve.
Let V count excess miss width outside E0 plus uncovered goods.
There is no separate N here. Write M=X+J for double returns,
T for the new repeated hits below, and B=M+T. One path satisfies

    V >= S+B+q-2,                 2.78 B >= S.                 (1)

Moreover, unless the X stop came first,

    2.78 B >= S + X + .75 q + .75 n2 + .6 n3
                      + .4 n4 + .25 n5 + .1 n6.               (2)

Here nw counts retained exterior misses of reduced width w in the
simulation after the quota and before ordinary replay. The
cumulative width and uncovered-goods bounds of
[Reserved replay](RESERVED_REPLAY.md) still apply. We do not
infer 2.78 M >= S on this path.

On this same path, before the first pooled miss outside E0
there have already been at least

    .7449 d + X - O(1) hits.                                  (3)

In fact, at the first test where we would allow such a miss,
write v for goods already covered and f for the number of new
single-label fixes below so far. The stronger bound there is

    h >= d + X + f - j1 - (2d-v+j1+2b)/12,                    (4)

with b the remaining marks. This test need not itself miss.
There may be many paid misses earlier. The bound concerns
chronological hits, without counting future inserted hits.

## 2. Using a positive clause once

Keep each exterior clause with a distinct earlier hit containing
that clause. This is a record of an actual test index. At the
cut use the surviving rows. An exterior hit retained as a query
constraint supplies its own index. On a two-mark retirement keep
the two openings and the new hit for the three clauses. On a wide
mixed retirement keep the opening and the new hit. These are
the moves of [Star returns](STAR_RETURNS.md) and
[Narrow returns](NARROW_RETURNS.md). Pure projections and the
assigned double move release their other positions without
creating clauses. Misses and reserve conversions may shorten a
clause, preserving its index. Erase clauses satisfied by fixed
defectives. Even identical clauses need no duplication of indices.
No live exterior index has been spent in E0, in a double return,
or in a previous repeated-hit payment. In particular a marked
opening transferred to the exterior is retired from assignment.

At a purely exterior query of width at least two, use marginal
defective probabilities p(x) under the normalized virtual mass.
Call an exterior item constrained if it belongs to a live clause.

* If a queried constrained x has p(x) >= 1/13, fix x defective
  on both layers and take the hit. Delete all clauses met by x.
  Charge the current hit and **one** of these old indices as a
  group. Both contain the fixed defective. Count one in T and f.
  The remaining mass is exactly p(x)Z by removing x, preserving
  the residual mark index. The length plus 2.78 credit covers
  the loss since 2^(1+2.78)>13.
* If at least two queried positions are free and their common
  marginal p is at least 1/26, require their pair positive and
  project it as in [Paid misses](PAID_MISSES.md). This fixes one
  defective on both layers. Count one in T only. The projected
  mass is pZ by free symmetry. The two depth units plus 2.78
  credit suffice since 2^(2+2.78)>26.

Use the first applicable rule. These steps preserve j and actual
goods. The first group retains its fixed witness under every
later exchange. In the second case use the opening and first
touch, or the multi-defective opening on a lift retaining both.
As in Paid misses, inserted hits have no simulated index and
only one projection uses any inserted hit. The projected pair
is free of earlier constraints. Later hits skipped because they
contain a fixed defective need no credit.

If neither rule applies **every queried marginal is below 1/13**.
Indeed any free marginal is at most any constrained one. Exchange
a defective free item with an absent constrained item. This
injection preserves weight and all clauses. If all items queried
are free the stronger bound 1/26 holds. No independence is used.

## 3. Spending and stopping

Keep the guard of nine actual goods, the marked moves and
singleton majority rule of Projected reserve. Run section 2
even if no marks remain. Until j=j1, whenever neither rule
applies at a pooled exterior query, take any two of its positions
and make the reserve conversion of Projected reserve. This time
we need no majority condition on the entire pool. The mass with
the selected two zero is at least (11/13)Z by the union bound.
It embeds into the shortened child with the released slot zero.
Thus each conversion gains at least 1.75 bits including its
two depth units, since (22/13)^4>8. It contributes one excess
hit separately from T. The old indices remain available on
shortened clauses because the clauses are still required.

All q conversions must occur. Before then only singleton
exterior misses and E0 misses occur. The guard would give
V=O(1) by the terminal argument of Projected reserve, whereas
the excess groups and [Last swap](LAST_SWAP.md) give
V >= S+M+T+(conversions so far)-2. Earlier identification is
impossible because the reserve gives multiple extensions.

After quota continue section 2. When neither rule applies,
take a larger virtual child, except that a majority miss
(including a tie) at width at least ten starts ordinary replay
**before answering**. Keep going at b=0 under this same rule.
A retained exterior miss at width w from two through six
earns at least log2(2(1-w/13)) bits, giving the rounded
coefficients in (2). All other majority steps break even.
The guard and wide entry thus have exactly the residual j1
and terminal estimates of Projected reserve. In particular
continuing at b=0 is valid since the virtual count then equals
ordinary virtual mass. At the X stop start with b=0 and use
the same policy for timing and width, dispensing with the cut
score comparison.

The cut proof there already budgets one bonus bit per reserve
conversion. We have .75 more per conversion. The score now
counts 2.78(J+T), and the cut deduction is 1.78 X. Adding
2.78 X gives (2). Only retained miss bonuses are needed.
At the crossing stop 2.78 X >= S suffices. The disjoint
excess groups give (1) by Last swap. The only change before
ordinary replay is more hits and bounded-width misses, so
the same replay bound holds after lifting.

## 4. Timing

Consider the first pooled exterior test after quota where
neither rule applies, regardless of majority. It exists before
the guard since otherwise V would again be bounded. With
virtual k defectives, g goods, b marks and e exterior clauses,
the one-item exchange of [Wide timing](WIDE_TIMING.md), (4),
at any queried position gives

    (k-b-e)_+ <= (g+2b)/12.

Indeed the marginal is below 1/13, so its odds are below 1/12.
With all queried positions free one may replace 12 by 25.

Use the chronological ledger (6) there with actual count k+j1.
Every new single-label fix removes a defective and erases at
least one clause with a single hit, so it gives one extra unit
in the ledger. Both kinds of exterior pair projection remove
one actual defective with one initiating hit and create no row.
Thus

    h >= d-(k+j1)+e+b+X+f.

Substitute g=2d-v+j1 to get (4). Now b<=.53d+O(1) and
j1<=10^(-8)d, proving (3). On lifting, insertions add hits.
If a last-miss exchange were to discard the prefix before
this test, the restored miss could supply at most two goods
and all goods must have been covered on the avoiding path
before the exchange (the untouched free slot is defective
and can be swapped with any uncovered good). Appended misses
could then contribute only bounded V, contradicting (1).
Changing this test itself or a later miss preserves its prior
hits. This is the terminal convention of Paid misses.

The unresolved case is a long continuation after this late
point. Small virtual marginals permit many moderately wide
misses. Neither (1) nor (3) excludes their accumulated saving.

Run python -B -m unittest test_recharge. The checks cover
rational constants, small weighted families with overlapping
rows, and index retirement. They do not certify the inherited
induction or the global lifting argument.
