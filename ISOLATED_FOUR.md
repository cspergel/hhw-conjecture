# An isolated four-set cannot coexist with an overlap through six hits

Unreviewed research draft. Conditional on [SIX_WIDTHS](SIX_WIDTHS.md), [SEVENTH section 2](SEVENTH.md) and their earlier hypotheses. Count the specified two positive triples of either (8,26) core as tests one and two. Suppose a continuation of height 21 exists. Follow positive answers through test six and assume all six pools have size at least three.

**Consequence for the overlapping core.** Tests three through six on this branch must be four mutually disjoint fresh triples, leaving nine untouched items. This gives one family up to relabeling, with 86,805 assignments and 17 tests left. The argument does not decide this family or an earlier pair. In the initially disjoint core the four-set can still be an endpoint of the unique intersection.

## Reduction

By SIX_WIDTHS the only case with one overlap and a larger isolated pool has intersecting triples A,B sharing one item, an isolated four-set C, and isolated triples D,E,F. This uses 18 items. There are 106,731 possible defective sets. By SEVENTH a seventh query avoids the common position and takes at most one private item per pool. Symmetry therefore leaves four choices of counts to make independently.

* Take 0 to 2 endpoint representatives, in order A,B.
* Take 0 or 1 item from C.
* Take 0 to 3 isolated triple representatives, in order D,E,F.
* Take 0 to 8 fresh items.

There are 215 nonempty types. Letters below specify one private item each and the digit counts fresh items. For both answers to fit 16 remaining tests the miss count must lie in [41,195, 65,536]. Exactly 14 types pass. The final columns give one impossible answer and a sufficient query depth for its bounded exclusion.

| Type | Miss | Hit | Excluded | Levels |
|---|---:|---:|---|---:|
| 3 | 59481 | 47250 | Miss | 4 |
| 4 | 47439 | 59292 | Hit | 5 |
| D0 | 64794 | 41937 | Miss | 1 |
| D1 | 53676 | 53055 | Miss | 5 |
| D2 | 43854 | 62877 | Hit | 5 |
| C1 | 60264 | 46467 | Miss | 4 |
| C2 | 49221 | 57510 | Hit | 8 |
| CD0 | 44010 | 62721 | Hit | 5 |
| A1 | 61047 | 45684 | Miss | 4 |
| A2 | 49383 | 57348 | Hit | 8 |
| AD0 | 44760 | 61971 | Hit | 6 |
| AC0 | 50247 | 56484 | Hit | 8 |
| AB0 | 54351 | 52380 | Miss | 6 |
| AB1 | 43821 | 62910 | Hit | 4 |

In particular C2 creates a second edge with a four-set endpoint. AC0 instead joins an endpoint to the four-set by a positive pair. That pair touches both other clauses, so immediate isolated-pair contraction would be invalid. The checker retains the pair. Since every test has a failing answer, the six-hit family needs at least 18 more tests.

Run [test_isolated_four.py](test_isolated_four.py) with python -m unittest -v test_isolated_four. All 215 splits are compared by forward counting and inclusion-exclusion. The deeper claims use only [the existing checker](test_forest_prefix.py), including its isolated-pair lemma. The independent split counts do not validate that lemma or certify the deeper search separately.
