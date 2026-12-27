# Paying for private helper tests and the misses that clear extra labels

Unreviewed local extension of EXTERIOR_BIAS. This covers its example in which the six selected divergences tend to zero. It does not bound arbitrary interactions among outside tests.

## History rule

Keep all preceding alternatives. For an induced K₂,₃ on S choose the six selected hits as before, using tested pools after deletion of already known negatives. Allow this additional alternative.

* Each selected query is its eventual edge or that edge with one extra position. Use a different extra for every padded query. All extras have tested negative by the history being evaluated.
* Until both the six selected hits and the removal of their extras are complete, no other positive query meets S.
* Every other positive query containing an extra X is a helper consisting of X and k≥1 private positions. These are outside S and all extras. Each private position occurs in no other positive query through the history being evaluated, and is not tested negative until strictly after X is first tested negative. A helper may precede or follow the selected hit using X.

No bound is imposed on helper size or number. The clearing miss may include labels from other configurations. The rule applies to the examples with fresh helpers in EXTERIOR_BIAS, even when subsequent misses reduce each helper to a single witness.

As before count only copies failing all qualification rules, along with minimal pools of size at least three and induced four-paths. The proposed conclusion is T≥n−o(n) for 2d<n≤3d if the maximum path sum of these packing sizes on ambiguous labels is o(n²). The new argument changes the upper probability proof only.

## Local accounting

Work in the projected tree of the earlier drafts, with h the actual conditional hit probability and z=.50954 when p>.164. Use squared distance (h−z)² as the unit of charge. The binary divergence is at least 2.8 times this charge. No charge is required when p≤.164.

Count each ordinary selected hit and each ordinary helper hit. For the miss that removes an extra X, assign the local charge

    c(x) = min(.006, max(0,x−z)²),

where x is the conditional defective probability of X immediately before removal. If several local extras disappear at once, process them in any order, conditioning on the earlier ones being good. Compute their marginal probabilities without yet conditioning on other positions of the miss. Once X is removed its selected pair becomes direct. Its helper requirements now involve only private positions, so they cancel out of every further local probability ratio.

All ordinary probabilities on the local positions are obtained from the independent product law restricted to the selected and helper hits so far. Through the relevant time no other positive requirement can link to an active local position. Negatives on unrelated positions therefore have no effect. The probabilities are computed from past answers, even though the decision to allocate a charge uses the eventual leaf.

### Sharing one miss

Let w be the number of positions in the ordinary query after deleting negatives. For every assigned x at that miss,

    h ≥ 1−(1−x)q^(w−1),    q=1−p≤.836.

Indeed, order the w positions starting with the local extras conditioned good in computing x, then the position of interest, then the remainder. At each other step, conditional on preceding zeros, the defective probability is at least p by monotonicity of the positive requirements. A zero-probability miss need not be considered.

For w≤32 each c(x)≤max(0,h−z)²/w. At width one this is immediate. For w≥2 and x>z, the ratio [1−(1−x)q^(w−1)−z]/(x−z) decreases in x. Through x=z+√.006 use the comparison at z+.078; above saturation the numerator only increases. The script checks the 31 comparisons. At most w positions can be charged, as proved below.

For w≥33 use an expectation instead. At a node of this width the conditional expected sum of assigned charges is at most .006 w q^w, since the charges occur only on a miss. This is bounded by .003(1−q^w−z)²≤.003(h−z)², by checking w=33 and monotonicity. This comparison allows the branch with a hit to use the node as well. Writing K for expected total divergence, the expected sum of all local squared charges, including earlier alternatives using hits only, is therefore at most 1.003 K/2.8.

## Finite search

test_helper_charges.py computes a lower bound on the squared charges for one use of this rule. Start with no edges or a direct incoming fork of either orientation. The six coordinates are absent, direct, or padded with a sorted list of helper sizes. The target has all six direct. Relabeling the two sides internally preserves every transition.

For a padded coordinate with helper list t put

    A=p,    B=q ∏_{k in t}(1−q^k).

Split the mass of the positive requirements at this coordinate into A times the mass with the edge absent and B times the mass with the edge direct. This conditions on X defective or good respectively. Repeating leaves the 32-assignment mass from LIVE_PADDING. The actual marginal x is the first summand divided by the total.

