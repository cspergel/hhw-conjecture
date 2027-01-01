# Rational weights for mixed pairs

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
We extend [A finite weight for the exact count](FINITE_KERNEL.md).
The old and fresh endpoints of a positive mixed test can now wait
through unrelated queries and meet other such pairs. The old endpoint
keeps all its earlier constraints. This is different from deleting
it to make a booked pair.

## 1. Result

Use the assumptions and notation of the finite weight note, including
the initial phase. At every nonprivate mixed pair test (one ordinary
old a and one fresh b) choose one of the following rules before
choosing the answer. Choices of rule can be made adaptively.

* Ordinary. Pay .147 bits on a miss as before.
* Delayed. Available whenever fewer than L=ceil(n^(1/3)) mixed pairs
  are waiting. Pay .043 bits on an opening miss. On a hit keep the
  mixed pair waiting. Its only possible later charge is .091 bits
  if resolved by testing b alone, either answer. Thus each use costs
  at most .091 bits. There is no waiting time limit.
* Direct. When the hit child has a suitable next query, use section 5.
  Only an opening miss can cost anything, from zero to .133 bits.

There exists a feasible prefix with

    S + D/2 + .048 W + .34 B2 + .02 B3 + .21 U
        <= total charges above + .034 J1 + .091 J2 + .009 F*
           + O(n^(1/3)).

Counts on both sides are only for actions taken under their respective
rules. Treat delayed openings, resolutions and direct blocks as breaks
in the balanced runs defining F*. Tests paid for by these new rules
earn no other credits. A private neighbor must be an ordinary old
label, outside all waiting pairs. Opening misses, singleton charges
and the J and F misses have disjoint tested labels after removing
previously missed goods. A singleton here fixes b even on a hit.
Explicitly fixed labels are handled before any later scored test.

In particular one may always use the delayed rule when available,
with the ordinary rule at capacity. The proof does not control how
often capacity is reached, or how many singleton resolutions or
opening misses occur. No sublinear total charge is claimed.

## 2. Weights

Use x=z^30, w=2x^(1/3), u=1+x, T=(4x)^1.3 and put

    alpha=.87, t0=(x-.18)^2, d0=1+17 t0,
    c=2-9.2 t0/d0, Q=d0 (1+4x)^3.

Each waiting pair represents a positive clause ab, with a still
occurring in its previous exterior clauses and b otherwise untouched.
Ignoring padding never creates a new constraint on these endpoints.
For a fixed assignment outside the pair, sum these prices for allowed
values of a.

    a=1      alpha xw
    a=0      (c-alpha) xw

So if the exterior forces a the price is alpha xw, otherwise c xw.
These are formal weights. They do not separately assert that the
chosen count lifts with a=0. Section 6 proves lifting after summing.
Q and (c-alpha)Q are polynomials with nonnegative coefficients.

On a delayed opening use hit probability .575. Hit creates the
waiting pair. Miss fixes both good with boost 1.03. The comparisons
for a forced and unrestricted respectively are

    1.15 alpha >= 1,
    1.15 c xw + .85(1.03) >= uw.

As in the finite weight note probabilities only certify averages.
Maximize the boosted weight including time and booking changes over
the entire actions, never separately on individual fibers.

## 3. Resolving a waiting pair

Handle explicitly fixed responses and booked pairs first.
Keep a forced by an exterior unit clause in the waiting state
until a resolution rule applies. If no waiting label
is tested, proceed with the other rules as usual. Otherwise take
the first applicable case below. Upon raw release retain the original
positive clause, all earlier restrictions and the indicated answer.
On a forced hit the selected subset alone must hit and any padding
is ignored.

**Any a tested.** Force that a defective and release b as a fresh
slot. Ignore all padding. This gives 2xw, enough since c<=2 and
alpha<=2. Resolve just that pair.

**Any b with a deferred triple member.** Force the selected b and
one selected member jointly positive. Release their pair and triple
raw. With P=u^3-1 and B=u^2-1 the two checks after cancelling x are

    2(Pu-B) >= alpha wT,
    2(P+Pu-B) >= c wT.

**Just one b, no deferred contact.** With three or more fresh
companions force a hit on b and three of them, releasing raw.
Otherwise use the full query and release raw, transferring its
fresh companions. The table uses f selected fresh and e selected
old companions, p hit probability and g boost on both answers.

| f | e | p | g |
|---|---|---|---|
| 0 | 0 | .6463 | 1.065 |
| 0 | 1 | .68 | 1 |
| 1 | 0 | .705 | 1 |
| 2 | 0 | .97 | 1 |
| 3 | 0 | 1 | 1 |

Use the first row only for a singleton. Extra old labels are allowed
in the other rows. Define

    V = 2g[p u^(1+f) - (2p-1)/u^e].

Check V>=alpha w^(1+f) and V+2gp u^f>=c w^(1+f).
Indeed fix everything outside the pair and selected companions.
For a=1 the word of all selected old companions good has conditional
mass at most 1/u^e under the x weights, by upward closure. Padding
can only shift a miss to a hit. This gives V after dividing by the
factor x for a and by the total old companion mass at a=1.
For a=0 the bit b must be defective. The relative old companion mass
in this case compared with a=1 is some r in [0,1], by inclusion.
The required inequality is affine in r with the two displayed
endpoints. The first row is the only one charging for resolution.

## 4. Several b endpoints, no deferred contact

With three or more, force a hit on three b endpoints. With two
and at least two fresh companions force a hit on both b endpoints
and two fresh companions. Otherwise take the full query with the
two b endpoints, zero or one fresh companion and any old padding,
using hit probability .77. Release selected pairs and fresh labels
raw. No boosts are needed.

