# Two base defectives and excess at least three

Unreviewed AI-assisted research draft. We classify all tight
lists of excess at least three for two base defectives, using
finite searches and a scaling construction for ordinary
two-defective testing. We also give an excess bound for any
fixed number of base defectives. This does not settle the
asymptotic cutoff. No priority claim.

## 1. Classification

At base k,g let n=k+g. A list B of q disjoint pools specifies
k+q defectives among n+q labels, with every pool required
positive. Multiple defectives per pool are allowed. Tight
means solvable in M(k,n)+q tests, the lower bound by the
isolated-pair lemma. Pool sizes are at least three after
dropping pairs. Write E=sum of sizes minus 2q. Only lists
that fit are considered. By [OR frontier](OR_FRONTIER.md)
tightness passes to shorter pools and sublists at the same
base. The population n below always excludes the q extra labels.

**Theorem.** For k=2, g>=1 and E>=3 the complete list of
tight possibilities, up to permutation, is as follows.

| Base population n | Tight lists with E>=3 |
|---|---|
| 3 through 6 | All that fit |
| 8 or 11 | (5), (6), (4,3) |
| Every other n | None |

In particular E<=4 for n>=7. The global maximum is five,
since E+q<=n and a seven-item pool fits at n=6.
Individual testing is optimal for
ordinary n<=6, so every list that fits is tight there.
For n=3,4,5 this follows from counting, and n=6 is checked
below. The theorem leaves the lower excesses open in general.

At n other than 8,11 above six it suffices to exclude (5),
(4,3) and (3,3,3), the partitions of excess three. At n=8,11
we exhibit (6) and (4,3) and exclude (7), (5,3), (4,4) and
(3,3,3). Indeed every other list of the stated excess either
has at least three pools, has two pools with sizes dominating
(5,3) or (4,4), or has one pool of size at least seven.
The positive result for (5) follows by shortening (6).

## 2. A scaling construction for ordinary testing

Let C_h denote a population we can solve with two defectives
in at most h tests. All smaller populations down to two follow
by padding with known goods. Use

    h     0  1  2  3  4  5   6   7   8
    C_h   2  2  3  4  5  7  10  15  21

    C_(9+2i)  = 30s,    C_(10+2i) = 42s,   s=2^i, i>=0.

Through h=4 use individual testing. At seven labels open
with a pair, resolving a hit by testing one member.
At ten open with a triple. A miss leaves seven and a hit
needs five more tests by the single-triple theorem at
one base defective, g=8, in OR frontier. The entries
15 and 21 are finite searches in section 4.

### Two one-defective groups

Write a by b for identifying one defective in each of
two groups of sizes a,b. The possible inputs form a grid.
A miss can keep any rectangle I times J by querying all
labels outside I and J in the respective groups. A hit
keeps the complement in the current input family.

A 3 by m grid takes at most h tests if 3m<=2^h.
For h=2 this is immediate. At h>=3 put L=2^(h-2).
Use up to L columns for the first group of columns.
If all fit, solve the coordinates separately. Otherwise
cut out two rows on those L columns. The rectangle takes
h-1 more tests. On its complement ask which group of
columns contains the defective. The first group has only
one remaining row, and the other has 3(m-L)<=L choices,
solvable in h-2 by induction.

A 9 by 7 grid takes six tests. Number rows 0 through 8,
columns 0 through 6.

1. Cut out rows 0 through 7 on the last four columns.
   This 8 by 4 rectangle takes five more tests.
2. On the complement cut out rows 0,1,2,3,8 on columns
   0 through 3. This leaves two branches of sizes 16 and
   15. Each consists of four ordinary rows on columns
   0,1,2 and the special row 8 on four or three columns.
3. In each branch cut out the four ordinary rows on columns
   0,1. The rectangle takes three more tests. On its
   complement separate the ordinary rows from row 8,
   then use at most two tests in either case.

Multiplying either dimension by a power of two costs at
most its base-two logarithm in extra tests. First use the
grid strategy on equal bins by querying whole bins. Then
identify the defective in each selected bin.

### Recursion

For h=9+2i or 10+2i partition the population into R,X,Y
of the following sizes.

| h | R | X | Y |
|---|---:|---:|---:|
| 9+2i | 9s | 14s | 7s |
| 10+2i | 12s | 21s | 9s |

Test R. A miss leaves C_(h-1) labels. On a hit test X.
If positive, solve the grid R by X in h-2 more tests.
If negative, test Y. A hit gives R by Y in h-3 further
tests. A miss leaves both in R, whose size is at most
C_(h-3). The grid costs follow from 9 by 7 and doubling
in the odd case, and from 3 by 21 and 3 by 9 with the
row size multiplied by four in the even case.
This completes the construction.

## 3. Excluding every n>=43

For the three minimal lists the counts are quadratic in
n. With z=n-6 they are

