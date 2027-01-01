# Projecting a product with a budget of negative answers

Unreviewed AI-assisted research draft. The HHW asymptotic question
remains open. Compare [Ternary runs](TERNARY_RUNS.md) on deepest
paths and [Four products](FOUR_PRODUCTS.md) on the direct-sum
question. Here the budget is on an exterior tree constructed by
simulation. The original tree can mix the two factors freely.

## An application first

Let n=6m+3, d=2m+1, m>=1. Suppose that along its all-positive
branch a strategy starts with 3m tests that can be grouped in
threes and assigned to m disjoint six-item sets. Within each set
the three tests take at least 4, 3, 3 items respectively, in any
order. Other padding is unrestricted. Then the worst-case depth
is at least n, already on that branch. No assumption on the
continuation is needed.

In a six-set there are 15 possible defective pairs. The three
tests exclude at most 1+3+3 of them if all three must hit inside
that set. Thus at least eight choices survive. Take exactly two
defectives per set and one on the remaining three items. This
proves feasibility of each positive prefix, even if the groups
are interleaved or the tests were chosen adaptively. At the cut
we have an independent product with at least 8^m words on the
six-sets. Counting this restriction gives 3m+2 further
tests. Allowing one group to take a third defective improves that
by at least one, as shown below.

There is also a direct-sum result for the restriction with two
exterior goods. This applies even when raw counting on the
restricted product is weak.

Specifically, take n=6m+v and d=2m+v-2 with v>=3. The same
argument leaves two goods among the v exterior labels. The
continuation needs at least 3m+v-1 tests, again giving n-1.
For v>3 this addresses a denser instance.

## The full branch and a longer exterior

Use the same opening at n=6m+3l, d=2m+l, with l>=1.
There are at least 18 valid triples per six-set since at most
two triples can miss one of the three specified subpools.
All larger subsets hit all three. Thus the number of words
on the branch is at least

    [x^l] (8+18x+15x^2+6x^3+x^4)^m (1+x)^(3l)
        >= 8^m binom(3l+2m,l).

Here x counts defects beyond two per group and all exterior
defects. The inequality follows coefficientwise by retaining
8(1+x)^2 per group. Even if arbitrary cross-padding allows
other words, each counted word suffices for the prescribed hits.
For l=1 and m>=1 this gives more than 4 times 8^m words, hence
at least 3m+3 further tests and total depth at least n.

More generally the branch forces depth at least

    6m + ceil(log2 binom(3l+2m,l)).

For all sufficiently large l, already m>=l/4 forces depth
at least n. Indeed by monotonicity use floor(7l/2) in the upper
argument of the binomial. Stirling gives a log per l tending
to (7 log2 7 - 5 log2 5)/2 - 1 > 3 since 7^7 > 2^8 5^5.
At m=l/4 the six-sets occupy one third of the population.
This result concerns a specified all-hit prefix. It places no
restriction on the tests after that prefix.

## Exterior depth under a miss budget

For any nonempty family F of possible defective sets let L_z(F)
be the minimum, over correct reduced adaptive OR trees, of the
greatest depth of a leaf having at most z misses. Here a miss
is an all-good test. Reduced means every test splits the remaining
family nontrivially, and identification ends the path. This
restriction matters because inserting forced misses could invalidate
a budget. Every feasible prefix in a reduced tree extends by hits
alone to a leaf.

For the complete layer F of d>=1 defectives and g>=1 goods,

    L_z(F) = d+z,    0 <= z <= min(d,g-1).

Individual testing until one count runs out gives the upper bound.
For the converse keep active labels with k defects remaining, and
a matching of b positive pairs. All other active labels are free.
Use t for elapsed tests, j for misses, and s for the number of
times we resolve a pair on a hit. Start at k=d, b=t=j=s=0. While
j<z and k>b, ignore previously fixed goods. A test containing a
fixed defective can simply hit. Otherwise use these rules.

* A singleton misses. If in a pair it also fixes the mate defective
  and removes the pair.
* Any larger test touching a pair hits. Fix a queried endpoint
  defective, release its mate and increment s.
* Otherwise on a larger test require a positive pair on any two
  tested items and answer hit.

The only goods fixed were tested on singleton misses. A query on
these alone would be forced. There remain g-j goods, at least two
before a possible miss. Each rule preserves k>=b and the family
allows every assignment of the remaining count meeting the pairs.
Indeed a minimum word uses one endpoint per pair and all higher
weights are possible. When k>b there are multiple completions by
varying the extra defects outside that minimum. Throughout,

    t+k-b >= d+j+s,       k >= d-j-s.

