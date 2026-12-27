# Arbitrary networks of linked triples

Unreviewed research draft with AI assistance. The probability lemma
below is independent of the path construction. It gives one bit per
clause on every linked component, with no size or topology restriction.
The path construction allows components of any prescribed size K,
including K growing sublinearly. It still permits linear loss.

Use [Matched triples](MATCHED_TRIPLES.md) for notation. Each link is
a positive pair clause between two different triple occurrences. Its
two ports each belong only to that link and their own triple. There
are at most two occurrences per item throughout, including ordinary
direct intersections. The multigraph on triples thus has maximum
degree three, no loops and possibly parallel edges.

## 1. A product probability lemma

For independent bits of parameter p=(3-sqrt(5))/4, all the clauses
except isolated triples succeed together with probability at least
2^(-number of included clauses). Isolated triples are handled separately
by packets. The claim includes ordinary four-sets.

By monotonicity take p=.190983 exactly for this section. Set q=1-p,
f=1-q^2 and g=1-q^3. Partition the unlinked clauses as in Matched
triples. Cover those with unlinked neighbors by ordinary stars, and
attach each remaining nonisolated unlinked clause to one linked neighbor
as a leaf. Use the earlier star calculation and Harris association
between groups. Within a linked component keep just its links and one
direct attachment for each leaf. Shorten each leaf to a triple keeping
that attachment, and split all other identifications into independent
copies. These operations can only lower the mass by the one-bit
conditioning argument in Matched triples.

First require all links and attached leaves to succeed. These use
disjoint bits in the split model. A vertex v of link degree k with i
leaves, 1 <= k <= 3 and 0 <= i <= 3-k, now has failure probability

    w_v = (pq/f)^k q^(3-k) (f/g)^i.

Indeed each port is good with conditional probability pq/f and an
attachment is good with probability qf/g. Neighboring vertices cannot
both fail. On an independent vertex set the failures are independent,
since the conditioned blocks involved are disjoint. Write Z(S) for
the probability of no failure on S under this fixed conditioning.
Deleting vertices from S never removes the conditioning. For v in S

    Z(S) = Z(S-v) - w_v Z(S-N[v]).

Here N[v] includes v and its distinct neighbors. This follows by
subtracting failure at v, which already forces its neighbors to succeed.

### Bounds for deletion ratios

Let M_1=.707, M_2=.770 and M_3=.820. Whenever at least one original
neighbor of v is absent from S, the ratio Z(S)/Z(S-v) is at least
M_k. Induct on |S|. Remove the remaining distinct neighbors one by
one from S-v. Each has v absent, so the ratio at its removal has
the induction bound. Consequently

    Z(S)/Z(S-v) >= 1 - w_v / product_{u in S intersect N(v)} M_deg(u).

With a missing neighbor this is at least 1-w_v/.707^(k-1) >= M_k.
With no missing neighbor the bound is still positive, since
1-w_v/.707^k > 0. The empty product is one. Degrees and leaf counts
always refer to the original graph.

### Multiplying in random order

Insert vertices in a uniform random order. For v let A consist of its
earlier distinct neighbors. Charge each vertex its own triple, its
leaves and half of each incident link. Its normalized factor is at least

    F_v(A) = 2 (2g)^i (2f)^(k/2) (1 - w_v / product_{u in A} M_deg(u)).

For every order the product of these lower bounds is at most the
success probability multiplied by two to the total clause count.
This follows by telescoping Z and including the initial link and leaf
probabilities. We lower bound the expected log of the product.

Use c_1=1.04, c_2=1.01 and c_3=1. Multiply F_v by an adjustment C_v.
For k<3 use c_k^(-k). For k=3 use the product of c_deg(u) over all
distinct neighbors u. The product of the adjustments is at most one,
since a degree k vertex with k<3 supplies at most k distinct cubic
neighbors.

For every possible local configuration,

    product over local permutations of (C_v F_v(A))^2 > 1.

