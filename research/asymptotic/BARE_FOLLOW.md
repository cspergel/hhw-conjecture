# Following the first hit with an independent partner

Unreviewed AI-assisted draft. This is an alternative continuation of
[Seven assigned shapes](COMPONENT_CREDIT.md). It moves the loss for
a bare partner to a bounded list of later contacts. It does not show
that those contacts are rare. Use the prefix and information arguments
there and in [Assigned tail](TAIL_PROJECTION.md).

## 1. What changes

A bare partner is a single assigned ordinary position in no surviving
clause after the public simplifications. Use this convention before
imposing the total, even if the total would force a value. A fresh
member tested against a bare partner has a paid response provided
we can carry a new mark on a hit. When this mark is next touched we
can pay every test confined to its component except possibly a
singleton on the partner itself. Arbitrary exterior contacts are
allowed with the following explicit exceptions.

In the necessary inequality of Seven assigned shapes replace the
right side by

    lambda E[N_nonbare] + E[sum of shortfalls] + O(sqrt(n log(n+2))).

Use the modified policy throughout. N_nonbare counts one fresh
member with one assigned ordinary partner, t>.665856, touching
no mark, where the partner is not bare. All other shortfalls are
from section 5, including the separate X rule there. They have
physical width at most four on assigned-only tests and at most
three including a fresh member, after deletion of fixed goods.
These bounds are on the comparison actions. There is no claim
that optimal trees have bounded width.

On the left count only unallocated values V. Successors used on
either answer are allocated, including all new A and enhanced Bow
marks described below. The comparison can lose more on a subsequent
contact than it saved on the bare test. The earlier inequality is
still available with its own policy.

## 2. Paying for special positions

Reduce the pair audit probability to .0001. Reserve .0375 per
special spare from a pair and .053 per special spare from a triangle.
Use this reserve at most once, when a test fixes the position good.
A special position always retains its original type. The pair
projection now pays at least

    ac/(a+c-ac) - .0375 - .0001

for product parameters a,c. This exceeds .063, or .0673 when
both are at least .190, or .0655 when at least one is at least
.190. The triangle projection still pays .360 since
2-log2(3)-.053>.360. Its product probability of a triple is at
least 1/(1+3(.816)/.184)>.06 by comparing the three weight-two
words to the all-one word. The pair spare has parameter above
.101. Later increasing clauses can only improve these lower
bounds, including conditional on previous zeros in the same pool.

An omitted fresh observation with special padding in Assigned tail
can use one reserve on a miss. Its score including that payment is
nonnegative in the auxiliary law. Indeed for t>.665856, put
v=.58(.0375). The unclipped quadratic plus vt has minimum at least

    v(.79944) - v^2/3.92 - .01717816 > 0,

using t0>.79944. The constant cap also suffices. On other tests
we can explicitly add the reserves of up to four tested special
positions on a miss. Select these in advance. Use either convention
on a given test and never spend a reserve twice.

## 3. Marks and their successors

Use the seven original marks, adding D=(7,9,14) at .040.
Call these eight basic marks. On a bare contact use the ordinary
fresh observation of Shadow. On a hit create a mark A at .0335
on the resulting isolated assigned component

    A=(7,9),  labels (x,b,c,e) with bits (1,2,4,8).

Here e was the partner. This rule only gives A value to these
specific births. The old parameter theta of e is in [.184,.222].
The other three parameters all equal z in [.190,.192] by
bracketing the mean equation in Shadow at t=1-theta.
S(z)<.595, so .0335(1-.816(.595))>.01717816 pays the possible
loss. The hit is public. On a miss the fresh pair contraction is
already in the score.

On A, the assigned-only query on exactly b,e or c,e has a hit
successor Bow=(7,9,10) up to exchanging b,c. Give this successor
an enhanced mark of .068 for theta<=.212 or .065 otherwise,
in place of the original Bow mark. Preserve the labeling above
after exchange. No other action introduces an enhanced Bow.
On A, exactly b,c produces two isolated pairs on a hit. Exactly
b,c,e produces D on a hit. These successors pay for the current
test as checked below. In general retire each touched mark, use
the basic prices for other newly separated listed shapes, and
keep every untouched mark. If a residual price was used in a
bound count it only once.

The terminal argument for unused marks is unchanged. The newly
listed shapes have bounded size, at least two feasible words and
parameters in the same compact interval. As in Seven assigned
shapes, use the private J,K rules first, ignoring assigned extras.
For at least six touched marks use section 6. Otherwise observe
the full test. On no marks keep the earlier rules with the
bare birth and modified special accounting above.

## 4. Checking a mask

Use the following triples (u,v,w) for a selected mask, where u
bounds its miss probability, v is allocated on a miss and w is
the mark spent. For a basic mark m use the exact corner bound
and basic residuals of Seven assigned shapes. It suffices to
ignore any D value in those residuals and to use .055 for a
pair. The other rows are as follows.

