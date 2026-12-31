# Independent four-way choices and a crossing test

Unreviewed AI-assisted research draft. We verify an infinite
special case of a product question and give a depth-count
inequality for a crossing pair. Neither result settles the
product question in general or the asymptotic cutoff.

## 1. Adding any number of independent four-way choices

A tuple denotes disjoint groups of the indicated sizes with
exactly one defective in each. Write M for the least worst-case
OR height. Queries can mix groups. In [Three halving conjectures
in combinatorial search, section 2](https://citeseerx.ist.psu.edu/document?doi=8e4a01fe509de1397569177ba64105cf54c00184&repid=rep1&type=pdf#page=2),
Domotor Palvolgyi asks in Conjecture 3 whether adjoining a
four-way choice always costs two tests. Observation 5 gives
M(3,6,7)=8. We use the question as motivation and prove the
following directly, without assuming the conjecture.

Let A_s=(3,3,7) and B_s=(3,6,7), each followed by s copies
of 4. Then for every integer s>=0,

    M(A_s)=7+2s,     M(B_s)=8+2s.

Both exceed their information lower bound by one. Searching
each group separately gives the upper bounds. A binary group
increases height by exactly one even with mixed probes. In a
simulation fix a queried binary member defective at the first
touch, skipping that test. A touch must occur since both choices
are initially free. This proves the lower bound and separate
testing gives the upper bound.

At the information bound the first miss must have between
31 and 32 times 4^s words for A_s, or between 62 and 64 times
4^s words for B_s. It is a product of remaining group sizes.
At most two four-groups can shrink since (3/4)^3<31/63.
After omitting unchanged four-groups the only possible miss
shapes, up to permutation, are

| Parent | Possible miss |
|---|---|
| A_s | a binary group times A_(s-1) |
| B_s | A_s or a binary group times B_(s-1) |

Discard negative indices. For a hand check, divide the required
interval by 4^s. With no shrinking four-group, no product in
[31,32] fits 3,3,7. In [62,64] only 63=3 times 3 times 7 fits
3,6,7. A reduction factor 1/2 forces every other group unchanged
because 6/7<62/63. For factor 3/4 the original three sizes must
produce 42 or 84 respectively (the other candidates in the
second interval, 83 and 85, have prime factors above seven). Those factor as 2,3,7
or 2,6,7 or 3,4,7 as applicable. Two factors of 3/4 give
9/16, too large without a further reduction and too small
with one since (9/16)(6/7)<31/63. Smaller factors fail
directly. This proves the table.

Induct on s, doing A before B. Each allowed miss needs one
more test than remains by the binary rule and the earlier
cases. This proves both formulas. The s=0 case of B is also
a direct verification of the cited example.

## 2. Depth counts for all weights in a crossing pair

For two positive pools of sizes m,n, first consider exactly
one defective in each. As in [Juan and Chang, Group Testing
in Bipartite Graphs](https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/63d50f8e-13b6-40a3-8039-b843dc562b7d/content#page=3),
regard possible pairs as edges. A test misses on the subgraph
induced by the unqueried vertices. After a hit on one label
from each pool the m+n-1 possible edges form two stars joined
at their centers. Each noncentral edge has its own leaf, so
a query of leaves can select any subset of the noncentral
edges. Balanced splitting is possible recursively, achieving
ceil(log2(m+n-1)) on this isolated family.

To include all possible numbers of defectives in each pool,
use the tail counts L(F,H,h) of [Depth profile](DEPTH_PROFILE.md).
They minimize the number of inputs reaching depth h or more
in trees of height at most H. Put

    (P_j L)(H,h) = L(H,h)+(j-1)L(H-1,h-1)    for j>=2,

with P_1 the identity and P_0 zero. Suppose the first test
is exactly the crossing pair. For each feasible t,u>=1 let
F_tu be the exterior family at the total weight minus t+u,
retaining all other disjoint constraints. Put

    a=binom(m-1,t),  b=binom(n-1,u),
    c=binom(m,t) binom(n,u)-ab.

For a tree of height H, its number of inputs reaching depth
at least h is bounded below by the sum over these t,u of

    [(P_c + P_a P_b) L(F_tu,.,.)](H-1,h-1).

Omit an empty branch entirely. Indeed the hit has one block
of c possible local words. The miss has independent blocks
of sizes a,b. Restrict each continuation to that weight split
and apply the depth-profile inequality once or twice. The
input sets of all summands are disjoint. The inequality
allows different optimal exterior trees across summands,
so equality need not be possible. The exterior changes with
the weights, and one cannot substitute a single ordinary
height for every term.

Run python -B -m unittest test_cross_min. It enumerates the
reduced miss shapes and checks sample crossing tails by exact
minimization over mixed queries.
