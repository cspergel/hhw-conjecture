# Paying a return with later tests of the old pool

Unreviewed research draft with AI assistance. This alternative
to local follow-up tables permits arbitrary delays and arbitrary
padding on the paying tests. It has a remainder for insufficient
reuse. It does not show that every return is paid.

## 1. Scope and bound

Use [Second return](SECOND_RETURN.md) and its dependencies,
including the corrected [Old pool](OLD_POOL.md). At public
block boundaries allow one more optional selection. Fix all
choices by rules on the observable history. No choice may use
the hidden assignment or the sampled future answers.

Inspect a chain from the triple x,b,c through m fresh free
positions y1,...,y_m as in Long chain, ending with the exact
query a+R. Here 1<=m<H, e=y_m, a is e or b, and R is an
eligible nonempty old pool in Old pool section 1. Allow b,c
to exchange names. In particular m=1 is allowed. No odds
condition and no inspection beyond the return are necessary.
Retire R and exclude the chain group from further counts as
in Old pool.

Call this block active only if the m chain edges and the return
all hit. Give each activation a charge C.

| a | m | C |
|---|---|---:|
| e | 1 | 1.60 |
| e | 2 | 1.93 |
| e | >=3 | 1.80 |
| b | 1 | .85 |
| b | 3 | 1 |
| b | 2 or >=4 | 1.50 |

Section 3 permits at most two later observations per activation.
Give a later observation one credit, reduced to .80 if it
separates a previously unspent packet. Write V_i for the sum
of those credits assigned to activation i, possibly zero.
Subject to the same earlier dependencies the estimate becomes

    n-T + (3d-n+F)/2 + max(-D0,.001 D0)
        + E[sum g(r,K)] + .007 E[L]
        <= .045 E + E[sum_i (C_i - V_i)] + O(sqrt(n)).

E without brackets counts the exposed arms. The g and L
credits refer only to ordinary Split width steps and the
specified Joint draws selections, respectively. Do not also
count a block or paying observation there. The signed sum
on the right is only over activations, not every attempted
selection. Taking positive parts individually also works.

Thus two assigned observations pay even after arbitrarily
many intervening tests if neither separates a packet. They
still pay with one separation except in the e,m=2 row.
For b,m=1 or 3, one assigned observation without separation
suffices. Earlier local rules remain available without the
new remainder if used instead. Different policies can yield
different histories.

## 2. The draw that makes reuse valuable

Write U for the hidden OR of R. Conditional on earlier data
use two classes on the new m+3 slots.

* Class 0 misses x+y1, with the usual contraction on b,c.
* Class 1 hits all chain edges. For U=0 require a good and
  take the return miss. For U=1 leave a unrestricted and take
  the return hit. There is no contraction in class 1.

Here "require a good" means the item denoted by a must be
good. In the public comparison restrict only to the observed
answers, so a return hit does **not** publicly fix U=1 in the
full minimax family. But the random draw assigns probability
one to U=1 on activation. This distinction permits later tests
to be informative for minimax while having zero answer entropy
under the draw. The deterministic tail is handled separately.

For a class j assignment of weight w put

    V = 2^(1+d+h) p^w q^(m+3-w) t^w,

where d is the number of real observations (1 or m+1), h
is the contraction double indicator, and t is the tilt for
the current U. Use the same tilt in both classes. Within
each class draw proportionally to V. Let Z_j be its sum,
M_j its mean weight, and G_j=log2 Z_j-M_j log2 t. With
M=1/2+(m+4)p choose class 1 with probability

    l = (M-M_0)/(M_1-M_0).

The certificates give M_0<M<M_1. Thus every random draw has
the target mean even given U. For comparison coding, give
class 0 probability 1-z, class 1 ending with a miss z(1-r),
and class 1 ending with a hit zr. Use the same z,r for both
old answers. It suffices to prove, separately for U=0,1,

    (1-l) G_0 + l (G_1 + U C + log2 r_U)
        - KL(Bern(l) || Bern(z)) >= 0,

where r_0=1-r and r_1=r. Indeed the expected charge given U
is l U C, so this is precisely the Joint draws entropy
calculation with that amount added back. The expectation of
the actual block payment is at least minus its expected charge.
There is no claim of a pointwise height inequality for each
class separately.

## 3. Assigning later observations

Maintain the pending activations as a public list. Remove fixed
goods from their pools. If the pool is empty, close its entry
without further credit. At an ordinary block boundary inspect
the proposed query after deleting fixed goods and skipping
forced tests. If it contains a pending pool, one may assign
it to **one** such entry. For example choose the oldest.
An assignment replaces all other handling of this query.
Never assign an observation internal to a different block.
The policy need not reserve consecutive observations.

