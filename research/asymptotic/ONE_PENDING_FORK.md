# One pending fork and arbitrarily many singleton helpers

Unreviewed local extension of RETIRE_FORKS. This is another sufficient history condition. The earlier three-pending-helper alternative can still be used separately.

## Condition and example

Keep the raw singleton and bare-fork side components, distinct extras and isolation conditions of RETIRE_FORKS. For a final bare fork, its pending interval starts with the first of its two source hits. It ends as soon as both sources have reduced to their final pairs. Require at most **one such interval active at any time**. No concurrency bound is imposed on helpers ending in singletons. There is no limit on the number of successive forks.

For instance let X₁ through X₄ be distinct extras with selected hits still to come. Take positive helpers

    {X₁,R,L₁}, {X₂,A,L₂}, {X₃,B,L₃}, {X₄,C,L₄}, {X₂,R,L₅}.

Let A,B,C and the extras later clear, with the extras each clearing after their selected hits. Let R and all five L positions survive. The displayed sequence has five pending helpers before any removal, but only one eventual fork, on R,L₁,L₅. This illustrates the history condition rather than a cost-minimizing sequence.

The singleton-only condition is included. With overlapping pending intervals the earlier three-helper rule may still apply, for instance when a third arm starts before two earlier arms finish. Neither condition covers every history.

## Why only one group may escape the removal reserve

Use the companion-mask representation and exact interval masses of OVERLAP_FAMILY, with fork retirement as in RETIRE_FORKS. A singleton helper has a private leaf and must eventually lose every companion. A fork arm also has a private leaf but keeps its center. The center is a side bit, never one of the six extras.

Consider any intermediate state. A currently present arm of the pending final fork contains its center bit i. No other helper outside that fork can contain i. It would still contain i at evaluation and violate the raw component condition. Thus either all remaining masks must reduce to singleton leaves or all exceptions are precisely the one or two masks containing one common side bit i. The partner need not have been asked yet. Even if a later fork starts after this one finishes, it contributes no current masks.

For the multiset H of pending masks let C(H) be the singleton removal reserve of OVERLAP_FAMILY. Use the minimum of C(H) and

    C({a in H | i is absent from a})

over every side bit i that is present in one or two masks. Enumerate occurrences with multiplicity. The actual exception set is one of these choices. An incorrect guess can lower the minimum but cannot overstate it. In particular the calculation never pays for an arm by assuming that its surviving center must clear. This estimate concerns the current masks only. It is recalculated at each state, never carried into the paid cost.

The pending condition passes through the ordinary projection. As in RETIRE_FORKS, an omitted fork arm either leaves an isolated pair, which has a separate surplus, or the entire fork disappears from the calculation. The remaining ordinary forks have the same start and completion tests. Sequential processing of a mixed miss can only finish a fork, never start another one. The incoming and early-contact alternatives in that draft remain in force.

## Other reductions in the search

### Detached single arm

Suppose a mask is just a side bit R and no other mask contains R. Its positive pair is {R,L} with L private. If R is used in a later positive before clearing, the first such positive has width at least three. A two-item helper would require one extra and one surviving private leaf, and R could be neither. The pair makes the R marginal at least 1/(2−p). The new hit probability is at least 1−q²(1−1/(2−p)), enough by CLEARING_HUBS. Otherwise R must clear because a single isolated pair is not an allowed final component. Charge the ordinary lower bound w = (1/(2−p)−z)² on the eventual removal, rounding down as before. The pair is independent of the other positions until then.

The code can therefore forget the mask and book w immediately on histories still requiring a search. If several such masks disappear, they have distinct isolated side bits. No extra is forgotten this way. Completed two-arm forks are retired first. As in REVERSE_FOUR, the physical charge is on the eventual removal using the earlier mixed-miss allocation. The remaining masks cannot claim that position as a last companion.

### First contacts on separate clauses

For a mask disjoint from every other mask and containing at least one extra, with none of its extras selected yet, its isolated clause must be touched again. Until then only side zeros may shorten it. For clause size k in {3,4}, the marginal of any remaining member is at least xₖ = p/(1−qᵏ). The earlier width-two exception is disposed of by its pending selected hit. For a first contact of width at least three reserve the squared positive excess above z of

    1−q²(1−xₖ).

It is safe to sum these first-contact reserves. If multiple designated first contacts coincide, the touched clauses are still independent of one another and of exterior constraints just before that test. Take one touched position per clause. For j distinct clauses the hit probability is at least

    1−q^(3−j) ∏(1−xₖ).

Any remaining queried positions have marginal at least p after conditioning on the preceding zeros. There are at most three designated clauses since each ordinary helper of width at most four includes a new private leaf, and a selected hit uses just one extra. The seven comparisons for j = 2,3 and all size mixtures use the lower p endpoint .164 in this joint bound and the upper endpoint .1842 for all individual charges. They show that the single squared hit cost covers their sum. These reserves are separate from the negative-outcome reserves.

### Testing a candidate before constructing its mass

At a state, bound each existing companion's marginal from below by the same conditional zero calculation used for removals, even for an extra whose actual removal is not yet permitted. This is an evaluation of a probability, not a move. If a candidate helper has k companions and a private leaf and includes a position of marginal at least x, its hit probability is at least 1−(1−x)qᵏ. Conditioning on that position being good leaves increasing requirements. Reject a candidate if this squared positive excess plus the paid cost and current removal reserve already meets the cutoff. Do not include first-contact reserves in that rejection, since this hit could realize them.

## Reproduction and status

Run `python -B -m unittest test_one_fork` from this directory. The price comparison is exactly that of RETIRE_FORKS. Through .169 the graph estimate requires no search. The remaining 16 interval searches use forks, retirement, fast pruning and the one-fork reserve, with no bound on pending helper count. The state and mask safety limits fail the test if reached. The queues exhausted with 241,054 retained states summed across the intervals. The observed peak was six masks. It is not an input limit.

A separate comparison uses the old and new checks at a cap of two pending helpers on two intervals. The cap prevents two different final forks from being simultaneously pending since a third pending helper would be needed to introduce either missing partner. Both checks exhaust their queues. This is a regression check, not a proof of every pruning step.

The search ignores which side position was intended as a center when merging states. Every bound used on a retained state is necessary for every qualifying continuation, independently of that designation. No history is claimed to qualify merely because an accepting path exists in a relaxation.

This remains a local, computer-assisted argument. The global bound T ≥ n − o(n) for 2d < n ≤ 3d still assumes the exceptional count J is o(n²). Unrestricted overlapping forks, general raw side components and contacts outside the isolated family remain unresolved.
