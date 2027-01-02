# Restarting comparisons after mixed tests

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. See [exact checks](test_restarts.py) and [prefix data](wide_roots.json).
Use [Mixed extensions](MIXED_SPINE.md), [Branches](BRANCHES.md) and
[Packet cuts](PACKET_CUTS.md) throughout. Bounds concern coefficients
of comparisons, before the usual common kernel loss.

There are three ways to continue here. A long enough uninterrupted
run of wide extensions can start from an arbitrary ordinary vertex.
A single contact can be cheap if the vertex has private neighbors.
Even without either structure we can finance repeated misses if
enough hits intervene. Section 4 explains a limitation of this last
approach and of the underlying choice of packet prices.

Use L=2.091, R=1.0224, D=1.017, E=1.011994, C=.9999, x=y³,
u=1+x, w=Ly, B=Lxw, T=7.15 y⁴ and Q=L³ y⁴. Keep fixed and booking
priorities. In a mixed query there are f=1,2,3 free labels and a
nonempty ordinary set, no other active types. Write I=E for f=1
and I=1 otherwise for the insertion bound of Mixed extensions.
Keep all positive clauses including redundant ones.

## 1. Wide extensions without an initial path

Start at **any ordinary vertex**. On the physical all-hit history
query that vertex with two or three fresh labels, then any newest
label with two or three further fresh labels, and so on. If this
history reaches a listed prefix, the comparison through the first
miss or the end of that prefix costs at most C per consumed test.
An all-hit exit also pays for a continuation of price 1.52 as in
Mixed extensions or Section 3. Every sequence of 13 such queries
has a listed prefix. There is no assertion for an interruption
before a listed prefix. The menu is chosen by inspecting the given
tree before starting the comparison.

Freeze all other initial ordinary bits. The two initial (V,Z)
pairs for total weight and weight with good tip are (u,1) and
(1,0), suppressing common factors including x for a forced vertex.
Others with no possible assignment contribute zero. As before a
hit updates these to (u^g V-Z, u^(g-1) V-Z) for digit g=2 or 3.

Use the first-miss and all-hit formulas of Mixed extensions with
**e=0 on the first miss** and e=1 on later misses. The first miss
substitutes a good root, paying its full R deletion gain into J.
A later miss just shortens the final clause. For every exit the
remaining reserve ratio after that adjustment is at most D.
Indeed, assign any old bits as in a maximizing assignment and compare
with the same assignment on the old graph. Draw the new line through
one new vertex per clause, choosing the next tip when needed. On a
shortened final clause choose a remaining vertex. After p assignments
of new bits there are at most p+1 intervals of surviving new line
vertices. A private defective deletes at most one link. A component
of detached private vertices alone has at most one clause. The new
line meets the old graph only at the root. A component gaining a path
factor must contain a surviving new line vertex, except possibly the
old root component with no surviving link to the line. The latter
can then only gain a unit clause or stay unchanged, neither increasing
its factor. Thus the product ratio is at most D^(p+1), discounted by
R^p. This also works when the old assignment already fixes the root.

Each data row gives first-miss coefficients followed by the all-hit
coefficient in units of 1/100000. Check the sum of the weighted exit
masses against V w^s, s the digit sum, for both initial pairs. Charge
D on every exit, an additional 1.52 on all hits, and divide each
coefficient by C to the power of its duration before checking the
sum against one. The exact checker walks the binary prefix tree,
checking all 311 leaves. At most 30 slots are consumed so the usual
N+40 cutoff margin suffices. Apply the finite multiplier to the
bounded comparisons before summing over frozen exterior words.

## 2. Local structure that survives repeated use

Suppose the query contains an anchor r in a clause consisting of r
and m=1,2,3 private ordinary neighbors. Private means incident to
this clause only. Other clauses at r are unrestricted. Each such
query costs at most .992. In particular a raw hit testing the same
anchor with just fresh companions creates a new such clause.
Check eligibility again after each answer.

