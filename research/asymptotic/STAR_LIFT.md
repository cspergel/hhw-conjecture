# Removing an item shared by several positive pools

Unreviewed AI-assisted research draft. This generalizes the
[pendant lemma](PENDANT.md). Only ordinary adaptive OR tests
are used. No claim of priority or of an asymptotic solution.

## 1. A rule for positive constraints

Consider a fixed-count problem with d+1 defectives on n+1
items, 0 <= d < n. Delete one item x. Keep all positive
constraints avoiding x. For each positive constraint containing
x write its other members as E_i. Assume every E_i is nonempty.
Impose the following additional positive constraints on the
remaining n items with d defectives.

    E_i union E_j for each pair of distinct incident constraints.

If the smaller problem is nonempty, then

    old height >= 1 + smaller height.

Indeed the added constraints mean that at most one of the
E_i misses. An empty list of new constraints is allowed.
For two incident pairs xy and xz the replacement is just yz.
For a graph of positive pairs the deletion makes the neighbors
of x into a clique. For example a positive path of m edges
can be shortened to a single positive pair, reserving m-1
tests and m-1 defectives, as long as the intermediate problems
are feasible. Keep any other restrictions on the endpoints.
All these statements are about families defined by the stated
positive clauses and a total. Remove already fixed labels
before using them.

There is a choice of replacements when the E_i overlap.
Select nonempty sets C so every E_i contains some selected C.
For each C require a hit on

    C union E_i whenever C is not contained in E_i.

This gives the same height inequality. Taking the E_i themselves
after deleting redundant supersets gives the first rule for
an antichain. If every E_i contains y, choosing just {y} leaves
no additional constraints. These choices need not give the
same lower bound.

## 2. A decision-tree lemma

Write h(S) for the minimum height on any nonempty family S of
d-subsets of an n-set, d<n. Fix a collection of nonempty
subsets C of that ground set, called cores. It may be empty.
Form a family L on the old ground set and an additional x.
For each W in S include the following sets.

* Include W+x.
* If W misses any cores, include W+y for every y in the union
  of the missed cores.
* If W meets every core, include W+y for every old y outside W.

Here + means adding one element. Then h(L) >= 1+h(S).
Any larger target family also has this lower bound.

### Auxiliary simulation

For a single nonempty set C form T(S,C) using W+x only
when W meets C and using all W+y with y in C only when W
misses C. Then h(T(S,C)) >= h(S). A fixed swap with one y
does not justify this when C has several members. An old
word can contain another member of C but omit y.

Induct on h(T). At height zero the old family is a singleton.
Indeed W is recovered by removing x if present, otherwise
removing the unique element in C. Choose a nonconstant first
query Q in an optimal tree on T. It cannot contain C because
every lift meets C. Put C' = C minus Q, which is nonempty.

* When x is absent from Q, use the same query on S. The
  positive child in T contains T(S+,C). The negative child
  contains T(S-,C') because every W in S- misses Q and
  therefore meets C exactly when it meets C'.
* When x is present in Q, use (Q minus x) union C on S.
  The positive child in T again contains T(S+,C). An old
  W hitting C lifts with x, and any other W in S+ hits the
  old part of Q. In S- every W misses C and all old members
  of Q. Adjoin the same y in C' to all these W. These lifts
  answer negatively and have height h(S-) since y was
  constant good throughout S- and is now constant defective.

Here S+, S- refer to the indicated old query. Empty children
may be omitted and a constant old query can be skipped.
Induction on the contained T families proves the simulation.

### Main induction

Induct on the size of S, uniformly over ground sets and cores.
For a singleton there is a second distinct lift since a missed
core is nonempty and d<n. Otherwise take the first query Q of
an optimal tree on L.

If Q contains x, its positive child contains every W+x.
If it contains an entire core C, that child contains T(S,C)
and the simulation applies. In either case its height is at
least h(S), as required.

Otherwise use Q on S. If its old answer is constant, all
W+x lie in the corresponding child, enough for the claim.
For a genuine split choose the child of greater old height,
breaking ties in favor of the positive. Its height is at
least h(S)-1. The positive child on L contains the core
lift of S+ with unchanged cores. The negative child contains
the core lift of S- on the ground set with Q removed, using
all cores with Q removed from them. None becomes empty, and
a surviving W misses a reduced core exactly when it missed the
old one. If the old negative child is selected it cannot be
a singleton, so the reduced ground still has a good item.
Induction gives at least one additional test in the selected
child, finishing the proof after counting Q.

### Applying the lemma

Take S to be the smaller family in section 1. For the first
rule choose the E_i as cores. If one is missed, adding any
member of it completes all requirements. If none is missed
any addition works. For the second rule, whenever W misses
C it must already meet every E_i not containing C, so adding
any member of C suffices. If W hits every core then it hits
every E_i. All other old positive clauses persist when a bit
changes from good to defective. The lifts with x always
satisfy all incident clauses. This proves both rules.

## 3. Deciding whether suitable cores exist

For an arbitrary target family containing every W+x define
A(W) to be the set of old y outside W for which W+y belongs
to that family. Call W restricted if A(W) is not all of its
old goods. To find a core missed by a restricted W, start
with C=A(W). Repeatedly replace C by its intersection with
A(V) for every V missing the current C, until stable.

A nonempty result works. Conversely, any possible core
missed by W lies in the initial C and survives each round.
Indeed any V missing the current C misses that core too.
Thus this finds the largest such core. If one exists for
every restricted W, take their collection. Every missed
core then gives only legal additions and any word meeting
all cores is unrestricted. This criterion is exact for
containment of a core lift, not for the height inequality.

## 4. A limit on relaxing the hypothesis

It does not suffice that every W have some legal replacement.
On old labels a,b,c,d,e take all five singletons. Add x and
require a total of two and hits on

    xab, xac, xbde, xcde.

All five old words can be extended by x and each has a legal
old addition. The entire target family is

    ax, bx, cx, dx, ex, bc, ad, ae.

Both heights are three. On the old family use binary search.
On the new one test ad. On a hit test d and then a if d hits,
otherwise e. On an ad miss test b and then c. Each of the eight
answer strings occurs once. The counting bound proves optimality
in both games. This also shows the stronger assertion fails for
families defined only by positive clauses and a total.

Run python -B -m unittest test_star_lift test_pendant. The
minimax solver of Pendant is used directly. Through five old
labels the checks run over all core antichains and all nonempty
old families at each weight below full, reusing identical lift
maps. Supersets of cores can be dropped for this check because
the resulting lift is contained in the original. The simulation
is tested independently on the same sizes. For the weaker
proposed rule the checks exclude smaller examples defined
by a star of positive clauses on up to four old labels, even
allowing arbitrary old subfamilies and their minimal extensions.
The tests do not replace the two inductions.
