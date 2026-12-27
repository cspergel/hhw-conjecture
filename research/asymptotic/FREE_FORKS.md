# Simultaneous unfinished forks in the isolated helper family

Unreviewed computer-assisted research draft. The local payment now allows any number of overlapping unfinished forks. It imposes no order on when a helper hits or when its companions clear. This removes the concurrency conditions of RETIRE_FORKS and ONE_PENDING_FORK for the family below. It does not establish a global bound on the exceptional count.

## History condition

Consider an induced K₂,₃ on S as in SIX_SOURCES. Read pools after stripping positions already known negative at the time of the query.

1. Choose the six positive sources, one per final edge. Each is the edge with at most one extra position. The extras are distinct and all have cleared by the history under evaluation. Until both the six hits and all these removals are complete, no other positive touches S.
2. Take a side set P disjoint from S and the extras. Through evaluation every other positive meeting an extra and every positive meeting P consists of one or more extras and one or more side positions. Call these positives helpers. Negative tests can meet P.
3. On the side positions draw every two-item residual of a helper at evaluation, before dropping redundant requirements. Exclude a K₂,₃ subgraph here, including one with extra internal edges.

There is no restriction on the number of helpers, the number ending in pairs, or how many are pending at a time. For instance the first arms {X₁,R,L₁} and {X₂,U,L₂} may both precede the second arms {X₃,R,L₃} and {X₄,U,L₄}, with all four extras still present and the two fork centers and four leaves surviving. This can violate both earlier concurrency conditions.

Use this as an additional qualification for the exceptional packing in the prior drafts. The proposed consequence is still T ≥ n − o(n) for 2d < n ≤ 3d **if** the maximum path sum J of exceptional packing sizes is o(n²). Uncontrolled contacts on S, failure of side isolation, side copies of K₂,₃, large minimal pools and induced four-paths remain outside this argument.

## Reduction to the search

Use the ordinary projection of SIDE_RESIDUALS. Each pre-epoch selected source becomes its own incoming direct edge by uniqueness. No other incoming edge can touch S. A retained incoming edge off S has a literal pair witness, so if it meets this family both endpoints belong to the side set or extras. Dropped positives add no incidence. Any projected side pair at evaluation is a physical residual pair, so the subgraph exclusion persists. Retain the incident initial requirements with the ordinary ones. Ignore detached initial components.

The following cases use the existing estimates, in order.

* If a side source is unused, the allowance of NETWORK_HELPERS covers the reduction. This includes a residual of size at least three, a repeated source, a pair touching a singleton or a pair lost to the exceptional cover.
* Otherwise the surviving side pairs form components with no induced four-path after exceptional deletion and no K₂,₃. A nonempty edge component other than a bare fork gives the .025 surplus of NETWORK_HELPERS.
* What remains consists of isolated singletons and disjoint bare forks. The sole survivor of a singleton and the degree-one endpoint of each fork arm are private in the retained history. Any other positive containing one would still contain it at evaluation. Designate it the private leaf of that source. Every other position of the source is a companion. A fork arm keeps its side center, while a singleton loses every companion.

An incoming fork outside S therefore has two private leaves. A first ordinary positive on the center pays by its marginal of at least 1/(1+pq). Without such a contact the fork can be ignored. A still active extra must have a later selected hit. The possible starts on S are empty or one incoming fork of either orientation. Any ordinary helper of width at least five pays directly as in SIDE_RESIDUALS. The remaining ordinary helpers have one to three companions apiece, at least one an extra at the moment of the hit.

The ownership argument is that of SIDE_RESIDUALS. A selected edge meeting the surviving side set would force a whole connected selected copy into the raw side graph. A cleared side position cannot serve as a different owner's extra for the same reason. Each extra has only its own selected source eligible to be a charged edge. Distinct charged reductions use distinct selected edges. Thus helpers, side resources and clearing positions used here are not shared between owners. The existing separate accounting for older nested copies is unchanged.

## What removes the concurrency limit

The earlier one-fork search exempted masks containing one candidate side center from its last-removal reserve. Here **every mask with a side bit is exempt**, even if those masks could not all belong to forks. Only masks entirely on extras are forced to become singletons. This weaker reserve applies for any number of pending forks.

The state is the pair of direct and active selected masks and the multiset of helper companion masks from OVERLAP_FAMILY. Only the six low bits denote extras. The search tries every available direct and padded selected hit, every removal of an active extra or a present side companion, and every new helper on one to three companions containing an uncleared extra. For new hits it chooses the lowest included extra first, then larger existing bits and the needed number of fresh side bits. The implicit private leaf is always new. Symmetries permute rows and columns of the six edges and rename side positions without merging distinct bits.

