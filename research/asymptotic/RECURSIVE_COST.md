# Recursive cost with a test factor above two

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
See [exact local checks](test_recursive_cost.py). This is a separate
policy from [One queue](ONE_QUEUE.md). Its constants must be used
together.

## 1. A necessary exponential growth condition

Suppose 0 < d < n <= 3d and a correct tree has worst depth
H=n-S <= n-2. Write G=S+(3d-n)/2. Set

    L=2.091, R=1.0224, y>0, x=y³, u=1+x, w=Ly, T=7.25 y⁴.

Use the initial reduction in [Gaussian slots](GAUSSIAN_SLOTS.md).
On its scored subtree evaluate the following recursion. A state includes
the current representation of the constraints. At a surviving cutoff
node set C=1. At an impossible node set C=0. Otherwise set

    C = min over eligible menus of sum_i c_i C_i.

A menu specifies comparison actions i, weights c_i >= 0 and their
successor states, including which queries they consume. Only the
menus below are meant. In particular there is no option to stop
at cost one above cutoff. Two actions can use the same physical
answer. The test factor L is already accounted for separately,
so c_i need not sum to one.

Then, with a uniform constant,

    log_L C(entry) >= G - O(n^(1/3)).                       (1)

This is a necessary condition for the alleged tree, not a bound
on the cost of all trees in the opposite direction. An upper bound
log C = o(n) for an eligible policy on all such trees would settle
the asymptotic question. Knowing that one continuation is cheap
does not suffice. The recursion combines the costs of the children
before selecting the representation.

The larger L works because the initial phase has no ordinary old
words to count, whereas at the end a binary subtree of height h has
at most 2^h <= L^h leaves. The extra room pays for uncertainty in
old-only tests. The price R discounts each ordinary old bit, so that
fixing one can pay for many returns to the same anchor. Creating
such bits has a real cost.

## 2. State and exact-count argument

Keep fixed labels, s slots including b booked pair slots, t isolated
positive triples priced T, ordinary old bits with increasing positive
clauses, and isolated raw positive packets of sizes 2,3,4. Only
ordinary bits can share clauses. Packets and T triples have no
outside constraints. For r ordinary bits count their actual words
at price R^(-r) x^(number defective). A raw packet of size k uses
its actual words at price P_k=u^k-1 without the discount. A label
fixed by an action can leave the ordinary set by substituting its
value in all clauses. It is also permissible to retain a forced
defective as an ordinary unit clause. When an old bit leaves, include
its defect in the fixed count. All misses remove the tested goods
unless specified as a mere partition.

Write Y for an ordinary word together with raw packet words and
q=d minus fixed defects, b and the weight of Y. Take the common
multiplier of [Finite weight](FINITE_KERNEL.md) in the variable y
with m=ceil(n^(1/3)), degree N=O(m), translated and scaled to peak
at 1 in value at the initial index (0 or 1). Set

    W = L^(s+b) 7.25^t R^(-r) sum_Y K[3q- s - 4t].

Stop at first s+t <= N+40. The center s/3+4t/3 has both margins
at least (s+t)/3 in [t,s+3t]. The supported offset is at most
(N+1)/3. All actions here remove fewer than 20 size units, so there
is strict interiority above cutoff and on crossing. Check only at
the endpoints of a menu, using its actual one, two or three queries.
All intervening answers are imposed by the exit. Every interior
count lifts in multiple ways by the slot and triple argument of
Finite weight. Thus a positive-weight node cannot be a leaf before
cutoff. Entry already below cutoff uses the original feasibility.
Each contributing Y at cutoff gives a distinct completion. Therefore

    W_stop <= L^O(m) 2^(H-elapsed) <= L^(O(m)+H-elapsed).

For each menu the checks have the form

    parent <= sum_i c_i L^k_i child_i

on the positive axis, where k_i is the number of real queries used.
Use actual bounded polynomials before canceling factors. The finite
multiplier gives the same inequality on W with a common factor
1+O(m^(-2)) on the right. Pure partitions on unbounded old sets
are exact. In a partition after a bounded conversion, first sum
the raw answers exactly, then apply the bounded comparison.
Freeze any other bits, including extra old padding, before summing.
There is only a finite menu list and a bounded number of selected
labels per polynomial.

By backwards induction W at entry is at most
L^(H-entry_time+O(m)) C(entry), since the accumulated relative
error is exp(O(n/m²)). Entry has log_L W=s+b and
entry_time+s+b >= n+floor((3d-n)/2). This proves (1).
Equivalently one can keep the sharper leaf cost
(2/L)^(H-elapsed) in the recursion, with the same proof.

## 3. Basic menus

