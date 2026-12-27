# Only one-edge outside arms need a terminal correction

Unreviewed research draft with AI assistance. Keep the policy, prefix,
stopping mean and running term of [Balanced ends](BALANCED_ENDS.md).
Let S count **individual** one-edge arms going to an outside end
from a triple whose three positions are ports of three distinct
paths. Measure this in the actual inventory at the stop, before
any kernel expansion. Then, subject to the same earlier lemmas,

    T >= n - .172 sum_{i in W} z_i - .052 S - O(sqrt(n)).

Since S<=3C, this improves the previous .168 C on the same prefix.
Long outside arms need no correction. The proof uses the decreasing
degree order in [Networks](NETWORKS.md) section 3 with the return
and two-edge comparisons of [Zero cycles](ZERO_CYCLES.md). The
degree used for ordering changes after each kernel expansion.

## 1. Keep the gain on a two-edge outside path

Write r=1/2-B as in Balanced ends. Keep its separate cycle, packet
and free path calculations. Expand the other paths at the exact
golden parameter into one- and two-edge kernels. In each resulting
term use p=.190983 as a rational lower bound and q=1-p, f=1-q^2,
g=1-q^3, t=p+qp^2. As before, this rounding is after expansion.

Use k for one-edge links to other centers with multiplicity, d for
one-edge outside arms, h for two-edge nonreturn ports, i for assigned
leaves and j=0,1,2 for no return, a one-edge return or a two-edge
return. Put N=k+d. Thus N+h+2[j>0]+i <= 3. The failure weight is

    w = (pq/f)^N (pq/t)^h q^(3-N-h-2[j>0]) (f/g)^i R_j,
    R_0=1, R_1=0, R_2=pq^2/t.

Keep the joint calculation when two weak vertices are linked,
where weak means j=2 and h=1. That component has no outside arm.
For all remaining vertices keep the adjustment c=1.002 for weak
vertices and c^(-h) for nonweak ones. The unused half of each
two-edge dangling path contributes

    2^r sqrt(4t) > c 2^.100.

Thus even after funding the weak adjustment there is a factor
2^.100 left per such path. This follows by raising to power 500
with r rounded down to .194.

## 2. Insert vertices in decreasing N

In the multigraph of one-edge links between distinct centers,
insert vertices in decreasing N with uniformly random tie order.
For a set of vertices all with N>=m, when a vertex has an absent
original neighbor its no-failure deletion ratio is at least M_m,
where

    M_1=.707, M_2=.795, M_3=.885.

Indeed, remove the other neighbors from the denominator one by one,
as in Subcubic links section 1. Each has the removed vertex absent.
The induction closes since 1-w/M_m^(N-1) >= M_m for m<=N,
checked over the finite types. Here and below N and w always
refer to the full expanded graph. Independent sets of failures
still factor after the two-edge decouplings of Zero cycles.

The insertion ratio for a vertex is bounded below by 1-w/z with
the following denominators. The local z is unrelated to the prefix
weights z_i.

* N=0 or k=0 permits z=1.
* N=3 permits z=M_3^a for a earlier distinct neighbors. Their
  relative rank is uniform among neighbors of the same N. Using
  the full range a=0,...,k only decreases the expected log bound.
* N=2 permits z=M_2^k since all earlier neighbors have N>=2.
* N=k=1 with a higher-N neighbor permits z=M_2. Otherwise use
  z=1 and z=M_1 with equal weights.

Give the degree-one vertex with a higher-N neighbor a factor c.
Give each N>=2 vertex c^(-k). This second adjustment has product
at most one as each higher-N vertex funds at most k such neighbors.

## 3. Exact local comparison

Let A be the product of the two adjustments. With F_0=1, F_1=2f,
F_2=4t, check that the product over the specified denominators of

    2 A (2g)^i (2f)^(k/2) (4t)^(h/2) F_j
       (1-w/z) (2^(1+.194+.052 [N+h=3]) f)^d

exceeds one. The brackets denote indicators. The complete check
is test_local in test_short_ends.py. Power 500 clears all fractional
exponents. For N=0 the earlier terminal removal of unsupported
returns is used. Purely unlinked triples are handled by the
separate ordinary star and packet rules.

Summing expected logs proves a lower bound on the normalized
probability in each expanded term. Each one-edge outside arm at
a center with N+h=3 contributes a possible factor 2^(-.052).
All other one-edge arms have no loss. Each two-edge outside arm
retains the factor 2^.100 from section 1. In particular the
condition N+h=3 is invariant under the expansion of the original
paths, since it excludes returns and counts all nonreturn ports.

## 4. Undo the expansion

In the kernel recurrence let b=4pq at the **exact** parameter,
so b=(sqrt(5)-1)/2<.619. The coefficient of the one-edge kernel
for lengths 1,2,3 is respectively 1,0,b. For every length at
least two it is at most b by the convex recurrence. Kernel choices
on different paths have product coefficients. For any actual
outside arm of length at least two the average factor is at least

    .619 * 2^(-.052) + .381 * 2^.100
        > .619 * .964 + .381 * 1.071 > 1.

This averaging is over probabilities before taking their logarithm.
The per-term bound factors over outside arms even though the local
insertion orders and weak vertices may differ between terms.
Therefore only the original S short arms retain a loss. The
terminal substitutions in Zero cycles do not change any such arm.
Apply the layer comparison and the prefix proof of Balanced ends.

This estimate does not show S=o(n). Three one-edge arms at a
single center are still a genuine deficit for the product argument.
Run `python -B -m unittest test_short_ends test_balanced_ends test_zero_cycles`.