This is a small rational inequality. Enumerate the degree k, the
number i, and the sorted degrees of the distinct neighbors. Give
each neighbor a positive multiplicity at most its degree, totaling k.
For each permutation of v and these neighbors, use the set preceding
v as A. Square before multiplying to remove the square root.
The full loops are in test_subcubic_links.py, test_log_products.
The relative order is uniform even for a vertex in a large graph.
Thus each adjusted log has positive expectation. Summing and removing
the adjustments proves the product probability lemma. No independence
of the local orders is required.

## 2. Using the lemma on an adaptive path

For 2d < n <= 3d and a correct tree of height T <= n choose an integer
K >= 2, fixed or o(n). Subject to the same mean, packet, layer and
pair contraction results as [Pair reduction](PAIR_REDUCTION.md),
there is a feasible prefix with

    T >= n - .435 sum_{i in R} z_i - O(sqrt(n K)).

Use the prices of Matched triples, with e=.023, a=3-2B and
delta=a-2. Keep its white marks. Links are black. Use the skips,
pending redemptions and ordinary rules of Pair reduction with the
reduced white price. Replace the matching rule as follows.

* At z >= 20/21 on two private positions of different triples, require
  their link whenever the resulting link component has at most K
  vertices. This includes closing cycles and joining different networks.
  Both endpoint prices increase by one, exactly paid by the test.
* On a remaining pair touching a private triple member, after shared
  and same-clause cases, fix such a member defective. This version
  omits the optional extra miss rule of Matched triples.
* At a shared position fix it defective. On a private singleton of
  a linked triple miss and fix one of its ports defective. For an
  unlinked nonisolated triple singleton miss and fix a direct shared
  position as before. For two private positions of one clause book
  the tested pair and delete that clause.
* At z=0 use a shared hit when available and otherwise fix one tested
  member defective. Do not take a miss then.

### Clearing a touched network

Delete the clauses directly satisfied by the move. If a port was
fixed, remove its link first. Take the directly deleted triples as
roots in the remaining link graph, keeping their vertices temporarily.
Visit every vertex reachable from the roots, using a spanning forest
with one root per tree (start all roots marked). On each forest edge
fix its child port defective. This witnesses both the link and the
child triple. Book every other edge in the visited graph. All such
pairs are disjoint and their ports are now free of other constraints.
No other triple is deleted by a child port. In particular if removing
the first link disconnected its far side, that side may stay live.

Let m count the visited edges, excluding any initially satisfied
link. Let h count the newly visited nonroots. The extra changes are
D=m, P=m-h, and deletion of m links and h triples. The extra high
excess before recoloring is at most

    am - (m-h) - m - h = delta m.

The extra low excess is nonpositive since the links alone pay m.
Each new vertex has at most two nonport items, but it also uses
ports on the other forest edges. More precisely r triple roots and
h other vertices have at most 3(r+h)-2m <= 3r+m nonports, before
subtracting any initially fixed port. The table gives the base high
excess before this clearing, and an intercept b such that at most
m+b black triples become isolated.

| Move | Base | b |
|---|---:|---:|
| Direct shared hit | a-3 | 6 |
| Unlinked nonisolated triple singleton miss and shared fix | a+B-3 | 4 |
| Port hit | a-3 | 3 |
| Linked private singleton miss and port fix | a+B-3 | 2 |
| Booking two private items in one clause | a-3 | 2 |
| Private triple hit | a-2 | 2 |

For direct hits exclude the shared position from each deleted clause.
For the singleton also exclude the tested private item. For a port
hit count at most two other positions in its triple and one possible
isolation across the removed link. For a booking both tested positions
are private. These counts also allow four-sets as direct neighbors.
At low the singleton cases each delete at least one black clause,
and all rows have nonpositive base excess. At zero an arbitrary
private hit also has nonpositive low excess.

Now delta+e < .435(20/21). Thus each of the m edges pays for its
increment by charging its creation test. The base plus be is negative
except on the last row, where it is below .435 and the current test
pays with its own weight. Charge only moves with positive actual
excess, putting their m creation indices and any such current private
pair hit in R. An edge is cleared only once. All indices are pair
tests of the geometry in Pair reduction. Also |R| <= d by the D
count on consuming moves. For a sharper bound one can retain the
negative base in each move before selecting how many creations to use.

