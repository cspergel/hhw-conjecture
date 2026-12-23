# At most one pair through seven hits after 0102

**Unreviewed computer-assisted research draft.** Continue
[ONE_SEVENTH](ONE_SEVENTH.md) under its earlier assumptions. In the
disjoint (8,26) core suppose exactly one pair occurs among the first
six hits, counting the two given triples. The remaining seventh
queries up to permutation are

* 491520, four fresh items.
* 98368, one item of an isolated triple and two fresh items.
* 98308, one private item of an end triple and two fresh items.

Thus at step seven at least two items must be new. This conclusion
is specific to the one-pair case.

## Why the last possible pair fails

The six masks are (3,13,50,448,3584,28672). The only other query
in ONE_SEVENTH is 68. Take its hit. This creates a five-pool path
50,3,13,68,448 with pairs at both internal links, and two isolated
triples 3584 and 28672. There are 53,628 assignments with budget 16.

Screen every eighth query by capacity and six levels on its children
at budget 15. The surviving masks are 520, 4104, 98312, 98320,
98432 and 491520. Swapping the two isolated triples exchanges 520
and 4104. Reversing the path exchanges 98320 and 98432. The tests
verify the permutations on the whole incidence family.

| Eighth mask | Answer | Assignments | Exclusion |
|---|---|---:|---|
| 520 | Hit | 29664 | No ninth split survives |
| 98312 | Miss | 26784 | No ninth split survives |
| 98320 | Miss | 25683 | No ninth split survives |
| 491520 | Hit | 29436 | Direct seven-level check |

For each ninth split in the first three rows check its children at
budget 14 through seven levels. Any failing answer suffices. The
last row also rules out 68 at test eight after a fresh four at test
seven, since the two hits commute. This use of commutation is valid
for the hit family alone.

## Why the remaining three matter

Each remaining seventh hit is also reachable as a marked family by
adding a pair to a six-pool graph with no pairs. The exact matches
in ONE_SEVENTH are CD0, AC0 and joining two triples beside a
disjoint four-set. Proving any of these shared hits too costly would
eliminate a choice from both lists. Excluding a miss alone would not
give that implication. These are local equivalences of constraints,
without a claim that either order extends to a valid strategy.

Run node test_no_second_pair.js beside test_pair_seventh.js.
[Research tests](test_no_second_pair.js) use the same bounded checker
as the earlier two-pair calculation. The three six-hit graph types
remain open.
