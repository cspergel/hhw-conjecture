# Overlapping triples and quartets at a path endpoint

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. See [exact checks](test_overlap_return.py). Use the representation
and cutoff of [Branches](BRANCHES.md).

## Result

Start at either endpoint of an isolated ordinary positive pair path
on n>=2 labels. Test the endpoint with two or three free labels.
The [one-test obstruction](PATH_SURGERY.md) for disjoint paths and
packets does not apply when the hit is kept as a positive triple
or quartet overlapping the path at its endpoint.

The following two options cost **at most .999 per test** in the
comparison recursion. This is a coefficient bound, not a bound on
the number of tests used by a real algorithm.

1. On hit append the tested set as a clause, with a special alternative
   at length three. The next test may use any of the newest private
   labels with two or three more free labels. Repeat this rule
   arbitrarily often. A miss on a quartet tip shortens its clause
   to a triple and allows another return. A miss on a triple tip
   ends this rule. One can leave the representation at any time
   without an extra factor. No future contact is required.
2. Alternatively, if the physical hit child immediately tests a
   nonempty subset of the opening query with one to three other
   free labels and nothing else, pay for both steps together.
   This includes a single new label meeting **one** further free
   label, or a return to the original endpoint. This option returns
   to ordinary pricing at its exits.

The first statement concerns extensions at the newest clause, not
arbitrary branching off the growing component. Both use the usual
fixed and booked priorities. Other components may be left unchanged.
Do not combine two menus on the same physical step.

## Ordinary reserve on a chain of wide clauses

Write L=2.091, R=1.0224, D=1.017, x=y³, u=1+x, w=Ly.
All labels of the growing component become ordinary. Keep every
positive constraint. Use the original path P_n and its D_n on
entry. After a raw hit we have an initial path followed by a sequence
of clauses of size 3 or 4, each meeting the preceding part at just
one vertex. The next extension uses a newly added vertex. Call
the original endpoint the root.

For any nonempty sequence of these wide clauses the ordinary reserve
J is exactly one. Recall that J maximizes the product of path factors
after partial assignment, discounted by R per assigned bit. A
nontrivial factor needs a component with at least four pair edges.

Assign p original and q added vertices. At most p+1 residual
components containing original vertices can contribute factors,
at most p if the root was assigned. Every wide clause that becomes
a pair needs an assignment in that clause. There are at most 2q
such pairs plus one if the root was assigned. Hence components
without original vertices can contribute at most floor((2q+1)/4)
factors. If the root is unassigned and q>0 use floor(2q/4)<=q-1.
If it is unassigned and q=0 its component still has a wide clause
and contributes no factor. In all cases the product is bounded by
D^(p+q), proving the claim since D<R. If a terminal triple has
already shortened to a pair, allow one more pair in this count.
Then at most p+q+1 factors suffice, giving J<=D.

For the two-test option there can instead be two overlapping
clauses meeting in several labels or both at the root. Components
without original vertices then have at most two edges, so none
can contribute a factor. The same root argument gives J=1 on
a double hit. After a second miss there is just the shortened
opening clause and J<=D.

## Sequential comparison

Represent the added clauses by digits 2 and 3 counting newly added
labels. For a currently chosen tip let V count words by x and Z
count those with that tip good. Before the first extension

    V=P_n,   Z=x P_(n-2).

Appending g new labels and requiring a hit replaces these by

    V'=u^g V-Z,   Z'=u^(g-1) V-Z.

The new good count concerns any one new label. The formula keeps
the shared old bit exactly, even when its conditional distribution
depends on distant constraints.

Keep a scalar s in [1,1.082] dividing the ordinary word weight
in place of J on the active component. Initially s=1 in the
table, using the actual D_n>=1 in the denominator. The table
has 91 keys.

* With fewer than four appended clauses use the initial path size
  capped at 6 followed by the digits. There are 5(1+2+4+8) keys.
* Otherwise use * and only the last four digits, giving 16 keys.
  Older clauses remain in the word count.

Rows in test_overlap_return.py give s in millionths, then integer
miss and hit weights a,b for g=2 and g=3 scaled by 100000. Append
g on a hit and update the key. On a miss remove all tested goods.
At the initial path also fix the neighbor defective and exit.
At a terminal quartet change the last digit from 3 to 2 and stay
active. At a terminal triple exit, leaving the residual pair.
Write s_m for the updated price on a continuing miss or the upper
bound D on exit, and s_h for the updated hit price. Check

    L [a R^e Z + b R^(-g) (u^g V-Z)] >= 100000 w^g V,
    a s_m + b s_h <= 99900 s,

