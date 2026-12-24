# A one-test saving at every boundary point from nine defectives onward

**Unreviewed computer-assisted research draft.** We use adaptive noiseless
OR tests, an exact known number of defectives, and worst-case depth.
Write $M(d,n)$ for the minimum depth. We obtain

$$
\boxed{M(d,3d)\le 3d-2\quad\text{for all integers }d\ge9.}
$$

In particular, the equality $M(d,3d)=3d-1$ fails for infinitely
many d, including every sufficiently large d. The argument also gives

$$
M(10,30)=28,\qquad M(9,29)=26,\qquad M(8,28)=24.
$$

Only the upper bounds are needed for the infinite family. They
follow from a finite set of explicit trees and an elementary
induction. The separate lower bounds below use the isolated-pair
lemma. The Lean result for (9,27) does not cover this draft.

## 1. Propagating a whole row

Let $g=n-d$ count the good items and set $F(k,g)=M(k,k+g)$.
Take $F(0,g)=0$. For $k\ge1$ and $g\ge2$,

$$
 F(k,g)\le\max\{1+F(k,g-2),\ 2+F(k-1,g)\}.
$$

[Leu's Proposition 3.8](https://doi.org/10.1017/S1446181108000175) uses the
same recurrence and induction. For even g and $n\ge3d+1$ it gives
$2d+g/2-1$. The lemma below improves this by one, given a better base row.

Test two items. A miss removes both goods. On a hit test the first
item. If it is defective, remove it. Otherwise remove the second
item, now known defective, and retain the first as a known good
slot in the smaller strategy. Omit a known good from subsequent
queries and skip a query if its answer is forced. This proves the
recurrence with no independence assumptions.

**Propagation lemma.** Suppose that for one even $G\ge4$,

$$
 F(k,G)\le 2k+G/2-2\qquad(k\ge0).
$$

Then $F(k,g)\le 2k+g/2-2$ for every even $g\ge G$ and every $k\ge0$.

*Proof.* Advance from $g-2$ to $g$ by induction on k in the new
row. The zero case is immediate. In the recurrence the miss costs
at most $1+2k+(g-2)/2-2$ by the previous row. The hit costs at
most $2+2(k-1)+g/2-2$ by the preceding entry of the new row.
Both expressions equal $2k+g/2-2$. This proves the lemma.

For odd $g>G$, padding with one known good gives the ceiling
version $F(k,g)\le 2k+\lceil g/2\rceil-2$. The consequence at
$g=2d$ is the advertised saving once the base $G=18$ is proved.
The ceiling bound at $g=2d-1$ is just $3d-2$, the individual
testing budget. We obtain no counterexample strictly inside the
boundary and no improvement by a fixed positive fraction of d. For odd g
and $n\ge3d+1$ the ceiling bound is the same as Leu's.

**The family follows from (9,27) alone.** [The paper](paper/HHW.pdf), Section 5,
shows that $M(d,n)\le n-2$ with $0<d<n$ implies $M(d+1,n+3)\le n+1$.
Its downward step is due to [Hu, Hwang and Wang (1981)](https://doi.org/10.1137/0602011), Section 3, Lemma 4. NickPlaysCrypto's strategy of
December 15 therefore already implies the family, by taking $n=3d$. That proof uses Leu's
Lemmas 2.5 and 2.7. The proof here uses explicit base trees instead.

## 2. The finite base at 18 good items

For $k\ge10$ individual testing already gives
$k+17\le2k+7$. At zero there is nothing to identify. The remaining
nine cases can all be checked from one file, the
[30-item tree](hhw_1030.bin.gz). The following table gives actual
maximum depths on the extracted families, without an optimality
claim for each row.

| k | Items | Inputs | Depth | Allowed $2k+7$ |
|---:|---:|---:|---:|---:|
| 1 | 19 | 19 | 5 | 9 |
| 2 | 20 | 190 | 10 | 11 |
| 3 | 21 | 1,330 | 13 | 13 |
| 4 | 22 | 7,315 | 15 | 15 |
| 5 | 23 | 33,649 | 17 | 17 |
| 6 | 24 | 134,596 | 19 | 19 |
| 7 | 25 | 480,700 | 21 | 21 |
| 8 | 26 | 1,562,275 | 23 | 23 |
| 9 | 27 | 4,686,825 | 25 | 25 |

**Direct verification.** Number the 30 bits from 0. Follow $j=10-k$
successive pair hits and singleton hits. At step i, starting at
zero, the pair is $\{i,i+1\}$ and the singleton is i. This fixes
the first j items defective and imposes no condition on the rest.
Now miss the pair $\{j,j+1\}$. Exactly k defectives remain among
positions $j+2,\ldots,29$. The residual budget is
$28-2j-1=2k+7$.

[The Python check](test_1030.py) locates these subtrees by their
full-binary preorder sizes. It also checks each subtree directly
on every weight-k input supported on the indicated remaining
positions, leaving all eliminated bits zero. This is equivalent to
omitting eliminated positions from every query in the standalone
strategy. The check rejects a non-singleton
leaf, redundant query, out-of-range bit, exhausted budget or extra
word. Consequently these are standalone strategies even without
assuming anything about the surrounding 30-item tree. There is
no circular reliance on the propagation lemma to verify the base.

## 3. Where the smaller trees came from

The [27-item certificate](hhw_927.bin.gz) from the
[earlier preprint](https://doi.org/10.5281/zenodo.25604810)
contains more information than the inequality $M(9,27)\le25$.
After the initial pair and singleton both hit, it gives a 23-test
strategy on (8,26). On its all-hit path the first five pools are
the disjoint triples 7, 56, 448, 3584, 28672 in decimal masks.

For $0\le j\le5$ follow j such hits and restrict each positive
triple to contain a specified positive pair. Contract all j
isolated pairs by the [pair lemma](COUNTEREXAMPLE.md#3-why-24-tests-cannot-suffice).
The j hits leave at most $23-j$ tests and the j contractions save
another j. The result is an unrestricted problem with

$$
 k=8-j,\qquad n=26-j=k+18,\qquad
 h\le23-2j=2k+7.
$$

This explains all the tight entries for $3\le k\le8$. For $k=9$
use the original tree. For $k=1,2$ find one defective at a time by
halving a known positive pool, retaining all other positions for
the next search. Each search takes at most five tests.

[The builder](build_1030.cpp) implements contraction by waiting
until a test first touches a designated pair. Choose one touched
member as the fixed defective, use its partner as the surviving
slot, and skip the now positive test. This relabeling is possible
because previous tests have not distinguished the two members.
The builder expands the recurrence at $g=20$ and prunes forced
answers. Neither the builder nor the pair lemma is required to
validate the physical tree in Section 2.

## 4. Exact values

The [standalone C++ check](verify_1030.cpp) parses the full tree,
then routes all 30,045,015 weight-ten inputs. Every leaf is distinct
and 10,763,328 inputs take 28 tests. Its pair-hit, singleton-hit
subtree covers all 10,015,005 inputs on (9,29) in at most 26 more
tests. The propagation lemma at $(k,g)=(8,20)$ gives $M(8,28)\le24$.

The [lower-bound test](test_1030.py) reuses the
[inclusion-exclusion checker](test_lower_927.py) and the
[one-sided rejection rules](COUNTEREXAMPLE.md#3-why-24-tests-cannot-suffice).
At each state, queries are enumerated up to permutation of equal
incidence columns, and either child suffices to reject a query.
A lookahead cutoff alone never counts as rejection.

| State | Excluded height | Lookahead |
|---|---:|---:|
| (8,28) | 23 | 11 |
| (10,29) | 26 | 10 |

The [C++ cross-check](test_lower_1030.cpp) uses explicit assignments
in place of inclusion-exclusion. Both use the pair lemma.

For (9,29), a singleton opening costs at least
$1+M(9,28)\ge1+M(9,27)=26$ by its miss, using restriction to
one known good and the earlier lower bound. Any larger opening
costs at least $2+M(8,28)\ge26$ by restricting the hit to a
specified positive pair and applying the pair lemma. Hence
$M(9,29)=26$. For (10,30), the same alternatives cost at least
$1+M(10,29)\ge28$ and $2+M(9,29)=28$. This proves the three
equalities. The Yolanda101 paper cited below lists $M(10,29)=28$, which
also implies $M(10,30)\ge28$ because M does not decrease with n.

## 5. Reproduction and context

The gzip certificate uses the earlier format, unsigned 32-bit
little-endian masks, zero for a leaf, miss subtree before hit
subtree. It expands to 240,360,116 bytes. Raw SHA-256 is

~~~text
0de6fc66e76682ad09c8d531ed256273b1028b42b56b612f8ec1fbc69d482777
~~~

From the repository root with Python 3.10+ and a C++17 compiler
supporting the GCC bit-count builtins, run

~~~sh
python -B -m unittest -v test_1030 test_927 test_lower_927
clang++ -O3 -std=c++17 -mpopcnt test_lower_1030.cpp -o lower1030
./lower1030
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('hhw_1030.bin.gz','rb'),open('30.bin','wb'))"
clang++ -O3 -std=c++17 verify_1030.cpp -o verify1030
./verify1030 30.bin
~~~

To check the construction as well, use fresh output filenames.

~~~sh
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('hhw_927.bin.gz','rb'),open('27.bin','wb'))"
clang++ -O3 -std=c++17 build_1030.cpp -o build1030
./build1030 27.bin rebuilt.bin
python -c "import filecmp; assert filecmp.cmp('30.bin','rebuilt.bin',shallow=False)"
~~~

The question comes from [Hu, Hwang and Wang](https://doi.org/10.1137/0602011).
The positive-pool bound and its first-contact argument are in their Section 3,
Lemma 3. See [Leu](https://doi.org/10.1017/S1446181108000175) for the pair
equality and boundary reductions. [Yolanda101's working paper](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md)
uses the isolated-pair identity and a pair-first upper recurrence,
propagates equality to larger d at a fixed number of good items, and lists
(9,27) and (10,30) as unresolved in its finite range. Its Section 7 table
includes $M(9,26)=25$ and $M(10,29)=28$, and its paragraph on matching upper
bounds gives $M(8,25)=23$.
[NickPlaysCrypto](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933)
posted a different 25-test counterexample before this repository's
27-item tree. Its strategy has the same opening pair, singleton and five
disjoint triples. Contracting its tree gives strategies within the same
budgets $2k+7$ as the base row in Section 2. The depths agree with that table
except at $k=2$ (11 instead of 10) and $k=1$ (7 instead of 5).
No priority claim is made. This AI-assisted draft has not undergone
independent human review.
