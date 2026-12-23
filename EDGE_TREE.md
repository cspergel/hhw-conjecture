# An optimal tree for the entire ninth miss

**Unreviewed computer-assisted research draft.** The 3,666-assignment
hit left open in [EDGE_RETURN](EDGE_RETURN.md) is solvable in
12 tests. Consequently the miss on ninth mask 320 after the
triangle and separate edge is solvable in 14 tests. Both heights
are optimal by counting. Continue with the [ninth hit](EDGE_HIT.md).

## Standalone witness

[edge_6903.txt](edge_6903.txt) encodes a decision tree for seven
defectives on 23 items subject to the seven positive masks

    96,7,28,896,7168,8201,49184

Read whitespace-separated decimal integers in preorder. Zero is
a leaf. A nonzero mask is the next test, followed by its miss
subtree then its hit subtree. Positions are fixed throughout.
The unique assignment reaching a leaf is its output.

The opening mask 196736 takes a private item of the isolated
triple 896 and two fresh items. Its miss has the 3,237 assignments
solved previously. Its hit adds 196736 to the required masks.
The first split there is 49408. It takes both private positions
of 49184 and one private position of 896. These positions are
256, 16384 and 32768 as one-bit masks. The 3,666 paths in this
subtree have maximum length 12, measured after the opening.
The entire tree has height 13 on 6,903 assignments.

To find the tree, represent each item by a bitmap of surviving
assignments containing it. Combine columns by OR to count hits.
Try nearly even splits first, reject overflowing children, and
look ahead on both children before committing to a deeper search.
The resulting witness can be checked without reproducing those
choices, trusting any search pruning or assuming a lower-bound
lemma.

## Lift to the ninth miss

Use the original (8,26) labels, with eight positives

    7,28,224,1792,14336,114688,131081,786464

and a miss on 320. Number positions from zero. Positions 6 and
8 are good, leaving 9 and 10 as a positive pair from 1792.
Test position 9. On a hit remove 9 as defective and keep 10 as
a spare. On a miss remove 10 as defective and keep 9 as a known
good spare. In both cases order the other 22 positions increasingly
after omitting 6,8,9,10. Insert the spare at zero-based index 16.
The remaining constraints are precisely the seven masks above,
with the spare additionally fixed good on the miss. Use the same
tree on both branches.

Run `python -B -m unittest test_edge_tree`. The independent
[replay](test_edge_tree.py) enumerates the two universes from
the original pool masks, checks the grammar and depth, and
requires distinct response strings for all feasible assignments.
There are 12,951 distinct paths of maximum length 14 in the lift.
Thus further lower-bound work on this history has to address
the other answer to 320. This result alone gives no tree for
that answer or for the preceding states.
