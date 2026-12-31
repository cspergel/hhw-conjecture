# A linear disjoint-triple alternative by counting split incidences

Unreviewed AI-assisted research draft. This applies directly to
long histories, even when the positive rows do not form a forest.
It does not settle the cutoff.

## 1. Statement

Use [Weighted minimum](WEIGHTED_MIN.md) with three initial
positive triples, k+3 defectives, g goods, height h+3 and

    h <= 2.399 k + .3005 g + O(1),    2 <= g/k <= 4.

We need only these hypotheses and sufficiently large k. Write

    c(R) = 1.42 - .33 R.

Follow hits for t=floor(c(g/k) k) queries, pruning forced tests.
Then either

* more than .0009 k queries have size one or two, or
* more than half the t queries can be selected as pairwise
  disjoint triples.

Indeed t is between .10 k-1 and .76 k. The hit path exists:
choose one witness per positive row, then fill to k+3 arbitrarily.
There is room for more than one completion at every stage.

More generally take a feasible history with t hits and w misses
removing z distinct goods. Delete these goods from all positive
rows. Set R=(g-z)/k. If 2<=R<=4, t=c(R)k+O(1) and
w>=.3005 z, the same alternative holds for the **residual**
hit rows. We ignore the three initial rows in the alternative,
but include them in the proof. Rows counted separately may be
copies. In particular the price condition holds when every
miss removes at most three new goods.

## 2. Splitting while keeping the weight fixed

The related idea of conjunctive dissociation is studied under
product probabilities by [Gatterbauer and Suciu](https://homes.cs.washington.edu/~suciu/file40_main.pdf#page=10).
Here we prove the needed comparison on each exact weight.

If two groups of rows share label x, replace x throughout one
group by a previously unused label y. Assume all occurrences
of x were partitioned between these groups. This cannot
increase the number of legal words of any fixed weight.
Fix all other bits and the total on x,y. Only total one
needs checking. Each group either needs its bit to be one
or is already satisfied. If neither needs it, both placements
work either way. If one needs it, exactly one works either
way. If both need it, the original has one placement and
the split system has none. This argument can be repeated,
even for rows sharing several labels.

## 3. Reducing to three block types

Suppose both alternatives fail. Choose a maximal matching in
the intersection graph on **triple rows among the t hits only**. Its unmatched
vertices are disjoint triples. Thus matched rows and rows
of size at least four together account for at least

    t/2 - .0009 k >= .49 c(R) k + .0001 k - O(1)

hit rows. Retain .49 c(R) k of these, up to bounded rounding,
taking matched pairs whole. Shorten retained large rows to
four. Reserve .0009 k rows outside this selection as singletons,
including every short hit row. Separately shorten the three
initial rows to three extra singletons. Shorten every
remaining row to a triple. All changes only restrict inputs.

Split incidences until the retained matched pairs share
exactly one center each and all blocks are otherwise disjoint.
For example, partition the occurrences of each old label into
the desired center pairs and individual occurrences. Each block
then has one of these counting polynomials, with powers marking
the number of defectives:

    paired triples     z + 8z^2 + 10z^3 + 5z^4 + z^5
    four               4z + 6z^2 + 4z^3 + z^4
    triple             3z + 3z^2 + z^3
    singleton          z.

The first polynomial is z(1+z)^4 + ((1+z)^2-1)^2.
There is space: even charging four labels per retained row
uses at most 3.49(.76)k+O(1)<3k labels overall.

## 4. Certified exponential gap

Use rates per k. Write p,a,b for counts of paired blocks,
fours and singles of size three, respectively. Ignoring O(1)
rounding errors in counts,

    2p+a=.49c,    b=.51c-.0009,    u=1+R-5p-4a-3b-.0009,

where u counts free labels per k. For a block with coefficients
m_i and weight proportions q_i its contribution per block is

    sum_i q_i log2(m_i/q_i).

This follows by a multinomial choice of block weights and
independent choices inside the blocks. Free labels use binary
entropy at the proportion filling the remaining defective
count. Singletons are fixed defective. Use these proportions
in order of increasing positive weight, in thousandths:

| R | retained type | retained proportions | other triples |
|---|---|---|---|
| 2 | paired | 285,537,158,19,1 | 800,185,15 |
| 4 | paired | 285,537,158,19,1 | 800,185,15 |
| 2 | four | 740,228,30,2 | 820,170,10 |
| 4 | four | 710,250,38,2 | 800,185,15 |

At each corner subtract 2.399+.3005R-c from the total
exponent per k. The resulting margins exceed .0023, .0094,
.0325 and .0139 respectively. Free defective and good counts
are strictly positive. The test lower-bounds each log2(x)
by floor(16384 log2(x))/16384 using integer powers only.

For intermediate R first interpolate the **counts per k at
each weight**, including free zeros and ones, between endpoints
of the same type. Then combine the two types in the proportions
2p/(.49c) and a/(.49c). The constraints are linear in these
counts. Entropy times total mass is concave in counts, by
concavity of entropy with mixture weights proportional to
mass. The coefficient terms are linear. Thus the margin still
exceeds .002. Round counts within each type to integers and
use free labels to absorb the bounded discrepancy, including
the three extra defectives. Stirling's estimate costs O(log k)
in total because there are a bounded number of classes.

But the original remaining height is at most

    h+3-t-w <= (2.399+.3005 R-c)k + O(1).

Even the restricted split family requires more leaves. This
contradiction proves the alternative. It does not exclude a
path made mostly of fresh triples or many small rows.

Run python -B -m unittest test_path_cost.
