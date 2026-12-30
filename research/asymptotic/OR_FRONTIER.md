# Legal OR splits at the end of the induction

Unreviewed AI-assisted research draft. We classify tightness
for one base defective, give a projection test on prospective
openings for general bases, and bound how much of a tree must
be investigated if the only bound at the frontier is counting.
The asymptotic conjecture remains open. No priority claim.

## 1. The problem and a root restriction

At base (k,g) put D=k+q defectives and g goods on D+g
labels with q disjoint pools required positive. Multiple
defectives per pool are allowed. Put F(k,g)=M(k,k+g).
The family is tight if it can be solved in F(k,g)+q tests,
the lower bound by the isolated-pair lemma in the
[project paper](../../paper/HHW.typ). See also
[Two comparisons](TWO_COMPARISONS.md). Assume k,g>=1 and
pool sizes at least three after contracting isolated pairs.

A tight tree cannot start by testing two members of one
pool. Its hit would keep the full lower bound by requiring
that pair positive. There is a further necessary condition.

**Projection of the opening.** Select any sublist of pools
to retain. In each retained pool, optionally shorten to
a size at least two. The original opening must work within
the tight budget on the smaller list, with the same tested
labels, whenever deleted pools each have two unqueried
members and the new base is still (k,g). Labels released
by shortening are ordinary labels. For each deleted pool
one unqueried label leaves the ground set.

Indeed, require a pair of unqueried members positive in
each deleted pool. In each nonempty child of the opening,
the pair is disjoint from all positive constraints, even
the opening on a hit. On a miss remove the queried labels.
The isolated-pair lemma removes a defective and a test
per deleted pool, leaving the partner unrestricted.
Both children refer to the same smaller problem and the
same opening. To check the good-item hypothesis, a tight
opening is informative and hence has size at most g.
If its miss removes all g goods, that smaller child is
already a singleton and needs no contractions. Its budget
is nonnegative since k,g>=1. Each feasible smaller input
lifts by adding back the designated defectives, so no
required child is lost. The lower bound for the retained
list gives tightness. This also works for a full prefix
if two fixed members of each deleted pool are untouched
throughout it and the residual budgets after subtraction
are nonnegative. Apply the argument at the frontier,
removing known goods from the positive clauses.

In particular, one cannot choose different opening sizes
for different sublists. With the empty sublist the opening
size has to occur in some optimal ordinary F(k,g) strategy.

## 2. Complete classification at k=1

Let h=ceil(log2(g+1))=F(1,g). Among nonempty lists with
all sizes at least three, the only tight possibilities are

* one triple if and only if 3g<=2^(h+1),
* one four-item pool if and only if g is a power of two
  and g>=2.

In fact the heights of the single triple and single four-pool
are exactly ceil(log2(3g)) and ceil(log2(4g-2)), respectively.
All assertions refer only to lists fitting on the ground set.

### Single triple

There are two defectives on g+2 labels. The three pairs
inside the triple and 3(g-1) pairs across its boundary
give 3g inputs. We construct a height b tree at
g=floor(2^b/3) for b>=2. Smaller positive g follow by
padding with known goods. For b=2 the missing member of
three is found in two tests.

For b>=3 put B=2^(b-2), y=floor(B/3), so g=B+y.
Call the triple x,u,v. Divide the outside labels into Y
of size y and Z of size B-1. Test x together with Y.

* On a miss the pair u,v is positive. Probe u, then locate
  the other defective among at most B labels by binary
  search. This costs at most b-1 further tests.
* On a hit each Y label has three possible partners x,u,v.
  Each Z label has just x. The remaining inputs are xu and
  xv. Pair each Y label with a distinct Z label to form a
  block of four inputs. Group the unused Z labels in fours,
  reserving the last one or two for a block with xu,xv.

There are B/2 blocks. Indeed B-1-y is congruent to one
or two modulo four: B is a power of two and 3y is
B-1 or B-2. More directly the number of hit inputs is
B+1+3y, equal to 2B or 2B-1. Only the block containing
xu,xv can have fewer than four inputs. At each binary
split of blocks, query all outside labels of the half
avoiding that special block. This takes b-3 tests.
For a block with Y label a and Z label c, query u,c.
The hit is au or cx, the miss ax or av. One singleton
finishes. All other blocks have common member x and at
most four choices for its partner. Thus two tests finish
any block, proving the bound.

### Single four-pool and larger pools

For the four-pool, six internal pairs and 4(g-2) crossing
pairs give 4g-2 inputs. Its count bound is ceil(log2 g)+2
for g>=2. At g=2 individual testing works. At larger
powers of two, test g/2 outside labels. A miss halves g,
and a hit leaves one defective among four and one in the
tested half, solved separately. Induction and padding
give the count bound. Comparing to h+1 proves the criterion.

For a five-pool one needs g>=3. There are 5g-5 inputs,
more than 2^(h+1) for g=3,5 and all g>5 (use 2^h<=2g).
At g=4 every pair of six labels is possible. A depth-four
tree needs an initial split of 7 versus 8, whereas a
singleton hits five inputs and any larger test at least
nine. Larger pools contain this five-pool restriction
at their own g.

### Two or more pools

By the opening projection it suffices to exclude two
triples. There are three defectives and g>=4 goods.
The input count is 9(g-1): either use one outside label
and one in each triple, or put two in one triple.
For tightness this cannot exceed 2^(h+2)<=8g.
This leaves g<=9, and direct substitution leaves only
g=4,8.

At g=4 there are 27 inputs and capacity 16 per child.
A single outside label hits nine, a triple member hits
12, one from each triple hits 19, and a member with
the outside label hits 18. Thus only a single triple
member works at the first split. Its miss leaves a
positive pair and a triple. Contracting the pair gives
the single triple at g=3, needing four tests in addition
to the contraction. Only four tests remain.

