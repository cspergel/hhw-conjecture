# A 25-test counterexample to the Hu-Hwang-Wang conjecture

**December 23, 2026. Unreviewed computer-assisted research draft.**
No priority claim. The result here concerns noiseless adaptive binary
OR tests, with the number of defectives known exactly. A test may
use any subset and returns one precisely when that subset contains
at least one defective. The objective is to identify the entire set
of defectives in the worst case.

Write $M(d,n)$ for the minimum worst-case number of tests.
The conjecture $M(d,3d)=3d-1$ for every d, as stated in
[Leu's article](https://doi.org/10.1017/S1446181108000175),
predicts 26 at $d=9$. The result of this draft is

$$
\boxed{M(9,27)=25.}
$$

The **upper bound alone** contradicts the universal conjecture.
It has a standalone certificate. The lower bound uses a separate
argument and computation. Neither part assumes any previously
unresolved row of the conjecture. By itself this example leaves open what happens for larger d.
[The follow-up](BOUNDARY_FAMILY.md) shows that the equality fails for every
$d\ge9$. Neither gives a counterexample with $n<3d$.

### Earlier counterexample

NickPlaysCrypto posted [a different 25-test strategy for nine defectives
among 27 items](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933)
on December 15, 2026, eight days before this draft. That note claims the
upper bound $M(9,27)\le25$ and does not claim the matching lower bound.

The lower bounds below follow from the values $M(9,26)=25$ and $M(8,25)=23$
reported in Section 7 of the December 10 working paper cited next, because $M(d,n)$ does not
decrease with n. The computation here is separate.

### Earlier reduction

The December 10 working paper [*A weighted Kraft inequality for
adaptive group testing*, “Next boundary”](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md#L272)
in Yolanda101's repository reduces the proposed equality $M(9,27)=26$
to the question whether $M(8,26)\ge24$. The tree below answers that
question negatively. [Jung](https://doi.org/10.5281/zenodo.25531922) and
[Wu and Peng](https://doi.org/10.5281/zenodo.25121706) also leave $M(9,27)$
open. Follow the hit branch twice, first on the opening
pair and then on bit 26. This fixes bit 26 defective and leaves
every eight-subset of the other 26 positions possible, with at most
23 tests remaining.

## 1. Check the counterexample directly

The [complete tree](hhw_927.bin.gz) is a gzip file. After decompression
it contains 9,373,649 unsigned 32-bit little-endian words in preorder.
Zero is a leaf. Each other word is a nonempty physical pool mask on
bits 0 through 26, followed by the miss subtree, then the hit subtree.
There are no instructions for changing labels or using an oracle.
The decompressed length is 37,494,596 bytes. Its SHA-256 is

~~~text
e6d416922b0e74105fdb5466cf347624e1bd1ec5c37edbaefab2be5647a5b378
~~~

From the repository root with Python 3.10 or later, run

~~~sh
python -B test_927.py
~~~

[This verifier](test_927.py) starts with every nine-element subset
of the 27 positions. At each nonzero word q it partitions the
current list by whether x AND q is nonzero. It rejects a query at
depth 25, any out-of-range mask, a redundant test, missing or
trailing words, or a leaf holding anything other than one assignment.
Thus the unique surviving assignment is the decoder for each leaf.
A test is fixed by the preceding answers because the certificate is
a tree. This also rules out any dependence on an unrevealed input.

An [independent C++ verifier](verify_927.cpp) parses the tree first,
then loops over all 27-bit integers with population count nine. It
follows the physical tests for each input and rejects any repeated
leaf. It reads only the decompressed certificate.

~~~sh
python -c "import gzip,pathlib; pathlib.Path('tree927.bin').write_bytes(gzip.open('hhw_927.bin.gz','rb').read())"
clang++ -O3 -std=c++17 verify_927.cpp -o verify927
./verify927 tree927.bin
~~~

Both checks give the following numbers of leaves.

| Tests | Leaves | Tests | Leaves |
|---:|---:|---:|---:|
| 10 | 1 | 18 | 24,048 |
| 11 | 11 | 19 | 48,070 |
| 12 | 61 | 20 | 94,445 |
| 13 | 240 | 21 | 188,741 |
| 14 | 762 | 22 | 379,354 |
| 15 | 2,082 | 23 | 730,692 |
| 16 | 5,110 | 24 | 1,265,096 |
| 17 | 11,440 | 25 | 1,936,672 |

The sum is $\binom{27}{9}=4,686,825$. No search code, earlier
exclusions or structural lemmas are needed for this upper bound.

## 2. How the tree was built

The root tests the pair consisting of bit 26 and bit 0. Its miss
leaves nine defectives among 25 items and costs at most 24 further
individual tests. After a hit, test bit 26. On a singleton hit remove
that defective. On a singleton miss bit 0 is defective, so remove it
and use a known good in its slot in the remaining strategy. These
branches have 1,562,275 and 1,081,575 inputs respectively.

Both use the same strategy for **eight among 26 in 23 tests**.
The singleton-hit branch covers that problem without restriction.
Test triples 7 and 56 in order. A first miss leaves 23 positions
and 22 tests. A second miss leaves one positive triple on 23
positions and 21 tests, covered by the exterior pair recursion
of [REPLAY section 1](REPLAY.md). Two hits leave the 707,617
inputs of the disjoint core U and 21 tests.

Use the constructive schedules of [U_FOUR](U_FOUR.md),
[U_FIVE](U_FIVE.md) and [PAIR_TREE](PAIR_TREE.md). The unresolved
branch in U_FOUR had 70,209 inputs and 17 tests. After relabeling,
28672 is clear and 7,56,448,3584,32769 are positive. The following
three rows complete it. The budget includes the indicated query.

| Inputs | Budget | Query | Miss | Hit |
|---:|---:|---:|---|---|
| 70,209 | 17 | 65544 | 30,593 | 39,616 |
| 39,616 | 16 | 163840 | 17,524 | 22,092 |
| 22,092 | 15 | 18 | 10,248 | 11,844 |

The first two misses use the same [17,524-leaf tree](u_17524.txt)
as detailed in [U_CHAIN](U_CHAIN.md). The first requires one
additional singleton test. On the other branch, 163840 extends
the pair 32769 at its free end. Query 18 joins private members of
the two linked triples. Its [miss](u_10248.txt) and
[hit](u_11844.txt) both have explicit height-14 completions.
Their first queries are 262208 and 262180 respectively. These
two trees supply the missing construction. See also the
[alternative openings](U_ALTERNATIVES.md).

[The builder](build_927.py) composes the small trees, relabels
their masks and removes queries with a forced answer. It stops
early on singletons. To regenerate the raw certificate, give it
a fresh output filename.

~~~sh
python -B build_927.py rebuilt.bin
python -c "import gzip,pathlib; assert pathlib.Path('rebuilt.bin').read_bytes()==gzip.open('hhw_927.bin.gz','rb').read()"
~~~

## 3. Why 24 tests cannot suffice

**Isolated pair.** Suppose a positive pair is disjoint from all
other positive requirements. The total weight is fixed and there
is at least one good item. If we fix one specified member defective,
remove it and leave its partner free, the original problem costs at
least one more test than the reduced one.

The bound and its first-contact argument are due to [Hu, Hwang and
Wang (1981), Section 3, Lemma 3](https://doi.org/10.1137/0602011).
[Leu (2008), Lemma 2.7](https://doi.org/10.1017/S1446181108000175)
states the lower bound for a specified positive pool of size at least
two without further positive requirements. Lemma 2.8 gives equality
for a pair in that setting. The finite searches also use the extension
to a pair disjoint from other required positive pools. We give the
argument for that extension from [DRAFT section 1](DRAFT.md). It also
appears as Lemma 3 in section 6 of the [December 10 working
paper](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md).

Use a minimum-height tree without redundant tests. A longest path must
touch the pair. Otherwise both members are defective at its leaf,
since with just one defective the two choices would be indistinguishable.
Its sibling is also a leaf and also contains both. Choose an outside
defective in the sibling absent from the first assignment. Add it
to the first assignment and delete one pair member. This preserves
all earlier positive constraints and every answer down to the parent.
In particular no earlier miss contains the added item, since it
is present in the sibling. This gives a third possible assignment
at a node with just two leaves. The depth-zero case is impossible
by the same exchange with any outside good, or by swapping the pair.

At each first touch swap the pair labels throughout that subtree
if needed to include the specified member in the query. These swaps
preserve the family arriving there. On fixing the member defective,
the first touch can be skipped with answer hit. All formerly longest
paths have lost at least one test. This proves the lemma.

The two finite lower bounds needed are

$$
M(9,26)\ge24,\qquad M(8,26)\ge23.
$$

A singleton first query on 27 items costs at least 25 by its miss.
For any larger query restrict its hit to a specified positive pair
inside it. That restriction alone costs at least $1+M(8,26)$ more
by the lemma. Including the opening test gives at least 25.
In particular the construction and second lower bound also give
$M(8,26)=23$.

### Reproducing the two finite bounds

~~~sh
python -B -m unittest -v test_lower_927
clang++ -O3 -std=c++17 test_lower_927.cpp -o lower927
./lower927
~~~

The [Python test](test_lower_927.py) counts by inclusion-exclusion.
The [C++ test](test_lower_927.cpp) uses [explicit assignment
lists](edge_search.hpp). Both reject height 23 on (9,26) with a
six-level check and height 22 on (8,26) with a ten-level check.

A state records live positions, remaining weight, positive pools and
remaining height h. A state with more than $2^h$ assignments fails.
Otherwise enumerate every informative query for which both children
fit the immediate capacity $2^{h-1}$. Within a class of items
having identical memberships in the positive pools, it suffices
to take an initial segment of each possible length by symmetry.
Adding items can only increase the hit count, which justifies
stopping extensions on hit overflow or an empty miss.

A miss removes the queried positions. A hit adds the query as a
positive requirement. Discard redundant supersets, fix forced
singletons and apply the isolated pair lemma to disjoint positive
pairs, subtracting one extra height unit per such pair. The checks
reject a query if either child fails, and reject a state only when
all its queries fail. Exhausting the lookahead without a capacity
contradiction leaves a state undecided. These rules are one-sided
by induction. Caching uses actual relabelings of the pools.
The lower bounds are independent of the 27-item tree.