First suppose none of those neighbors is tested. Freeze all exterior
bits. When the padding is good and r unrestricted put

    F = u^(m+1)-1,   Z = u^m-1.

On a miss substitute tested old goods and turn the private group
into M=x,B,T respectively (fix a singleton defective). This is valid
because the group is now isolated. Its ordinary J before conversion
is one. Substitution pays for the tested ordinary deletions and
removing the group gives an additional R^m. On raw hit append the
query. Check

    L [b (F u^f-Z)/R^f + a R^m M] >= w^f F,
    L b u^f >= R^f w^f,        b I + a <= .992.

The second comparison covers forced hits, including defective
padding. The (b,a) rows in thousandths by increasing f are

    m=1   (806,0)   (806,0)   (806,0)
    m=2   (542,375) (896,0)   (866,0)
    m=3   (591,357) (838,132) (906,0).

With a tested neighbor use only a raw hit with b=.780, replacing Z
by u^(m-1)-1 for the single chosen neighbor. Further tested neighbors
only enlarge the hit family. The actual hit clause can be inserted
in full.

### Paying for one more arbitrary mixed query

A single mixed query has cost at most 1.108 using just miss and raw
hit. Use the two initial pairs of Section 1 with (a,b) in thousandths
(497,571), (325,783), (98,948) for increasing f, with no deletion
credit on a miss. Thus one can multiply the previous raw hit charge
by 1.108 and still pay at most one for m<=2 or any tested neighbor.
This covers one more mixed query on that exit even after any number
of ordinary-only tests, each of cost (1+E)/L or less.

For m=3 without a tested neighbor use these alternate rows, now
(a,b,c) in thousandths with c an additional hit action.

* f=1 use (357,471,111). For c require r defective by a unit
  clause and return all three neighbors and the fresh item as
  slots. The extra mass inside the bracket is c R³ x w⁴. This
  change does not increase J. Compare each maximizing assignment
  with the old graph leaving the three neighbors unassigned. If r
  is assigned it is defective. Otherwise its component has a unit
  now and a wide clause before, neither contributing a path factor.
  For a forced r use F=x u³ with no miss. For defective padding
  alone use F=u⁴-1 with no miss. In either case set Z=0.
* f=2 with old padding use (41,823,0). Include one padding vertex
  in the unfrozen set, so F=u⁵-1 and Z=u³-1 when all selected old
  vertices can be good. Otherwise the hit is forced. Without padding
  the original row pays for the extra mixed test if at least two
  ordinary-only probes intervene on the raw hit exit.
* f=3 use (0,758,159). For c require the fresh triple positive
  and keep it as T with old graph unchanged, adding c T F.
  A forced hit uses the same two hit actions.

In each alternate row a+1.108 b I+c <= 1 after scaling. This is
an option in place of the .992 rule. No credit for another test is
claimed on the c exit.

Another direct .992 rule applies with at least three ordinary
labels, or two for f=3. See test_several for rows. Select j ordinary
labels, freeze the others and use total u^j and all-good weight one
when the all-good assignment is allowed. Otherwise the hit is
forced. Positivity justifies the unrestricted cube in the first case.

## 3. A balance for arbitrarily many restarts

Keep a real balance h>=1. It bounds the allowed future comparison
cost. Release to ordinary pricing at any time. At a mixed test choose
a row group with H<=h. On miss replace h by h/H. On either kind of
hit replace it by z h, where z depends on the number of fresh labels.

| H | z for 1 | z for 2 | z for 3 | maximum hits needed to replace one H |
|---|---|---|---|---|
| 1.52 | 1.186 | 1.044 | 1.037 | 12 |
| 3 | 1.500 | 1.310 | 1.171 | 7 |
| 5 | 1.630 | 1.440 | 1.255 | 8 |

