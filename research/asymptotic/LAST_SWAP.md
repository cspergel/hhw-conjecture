# The last negative test and simultaneous exchanges

Unreviewed AI-assisted research draft. We close the case
left out of the final counting argument in [Double returns](DOUBLE_RETURNS.md).
We also give a prefix bound for many simultaneous exchanges.
Neither result settles the asymptotic conjecture.

## 1. Hits forced even when all goods are covered

For 0<d<n work in a tree with forced tests pruned and no tests after
identification. We may prune before applying Double returns.
Fix any path for defective set D, of size d. Let h and m be
its hit and miss counts. A defective is protected if some
hit contains it as the only defective. Let r be the number
unprotected, and put

    C = h - (d-r).

Thus C counts all hits with several defectives and all
repeated protections after the first for each defective.
If the path has J selected returns as in Double returns,
then C>=J.

**Claim.** There is a path with at least d+C hits and at
least m-1 misses. It differs in the input by at most one
exchange, and retains at least J-1 selected double returns,
with their openings. The original path of length L in a
tree of height T satisfies

    r <= T-L+1.

In particular any longest path leaves at most one defective
unprotected. If r>0, the final test is a miss. If it covers
s previously uncovered goods, the stronger bound is

    T >= L+r-1+ceil(log2 s).

The path realizing this lower bound can simultaneously
supply the stated hit count. On a longest path with r>0,
necessarily r=s=1.

### Proof

If r=0 use the original path. Otherwise every good must
occur in a miss, since exchanging an unprotected defective
with an uncovered good would preserve the transcript.
Identification occurs by the time the last good is covered,
so that miss ends the path. Let X be the r unprotected
defectives and Z the s newly covered goods. Just before
this miss, all words

    D minus {x} plus {z},    x in X, z in Z,

are still possible. No earlier miss touches z and removing
x destroys no hit. The last query now hits. On this sibling
we have the full rectangular family of section 2. It forces
r-1 more hits and at least r-1+ceil(log2 s) additional
tests on one continuation. Counting the changed final test
gives h+1+r-1=d+C hits and retains all m-1 earlier misses.

Each selected return was earlier. Its two endpoints are
defective and its padding consists of earlier missed goods.
In particular z was not in the padding. Only a pair losing x
can fail, since every other selected triple still has its
own defective witness. Disjointness costs at most one pair.

### Application

For height at most 3d-S with S sufficiently large, apply
Double returns and then the claim. One input forces at least

    d + ceil(S/2.78) hits,

with at least ceil(S/2.78)-1 intact double returns. Also
on the **original** selected path let u be the number of
goods never covered by a miss, and E the sum over misses
of their reduced widths minus one. Reduced width counts
only newly covered items. Then

    E+u = 2d-m >= S+J-1.

Indeed T>=d+C+m-1. The loss of one disappears if r=0
or s>=2. Thus on a fully covered path the savings from
pooling negative items must pay for the double returns as
well as the proposed saving, up to one test. An uncovered
good contributes to u instead. This is a necessary expense,
not an upper bound on how many goods a miss can cover.

## 2. Exact exchange costs at any prefix

For a prefix on D, consider each still uncovered good z.
Write X_z for the defectives x such that every earlier hit
whose only defective is x also contains z. This is exactly
the set that can be exchanged with z, as follows by checking
each earlier answer. It includes all unprotected defectives.

Take s>=1 columns z with at least r>=1 choices each. Use
only the exchange words, optionally including D itself
(indicator b=1 if included, b=0 otherwise). Every identifying
tree on this family has one path with both

    at least r-1+b hits,
    at least r-1+ceil(log2(s+b)) tests.

The test bound is exact for the rectangular family where
all X_z are the same r-element set. Taking the s largest
column sizes works even when their exchange sets differ.
For b=1 and a prefix of length t with s uncovered goods and
r unprotected defectives, this gives in particular

    T >= t + r + floor(log2 s).

