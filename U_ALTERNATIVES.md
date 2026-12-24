# Alternative openings at 39,616 inputs

**Unreviewed computer-assisted research draft.** This records search
results alongside the [25-test construction](COUNTEREXAMPLE.md).
None of the exclusions below is needed to verify that certificate.
Use the state, labels and bounded rejection rule of [U_CHAIN](U_CHAIN.md).

## The fresh triple fails

On a miss of 917504 there are 17,989 inputs at height 15.
The [checker](test_u_fresh.cpp) screens eight levels on each child.
Exchanging the two linked components and the two isolated triples
groups 13 representatives into six types. The types 66, 32770,
1048578, 1081344 and 18 fail at sufficient child depths 10, 10,
12, 9 and 11 respectively. Only 1048640 remains up to symmetry.

Its hit gives three disjoint linked components and one isolated
triple, with 10,630 inputs at height 14. Permuting the three
linked components groups the 17 representatives after a seven-level
screen into seven classes. The checker rejects 514, 32770, 2097154,
2129920, 14680064, 18 and 2097664 at child depths 8, 9, 9, 8, 8,
10 and 11. In the last case a miss leaves the positive pair
1024,2048, whose contraction leaves 2,643 inputs at height 12.

## Two extensions of equal size behave differently

Both 32770 and 163840 give 22,092 inputs on a hit. Both misses
fit by U_CHAIN. Mask 32770 joins the private endpoint of 32769
back to a second member of triple 7. Mask 163840 extends that
endpoint to a fresh position.

For 32770 the [checker](test_u_fork.cpp) screens eight levels
on each child and obtains nine classes from 13 representatives.

| Query | Sufficient obstruction |
|---:|---|
| 131136, 917504 | Child depth 9 |
| 68 | Hit at depth 10 |
| 393232 | Miss at depth 11 |
| 393220 | Hit at depth 11 |
| 20 | Miss, then only 917504 survives seven levels and its miss fails |
| 1966080 | Hit, then only 80 and 528 survive seven levels and both hits fail |
| 393280 | Hit, then all five survivors of seven levels fail at child depth 8 |
| 80 | Hit, then nine survivors of seven levels, detailed below |

After 80 hits, the checker rejects eight of the nine queries at
child depths eight or nine. The remaining 393220 hit leaves
7,076 inputs with 13 tests. Of its seven-level survivors the
checker rejects 524289 and 524290 on hits at depth ten and checks
the rest at child depth eight. This exhausts the 32770 hit.

A useful comparison is the miss of 20 after 32770 hits versus
the miss of 18 after 163840 hits. Both have 10,248 inputs and
14 tests. The first fails as above. The second has the explicit
[10,248-leaf solution](u_10248.txt). Thus these sizes and budgets
alone cannot determine feasibility. [The path check](test_u_path.cpp)
records a partial screen of the latter opening. Its depth-zero
rows carry no rejection claim. The full upper certificate uses
18 and solves both answers.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_u_fresh.cpp -o fresh
./fresh
clang++ -O3 -std=c++17 -mpopcnt test_u_fork.cpp -o fork_check
./fork_check
clang++ -O3 -std=c++17 -mpopcnt test_u_path.cpp -o path_check
./path_check
~~~

Keep assertions enabled.
