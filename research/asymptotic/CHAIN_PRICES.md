# Short and long pair chains in the transition interval

Local unreviewed research draft. This replaces the interval .70≤u≤5/7 of the earlier weighted argument. It uses the auxiliary restrictions and pending-pair convention of ADAPTIVE_BLOCKS §3. See HALF_PRICE.md for the application. No claim of priority or independent certification.

## Statement

Set b=1−u, a=1+2u, ρ=.5−b, η=b/4 and R=ρ−η. Here 2/7≤b≤.30. At the start of an ordinary epoch there are c disjoint incoming forks (two intersecting positive pairs each). Use the terminal reduction of LOWER_CARRY, except retain **every** residual two-leaf star as a fork. Denote the output count by c′. Fix centers of all larger stars and book the P isolated single edges. Then some transcript of t ordinary tests with at most 2t new goods satisfies

    t+P ≥ aD+bG − (b/2)(c′−c) − 3r,                           (1)

where D is the net increase in fixed and reserved defectives, G the new negative count and r the number of exceptional witnesses. This is a local statement before imposing the total, subject to the same extension checks as in UPPER_EXIT.

## Price on auxiliary clauses

Maintain pairs and triples of degree at most two, counting incidences with multiplicity. A pair path has outside ends (degree one) and attached ends (in a triple). Pair cycles have no ends. Give every active clause unit price, plus the following corrections.

* Each outside end costs ρ on a single-edge path and R on any longer path.
* A path of exactly two edges with both ends in the **same** triple costs η extra.

Call the sum V. A free single edge costs 1+2ρ=a−1 and moves immediately to the pending list. A fork costs 2+2R=a−b/2. For actual tests t, auxiliary fixed defective and good counts A,C and auxiliary pending count J, maintain

    t+J ≥ a(A+J)+bC+V − (a−b/2)c.

Skip forced answers and redeem pending pairs first as usual. A newly isolated single edge can be priced before contraction since replacing it by a pending reservation has zero net effect. Elsewhere use

    2ρ+2η ≤ 2b,   3ρ−η ≤ 2b,   ρ≤b,   2R≥η,   R≥η.

Releasing any attachment to become an outside end costs at most ρ. Joining two attached arms by a new edge after removing their common triple cannot increase end prices. It merges paths into length at least three or closes a cycle. The two joined positions had been ports (each in a pair and the triple). The new path cannot earn a short-loop surcharge. All price changes below concern the corrections unless explicitly including unit clause prices.

## Answer policy

Delete fixed goods, skip forced answers and use the following priority.

1. If two tested positions are in one triple, replace that triple by their positive pair. This is a hit. At most three new outside ends and at most one new two-edge return arise. Pre-existing outside ends on paths being joined never become more expensive. The cost is at most 3ρ+η≤1. This includes positions shared with a second triple.
2. If a queried degree-two hit would raise corrections by at most 2b, fix that label defective and delete both clauses. This pays because 3−a=2b.
3. Prepare every remaining queried degree-two label as described below. The tested positions now have degree at most one.
4. At width at least three, require a positive triple on three tested labels. If the new triple creates a two-edge return, its two ends had been outside on a two-edge path and pay 2R≥η. No other increase occurs.
5. At width two with both labels of degree one, add their positive pair. With an outside pair end and a free label also add their pair. In the latter case extending a path cannot increase its outside-end rate. In the former case a new two-edge return requires one position previously outside at a single edge, paying at least η. No new outside end is created in this former case.
6. The remaining width-two tests have two free items or a free item and a private triple position. Miss both. The shortening of a triple can create at most two outside ends. If a two-edge return is created instead, one of the two other positions was in a pair and the other in another triple. Thus neither creates an outside end. The available gain is 1−2b=2ρ.
7. Miss a singleton. On a free or private triple singleton the previous shortening bound suffices. For an outside singleton fix the opposite neighbor defective, deleting its two clauses. Before the change in corrections this earns b. If the neighbor was in a triple, the single edge loses its ρ and the two remaining triple members can cost at most 2ρ. If it was in two pairs, peeling two edges from a path raises the correction by at most 2η. The one possible new end replaces the original outside end, with a possible change of rate at both ends. Cutting cannot create a new attached return.

