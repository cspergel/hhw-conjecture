# Two packet prices and a cut through unrelated tests

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
This is a new version of the policy in [Recursive cost](RECURSIVE_COST.md).
See [exact checks](test_packet_cuts.py).

## 1. What changes

The previous general fallback had coefficient sum up to 8. In this
version **every query has a menu of sum at most 1.178**. All queries
touching only four-item packets, ordinary labels and free slots,
with at least one such packet touched, have sum at most one. This
includes arbitrary overlap with other four-item packets. A second
change permits different responses after intervening old tests while
paying for an earlier miss only once.

The coefficient sum is a bound on a local comparison cost. It is
neither a number of real tests nor a uniform bound on the cost of
an entire tree. Even 1.178 can accumulate exponentially.

Keep the initial reduction, booking and fixed priorities, ordinary
bits, constants L=2.091, R=1.0224 and notation x=y³, u=1+x, w=Ly,
P_k=u^k-1. Use only the following isolated positive packets.

| size | name and price |
|---|---|
| 3 | T = 7.15 y⁴ |
| 4 | Q = L³ y⁴ |

An isolated pair is booked at B=Lxw. Neither T nor Q has outside
clauses. Replace the old raw packets entirely. In the weight formula
of Recursive cost exclude both packet types from Y. With t triples
and q4 quartets, replace 7.25^t by 7.15^t L^(3q4), subtract
4(t+q4) instead of 4t in the index, and stop using s+t+q4 in place
of s+t. Both types have center 4/3 and lower margin 1/3. Every count
from one to the packet size is available, with multiple words below
the maximum. The same lift and terminal proof applies.

A free triple uses hit weight 3/4 as before. Four or more free labels
allow a forced hit on four selected free labels, retaining Q. Indeed

    L(1+3T) >= 4w³,                 LQ = w⁴.

Apply this priority before packet contacts. Without packets use
the ordinary menus of Recursive cost sections 3 and 4 that involve
only ordinary or free labels, including free singletons and pairs.
No previous packet price is used.

## 2. Releasing packets

Suppose selected packets have sizes k_i and the query tests r_i
members of each. Write

    A = product of their prices,   V = product P_(k_i),
    G = product P_(k_i-r_i),       K = sum k_i.

Count f selected free labels and j selected ordinary labels.
A raw hit releases all selected packets and free bits as ordinary,
retaining their constraints and requiring the selected hit.
On a miss fix the tested bits good and retain the remaining packets
at product price M. For residual sizes 0,1,2,3 use respectively
0 (impossible), x (fix defective), B and T.

For total cost g and hit fraction p the coefficients are gp and
g(1-p). Check

    g L [p(V u^(j+f)-G) + (1-p) M R^(K+f+j)]
        >= R^(K+f) A w^f u^j.

For j>0 also check

    g L p V u^f >= R^(K+f) A w^f.

The second check covers a forced old hit. Freeze additional old
padding, imposing it on both answers. If it forces the hit use the
second check. Otherwise the selected old bits are unrestricted
whenever their all-good word is allowed. On a miss remove at least
the j selected ordinary goods. For p=1 one may simply require the
selected hit and ignore any unselected padding. A whole positive
packet in the query is always a forced answer.

### One Q

Use g=1. Take j=1 if any ordinary companion occurs and zero otherwise.
For f=0,1,2,3 in order use p=.55,.65,.75,.85 when j=1 and
.55,.65,.75,.97 when j=0. Only the following exceptions are needed,
all with j=0 and just one packet member tested.

* With no free companion force the miss, leaving T.
* With one free companion use p=.5.
* With two free companions use the following disjoint triples.

Let the packet be abcd and the test aef. On a miss retain bcd
positive. On a hit require **both bcd and aef positive**. This
stronger adversarial restriction ensures abcd was positive, yet the
two new triples are disjoint. Use half weight on each answer. Then

    L(T²+T) >= 2Qw²

follows from 7.15³ >= L⁸ by AM-GM. This is also the constant condition
for the free triple opening. No prediction of the next contact is
needed. This particular rule requires no padding.

### One T

