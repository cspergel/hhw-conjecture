# Four-set misses, free padding and surviving lineages

Unreviewed research draft. Assume the pre-substitution stock and entropy bounds of [CYCLE_PRICE](CYCLE_PRICE.md), including the D accounting of [BRIDGE sections 4 and 6](BRIDGE.md). Work only at the terminal no-crossing stop I=1 before raw absorption, with H=floor(d/80). For sufficiently large H a counterexample here requires

$$R > .79977 H, \qquad L > .28616 H.$$

R is raw fallback count and L is aggregate loss. These are necessary conditions. The raw stop has its own R threshold and the L conclusion does not extend there.

## One count for both resources

Let a count the misses on just one four-set in the w cycle, including padded misses. Let f be the number of free goods removed by such misses. A two-set miss has no padding, so f <= a. Up to bounded cycle ends, the number of four-sets converted to triples is

$$Y=1.2w-a.$$

Hits remove another .4w four-sets. Thus the direct stock allowance for these disappearances and padding is at most 4(Y+.4w)+a. The same missed items also enter the D estimate. Put delta=4/3-1.270715. A miss increases D by delta per conversion plus 1/3 per free good removed. A hit decreases D by 2/3. The cumulative downward contribution is

$$ (4/15)w-\delta Y-f/3 \le .19153w+.06262a+O(1).$$

This applies separately to every prefix, since the cycle advances only on these moves. The right side is nondecreasing, so its terminal value bounds every prefix as needed for the free misses. In the coarse X of the stock estimate only, replace .27w by this upper bound. Keep all old entropy margins. Using .19153w alone would be false for repeated unpadded one-set misses.

## Share the available triples

The lineage bound gives v+M <= H+Y+O(1), even dropping A and the other surviving triples. Each live linked vertex or live M uses one distinct lineage from startup or a four-set conversion. Repeated examinations of one block cannot create new surviving blocks. This uses the earlier bound on unpaid contacts B <= M, which requires distinct blocks. It makes no claim about the number of examinations before discharge.

In the stock bound substitute 2M <= 2(H+Y-v)+O(1). Together the w-related terms now cost at most

$$10.5(.19153w+.06262a)+4(Y+.4w)+a+2Y
=10.811065w-4.34249a.$$

Drop the negative term. In entropy allow the full unpaid penalty .00403M using the same substitution. Drop the favorable .00403a term. Relative to CYCLE_PRICE the v stock coefficient becomes 5.271-2 and its entropy coefficient increases by .00403. This matters because .012/5.271 would otherwise be the limiting ratio.

For N=(q,J,v,b,A,E,p,w) this gives, up to o(H),

$$232.155H \le 28.6585R+s\cdot N, \quad L \ge -.04074H+t\cdot N,$$

$$s=(12.1615,4.66325,3.271,4,2.4725,17.655,12.5,10.811065),$$

$$t=(.045,.040,.01603,.088,.17,.18,.10,.025164).$$

The minimum ratio is lambda=.025164/10.811065. Consequently

$$L \ge (232.155\lambda-.04074)H-28.6585\lambda R-o(H).$$

Use R <= 3.2H+O(1) for the L result and L <= .558R for the R result.

## A limit on this comparison

Set R=.8H, L=.558R and w=19.355H with all other entries of N zero. Both final aggregate inequalities hold strictly without error terms. Thus even .8H cannot be excluded using only these inequalities and the raw and loss caps. This is a point in a relaxation. Realizing it by an admissible history would require additional checks, including the supply of repeated two-set misses and the simultaneous loss and unpaid-contact assumptions.

[Exact tests](test_joint_cycle.py) cover all 27 ordered miss patterns per full cycle, the correction counterexample, the dual comparison and the relaxed example. Run python -m unittest -v test_joint_cycle test_cycle_price. These tests do not verify the underlying entropy transfer.
