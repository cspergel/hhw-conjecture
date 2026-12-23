# The forced ninth miss reduces to one hit problem

**Follow-up.** [EDGE_TREE](EDGE_TREE.md) constructs and replays
the missing tree. [EDGE_HIT](EDGE_HIT.md) excludes the other
answer to test nine and hence the seventh choice AB1.

**Unreviewed computer-assisted research draft.** Continue
[EDGE_TEN](EDGE_TEN.md). With the same eight positive pools,
take the forced ninth pair 320 and suppose it misses. The
resulting problem at height 14 is solvable **if and only if**
the following problem is solvable at height 12. On (7,23)
require the eight pools

    96,7,28,896,7168,8201,49184,196736

to be positive. This is a reduction, not an exclusion. The
original ninth hit is a separate problem.

## Why contraction works both ways here

Use the [isolated pair lemma](DRAFT.md) in the lower-bound
direction. Conversely, given a tree for the contracted problem,
test one member of the isolated pair. On a hit remove it and
use the other member as the free position. On a miss the other
member is defective. Remove that defective and run the same
tree with its free position known good. This works because
neither member is in any other requirement. Thus solvability
with the budget increased by one is equivalent. This does not
assert that every optimal tree starts with a pair member.

## One forced opening on the contracted state

After 320 M the compressed pair 384 is isolated. Contract it.
The remaining masks on (7,23) are

    96,7,28,896,7168,8201,49184

There are 6,903 assignments at height 13. Use the same menu
convention as EDGE_TEN. At depth seven the 15 column representatives
split into five classes under permutation of the triangle vertices
and the two isolated triples.

| Opening | Number | Reason at height 12 |
|---:|---:|---|
| 130 | 6 | H reproduces L from EDGE_TEN |
| 81922 | 3 | M gives the 3,351 assignments in EDGE_NINE |
| 458754 | 3 | M has empty depth-eight menu |
| 2031616 | 1 | M has empty depth-eight menu |
| 196736 | 2 | One isolate member and two fresh items |

The hit on 130 has the exact same labeled pools as the contracted
2112 miss after 258 H. This transfer uses the obstruction L
itself. Merely knowing that 258 is forbidden would not justify it.
Thus the only opening of the contracted state is 196736 up to
symmetry. Its hit is precisely the problem at the top of this note.

## The other branch attains the counting bound

The 196736 miss leaves 3,237 assignments at height 12. Contract
pair 384 on the new labels. The remaining masks on (6,19) are

    96,7,28,896,1033,6176

The 1,743 assignments require at least 11 tests. At height 11
the depth-eight menu contains only 2176. This takes one member
of the isolate and one private item of triple 6176.

The [test](test_edge_return.js) constructs a tree attaining
height 11 and checks the lifted tree at height 12. For each tree
it enumerates every assignment on the physical positions and checks
that the feasible assignments reach distinct answer strings.
Internal tests are ORs on physical labels. The witness is rebuilt
by the first successful split in the existing checker, using
the whole remaining height. Compression follows deletion of
redundant pools. The replay checks the actual tests independently
of the split counts. The two heights are optimal by counting
since 1,743 exceeds 1,024 and 3,237 exceeds 2,048.

This supplies the missing converse for the forced opening.
Run `node test_edge_ten.js` and `node test_edge_return.js`.
The case of the hit on 196736 remains open.
