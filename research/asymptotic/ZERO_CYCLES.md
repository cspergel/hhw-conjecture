# Removing the cycle charges and paying simultaneous shared tests

Unreviewed research draft with AI assistance. Subject to the earlier
comparison lemmas, the only remaining charges are on two-item queries.
Every query containing at least two shared items is paid. This uses a
different terminal restriction from [Open paths](OPEN_PATHS.md).
It does not prove a sublinear total charge.

## 1. Inventory and rate

Use [Light pairs](LIGHT_PAIRS.md), retaining the premium r=.305 on
each outside path end and e=.023 on white triples. Set the high
premiums for both returns and separate cycles to **zero**. The low
prices do not change. In particular a path that turns back to the
same triple costs just one per edge at high. Keep the same disjoint
light marks, isolated edge bookings and matching virtual slots.
Write B=-log2((1+sqrt(5))/4), a=3-2B, delta=1-2B.

This pricing would fail the product probability test on a triangle.
We instead change the terminal family and the stopping mean. All
physical decisions before the stop still use the actual clauses.

## 2. Terminal changes and their mean

Use the direct-star grouping from [Subcubic links](SUBCUBIC_LINKS.md).
Specifically, among large clauses without ports, those having a
neighbor without ports are reserved for ordinary stars. For each
remaining nonisolated large clause without ports, select one incident
linked triple as its center by a fixed local tie break. Call this
clause an assigned leaf. A triple with a return has two ports on that
path. If its third item is not a port and it has no assigned leaf,
replace the triple at the terminal comparison by the pair on its two
ports. This implies the old triple and closes a separate cycle, even
for a one-edge return. There is no new isolated triple to pay for.
Indeed any direct neighbor still belongs to a reserved star, has a
different selected center, or already has its own port. If two such
centers met at their third items both can be replaced. The old star
and leaf designations suffice. Only the unit part of the deleted
triple's high price is needed.

On every separate m-cycle, including a new one, fix one vertex
defective and credit one test in the terminal comparison. This is
the first-touch argument of [Return cycles](RETURN_CYCLES.md)
section 2. Here we stop the contraction after the first vertex.
To recall the proof, in an optimal tree with forced tests removed,
an untouched leaf must have the cycle all defective by rotation
and positivity. On a longest path its sibling is a leaf too. If
untouched, both are all defective on the cycle. Add an exterior
defective from the sibling absent in the first assignment, removing
one cycle defective. The parent then has a third candidate since
the outside clauses are increasing and earlier negatives exclude
neither change. This is impossible. At depth zero use an exterior
good in the same way. Thus every longest path touches the cycle.
Rotate each first-touch subtree separately so its test contains
the designated vertex, fix that vertex defective and skip the hit.
Depth drops by at least one. This works sequentially with other
components present, with the single total and at least one good.

What remains is a free path of m-2 edges, or a free bit when m=2.
Allow price m-2+2r even at m=2. For m=3 keep the single edge as
a literal exterior clause. Its normalized mass 2(1-q^2) exceeds
2^(-2r). Longer paths use Open paths. With the credit included the
budget needed from the original m edges is

    a - 1 + m - 2 + 2r <= m.

To remove any rounding ambiguity, this uses only r<B. The first
term is the cost of one defective less the one depth credit.

**Stopping mean.** At every prefix compute the assigned mean as
if these terminal changes had already been made. Count one for
each designated cycle vertex, the conditioned product mean on the
remaining exterior (including virtual spares), and 1.270715 per
original isolated packet triple. This dominates the feasible minimum
since all terminal restrictions lift. The difference from the actual
unmodified exterior mean need not be bounded. Its *change per move*
is bounded. Here are details.

* Port status and leaf assignments use only a bounded neighborhood
  of large clauses, with fixed occurrence identifiers for tie breaks.
  No star cover has to be chosen for the mean. Editing a bounded
  number of pair edges changes the pairing of only boundedly many
  path ends, even along very long paths. These facts change only
  boundedly many return replacements above.
* In the resulting pair graph only boundedly many cycles can be
  created, destroyed or altered by bounded edits. Choose the least
  labeled vertex on each. Unchanged cycles have the same designation.
  Opening a changed cycle deletes only its two incident edges and
  one slot. Thus the comparison between consecutive modified states
  uses bounded clause and slot edits. Delete first, remove or add
  free slots, then insert. Intermediate degree is at most two.
  Apply [Chains](CHAINS.md) section 3 and the bounded packet changes.

Stop at the first gap k minus this assigned mean below a sufficiently
large constant. The initial gap is linear. The preceding bound
keeps it nonnegative at the stop and also applies to proposed moves
before the stop. The ordinary goods safeguard is unchanged since
H-L has only decreased. The terminal minimum and upward closure
give feasibility, with multiple completions before stopping.
In particular the cycle contractions leave a feasible terminal
family. They preserve the number of goods. The bounded gap is
unchanged after subtracting their fixed defectives from k and the
mean together.

