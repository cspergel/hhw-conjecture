# Limiting returns by the first ordinary contact

**Follow-up.** [REUSE_PENDANT](REUSE_PENDANT.md) treats
pendant openings and gives a simultaneous bound for both types.

**Unreviewed conditional research draft.** This gives an upper
bound on the number of returns after wing openings. It applies
when the first relevant contact is itself an ordinary attempt.
The [matching and clearing bound](REUSE_CLEAR.md) also treats
other contacts. Neither argument bounds all fallback costs.

## Setting and result

Use the hypotheses of [REUSE_EXACT](REUSE_EXACT.md) and
[REUSE_MATCH](REUSE_MATCH.md), with disjoint opening blocks and
sources separate from their labels. Each tracked wing attempt
uses old u and fresh a from the Gibbs block with clauses xab and
xy and activity $z=.235$. A hit starts an interval. Between that
hit and the return decision, mark the first observation touching
**x, a or y** of the opening block, even if it includes u.
Allow unrestricted OR evidence on b before the mark.

Count only returns whose mark is an ordinary attempt under the
same public miss floors, using a fresh recipient outside the
tracked blocks. Include private observations in deciding which
contact came first. No restriction on later observations beyond
the inherited hypotheses is needed. Require the following
comparison properties.

* Before the mark, conditional on u and b and the exterior, the
  block has its native Gibbs law restricted by the opening hit.
  This must also hold after revealing earlier marked sources.
  On a fixed OR transcript the unused coordinates do not occur
  in intervening evidence.
* The fresh recipient at a mark has its independent Q law even
  with past marked source labels revealed and given the padding.
  As in REUSE_CLEAR, each uncleared queried block coordinate can
  be flipped up with weight ratio z in the public comparison law.

Let O count tracked wing attempts including misses, B the hits
among them, and N the counted returns to either recipient type.
Each interval is used at most once. With expectations under the
exact law P,

$$
N\le .38490 B+o(H),\qquad N\le .18424 O+o(H).
$$

There is no missing class of returns with **no** mark. Indeed
conditional on u one, with only b observed locally, the probability
of a one is at most the larger of the two native probabilities
given b. Call it p. The live source flip gives public source-zero
probability at most $p/(p+z)<r$, where
$r=.467/m_A=.639092\ldots$ is the smaller required padding-zero
probability. Here $m_j$ is the fresh zero probability of type j.
Absolute continuity transfers this impossibility to P.

## Three coordinates

Put $s=1/(1+z)$, $c=1/(2+z)$ and let v be the native probability
of y zero conditional on b zero. For a marked coordinate, the
following are upper bounds on its Q zero probability. Each
entry maximizes over b with the indicated u fixed.

| Coordinate | u one | u zero |
|---|---:|---:|
| x | c | c |
| a | s | 0 |
| y | v | c |

To obtain the entries, weight each four-bit assignment satisfying
xab and xy by z to the number of ones. When u is zero require a
one as well. For example, given a one only xy remains, giving
both x and y zero probability c individually. With b one the
native a is free. With b zero the two remaining clauses are xa
and xy, giving $v=.701614\ldots$. The [rational tests](test_reuse_gate.py)
check all fibers.

An ordinary miss needs both the marked position and the fresh
recipient zero. Thus x cannot be marked at an ordinary attempt,
since $c<r$. For ties choose a before y. If U is the public Q
probability of u zero at an ordinary mark, the table gives

$$
U\le 1-r/s<.21073\quad(a),\qquad
U\le (v-r)/(v-c)<.24598\quad(y).
$$

Yet at return u must be zero with probability at least r.
Even a highly adaptive policy can return only part of this
population.

## Transferring the count

The pointwise bounds above are under Q. To use them under P,
take **all** ordinary marks, even on subsequently abandoned
intervals. Separate them by chosen coordinate and current fresh
type j, both known before the answer. For one class let G be
its expected size, D its expected number with source zero and
L its expected misses counted with multiplicity, all under P.

At most two intervals can be marked in one ordinary test.
Indeed three distinct marked bits must all be zero on a miss.
Flipping any subset up, keeping the fresh recipient zero, gives
miss probability at most $m_js^3<\ell_j$ for floor $\ell_j$.
This uses the public flip before any additional revelations.

The public record therefore gives $L\ge\ell_jG-o(H)$.
Use a second proof record revealing the marked sources together
with the answer at each such test. For table entries f,g in
column order, conditional on this record **before** the step,
the expected miss indicator under Q is at most

$$
m_j E_Q[f\,1_{\{u=1\}}+g\,1_{\{u=0\}}\mid\text{record}].
$$

This follows by dropping all other padding. Sum over the at most
two current marks without conditioning on their future success.
The bounded increment transfer of REUSE_EXACT (chain rule,
Pinsker and Cauchy-Schwarz with $O(H)$ steps and $o(H)$ bits of
full divergence) gives $L\le m_j[f(G-D)+gD]+o(H)$.
No public floor is imposed in the second record. Consequently
$D\le .24598G+o(H)$ summed over classes.

At counted returns the public and full fresh records give at
least $rN-o(H)$ expected source zeros by REUSE_EXACT section 1.
Selection is predictable at return. Every such zero was a zero
at its own mark. Hence $rN\le D+o(H)$ and $G\le B$. Moreover
every marked source one was a one at its corresponding opening.
The same public and full fresh comparison at openings shows
$G-D\le(1-r)O+o(H)$. Combining gives the two stated rates.
This argument needs no independence of sources under P.

## A structural special case

Suppose at every pre-mark history, given b, the four-bit weights
are proportional to their native weights multiplied by 1 for
a one and $1-q$ for a zero, with $q\ge r$. For example this
holds when intervening likelihoods depend only on b and new
randomness independent of the opening source and block, with q
the opening source-zero probability. Then **no ordinary mark
is possible**. For each fixed b the zero probabilities of x,a,y
are ratios of affine functions of q with positive denominator.
At both endpoints r and 1 all six are below .614. Mixtures over
b preserve this strict bound. Thus in this case every return
needs a nonordinary first contact.

The general rate still allows linearly many returns. It gives
no such rate for pendant openings or for intervals whose first
relevant observation is nonordinary. Controlling those cases
and the total supply of ordinary contacts remains necessary.
