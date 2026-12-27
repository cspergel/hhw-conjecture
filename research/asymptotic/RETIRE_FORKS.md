# Completed forks and three pending helpers

Unreviewed research draft extending OVERLAP_FAMILY. A surviving pair need not stay in the search forever. Two such pairs that form a finished isolated fork can be removed from the probability calculation together. The bound below limits concurrent pending helpers, with no fixed bound on the total number of completed forks.

## History condition

Keep the isolation, distinct extras and six selected sources on S of OVERLAP_FAMILY. In place of the singleton condition allow the following alternative.

* After all negatives through evaluation are stripped, the raw helper occurrences are disjoint singleton components and disjoint bare forks. A bare fork consists of exactly two pairs {R,L} and {R,M} on three distinct side positions. Components do not share positions and there are no repeated residuals.
* Read the history in order. Count a helper as pending from its hit until it reduces to its final singleton, or until both arms of its final fork have been asked and reduced to their final pairs. Require at most three pending helpers after each test. Count both arms until the fork is complete.

This is a sufficient condition. Keep the unrestricted singleton-only rule separately. A sequence can finish any number of forks, each time freeing two places in the pending count. Their residual requirements remain in the terminal graph and their graph cost is still accounted for by the old bare-fork argument.

## Projection and initialization

Each singleton and each degree-one endpoint of a final fork is private in the retained history. Any other positive containing such an endpoint would retain it through evaluation. The isolation rule would make that positive another helper, contradicting the raw component condition.

Use the ordinary projection from SIDE_RESIDUALS. A retained initial edge has a literal source already reduced to a pair. Thus in the side family every such edge contains its private endpoint. An initial fork has two private endpoints and a common center. If its center has an ordinary positive contact, the first contact pays by the two-private-leaf estimate. Otherwise it does not interact with the search. As before, an extra at its center must have a later selected hit. Initial forks touching S use the old selected starts.

Dropped helpers can leave an isolated pair in place of a final fork. In that case use the nonfork component surplus of NETWORK_HELPERS, or the unused-source allowance if the edge is lost to the exceptional cover. Otherwise each surviving ordinary fork has both arms. An initial arm in such a fork would already be paired with its other initial arm or the initial center would have an ordinary contact. With the initialization cases disposed of, both arms of every searched final fork are ordinary. Their completion occurs by the same physical test as in the original history. Skipping helpers and ignoring detached initial requirements cannot increase the remaining pending count. Within a miss process zeros sequentially. This creates no new helper and can only complete requirements.

## Retirement

In test_overlap_family.py each unresolved helper is a private leaf plus its companion mask. After pricing a transition, if a side bit R alone is the entire mask of two helpers and no other mask contains R, remove both. The probability factor of those clauses is

    p + q p².

Indeed either R is defective or both leaves must be defective. When detached, this factor cancels in all future probabilities on other positions. The code tests the factor identity with the integer scales of the parent search, including examples with unrelated helpers. The step does not remove any edge from the actual terminal graph.

The code retires such a component even when its center could clear later. This is safe for the following reasons.

1. If R clears without an intervening positive contact, its component has supplied no information about other retained positions. Ignore the additional cost and singleton requirements. In a mixed negative query put the omitted positions after the positions being charged. This is the same width allocation as HELPER_CHARGES.
2. If R is touched by another positive first, its marginal is at least 1/(1+pq). The hit alone exceeds the entire cutoff. The two leaves are private. The only relevant contact is a helper of this owner. Its charge uses the usual ownership rule.
3. The rule never retires a selected extra in place of a side bit. Such a bit may still be needed in a selected query.

A retired name can be reused as a fresh side bit because the old component has no remaining interactions on a path requiring the search. A final bare fork always meets the retirement criterion on completion, since there is no third residual incident on its center. Thus the search needs at most the stated three pending masks. A hit creates one new helper with an extra still in its mask, so a hit cannot itself complete a final fork or singleton and no fourth transient slot is needed.

## Search changes

Run `python -B -m unittest test_retire_forks test_overlap_family`. The new check calls the shared search with bound=3, forks=True and retirement=True. In the removal reserve ignore masks containing any side bit, since one such bit might survive. The remaining masks use only extras and therefore really must reduce to singletons. Their last-removal lower bound and private-pair estimates are unchanged. The isolated-clause estimate still applies to a clause with extras all awaiting selection. Those extras will have a positive contact before they can clear. Terminal states permit completed forks, which in this mode have already been retired.

Through p = .164 use the earlier graph estimates. For .164 to .169 the test checks 1+p−p³ < R⁴ at .169 with R = .50954/.49046. The left side increases. Thus an exposed block needs no payment there, and larger joins need none outside the short interval by EXTERIOR_BIAS. This is why the first five earlier grid cells require no search. For the other 16 cells use the same rational price checks and cutoffs as OVERLAP_FAMILY. All queues exhausted, with 182,352 states summed over the cells. The peak was three as imposed by the history condition. The separate visited-state safety limit would return failure.

The unbounded pending-count experiment with surviving pairs has not been certified. The result does not extend to arbitrary raw side graphs or remove the subquadratic exceptional-count assumption in the global argument. No unconditional asymptotic or strict conjecture result is claimed.
