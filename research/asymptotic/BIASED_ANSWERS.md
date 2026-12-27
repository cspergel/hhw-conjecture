# Counting hits in the checkpoint code

Unreviewed local refinement of HALF_PRICE and AVERAGED_CONFIGURATIONS, with the same assumptions and dependence on CHAIN_PRICES. This changes only the product argument at u>5/7. No claim of priority.

## Bound

For 2d<n≤3d the proposed bound under J=o(n²) is

    T ≥ n − .000032(n−d) − o(n).

Here J is the maximum, over input paths, of the sum of the disjoint configuration counts in AVERAGED_CONFIGURATIONS. In particular W=o(n) suffices. At n=3d the leading coefficient is at least .99997866. This is not a bound for an unrestricted optimal tree unless the additional hypothesis is proved. It does not rule out a fixed additive saving.

## Two different probability spaces

Put z=.50954, s=1−z, R=z/s, τ=−log₂ s>1. In the projected binary tree of ordinary queries give the hit edge weight z and the miss edge weight s. A leaf with t ordinary answers and i hits has reference weight s^t R^i. Their sum is at most one. This is a distribution on answer strings for accounting purposes. No assertion about the true probability of a positive answer in a given state is required.

Separately, on the labels use independent defective probability p conditioned on the c input forks. For b=1−u in [0,2/7], a=3−2b, Fⱼ=p+(1−p)p^j, choose the unique p with

    F₂ = R² s^(a−b/2).

There is a transcript of length at most the ordinary depth cap, satisfying the usual negative cutoff, whose actual product mass is at least half its reference weight. Indeed p>1/9 so the tail bound of HALF_PRICE still applies. Were all safe transcripts below half their respective reference weights, their total mass would be below one half. No rescaling is needed for adaptive stopping times.

## Distinct hits

Use exactly the checkpoint rule of HALF_PRICE in the upper range. Let f count the forced singletons, P the matching edges, c′ the retained forks, B the newly fixed larger stars and r the exceptional fixed witnesses. Then

    i + 2c ≥ f + P + 2c′ + 3B.

Each distinct residual singleton requires its own source positive. Each surviving edge also needs its own source positive, different from those singleton sources. Removing negative labels from a test only gives one residual set. Removing pools hit by the exceptional set does not shorten any surviving edge. All sources were ordinary hits or one of the two original edges of each incoming fork. Extra positive answers, including duplicate sources, do not hurt.

The necessary disjoint product events give the following upper bound on the actual transcript mass, with G denoting new negatives:

    p^f (1−p)^G (2p−p²)^P F₂^(c′−c) ∏_{large stars} Fⱼ.

The denominator already accounts for the old forks even if many edges persist. By the estimates below this is at most

    R^(f+P+2c′−2c+3B) s^[af+(b−.000032)G+(a−1)P+(a−b/2)(c′−c)+aB].

Since R>1 we can increase its exponent to i. Compare with the lower bound s^t R^i/2 and cancel R^i. Writing D=f+r+P+c′−c+B gives

    t+P ≥ aD+bG−(b/2)(c′−c)−3r−1−.000032 G.

The conversion of a factor two costs 1/τ≤1. Thus all subsequent steps of HALF_PRICE and AVERAGED_CONFIGURATIONS go through with .000032 replacing .00148, including their finite error terms. In particular an additional εn saving forces linearly many individually ambiguous disjoint configurations at linearly many histories of one path.

## Numerical inequalities for the whole interval

The required estimates are

    p ≤ X = R s^a,     2p−p² ≤ R s^(a−1),
    F₃ ≤ R³ s^a,       1−p ≤ s^(b−.000032).

Endpoint integer comparisons in test_biased_answers.py give 1/9<p<.18415 and at b=2/7 give p>.1841491, X>.18415 and F₃(.18415)<R³ s^(17/7). In particular the matching estimate follows from 2s<1.

To check the singleton estimate compare 1+X−X² with R s^(−b/2). The ratio of the latter to the former increases with b, because 2X(1−2X)/(1+X−X²)<1/2 throughout (X<.185). The final endpoint suffices by the defining equation for p. For F₃ the derivative of ln(F₃/s^a) in b is

    (−ln s) [2.5 F₃′ F₂/(F₃ F₂′) − 2] > 0

by the bounds F₂/p≥1+8/81, F₃/p≤1+.185², F₃′≥1 and F₂′≤1+2(.185)−3(.185)². Larger stars are less probable.

Finally the derivative of ln(1−p)−b ln s is

    (−ln s)[1−2.5 F₂/((1−p)F₂′)] > 0

since p<.185 and F₂′≥1. The remaining endpoint comparison is strict. A rational check uses −ln s>.71 and s^(−.000032)>1+.71·.000032.

## What is left

This calculation charges a loss only on goods removed in upper probability blocks. It still discards any extra information from the actual split probabilities at internal nodes. It also pays for exceptional configurations throughout. A coefficient close to one is not evidence that those two losses vanish.
