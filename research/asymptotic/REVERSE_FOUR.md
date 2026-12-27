# Four-item helpers before or after a selected hit

Unreviewed research draft. This extends SIDE_RESIDUALS for an isolated family of six sources on an induced K₂,₃. The result is a local payment under the assumptions below. The inherited conclusion T ≥ n − o(n) for 2d < n ≤ 3d still requires the exceptional count J = o(n²). No such bound for arbitrary trees is proved here.

## Additional alternative

Keep the history and projection conditions of SIDE_RESIDUALS. For each four-item helper allow one more alternative, independently of the order of the tests. The helper consists of one extra X and three side positions A,B,C private to this helper. Private means no other positive occurrence through evaluation, after stripping previously negative labels from each test. Any of the side positions can be removed by misses in any order, including in the same query as X. Multiple such helpers can share X. Other allowed helpers can still use X.

There is a small relaxation when the residual is a singleton. Only the two side positions that clear need be private in the physical history. If the survivor occurs again among retained sources, one source is unused because the singleton subsumes the other residual. Otherwise the survivor is private in the projected history, which suffices.

For a retained ordinary helper with three private positions the possible nonempty residual sizes are three, two and one. Three gives an unused source. Two gives an isolated edge, which receives the nonfork surplus of NETWORK_HELPERS. Thus whenever the search is needed, **exactly one private position survives** in every such helper. Use the earlier unused-source and side-component alternatives before the search. As in SIDE_RESIDUALS, an incoming edge is counted in its shortened form. It has no four-item hit charge. In the remaining cases it is a private pair on X or belongs to the earlier incoming-fork analysis. A wholly private incoming pair with both endpoints surviving cannot support a second edge of its fork.

## Why the order matters

Start with free positions at p = .184 and q = 1−p. Ask {X,A,B,C}, then {X,u,v} following a hit. Their hit probabilities are

    a = 1−q⁴,      b = 1−q²(1−p/a).

At z = .50954 the sum (a−z)² + (b−z)² lies strictly between .0042167 and .0042168. This is insufficient for the high-end two-hit comparison in SIDE_RESIDUALS. The new search includes the full history through the selected hits and clearing of all extras. A positive test can be charged only once.

## Extra transitions in test_hub_network.py

Let t be the current number of private positions in a retained helper while X is active. Given X defective, its factor is one. Given X good, its factor is 1−q^t. All private positions of different helpers are disjoint, so these factors multiply conditional on the extras. The extras themselves are integrated jointly as in CLEARING_HUBS.

* A hit introduces t = 3 (code 4096+i for bit i of X). A private zero shortens it to t = 2 (8192+i), then to the ordinary private pair (1024+i). Give these shortenings zero cost. The final private position cannot clear.
* To compute the marginal of X, forcing X defective integrates all t positions freely. In scale D = 10000, one free factor D is represented by code 1024, and the remaining factor is D^(t−1).
* When X actually clears with t ≥ 2, discard the detached requirement from the conditional law on the other labels. Its positions are private. It must later shrink to a singleton, so immediately before its final removal of a position it is a positive pair. Either member of a positive independent pair has conditional defective probability 1/(2−p). Charge the lower bound
     
      w = max(0, 1/(2−p) − z)²

  on this final removal. It is below the cap .006. Use the lower grid endpoint and round the marginal down to millionths. The code books this cost upon detachment. Its witness is the actual later removal, possibly later in the sequential ordering of the same miss. The dropped requirement can never affect any other retained hit or marginal.
* With t = 1 when X clears, the ordinary marginal charge on X already counts the effect of the pair. There is no later private charge.

The sequential conditioning for a miss is that of HELPER_CHARGES. Process all relevant zeros in a chosen order, including those on detached pairs. Only one position per detached requirement is charged, and that position belongs to no other helper or selected source. The earlier width bound thus applies even when several detachments and final removals share a test. Detached private pairs can be evaluated past the last selected hit because their positions stay isolated through evaluation.

## Lower bounds used for pruning

For each wide helper still attached, allow two choices. Either it will detach with at least two private positions left, reserving w, or it will contribute a private pair on X before X clears. Combine the second choices with existing pairs and the orientation choices of links in CLEARING_HUBS. Reserve w for one pair at an endpoint and .006 for at least two. Minimize over the choices. They include the actual order, and this avoids counting several charges for one clearance of X. In particular two wide helpers are allowed to detach separately for 2w, which can be smaller than .006.

If the selected hit on X is still pending, reserve a separate lower bound for it. Given a helper with t private positions, the marginal of X is at least

    p/(1−q^(t+1)) = 1/(1+q+⋯+q^t).

Condition outside X and these private positions. The other positive requirements either force X defective or leave this conditional probability unchanged. Further private zeros can only improve the bound as t decreases. At the selected triple, conditional on X good, the other two positions are both good with probability at most q² by monotonicity of the remaining requirements. Hence the selected hit probability is at least

    1−q²(1−p/(1−q^(t+1))).

This increases with p. Use the lower interval endpoint and the shortest pending wide helper, once per X. The selected hit is distinct from all reserved removals. A pending ordinary private pair before its selected hit already pays the entire cutoff as in CLEARING_HUBS. As with the earlier reserves, no pruning estimate is carried into the continued path cost.

## Price check and reproduction

The original relaxed search using a uniform .003 squared cutoff for .169 to .174 reached a terminal state of cost .002595273277 on the first grid cell. That run failed to certify the stronger cutoff. Rounded interval costs need not correspond to a realizable strategy. Use the actual required graph comparison instead.

With s = .49046, R = (1−s)/s and price m/1000, the test checks

    ((1+p−p³)/R⁴)^1000 s^m < 1

at each upper endpoint through .184. The numerator increases over the range. Above .184 use the earlier .025 payment. The pairs of upper endpoint and m, starting at .164, are

    (.169,1) (.174,5) (.176,7) (.178,9)
    (.180,12) (.182,14) (.184,16) (.1842,25).

Use coefficient a = 100/103 − .003, subtracting another .372 for the last range. The integer cutoff is floor(10^12 m/(1000·2.8a)) + 1. The script checks the comparison in rational arithmetic. Each new required price is at most the applicable earlier one. Earlier sufficient payments therefore remain valid.

Run `python -B -m unittest test_hub_network` from this directory. The 21 interval queues exhausted with 70,684 retained states in total and at most eight helper requirements in a popped state. The state limit fails the test if reached. The other checks include 132 direct expansions at both endpoint probabilities, a mixed mass partition with two private helpers and a link on one extra, and the reverse-order example above. These checks concern the local calculation. They do not independently certify the whole mathematical argument.

Unresolved cases include early four-item helpers with several extras, shared side labels that clear and outside positive contacts. Large minimal requirements and induced four-paths remain separate obstructions.
