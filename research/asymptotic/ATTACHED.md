# Paying the opening even when the partner has other constraints

Unreviewed AI-assisted research draft. This is an alternative to
[Only pairs and assigned triples](THREE_LEFT.md). It uses signed
values on three types of marks. It does not require a bare partner
or a separate term for nonbare partners.

## 1. Result and limitations

Use [Shadow](SHADOW.md), [Assigned tail](TAIL_PROJECTION.md) and
their prefix assumptions. Use only the marks below. On the resulting
comparison a necessary condition for a saving tree is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C_full
      + E[.12 J + .32 K]
      <= E[sum of shortfalls] + O(sqrt(n log(n+2))).

Use the usual zero terminal counts when the initial number of fresh
triples is below the cutoff regime. The following bounds apply after
removing publicly fixed goods.

| Possible charged action | Maximum shortfall |
|---|---:|
| One fresh member and one marked position | .04085 |
| Two assigned positions, touching a mark | .06528 |
| Three assigned positions, touching a mark | .04086 |

Every such mark descends from a previous test of a single fresh
member with a single unmarked assigned ordinary position. That
earlier test had a public hit. Its partner could be part of any
number of previous positive clauses. The table requires a later
contact. In particular there is no separate loss on the opening.

The bounds can exceed the original first-contact loss. The result
localizes the obstruction and does not improve the unconditional
numerical range by itself. It remains possible in this argument
for linearly many marks to be opened and then charged.

## 2. Policies

Keep the auxiliary law without the total and the real law with
the exact logical family, the guessed cutoff through identification,
the private J,K priority and the special spares from projected
ordinary pairs. Use no triangle projections. For an isolated
unmarked ordinary pair, use audit probability .0001 as in
[Following bare partners](BARE_FOLLOW.md), reserving .0585 on
its special spare. This pays .042 per projection, or .046 if
both parameters are at least .190. The spare has parameter above
.101. Each reserve may be used once, on fixing its spare good.
On unmarked observations this covers the omitted fresh turns
of Assigned tail since .38(.0585)>lambda. Elsewhere use at most
three explicitly selected reserves per test. Keep the increased
caps and predictions from Following bare partners.

The following letters denote marks, not probabilities or the tree
height T. Each has private positions in no other clause. An A or
P also owns one exterior position e, called its root. The root
can have arbitrary other clauses. The sets of owned positions
including roots are disjoint. Never project away a position of
a live mark. If exterior simplifications force a root defective,
keep the constant and the local description until retirement.
The root cannot be fixed good by an exterior-only positive
clause or a miss not involving that position. Fixed labels
can always be dropped from tests when forced.

| Mark | Local clauses | Hidden value with B indicating e good |
|---|---|---:|
| A | xbc and xe | -.01869 + .085 B |
| P | xc and xe | -.0308 + .087 B |
| T | xbc | .0509 |

All local private labels in a mark have one product parameter z
in [.190,.197]. These are the base parameters before conditioning
on the clauses. Use the following deterministic order.

1. Apply J,K first as in Shadow, ignoring extras. Otherwise if
   seven or more marks are touched select one tested position
   in each of seven distinct marks. Use just their OR as in
   section 6. On all other tests observe the full answer.
2. If no mark is used, apply the previous unmarked rules. When a
   fresh member x meets exactly one ordinary assigned e with
   auxiliary padding miss probability t>.665856, put A on a hit.
   The other two members are b,c. No other action opens A.
3. Retire all marks actually used. On an ordinary full observation
   of width at least two whose mask on A is just b or just c,
   create P on a miss, renaming the surviving side c. On the
   assigned singleton e on A create T on a hit. On the singleton
   e on P a hit gives an isolated pair. On a T singleton a miss
   leaves an isolated pair. Give those projections priority.
   No other mark successors are needed.
4. Use the sparse disclosure below on retired roots, including
   roots on the seven-mark action. Do not create P on a disclosure.
   Ignore other extras on the subset action, making no new marks.

An untested mark stays in place even if exterior data changes.
For instance, an e fixed defective by other clauses leaves its
private triple positive under A. The hidden value remains the
one for B=0. A singleton on a root always means the whole
query is that singleton, after dropping fixed positions.

## 3. Why the signed accounting transfers