Use the old fixed and booking priorities. A forced test with unchanged
state costs 1/L. On a tested booked endpoint force it defective and
release its mate as a slot, ignoring padding. The price Lxw becomes
xw, so the coefficient is one. Ignore fixed goods throughout. The
following rules give the remaining coverage.

* On ordinary bits alone partition by the real answer with coefficient
  1/L each. Keep the words or remove fixed bits. The sum is 2/L < 1.
* A free singleton has hit weight 1/3. A free pair has hit weight
  1/2 and is booked on hit. On three free bits take hit weight 3/4
  and defer as T. The complementary weights give misses. Check

      L(2+x) >= 3w,  L(1+Lxw) >= 2w²,  L(1+3T) >= 4w³.

  The middle difference is L(1-Ly²)². With at least four free bits
  force any selected four positive, ignoring padding, and reserve a
  raw packet. This uses L P_4 >= w⁴.
* On a singleton in T force a miss, booking the remaining pair
  by L²xw >= T. For a raw packet singleton partition exactly.
  On a hit the other k-1 bits become ordinary, costing coefficient
  R^(k-1)/L. On a miss keep a packet of size k-1, fixing a singleton
  defective when necessary, at coefficient 1/L. The sum is at most
  (1+R³)/L < 1.
* With at least five raw packets touched force a hit on one queried
  member from each of five. Release these packets to ordinary words,
  retaining their clauses and the selected hit. On product weights
  the fraction hit is at least 1-(3/4)^5 since each selected bit is
  defective with probability at least 1/4. The cost is at most
  R^20 / [L(1-(3/4)^5)] < 1.

### General fallback

After the four-free priority, if at least five packets or T triples
combined are touched, use the preceding five-group action, converting
each selected T to its raw triple first. Otherwise convert every
touched packet, T and free bit to ordinary bits and partition the
whole query. The total coefficient sum is at most eight. Indeed a
packet conversion costs at most R⁴, a T conversion at most 1.5 by
1.5 P_3 >= R³ T, and a free bit at most 1.14 by 1.14u >= Rw.
The two respective upper bounds are

    1.5^5 / [L(1-(3/4)^5)],       (2/L) 1.5^4 1.14^3.

For the first bound the 1.5 includes the ordinary discount of each
selected group. Use the corresponding coefficient, or half the second
bound on each answer. The fallback ensures coverage, not contraction.

### Ordinary mixed transfers

With f free bits and ordinary bits only, use the largest applicable
j in the table, selecting j tested old bits. Release the fresh bits
to ordinary on hit. On miss remove the selected old and fresh goods
and impose any old padding as good. The columns a,b are miss and hit
coefficients in thousandths.

| j | f | a | b | sum |
|---:|---:|---:|---:|---:|
| 1 | 1 | 488 | 570 | 1058 |
| 2 | 1 | 393 | 618 | 1011 |
| 3 | 1 | 340 | 630 | 970 |
| 1 | 2 | 325 | 778 | 1103 |
| 2 | 2 | 223 | 777 | 1000 |
| 1 | 3 | 101 | 945 | 1046 |
| 2 | 3 | 40 | 900 | 940 |

On the unrestricted cube and on a forced hit, respectively, check

    L[a R^(j+f) + b P_(j+f)] >= 1000 R^f u^j w^f,
    L b u^f >= 1000 R^f w^f.

If an old padding bit is defective the second check applies directly.
Otherwise the first check applies when all selected old bits can be
good, since the remaining family is increasing. Nothing requires
independence of the actual exterior.

## 4. Reusable two- and three-test menus

Inspect the actual query on a hit before choosing the first answer.
These are prospective blocks. Do not apply another rule midway.
Use the indicated reduced labels, ignoring only previously fixed
goods unless a forced hit explicitly ignores padding.

### One fresh b, then b by itself

Write V,Z for the old mass with a nonempty and empty set of tested
anchors, respectively, omitting the common ordinary discount. Use
three exits. Miss the opening, hit then fix b defective, or hit then
fix b good and retain a positive constraint on the anchors. Check

    a Z + L [p x(V+Z) + c V] >= y(V+Z).                  (2)

* On one ordinary anchor fix it good on the miss and defective on
  the last exit. Use a=.46105, p=1/3 and c=a/L. Actual coefficients
  are a/R,p,c/R since the anchor disappears on two exits. Their
  sum is below one. With y=x^(1/3), the maximum of y-Lx/3 is
  2/(3 sqrt(L)), below a. This proves (2) both on V=x,Z=1
  and on V=1,Z=0. In particular the middle exit can reuse the
  **same** old anchor any number of times without a new charge.
