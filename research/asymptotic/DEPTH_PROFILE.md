# A depth profile for independent choices

Unreviewed AI-assisted research draft. The idea of tracking a
distribution instead of its mean was prompted by the [GLN entropy
profile code](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/Places/VariableEntropy/Chain/EntropyProfile.lean).
The following argument uses direct OR simulations. No assertion
about the correctness of the GLN project is required.

For a finite nonempty family F of distinct binary inputs let
L(F,H,h) be the minimum number of inputs at depth at least h
over identifying OR trees of height at most H. Use infinity if
there is no such tree. Take a second family A with r>=2 distinct
words on disjoint labels and require both inputs to be identified.
Tests can mix the two families. For any feasible H,

    L(F x A,H,h) >= (r-1)L(F,H-1,h-1) + L(F,H,h).

Fix a product tree and an order for breaking ties. Construct r
exterior trees indexed by j=1,...,r. Until the jth word is reached,
list words in order of first hit by the A portion of a query,
regardless of its exterior answer. Before the query that reaches
rank j, use only the exterior answers. At that query choose the
word of rank j, answer positive without a test, then simulate
with that word fixed. All earlier queries missed the chosen word
on their A portion.

If a leaf is reached before rank j, all unlisted words are still
possible for the given exterior input. There is at least one and
hence exactly one, so j=r. Choose that last word. This also
explains why the construction never follows an infeasible prefix.
For each fixed exterior input the r simulations choose a permutation
of A. Indeed the higher ranks continue the common exterior-only
history, and every newly listed word gets its own rank, including
ties. After the last rank is reached there is no need to continue
the exterior-only history. Each simulation identifies the exterior.
Delete any forced tests. The first r-1 simulations skip at least
one test on every path. The last need not. Counting disjoint input
pairs reaching depth h now proves the inequality.

For q independent ternaries this gives the lower bound

    sum_{j=0}^q binom(q,j) 2^j L(F,H-j,h-j).

In particular at H=h=height(F)+q the number of deepest inputs
is at least 2^q times the minimum number of deepest inputs in
an optimal F tree. The earlier [ternary path condition](TERNARY_RUNS.md)
addresses the number of misses instead. This applies directly
to independent choices, and to a restricted subfamily with one
defective per pool and an independent exterior. For positive
pools the exterior after that restriction can be smaller than
the ordinary base. This is not a proof of a strict height gap.

Run python -B -m unittest test_affine. The finite checks minimize
tail counts directly over OR splits, including mixed tests.
