# Counting late misses by replaying the tree

Unreviewed AI-assisted research draft. We change the number
of defectives for counting purposes only. This gives a
cumulative bound even after the hit count passes d. We
obtain it from the root on one long path, and after an
early enough switch on a path with the double returns of
[Paid misses](PAID_MISSES.md). The two statements have
different hypotheses. The asymptotic cutoff remains open.

## 1. From the root

Take any identifying tree for d defectives on 3d items of
height H<=3d. Remove from a query the labels in previous
negative tests. Write w for its remaining width. There is
a path of length at least

    log2 binom(3d,d) - log2(2(d+1))

with both properties below.

* At every prefix with g uncovered goods and d-k labels
  forced defective by the history, g<=2k+1. In particular
  the one-defective search in [Ordinary timing](ORDINARY_TIMING.md)
  can have at most four remaining labels, and at most one
  good is uncovered at the leaf.
* For every selection of r>=1 misses anywhere on this path,
  their total reduced width W satisfies

    (3/2)^W < 2(d+1) H (2d+1) binom(H,r).                   (1)

Thus a sublinear number of misses covers only o(d) goods,
uniformly in the choice of misses. In particular every
miss has width O(log d). The length here is only the usual
information bound up to a logarithmic loss.

## 2. A barrier from one extra defective

At any ordinary state with K defectives and G goods, impose
any positive clauses. Write F_j for the number of compatible
inputs with K+j defectives on the same positions, F=F_0>0.
Run the tree with the actual count K. For a prefix v use
F_j(v) for the counts also satisfying its transcript.
Inputs from higher layers need not be identified or even
reach a feasible leaf. At any prefix-free collection of
nodes their counts sum to at most F_j.

