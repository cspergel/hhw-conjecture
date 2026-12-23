# The common miss forces test nine

**Unreviewed computer-assisted research draft.** Assume [AC_CHAIN](AC_CHAIN.md)
and its earlier inputs. Take the eighth miss on 131096 or 163848
in the shared AC0 state. Label the remaining seven positive pools
(3,5,10,112,896,7168,24580) on 23 items. The budget is 15.

**Only 106496 remains at step nine**, up to permutation. It tests
one private item of the end triple together with two fresh items.

## Why 8208 fails

By AC_CHAIN, a hit on the other candidate 8208 forces 98336 at
step ten. Instead of following another hit, use the miss. The
remaining masks on 20 items with eight defectives are

(3,5,10,48,4112,448,3584,12292).

There are 6,123 assignments and 13 tests left. Mask 48 shares
bit 16 with 4112, so it cannot be contracted as an isolated pair.
Both checks below keep the full family. Both exclude every split
at height 13, giving a lower bound of 14.

## Verification

Run node test_ac_forced.js beside test_pair_seventh.js. The
[first checker](test_pair_seventh.js) counts assignments by
inclusion-exclusion. The [second calculation](test_ac_forced.js)
enumerates all weight-eight bit masks on 20 items satisfying all
eight requirements.
It splits those lists directly, retaining the original labels.

At any node, one query per count vector in the current membership
classes suffices by permutation. If a partial query hits too many
assignments no superset improves it. On a partial miss an item
that cannot be defective contributes nothing, as do all remaining
items of its class. Either child above capacity or excluded at its
remaining budget rules out the split. Both calculations use the
earlier isolated-pair identity and forced singleton rule. In the
list version, fixing one particular member of an isolated pair
defective gives representatives for its contraction, and the
height budget decreases by one. Memoization retains the live mask,
defective count, ordered constraints and height. Removed bits cannot
enter future tests. The two calculations share these mathematical
assumptions.

As a control, the list checker accepts both children of opening
16392 in [FOUR_PAIR_CONTROL](FOUR_PAIR_CONTROL.md) at height 13,
and rejects height 13 for their parent by counting.

## What is still needed

The 106496 miss has exact cost 14 by FOUR_PAIR_CONTROL. Its hit leaves
12,339 assignments at height 14. If that hit is impossible, both
eighth queries are excluded. If the hit fits, the common miss fits
and those two eighth queries must instead be checked on their own
hits. This result alone eliminates neither eighth type.