At g=8 there are 63 inputs and capacity 32 per child.
A test with no triple member hits a multiple of nine.
With one triple member it hits 24 plus six per outside
label. With one member of each triple it hits at least
39. None gives 31 or 32. Testing two from one triple
was already excluded. This completes the classification.

## 3. How many legal splits are needed?

For a family with proposed budget H, require an actual
adaptive OR tree for L levels. Early identification is
allowed. At each depth-L node accept at most 2^(H-L)
remaining inputs. This is equivalent to allowing arbitrary
binary questions for the final H-L levels. It interpolates
between counting at L=0 and a full decision at L=H.
A failed check at any L is a valid lower bound.

Here is the first failing L for the negative cases in
[Four excess](FOUR_EXCESS.md), using k=2 and H=F(2,g)+q.

| g | list | H | inputs | first failure |
|---|---|---:|---:|---:|
| 5 | (5) | 6 | 55 | 1 |
| 5 | (4,3) | 7 | 106 | 4 |
| 5 | (3,3,3) | 8 | 189 | 7 |
| 6 | (3,3,3) | 9 | 297 | 8 |

Even seven exact OR levels followed by counting can miss
an obstruction on eleven labels. The table is computed without projection.

**A smaller proof of the last failure.** Enumerating optimal
openings for the two-triple sublist at k=2,g=6 in budget
eight gives exactly the following pairs (size, pools touched):

    (1,1), (2,0), (2,1).

By section 1 this holds on every two-triple projection of
the same opening. A singleton misses at least two triples
in the sense of touching neither. A query touching two
triples fails on that pair of triples. Thus the only
possible opening is a pair touching at most one triple.

On its hit, if disjoint, contract the positive pair. If
it touches one triple, apply [Star lift](STAR_LIFT.md)
to the shared member, replacing the pair and triple by
a triple on their three remaining labels. Either way,
one loses a defective and another test, giving three
triples at k=1,g=6 in budget seven. Two levels of
OR search followed by counting already exclude this
(108 inputs). Thus the original failure can be certified
using only searches on at most ten labels.

Here is a direct check of the 108-input step. Write A,B,C
for the triples and z for the outside label. A triple
member x hits 45 and z hits 27. Two members of one
triple hit 81, members of different triples hit 72.
Thus only x alone or x together with z can split at 64.
The former miss and the latter hit each leave 63 inputs.
Each would need a split with 31 or 32 hits. Take x in A.
The singleton hit counts in those two children are

| label | x miss | x or z hit |
|---|---:|---:|
| x | 0 | 45 |
| other member of A | 36 | 18 |
| member of B or C | 27 | 24 |
| z | 18 | 27 |

After ignoring x on its miss, any two distinct labels
hit at least 36 in either child. To check the lower bound
on the miss, pairs outside A hit at least 39 (z and a
triple member attain it). On the hit, two other A members
hit 36, as does one other A member with a B or C member
or z. Two B or C members hit at least 39, and z with a
B or C member hits 42. Larger pools cannot help. These
counts also follow by separating the 27 inputs containing
z from the 81 with a doubled triple.

## 4. A general limit on prefix search followed by counting

For any restricted family of D defectives and G goods, set

    W = 2D + G/2,     c = 15/16.

For 0<=L<H the prefix check necessarily succeeds whenever

    H >= c W + (1-c)(L+1).                                  (1)

To prove this, ignore all extra constraints and apply the
ordinary pair algorithm. After a miss, remove two goods
for one test. On a hit probe one pair member and remove
a defective for a total of two tests, retaining a known
good as padding if desired. At each completed step W
has decreased by at least the number of tests used.
Stop if the assignment is known. Otherwise complete the
step reaching level L, possibly using one extra test.

At a completed step of depth l with residual parameters
D',G', the number of inputs is at most

    binom(D'+G',D') <= 2^(c(2D'+G'/2)) <= 2^(c(W-l)).

The first inequality follows by the binomial expansion
since 2^(-15/8)+2^(-15/32)<1. The terms are below .273
and .723, respectively. By (1) the last bound is at most
2^(H-l) for l<=L+1. If the last step straddled the
frontier, add its two child counts. One may keep forced tests for this calculation, then
replace them by informative splits as in section 5. This proves (1).

For a terminal list in [Two comparisons](TWO_COMPARISONS.md),
D=d-i+q, G=g-2b+a and H=t-2i-b+q. In particular

    W-H = 2d+g/2-t+q+a/2.

The unknown i and b cancel. At g=2d with initial saving
s=3d-1-t and target excess N, every proposed terminal list
passes whenever

    0<=L<H,     L <= H-1-15(s+1+N+1/2).

Indeed q<=N and a<=1. When s and N are sublinear in d
this covers all but a sublinear final portion of the
budget. This is a limitation of this particular relaxation.
It does not rule out a proof by stronger residual bounds
or symbolic arguments. The classification in section 2
is at a small base and does not resolve the large bases
of the induction. The cutoff is still open.

## 5. Verification

Run python -B -m unittest test_or_frontier test_four_excess.
The new checks simulate the triple construction for budgets
2 through 10, including consistency of the query at every
shared answer history. Independent split search checks
the indicated single pools through size six for g<=8
when feasible, the two exceptional double-triple cases
and the prefix table. It enumerates OR masks, memoizes
the surviving inputs and checks both children. Constant
queries may be omitted: a forced step can be replaced
by any informative split and its continuation restricted
to the two sides. Integer comparisons check the numerical
constants. These are finite checks of the draft, not a
formal proof of its unbounded statements.