* On two ordinary anchors use .358,.076,.566 directly. Drop any
  benefit from removing fixed bits on the opening miss. Use
  V=P_2,Z=1 or V=1,Z=0.
* For one member of a raw packet of size k, take a=0,p=.064,c=.855.
  Use V=x u^(k-1), V+Z=P_k. On the last exit release the other
  k-1 bits as ordinary. The sum .064+.855 R^(k-1) is below one.
* For a T member take just the last exit, forcing the member
  defective and releasing the other two slots free. This uses
  L² x w² >= T w.

### A return covering the anchors

If the hit child tests all the old anchors, possibly with padding,
on the first hit require those anchors positive, leaving b free.
The next answer is forced. For one or two ordinary anchors use
.544 on opening miss and .829/L on the two hits. Check
.544 Z + .829 w V >= y(V+Z). On a packet member use the two
hits alone, fixing the member defective and releasing the others
as ordinary, since L² V >= R^(k-1) P_k. On T take half opening
miss (book the other two) and half two hits (release the other
two free). This uses L²x(1+w²) >= 2T.

### One ordinary anchor and f=2 or 3 free bits

If the hit child tests one of these free bits alone, take either
an opening miss or a hit then miss. The latter leaves the other
f-1 free bits as ordinary with the residual positive clause.
For f=2 use .25,.75 and for f=3 use .15,.85. The unrestricted
and forced checks with these weights a,b are

    La R^f + L²b P_f >= R^(f-1) w^f u,
    L²b u^(f-1) >= R^(f-1) w^f.

### A mixed pair followed by a larger satellite test

Open on ordinary a and fresh b. The hit child tests b with e new
ordinary companions and h new free ones, without a. The columns
are coefficients for opening miss, two hits, hit then miss in
thousandths. Release all new bits raw to ordinary on two hits.
On hit then miss fix a defective and remove the tested goods.
On opening miss leave all companions unchanged.

| e | h | miss | two hits | hit then miss |
|---:|---:|---:|---:|---:|
| 1 | 0 | 440 | 375 | 185 |
| 0 | 2 | 370 | 580 | 50 |
| 1 | 1 | 400 | 480 | 120 |
| 0 | 3 | 430 | 570 | 0 |
| 0 | 1 | 402 | 467 | 145 |

On the fourth row one can ignore extra padding on the forced
second hit. The last row costs 1.014. When the next test on the
double hit is ordinary-only, include its partition and the cost
falls to .402+.467(2/L)+.145 < 1.

For a frozen increasing family on a and the e companions let U be
its mass, Z the part with a good, and V the part with only a
defective. For table entries i,j,k the polynomial check is

    i R^(2+h) Z w^h + L j [(uU-Z)u^h-V] + L k R^(e+h+2)V
        >= 1000 R^(1+h) U y w^h.

The terms include removing a on opening miss and e+1 old bits
on hit then miss. If instead the first three queries on successive
hits are ab, bc, cd with b,c,d fresh at entry, take hit, hit, miss.
Fix b defective and c,d good. The equality L³x=w³ leaves a unchanged.

## 5. A sharper bound for a suffix with arbitrary positive clauses

Here is a separate option for a terminal region in which the
ordinary labels undergo just the repeated one-anchor, one-fresh,
fresh-singleton blocks of (2). Fixed responses and independent
moves leaving this ordinary system unchanged and costing at most
one may interleave between blocks. Stop at the usual cutoff.
No new clauses may be added to the system in this estimate.
The optional switch is made only once, before entering this region.

Keep an ordinary hypergraph of positive clauses, propagating
forced defectives and removing fixed labels. Edges have size at
least two. Let d_v count incident edges. Use

    Phi = number of vertices isolated or incident to an edge of size >=3
          + 4 sum_v max(0,d_v-2).

In this suffix use raw word weights times R^(-Phi) instead of
R^(-r). The terminal estimate still holds. Entering from the
ordinary convention costs at most R^(Phi-r), by the exact change
of prefactor. One can always stay with the old convention instead.
In a graph of maximum degree two, Phi is just the number of isolated
vertices. Hence an arbitrary number of returns on paths and cycles
needs **no** initial discount on those nonisolated labels.

For (2) at vertex a, the middle exit leaves Phi unchanged. Let
M,D denote its changes on opening miss and hit then miss. Their
coefficients must now be multiplied by R^M and R^D respectively.
The former deletes a and its pair neighbors, since each is forced
defective. Satisfied clauses disappear and other clauses lose a.
The latter deletes a and all its incident clauses.

Use these rules in order.