| List | Number of inputs |
|---|---:|
| (5) | 35 + 20z + 5 binom(z,2) |
| (4,3) | 64 + 42z + 12 binom(z,2) |
| (3,3,3) | 108 + 81z + 27 binom(z,2) |

These follow by inclusion-exclusion on missing pools.
After dividing by 2^q the smallest count for n>=43
comes from (5), by subtraction. Its undivided count is
A(n)=(5n^2-25n+40)/2.

Take the first h with C_h>=n. From the two geometric
sequences, since n-1>=C_(h-1),

    2^(h+1)/(n-1)^2 <= max(4096/42^2,2048/30^2) = 1024/441.

But A(n)/(n-1)^2 is increasing for n>=43 and already
A(43)=4105>4096. Thus A(n)>2^(h+1). No minimal list
can be tight even at this upper budget.

## 4. Finite part and reproduction

Run python -B -m unittest test_two_base. The two searches
in [test_two_base.py](test_two_base.py) use the same
mathematical OR decision rule with different states.
Both are required to return the indicated results.

* Direct search stores a bit for each original input.
  Labels within an initial pool or outside all pools are
  interchangeable. After a query each class splits into
  tested and untested parts. Try all possible counts
  within the current classes. Keep one representative
  per distinct set of hit inputs. Caching by surviving
  inputs and budget is valid because the remaining
  search depth is determined by the budget in each run.
* The other search stores the number of labels of each
  incidence pattern among pending positive constraints.
  A miss deletes labels. A hit adds a positive constraint.
  Remove redundant supersets and fix forced singletons.
  Recompute the inputs and the possible query splits
  from the resulting classes. Within a class use initial
  segments. While adding classes, identical partial hit
  sets can be merged since further labels give identical
  unions on the current inputs.

In both searches every candidate root must give two
solvable children. Splits with a child exceeding its
binary capacity fail immediately. For negative proofs
one may stop after a specified number of levels and
accept remaining states that pass counting. Failure even
with that relaxation rules out the whole tree. Positive
checks use full depth, with individual testing permitted
once its cost fits. These are computer-assisted checks,
not a formal verification.

Ordinary upper witnesses are (n,h)=(15,7),(21,8).
Failed lower budgets are (6,4),(8,5),(11,6), detected
within one, two and three levels respectively. Thus
M(2,8)=6 and M(2,11)=7. For each of those two bases
the two searches also accept (6) and (4,3) in the tight
budget. For every n from 7 through 42 the test enumerates
the required exclusions of section 1. It uses the least
h from the construction and a budget h+q. All but 21
are excluded by counting. The table NEGATIVE in the
test gives the exact search parameters for the other 21.
The code checks coverage of the table. The grid cuts and
scaling schedules are tested separately.

## 5. An excess bound at every fixed base weight

For k>=2 put R_k=(128/55) 2^(k-2). Then

    2^M(k,n) <= R_k binom(n,k),    n>=k.

For k=2, check section 2 through n=42 against 128/55.
Beyond 42 use 2^h/binom(n,2)<=1024/441 by section 3.
The constant at k=2 is attained at n=11.

For the induction, find the first defective in a fixed order.
For possible first positions j=1,...,n-k+1 set

    w_j=2^M(k-1,n-j),    W=sum_j w_j,    H=ceil(log2 W).

These powers of two are nonincreasing by monotonicity.
Place consecutive half-open intervals of these lengths
in [0,2^H). Each starting point is a multiple of its
interval length. Binary subdivision therefore gives an
ordered prefix code with depths H-log2 w_j. Suppress
empty branches. A split of the possible first positions
is realized by testing the prefix through the final
position on the left. This is valid even if additional
defectives are present. Once j is known, solve the suffix
at cost log2 w_j. Thus M(k,n)<=H. Now 2^H<=2W and
sum_j binom(n-j,k-1)=binom(n,k), proving the bound.

For a tight list of sizes r_i at base k,g, count assignments
by designating one defective per pool, then choosing k more
labels among the remaining n=k+g. Each assignment has at
most 2^k designations, since 1+a<=2^a for each pool with
a extra defectives. Consequently

    1+E/2 <= product_i (r_i/2) <= 2^k R_k.

This is a finite, population-independent bound at fixed k.
For sufficiently large n at that fixed k one has the
stronger conclusion

    E <= floor(2 R_k - 2).

Indeed only finitely many lists remain by the first bound
and q<=E. For each list choose exactly one in each pool
and the other k defectives outside. This alone gives
(product_i r_i) binom(n-E-q,k) inputs. The ratio of the
binomial to binom(n,k) tends to one. Therefore any list
with product_i (r_i/2)>R_k is eventually impossible.
For example the eventual bounds are two at k=2 and seven
at k=3. The dependence on k is exponential. This does
not contradict the growing-weight terminal configurations
in [Two comparisons](TWO_COMPARISONS.md) and does not
establish the asymptotic cutoff.