Credit a mark's hidden value when created and subtract the same
value at retirement. There is no revaluation on intervening steps.
The values cancel pathwise, possibly leaving terminal marks.
For these, condition in the auxiliary calculation on all remaining
exterior labels, including the roots. The private sets factor,
and each has at least two feasible words with conditional masses
bounded away from zero. Even at e good, x is then defective and
at least one private side is free. Thus the maximum probability
of any final assigned list with m such marks is at most rho^m
for some fixed rho<1. As in Seven assigned shapes, including the
final list in the divergence comparison bounds the real expected
number unused by O(log(n+2)). The last unavailable projections if
all goods are exhausted cost only a bounded amount.

At retirement make an independent public disclosure with probability
10^(-6), revealing the old B values for all retiring roots. Use it
after observing the answer, even if some values are implied, and
before processing new projections. In this branch drop any P
successor and re-optimize on the restriction. At most one bit per
retired root is disclosed. The coin itself is independent. Its
entropy is omitted on both sides. The lost successor value is
bounded by one per root. Allow .00001 per touched mark for both
costs combined. Retiring a mark with no root can use this same
allowance. No other mark's private positions are disclosed.

For clarity, the public divergence comparison of Assigned tail
applies to the joint symbol consisting of answer, coin and
disclosures. For either law the probability of a particular answer
and old B value and a firing coin is 10^(-6) times the corresponding
probability without the coin. Thus the expected sum of absolute
conditional discrepancies for these joint events is still
O(sqrt(n log(n+2))) by the same chain rule, with a larger constant.
This controls both the retirement debits and P credits on a miss.
On births of A, the probability of e good is recoverable from
the answer miss probability by division by S(z), and the
probability of e good and a hit is (1-S(z)) times that probability
of e good. All other credits use public answers or the previous
pair audit. In particular we never sum posterior changes over a
potentially large number of untouched roots.

The extra disclosures only condition old bits. They use no new
weight or depth, preserve the conditional product description
and can be included in the same action. The guessed cutoff still
uses indices 0 through 2n, since every subset miss fixes goods
and every other action earns depth. Use matching guesses as in
Assigned tail, keeping projection and query actions separate.

## 4. Opening and singletons

At the opening t lies in (.665856,.816]. The mean equation in
Shadow gives .190<z<.197 and .591<S(z)<.595. The new hit adds
exactly the two clauses of A. Its expected signed credit is

    -.01869(1-t S(z)) + .085 t(1-S(z))
       >= -.01869 + c t,
    c = .085 - (.085-.01869).595.

Adding .98(t-t0)^2-lambda gives a positive lower bound by
completing the square. This calculation has no independence
assumption on e.

At retirement put alpha=Pr(e good) in the auxiliary public law.
Conditional on e, the private labels are independent of the
exterior subject to their local clauses. In particular if e is
good then x is defective. If e is defective, A leaves the clean
triple and P leaves the clean pair. For the conditional law of
a whole mark given all exterior positions except its own root,
the other constraints on e either force it defective or leave
its original product parameter theta in [.184,.222].

Here are the singleton checks. Use the assigned score
2.88 min(.16,(y-.5)^2) at answer miss probability y. The constant
cap alone suffices whenever active.

* On e, y=alpha. Add (1-y) times .0509 on A or .042 on P
  and subtract the affine expected value of the mark.
* On A center x, y<=(1-alpha).595. On a side,
  y>=.591+.212 alpha. On P center x, y<=.448(1-alpha).
  On the other private position of P, y>=.445+.358 alpha.
  These follow by the two cases for e. In particular the
  conditional pair singleton miss is (1-z)/(2-z).
* On T, y=S(z)>.591. Add .046 y.

The verifier uses quadratic minima for A center and the private
P endpoint, and splits alpha at .4 for the A side and .38 for
the P center. All these inequalities pay the disclosure allowance.

## 5. General masks

Use the following entries. In the table b,c inside a mask denote
labels. The third column bounds an auxiliary mask miss conditional
on any consistent exterior fixing. The last column bounds the
expected debit before the disclosure allowance.

