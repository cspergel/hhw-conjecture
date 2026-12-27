# Carrying an unresolved two-leaf star across a change of policy

Local, unreviewed research draft. Uses the unrestricted middle policy of ADAPTIVE_BLOCKS §3 and the terminal charging argument of STAR_CENTERS. This is a weighted inequality for decision trees. The exact-count application below has explicit reserve requirements.

## A credit available on first use

A fork on x,y,z consists of the positive requirements xy and xz. The center x is common to both. Assume c disjoint forks and otherwise unrestricted bits. For .5≤u≤.70 put

    a=1+2u,   b=1−u,   ρ=.5−b,   h=min(ρ, 1−2b).

Thus h=ρ. There is an adversary under which any complete identification tree has an outcome with

    t ≥ aD+bG − (a−ρ)c,                                      (1)

where D,G count all defective and good bits in that outcome. At u=.70 the price per initial fork is 2.2. Merely declaring its center defective for free would cost 2.4. A test with many other labels is allowed.

There is also a partial-tree form. At an arbitrary stopping time write A,C for the auxiliary fixed defectives and goods, J for auxiliary pending pairs, e for active clauses and w for degree-one positions in active pairs. Let z count still marked initial forks, included in e and w. Then

    t+J ≥ a(A+J)+bC+e+ρw−ρz − (a−ρ)c.                        (2)

Here a mark means that the two initial clauses are still isolated from every other auxiliary restriction. A test that merely mentions a label without using it in the adversary's restrictions does not remove the mark.

## Proof

Install the initial forks as active pairs. Each has two clauses and two outside ends. Deduct ρ from its normal price 2+2ρ=a while marked. The right side of (2) starts at zero. Use the middle policy of ADAPTIVE_BLOCKS including the b=.30 endpoint as in STAR_CENTERS. At b=.5 the same non-strict local inequalities apply. All unmarked moves need only preserve the old score.

On a test containing a marked center, fix it defective and release both leaves. Gain before removing the mark is 3−a=2b≥ρ. If several centers occur choose one. As always a forced answer or pending redemption can instead be used without involving the fork. An unmarked degree-two hit can likewise ignore all marked leaves. The preliminary strengthening at four exposures never changes an isolated marked fork.

After these priorities, apply the following rules when using marked leaves.

* A positive triple or a positive pair of degree-one labels removes the outside charge ρ from each used marked leaf. None of the new positions in such a pair is outside. This pays for every mark removed, including when two leaves from one fork occur. The unit test pays the new clause.
* A marked leaf with one free label is the exceptional case. **Miss both** instead of extending the path. Fix the center defective and release the other leaf. Before removing the mark the gain is 1+2+2ρ−a−2b=1−2b=2ρ. The ordinary positive extension would have gained zero, insufficient for ρ>0.
* A marked singleton leaf misses, fixing the center defective and releasing the other leaf. Gain before removing the mark is 1−b≥ρ.

All operations on an isolated fork preserve the original positives. No rule removes two marks while paying for one. New active structures are unmarked and obey the original degree bound. This proves (2). At an identification leaf no unfixed bits remain, since all ones and a single flip on any unfixed bit satisfy the auxiliary constraints. Thus (1) follows.

## Terminal extraction with carry

Take the original fork requirements together with the new ordinary positive tests. Remove the ordinary negatives, take the forced singleton labels F, discard the sets they hit, and retain only inclusion-minimal residual sets. Suppose the remaining family consists of disjoint stars and single edges, on disjoint vertices. Let s count its nontrivial stars and P its single edges. Write f=|F|, G for the distinct ordinary negatives. Then

    t+P ≥ a(f+s+P−c)+bG+ρ(c−z).                              (3)

Here z counts only the still marked forks that are separate two-edge components of the literal residual family. This is a narrower count than in (2).

Append fictitious singleton tests on the P single edges, one endpoint each. Continue the policy, using the full auxiliary mark count in (2). Their answers force one auxiliary defective per edge. Every nontrivial star containing an auxiliary fixed defective uses one of its own. All these charges are disjoint from each other and from F. A nontrivial star with no fixed defective must have all its edges present as auxiliary pairs. Thus it has exactly two edges by the degree bound. Reserve its two clauses and use the outside charges on degree-one leaves. For a degree-two leaf take ρ from the other clause, as in STAR_CENTERS. No clause is asked for more than 3ρ≤.6 of this supplementary charge. A marked fork retains both edges in the residual family because none of its labels can be an ordinary singleton or negative. Thus no fictitious matching query involves it. In the star forest its component either is this fork or is a larger star with the same center. In the latter case any additional leaf must be auxiliary fixed defective. Otherwise setting that leaf and the marked center to zero, with other unfixed labels one, is consistent and contradicts their required edge. Such a star has already been paid by a fixed defective. Its two marked clauses are entirely spare and pay the mark deduction, since a marked clause has no incidence outside the fork. This leaves only the z deductions in (3). Dropping the nonnegative pending surplus gives (3).

