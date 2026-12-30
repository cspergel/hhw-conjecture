# Linking two positive triples on the charging path

Unreviewed AI-assisted research draft. This combines the
adversary of [Disjoint returns](DISJOINT_RETURNS.md) with
the fixed-total counting idea of [Cross forests](CROSS_FORESTS.md).
Here the components are pairs of triples. The counting bound
holds at every cut of the very path on which the costs are
charged. No initial batch or bound on the width of a query
is assumed. The asymptotic conjecture remains open.

## 1. Path statement

Let 0<d<n<=3d. In any exact-count tree there is a path
with the following properties. Run the rules below. A triple
opens on a positive test of three ordinary labels, possibly
with extras. It can be linked to another such triple by
a later positive test meeting each in one endpoint. A link
uses up both triples. It starts with five orientations.
Only two kinds of step incur a charge.

* A single live triple meets exactly two ordinary items in
  a test of one of its members, at l=3r+2. Charge one.
* A test mixes a link with other unresolved items and hits
  too few of its remaining orientations. Charge one or two
  as specified in section 3.

Let W be the first count and J the total second charge.
For path length T,

    T >= n-1-W-J.                                              (1)

In particular a tree saving s against n-1 needs W+J>=s
on this path. A return to one member of a live triple
together with just one ordinary item can now be taken
without a charge. Linking two live triples is itself free.

At any prefix of t tests let D be the charge so far, V the
potential below, and N the coefficient in section 4. Then
the worst depth of the tree satisfies

    height >= t + log2 N >= n-1-D + log2 N - V.               (2)

The continuation attaining the counting bound need not be
the adversary's continuation. All prefix quantities in (2)
are simultaneous. For example, if m>=60 untouched links
are live, 2m<=3r<=6m and 3r<=l<=3r+2, a saving s requires

    D + p + log2(4/3) (C + a3) > s + m/20,                    (3)

where p counts slot pairs, C ordinary live triples, and a3
links reduced to three orientations. Thus a large batch
of untouched links in this range needs other costs or groups
already present. No claim that the path must enter the range.

## 2. State and counted family

Keep the state and notation of Disjoint returns, mode 2.
There are l positions with r ones, 0<=r<l<=3r+2. Of these
positions p are slots, each representing a positive pair
with a second defective precisely when the slot is one.
Other positions are ordinary labels. Outside them there
are B binary groups and C ternary groups with one defective
each in the basic family. Keep fixed labels separately.

Also keep disjoint links A. Each is a list of 5, 3 or 2
distinct two-element sets on its original six items. Only
the union of the list is active. Retired labels outside
the union are fixed good. In the basic family choose exactly
one word from each list. The potential is

    V = max(0,min(l-1,floor((l+3r-2)/2))) + p + B + 2C
        + sum_A ceil(log2 |A|).

For counting, keep a **larger** family throughout. Each slot
pair, binary group and ternary group needs only to be positive.
Each link needs only to contain some word of its list on the
active labels. The total is always d including fixed ones.
Equivalently distribute r extra defectives across all groups
and ordinary labels, over their minima. This includes the
basic family since one may distribute r just among the l
positions. This distinction allows an untested companion
to become a slot or ordinary item without introducing a
word that would contradict a past answer.

## 3. Moves, in order

Drop fixed goods. If a fixed defective is queried just take
the hit. When r=0 ordinary items can be dropped as good.
On contact with a slot pair or binary group use that priority
order and the old rule. Fix a queried member defective and
release its partner as ordinary for a slot, or fix the other
member good for a binary group. Each step drops V by one.
When l or r changes later, the old fixed labels stay fixed.

**Links.** If the query touches active link labels, choose
one such link. Split its list into words meeting the query
and words missing it. If every word hits, take a hit without
change. Otherwise, if no other link, ternary group or ordinary
item is touched, take the larger side. In a mixed query take
the hit side, which is nonempty by active membership. From
the chosen side keep three words if possible, otherwise
two or one, retiring unused labels. For one word fix its
two defectives and dissolve the link.

A miss is legitimate even in the larger family since the
new union avoids every queried label and the query is
unmixed. A hit is certified by each retained word. For old
and new list sizes a,b charge

    max(0, ceil(log2 a) - ceil(log2 b) - 1).

