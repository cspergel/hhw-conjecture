# A 17-test solution after the six hits

**Unreviewed constructive research draft.** With eight defectives
among 26 items and positive masks 7,28,224,1792,14336,114688,
the exact remaining height is **17**. The 86,805 assignments
exceed 65,536. The explicit strategy below attains the lower
bound. This upper bound is independent of the earlier exclusions.

It follows that no contradiction can be obtained from the
six-hit state alone. See [SIXTH_MISS](SIXTH_MISS.md) for the
different outcome on a miss at test six.

## The first two levels

Test the four fresh positions 1966080. On a miss test 2097184
as in [EDGE_MISSES](EDGE_MISSES.md). On a hit test 33, the
AC0 choice from [FRESH_SEVEN](FRESH_SEVEN.md). These masks use
the original physical bit positions.

| Four-set | Next answer | Assignments | Remaining tests |
|---|---|---:|---:|
| Miss | Miss | 18,144 | 15 |
| Miss | Hit | 21,411 | 15 |
| Hit | Miss | 21,762 | 15 |
| Hit | Hit | 25,488 | 15 |

## Four-set miss

Write f for 2097152, and use R for the 18 positions outside
the four-set, triple 224 and f. The five other triple requirements
are 7,28,1792,14336,114688. The two smaller trees use exactly
these requirements.

* [Seven defectives](pair_10260.txt) uses R plus 128, with
  10,260 assignments and height 14.
* [Six defectives](pair_3213.txt) uses R plus 128 and f, with
  3,213 assignments and height 12.

The next test 2097184 is the pair 32,f. On its miss the pair
64,128 must be positive. Test 64 and remove one defective, 64
on a hit or 128 on a miss. Use the seven-defective tree with
128 as the spare. On a miss interpret the spare as known good.

If 32,f hits, test the complementary pair 64,128. Its miss
forces 32 defective by triple 224. Use the seven-defective tree
with f in place of 128. If both pairs hit, test 32 and 64
individually. Remove one defective per pair by the preceding
rule. Use the six-defective tree with f and 128 as spares.
Each spare is the untested partner on a singleton hit and is
interpreted as a known zero on a singleton miss. Such a zero
is simply omitted from future queries.

The first four-set miss therefore fits in 16 more tests. Its
39,555 assignments also make that height optimal.

## Four-set hit

Test 33, the pair 1,32. On its hit use [the 25,488-leaf tree](ac_25488.txt)
of height 15 on all 26 positions with all eight pools positive.
On its miss, 7 shrinks to 6 and 224 to the isolated pair 64,128.
Test 64, removing one defective as before. Use [the 11,664-leaf
tree](ac_11664.txt) of height 14 on seven defectives with 1,32,64
omitted, masks 6,28,1792,14336,114688,1966080 positive and 128
the spare. This gives height 16 for the 47,250 assignments.

## Replay

Each file contains decimal integers separated by whitespace.
Zero denotes a leaf. A nonzero query mask is followed recursively
by its miss subtree then its hit subtree. The decoded assignment
at a leaf is the unique feasible input reaching it. The strategy
was found by searching near-balanced splits, with bounded
lookahead and retries on expensive branches. Its verification
does not use the search code.

Run python -B -m unittest test_pair_tree. The [replay](test_pair_tree.py)
enumerates each witness universe, checks every leaf and depth,
then routes all original assignments including the spare
substitutions. Distinct response strings identify the original
inputs. Only the upper bound for this particular state is claimed
from the trees.
