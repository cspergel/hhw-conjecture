# Only crossings between disjoint triples incur early debt

Unreviewed AI-assisted research draft. We narrow the first
outcome of [Short clocks](SHORT_CLOCKS.md) while allowing
overlapping triples. This trades away some of the late matching
bound in [Counting both partners](SLOT_MASS.md). The paths
can differ. Neither alternative below gives a contradiction.

## 1. Result

Suppose an ordinary tree for d defectives and 2d goods has
height at most 3d-S with S>=delta d for fixed delta>0 and d
large. There is a path with one of the following properties.

* **Early crossings.** At least 2.5S recorded hits each test
  a pair in a restricted tree. Each pair joins private
  positions of two disjoint retained positive triples. At
  least half the recorded pairs can be chosen disjoint in
  their two tested labels, even on lifting to the original
  tree. The six-label sets need not be disjoint over time.
* **Late mixing.** After m<2.5S recorded crossings, a cut has
  t retained triples of which b>.52t are isolated, with
  t>=.10K-O(1) and K=Omega(delta d) remaining defectives.
  Write W=S-.399m. On a continuation the matching J of
  [Distinct mixed hits](CONTACT_MATCH.md) on these b isolated
  triples satisfies both

      J >= .382b + .127(t-b) + W/.785 - O(log d),
      J >= .367b + .170(t-b) + W/.737 - O(log d).

  In particular the second bound exceeds .272t+W/.737
  for sufficiently large d. The matching uses distinct
  positive tests meeting their assigned triple once with
  an outside label. Since the cut, every previous contact
  with the assigned triple must also hit with an outside
  label. No disjointness of outside labels is required.

The earlier disjoint path gave .401 per retained triple at
a different cut, but could incur debt on wide tests and on
pairs touching just one triple. Here a query on a private
member and one free label costs no debt. Compare the different
weighted setting of [Pair reduction](PAIR_REDUCTION.md).

## 2. Path rules

Use K defectives, G goods and t retained positive triples.
Each label occurs in at most two retained triples, with
multiplicity by row. Call incidences of degree one private
and labels of degree zero free. Begin with K=d,G=2d,t=m=0.
Remove fixed goods and skip tests hitting fixed defectives
or empty after simplification. Stop as soon as

    m>=2.5S,   G>=4K,   or   t>=1.34K-.31G.

Apply the first possible rule.

1. If a queried label occurs twice, fix it defective on a
   hit, erasing both rows.
2. At width at least three take a hit and retain any three
   queried labels as a new positive triple. This respects
   the degree bound by rule 1.
3. Entirely free singleton and pair tests use the separate
   cycles of Short clocks. For singletons repeat miss, miss,
   hit. For pairs repeat miss, hit and contract on the hit.
4. A pair in one row can hit. Require the queried pair
   positive, erase the row and project that pair. Both
   members are private so the projection is isolated.
5. If only one row is touched, take a miss. The query takes
   one private member and possibly one free label. Erase
   the row. If it was isolated project the remaining positive
   pair. Otherwise fix a shared member of that pair defective
   and erase its other row as well.
6. The query takes one private member from each of two rows.
   If the rows intersect, take a miss and fix a shared member
   defective, erasing both rows. Otherwise record a crossing,
   increase m by one and fix one of the queried members
   defective on a hit, erasing only its own row.

No triple is shortened in place. A projected pair costs one
additional test and one defective, releasing a free slot.
As in Short clocks, a restricted test can have extra labels on
lifting. The selected triple in a wide opening is a subset
of that actual hit. Surviving row labels stay unchanged after
their introduction. The labels removed from a later crossing
test are outside the two current triples. In particular a
crossing need not be literally a width-two test in the
unrestricted strategy.

For disjointness, on a recorded crossing with neither endpoint
marked, select the pair, fix one endpoint defective and mark
the other. If a mark is present, fix a marked endpoint and
do not select the pair. Delete marks on removed labels.
On contraction mark the slot if either constituent was marked.
This never increases the number of marks. Each unselected
crossing consumes at least one, so at least half are selected.
A slot can represent only a constituent on lifting, and
different active labels have disjoint sets of possible original
names. Thus an unmarked endpoint cannot reuse a selected name.
The matching at a late cut lifts by the same inserted-hit
argument as in Short clocks.