On removing a bit, erase it from every incident mask. A vanished mask leaves a detached singleton. Price the move before forgetting any newly isolated component. Two single-bit masks on the same side center with no other incidence can be retired together by RETIRE_FORKS. One such mask with no other incidence is charged the later removal bound w and forgotten by ONE_PENDING_FORK. A positive reuse before that removal would already pay the entire cutoff. No selected extra is retired this way. When a final fork completes it necessarily retires, since any other incidence of its surviving center would persist at evaluation. A successful cheap history would reach all six edges direct with an empty multiset.

For pruning use the last-removal recursion of OVERLAP_FAMILY on just the extra-only masks. Each private pair gives a lower marginal of 1/(2−p) and two give at least 1/(1+pq). If a private pair is already on an unselected extra, its later selected hit suffices. Any new helper of width at least three on the companion of a private pair also suffices. The sum of first-contact reserves on isolated clauses and the candidate-hit marginal screen are justified in ONE_PENDING_FORK. In particular the latter screen does not include the first-contact reserve. Simultaneous negative answers use sequential conditioning and the sharing bound of HELPER_CHARGES.

## Arithmetic in fork_search.rs

All computations use integers with overflow checking. For an interval, let d and s denote the selected masks and let C(d,s) be the mass of their positive requirements. At an endpoint, sum over the 32 core assignments, multiplying by p once for each unmet active edge. For a subset of t helper occurrences with union B of companion bits, the inclusion-exclusion term before its sign is

    q^(t+|B|) C(d ∪ (s ∩ B), s ∖ B).

The leaves are distinct. Every shared bit is counted once in the union. This is the same joint mass as in the Python solver.

Use scale 10²⁴. Each core assignment has five bit factors and at most six added factors p. Each product rounded down loses less than one scale unit and later factors are at most one. The 32 assignments therefore lose at most 352 units in total. The additional q power has exponent at most 4m ≤ 48 for m masks. Each unsigned term has error at most 400 units. Subtract 400·2^m from the signed sum at the lower endpoint and add it at the upper endpoint, clipping the lower bound at zero. The full positive event is increasing, so these enclose the entire interval even though the signed terms need not be monotone.

Divide opposite endpoint bounds for a hit and round outwards to millionths. For a clearing marginal use the complement of q times the mass with the bit good divided by the parent mass. For each vanished mask multiply the numerator mass upwards by p at the upper endpoint for its forced private leaf. Use the largest q and the lower parent bound. If the lower bound is insufficient, use zero for the marginal lower bound before the independent-bit floor. The same calculation can bound membership of a proposed hit without making that clearing move.

The full search never prunes because there are many pending helpers. A popped state with 12 masks, more than 3,400,000 retained states, or a terminal below cutoff fails the run. A transition from eleven masks may construct twelve and price it. Before adding a helper there are at most 22 side bits, since every helper originally had an extra. Two fresh bits fit in a 32-bit mask with six extra bits. The full mode uses a sentinel bound of 12, checked by the failing assertion before the bounded-mode branch. Numeric bounds below 12 are diagnostic and print BOUNDED.

## Prices and results

Up to .169 use the direct comparison of RETIRE_FORKS. For the fifteen cells of width .001 from .169 through .184, use prices m/10000 with

    m = 2, 13, 24, 35, 46, 57, 68, 79, 90, 101, 111, 122, 133, 144, 154.

For each upper endpoint p the Python test checks ((1+p−p³)/R⁴)^10000 s^m < 1 with s = .49046 and R = (1−s)/s. These symbols here denote the reference constants, not masks. Larger joins need no payment outside the short interval. The squared cutoff is m·.000036. The final cell [.184,.1842] uses price .025 and cutoff .0142. The test checks the effective divergence multipliers of SHARED_ZERO exactly. Coarser prices previously exhausted the search resources on a low cell. The per-cell comparison removes unnecessary slack without weakening the required inequality.

From this directory run

```sh
python -B test_free_forks.py
python -B -m unittest test_one_fork.OneFork.test_contact_sum test_shared_zero test_network_surplus test_retire_forks.RetireForks.test_retire test_overlap_family.Family.test_raw test_overlap_family.Family.test_zero
```

The first command requires rustc with Rust 2021 support. It builds a temporary checker without Cargo dependencies. It fails if rustc is absent, while general unittest discovery skips the compiler-dependent checks in that case.

The 16 full queues exhausted with 2,117,857 states summed over intervals. The final interval contributed 2,069,545, with a peak of ten pending masks. The Python test checks 936 mass enclosures against exact integers and compares bounded runs of the two implementations. A separate replay of the 15 lower cells with the Python solver using forks, retirement and fast pruning, with no one-fork restriction, matched all 15 state counts. The high cell had a full Rust run and a two-helper comparison in Python. The implementations share the mathematical reductions. These checks do not constitute independent review or settle unrestricted HHW.