### Size and stopping

Use smoothing parameter J=sqrt(n K). For a step let s=1+m, taking
m=0 outside the clearing rule. Each step changes O(s) clauses, slots
and marks, so the slope changes by O(s). At most two components are
visited, giving max s=O(K). Each visited edge has a different creation
test across all steps, so sum s <= 2n. The total reoptimization loss
is O(sum s^2/J)=O(sqrt(n K)).

The same deletion and insertion order as in Matched triples keeps
degree at most two throughout the mean comparison. Its gap change is
O(s) by the one-clause mean bound and the exposure count. Stop when
the gap first falls below a sufficiently large constant times K.
The initial gap is linear, and the threshold dominates the maximum
single change. As before H-L sums to at most the slot count, so the
zero-weight rule protects goods. The slack ensures multiple completions
until stopping. The gap at the stop is nonnegative and O(K).

### Placing the terminal weight

Contract outstanding bookings first as in Pair reduction. Denote the
exterior size and mean by N and u, and the isolated triple count by H.
The target k is u+1.270715 H plus the remaining gap.

If N is at least a sufficiently large constant times K, take the
packet weight floor(1.270715 H). On the exterior start at
floor(u) using [Layer](LAYER.md). Raise the exterior weight to the
required value by flipping j=O(K) additional goods to defectives.
There is room since each exterior bit is good with probability at
least q p^2 under the conditioning. Indeed force one witness in each
incident clause, an event of probability at least p^2 by association,
then the bit is free. Choose one extension per initial assignment.
By upward closure each extension is valid, and at most binomial(N,j)
initial assignments give the same extension. Thus the log count loses
O(K log(2n/K)), including the O(K) change of linear target. This is
O(sqrt(n K)). For bounded packet populations choose any feasible
weight at floor(1.270715 H), at bounded cost.

If N is smaller, fix an exterior assignment of weight floor(u),
attainable by upward closure from a minimum. Its cost is O(K).
For H sufficiently large compared with K, fix whole isolated triples
all defective until the residual packet target is within two of its
mean. Each such fixing reduces the gap by 3-1.270715, so O(K) packets
suffice. Apply the usual packet estimate to the rest. If both sizes
are O(K), the entire terminal target is O(K) and feasibility suffices.

Thus the packet comparison with the independent exterior and the
product lemma in section 1 give the same terminal inequality as in
Matched triples with error O(sqrt(n K)). Evaluating the potential at
one finishes the stated bound.

## 3. What the construction still loses

For K >= 4 the two-unit cross query at the end of Matched triples
creates a third link, joining the two units into a four-vertex path.
That test costs nothing immediately. But now test the direct shared
item of an endpoint triple and its supporting four-set. The shared
hit consumes all three links. No black triple is exposed. At z=1
the actual excess is

    a-3+3 delta = 4 delta-1 > .55.

The remaining three four-sets survive. Add a fresh fourth four-set,
attach the four triples using fresh nonports and ports, and rebuild
the three links. This restores the pattern. With n=3d a warmup to
z=1 is needed. For K growing, one must account for the larger
smoothing scale. Use one singleton hit and the two-copy warmup of
Matched triples to reach 20/21 in O(sqrt(n K)) moves. Thereafter the
four-vertex rounds add four fixed defectives and no goods per round,
so after O(sqrt(n K)) more moves z=1. Start the first round using
the two available triples, adding the two missing supports and triples.
All moves keep at most twenty active items. Taking floor(d/100)
rounds uses at most 12 fresh items per round after setup. The mean
is at most pn+20, and k >= d-4 floor(d/100)-o(n), giving linear
slack throughout. Every answer is feasible by taking the fixed
defectives and all active labels, padding on unused labels.

This is a limitation of clearing a whole connected component. It is
not a shallow tree or a counterexample.

## 4. Local cuts, including two links at once

Permit dangling positive pairs with one port in a triple and the
other item in no other clause. Give each price (1.305,1), with no
booking. Call the private end the outside item. Ordinary links still
determine the component size cap. The white surcharge in H-L and
the new .305 terms together remain bounded by the slot count since
outside items are all distinct and lie in no white triple.