If two members are tested use g=1 and p=.8,.8,.9,1 according to f.
Use j=0 if no old companion occurs and otherwise j=min(3,old count).
For one tested member use the following (p,g) pairs.

| f | j=0 | j=1 | j=2 | j=3 |
|---|---|---|---|---|
| 0 | (0,.783) | (.584,1.059) | (.687,1.034) | (.81,.983) |
| 1 | (.594,1.172) | (1,1.055) | (1,.941) | (1,.941) |
| 2 | (1,1.130) | (1,1.009) | (1,.932) | (1,.932) |
| 3 | (1,1.114) | (1,1.034) | (1,.983) | (1,.983) |

## 3. All multiple-packet contacts

If two members of one packet and one of another occur, force a raw
hit on these three at cost one, ignoring padding. This passes for
every ordered size pair in {3,4}². Otherwise only one member of
each touched packet occurs. Use the following priorities.

* At least two Q. A third packet, one ordinary label or one fresh
  label permits a forced raw hit on the two Q members and that extra
  label at cost one. With exactly two Q members and no padding force
  a miss and retain two triples, using LT² >= Q².
* One Q and at least one T. With any ordinary label force the raw
  hit on one member of each and that label at cost one. For exactly
  one of each and no padding force a miss, using LTB=QT. With a
  fresh companion force a raw hit on one of each and one fresh label
  at cost 1.033. Otherwise with at least two T use the Q member
  and two T members at cost 1.086.
* Only T, at least two. Force the raw hit on two T members from
  distinct packets and up to two ordinary companions. For zero, one
  and two ordinary labels use g=1.178,1.059,.983 respectively.
  Ignore all other padding.

These actions consume at most three packets. Unselected packets
survive unchanged. All steps are checked in combine or by the two
monomial miss comparisons.

There is a useful alternative whenever a tested T member a is
tested again in the hit child, with any padding on either test.
Force a defective, paying both tests. Release its two mates as
ordinary with coefficient .596 or as free slots with coefficient
.104. Leave everything else unchanged. The comparison is

    L²x(.596u² + .104 R²w²) >= R²T.

Thus even the most expensive collision above costs at most .700
when a member of a touched T is immediately reused in this way.
Slots freed here and in the rules below must be free of any other
restriction. No other menu may be applied midway through the block.

## 4. A virtual partition of the miss

