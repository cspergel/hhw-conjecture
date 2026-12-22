# A necessary fallback floor even with all available unpaid contacts

**Unreviewed research draft.** A corollary of [OVERLAP §3](OVERLAP.md) and [WINDOWS §§3–4](WINDOWS.md), with the same unverified rolling and entropy hypotheses. This concerns the terminal branch on which neither correction nor the permanent switch occurred (I=1). It imposes no such floor on I=0.

Write R for the raw fallback count and L for the smaller column total including the non-wing prices in [RECOVERY §3](RECOVERY.md). For sufficiently large H, a hypothetical counterexample reaching this terminal branch requires **both**

$$L > .01249H,\qquad R > .09147H.$$

Here H is the startup scale, floor(d/80). The second number is a fraction of H, not of all tests. The early stop at 3.2H already exceeds both thresholds by WINDOWS §3, separately from this argument.

## Eliminate the unpaid statistic

Each otherwise unpaid sparse contact counted by B consumes a distinct fresh M block. Thus B ≤ M, even in expectation conditional on the rolling state. Prepaid discharges do not increase B. On this no-crossing branch, M ≤ H+2w by the lineage count. The positive terms D_+ from OVERLAP include .03w. Hence for g=.00403,

$$g(B-4C)_+ ≤ gB ≤ gH+(2g/.03)D_+.$$

There is no assertion that every M can really be left unpaid. We give the putative counterexample that entire allowance. Dropping all other positive terms from the terminal inequality, before paying the no-crossing cost, gives

$$L ≥ (1-2g/.03)D_+ + (.00029-.037-g)H-o(H).$$

The multiplier of D_+ is positive. Keep R variable in the joint stock inequality of OVERLAP:

$$1690D_+ ≥ (240-25.278)H-28.6585R-o(H).$$

Substituting yields L ≥ aH−bR−o(H), where a ≈ .05217914556 and b ≈ .01240172564. First use R ≤ 3.2H+O(1) to get the L floor. Then use L ≤ .558R, since even the first RECOVERY column alone is bounded by that price per fallback. This gives R/H ≥ a/(.558+b)−o(1), with limiting lower bound about .09147788. [Exact checks](test_floor.py) verify the strict roundings.

Consequently a small-loss terminal case such as L ≤ .0000558H must have corrected or switched. The inherited assumptions are essential. The result neither bounds high losses from above nor establishes the full conjecture.