## 3. Remaining exterior mass

Use the splitting and kernel argument of Open paths. Expand all
paths with ports as convex combinations of lengths one and two at
the exact golden p. At that stage use p=.190983 as a rational
lower bound, q=1-p, f=1-q^2, g=1-q^3 and t=p+qp^2. This order
matters since the kernel identity uses the exact root. Retain
the exterior components from section 2. In particular any remaining
return has either an assigned leaf or a third port.

For convenience, k here denotes the one-edge degree to other
centers, d the number of one-edge dangling paths, h the number of
two-edge nonreturn ports, i the assigned leaf count and u the
indicator of a return. The capacity is k+d+h+i+2u <= 3. The
conditioned failure weight is still

    w=(pq/f)^(k+d) (pq/t)^h q^(3-k-d-h-2u) (f/g)^i R,

where R is 1 without a return, zero for a one-edge return and
pq^2/t for a two-edge return. Use the original joint law within
a return. For a two-edge link between centers the independent
marginals give a lower bound by positive covariance, with the
following exception where we deliberately keep the joint law.

Call a vertex weak if it has a two-edge return and h=1. If two
weak vertices are joined to one another, they are a whole component
in the split graph. With b=pq^2/t the exact normalized mass is

    256 t^3 (1-2b pq/t + b^3) > 1.

Indeed both centers failing requires both return failures on their
two ports and both joining endpoints good. Each of the three
conditioned paths contributes b. The independent-marginal estimate
would be below one on this component.

Remove those components from the calculation. Set c=1.002.
Give each other weak vertex a factor c and every nonweak vertex
a factor c^(-h). This adjustment has product at most one after
allowing the unused half of each two-edge dangling path, since
2^r sqrt(4t)>c. More explicitly a weak vertex with a dangling
port can take c from that outside half, and each remaining weak
vertex has a nonweak partner paying the reciprocal. Other unused
reciprocal factors only decrease the product.

Use the same deletion ratios M=(.707,.770,.820) and cubic
adjustments as Subcubic links. There is one refinement. A return
vertex with k=1 pays the divisor 1.04 only if its neighbor actually
has degree three. In this case use the stronger .820 bound when
that neighbor precedes it. Otherwise no cubic neighbor can be
using the credit, so omit its divisor. This keeps the product
of the cubic adjustments at most one.

Here is the complete extra finite check. The pure cases d+h+u=0
use Subcubic links directly. In the other cases k<=2. Write C for
the product of the adjustments above and F for 1, 2f or 4t
according as there is no return, a one-edge return or a two-edge
return. For j=0,...,k use

    2 C (2g)^i (2f)^(k/2) (2^(1+r)f)^d (4t)^(h/2)
       F (1-w/m^j),

where m=.707 except for the .820 refinement. The product over j
exceeds one in every case. Check it by raising to power 200.
Also 1-w/.707^(k-1) >= M_k when k>0. These are test_local in
test_zero_cycles.py. As before, the relative rank among distinct
neighbors is uniform, and fewer neighbors than k only improves
this decreasing bound. Summing the expected logs proves the
exterior estimate after the restrictions of section 2.

## 4. Preparing a query

Use the old outside priority and nonshared rules. Every old
nonshared estimate remains valid. In particular a shortening that
used to convert a return into a cycle now has zero premium change,
and cutting a path still costs at most r per exposed end. For
the black triple with free partner a lost charge now requires a
new outside end on the proposed miss. Use the actual new prices
when checking any shared hit.

Ignore forced tests and redeem pending pairs first. At z=0 fix
a queried member defective as usual. Otherwise try every tested
shared label as a direct hit, taking a paid hit if possible.
Call a shared label expensive if its direct hit has positive
excess. It is incident to a triple since two pair clauses or two
four-sets cannot suffice. The basic high surplus for removing
two unit clauses is 2B. Exposing an end costs r, isolating a
triple costs at most e. Here and below all preparations and
answers are a single move evaluated at the original weight.

### Local classification

* At a triple and a four-set, the two other triple positions
  must both be ports and at least one other four-set position
  must expose a black triple. This uses r+4e<2B and 2r<2B.
  As in Light pairs, s=(1-z)/z<e. Shorten the four-set away
  from the tested label. It keeps a neighbor. The tested label
  is now private in a triple, with no price increase.
* At two triples there must be at least two port positions
  among the four remaining incidences, by r+3e<2B. If one
  side has two, select it. Otherwise each has one, and a
  direct contact with a triple on at least one side must expose
  an isolation since 2r<2B. Select a side with that contact.
  In both cases replace the selected triple by the pair on
  its other positions. Neither position is private or meets
  a four-set. The other triple retains a contact since otherwise
  the original hit would have paid. The tested item becomes
  private in that other triple.
* At a triple and a pair the other two triple positions must
  both be occupied and neither can meet a four-set. Otherwise
  even two new ends, one across the deleted edge and one in
  the triple, could not exceed 2B. Replace the triple by the
  pair on the two other positions. The tested label now has
  just its pair incidence. Temporarily defer the outside-end
  price r on that label.

