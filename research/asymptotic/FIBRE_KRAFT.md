# Conditional entropy for staggered tests

Unreviewed AI-assisted research draft. This extends the
[batch miss rule](BATCH_MISS.md) to a prescribed adaptive block
of assigned observations. It removes a need to pay separately
at each time in that block. It does not handle arbitrary
intervening operations on pending groups or solve the asymptotic
conjecture.

## 1. A finite block

Use the setting of [Two originals](TWO_ORIGINALS.md). Before
processing a real query, inspect a bounded binary subtree of
the actual strategy. Use only assigned observations in this
block, with no projections, silent steps, reports or other
inventory edits inside. Apply the comparison from the public
start, not retrospectively. Use it in place of the ordinary
scores for these steps. Stop at a prefix-free cut. A terminal
path must use its actual depth, without fictitious tests.
All choices below, including the set of allowed paths, are
fixed publicly before looking at the private list.

Select unlinked assigned bits for redraw. Let h retain the
outside list and the selected weight. The feasible words
at that h form a fibre of size F_h. Use all words satisfying
the old constraints, regardless of incoming sampling support.
Keeping h preserves the total, the pending statuses and
the discrepancy. On redrawing, simulate the actual tests,
retain their public answers, and keep the assigned word
including fixed bits. Each positive answer adds its OR and
each miss fixes the tested bits good. This gives the usual
successor families. All queried bits may be taken unlinked
to avoid touching a pending partner. No auxiliary private
choices are publicly revealed. Plan the bounded block within
the stopping and reporting rules, or count it as one bounded
operation with zero discrepancy increment. If this cannot
be done use the old policy. No pending price is earned here.

Let t index allowed transcripts of depth d_t. Write n_ht
for their word counts within the fibre. If nonnegative
public weights q_t summing to one satisfy

    Z_h = sum_t q_t 2^d_t n_ht >= c F_h                    (1)

for every relevant h, c>0, one can use only allowed paths
and earn at least log2 c bits in expected depth plus
conditional assigned entropy. Within h give each allowed
word on path t probability q_t 2^d_t / Z_h. Zero weight
paths can be removed.