1. With a degree-one pair neighbor take a zero miss coefficient,
   p=.32/L, c=1.062/L in (2). A free neighbor when the anchor is
   defective gives Z/(V/x) <= x/u. Check at V=xu,Z=x and Z=0.
   There are at most d_a newly isolated vertices on the last exit,
   offset by the high-degree term at a, so D<=2.
2. Otherwise if d_a>=3 or some pair neighbor has degree >=3,
   then M<=0,D<=-4. Use the unrestricted coefficients of section
   4 before the discount. Their adjusted sum is at most
   .46105+1/3+(.46105/L)R^(-4) < 1.
3. Otherwise with a pair neighbor it has degree two. The one-blocker
   argument of [Support packing](SUPPORT_PACKING.md) gives
   Z/(V/x) <= u/(u+1). Use V=x(u+1), Z=u and the forced endpoint.
   Take .318,.154/L,1.2016/L. Here M<=2 and D<=0, giving sum
   at most .318 R² + 1.3556/L < 1.
4. Without a pair neighbor the removed vertex was isolated or
   marked by a wide edge. Both changes are <=-1. Use the ordinary
   coefficients before discount.

To verify the change bounds, only a vertex previously unmarked by
wide edges and nonisolated can add a new unit to the first count.
It can do so only by losing all its pair neighbors. On the last
exit these are just degree-one neighbors of a. If there are none,
a high degree at a or at a pair neighbor saves at least four units.
On opening miss a newly counted vertex must have been paired to a
removed pair neighbor v of a, so there are at most d_v-1 candidates
per v. After subtracting at least 4 max(0,d_v-2) per removed v,
its net contribution is at most one, and at most -2 for d_v>=3.
Subtract also 4 max(0,d_a-2). This proves the bounds even if several
neighbors share the same potential isolate. Shortening a wide edge
never newly marks an existing vertex. Keep incidence multiplicities
if shortening makes duplicate edges.

The suffix condition matters. Reintroducing clauses can rebuild
the potential, and one cannot reclaim the same discount twice.

## 6. From recursion to a frequency obstruction

Fix any policy choosing eligible menus throughout, not necessarily
the minimizing one. For each node with W>0 put Z=sum_i c_i L^k_i W_i.
Sample a comparison action with probability q_i=c_i L^k_i W_i/Z.
Only supported children are sampled. Put s=sum_i c_i and p_i=c_i/s,
normalizing **before** removing impossible branches. These p_i
refer to actions, including distinct restrictions on one answer.

On every sampled path the product of c_i/q_i telescopes up to
the local comparison slack since c_i/q_i=Z/(L^k_i W_i). Thus

    G - O(n^(1/3)) <= E sum_nodes [log_L s - D_L(q || p)].

D_L is relative entropy in base L. This follows directly by taking
conditional expectations. The same inequality follows by the
finite log-sum variational formula using a tilted path law. The
displayed choice needs only the one-step comparison weights.

In particular let F count uses of the general fallback, M count
the raw mixed rows or satellite blocks whose coefficient sum exceeds
one, and E count ordinary-only partitions outside longer blocks.
Use the basic representation without the optional suffix switch.
A necessary inequality is

    G - O(n^(1/3)) <= E_law [F log_L 8 + M log_L 1.103
                             - E log_L(L/2) - sum D_L(q || p)].

Consequently any fixed ratio gap below three forces linear expected
use of the two costly categories, even when all eligible cheap
blocks are used first. Repeated immediate singleton returns alone
cannot provide that growth. A sufficient remaining target is to
bound the right side by o(n) for one policy on every alleged tree.
For example a tree whose scored region can be processed entirely
by menus of sum at most one must have G=O(n^(1/3)). This includes
arbitrary interleaving of free-only tests, ordinary-only tests,
packet singletons, and exact mixed pairs whose hit child either
covers the original anchor or asks the satellite alone. Here
ordinary-only excludes packets, T and free slots. This restricted
result still allows arbitrary adaptive choices between blocks.
The current argument does not control all interactions among the
packets or all the remaining mixed openings.

## 7. Verification and context

Run python -B -m unittest test_recursive_cost test_fractional_pruning
test_support_packing test_one_queue on one line. The checks include
rational polynomial comparisons, numerical cost inequalities and
the inventory changes on every simple positive hypergraph on four
vertices without singleton edges and every simple graph on five.
They do not machine-check the general proof.

The recursion extends [Fractional pruning](FRACTIONAL_PRUNING.md).
Useful analogies were [risk-sensitive recursion](https://arxiv.org/abs/1604.01896)
and [degree-dependent measures](https://web.cs.dal.ca/~nzeh/Teaching/4113/book/measure_and_conquer/mis.html).
The comparisons, inventory and path identity above are derived
directly here.
