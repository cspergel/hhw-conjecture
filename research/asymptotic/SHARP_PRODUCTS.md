# A sharp threshold for ternaries and fours

Unreviewed AI-assisted research draft. See [Four products](FOUR_PRODUCTS.md)
for Palvolgyi's related question and the binary projection rule.
No claim of priority.

## Pure products

Take t>=1 independent groups of size three and q>=0 of size four,
exactly one defective per group. Allow arbitrary mixed OR tests.
Write rho=3^t 4^q / 2^H. If rho>27/32, height H is impossible.
This threshold is sharp. For t=1 through 7 and also t=10,15,
the exact height is ceil(5t/3)+2q.

At a cut with miss fraction p we need max(p,1-p)<=1/(2 rho).
Thus 11/27<p<16/27. Nontrivial factors are 1/3,2/3 or
1/4,1/2,3/4. Four factors give at most (3/4)^4. The only
possible products and the branches we take are

| Product | Action |
|---|---|
| 1/2 | Miss and strip the binary choice |
| (2/3)(3/4) | Miss and strip the binary, leaving a ternary |
| (3/4)^2 | Miss, leaving two ternaries |
| (2/3)^2 | Hit, leaving a block of five |
| (3/4)^3 | Hit, leaving a block of 37 |

The first two operations preserve density, the third multiplies
it by 9/8. They consume fours and retain at least one ternary.

After either exceptional hit the block cannot be touched
informatively. For five, density exceeds (27/32)(10/9)=15/16.
Any proper fraction i/5 times fresh factors differs from half
by at least 1/30. For 37, density exceeds (27/32)(37/32)>37/38.
The number surviving inside this block is

    abc - (a-i)(b-j)(c-k),

where a,b,c count allowed labels in each four and i,j,k indicate
whether its originally probed label survives. Each difference is
at most three. The possible numbers are 0 through 10 and
12,13,14,15,16,18,19,21,23,24,30,37. For a proper subset the
fraction times fresh factors differs from half by at least 1/74.
Both finite checks need at most two other factors since
(3/4)^3<1/2-1/30. Thus only exact halves avoiding the block
remain possible. Each consumes a four, eventually leaving an
unresolved block with no legal cut. Without an exceptional hit,
a ternary remains when the fours run out, and the only possible
continuation would be an exceptional hit.

For sharpness, three ternaries need five tests. Probe a label
from each of the first two. A miss leaves 2 by 2 by 3, solvable
in four. A hit leaves a five-edge double star times three.
Each noncentral edge has a private leaf. Test one such leaf
together with one third-group label. A miss leaves four edges
times two, solvable in three by leaf subsets and a binary test.
On a hit probe the other three leaves. Their hit leaves three
edges with third label fixed. Their miss leaves the central
edge with third label fixed or the selected edge with any
third label. Probe the two other third labels for an even
split, then distinguish each pair. Appending fours preserves
density. Grouping ternaries in threes and testing leftovers
separately gives the upper bounds quoted above. At one fewer
test all the listed cases have density above 27/32.

## With a fixed-count exterior

Adjoin d defectives on n=3d+c exterior labels for fixed integer c,
and include binom(n,d) in the numerator of rho. Now t>=0.
For fixed K>=0 and q<=K sqrt(n), height H is impossible for
all sufficiently large n along any sequence satisfying

    liminf rho exp(-K^2/4) > 27/32.

For example K=1/2 and rho>=.90 suffice. Treat one fresh exterior
probe as a ternary factor with limiting miss probability 2/3.
Take the same branches, removing any exterior label proved good.
A mixed miss on an exterior and a four leaves a ternary and no
binary to strip. The two-factor hit on factors of limiting size
2/3 has five equal limiting units, since a fresh exterior bit
has limiting weights 1 and 2 for defective and good. Any further
local restriction retains an integer number of these units.
The block need not be independent at finite n.

Precisely, after j<=q exterior removals, before imposing any
exceptional hit, the exterior is uniform of weight d on n-j.
Any fixed b distinct remaining bits with a prescribed pattern
of weight l have probability

    (d)_l (n-j-d)_(b-l) / (n-j)_b,

using falling factorials. This converges uniformly in j to
(1/3)^l (2/3)^(b-l). Conditional probabilities after the hit
converge by taking ratios with limiting denominator 5/9 or 37/64.
Any query with four or more fresh factors is bounded by its
restriction to four. Hence only bounded marginals are needed.
Every feasible local pattern has positive limiting mass.

Restrictions on distinct labels commute. Density is the initial
rho times the product in [Product gaps](PRODUCT_GAP.md) for j
exterior removals, times 9/8 per two-four miss, times one optional
multiplier of twice the exceptional event probability evaluated
**after** the j removals. Binary projections still apply to
independent binary groups. The product is at least
exp(-K^2/4-o(1)). Thus all exclusion margins stay strict uniformly,
including after an exceptional hit. Every ordinary operation
consumes a four. With no fours left a two-factor hit may still
be taken once, after which no cut is possible. Many exterior
words remain. This avoids iterating a per-step approximation.

## Arbitrary numbers of fours with less slack

Let lambda=(n-d)/n lie in (1/2,1/sqrt(2)), excluding 2/3. Put

    delta=min(lambda-1/2, 1/2-lambda^2, |3 lambda/4-1/2|,
              1/18, 1/2-2 lambda/3).

For t,q>=0, rho>1/(1+2 delta) excludes H. Two exterior labels
leave at most lambda^2. One alone gives lambda, one with a
factor 3/4 gives 3 lambda/4, and all other nontrivial mixes
leave at most 2 lambda/3. With no exterior probe the nearest
nonhalf product is at distance 1/18. The only remaining cuts
are the two exact halves in the table, which consume fours
without changing density or exterior.

At n=3d the same conclusion holds using delta at (d,n-1)
when that ratio is in range. The extra exact half mixes one
exterior label and one four label. Taking its miss preserves
density and moves to (d,n-1). For t=0 this excludes the
information bound for (d,n)=(69,207), (142,425), (146,437),
(150,449), (421,1264) and (19,55), uniformly in q.
These lower bounds do not establish the individual-testing
threshold.

Run python -B -m unittest test_sharp_products.