* A new direct hit costs the squared deviation of the ratio of the new mass to the old one.
* Before a padded hit, any earlier helpers of that extra are independent of all other active positions. Count their charges in order using successive ratios of A+B. Then count the selected hit using the new mass divided by the old mass times the pre-existing factor A+B in the denominator.
* A later helper adds its size to the list and uses the ratio of joint masses. Equivalently the miss mass is the old mass with the extra good times q^k.
* The clearing move costs c(x). Changing the coordinate to direct discards the now independent helper positions.

Any helper with k≥5 has h≥1−.836⁶>z+.123. Its squared charge alone exceeds .015. Thus only sizes one through four need enumeration below the largest cutoff. Pre-hit lists are generated by all ordered extensions still below the cutoff. The assertion on length checks that none can reach six at this cost. Post-hit extensions are explored until pruned by cost. Nonnegative weights allow retaining only the cheapest path to each state. The certificate is exhaustion of the queue below the cutoff without reaching the target.

On each interval all joint masses of positive requirements are increasing in p. The script evaluates them at both endpoints with an integer scale 10000 per position, including private labels. Individual summands such as B are not assumed increasing. Ratios are enclosed by opposite endpoints of the full numerator and denominator and rounded outwards to millionths. For x only the lower bound is needed. The resulting relaxation can choose incompatible endpoint values at different steps, which weakens the lower bound safely.

| p range | Grid width | Squared charge cutoff | Required payment |
|---|---:|---:|---:|
| .164–.169 | .001 | .0004 | .001 |
| .169–.174 | .001 | .003 | .008 |
| .174–.176 | .001 | .0037 | .010 |
| .176–.184 | .001 | .0067 | .018 |
| .184–.1842 | .0002 | .015 | .025 |

The 21 interval searches visit 16,321 distinct below-cutoff states summed over intervals. The first four payments bound the exposed block factor (1+p−p³)/R⁴ by s to the negative payment, using the right endpoint. Larger joined graphs require no payment there. The last row uses the .025 bound of LIVE_PADDING in the short interval and also suffices when p≥.184 outside it.

## Divergence budget and reuse

The available divergence coefficient before sharing is at least 100/103 outside the short interval and 100/103−.372 within it by EXTERIOR_BIAS. Subtract .003 in both cases. For a coefficient a≤1, (a−.003)·1.003≤a, so the expected charge comparison suffices. Multiplying each cutoff by 2.8 and by this reduced coefficient covers the corresponding payment. The tight last comparison gives more than .025026. Earlier qualifications also retain enough divergence. In the short interval their required squared charges for .025 are checked against the minima of EXTERIOR_BIAS and LIVE_PADDING. The older six-hit geometric-mean estimates give at least 6(.5844−.50954)² for the empty start, with their other starts also exceeding .015. Outside the short interval the same comparison uses the former .008 and .018 thresholds.

The recursive reduction in CLOSING_PAIRS charges sources whose final pair crosses from the removed pair to the chosen independent triple. No two reductions charge the same selected source. A helper cannot be a selected edge of any charged K₂,₃ because its final nonempty residual consists entirely of private labels, each occurring in only one positive. A helper cannot serve two different extra positions since every position except its own extra is private. Nor can one extra serve two charged selected queries. The second occurrence would have to be a helper of the first, which is impossible for a selected edge. This proves both distinctness of charged hits and the width bound for sharing a miss. The earlier overlap argument still applies because no outside positive meets S through the last selected hit.

## Transfer and initialization

As in LIVE_PADDING, a pre-epoch selected positive must already be a direct incoming edge. Any incoming fork touching S is entirely selected. In the projection each ordinary helper involving a still active extra retains its private positions. A helper omitted because a permanent witness or hidden group already pays for it imposes no additional requirement in the ordinary law. Removing such helpers leaves an allowed list. Private positions cannot introduce new ordinary positives, and all relevant misses on accessible positions are ordinary. A miss involving several extras can be represented as successive local clearing moves as above.

There is one extra initialization case. A retained incoming fork touching an extra that will be used later must consist of two helper pairs centered there. A private endpoint cannot support another edge. Both private endpoints remain untested by misses through the selected hit. Therefore the extra's defective probability before its selected test is at least 1/(1+qp), since further helpers multiply the good weight by factors at most one. The selected hit alone then has h>z+.123. The script checks this comparison. No charge is assigned to pre-epoch tests. With no such incoming fork the finite search applies directly.

The averaging, reserves and exact-total tail selection are unchanged. The use of expected charges is within the probability epoch only. It gives no assertion about the distribution of actual defectives. This result leaves shared helper positions, tests on several extras together before they clear, other interference on S, and the large-pool and four-path alternatives open.