| Row | Selected positions | Bound | Debit |
|---|---|---:|---:|
| a | A side alone | .733 | .03614 |
| e | A root or center alone | .645 | .03614 |
| b | two positions of A | .524 | .03614 |
| d | three positions of A | .424 | .03614 |
| p | any singleton on P | .712 | .03115 |
| q | both endpoints on P | .577 | .03115 |
| t | singleton on T | .595 | .0509 |
| u | two positions of T | .270 | .0509 |

Only masks consistent with a miss are needed. To see the bounds
write Q=1-z, D=1+theta Q(1+Q), R=1+theta Q. Use theta=1 when
e is forced. On A the misses for b, bc, e, be, bce, x, xb are

    Q R/D, Q^2/D, (1-theta)/D, Q(1-theta)/D,
    Q^2(1-theta)/D, theta Q(1+Q)/D, theta Q^2/D.

On P the misses for x,c,e,ce are theta Q/R, Q/R,
(1-theta)/R, Q(1-theta)/R. All ratios are monotone in theta
at fixed Q. For the two root-only misses use the smaller Q
endpoint. The other numerators involving Q give increasing
ratios in Q by differentiation (for Q/D use 1-theta Q^2>0).
This gives the table, in particular alpha<=.645 on A and
alpha<=.712 on P.

Multiply the mask bounds, including .816 per unmarked ordinary
extra and .899 per special extra, to obtain u. This needs no
mutual independence. Expose successive groups conditioned on
previous misses, averaging the exterior-fixing bounds. This also
works when first conditioning a particular root defective and
then considering all groups except its own.

Let a count side rows, j count selected special extras, and w
sum the debits including .00001 per mark. Put

    v = .0585 j + (.087-.0308) a,
    C = a(.087)(.355)(.595) u/.733.

For assigned-only actions use the lower bound

    2.88 min(.16,(.5-y)^2) + y v - C - w,   0<=y<=u.

For one fresh member use

    .98 min(.4,(.79944-t)^2) - .01717816
         + .58 t v - .595 C - w,           0<=t<=u.

Here is the reason for C. On a side miss the successor's
hidden value is .0562 minus .087 if e is defective. The
joint probability of this latter case and an assigned miss
is at most (1-alpha).595 u/.733. Indeed given e defective
the side misses with probability S(z) independently of all
the other groups. The bound on the net debit, including
the old value -.01869+.085 alpha, is increasing in alpha
since .085>.087(.595). Thus one may use alpha=.645 in both
terms together. This gives .355 in C. On the fresh turn
multiply the joint probability by S of the new parameter,
at most .595 since t<=.733. Use S>.58 for the positive
term. The name t here denotes assigned miss probability
and is separate from row t.

If a lower bound is negative take its absolute value as
shortfall, with section 6 refinements. Otherwise use zero.
No loss is needed at the singletons of section 4.

## 6. Width and the four close cases

With seven or more touched marks observe one position in each
of seven as a subset, earning depth only on a hit. Predict
a miss with probability U=.733^7. The actual auxiliary miss
probability is at most U, so the score is at least

    1-U + U log2 U + (1-U) log2(1-U) > 7(.0509+.00001).

This covers every retirement without successors. With fewer
marks check all 6,004 choices of mask multiset and fresh versus
assigned-only. Where necessary include up to three extras.
Further extras only decrease u and C and may be ignored.
The minima use the vertex of a quadratic clipped to the
permitted interval, with the cap tested separately.

Only four fresh width-three cases need more than that bound.

| Assigned part | Lower z | Upper z |
|---|---:|---:|
| a and ordinary extra | .19820 | .19857 |
| p and special extra | .19666 | .19704 |
| p and ordinary extra | .19883 | .19921 |
| two a rows | .20045 | .20083 |

For t<=u-.01 use the previous quadratic with that endpoint.
On the last .01 of the interval the mean equation brackets the
new parameter by l,h in this table. Exactly as in Three left,
put X=u S(l), r0=.47493. The log-ratio bound now gives

    KL_bits(X || r0) + X v - .01717816
       - 11(h-.190983)^2/ln 2 - S(l) C - w.

The prediction is unclipped and the divergence plus linear
term decreases up to X. The four lower bounds are positive.
Thus no fresh width-three charge survives.

Run python -B -m unittest test_attached test_three_left.
The local arithmetic and finite mask reductions are checked.
The hidden-value transfer and earlier prefix arguments are
analytic and need independent review. No frequency estimate for
the remaining shortfalls is asserted.
