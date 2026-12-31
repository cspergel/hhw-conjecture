# A cost comparison for arbitrarily long mixed histories

Unreviewed AI-assisted research draft. We count overlapping
rows in a single history. The comparison can exclude a history,
but does not prove an excluded history must occur.

## 1. Reduction

Start with the three triples of [Next forest](NEXT_FOREST.md).
The initial depth budget is h+3 at k+3 defectives and g goods.
Consider a feasible transcript with t hits and w misses. Delete
the z distinct labels certified good by misses, including from
the initial rows. Keep one row per hit even if redundant. The
following reductions are restrictions or lower bounds, not
extra queries along the transcript.

* While a singleton exists, fix its label defective and remove
  every row containing it. Then while some label belongs to
  at least three remaining rows do the same. Record the
  current number b of rows removed at each fixing.
* The row multigraph now joins rows by shared labels, with
  label degree at most two. Repeatedly choose any cycle of
  length c, allowing two parallel edges. Require its consecutive
  label pairs positive. This covers its rows and is isolated
  from all remaining rows. Remove the cycle rows and use the
  [cycle inequality](VERTICAL_FORESTS.md), charging 1+(c mod 2)
  tests and ceil(c/2) defectives. For c=2 use a positive pair.
* In the resulting forest fix shared labels for any matching
  of m edges, deleting their endpoint rows. On the remaining
  r rows let E be total size minus 2r. Project every remaining
  edge by [Star lift](STAR_LIFT.md), preserving E.

Set

    x=t-sum(b-1)-sum floor(c/2)-m,
    K=sum(b-2)+number of cycles,    G=g-z,   d=k-x.

Then x+3 equals the number of first-stage fixings plus
sum ceil(c/2)+m+r. In particular x<=t and x>=0: each fixing
or matched edge can account for at most one of the three
disjoint original rows, a cycle contains at most floor(c/2)
of them, and each last row accounts for at most one.

For d>=1 and G>=1 the residual disjoint problem at (d,G)
has normalized cost at most

    h-2x-w-K.                                                (1)

Indeed there are 3+t=sum b+sum c+2m+r rows. Subtract
the cycle charges and r from h+3-t-w. Projecting a forest
edge decreases both actual budget and row count by one.
Feasibility of the restrictions follows by reserving a witness
per remaining row, the fixed defectives and alternating cycle
covers, then filling to the prescribed count. Each remaining
row has at least two members and unused labels can still be
defective. At intermediate steps undoing a projection or
contraction restores both a label and a defective.

## 2. Comparison and consequences

Use the constants a=.399, A=2+a, B=.3005-e of
[Weighted minimum](WEIGHTED_MIN.md). When 2d<=G<=4d put
E0=min(E,3,floor((G-2d)/2)). Shorten and contract to E0.
The minimum comparison with (1) gives

    w+K+a E0 <= a(x+3)+Bz.                                  (2)

This holds for **every** allowed order and matching, without
assuming the hit rows started as a forest. For example on an
all-hit history with 2d<=G<=4d and no singleton rows, if the cycles removed
all have lengths at most four, at least 101/899 of the 3+t
rows escape the first two stages. To see this, substitute x
in (2). Each first-stage group consumes b-2+a(b-1) of
the available a(3+t), each cycle consumes 1+a floor(c/2).
Each consumes at least (1+2a)/4 per removed row for b>=3
and 2<=c<=4. The unused fraction is therefore at least
1-4a/(1+2a). This argument weakens for longer cycles.

For G<2d put delta=2d-G. If (1) is at most d+G-2,
restore delta goods to the ordinary problem using pairs
and possibly a singleton. The cost increases by at most
ceil(delta/2), and saving persists. Comparing at 2d gives

    w+K <= a(x+3)+Bz+ceil(delta/2)-B delta
         <= z/2-2e(x+3)+(delta mod 2)/2,

using g-2k>=6. Hence w+K<=floor(z/2), strictly below z/2
when delta is even. This includes sublinear t+w+z for large
minimizers by the linear initial saving. Singleton fixings
of degree one contribute negatively to K, so one cannot
discard K without controlling them.

Run python -B -m unittest test_path_cost. The tests check the
accounting identities on finite examples.