**Proof.** For r=1 there are at least s+b words. When b=1
a longest path can end in a hit by using the hit leaf of
a deepest separating node. Forced tests may be pruned.
For r>=2 a query containing any original defective can be
answered hit while retaining at least r-1 choices in each
column and retaining D if present. At most one x per column
could make that query miss. Induct on r.

A query avoiding D splits columns by membership of z in
the query, with D on the miss side if present. Choose the
side with more columns counting D as one, breaking ties
toward the hit. The chosen side contains a genuine column.
If D is discarded, the hit just spent pays for the decrease
in b. The chosen size is at least half, giving the length
bound by induction on s+b. These are all query types.

For the rectangular upper bound, binary search the s
columns and possible base word by testing subsets of Z.
Any split can be oriented so the base word is on the
miss side. Once a column is known, identify the single
good among its r candidate defectives by at most r-1
singleton tests. This proves exactness on the restricted
family. Other inputs in the actual sibling may cost more.

## 3. Simultaneous exchanges

At any prefix of length t select for each defective x a set
B_x of b_x<=2 uncovered goods, disjoint across x. Require
each of these goods to belong to every hit whose only
defective is x. Empty sets are allowed. Let F list, with
multiplicity, the intersections of earlier hits with D
of size at least two. Then

    T >= t + sum_x log2(1+b_x)
           + sum_{A in F} log2(1 - product_{x in A} b_x/(1+b_x)).

In particular if f is the size of F, the last term plus
the f tests themselves is at least f log2(10/9). If all
b_x<=1 the corresponding rate is log2(3/2). The bound
uses the choices still available at this prefix, which
may shrink as additional tests are asked.

To prove it, independently retain each original defective
or replace it by one of its alternatives, uniformly among
its 1+b_x options. All words are distinct and keep weight d.
All misses and sole-defective hits are automatically valid.
For each A require at least one member retained, sufficient
to preserve that hit. The probability of the intersection
of these events is at least the product of their probabilities.
Indeed any two increasing events on independent retention
bits are positively correlated. Condition on the last bit,
apply induction, then use the fact that the two conditional
probabilities increase together. For Bernoulli parameter p
the resulting covariance of the conditional means is
p(1-p) times the product of their two increments. Iterate
with the accumulated intersection. Count the surviving
words and apply the binary leaf bound. Each event has
probability at least 1-(2/3)^2, giving the stated rate.

For the selected disjoint double returns alone, the events
are independent. Moreover a return has no other available
replacement label in its pool, since its padding was missed.
If F consists just of those returns the product gives the
exact number of valid words within this replacement family.

### Sharp block and limitation

Take 2j disjoint positive triples partitioning 6j items
with 2j defectives. Test j disjoint crossing pairs, one
between each two triples, all hitting. On the input with
both endpoints defective in every pair, each endpoint has
two alternative goods in its own triple. The independent
exchange count is exactly 5^j, down from 9^j before the
crossings. Thus the j tests improve the counting bound by
exactly j log2(10/9). For j=1 the possible words are the
five choices in [Prescribed crossings](FIVE_CHOICES.md).

On this particular input one can now miss the pair of
other items in each triple. Each miss splits the remaining
family, even for the second triple in each block. This
path has 3j hits and 2j misses, with E=2j and J=j.
It realizes d+J hits exactly and saves j tests against
the 6j baseline on the path. Its siblings are unrestricted.
In fact 5^j possibilities already need more than 2j tests
below the crossing prefix. Even this stronger count only
gives (3+log2 5)j before rounding, below 6j. A proof of
the full conjecture needs further control on other branches
or on which replacement families can persist.

Run python -B -m unittest test_last_swap. The tests include
exact splitting-tree search up to five rows and five columns
with at most eight variable items, all nonempty-column
three-by-three patterns, short histories, every collection
of distinct multi-hit constraints on four defectives with
up to two alternatives each, and the six-item example.
They are finite checks of the unreviewed proofs.
