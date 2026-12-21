# Hu–Hwang–Wang research notebook

**Status: exploratory, unreviewed.** The full conjecture remains unresolved here. The [pair and triple draft](CHAINS.md) targets 2.836 for sufficiently large d. It gives a new adversary and coupling lemma. The [earlier argument](SHARP.md) targets all fixed ratios below approximately 2.801217 for sufficiently large d. Read it with the adversary and stopping proof in the [initial 11/4 draft](DRAFT.md). Neither a priority claim nor a certified result is intended.

For n items with exactly d defectives, M(d,n) is the minimum worst-case number of adaptive, noiseless OR tests needed to identify the defective set. The conjecture asks whether M(d,n) = n−1 for d < n ≤ 3d.

## Reproduce the checks

From this directory, using Python 3.10 or newer with no external packages, run

```sh
python -m unittest -v
python counts.py
python test_transitions.py
python test_sharp.py
python test_chains.py
```

The tests check exact generating polynomials, rational bounds on logarithms, a small minimax oracle for isolated pairs, and the proposed local accounting. The block generator covers 57 labelled slot patterns (31,064 assignments including repeated isomorphism types). The pair and triple audit covers 15,703 six-vertex configurations and 2,046,648 local moves. The earlier triple-only audit covers 816 labelled hypergraphs on six vertices and 115,676 move choices. It checks charges and degrees independently of fixed-count feasibility. These are finite checks. They do not certify the general proof.

## Review priorities

1. Try to violate the charge or feasibility conditions when a negative test shrinks two intersecting constraints.
2. Check whether the dynamic block decomposition can always be repaired with bounded changes.
3. Check the passage from a tilted distribution to an exact count of defectives.
4. Look for stronger prior results before assessing novelty.

The original negative-answer rule for two members of the same triple failed the charge test. The draft uses a positive answer in this case. The failed inequality is preserved as a regression example.
