# Four items extending the end adjacent to the pair

**Unreviewed computer-assisted research draft.** Continue
[AC_PATH](AC_PATH.md) with its hypotheses. Use masks
(3,13,50,448,3584,28672,98308) on (8,26) after seven hits.

The query 917520 takes a private item from triple 50 and three
fresh items. On a hit, 29,241 assignments must fit 15 tests. A
screen of every ninth split by capacity and four further levels
on each side leaves fifteen masks. The three disjoint triples
448,3584,28672 are interchangeable. All masks below use the
current position labels.

| Ninth mask | Equivalent | Answer | Exclusion at budget 14 |
|---|---|---|---|
| 131112 | | Hit | Depth 5 |
| 1081352 | | Miss | Depth 5 |
| 1048592 | | Hit | Depth 5 |
| 7340064 | | Miss | Depth 5 |
| 131136 | 131584,135168 | Hit | Depth 6 |
| 163840 | | Miss | Depth 5 |
| 7471104 | | Miss | Depth 6 |
| 393216 | | Miss | Depth 5 |
| 32505856 | | Miss | Depth 5 |
| 1081376 | | Miss | Next split |
| 3145792 | 3146240,3149824 | Miss | Contract and check next split |

The 1081376 miss has 14,040 assignments with 23 items. No split
survives checking both children through seven levels at budget 13.
The 3145792 miss instead leaves an isolated pair 192. Contract
it for one test. The remaining masks (3,13,50,448,3584,12292,114704)
on (7,22) have 7,539 assignments at budget 13. No split survives
seven levels on the children at budget 12. It is enough for one
child per split to fail.

This eliminates 917520 and leaves at most five eighth types in the
AC0 hit, namely 131096, 163848, 917512, 80 and 393280. The only
four-set left is 917512. The result applies to both histories leading
to this state and does not eliminate either starting core.

Run node test_ac_four.js with [the checker](test_pair_seventh.js).
[Research tests](test_ac_four.js) verify all five- and six-level
checks, both deeper branches and the relabelings.
