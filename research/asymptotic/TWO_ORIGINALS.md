# Testing two original positions

Unreviewed AI-assisted research draft. Use the policy of
[Double trigger](DOUBLE_TRIGGER.md) with the price changes
below. This removes a further pair type and gives explicit
costs per remaining test. The asymptotic question is open.

## 1. Bound

Use the initial hypotheses and counts of [Two partners](TWO_PARTNERS.md).
With the adjusted policy, minimum height is at least

    H(Y) + I W + E[.0003 N + .28 D + P - sum of costs]
      - O(n^(2/3)).

Here N counts opening attempts, D unpadded openings, and P
the ordinary assigned-only contributions as before. Use the
following costs once per actual remaining test. Ordinary
waiting groups have one original x and two companions b,c,
triggered by x OR y. Primes denote another such group. Pads
t,u are assigned and not partners of any waiting or double
group. The symbol b can be either companion.

| Query | Cost |
|---|---:|
| x | .077 |
| x,t | .106 |
| b,t | .151 |
| b,t,u | .054 |
| b,b' | .140 |
| x,b' | .040 |

In particular **x,x' costs zero**. There is no charge in this
list for a query touching a double group or its partner, for
the b,y query, or for a fresh group. As before known hits
are processed separately. Each charged query retires all its
tested ordinary groups. One also has the alternative of a
publicly chosen silent retirement for a remaining ordinary
group using its old private status, now paying .215 at A and
earning .030 at F. In that case keep the query pending and
apply the rules again. Never take a retrospective minimum
of costs from different policies or choices.

## 2. Prices

Change only the two ordinary waiting entries. Use target
1.335 and debt 2.78 at A, and target 1.42 and debt 1.452
at F. In local formulas write

    M=1+z, L=1+M, V=M^2, U=V+L,
    A=2^2.78 z^.335, B=2^1.452 z^.42,
    D=B+z A, G=V+z U, H=M+z L.

D in these formulas is a mass, not the opening count.
For silent retirement assign A uniformly at each weight
with weight probabilities .705,.255,.04. For F assign x
defective and use independent .21 companions. Use the same
F law without counting a gain for mandatory retirements.
Double groups keep their prices. The test below repeats
the prior inequalities with these new ordinary inputs and
outputs. The prior constants for optional refinements such
as released pairs are not assumed.

## 3. Rows

For x,x' on a miss each old partner must be defective.
Project both isolated remaining pairs. A forced selection
has no missed words. Thus the rows of Two partners are

    (A^2,U^2-L^2,4V), (A B,U V,0), (B^2,V^2,0).

Keep both partner values, using one prediction across these
rows. For the companion singleton use the choice of projection
of Singleton projection, and for fresh pairs the projection
of just the fresh group of Fresh return. In both cases only
a gain of .0003 is checked here. No gain is required in the
bound.

For the singleton x redraw y. Assign directly on a hit and
project the isolated pair on a miss. The rows are

    (A,V,2M), (D,V M,2z M).

For x,t hold y fixed and redraw t. Use (M A,M U-L,2M)
if y is defective and t optional, and the two pure hit rows
(A,U,0),(B,V,0) elsewhere. For b,t and b,t,u use w=M
and V respectively. Redraw y and all pads, using

    (A w,U w-L,r), (D w,G w-H,s)

and both pure hit rows. Take (r,s)=(L,H) to assign directly,
or (2M,2z L) to project the private endpoint c of the
remaining x,c pair. These are alternatives before seeing
private information. If the all-good partner and pad pattern
is possible, all patterns occur. Otherwise the pads can
all be good only at y defective. In this case bundle all
patterns there. Any unbundled patterns hit the padding.

For b,b' or x,b' redraw both partners. For each of the two
groups take (price,full,miss,projected miss) equal to

    (A,U,L,2M)           at partner defective,
    (B,V,M,2z)           at partner good for a companion,
    (B,V,0,0)            at partner good for an original.

Take the product of prices for the input and the product
of fulls less the product of misses for the hit. For the
negative output independently select which remaining pairs
to project and multiply the corresponding entries. This
selection is common across the five possible nonempty
increasing families on the partners. Sum rows with a
factor z per defective partner inside each family, cancelling
common powers. This includes the correlated case in which
only 00 is excluded. Both projection decisions on a miss
use the whole logical family, not a privately selected
value of either partner.

## 4. Verification

Run python -B -m unittest test_two_originals test_two_partners
test_double_trigger. The older table generators take optional
prices and keep their original defaults. The new test
checks all three sets of tables with one prediction per
query type across both endpoints at spacing 1/128 on
[-24,4] in log2 odds. The low and high tables of Double
trigger meet at -336/128 with both checked there.

Use the same positive polynomial and log convexity proof.
The maximum output exponent width is eight for Double
trigger and at most six in the other rows. The respective
chord factors are below 1.00024 and 1.00014. Thus 1.00065
suffices for no loss on Double trigger, and 1.0009 on
Two partners covers .0003 bits. In the new rows multiply
the required ratio by 1.0003 before checking, covering
interpolation and power errors. On the tails use the
previous direct assignments. Both ordinary prices remain
under 1/8 on the low tail and under 8 sqrt(z) on the high
tail, and the full mass ratios there are at least eight.
For the new pairs use equal predictions and full assignment
on the tails. As before all changes of target are bounded
with strict interior margins and the public mean transfer
applies. These tests check local inequalities and retirement
scores. They do not establish that the remaining costs are
paid globally.