where e=2 initially and 1 subsequently. Thus actual coefficients
a s_m/(100000 s), b s_h/(100000 s) suffice. Free release to ordinary
pricing follows from J=1 on each active wide chain. On the original
path without any wide clause there is no change of representation.

For the initial length three and g=2 replace the zero placeholders
by three actions. Denote the path by abc, testing a with the two
fresh labels. With T=7.15 y⁴ check

    L [384 R³ xw + 110 R^(-2)(u² P_3-xu) + 505 R³ xw T]
        >= 1000 P_3 w².

On miss fix b defective and return c as a slot. The middle term
appends the triple normally, entering key 32 at price one. The last
term fixes b defective, frees c and keeps the tested triple as
an isolated T packet. The first and last exits end this rule.

### Why the finite check works at every length

For a capped initial path freeze all but the seven vertices nearest
the extension if the path exceeds seven. Its farthest retained vertex
is forced defective or unrestricted, giving effective length six
or seven after removing a common monomial. For a star key freeze
everything before the last four clauses except their first joining
vertex. That vertex is either unrestricted, giving (V,Z)=(u,1),
or forced defective, giving (1,0) after canceling x. Then apply the
four digit updates. These are checks on ordinary polynomials before
conditioning on the total count. In each fiber the same coefficients
are used. The price transition depends on the actual key alone,
not the boundary bit. Thus the [finite multiplier](FINITE_KERNEL.md)
only needs a fixed list. The test also compares the update to direct
word enumeration for one and two extensions on sizes 2 through 4.

## Immediate return including just one new free label

Start on the original path and write f=2 or 3 for the number of
new labels on the opening. On its hit child suppose the next test
uses g=1,2,3 further free labels and some of the opening labels.

* If it includes the old endpoint, select that endpoint and one
  new free label, using r=0 and g=1 in the table.
* Otherwise if it includes two or more opening free labels select
  two of those and one new free label, using r=2 and g=1.
* Otherwise use r=1 and the actual g.

In the first two cases every second answer used is a hit on the
selected subset, so all unselected padding can be ignored. Put

    M = u^f V-Z,
    U = (u^f-1) Z       for r=0,
    U = u^(f-r) V-Z     otherwise.

M counts opening hits. U is the part that misses the reused labels.
The three exits are opening miss fixing the neighbor defective,
hit then miss removing all newly known goods, and hit then hit
keeping the two selected clauses. For the second exit keep any
resulting unit as a clause. Put e=max(1,r).

The ten rows at the end of the table give integers a,b,c satisfying

    L [a R² Z w^g + b L R^(e-f) U
       + c L R^(-f-g) (u^g M-U)] >= 1000 w^(f+g) V,
    D(a+b)+c <= 1000 (.999)².

The factor w^g on the first exit leaves the would-be second fresh
labels untouched. The other two exits spend two real tests. Use
coefficients Da,Db,c divided by 1000. Check lengths two and three.
The gap is linear in V,Z and inherits the positive path recurrence,
so the same kernel checks cover all longer paths. The menu bound
is enough to charge .999 per consumed test even on the shorter exit.

## Research connections and limitations

The [progression trace, especially pages 29 and 36](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf)
and the [active layer section](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/06-active.tex)
suggested separating the exact old constraints from the limited
information needed to update a local price. The
[tree capacity paper](https://github.com/openai/math/blob/main/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/build/main.tex)
suggested looking for a strict saving in the recursion. These are
analogies. No result from those manuscripts is assumed.

The .999 bound is before the common 1+O(m^(-2)) multiplier loss.
For a policy using these moves at least K times in consumed tests on
every surviving history, their contribution to the previous upper
bound on log_L cost is at most K log_L(.999), up to the existing
global error. This alone gives no control of uncovered queries.
In particular we do not handle arbitrary returns to older clauses,
unbounded sequences mixing one-new-label extensions with wider
ones, or all queries between growing components.

Run python -B -m unittest test_overlap_return test_path_surgery
test_branches test_path_chains on one line. The tests certify the
finite calculations. The reductions and global argument have not
been formally verified.
