# One observation beyond a return to an old pool

Unreviewed research draft with AI assistance. This extends the
**corrected** [Old pool](OLD_POOL.md). For the rows below neither
the conditional probability of the old pool nor a lower bound
on the number of its items is needed. All earlier dependencies
of that draft remain. There is no general bound on the frequency
of the uncovered cases.

## 1. Selection

Use the chain of m>=2 edges starting from the triple x,b,c in
[Long chain](LONG_CHAIN.md). Write e for its last position. On
the all-hit inspection path suppose the next query is exactly
a+R, where a is e or b and R is an eligible nonempty old pool
as in Old pool. Let U be its hidden OR. After a hit of a+R,
inspect one more proposed query. All these inspections use the
full families and deterministic optimal continuations. Choose
the entire block publicly before assigning the fresh group.
Keep earlier rules and use this as a fallback only. Missing
continuations do not qualify.

In the tables F_j means j additional distinct fresh free items.
Exchange b,c consistently throughout a block. A private entry
requires only containment in the follow-up test. Observe that
subset alone and re-optimize even on a miss, which earns no
depth. An exact entry requires equality. R in a follow-up means
the entire original pool. Choose a matching row and labels by
fixed tie breaks. Reserve all group slots and retire R as in
Old pool, even on the first miss.

| Return | Private follow-up subset | Length |
|---|---|---|
| e+R | e or x or F_4 | m>=2 |
| e+R | b+c or b+F_2 or R+F_2 | m>=3 |
| b+R | b or x+F_2 or c+F_3 or e+F_2 or F_4 | m>=2 |
| b+R | R+F_2 or R+x or R+e | m>=2 |
| b+R | x+F_1 or x+e or R+F_1 or R+c | m>=3 |

| Return | Exact follow-up | Length |
|---|---|---|
| e+R | R alone | m>=2 |
| e+R | b or F_1 or F_2 | m>=2 |
| e+R | b+F_1 | m=2 or m>=4 |
| b+R | c or c+F_1 or e or F_1 or F_2 | m>=2 |

The Long chain estimate survives without an additional running
charge, with the revised selections and exclusions. In particular
the old pool can be a **single** previously examined exterior
item of intermediate probability. An example outside these
tables is e+R followed by R plus just one fresh item. The
special exclusion at m=3 is a gap in the certificate only.

## 2. Multipliers for three possible continuations

Let j be the number of new positions in the chosen follow-up.
The new group has m+3+j slots, excluding R. With the notation
of Joint draws its target and first-miss means are

    M = 1/2 + (m+4+j)p,   M0 = 1+(m+j)p,
    delta = M-M0 = 4p-1/2.

Indeed the first miss leaves a positive pair of mean 1+p
and m-1+j unrestricted bits. Class 0 is this miss with the
usual isolated pair credit. Its normalized mass is one.
Class 1 hits all m edges. Its other observations have labels

    0   return miss
    1   return hit and follow-up miss
    2   return hit and follow-up hit.

For private rows use only labels 0 and 2. For exact R alone
after e+R use labels 1 and 2. For all other exact rows use
0 and 1. Give the lower and higher of the two selected labels
comparison weights 1-r and r, respectively, and give the unused
label zero. The same r is used for either value of U.

For fixed U and each selected label i sum over all new
assignments satisfying the initial triple, the m hits and that
label. For weight w the summand is

    2^(m+2+[i>0]) p^w q^(m+3+j-w).

This is the product probability times two to the earned depth
plus one. Write Z_i for the sum and W_i for its weight moment.
No class 1 contraction is used. Form Z,W by mixing the two
sums and moments with the comparison weights, without first
normalizing the individual labels. In class 1 draw proportionally
to the summands multiplied by their label weights. This is
possible because the certificates below give

    Z>1,    M1=W/Z>M.

Choose class 1 with probability l=delta/(M1-M0), otherwise
class 0. Both M1 and l may depend on U. The mixed mean is
exactly M even given the old data.

## 3. Why the same public code pays both ways

Give class 1 comparison probability c/m and use its two label
weights inside that class. Class 0 has comparison probability
1-c/m. Neither c nor r uses U. Conditional on the old data,
the log of the label weight cancels between assignment entropy
and the log comparison probability. Thus the payment above
the group target, averaged as in Old pool section 3, is at least

    l log2 Z - KL(Bern(l) || Bern(c/m)).

Zero code weights are used only for strings of zero probability
in the random draw. All other outcomes are handled by the
deterministic tail argument of Joint draws. The test checks
a lower bound on m times this quantity,

    (m l) log2 Z - 1.443 (m l-c)^2 / (c (1-c/m)) > 0,

for both U=0 and U=1. This uses ln t <= t-1 in the divergence.
Consequently averaging over U needs no threshold. This differs
from checking a separate best code for each old answer, which
would generally omit an information cost.

## 4. Certificate for all lengths

Run python -B -m unittest test_second_return test_old_pool.
The former checks 28 rows with masks x,b,c,R,e represented by
bits 1,2,4,8,16. Floating point proposes r and c. Only rational
inequalities with outward bounds accept a certificate. There
are 2764 row-length checks through length 100, each with both
old values. These are checks of the local estimates only.

For each leaf and fixed old value enumerate the group assignments
at lengths 2 and 3. Holding the endpoints and extras in the exit
rule fixed, the path matrix identity of Long chain and the
weight derivative in Old pool give

    Z_m = 2p Z_(m-1) + 4pq Z_(m-2),
    W_m = 2p W_(m-1) + 4pq W_(m-2) + Z_m.

The formula holds before mixing, so any fixed r works throughout
a recurrence. The additional free bits are included in the
weight derivative. Compute each leaf up through 100 and mix
at the desired length. The test encloses p and q separately
and rounds the nonnegative recurrences outwards.

For m>=101 use r proposed at length 100 and c=.62. For each
U the same r is used also at the two tail anchors 30,31.
The convex recurrence encloses Z by these anchors. The mean
recurrence from Old pool has theta=2p Z_(m-1)/Z_m. The test
checks .617(2-theta)<1 and .619(2-theta)>1 using the anchor
bounds. Induction starting at 30,31 then yields

    .617m-1.1 < M1-1-jp < .619m+1.1.

It follows that .600 <= m l <= .637 for m>=101. The score is
positive even using the lower mass, the smaller coefficient
of log2 Z and the larger squared distance to c from this
interval, and using m=101 in the denominator bound.

Thus l=O(1/m) uniformly. The conditional variance bound,
growing cutoff, public answer entropy and ordinary transfer
arguments of Long chain and Old pool still apply. The group
has at most m+7 slots. Its after-cutoff answer length is at
most m+2 and every new dependence on past slots runs through
the retired old pool. No ordinary packet still awaiting a first
separation may be used as an old slot. Private extra labels
are ignored. This argument does not provide a probability-free
rule for every possible continuation.