The checker lists (1000 z,a,b,c), the last three in millionths.
Use a for a miss, b for a raw hit and c for requiring the fresh
labels alone positive, booking a pair or reserving a triple. The
last row group uses only raw hits. For both initial pairs (V,Z)
in Section 1 check, with P=0,B,T according to f,

    L [a Z + b (u^f V-Z)/R^f + c P V] >= w^f V,
    a/H + z (b I+c) <= C.

The second inequality is precisely the sum of coefficients times
child balances divided by h. Ordinary-only tests can multiply h
by 1.039 since 1.039 (1+E)/L <= C. Induct backwards using these
inequalities, dividing out C per covered test. Unit-cost menus may
intervene without changing h or earning a C factor. An uncovered
packet contact is a separate expense, for example deduct a factor
1.26 if available for a Branches fallback. A packet hit can lead
to such a contact. Do not count it as a free resolution.

Thus an all-hit exit of Section 1 can support arbitrarily many
mixed misses if at least 12 mixed hits precede each miss since
the previous one or entry, with no other expenditures. After 19
initial mixed hits without spending, 1.52 times 1.037^19 exceeds
3, permitting the seven-hit rule thereafter. More generally the
balance test applies at each step. Starting with a constant factor
5 in the global estimate allows the packet-free eight-hit rule.
This factor is paid once, not at each restart. A policy can run
out of balance, in which case no further subsidized move is claimed.

## 4. A five-label obstruction even before old contacts

Consider comparisons valid on the entire positive axis. Start with
five slots and test 012. Stop on miss. On hit test 034 and stop
on either answer. Restrict each exit to a product of fixed labels,
slots, disjoint positive B,T,Q groups and an ordinary family, all
of whose words obey the transcript without using the global count.
Ignore the J discount, which can only improve the exit. At y=.63
the maximum prices before multiplying by elapsed test factors are

| transcript | maximum |
|---|---|
| miss | w² |
| hit, miss | B |
| hit, hit | (x u⁴ + (u²-1)²) / R⁵ |

For each row, L to the number of tests times this maximum is
strictly below .915 w⁵. The last maximum is attained on the ordinary
family of the overlapping triples. Split on their shared vertex to
obtain its polynomial.

Here is how test_five exhausts the possibilities. Remove all required
goods. Further fixed goods can be replaced by slots since w>1
and all remaining requirements are positive. A fixed defective
satisfies every clause it meets. A packet guarantees a clause if
its entire support is in that clause. Otherwise all its vertices
inside that clause may be good simultaneously, for the purpose of
checking that one clause. Hence every clause not yet guaranteed
must hold on the remaining ordinary vertices alone. The checker
tries every independent factor recursively or leaves all remaining
labels ordinary, counting every satisfying word directly. An empty
required intersection gives zero ordinary words. Masks retain the
original label indices throughout.

Repeat this block on m disjoint sets of fresh labels. A packet
spanning blocks guarantees no clause and can be replaced by slots
at this y since its price is at most w to its size. Even an ordinary
family correlating different blocks has weight at most the product
of the unrestricted within-block satisfying weights. Thus for any
nonnegative comparison from these 5m slots to complete transcripts
of the m blocks the coefficient sum is at least .915^(-m), by
evaluating at this one y. Untouched fresh labels cannot help since
u/R <= w and fixed or packet prices are also dominated by slots.
This argument covers cuts at the ends of the specified blocks. It
does not preclude looking ahead to later tests on these labels.

This obstructs a universal unit-cost proof that closes comparisons
at these boundaries using only the listed representations. It says
nothing against HHW itself. A natural next experiment is an isolated
group carrying the two positive triples jointly, priced differently
from the ordinary graph, with explicit comparisons for later contacts.
Compare the different five-label shape in [Five labels](FIVE_LABELS.md).

Run python -B -m unittest test_restarts test_mixed_spine test_branches
test_packet_cuts on one line. These are exact finite checks. The
adaptive reductions and product argument have not been formally
verified.