Step 5 needs one exception. If the two labels are a **prepared** outside end of a formerly attached two-edge path and a free label, the preparation may have created an unpaid outside charge. Use the special miss below. More generally preparation is accounted jointly with the answer, never charged as a test.

## Checking the preparation

For a hit on an interior vertex of a pair path, removal of two edges releases at most two ends. The at most two old outside ends can each increase rate by η. A broken cycle costs at most 2ρ. Thus step 2 always handles these labels.

For a vertex shared by two triples, a hit costing more than 2b must expose at least three pair ports, since 2ρ≤2b. One side therefore has two ports. Strengthen that triple to the positive pair of its other positions, leaving the tested vertex private in the second triple. Joining those arms raises no correction. This is a restriction, not a physical query.

For a vertex x in a triple and a pair, consider the length m of the incident path counted from x. On a hit delete the first edge, then the triple. For m=1 the edge deletion introduces no new outside pair end. For m≥3 it introduces at most R, since the tail still has length at least two. The other two positions of the triple introduce at most 2ρ, so R+2ρ≤2b suffices. These upper bounds also work when the far end is on the same triple. For m=2 the tail can increase corrections by at most ρ+η, including the rate change at an old outside end. Unless both other positions are ports, the total is at most 2ρ+η≤2b. If the two-edge path returns to this very triple, the now-free remaining edge costs 2ρ and the third position costs at most ρ. The disappearing surcharge η makes this affordable.

Only m=2 with two other ports and no return can therefore remain. Strengthen the triple to a pair on these two ports. This leaves x an outside end of the old path. Temporarily defer its end charge. By step 1 the triples used in preparations contain no other queried position, so preparations are on distinct triples. The joins can interact through a common path, but none shortens a path or creates a return of length two. Positions whose end charges are deferred are the tested vertices themselves. All newly attached or joined paths in steps 4–5 use the prices **before** those deferred end charges. In a width at least three choose prepared outside ends first. If more than three such ends need preparation, a positive triple on any three suffices and the other preparations are not made. Likewise unused private-vertex preparations can be omitted. A selected prepared end becomes internal or attached. A newly formed two-edge return in step 4 might then have had no previously charged outside ends, so the normal argument for that surcharge needs the refinement below.

If two selected prepared ends are opposite ends of the same two-edge path, require their positive **pair** instead of a triple. This closes a cycle, with no surcharge. Omit all other preparations in this case. The two-edge path was present at the start since joining arms creates paths of length at least three. If just one was prepared, the other ordinary outside end paid R≥η. The same check applies when adding a pair in step 5. A new two-edge return there requires an old single-edge path, whereas a prepared end lies on a path of at least two edges.

For the exceptional width-two test x plus a free label, or a singleton x, there is only one preparation. Write x,y,z for its two-edge path. Since z was not on the removed triple, it is still either outside or attached to an unchanged triple. Miss the query and fix y defective. Removing both path edges costs no increase in corrections measured **from before preparation**. The new pair on the former ports replaced one triple. Thus the net gain is at least 3−a−2b=0. This also handles a singleton x with still more slack.

## Terminal extraction

Append fictitious singleton tests on the P matching edges. As in LOWER_CARRY every ordinary singleton and every matching edge is then represented by a fixed defective. A residual star not represented by one must have each of its edges present as an auxiliary pair, by setting its endpoints to zero. Thus it has two edges, and is retained. The two clauses pay 2. Each leaf pays R either from its end price or from another incident clause. The latter cannot be reserved to another such star since the stars are vertex-disjoint. At most 3R≤1 is requested from a spare clause. This yields 2+2R=a−b/2 per retained fork, including those that could instead pay the full price a through a fixed defective. Dropping nonnegative pending surplus gives (1).
