# A seventh triangle forces a separate edge

**Follow-up.** [EDGE_HIT](EDGE_HIT.md) completes the exclusion
of AB1. The remaining list for this family is **4, A2, C2**.

**Unreviewed computer-assisted research draft.** Continue
[EDGE_A3](EDGE_A3.md) under its hypotheses. Of the four remaining
seventh types, consider AB1. After its hit, **the eighth test must
take one member of an isolated triple and two fresh items**.
After a further hit only four ninth types are left by the checks
below. These are necessary conditions. Neither answer to the forced
test is settled here. [EDGE_NINE](EDGE_NINE.md) then excludes
both ninth triples, leaving only two ways to link an isolate.

## The triangle

Use (8,26) with six positive triples 7,28,224,1792,14336,114688.
Test 131081 takes private items 1 and 8 from the two intersecting
triples and fresh item 131072. Its hit leaves 50,463 assignments
at height 16. The three triangle pools have distinct intersection
items 1,4,8 and private items 2,16,131072. Every permutation
of the triangle vertices lifts to an item permutation, independently
of permutations of the four isolated triples and fresh items.

Use [the checker](test_pair_seventh.js) throughout. It tries all
queries up to identical membership columns, prunes by the capacity
of both answers, deletes forced singletons and uses the
[isolated pair lemma](DRAFT.md) for one test. For each menu in
this note use six levels on each child, then group the surviving
queries by permutations preserving the entire pool family. Each
row gives a representative and the number of column representatives
in its class. Depth in a rejection counts levels **from** the
indicated child. M denotes miss and H hit.

| Eighth mask | Number | Answer | Reason at height 15 |
|---:|---:|:---:|---|
| 1 | 3 | H | Fix the shared defective |
| 18 | 3 | M | Depth 7 |
| 262162 | 3 | H | Depth 7 |
| 34 | 12 | H | Earlier triangle obstruction |
| 786434 | 3 | M | Earlier 23-item obstruction |
| 1835010 | 3 | H | Four-set below |
| 8126464 | 1 | H | Depth 8 |
| 786464 | 4 | | Forced class |

Fixing 1 defective discharges the two incident triples and the
new test. Five disjoint triples on (7,25) fail at depth eight.
For 34 H, a pair joins a private triangle item to an isolated
triple. This is exactly the state of [AC_TRIANGLE](AC_TRIANGLE.md)
after its eighth hit. For 786434 M, the triangle vertex shrinks
to a pair while the other two vertices remain triples. This is
the hit on 9 in [EDGE_23](EDGE_23.md). Both transfers concern
the resulting state at the same height, regardless of the order
or signs of the tests that produced it.

## A four-set attached to the triangle

The hit on 1835010 leaves 28,377 assignments. The four-set shares
item 2 with one triangle vertex and has three private items. The
other two triangle vertices may still be exchanged.

| Ninth mask | Number | Answer | Rejection depth at height 14 |
|---:|---:|:---:|---:|
| 17 | 2 | H | 8 |
| 48 | 8 | H | 8 |
| 262176 | 4 | M | 7 |
| 2883584 | 1 | M | 7 |

For example, 262176 M contracts an isolated pair to leave
7,209 assignments on (7,23) at height 13. The free item after
contraction stays in the universe. Thus all four-set extensions
represented by 1835010 fail.

## The forced eighth split

On 786464 M, contract the isolated pair 96 after compression.
The reduced state has masks 7,28,224,1792,14336,16393 on (7,22),
with 12,447 assignments at height 14. This is a necessary
subproblem for the miss.

On H there are 27,486 assignments at height 15. The components
are a triangle, a separate edge and three isolates. The whole
list after screening is as follows.

| Ninth mask | Number | Further check at height 14 |
|---:|---:|---|
| 1 | 3 | H fails at depth 8 |
| 7340034 | 3 | M fails at depth 7 |
| 7340096 | 2 | M fails at depth 7 |
| 3145984 | 3 | M fails at depth 7 |
| 32505856 | 1 | M fails at depth 7 |
| 258 | 9 | Triangle to isolate |
| 320 | 6 | Separate edge to isolate |
| 1048594 | 3 | Two triangle vertices and one fresh |
| 1048642 | 6 | Triangle, separate edge and one fresh |

Thus every remaining ninth test uses exactly two old private
items from different triples. The two pairs use an isolate,
whereas the two triples avoid all isolates. This last restriction
also applies if the same eight positive triples arose in another
order, for example by making the separate edge with C2 before
closing the triangle.

Run `node test_edge_ab1.js`, `node test_ac_triangle.js` and
`node test_edge_23.js`. The [new test](test_edge_ab1.js) compares
full incidence columns with the query marked, and checks the two
reused states without marking their last pools. This draft leaves
the seventh list at **4, A2, C2, AB1** and both initial cores open.
