# Deferring positive triples

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
This extends [Gaussian slots](GAUSSIAN_SLOTS.md) using the packet
bound of [First-touch labeling](PACKETS.md). All costs below are
on misses. A run of fresh triple tests, of any length, costs zero.

## One path

Suppose a correct adaptive OR tree for exactly d defectives among n
items, 0<d<n<=3d, has height H=n-S<=n-2. Write D=3d-n. There
is a feasible prefix with the following inequality in bits.

    S + D/2 + .048 W + .34 B2 + .02 B3 + .0003948 h_end
       <= .147 M + .034 J1 + .091 J2 + .007 F + .038 E + O(n^(2/3)).

The counts refer to the scored portion defined below. Remove previously
missed goods from queries. Handle fixed bits and booked pairs first.
A fresh label is an ordinary free slot, an old label belongs to the
current exterior. A deferred triple is separate from both.

* M counts misses on one fresh and one old label outside the private
  cases B2 and B3 of Gaussian slots. B2 and B3 count those private
  tests, regardless of answer.
* Jf counts misses on f fresh and 3-f old labels for f=1,2.
* F and E count misses on one member of a deferred triple together
  with just one fresh or just one old label, respectively.
* W counts fresh labels moved to the exterior under the wide rule
  below, with multiplicity. h_end counts triples still deferred at stop.

All charged sets are **jointly disjoint**, since each is fixed good
and deleted forever. In particular

    2(M+F+E) + 3(J1+J2) <= n-d.

Thus any improvement at fixed density above one third would need
linearly many such misses on this same path. This still allows a
linear matching. No estimate here proves that these misses are rare.

## State and prices

Use the initial phase and booked pair representation of Gaussian slots.
In brief a booked positive pair reserves one defective and a virtual
free slot. On contact fix one queried endpoint defective and release
the mate as an ordinary slot, ignoring padding. With elapsed time t,
b bookings and s slots including virtual ones, this preserves t+b
and s. Handle explicitly fixed bits first throughout. Leave constraints
deduced only from the total out of the exterior clauses. Initially, while 3k-s>1
(k remaining defects beyond reservations), miss on singletons and
book any two free members on larger tests. Each booking lowers 3k-s
by two and adds one to t+b+s. A singleton miss raises 3k-s by one
and preserves t+b+s. At one remaining good all b+s positions would
be possible and only singletons informative, contradicting H<=n-2.
Thus at scored entry 3k-s is 0 or 1 and t+b+s>=n+floor(D/2).

Keep h disjoint positive triples deferred, initially none. No other
constraints involve them. The exterior consists of the other active
labels outside slots and bookings, subject to positive clauses. Always
delete known goods from clauses. For each allowed exterior word Y set

    mu = 1.270715, L = n^(1/3),
    k(Y) = d - fixed defects outside the exterior - b - |Y| - mu h,
    C = sum_Y 4^(mu h) R_s(k(Y)),    V = t+b+log2 C,

where |Y| counts defects, R_s(k)=2^s exp(-(k-s/3)^2/L) for REAL
0<=k<=s and zero elsewhere. Every contributing word lifts. Round
mu h to a nearest integer in [h,3h], and use the complementary
rounded slot count in [0,s]. The family always has a single exact
total. Separate subtotals are used only to demonstrate feasibility
or select a prior. Initially V>=n+D/2-O(1).

For each test list possible actions with probabilities summing to
one. They may give the same answer with different restrictions.
Choose a single action maximizing

    2^(1+b_child-b) C_child * boost,

where boost is 1 except on charged misses. Prove lower bounds on
this maximum by averaging. All choices act globally across exterior
words, even when some words are discarded.

As in Gaussian slots hold fixed all but a bounded set of old bits.
Compute k before counting those bits. Set

    x=exp(2(k-s/3)/L), u=1+x, w=2x^(1/3), T=(4x)^mu,
    B=2x+x^2, P=u^3-1.

Here w prices a slot, T a deferred triple, u an unrestricted old
bit, B a raw positive pair and P a raw positive triple. Raw means
recording the bits and their constraints in the exterior. A booked
pair has price 2xw including the booking. Multiply child prices
by two for the test. Indeed if f slots and r deferred triples
disappear (signed), and a defects are counted locally including
new reservations and selected old defects, the Gaussian factor
relative to the common base before counting old bits is

    x^a / (w^f T^r) * exp(-(a-f/3-mu r)^2/L).

The parent local multiplier for a old defects is at most x^a.
All shifts below have magnitude below ten. Central fibers and the
cutoff are justified at the end. A selected group of old bits is
either unrestricted or excludes the all-good word by monotonicity.

## No deferred triple queried

Use Gaussian slots unchanged for exterior-only tests, free singletons,
free pairs, private mixed pairs and wide tests (width at least four).
In a private mixed pair the old endpoint lies in a positive pair
with an unfixed neighbor appearing nowhere else (B2), or failing that
a positive triple with two such neighbors (B3). Use the raw rules
there. The wide rule when at least four fresh labels occur requires
a hit on four such labels and ignores all padding. Otherwise transfer
all queried fresh labels and impose the answer. The averaged ratios
from that draft give the stated gains directly, without forecasts.

On three fresh labels defer a positive triple on hit, or delete
three goods on miss. Use hit probability 1/mu. Weighted AM-GM gives

    2(T/mu + 1-1/mu) >= 8x = w^3.