For the next block leave the z separate forks intact. Fix the centers of the other stars, use pending credits for the matching, and count each retained fork as one reserved defective and two virtual free slots. With its center defective both leaves can be assigned freely. The reservation is for counting only. The input family for another weighted fork argument retains the original two positive constraints. If no tests occur and all c persist, (3) correctly pays zero.

## Matching the product calculation

At u=.70 choose q=2^(−.30), p=1−q. Write x=2^(−2.4). Under independent bits the probability of a fork is p+qp². Put

    γ=log₂((p+qp²)/x),     .1916 < γ < .1917 < .2.

Consequently the gain .2 from (1) or a discharged mark in (3) more than covers the product loss γ on a fork. Explicitly, for a first binary block on unrestricted bits whose terminal transcripts consist of f singletons, G negatives and c disjoint forks on disjoint labels, some terminal transcript has

    t₁ ≥ 2.4(f+c)+.3G−γc.

This follows from Kraft and the mass bound p^f q^G (p+qp²)^c. If the next block identifies the remaining bits without a total, apply (1) to that subtree. The combined path pays the unrestricted weight plus (.2−γ)c, with c measured at this particular junction. There is no guarantee this selected c is positive. For a partial second block with a star-forest endpoint, the corresponding extra term from (3) is .2(c−z)−γc. In particular, omitting untouched marks would give a false local estimate.

## Several consecutive probability blocks

Suppose each ordinary block starts with c disjoint forks and no other constraints on its bits before the total. Assume each possible endpoint, after taking negatives, singletons and minimal sets, has only disjoint forks and isolated edges left. Write c′ for the new fork count and P for the matching size. This assumption concerns the combined old and new requirements. The output c′ forks are all retained. The matching uses BEYOND_PAIRS redemption. Previous hidden slots are independent free bits in the projected ordinary tree and cannot appear until released.

For .70≤u≤.76 put q=2^(u−1), p=1−q, x=2^(−1−2u) and

    γ(u)=log₂((p+qp²)/x).

Here p≥1/9 and p≤x. The latter holds at .70 and x−p has derivative (ln 2)(q−2x)>0. Also γ is decreasing. Indeed 1/x=8q² and the function

    8q²[(1−q)+q(1−q)²]

decreases for q>.8 because both q²(1−q) and q³(1−q)² do. In particular γ may become negative. No truncation to zero is used.

Condition the product distribution on all initial forks. A terminal transcript under this distribution has probability at most

    p^f q^G (2p)^P (p+qp²)^(c′−c).

This division is valid even when the new and old labels overlap. The numerator event includes the input requirements, and the denominator is their exact probability. Only replace p by x on the singleton and matching factors. Kraft yields some transcript with

    t+P ≥ a(f+P+c′−c)+bG + γ(u)(c−c′).                       (4)

This remains true with a loss of one on the right for a depth-L block restricted to G≤20L. A specified set of G negatives has conditional probability at most q^G, since fixing these bits to zero cannot increase the probability of the initial increasing event. Thus the excluded mass is at most 2^L q^(20L)<1/2 for L≥1. Only endpoints under the cap then need the stated structure. With the reserves below the selected prefixes extend to the exact total.

Start with no forks and use any nonincreasing sequence of these slopes, adaptively if desired. Put cᵢ equal to the fork count after block i. The sum of the last terms of (4) through block m is

    Σ_{i<m}(γ(u_{i+1})−γ(u_i)) cᵢ − γ(u_m)c_m ≥ −γ(.70)c_m.

At the transition to a .70 middle block apply (3). If all inherited marks are discharged, the net contribution is at least (.2−γ(.70))c_m, apart from the one-unit tail allowances. If some persist the bound loses .2z. More .70 blocks may discharge these remaining marks, provided they have the required star-forest endpoints. This sum concerns the fork terms only. The remaining test weights still vary with u, and a later increase of u reverses the sign of the intermediate correction. Neither monotonicity of slopes on general exact-count paths nor the endpoint hypotheses follow from this calculation.

## Exact-count scope

At a checkpoint with c pending forks on N actual remaining labels and k actual remaining defectives, consider a second ordinary block of length at most L. If k≥2c+L and N−k≥2L, every prefix produced by the middle policy extends to the total. There are at most two newly fixed goods per test. The ordinary negatives are among these. Outside the negatives choose one witness per initial edge and per ordinary positive test. There are at most 2c+L such requirements, and the auxiliary assignment ensures a witness is available for each. Fill the remaining total arbitrarily off the negatives. This uses no fictitious queries as actual tests.

Equation (1) alone does not apply to an exact-count identification leaf because the two auxiliary completions may have different totals. There is no global improvement to the .96 coefficient claimed here. Missing steps include controlling marks across many changes of slope and accommodating three-leaf stars. See test_fork_credit.py for finite verification of the local claims.
