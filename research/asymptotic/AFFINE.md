# Forcing excess three within one test

Unreviewed AI-assisted research draft. We remove the long equality
hypothesis (A) of [Records](RECORDS.md) for a weaker conclusion.
A failure of the asymptotic cutoff forces a disjoint list of excess
three within **one test** of its lower bound, and a list of excess
two exactly at its bound. We do not prove a contradiction.

## 1. Choosing the instances

Write F(d,g)=M(d,d+g). Assume the fixed-ratio cutoff fails. By
[Records, section 2](RECORDS.md) choose 0<e<.01 with
limsup (3d-1-F(d,2d))/d > 2e. Put A=2.4 and B=.3-e.

Minimize F(d,g)-Ad-Bg on the integers 1<=d<=D, 2d<=g<=4d.
As D grows the minimum tends to minus infinity by the diagonal.
Take minimizers with d tending to infinity, writing t=F(d,g).
They have linear individual-testing saving since
d+g-1-t >= 2ed-1. Also 4d-g grows at least linearly. Indeed
at g=4d, counting and Stirling give

    F(d,4d) >= d log2(3125/256) - O(log d),

with log2(3125/256)>3.6 and A+4B<3.6. Restoration increases
cost by at most one per good, proving the distance claim.
Thus for any fixed bound on i and all sufficiently large chosen
instances we have

    F(d-i,g-z) >= t-Ai-Bz,    0<=z<=2i.                    (1)

These endpoints remain inside the minimizing domain. All bounded
offsets below may depend on e.

By (1) and downward transfer F(d-i,g)=t-2i for i=1,2.
Also F(d-1,g-2)=t-2 by integrality since A+2B<3.
Transfer at (d,g-2), which still saves, gives F(d,g-2)=t.
We use the [project paper](../../paper/HHW.typ) for these
ordinary rules and isolated-pair contraction.

## 2. A small forest

At a base (k,G) a list of m positive constraints means k+m
defectives and G goods, with every specified pool containing
at least one defective. For disjoint sizes at least two, the
height is at least F(k,G)+m by requiring disjoint pairs and
contracting. The excess E is the sum of the sizes minus two
per pool.

Start with no constraints. Use disjoint cores of size at least
three, optionally with one positive pair called a link joining
two different cores. Stop immediately at E=3. Thus before the
stop there are at most two cores and if linked they are triples.
Write J for the link count and m for cores plus links. Maintain

    i=T+J,  k=d-i,  G=g-z,  z<=2b,  E>=T-b,
    height <= t-2i-b+m.                                    (2)

Here T counts triple hits, b counts misses. Initially all counters
are zero. The tree may be reoptimized after any restriction.

When linked, fix either link endpoint defective. This removes
its core and the link and gives a disjoint list at base
(d-T,g-z) with m-2 constraints. When unlinked use the unchanged
list there. Thus (2) requires

    F(d-T,g-z) <= t-2T-b.                                  (3)

As long as b<=T, (1) bounds the slack in (3) by

    .4(T-b)-2eb <= .4 E - 2eb.                             (4)

In particular b=T>0 is impossible. The initial query must
contain at least three labels since F(d,g-2)=t. Thereafter
b<T by induction, because each miss raises b by just one.
Before the stop (4) is less than one, so both representative
choices achieve equality in (3). These comparisons will be
needed for bounded indices only, as checked below.

**Root rule.** A next query exists by the positive remaining
lower bound. It cannot touch a link endpoint, since fixing that
endpoint would give a certain hit with the full budget still
required. Nor can it touch a core twice, since we can keep that
core as representative and require the queried pair positive,
again retaining the full lower bound. In the linked case it
cannot touch both cores. Otherwise require the four pairs around
the cycle consisting of the two contacts, the link and the pairs
inside each triple joining its contact to its link endpoint.
The hit is certain. The [cycle bound](VERTICAL_FORESTS.md)
requires at least 1+F(d-T,g-z) further tests (two defectives
removed). This equals the full budget, since m=3 and J=1.
Thus contacts are private and in different components.