| Name | Mark | Masks | u | v | w used |
|---|---|---|---:|---:|---:|
| a | A | 2,4 | .735 | 0 | .0335 |
| b | A | 6,10,12 | .522 | 0 | .0335 |
| c | A | 1,3,5 | .248 | 0 | .0335 |
| d | A | 14 | .423 | 0 | .0335 |
| e | A | 8 | .645 | 0 | .0335 |
| X | enhanced Bow | 1,2 | .47 | .0673 | .068 |
| Y | enhanced Bow | 4 | .66 | .360 | .068 |
| Z | enhanced Bow | 3,5,6,8,12 | .259 | 0 | .068 |

Only nonempty masks consistent with a miss are needed. The corner
verifier even allows the first three parameters to vary separately.
An X miss fixes the partner defective and leaves the pair of the
other two triple positions. A Y miss leaves a triangle.

Multiply u bounds and add v and w. Each extra unmarked ordinary
position multiplies u by .816. A pair or triangle spare multiplies
it by .899 or .94 and adds .0375 or .053 to v respectively.
These extra factors follow by conditioning successively on zeros.
One may use fewer extra factors, ignoring the corresponding
reserves. For y,t in [0,u] use the scores

    old = 2.88 min(.16,(.5-y)^2) + y v,
    new = .98 min(.4,(.79944-t)^2) - .01717816 + .58 t v.

Here old means assigned-only and new includes one fresh member.
In new there is a mark, so t<=.735<t0. To justify the increased
caps clip the assigned-only prediction to [.1,.9] and use floor
.05 for the fresh prediction. In the clipped fresh case use
r>.47 and 2(.42)^2-11(.041)^2>.98(.4) ln 2 in Shadow.
All scores and reserved amounts used per step are bounded.
The public discrepancy estimate of Assigned tail therefore covers
both miss and hit allocations, including the independent audit
with its new fixed probability. Mark balances telescope as before.

## 5. Remaining shortfalls

Use the positive part of w minus the minimum relevant score over
[0,u], with the improvements below. This can always be bounded
by the following table in units of .0001. Letters concatenate
across distinct marks in any order. Blank entries and all unnamed
rows pay in full.

| Marks | Assigned only | With fresh member |
|---|---:|---:|
| a | 335 | 467 |
| am | 325 | |
| b | 335 | |
| e | 335 | 274 |
| em | 190 | |
| aa | 670 | 184 |
| aam | 156 | |
| ab | 281 | |
| ae | 651 | |
| aX | 95 | |
| ee | 467 | |
| aaa | 700 | |
| aae | 344 | |
| aaaa | 93 | |

For assigned-only a and b without extras the shortfall is zero.
For a the actual y exceeds .718 by the corner check. For b mask
6 use .110 on a hit. For b mask 10 or 12 use the enhanced Bow
price on a hit. For d without extras use .040 on a hit. In each
hit calculation minimize

    2.88(.5-y)^2 + (1-y) w_hit

up to the corner bound on y, also checking the cap which by
itself exceeds .0335. For the Bow successor split the theta
interval at .212 in both parent and child checks. The d row
with any extras pays by the general score.

The only separate row is X on its own, assigned-only. Without
extras the hit also leaves a pair, on the other central label
and e, paying .0655. Add the imbalance score using the upper
bound on y for the appropriate theta interval. With an ordinary
extra, the miss pair and the factor .816 suffice. With two
or more special extras use two reserves and factor .94^2.
With exactly one special extra and no ordinary extra, allow a
shortfall of .012 using one reserve and .94. This last case
has width two.

The table ceilings ignore extras. For the width conclusions use
the improved scores with up to four extras. Any four suffice
to pay the full amount for every row. For fewer, the verifier
checks the physical size of the selected masks including m
and the fresh position where present. In particular the largest
potential assigned-only shortfall .0700 belongs to three side
positions on distinct A components.

## 6. Enumeration and larger contacts

For one through four marks use coordinate domination on basic
rows, replacing a row by one with no smaller u or w and no
larger v. There are ten maximal basic rows. With the eight
other rows this gives 7,314 multisets of sizes one through four.
The verifier checks both quadratics exactly, and goes back to
the labeled basic masks for the width check.

Every row has either u<=.735 and w<=.0335 or u<=.66 and
w<=.068. For five marks check all six compositions using these
bounds with v=0. For at least six, select a single position from
each of six touched marks. Use the subset observation of Seven
assigned shapes. If k are of the more expensive type, predict
miss with probability U=.735^(6-k) .66^k, classifying by the
selected singleton rows. For actual auxiliary miss probability
y<=U the lower bound

    1-y + y log2 U + (1-y) log2(1-U)

is minimized at U and exceeds (6-k).0335+k(.068) for all k.
Only these six marks are spent. The same bound of 2n on
actions and logarithmic guess cost applies.

Run python -B -m unittest test_bare_follow test_component_credit.
The checks cover the local constants, masks, ceilings and widths.
The global information and prefix arguments are analytic. The
unpaid patterns can in principle repeat linearly often.
