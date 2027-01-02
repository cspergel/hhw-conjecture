# Mixed extensions followed by arbitrary ordinary contacts

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
Use the representation, priorities and reserve J of [Branches](BRANCHES.md).
See [exact checks](test_mixed_spine.py) and [data](mixed_spine.json).

## Statement

Start on an endpoint of an isolated ordinary positive pair path on
n >= 2 vertices. Test it with two or three free labels. On the physical
all-hit history, each subsequent extension tests any one label newly
introduced by the preceding extension with one, two or three free
labels. Stop reading this history on reaching a marked prefix in the
table, or earlier if no such next extension is available.

* Every uninterrupted sequence reaches a mark within ten tests.
  At a mark the all-hit exit can now handle **any nonempty set of
  ordinary labels** with one to three free labels per test, through
  the first such miss. This includes old labels in other components,
  returns to interiors and queries joining components. Ordinary-only
  probes of either outcome may intervene freely. Release at any time.
* An earlier miss ends the comparison. If the sequence breaks before
  a mark, we can release by the end of that prefix, without funding
  later arbitrary contacts. Three short exceptional prefixes use the
  earlier wide-clause rule which may also exit early.

In either case the comparison costs at most C=.9999 per consumed
test, before the usual kernel loss. For exits of unequal duration i
this means that the sum of comparison coefficients divided individually
by C^i is at most one. A coefficient multiplies L^i times the child
weight. This statement concerns a lower-bound recursion. It gives no
algorithm for identifying defectives in fewer tests.

## Paying for arbitrary contacts once

Write L=2.091, R=1.0224, D=1.017, E=1.011994, x=y³, u=1+x, w=Ly.
The continuation alone costs H=1.52 times the usual budget. A hit
adds the actual positive clause. A miss fixes the tested labels good.
For f fresh labels use

    f       a         b       insertion bound I
    1     .5232     .5460          E
    2     .4149     .7066          1
    3     .18449    .87741         1

Here I bounds the ratio of new J to old J on a hit. For f>=2 take
a partial assignment maximizing the new J. If it assigns a fresh
vertex, insertion gains at most E on the residual graph by Branches,
offset by at least R for that assignment. Otherwise the new clause
disappears, stays wide or becomes just a pair on the two new vertices.
None increases the residual path product since D_2=1. Isolated new
vertices carry no factor.

Freeze all old labels except one queried vertex. When all other
queried vertices are good, the chosen vertex is either unrestricted
or forced defective by positivity. The two checks are respectively

    L [a + b (u^(f+1)-1)/R^f] >= u w^f,
    L b u^f >= R^f w^f.

The second also covers an already guaranteed hit. On a miss each
deleted ordinary vertex saves R, cancelling the possible increase
in J by substitution. Thus coefficients a and b I suffice. Check

    a + b I H <= C H,       (1+E)/L <= C.

Induction on the remaining tree depth gives the claimed H budget,
including ordinary-only interruptions which preserve that budget
on both answers. Release costs one, at most H. A mixed miss spends
the reserve. A second start would have to be funded again.

## One comparison for a prefix

Read a word of digits g_1,...,g_k counting fresh labels. Keep all
ordinary clauses. With V counting assignments by x and Z counting
those with the current tip good, initially

    P_0=1, P_1=u, P_n=x(P_(n-1)+P_(n-2)),
    V=P_n, Z=x P_(n-2).

A hit gives V'=u^g V-Z and Z'=u^(g-1) V-Z by subtracting the single
all-good extension of each old word with good tip. Any newest vertex
can be the next tip. Let s be the digit sum, t the sum strictly
before step i. The first miss at i and the all-hit exit have masses

    A_i = L^i R^(e-t) Z_before_i w^(s-t-g_i),
    A_* = L^k R^(-s) V_final.

A miss fixes the old tip good. Initially or after a digit 1 this
forces its predecessor defective, so delete both and use e=2.
Otherwise use e=1, shrinking the last clause. The weight x of any
fixed defective is already included in Z. Leave other ordinary
labels in place, even isolated ones. Future unused free slots still
contribute w. Only actual answers along each exit are imposed.

The affected component at any exit has J<=D. To see this, draw
a line of vertices through the initial path and one new tip per
clause, choosing a final tip arbitrarily. All off-line vertices
belong to single clauses. After a miss retain the prefix line,
dropping the tip and also its predecessor if forced. In that case
the preceding clause incident to the predecessor is satisfied and
its private vertices are isolated. Otherwise the shortened final
clause remains attached to the preceding line vertex. No outside
component changes.

Now assign p more vertices. Deleting a line vertex splits at most
one interval of surviving line vertices. Assigning a private vertex
can break at most one link. Each unbroken link still joins its
two surviving vertices in a clause. Components containing no line
vertex have at most one clause, hence factor one. There are at most
p+1 contributing components, so the discounted product is at most
D (D/R)^p <= D. The entry J is at least one on the path, and outside
factors cancel.

Each row stores a mark bit followed by integers for c_1,...,c_k,c_*
in units of 1/100000. With h=H at a mark and h=1 otherwise check

    sum c_i A_i + c_* A_* >= P_n w^s,
    D (sum c_i/C^i + h c_*/C^k) <= 1.

The first inequality holds on the positive axis by the exact
polynomial tests at n=2,3. Both initial coordinates satisfy the
same positive recurrence for n>=4, and every expression is linear
in the two coordinates. Thus the same comparisons extend to all
lengths, also after the common finite multiplier of
[Recursive cost](RECURSIVE_COST.md) by summing the two base
comparisons with nonnegative polynomial multipliers. The second
inequality pays for J at each exit and the continuation at a mark.

## Coverage and limits

Starting with 2 and 3, branch on all three digits at every unmarked
word. The 515 stored rows include 346 marks, at depths 3 through
10 in counts 4,19,25,86,111,73,22,6 respectively. The three unlisted
internal words 2,22,222 can be released by the sequential rule of
[Overlapping triples and quartets](OVERLAP_RETURN.md) at cost .999
per test. Use that rule from entry only if stopping there, including
its special length-three alternative. Never combine two menus on
the same step. Prefix selection can inspect the physical hit history
in advance, since the decision tree is fixed. A leaf ends inspection.
If the cutoff would be crossed, check it at menu exits as usual.
At most 30 free slots are consumed by one prefix comparison, within
the N+40 margin. Later continuation steps are single tests.

The LP grid used to find rows has no role in checking them. Run
python -B -m unittest test_mixed_spine test_overlap_return test_branches
test_path_chains on one line. The graph argument and the application
to adaptive trees have not been formally verified.

For a policy with at least K tests covered this way and at most U
fallbacks of cost at most 1.26 on every surviving history, all other
steps of cost at most one, the bound of Branches becomes

    S+(3d-n)/2 <= K log_L(C) + U log_L(1.26) + O(n^(1/3)),

where n now counts all items and S is the saving from n. This
follows by taking the maximum remaining cost after normalizing each
exit by its own duration. We lack a bound on U. In particular a
miss after arbitrary contacts can leave an ordinary component with
no eligible path endpoint. This argument does not fund repeated
restarts there or arbitrary contacts before a mark.