**Transitions.** Use [Star lift](STAR_LIFT.md) as in
[Excess induction](EXCESS_INDUCTION.md).

* For a query of size at least three require three selected labels
  to form a positive triple. Merge it through each of its p core
  contacts by Star lift. Each merger removes one defective and
  spends one test, preserving any link. Now m increases by 1-p,
  T and E increase by one, and the budget drops by 1+p.
* For a pair joining two components take the hit and add a link.
  J and m increase by one and the budget drops by one.
* Otherwise take the miss of the singleton or pair. Increment b
  and add the query size to z. At most one core is shortened.
  If a pair results, contract it when isolated, spending one test
  and removing one defective and one constraint. If linked, fix
  its link endpoint defective, deleting that core and the link.
  This last operation decreases J by one and m by two at no extra
  test cost. The other core keeps its endpoint. In each case
  (2) holds and at most one unit of excess is lost.

All restrictions fit because only boundedly many labels are
involved with both counts growing. The first two transitions
must be triple hits. For the second, a miss of size at most two
retains at least a pair and costs at least 1+F(d-1,g-2)=t-1
after the miss, impossible. Thus at (d-2,g) a four-pool or two
triples are tight by F(d-2,g)=t-4.

**Termination and projection.** Before the stop, (4) gives
b<=.4/e and T<=b+2. Each new link except possibly the first
requires a previous miss to remove the old link. Thus all steps
including the first proposed exit use i<=ceil(.4/e)+5, validating
(1) without assuming termination. The bounded counts of triple
hits, misses and link additions rule out infinite play.

At E=3 merge a surviving link with both incident cores by two
Star lifts. This preserves i, E and the budget form while
subtracting two constraints and two defectives (i here denotes
the pre-projection value T+J). The resulting disjoint list has
q pools, of sizes (5), (4,3) or (3,3,3). Since i-b<=E+1=4,
(1) and (2) give

    F(k,G)+q <= height <= F(k,G)+q+1,

using .4(i-b)-2eb<=1.6 and integrality. This conclusion needs
no long vertical equality and permits a one-test gap even when
the first two hits were tight. In fact, with no final link a gap
requires T-b=3 and z=2b. Otherwise .4(T-b)-2eb-B(2b-z)
is less than one, since B>.29. Hence every miss was a pair
shortening a core (E=T-b), and F(d-T+1,G)-F(d-T,G)=3
by (3) with equality just before the last triple hit. Here (1) also gives F(k,G-2)=F(k,G)=h since
.4(T-b)-2eb+2B<2 and z+2<=2T.

In this last case take an optimal root for the disjoint list
in budget h+q+1. The following alternatives illustrate what
remains to analyze.

* If two members of one core are queried and another core
  exists, require the queried pair positive. The hit and pair
  contraction leave a tight list of the other cores at (k,G).
  Shortening and contracting gives a tight triple. Likewise
  three contacts on a lone five-pool give a tight triple by
  requiring those three positive.
* Otherwise a query of size at most two can miss while retaining
  at least two members per core and at least one excess unit.
  Indeed the only remaining double contact is in a five-pool.
  If necessary fix one more outside good to reach G-2 goods.
  The flat cost gives a tight triple there after shortening
  and contraction.
* If three queried labels can be selected with at most one per
  core, take their hit and project as before. This gives excess
  four at (k-1,G) within one extra test since
  .4(T+1-b)-2eb<2.
* This leaves a lone five-pool with exactly two queried members
  and exactly one queried outsider. Its miss gives a tight triple
  if F(k,G-3)=h. Otherwise F(k,G-3)=h-1 by restoration, the
  remaining unclassified case in this split.

These alternatives do not yet give a contradiction.

Run python -B -m unittest test_affine test_two_comparisons.
The checks enumerate the small abstract forest transitions at
sample slopes and test the arithmetic. They do not certify the
general proof.