Pure tests cost nothing. The charged moves are 5 to 1
(cost two), 5 to 2 and 3 to 1 (cost one). Each original
link costs at most two over its lifetime. A mixed query
touching several links changes just the chosen one.

**Triples.** If at least two members of any one triple are
queried take a hit and keep the two named members as binary,
fixing the third good. Next, with ordinary queried set U
nonempty and l=r+1, take an ordinary hit fixing one of U
defective and remove that position and one unit of r.
These are the common rules of Disjoint returns.

With no triple touched, use the ordinary rules there.
An empty test misses. A singleton misses. At width at least
two with l<=3r make two queried items a slot pair and take
a hit. Otherwise miss a pair or open a triple on three
queried items. All potential drops are at most one.

If two or more triples are touched, choose two and name
them xbc and ytu with x,y queried. Require x OR y to hit
and replace the two triples by the link

    xy, xt, xu, by, cy.

This is exactly the set of one-per-triple choices hitting
x OR y. Its upward closure meets the old requirements and
the new query. The potential changes from four to three
on these labels. Ignore all extras.

There remains just one touched triple xbc with x queried.

* With U empty take a miss, fixing x good and making bc
  binary.
* With U={y} take a miss, fixing x and y good. Replace
  y's position by a slot for bc. Thus l,r stay unchanged,
  p increases by one and C decreases by one. The total is
  preserved because the previous triple minimum becomes
  the pair minimum. The lifted family permits both b and c
  defective. Merely keeping the basic family at every node
  would not justify this move.
* With at least two ordinary items and either l<=3r or
  |U|>=3, take a hit on ordinary items alone. Make a slot
  pair when l<=3r, otherwise open a new triple. The old
  triple is unchanged.
* With two ordinary items and l=3r+1, fix x defective,
  fix c good and release b as an ordinary item. This leaves
  r unchanged and increases l by one. The scalar part of V
  increases by one and C falls by one, for net drop one.
* With two ordinary items and l=3r+2, fix x defective and
  both companions good. Leave the ordinary items alone.
  This drops V by two and incurs the unit charge counted by W.

All releases preserve the earlier lifted restrictions.
In a new group the minimum consumes exactly the number
removed from r plus any old minima it replaces. New positive
requirements suffice regardless of ignored extras. On a
negative answer all queried labels are good in the new family.
Thus the larger families are nested inside the corresponding
real children. No assumption of a uniform posterior is needed.

Initially V=n-1. At a leaf the basic family is a singleton.
Every live group has at least two choices and every slot can
be zero, so the terminal potential vanishes as in Disjoint
returns. Summing gives (1) and t+V>=n-1-D at every prefix.

## 4. Counting on the same path

Use a variable z for extra defectives. For a link A on
active union S put

    H_A(z) = sum z^(|X|-2) over X subset S containing
             at least one word of A, counting X only once.

Write F=3+3z+z^2. The exact size of the retained larger
family is

    N = [z^r] (1+z)^(l-p) (2+z)^(p+B) F^C product_A H_A(z).

No subtraction is needed for fixed labels. For a five-word
link the requirements are precisely positivity on xbc, ytu
and xy. Indeed choose a defective center first, then a
defective in the other triple. Direct enumeration gives

    H(z) = 5+14z+14z^2+6z^3+z^4.

This proves (2) by ordinary binary leaf counting.

For (3), the following coefficient inequality holds for
m>=60 and 2m<=3r<=6m:

    [z^r] (1+z)^(3r) H(z)^m > 2^(3m+3r+m/20).

For 60<=m<=119 check all 7,200 integer cases by raising
the coefficient to the twentieth power. For larger m
split into blocks of size 60 and one final size 60..119.
The allowed integer r ranges add without gaps since
2*60/3 is integral. Multiply the corresponding coefficients,
a lower bound on the convolution. The finite step is
computer checked with exact integers.

Each slot factor dominates 1+z coefficientwise. Keep just
the constant terms of all binary, ternary and reduced link
factors. The scalar part of V is at most 3r on this range.
Subtracting V gives log2 N-V greater than
m/20-p-log2(4/3)(C+a3). Apply (2) to obtain (3).

## 5. Recovering charges at earlier wide returns

At the same cut, choose w of the W returns. Name the
opened triple xbc and the two ordinary items y,z' at the
return. Use these sufficient conditions for each choice.