### Probability with dangling pairs

Treat every triple with any incident pair as linked when assigning
ordinary leaves. First require all dangling pairs to succeed along
with ordinary links and leaves. For k ordinary links, d' >= 1
dangling pairs and i leaves, k+d'+i <= 3, use

    w = (pq/f)^(k+d') q^(3-k-d') (f/g)^i.

For k >= 1 this only decreases the failure weight, so section 1's
deletion bounds continue to hold. For k=0 this is an isolated vertex
in the link graph with ratio 1-w. Multiply the normalized factor
in section 1 by (2^1.305 f)^d' and retain the same adjustment for
ordinary degree k (one for k=0). For these vertices k <= 2.
With j earlier distinct neighbors use the conservative ratio
1-w/.707^j. The number j is uniform from zero to the number of
distinct neighbors, so its expected log factor is at least the
average over j=0,...,k by monotonicity. The product over these
k+1 values of

    [2 (2g)^i C_v (1-w/.707^j) f^d']^200 (2f)^(100k) 2^(261d')

exceeds one in all cases, by test_dangling. This proves the terminal
estimate with the displayed prices, including parallel edges and
centers with only dangling pairs.

### Creation and later consumption

On a nonport shared hit deleting one triple and one four-set, leave
all ordinary links of the triple as dangling pairs at their surviving
ends. Their former ports in the deleted triple become outside items.
With one conversion at most four neighbors are exposed. With two
conversions at most three are exposed. Use this option for one
conversion, and for two when there are no recolorings. It costs at
most a-3+.305+4e or a-3+2(.305) respectively before processing any
old dangling pairs. Both are negative at high. Low prices are unchanged
by conversion. Keep the original creation index on each dangling pair.

After skips and redemptions give priority to any tested outside
item. Fix it defective and drop just that pair. The high excess is
at most a-1-1.305+e < .107 and the low excess is nonpositive.
This prevents any attachment at an outside item. A hit fixing a
dangling port drops the pair and its triple. Use the ordinary port
hit rule with an extra high saving .305. A linked singleton miss
can likewise choose a dangling port. On every deletion of a triple,
book all its remaining dangling pairs immediately. They are disjoint.
Each booking adds a-1-1.305 < .084 at high and saves one at low.

Pay any positive cost of the outside hit or these bookings from
their separate original creation indices, each with weight at least
20/21. The pairs have never been charged since conversion did not
use their indices. Each additional charge is backed by one new fixed
or reserved defective. The extra bookings affect O(1+m) slots since
there are at most three per deleted triple. The same estimates on
slope, mean and total loss apply. In the singleton rules a triple
with any dangling pair counts as linked.

### What remains

Both endpoint and interior shared hits against supporting four-sets
on the four-vertex path now admit paid cuts. But the following
three-vertex example has positive total excess even without clipping.
At z=1 take three supported triples in a chain. Test the middle
triple's direct shared item with its four-set, converting both links.
Test each new outside item alone. The two end triples and their
supports remain, and no recolorings occur. Add a fresh four-set
and middle triple, relinking to the released ports of the end
triples. These four creation tests have zero excess. The round costs

    a-3+2(.305) + 2(a-2-.305) = 3a-7 > .165.

This also shows that changing the static dangling surcharge alone
cannot pay for this sequence of choices. After the warmup to 20/21
in section 3 use the two available supported triples as ends, adding
the middle support and triple. Run floor(d/100) rounds. Each round
fixes three defectives and the dangling surcharge vanishes after
each round. The weight reaches one after O(sqrt(n K)) further rounds
and stays there. The same label and gap bounds as in section 3
suffice, and both singleton outcomes are feasible before the answers
since each opposite port can witness its pair.

This is an obstruction to the specified priority rule only. For
example a singleton outside miss forces the attached port defective,
which would change the pattern. Paying for arbitrary padded contacts
and for other deletions remains open.

Run `python -B -m unittest test_subcubic_links test_matched_triples test_pair_reduction`
for the rational inequalities and finite checks. These tests do
not verify the prior lemmas or the asymptotic claim.