When replacing a white triple use a light pair. When replacing a
black triple use a black pair. The two retained incidences preserve
all neighbors and no new outside end arises there. Joining two
paths may now form a return or a cycle without cost. A new light
pair is contained in its old white triple and therefore meets no
other light clause. This is the reason neither a separation
assumption nor a bound on the lengths of the arms is needed.

### Two expensive tested positions

Take just two of them x,y, ignoring padding. They cannot share a
pair clause since the test would be forced.

1. If they share a triple, replace it by the tested positive pair.
   For each four-set still incident to an endpoint shorten it to
   a triple retaining all required endpoints. There are at most
   two such shortenings. Releasing the unused third position costs
   at most r, including any isolation. The two shortenings can
   expose at most two further isolated triples. The new pair
   has no outside end. Thus high excess is at most -1+r+2e<0,
   and low excess is nonpositive even for a white input and
   black output pair.
2. If they share a four-set, both have triples whose other
   positions are ports, by the classification. These triples
   are distinct. Replace each by the pair on its two ports.
   Now x,y are private in the four-set. Book their pair and
   drop the four-set. This has high excess at most a-3+2e<0
   and nonpositive low excess. A pair of replacements meeting
   the same path may close a cycle. It has zero premium.
3. Otherwise their incident clauses are disjoint as lists of
   occurrences. Use the local classification on both positions
   simultaneously, then require the positive pair x,y in black.
   Its endpoints have one retained incidence each, so there is
   no deferred outside price left to pay. Each shortening deletes
   only its own queried incidence, retaining all others. Thus
   neither interferes with the contacts used by the other, even
   if paths join or the two shortened clauses intersect elsewhere.
   No surviving triple loses its last contact. The test covers
   the one new black pair at both prices.

This proves payment with arbitrarily many tested shared labels.
Only two preparations are ever needed. If a redundant pair
occurrence is made, the two parallel pair edges are an allowed
two-cycle.

### Exactly one expensive position and no other shared item

Use its preparation. If it is now private in a triple, apply
Light pairs directly. The only possible charge is with one free
partner. In the four-set case even that pays since s<e.

If it is now outside, let x be this label. With at least two
other tested positions require a black triple on x and two of
them. It has a neighbor, the deferred premium vanishes, and any
return has zero premium. With one private triple partner join by
a pair for the same reason. An original outside partner already
allows a paid join after preparation, since its premium is released.
With one private four-set partner shorten that four-set and join,
at cost at most max(0,e-s) for a possible isolation. With a free
partner retain the original direct hit as an option. It costs at
most 3r-2B<.304 and saves at least one unit at low since the
incident pair and triple cannot both be light.

For the singleton x miss and fix its path neighbor defective. With
path length at least two the miss saves at least B at high after
the preparation and therefore covers its deferred r. With length
one the opposite triple must have become isolated on the original
direct hit, since otherwise two exposures suffice. To see this
also after preparation, the opposite endpoint of that edge has
unchanged other incidences. If an incidence with the removed
triple had been lost on the direct hit but preserved in the
preparation, the original hit could expose at most one other end
and the one isolation, which pays. A length-one path after
preparation ending outside instead of at a triple cannot occur
here. Only x lost an incidence. An original free opposite end
would have made the direct hit paid. Thus the singleton miss
removes the opposite triple and edge, with no further exposure.
Low payment follows from disjointness of light clauses.

## 5. Conditional reduction

Subject to the packet, exact layer, conditional mean and contraction
lemmas used in the linked drafts, for 2d<n<=3d and a correct tree
of height T<=n there is a feasible prefix with

    T >= n - sum_i z_i b_i - O(sqrt(n)).

All nonzero charges are on tests of exactly two remaining items.
After the preparations above only the following rows are needed.
Use zero whenever the actual combined move pays.

| Pattern | Upper bound b_i |
|---|---:|
| Private black triple item with free partner, light neighbor and new outside end on miss, delta-r<s<r | .111 |
| Private white triple item with free partner, s>e | .305 |
| Triple and pair share x, free partner, s<.304 | .304 |
| Triple and pair share x, private four-set partner, s<e | .023 |

The first two rows include private positions resulting from
preparing two triples at x. The last two refer to the pre-test
incidences. For the third row, the direct hit can be used on the
original state without applying the preparation.

The proof is by summing the Light pairs inequalities with the
new prices and stopping mean above. In particular H-L still sums
to at most the slot count. Bounded edits give the same O(sqrt(n))
reoptimization cost. At the stop contract bookings, perform the
cycle reductions and apply the exterior layer and packet estimates.
The comparison costs at most the original high prices by section 2.
This argument does not transfer a bound on counts from a different
prefix. No o(n) estimate on the four rows is established.

Run `python -B -m unittest test_zero_cycles test_joint_preparation`
for local checks. They do not certify the cited asymptotic lemmas.
