# Paying the third leaf on a triple

Unreviewed extension of [Smooth paths](SMOOTH_PATHS.md). It removes the particular failure there while retaining that draft's bound with coefficient .844. There are still unpaid contacts. All packet, layer and mean assumptions remain the same.

## Revised component prices

Use the high and low prices H,L of Smooth paths except for the following rows. W is a triple with a distinct private leaf joined by a pair to each of its three positions. Z has just two of the three leaf edges.

| Component | H | L |
|---|---:|---:|
| W | 4.736 | 1 |
| Z | 3.324 | 1 |
| P2 | 2.265 | .55 |
| Pm for m ≥ 3 | m+.389 | .40m−.43 |
| Dm for m ≥ 3 | m+1.067 | .40m+.35 |
| Cycle of m ≥ 4 edges | m+.140 | .40m |

In particular P3 now has low price .77. Lowering this price makes the miss below affordable for a larger interval. Merely adding W to the previous table would leave a gap.

## The new transition

In Z, test the remaining private position of the triple with a free item. On a hit require the tested pair, yielding W. On a miss set both items good. The remaining two positions of the triple form a pair, so their two earlier leaf edges give P3.

For z > 0 write s = (1−z)/z. The excess in (1) of [Smooth inventory](SMOOTH_INVENTORY.md), divided by z, is

    hit     .412 − s,
    miss    2B − 1 + .065 + .77s.

The hit pays for s ≥ .412. The miss pays up to at least .412 since 2·.30576−1+.065+.77·.412 < 0. At z = 0 use the usual fixed hit. With the old P3 and Z prices the miss instead costs 2B−1+.067+s, which ceases to pay below the new hit threshold.

Now **any** subsequent query touching W may hit by fixing one tested member defective. A triple position leaves two pending pairs. A leaf leaves Z. In both cases the low price does not increase. At the high endpoint the largest output cost including the fixed defective is at most

    3−2B + max{2(2−2B), 3.324} < 5.736.

This works with any additional padding and gives no new unpaid contact. For the terminal comparison W has independent mass

    (1−q²)³ − (pq)³.

The second term removes the case of three good triple positions with all leaves defective. The test verifies that the mass exceeds 2^(−4.736). W is bounded in size and has degree at most two. The smooth maximum and terminal arguments therefore apply unchanged.

## Checks and limits

Run `python -B -m unittest test_third_arm test_smooth_paths test_smooth_inventory test_packets`. The test substitutes the revised table into the previous move checks and verifies the new masses and transitions. The affine reduction for arbitrary lengths continues to hold because the long path, arm and cycle prices have the same respective slopes 1 and .40. The tests from Smooth paths still test its old counterexample at its own prices.

The modified construction gives the same necessary condition T ≥ n−.844R−O(√n) on its own path. No contact in W needs to be counted. The new pair on the last private triple position in Z needs no charge either. This does not cover arbitrary queries touching Z. For example a test of an outside leaf of Z with a free item raises the different question of how to extend an existing arm when another arm is already present.