On a first assignment when a second may be useful, observe
privately the remaining pool together with at most one extra
tested slot. Prefer a slot not causing a first separation.
For a fresh triple designate that slot as its pivot as usual.
If no extra is retained, the pool becomes known positive on
a hit, so close the entry. Otherwise a hit need not establish
that the pool itself hits in the full family. Keep the entry
for one more assignment. On a last assignment observe just
the pool and close the entry. Misses close the entry as well.
In all cases re-optimize immediately. A subset hit certifies
the real hit and earns one depth unit, a miss earns zero.
Ignored positions are untouched. The optional extra follows
the ordinary draw conventions. A miss on a pivot still uses
the ordinary contraction rule if applicable.

The old positions cannot themselves cause a first separation.
The one extra can cause at most one. In that case mark its
packet spent and apply the same D debit as in Split width.
This is why only the first credit can have a discount. No
overlap or collision of pending pools creates a second credit
for a single proposed test. For example if the first assigned
test observes R+v and a later one observes R+w, one may
observe R alone on the latter. If R becomes forced meanwhile,
the missing second test earns nothing.

## 4. Transfer

At a random activation every assigned observation later hits
under the draw. The hidden positive member of R survives
deletions of known goods. Eligible old slots are not part of
a later pair contraction, and no rule changes their underlying
bits. A pending entry can be closed or preempted, but earns
credit only on an actual assigned observation.

To bound the answer entropies condition additionally on the
cutoff index as in Joint draws section 5. The public history
and that index determine whether the activating draw was
random. If so the assigned answer is certain even after the
cutoff. Otherwise charge the entire possible loss of depth
and entropy on its at most two assigned observations. The
number of late activations is bounded by the late reserved
size. Conditioning costs at most the entropy of the index
in total, counting all selected blocks and assigned observations
together by the mutual information chain rule. Ordinary
tangents remain at the public history.

For a separating assignment use the second record scheme of
Split width. Given the recorded pivot the reference expected
D is either zero or p. No old draw factor probes that unspent
packet. This remains true with earlier pending entries since
their data are confined to retired positions and the excluded
groups. After recording the newly spent pivot the reference
orientation law for a good pivot is unchanged. The same
chain rule and Pinsker estimate thus give a debit of at most
.20 per separating assignment in expectation, up to the
existing O(sqrt(n)) total error, using .20-p>.008. This is
an aggregate estimate. It does not require a pointwise bound
on the conditional probability in the fixed layer.

The new tests supply ordinary increasing restrictions and
consume at most one new slot or packet draw apiece. They
therefore preserve the ordinary reference argument. The new
group factors depend on the retired old positions just as
in Old pool. For unbounded m the tilt is one and l=O(1/m).
The variance, deterministic tail and likelihood estimates
of Long chain apply. The finitely many tilted groups are
bounded in size with strictly positive probabilities on the
two chosen classes. The same uniform reference fallback
handles late draws. Adding the block and later credits proves
the stated estimate.

## 5. Arithmetic

For the exceptional lengths use these values.

| a | m | z | r | t at U=0 | t at U=1 |
|---|---|---:|---:|---:|---:|
| e | 1 | .97 | .1820 | 1.27 | .56 |
| b | 1 | .77 | .2940 | 1.19 | .73 |
| e | 2 | .31 | .1398 | 1.01 | .90 |
| b | 3 | .22 | .2612 | 1.01 | .95 |

Enumerate assignments and verify section 2 using rational
logarithm bounds. For fixed z,r the score with lower bounds
on both G terms is concave in l, so both endpoints of its
enclosure suffice.

Otherwise t=1, G_0=0, M_0=1+mp. For m<=100 use the corrected
Old pool enclosures. Let z be the midpoint of the enclosure
for l when U=0 and take r=1-1/B-.000001 where B is the lower
bound on Z_1 when U=0. Check both endpoints for each U.
For m>=101 use z=.62/m, r=.157 for e or .22 for b. Use
.606<=ml<=.629 and the mass anchors from Old pool with the
same chi-square upper bound on the divergence as there.

Run python -B -m unittest test_later_reuse test_old_pool
test_second_return on one line. The tests check the arithmetic.
They do not verify the adaptive transfer or guarantee reuse.
The new bound can be weaker if many activations never receive
a paying observation. In particular a rule that relies on
future tests does not imply that an optimum must offer them.