For j=z fix one defective per pending pair. On the remaining free
labels there are k-b defectives and at least one good. We can
force k-b further hits, using at most one more fixed defective per
test and retaining all completions on the other free labels. Before
each such test there are at least two completions. A test entirely
on fixed goods would be forced in the actual tree.

If k=b first, the b pairs each have exactly one defective, with
2^b possible orientations. Counting forces a continuation of depth
at least b. We need only max(0,d+z-t) more tests. This is at most
both z-j and b since z<=d and b=k>=d-j-s. Follow that many steps
of a long continuation, then follow hits in the original reduced
tree. The last extension may leave the restricted family, but the
prefix was feasible and it adds no misses. This proves the formula.

## Product projection

For integers s,z>=0 put

    C(s,z) = sum_{i=0}^s binom(s+z,i),       C(-1,z)=0.

For an independent family B on other labels, let r=|B| and
q=min{s>=0 : C(s,z)>=r}. Then every tree of height H identifying
F times B satisfies

    H >= L_z(F)+q.

In fact when r>=2 the exterior tree in the proof has height at
most H-1 overall and at most H-q on paths with at most z misses.
No assumption on the internal structure of B is required.

Simulate the product tree while maintaining a nonempty surviving
set of block words compatible with every remaining exterior word.
Eliminating a product query without asking an exterior test will
be called skipping it. Keep a target of a further i skips on paths
with at most w further exterior misses, starting at i=q,w=z.
While i>0 keep more than C(i-1,w) block words.

If the exterior part has a forced answer, skip the test. For a
forced hit all block words stay. For a forced miss take the larger
of the two block parts. Decrease i by one. There are enough words
since C(s,w)>=2C(s-1,w) for s>=1 by Pascal's rule and monotonicity
in w. For i=1 just retain a nonempty part.

Otherwise count how many block words hit on the block part alone.
If this exceeds C(i-2,w), skip the test with a positive answer,
retaining those words and decreasing i by one. Else ask the
exterior part. On a hit keep every word. On a miss retain only
the missing block words. If w>=1, decrement w. The invariant follows
from

    C(i-1,w) = C(i-2,w) + C(i-1,w-1).

For w=0 this miss ends the obligation but leaves at least one word
since C(s,0)=2^s. If no query was skipped yet and the original
target was positive, at least two words remain on this first
over-budget miss. Indeed for i=1 no block word hit, and for i>=2
more than 2^(i-1)-2^(i-2) words remain. In this case still obtain
one skip by waiting for the first test that can hit a block word
and fixing such a word to force the hit. A distinguishing tree
cannot end before such a test. Forced exterior answers can also
be skipped as above.

After obligations are met fix any surviving block word and continue
by the ordinary simulation, skipping forced answers. If the exterior
is identified early, finish the simulation for accounting purposes
with forced exterior answers. A product leaf cannot occur with two
surviving block words. Hence every required skip is realized. All
actual exterior questions split the current family, proving the claim.

In particular C(s,1)=2^(s+1)-1. Thus a block with 2^k choices
costs at least k additional tests against L_1. For two exterior
goods and v>=3, L_1=v-1, completing the application. When B itself
can be searched in k tests the product depth is exactly k+v-1.
This is a special direct sum, not a general additivity assertion.

## Why the opening matters

In [Three hits](THREE_HITS.md) consider fresh ordered labels
a,b,c,d,e,f in each six-set. Test

    abcd, aef, bcf.

Start with the exterior of three items and m six-sets, initially
at reserve zero. Order labels by set, exterior last. Follow the
policy, applying its moves also to a tree of arbitrary height.
The first hit creates abc and fixes d good. The second links a
to e. The third query touches private b,c and free f. The policy
charges this hit, fixing a,b defective and c,e good with f as
the donor good. This restores reserve zero on the untouched
sets. Before the last charge there are still five active goods.
Thus a linear number of charges really is possible along a
feasible prefix. One can always finish by individual testing,
including on deviations.

Yet the prefix cannot start a saving tree. The eight surviving
pairs in each set are ab,ac,af,be,bf,ce,cf,df. They can be
identified in three tests by probing f first. On a hit search
abcd for the other defective. On a miss resolve a versus e and
b versus c. This describes the restricted product only. On the
full branch with v=3 all groups have at least two defects, but
one group could have three if the exterior has none.

To go further one would need to control paths where later probes
reuse earlier labels before enough disjoint positive subsets can
be selected, or where the exterior is much larger than the covered part.
The bounds do not generally recover the full individual-testing
cost there.

Run python -B -m unittest test_miss_budget. These finite checks
do not verify the general projection or settle the cutoff.