For a remaining mixed test of full reduced width j=2,3 with f fresh labels use
three actions. Raw hit imposes the positive test in the exterior.
The second hit action removes all queried old labels from all old
clauses, retaining the shortened clauses, then books the entire pair
or defers the entire triple. An empty clause makes this action
infeasible with mass zero. This restriction ensures earlier answers
whatever the new block assignment. The last action misses on all
tested labels. Use the following probabilities and miss multipliers.

| j,f | raw hit | block hit | miss | boost | cost in bits |
|---|---|---|---|---|---|
| 2,1 | .52914 | .03584 | .43502 | 1.1072 | .147 |
| 3,1 | .52914 | .0778 | .39306 | 1.0238 | .034 |
| 3,2 | .56 | .1497 | .2903 | 1.065 | .091 |

For unrestricted old bits check, with row entries p,q,r,A and
block price Z=2xw or T,

    2[p(u^j-1)+qZ+rA] >= w^f u^(j-f).

Otherwise raw hit alone suffices since 2p u^f >= w^f. Rebooking
can recycle labels. We make no forest assertion.

## Deferred contacts

Apply the first applicable rule after fixed bits and booked pairs.
A forced hit may ignore all padding. On raw release retain the
original positive constraints as well as the indicated answer.

1. Two or more members of one triple queried. Force a selected
   pair positive, releasing the triple raw. Check 2Bu>=T.
2. Members from two distinct triples. Force the two selected bits
   jointly positive, releasing both triples raw. Check
   2(P^2-B^2)>=T^2 since a specified bit good leaves price B.
3. Just one triple member, no other labels. Miss and leave the
   remaining positive pair raw. Check 2B>=T.
4. One member and at least two other labels. With two or more
   fresh labels force a hit on the member and two fresh labels
   together. With one fresh label use the member, that label
   and one old bit. Release the triple and selected fresh bits
   raw. Check 2(Pu^2-B)>=Tw^2 or Twu respectively. If only old
   labels accompany the member, use the actual answer on the
   whole query, release raw and take hit probability .78. Check
   1.56Pu^2-1.12B>=Tu^2 by selecting two old bits. Extra padding
   can only shift mass toward hit. In either comparison involving
   old bits, excluding the all-good old word only helps since
   then the hit is certain and the subtracted B term vanishes.
5. One member with exactly one other bit. On hit release raw,
   including the other bit. On miss fix both good and either
   book the remaining positive pair or leave it raw.

| other bit | hit | conditional booking on miss | miss boost | cost |
|---|---|---|---|---|
| fresh (F) | .704 | 1 | 1.0047 | .007 |
| old (E) | .527 | .85 | 1.026 | .038 |

For p,q,A from the last table and v=w or u respectively check

    2[p(Pu-B)+(1-p)A(q 2xw+(1-q)B)] >= Tv.

With the old bit forced defective use 1.054P>=T.

The checks in test_triple_slots.py use z=(4x)^(1/60). Upper bound
a fractional power of z by linear interpolation between adjacent
integer powers by weighted AM-GM. Lower bound T when needed by
4x[1+(mu-1)(4x-1)] by convexity. Bracket w using the cube root
of two times z^20. For a polynomial of degree m substitute z=y/(1-y)
and multiply by (1-y)^m. Its Bernstein coefficients are the original
coefficients divided by binom(m,i). Exact subdivision certifies
nonnegativity. Integer powers check the bit costs.

## Path and terminal payment

Stop when s<=20 n^(2/3). Above cutoff use only fibers with a parent
word satisfying |k(Y)-s/3|<=s/6. All local counts there are in range
for large n. Discarded parent mass is at most

    2^n exp(-s^2/(36L)) <= 2^(-10n),

since 4^(mu h)<=2^(3h) and the groups are disjoint. While V>=.8n,
C>=2^(-1.2n) as t,b<=n. Thus averaging and the Gaussian correction
give the stated gain less the actual miss cost and O(1/L) per test.
Costs total at most .147n even ignoring disjointness. Induction keeps
V>=.8n for large n. A central word gives multiple slot placements,
so no leaf can intervene. Even if s increases, finite height forces
the cutoff. The cumulative error is O(n^(2/3)).

At cutoff choose the exterior weight class contributing most to C.
Its size A satisfies

    log2 A >= log2 C - s - 2 mu h - log2(n+1).

Use the rounded counts above. Fix a compatible slot assignment and
pair orientations. Keep the full family on the exterior and triples
with their combined remaining total and all positive constraints.
In the prior draw a uniform word from the chosen class independently
of the triple type of PACKETS sections 2-5. As in sections 6-7 this
adds log2 A to the initial entropy. More explicitly, all exterior
data can be drawn before the first packet. Conditional on previously
assigned packets and this data the next packets are still sampled
without replacement from the remaining type. Queries may mix both
populations. The replay recovers the exterior word too. The pair
contractions use the full family with increasing exterior clauses,
never a restriction to a separate exterior weight. Thus by that
packet argument the residual height is at least

    log2 A + (2 mu + .0003948) h - O(sqrt(h)+log(n+1)).

For h<1000 counting the exterior words suffices after enlarging the
constant. As b<=s this proves H>=V+.0003948 h-O(n^(2/3)).
Combining with scored entry and summing the gains proves the claim.

Run python -B -m unittest test_triple_slots test_gaussian_slots.
The tests certify local arithmetic only. The path and the extension
of the unreviewed packet proof require mathematical review.