Indeed let X,X' denote the old and new lists, Y the resulting
public transcript, and p_t its actual probability. All
entropies are conditional on the starting public information.
The old entropy is at most H(h)+E log2 F_h. The new one is

    H(X'|Y) = H(h) + E[log2 Z_h - d_Y - log2 q_Y] - H(Y),

since Y and h are functions of X'. Adding depth and subtracting
the old entropy gives at least

    E log2(Z_h/F_h) + KL_2(p || q).

This does not require independent bits, uniform old words,
or equiprobable answers. On a given path information about
h can be revealed. Subtracting the full transcript entropy
rather than just entropy conditional on h accounts for it.

For the restricted problem preserving h, using only these
paths, and taking arbitrary incoming laws on the listed
fibres, the best uniform factor is exactly

    max_q min_h Z_h/F_h.

For an upper bound, take any distribution on h with uniform
incoming words within each h. For any output use its own
path probabilities as q. The log-sum upper bound within h
then gives score at most E log2(Z_h/F_h), since the full
transcript entropy cancels. Jensen bounds this by the log
of the expected ratio. Choose the incoming mixture by
finite matrix minimax for entries 2^d_t n_ht/F_h. This
matches the lower bound. If a fibre has no allowed word,
avoidance is impossible there. This converse is local. It
does not assume all such priors arise in an HHW strategy.

## 2. Excluding a run of misses

Set K=sum_t 2^(-d_t) on the allowed paths and take
q_t=2^(-d_t)/K. Now the redraw is uniform on the G_h
allowed words, and (1) with c=1 needs just G_h >= K F_h.
For L consecutive probes stopping at first hit, exclude
the all-miss path. Then K=1-2^(-L). Thus one only needs
the final all-miss fraction in each fibre to be at most
2^(-L). There is no separate condition for earlier prefixes.

Other assigned tests can intervene. For example ask an
outside selector after the first miss, then a second probe,
allowing 1, 001 and 011. Their total Kraft weight is 3/4.
More generally, in a full syntactic tree which stops on
the first designated hit and otherwise reaches L designated
probes, independent fair answer bits give probability 2^(-L)
to no designated hit, even if the probe times depend on
earlier answers. This computes Kraft weights, not actual
OR probabilities. If a path stops early use the actual cut
and recompute K. For adaptive probes check all-miss counts
for the actual paths, not one guessed union of tested items.

For a concrete family, take t distinct singleton probes and
m disjoint pairs with the cover conditions of Batch miss,
using no guards. The all-miss words require all m pairs
positive and the all-on probe pattern frees their endpoints.
At each weight compare the coefficients of

    z^t (1+z)^(2m) >= (2^t-1) [z(2+z)]^m.

This suffices for excluding the all-miss path of t successive
tests. The *same bound* works when arbitrary bounded outside
observations intervene as above, provided the designated
probes on every no-hit path cover exactly the same t items.
For t=1 through 8 the first sufficient m for this coefficient
check is respectively 2,6,9,11,14,16,19,22. These are not
asserted optimal for (1). The proof also works when the two
polynomials are replaced by the guard and star bounds there.

## 3. Examples at exact count

Use seven inside labels represented by low bits, with two
defectives. Take one defective selector among two additional
labels to choose X or Y. Any specified family of these
nine-bit words at weight three is representable by positive
pools: for each excluded weight-three word require a hit on
its complement. This is a constrained-state example only.
Ask the lowest bit, then on a miss the next bit.

In FibreKraft.lean the counts for hit, miss-hit, miss-miss
are (1,5,2) and (5,1,2). At X forcing the first hit retains
only 1/8. At Y after a miss forcing the second hit retains
only 1/3. Neither separate restriction works uniformly with
outside fixed. The block works at equality with q=(2/3,1/3).
The mixture X:Y=1:3 realizes those path probabilities. The
Python test also inserts the selector test between probes.

For a strict improvement over this Kraft choice, the second
example x2,y2 gives (1,4,3) and (6,1,1). The first fibre
keeps only 5/8, below 3/4. But q=(6/11,5/11) gives adjusted
counts (2*6+16*5)/11 and (12*6+4*5)/11, both 92/11.
Hence c=23/22. The mixture X:Y=4:7 makes the two column
averages equal to that factor, proving optimality within
this block. Neither permitted path by itself suffices.

## 4. Lean scope and reproduction

Run from this directory:

    lean FibreKraft.lean
    python -B -m unittest test_fibre_kraft test_batch_miss

[FibreKraft.lean](FibreKraft.lean) uses only Std. It proves
a natural-number AM-GM inequality, a finite multiplicative
entropy certificate, its first-hit specialization, and
arithmetic for both examples. No native evaluation is used.
The real logarithm translation, OR tree semantics, optimality
argument, block eligibility and global transfer are paper
arguments, not formal theorems here.

Specifically for rational probabilities replicate output
atoms to N equally weighted occurrences. Group by path t
with n_t occurrences. With D a common denominator take
slots_t = D q_t and K=D in the Lean theorem fibreKraft.
At each occurrence let f=F_h and g=Z_h/c, clearing a common
denominator of the pair. Then K f <= D g by (1). Choose a
common positive scale making these entries integers:

    x/scale = (N/n_t) q_t c F_h/Z_h.

This is exactly Valid after multiplication. The proven
product bound says the geometric mean of x/scale is at
most one. Taking logs gives the entropy comparison for
uniform old words, and arbitrary old words only improve
it. For firstHit use D=2^L, K=D-1, slots_t=2^(L-d_t),
f=F_h, g=G_h. This different normalization gives the
same inequality at c=1. The empty rows cause no division.
The finite real-law proof in section 1 does not need
rational inputs or an approximation step.

## 5. What transferred from GLN

Source review at [constantterm/gln revision 9924a35](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451).
This is an independent implementation. No GLN code or
dependency is included.

* [Challenge.lean](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L14392-L14417)
  uses product-uniform coordinates. Its Reads premise requires
  equal masses of all attained fibres. Even one singleton
  observation at d=1,n=3 has probabilities 1/3 and 2/3,
  so that premise is unavailable in general.
* [FiniteEntropies](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FiniteCovers/Entropy/FiniteEntropies.lean)
  defines joint-minus-marginal conditional entropy in bits
  over finite uniform samples. Replication above realizes
  rational correlated laws on such samples.
* [Chart/Entropy](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FiniteCovers/Algebraicity/Shtukas/Chart/Entropy.lean)
  gives a proof of condEntropy_le_gibbs with positive
  prediction weights on conditional fibres. It uses natural
  logs. The normalized case is the cross-entropy inequality
  used here after conversion to bits. Its metric comparison
  uses [System.dist_read](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/FiniteCovers/Algebraicity/Shtukas/Readings/ReadingSpaces.lean),
  a field of the structure, not a distance bound available
  automatically in HHW. No such assumption is used here.

The reference-prediction idea already occurs in our earlier
comparisons. The contribution here is the explicit block
criterion, its restricted converse and the integer check.
GLN was inspected at source level, not built or validated
as a whole.

## 6. Compatibility check

The Windows Lean 4.12.0 and 4.37.1 binaries both accepted
FibreKraft.lean. For fibreKraft, firstHit and tightExample
both reported only propext, Classical.choice and Quot.sound.
The concrete weightedWitness used no axioms. The list for
weightedDual differed by Classical.choice between versions.

Separately both binaries accepted the unchanged [upper
certificate](https://github.com/cspergel/hhw-conjecture/tree/259b2442f1901b81461084cc92aec4bc6d734fe1/formal)
using its own prepare.py and lean -s 65536 ./HHW.lean.
That proof uses native_decide. The 4.12.0 output for
HHW.upper includes Lean.ofReduceBool. The 4.37.1 output
includes upper._native.native_decide.ax_1_1 and
Classical.choice. Both also include propext and Quot.sound.
Success on both does not remove the native trust assumption.
Keep the original release toolchain for reproduction and
test new drafts against both before changing the default.