## 3. Accounting

The remaining height is at most

    2.399K + .3005G - t - S + .399m + O(1).

For a transition removing D defectives, E goods and h rows,
spending c tests including projections, this asks for

    2.399D+.3005E <= c+h+.399 change(m).

Rule 1 gives 2.399<=3. Rule 2 gives 0=1-1. Rule 3 has
exact equality over full cycles, with bounded partial costs.
Rule 4 gives 2.399<=3. Rules 5 and 6 on misses remove one
defective and at most two goods for c+h=3. A recorded hit
gives 2.399=1+1+.399. All moves outside the cycles weakly
increase G-2K, so G>=2K-4 throughout.

Before stopping, W>.0025S and G<4K imply
3.601K>=.0025S-O(1). Also t<=.72K+O(1). Thus one witness
per row, including any new row, leaves a linear surplus of
defectives, and there is room for all bounded fixings and
projections. This verifies feasibility inductively. K remains
linear just after a move by bounded overshoot. No identifying
leaf intervenes. Every move spends at least one test.

At G=4K+O(1) and t<=.10K+O(1), split overlapping triples
onto fresh labels for counting as in [Linear triples](LINEAR_TRIPLES.md).
This only decreases the number of candidates and there is
space. The upper boundary contradiction of Short clocks still
applies. Barring the early crossing outcome we therefore have
t=cK+O(1), c=1.34-.31R and R=G/K clamped to [2,4].

## 4. Counting at the cut

For nonisolated triples take the star decomposition of
[Isolated stars](ISOLATED_STARS.md) and split every incidence
except the chosen star contacts. The common-center case is
absent by degree two. This is a counting operation only.
There is room even for 3t labels. Write B=b/t.

First count ordinary candidates. At both B=0 and .52, and
R=2 and 4, putting all nonisolated rows into any one star
type gives a positive exponential margin over
2.399K+.3005G-t. Thus B>.52 by interpolation. The trial
odds in thousandths at R=2 are shown below, in order of
stars with one, two or three leaves. At R=4 use 234.

| ordinary B | one | two | three |
|---|---|---|---|
| 0 | 290 | 290 | 284 |
| .52 | 251 | 249 | 245 |

Next apply the finite score inequality of Counting both
partners to the b isolated triples only. All other rows
are exterior constraints. In the root mass Z use just
r nearest pb. With gamma strictly below 2H(p/2)-H(p),
the slot contribution is at least bH(p)-O(log K).
At fixed r the exterior weight is fixed too, so the splitting
comparison applies before multiplying by this slot mass.

In rates per K, the free population is 1+R-3Bc minus the
star labels. Fill its ones to bring total exterior weight
to 1-(1+p)Bc. For each star with coefficients m_j use
proportions proportional to m_j z^j, z the trial odds.
Compute the lower margin per retained row

    (2b + log2 Z + t - 2.399K - .3005G)/t

at exponential order. These are the certified strict lower
bounds, with z in thousandths at B=.52, R=2. At R=4 use
234. At B=1 there are no stars.

| p | gamma | one | two | three | lower bound |
|---|---|---|---|---|---|
| .20 | .215 | 262 | 264 | 256 | .785(.382B+.127(1-B)) |
| .24 | .263 | 248 | 246 | 236 | .737(.367B+.170(1-B)) |

Check both B=.52 and B=1 at each endpoint R. In both
calculations interpolate counts per K by B, then by star
row shares, then by R at fixed proportions. The target
after multiplication by t/K interpolates in each step.
The free counts stay interior and the multinomial exponent
is concave in the counts. Integer changes cost O(log K).
Comparing to the height bound gives the stated inequalities.
Although the score arguments can find different paths, the
continuation maximizing J satisfies both, since the same
height upper bound was used.

Run python -B -m unittest test_cross_clocks. The tests check
the numerical interpolation corners and the cost cases on
small row families. The infinite path argument remains a
hand proof. An open issue is whether either concentration of
crossings or late mixing can persist in a saving tree.