Here is a general way to pass through unrelated adaptive queries.
It is inspired by the use of partitions in
[query complexity](https://arxiv.org/abs/0910.4266). The argument
uses the actual test tree on the hit side only.

Choose a fixed miss coefficient a at an opening. On the hit side,
inspect a bounded prefix of ordinary-only tests avoiding the opening
labels. Cut at histories h of lengths t_h, possibly different.
Keep these old words and their original discounts, recording the
answers. For this comparison keep even fixed ordinary goods at their
old discount and omit them from later test cores. A positive answer
adds an increasing clause after removal of fixed goods.

For purposes of the calculation only, classify every old word on
the opening miss by the answers it would give to this **same**
adaptive prefix. These answers are determined by bits present
before the opening. They partition the miss family exactly once.
They do not represent tests executed in the miss subtree.

Let W_h be the parent coefficient weight on slice h, M_h the
opening-miss weight on that slice. Suppose for every slice we have

    W_h <= (1+eta)[L a M_h + sum_i b_hi L^(1+k_hi) W_hi],

where W_hi is the physical hit-side exit weight after t_h ordinary
queries and k_hi additional tests. In this display the t_h tests
have deliberately earned no factor yet. The common multiplier
applies slice by slice. Freeze all bits outside each bounded core.
The prefix merely conditions the other ordinary bits by fixed goods
and positive clauses. When impossible slices arise, certify the
same local comparisons or use the raw exit with its actual cost.
Never drop a slice just because it looks unlikely.

Summing over h proves the actual block comparison with cost

    a + sum_h L^(-t_h) sum_i b_hi.

The miss is a single physical action. It neither chooses a different
representation per slice nor earns any of the virtual elapsed time.
The real hit exits pay exactly 1+t_h+k_hi tests. Use a common a,
and check the whole prefix before selecting a branch. In particular
no conditioning on the eventual maximizing path is allowed.
A binary cut satisfies sum_h 2^(-t_h) <= 1. For the applications
below take complete cuts of depth at most three, accounting for
both children at every inspected node, and require enough margin
to stay above cutoff until the last action. If that structure is
absent, use a different menu.

### A delayed mixed pair

Open on ordinary a0 and fresh b. The common miss coefficient is
.440 and the miss removes a0. On the hit inspect up to three
unrelated ordinary-only tests. The following numbers are the
b_hi in the formula, before division by L^t_h.

| next action | coefficients | sum |
|---|---|---:|
| query contains a0 | .483 | .483 |
| b singleton | .313, .259 | .572 |
| b with one ordinary | .354, .176 | .530 |
| b with one fresh | .397, .183 | .580 |
| b with two fresh | .455, .117 | .572 |
| b with one ordinary and one fresh | .455, .117 | .572 |
| b with at least three fresh | .523, 0 | .523 |
| end without a further query | .624 | .624 |

On a return through a0 force it defective and leave b free, ignoring
padding. On b alone take b defective or b good forcing a0 defective.
On larger b tests use the two-hit and hit-miss actions of Recursive
cost section 4. For an extra ordinary companion choose the row with
an ordinary core where listed. Extra old padding only shifts misses
to hits since the first coefficient exceeds the second even after
the relative factor R^(e+h+2) in that comparison. In the last
fresh row select three fresh bits and ignore padding. To end without
a query release ab raw to ordinary, with its positive clause.

For example, with Z,V the old masses at a0 good and defective, the
common target after dividing by L is y(V+Z)-.440 R Z. For the anchor,
singleton and raw exits compare it respectively with

    .483 L R w V,
    L[.313x(V+Z)+.259 R V],
    .624(Vu+Zx)/R.

For larger tests the checker enumerates the increasing families as
in Recursive cost. A sufficient pattern is at least one unrelated
test followed on every branch by a listed return by depth three
or raw release at depth three. Indeed both

    .440 + .580(2/L) < 1,       .440 + .624(2/L)^3 < 1.

By the binary cut bound these can be mixed. Even a raw stop at
depth one paired with the b plus ordinary row on the other side
works since .440+(.624+.530)/L < 1.

### A delayed fresh triple

On an opening with three fresh labels use common miss coefficient
.218. Suppose the hit subtree has three ordinary-only probes and
then a test of one triple member with j ordinary and f new free
companions, 1 <= j+f <= 3. The following hit-side coefficients
are in thousandths. Release raw on a second hit. On a miss remove
the ordinary goods and book the remaining pair.

| j | f | hit | miss |
|---:|---:|---:|---:|
| 1 | 0 | 470 | 357 |
| 0 | 1 | 244 | 621 |
| 2 | 0 | 681 | 127 |
| 1 | 1 | 828 | 0 |
| 0 | 2 | 876 | 0 |
| 3 | 0 | 726 | 0 |
| 2 | 1 | 739 | 0 |
| 1 | 2 | 781 | 0 |
| 0 | 3 | 847 | 0 |

With entries p,q divided by 1000 the unrestricted comparison is

    L [p(P_3 u^(j+f)-P_2)/R^(3+f) + q B R^j]
        >= (L²x-.218) w^f u^j.

In a forced old hit replace the bracket by p P_3 u^f/R^(3+f)
and omit u^j on the right. The signed expression is only a way of
writing the local inequality after subtracting the miss term.
There is no signed intermediate state. The total cost is bounded
by .218+.876(2/L)^3 < 1. The triple is resolved within this block.

### Easier cuts without a shadow partition

An ordinary-only test can remove a tested bit on a miss. Its sum
is then at most (1+1/R)/L, since the bit no longer incurs the
ordinary discount. An empty reduced test costs 1/L. After a raw
mixed-pair hit, two such tests on every continuation suffice, even
if they involve the opening labels. Use the verified raw coefficients
.473 and .584, giving .473+.584[(1+1/R)/L]² < 1.
For two old and one fresh, one ordinary-only test after the raw
hit suffices since .393+.618(2/L)<1. And any menu of sum at most
1.178 followed on all exits by four ordinary-only partitions has
cost at most 1.178(2/L)^4 < 1. All these cuts require the indicated
tests before cutoff.

## 5. Consequences and limits

Every step in this version uses a bounded number of labels in
nontrivial polynomials. The largest selected packet core has three
packets. Ordinary partitions on arbitrary sets work by exact summation.
The same multiplier, subsequence of physical exits and terminal
count argument of Recursive cost apply. In particular, for
G=n-H+(3d-n)/2 the entry bound is still

    G <= log_L C(entry) + O(n^(1/3)).

There is now no fallback category. For a policy on the menus above
and the ordinary rules retained from Recursive cost, let A count
packet menus of sum above one and D count ordinary mixed menus of
sum above one. Let E count ordinary-only partitions outside blocks.
With the same comparison law and action divergence as in section 6
of Recursive cost,

    G <= Expectation[A log_L(1.178) + D log_L(1.103)
                      - E log_L(L/2) - sum D_L(q || p)] + O(n^(1/3)).

Use the local sum for each completed block. Do not count its interior
steps again. In particular every costly packet menu involves a
triple, and no contact of two or more quartets by itself requires
positive cost above one. A linear gap below ratio three still
requires linear expected use of the costly categories. The bound
does not show those counts are sublinear or prove that other
discounts offset them.

## 6. Moving the cost of all collisions to earlier tests

There is a stronger way to read the recursion. Give an outstanding
triple a reserve h and a quartet a reserve k, both at least one.
Write J=h^t k^q4. Work with W/J and replace each coefficient by

    c'_i = c_i J_child / J_parent.

The local inequality is identical after cancellation. Entry has J=1,
and dividing the terminal weight by J can only help the upper bound.
This also preserves the forward law proportional to c_i L^depth W_i
used in the expectation argument, although its reference probabilities
and divergences change. Use one consistent reserve convention across
the tree. These are alternative estimates, never additive discounts.

**Balanced choice.** Put h=k=1.086. Every contact involving two
or more packets now costs at most one. All the forced raw hits remove
at least two selected packets, and 1.178 < 1.086². The two special
miss rules replace two Q by two T, or Q and T by T and a booking.
Neither increases the reserve. A test containing an entire packet
can be answered as forced. In this claim count only packets used
by the rule, after the four-free priority. Ignored padding does not
count as an interaction.

For a single T, all exits in its table remove it, giving cost at
most 1.172/h < 1.080. Repeated-member forcing also removes the T.
A single Q can create at most one T except for the disjoint-triples
rule, whose adjusted sum is (h²+h)/(2k)=1.043. Creation of T costs
(1+3h)/4 and creation of Q costs k. Thus the uniform bound on the
coefficient sum, including ordinary mixed openings, becomes **1.103**.
In particular, no query without a fresh label needs cost above one.
The only possibly expensive single-T rows have a fresh companion
and no ordinary companion. These bounds use the basic menus and
the stated cuts without charging any constituent step twice.

**Pay everything at formation.** Alternatively take h=1.172 and
k=1.273. Then every packet contact has sum at most one, including
the disjoint-triples step since (h²+h)/2=1.272792. Fresh triple and
quartet formation now cost 1.129 and 1.273 respectively. In this
convention let N3,N4 count the two formation rules (not internal
replacements), and D count ordinary mixed menus of sum above one.
For the same law as in section 5, dropping nonpositive terms gives

    G <= Expectation[N3 log_L 1.129 + N4 log_L 1.273
                      + D log_L 1.103] + O(n^(1/3)).

Thus all the repeated packet interactions are accounted for by an
explicit payment at their creation. This leaves open how to absorb
linearly many formation and mixed-opening payments. Sublinear
formation and costly mixed-opening counts would suffice, but are
not implied by this argument.

Run python -B -m unittest test_packet_cuts test_recursive_cost
test_fractional_pruning test_support_packing test_one_queue on one
line. The rational checks cover the packet inequalities, virtual
rows, numerical bounds and a small exhaustive shadow partition
check. The general adaptive proof has not been machine-verified.