* After the return and through the cut no test uses x.
* No negative answer through the cut uses b,c,y or z'.
* There are at least 2w ordinary positions at the cut
  (l-p >= 2w), counted once for the whole selection.

No disjointness of the outside labels y,z' is required
across returns. They need not still be ordinary. The opened
triples are disjoint because these moves fix their members
permanently. The rules certify every prior hit
independently of the ordinary positions then available.
While the triple is live, hits other than its opening are
certified by other labels if the triple is left unchanged.
Thus for each selected return one may undo its three fixed
labels and impose just

    x OR b OR c,    x OR y OR z'.

All other retained requirements still certify their answers.
When an outside label is part of a later selected triple,
keep its occurrence in the earlier clause. A fixed outside
label may simply keep its fixed value. No earlier negative
can be violated on the restored triples. This argument is
at the cut only and does not change the adversary's path.

One can lower bound the count by replacing all 2w outside
occurrences by distinct ordinary positions. Keep one
occurrence for each already used ordinary position and
move every other occurrence to an unused ordinary position
v. For a single move from u to v, inject assignments of the
new system into those of the old. An assignment failing
the old clause has u good and v defective. Swap their bits.
The old clause now holds and every other requirement is
preserved since raising u preserves positive constraints
and v had no other use. For a fixed good u, first relax its
fixed status, which is allowed because no negative used u.
Equivalently put all such outside labels into the free
population before splitting, and fix the additional ones
good after all moves. Fixed defectives can never cause
failure of an old clause. The swapped image violates the
new clause, making the map injective. In particular any
incidences of u inside current groups or restored triples
are harmless. Group membership in the lifted count means
positive constraints with a common total, not an additional
fixed per-group upper bound.

The polynomial for each now separate five-item component,
dividing out its one minimum defective, is

    K = (1+z)^4 + z(2+z)^2 = 1+8z+10z^2+5z^3+z^4.

The terms correspond to x defective and good. Thus in
section 4's count one can replace (1+z)^(l-p) by
(1+z)^(l-p-2w) K^w as a lower bound for the actual cut
family. The minimum contribution of each component replaces
the old fixed defective without changing r.

Put q=m+w. When q>=60, 2q<=3r<=6q and 3r<=l<=3r+2,
the stronger version of (3) is

    D - w + p + log2(4/3) (C + a3) > s + q/20.              (4)

Indeed use the same constant terms as before, and bound
the remaining product using

    [z^r] (1+z)^(3r-2w) H^m K^w > 2^(3m+w+3r+q/20).

For 60<=q<=119 the exact check covers 675,580 choices
of q,m,r including m=0. For larger q split into blocks
as before, distributing the m links arbitrarily within
the block sizes and distributing r independently over
their integer ranges. Nonnegative convolution proves the
bound. This accounts for the w earlier charges in full.

## 6. Examples and limits

Take n=603 and d=201. On the path open one slot on a pair
hit, then redeem it with a singleton hit. Now l=602,r=200.
Open 120 disjoint triples with hits, then link them in
60 disjoint pairs by querying one member of each. At this
182-test cut l=242,r=80. The basic count is
5^60 binom(242,80), giving only 539 tests after rounding
up and adding the prefix. The larger count is
[z^80](1+z)^242 H(z)^60 and forces at least 611 tests.
The individual upper bound is 602. This rules out that
opening, with no claim of a lower bound of 611 for M(201,603).

For an example with no links, take n=363 and d=121.
Open and redeem one pair as above. Then open 60 disjoint
triples, each followed immediately by a W hit on x and the
same two ordinary outside items. Use no other items in the
queries. Now l=182, r=60, t=122. Splitting the shared
outside labels gives [z^60] (1+z)^62 K^60, forcing at
least 370 tests after adding the prefix. Individual testing
uses at most 362. Thus rapid returns alone need not evade
the count.

A strategy can spend charges by returning quickly, before
many links coexist. Later negative answers can remove many of
the witnesses needed to apply (4). Neither (1) nor (3) currently excludes
linear savings in general.

Run python -B -m unittest test_linked_path test_mixed_window test_disjoint_returns.
The new tests enumerate lifted families for the earlier
small state suite, add link states and mixed contacts, check
containment, prices and counts, and certify the window and
example. General path reasoning is by hand, not Lean.