For an input uniform among the F true inputs, the probability
that some prefix has F_1(v)>=C F_0(v) is at most F_1/(C F).
Just sum over first violations. This is the finite tree
version of a likelihood ratio maximal bound, related to
[Ville's inequality](https://arxiv.org/abs/1808.03204).
At the HHW root F_1/F=2d/(d+1). With C=2 at least 1/(d+1)
of the inputs stay strictly below the barrier at all times.

At a surviving prefix remove earlier missed goods. The
remaining g-sets of good labels form a family of size
F_0(v). Its lower shadow (all subsets with one fewer label)
lies in the extra-defective family, since all remaining
requirements are positive. Every g-set has g deletions,
each with at most k+1 preimages since forced defectives
cannot belong to a true good set. Thus g<C(k+1) for g>0.

There is also a bound that does not require identifying
forced labels. For g>=1 write F_0(v)=binom(x,g) with real
x>=g. The shadow has size at least binom(x,g-1) by the
Lovasz form of Kruskal-Katona (see [Keevash, Theorem 1](https://people.maths.ox.ac.uk/keevash/papers/kk-journal.pdf),
applied to the shadow for g>=2, with g=1 immediate).
Consequently

    x > g-1+g/C.                                             (2)

For C=2 this requires exponentially many true possibilities
whenever g is large, even if few individual labels are fixed.

## 3. Several misses at arbitrary times

Fix r distinct test indices among 1,...,H. Keep only
inputs reaching all these tests and missing at each.
For input D write W(D) for the size of the union of their
reduced pools, equal to the sum of the widths. For every j,

    sum_D binom(W(D),j) <= F_j.                              (3)

Indeed add any j labels from this union to D. The initial
positive clauses persist. Given only the enlarged input
and the indices, replay the tree. At each selected test
record all currently defective labels of the pool, remove
them from the enlarged input and force the negative answer.
At every other test give the answer of the current input.

This recovers the original path by induction. Unremoved
added labels cannot spoil an earlier miss, since each was
chosen at its first missed occurrence. Original hits stay
hits, and no original defective is removed. Every addition
is removed by the end. Hence both D and the additions are
recoverable. The same argument works if some test indices
never occur on other paths. Replaying without removing
the labels would not justify this injection.

Suppose F_j/F<=B^j for 0<=j<=G with B>0. Multiply (3) by
B^(-j) and sum. For uniform true input the expectation of
(1+1/B)^W times the indicator of the required misses is
at most G+1. By Markov and a union bound over r and the
indices, except on a fraction at most eta, simultaneously

    (1+1/B)^W < H(G+1) binom(H,r) / eta                      (4)

for all nonempty selections of misses. If H=0 there are
none. At the root use B=2 by successive binomial ratios
and eta=1/(2(d+1)). Intersecting with the barrier leaves
at least F/(2(d+1)) inputs. They need distinct leaves,
proving section 1. The sublinear assertion follows from
binom(H,r)<= (e H/r)^r.

## 4. Starting inside the double-return construction

Here is a conditional way to keep the earlier score. Follow
Ordinary timing until entry to its ordinary continuation,
after the switching answer if there is one. This also
covers an early crossing stop or the disappearance of
all marks by other steps. Work in the forward simulation.
If the continuation is already terminal there is no
ordinary suffix to bound. Otherwise let e be the number
of exterior positive clauses at entry, and put s=K-e.
The hit ledger there gives

    s >= d+X-h.

For s>=0 the successive ratios satisfy

    F_(j+1)/F_j <= (G-j)/(s+j+1).

Each word on the higher layer can delete at least
K+j+1-e defectives, as at most e have sole clauses.
The lower word has G-j possible additions. Thus for
G>0 take B=G/(s+1). Use C=4B, eta=1/4. At least half
of the true inputs satisfy the barrier and (4) together.
Choose a longest continuation among those inputs. Its
length is at least log2 F - 1, exactly the ordinary base
budget of the marked induction. Designate no new free pair
misses in this suffix. Retain all earlier designations.
All suffix misses now belong to R.

This replaces the b=0 policy, including its free pair
projections. It preserves the double-return lower bound
M>=S/2.78 and the score inequality (2) of Ordinary timing
with the revised N. The earlier branch choices are unchanged.
We do not assert majority timing throughout this new suffix.
The barrier and (2) refer to the reduced continuation tree.

One can replace e in the ratio estimate by the maximum
induced matching size in the bipartite incidence graph
of clauses and items. Indeed pick a sole clause for each
protected defective. Among these chosen vertices only the
paired incidences exist. This refinement does not require
computing the history's forced defectives.

In particular, for any fixed epsilon>0, if the ordinary
continuation starts with h<=d+X-epsilon d, then B<=2/epsilon.
Here h counts simulated prior hits as in the ledger.
On the lifted path **any o(d) misses of width at least ten
together cover o(d) goods**, and u=O_epsilon(log(d+2)).
Before ordinary entry there are no such misses except
possibly the switching answer. If that answer misses it
has width at most 2/epsilon by Ordinary timing (1) and
2^(1/w)-1<=1/w. Inside the ordinary suffix use (4) with
H<=3d. At its leaf g<4B if g>0 since k=0.

For clarity about lifting, the insertions in Paid misses
are hits and preserve reduced widths. A terminal extension
after identification has at most the uncovered goods left.
A final miss changed to a hit restores at most its reduced
width in addition. The largest simulated miss is
O_epsilon(log(d+2)) by (4) and the prefix bounds. Subsequent
changes of a final miss within an appended segment only
restore goods from the same available set. Thus all appended
misses together and the final uncovered goods use at most
O_epsilon(log(d+2)) positions. This uses the terminal
exchange convention of [Wide timing](WIDE_TIMING.md).

## 5. What this leaves

At an early entry, if R+u is linear then a linear number
of misses must contribute to R. Otherwise bounded widths
supply o(d), and (4) rules out the rest. For example this
applies when S is linear and M<=.4 S by Paid misses (1)-(2).
When entry is late, K-e may be too small for a constant
B. The root argument alone supplies no double-return
guarantee. A next target is to control the higher-layer
ratios through the marked steps themselves, or charge
the loss when they grow. Even a uniform ratio bound would
still leave a linear number of narrow misses to analyze.

Run python -B -m unittest test_layer_replay. The checks
exercise adaptive replay, layer counts, the barrier and
small trees. They do not certify the general score or lift.