For k selected pairs, f selected fresh companions and hit probability
p, check for every j=0,...,k

    R_j = sum_{i=0}^j binom(k,i) u^(k-i),
    C_j = sum_{i=0}^j binom(k,i) alpha^(k-i) (c-alpha)^i,
    2[p R_j u^f - (2p-1)] >= w^(k+f) C_j.

These suffice even for correlated old constraints. After fixing
the rest, the allowed a vectors form an increasing family. For i
zeros each vector contributes x^k u^(k-i) on raw release before
imposing the answer, since each zero forces its mate defective.
Only the all-one vector allows a miss. Old padding can only help.
The fractions of allowed vectors at i zeros decrease weakly with i
by deleting a uniformly chosen zero from a uniform zero set.
Thus these fractions are a convex combination of initial segment
indicators whenever the family is nonempty. This gives the comparison
by summing the displayed inequalities, including the single miss
subtraction.

## 5. Direct alternative

For the first reduced query ab inspect the hit child before committing.
If its next query contains a, use probability .446 to force a
defective and keep b free, taking two hits. The other action in this same
case is an immediate miss with probability .554. Any padding on the second query is harmless. Check
1.784>=1 and 1.784 xw + 1.108 >= uw.

Alternatively suppose the hit child queries exactly b with f other
fresh and e ordinary old labels excluding a, after deleting known
goods. Use probabilities p for two hits, q for hit then miss and
1-p-q for first miss. Impose actual answers, releasing raw on the
first hit and transferring the f companions then. Boost only the
first miss by A. No following query is taken on that branch.

| f | e | p | q | A | cost |
|---|---|---|---|---|---|
| 0 | 0 | .33 | .237 | 1.096 | .133 |
| 0 | 1 | .3774 | .18506 | 1.006 | .009 |
| 1 | 0 | .463 | .13845 | 1.0025 | .004 |
| 0 | 2 | .39 | .16 | 1 | 0 |
| 1 | 1 | .39 | .16 | 1 | 0 |
| 2 | 0 | .39 | .16 | 1 | 0 |

Set

    V = 4[p u^(f+1) - (p-q)/u^e],
    Y = 4p x u^f + 2(1-p-q) A w^f.

Check V>=w^(f+1) and xV+Y>=u w^(f+1). These are the endpoints
of the same old companion interpolation as in section 3, now with
initial price uw when a is unrestricted. In Y the first miss retains
all f fresh slots. Apply the cutoff only at block boundaries.

## 6. One multiplier throughout

Use section 2 of the finite weight note with m=L. Include every
local comparison after clearing denominators with Q for each pair
opened or resolved. More precisely compare the actual sums over
each bounded fiber, before any division used in verifying them.
They are nonnegative-coefficient Laurent polynomials on each side.
The endpoint checks above prove pointwise dominance for every
x>0. Only finitely many local comparisons are needed, since at
most three waiting pairs change and all unselected bits are fixed
for the comparison. Extra old padding supplies only a hit flag.
For ordinary moves condition also on all waiting a values. The
remaining clauses stay increasing and all usual choices are common
to the fibers. For example rebooking an ordinary neighbor can
shorten a clause to a unit forcing a waiting a, in which case its
zero fiber disappears.

Let K be the resulting common multiplier. Translate and normalize
K Q^L to have maximum coefficient one at the initial index of the
finite weight note. Apply that same shift and scalar to K in all
expressions. Write R=deg(K before translation)+150L. With l waiting
pairs, take each exterior word Y excluding their endpoints and sum
over the compatible a vectors. For a vector with i zeros use kernel

    K Q^(L-l) (alpha Q)^(l-i) ((c-alpha) Q)^i.

Use index j(Y)-40l and prefactor 2^l times the prefactor of section
4 of the finite weight note, since each xw equals 2z^40. Here j(Y)
excludes all waiting labels. The ordinary booked counter is separate.
Unchanged waiting pairs and unused denominator factors multiply
both sides by nonnegative polynomials and preserve coefficient
dominance. This is why the comparison list and its O(m^-2) relative
loss are independent of L. Initial weight and the summation of gains
are unchanged.

Stop when s+h+l<=R+100. All kernels have support within radius R+10
of zero. The admissible residual count after booked reservations
and Y ranges from h+l to 3h+s+2l. Indeed set all waiting a defective
by monotonicity, leaving their mates free. The center is
s/3+1.3h+4l/3, with both margins at least .3(s+h+l).
Above cutoff and on crossing, the support offsets of at most
(R+10)/30 fit strictly inside these margins. Each block drops the
size by at most ten. Multiple placements above cutoff follow as in
the finite weight note with the l mates included as slots. The
aggregate lifting is for Y, not for each summand separately.
Entry already below cutoff is feasible by construction.

At stop each displayed kernel has peak at most (R+1) times a fixed
constant to the power L, by comparing its coefficient sum at z=1
to that of the normalized K Q^L. There are at most 2^L vectors per
word. Counting distinct Y therefore loses only O(R+L) bits, including
all slot, booking and triple terms. As R=O(m), the total error is
O(m+n/m^2). Balanced runs from the previous note still cancel since
waiting factors do not change within them.

Run python -B -m unittest test_rational_pairs test_finite_kernel
test_triple_slots test_gaussian_slots on one line. The new tests
check the local constants with rational arithmetic, using x=z^3
for most comparisons and (4x)^(1/30) for triple contacts. They
do not verify the path argument.
