# A positive pair with just one private endpoint

Unreviewed AI-assisted research draft. This is a decision-tree
lemma, independent of entropy estimates. No priority claim is made.

## Statement

Let S be any nonempty family of d-subsets of an n-set, d<n.
Distinguish an old position y and add a new position x. Write h
for minimax height under adaptive OR queries. Form the family

    L(S) = { V : |V|=d+1, V meets {x,y}, V contains some W in S }.

Then h(L(S)) >= 1+h(S). Thus in a fixed-count problem given by
positive clauses, a positive pair xy with x private can be removed
along with x, booking one defective and one unit of depth. Keep y
in all of its old clauses. The smaller problem must be feasible
and have at least one good. Indeed every set in L(S) satisfies
the old positive clauses, and height is monotone under inclusion
of the candidate family. Fixed goods and defectives are first
removed from the ground set. Extra restrictions on x need a new
argument. For d=n even a one-element ground set gives a failure.

## Proof

Induct on the number of candidates. If S is a singleton {W}, take W+x and
another lift without x. Use W+y when y is good in W and otherwise
add any good. The two lifts are distinct.

For larger S consider the first query of an optimal tree with
forced tests removed. If it touches x, its positive child contains
all W+x and therefore has height at least h(S). If it touches y
but not x, use the same embedding and exchange x and y on all
the images. They still belong to L(S) and all answer positive.
An embedding preserves height here because relabeling and adjoining
a constant bit cannot help a decision tree.

Otherwise the query Q avoids both. For a positive subfamily S+
in S the positive child contains L(S+). For the negative subfamily
S- it contains, on the negative side, the lifts of S- built on
the reduced ground set with Q deleted. The latter lifts are
available for induction when S- has at least two members, since
there is then a good left on the reduced ground set.

If both subfamilies are nonempty, take a child of maximal old
height, breaking ties in favor of the positive. Its height in the
lift is at least one more by induction. A selected negative child
cannot be a singleton. The first query costs another test and
h(S) is at most one plus the larger old child height.

If the old answer is constant, the corresponding new branch
contains every W+x, so its height is already at least h(S).
This finishes the proof.

## Use and checks

For example, on the path y-x-b-c with other positive clauses
allowed at y, a singleton miss on c fixes b defective and leaves
xy. The lemma removes x even though y need not be isolated.
It does not require the tree eventually to query either endpoint
on every branch.

Run python -B -m unittest test_pendant. The independent solver
enumerates all 2,223 nonempty families on one through five old
labels at all weights below full, with y distinguished by symmetry.
It constructs the minimal lifts directly and computes both heights
by splitting candidate sets, with only a binary counting bound
and ordinary decision-tree pruning. These finite checks supplement
the induction.
