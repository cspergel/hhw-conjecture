# Only tests on at most three labels can lose

Unreviewed AI-assisted research draft. This is a different
terminal policy from [Revisit](REVISIT.md) and
[One remaining position](LAST_SINGLETON.md). It resolves
the joint follow-up in this comparison, even when a common
assigned item occurs in both tests. It does not settle the
asymptotic conjecture.

## 1. Result

Under the starting assumptions of [Hidden triples](HIDDEN_TRIPLES.md),
with the assigned exterior described by positive clauses and
fixed bits as in Revisit, minimum height is at least

    H(Y) + I W + E[.0009 N + .28 D + P + .016 R - .1701 C]
       - O(n^(4/5)).

The starting law of Y can be arbitrary subject to its logical
restrictions and the stated initial discrepancy bound. Count
distinct tested labels after removing explicitly fixed goods.
Answer tests on explicitly fixed defectives immediately. Do
not discard a label just because it is determined under the
current sampling law.

N counts paid openings of fresh triples at x with one or two
assigned partners. D counts unpadded openings. After a hit
in N call the triple waiting. The only possible charges are
on retiring waiting triples in the following tests.

| Waiting triples charged or credited | Tested labels |
|---|---|
| One | One of its members and zero, one or two assigned partners |
| One | One of its members, one fresh member and at most one assigned partner |
| Two | One member from each and at most one assigned partner |

In all three cases a waiting triple earns .016 in R if the
old opening padding currently misses and costs .1701 in C
otherwise. Retire it permanently. These are private events,
with C+R <= N pathwise. P sums one minus conditional answer
entropy on ordinary assigned observations. All counts refer
to this policy only. The same substitution in the necessary
inequality of Hidden triples applies under its prefix hypotheses.
No frequency estimate covering these costs is claimed.

In particular testing **both other members** after a positive
opening is paid, with arbitrary extra positions. No charge is
required on any test with at least three distinct groups or
at least four labels. The cost of this change from the earlier
policies is that even some repetitions of x can now cost.

## 2. Inventory and openings

Use base-two logs and p,q,mu,W of Hidden triples. At any
time apart from assigned items keep only fresh and waiting
positive triples. A waiting triple xbc has an extra positive
clause x OR E from its opening, E an OR of assigned items.
Its state is A if E hits and F otherwise. In F, x is forced.
There is no private state besides the assigned list. The
following are the target weight and entropy debt.

| State | Target | Debt |
|---|---:|---:|
| Fresh | mu | W |
| A | mu | W+.075 |
| F | 1.47 | 1.557 |

For a fresh triple with assigned padding use prediction
r=.475 for a hit. If E hits report positive and create A.
If E misses report positive with probability b=.338,
creating F. On a miss fix x and padding good and project
the remaining positive pair. Book one unit of depth and
one defective, and assign a remaining bit of parameter

    s=(mu-1-.47 b)/(1-b).

This is between .15 and .17. The total expected target is
preserved at every old list. With h binary entropy, the two
surrogate gains are

    1+log r+.075,
    1+b log r+(1-b) log(1-r)+h(b)
       +b*1.557+(1-b)(1+h(s))-W.

Both exceed .0009. Here the log prediction bounds minus
answer entropy after averaging over the hidden list. On an
unpadded opening always miss and use the same projection
with spare mu-1. This earns 2+h(mu-1)-W > .28.

Every projection here uses [the pendant lemma](PENDANT.md).
The positive pair is isolated, so the reduced problem after
booking has a free spare. Work with heights of the actual
public logical families. At each stage use the first test of
a minimum tree for that family. On projection one may change
trees. Before the stop the new problem has a completion and
a good item. Pending restrictions are positive clauses or
fixed bits, not conditions encoding the sampled values.
Explicitly fixed bits can be removed when applying the lemma.

## 3. Test order

Use the following rules in order. Choices of positions are
public. The table assigns all selected groups. The counts s
and j here denote groups from which one and two members
respectively are selected. Choose k assigned labels from the
test as well. Other tested labels are extras.

| s | j | k | u |
|---:|---:|---:|---:|
| 3 | 0 | 0 | .86 |
| 1 | 1 | 0 | .73 |
| 0 | 1 | 1 | .61 |
| 2 | 0 | 2 | .84 |
| 1 | 0 | 3 | .73 |

If a test covers a whole triple, a guaranteed answer suffices.
Otherwise use the first applicable row. When the entire query
is accounted for, including assigned extras, use the actual
answer with hit prediction u. If there are unprocessed groups
use silent assignment or a hit on the selected positions as in
section 4. A silent assignment leaves this same test pending.
It arises only on at least four groups under the stated order.
The number of labels has not decreased, since the newly assigned
items were not fixed publicly. Continue with this query.
One can equivalently restart with a minimum tree after the
silent step, which has not changed the public constraints.

If exactly two members in one triple are tested without extras,
use section 5. If just two fresh triples are touched, one each,
use J of Hidden triples, ignoring extras. A query with no
unfinished positions is an ordinary assigned observation.

In every remaining test first silently assign the contacted
waiting triples at their own means. A uses the positive law
with entropy at least W-.0951 in Hidden triples, so loses
at most .1701. F uses x defective and two independent .235
bits, earning more than .016. Old opening clauses are now
assigned clauses. With one fresh member remaining, apply
section 2. Otherwise perform the assigned observation.
Only the three cases of section 1 can charge. The two
members of a triple cannot be charged together.

## 4. Paying the table

Use the mass argument of Revisit section 3, writing z here
for the odds, so the multiplier is log z. Each assigned one
has mass z, each zero mass one, and each group of target t
and debt H has mass 2^H z^t. For every selected group cancel
one factor z in both input and output. Write U for its full
word mass, V for the part missing the selection, and Q for
the input mass, after cancellation.

| State | U | V for one | V for two | Q |
|---|---|---|---|---|
| A | 3+3z+z^2 | 2+z | 1 | 2^(W+.075) z^(mu-1) |
| F | (1+z)^2 | <=1+z | <=1 | 2^1.557 z^.47 |

A fresh group uses the A row with a smaller Q. For a product
multiply the columns, using the applicable V per selection.
For the second column of misses in F, V vanishes if x is
selected. At fixed number of F groups the largest product
bound takes A first on the single selections.

At each multiplier, a selected assignment with actual answer
has output mass 2u U - 2(2u-1) V when the tested padding misses,
and 2u U otherwise. Extras can only help since u>=1/2.
Alternatively the reference probabilities of silent assignment
and a guaranteed hit are 2(1-u) and 2u-1. Multiply the hit
term by two for depth. This gives the same formula and may
ignore all extras. The positivity requirement used on a hit
becomes an assigned clause.

When k>0 allow the k assigned labels to be redrawn. Condition
on the remaining assigned list. If the all-good pattern is
allowed, every pattern is allowed by monotonicity. Recalculate
all states at each pattern. In passing from all good to any
hitting pattern only changes F to A are possible. For z<=16,
Q_A >= Q_F. Untouched group factors therefore do not decrease.
When z is in [2^-24,16], the checks below give

    2u U' >= Q',
    2u U - 2(2u-1)V + w 2u U' >= Q + w Q',
    w=(1+z)^k-1.

Unprimed quantities are at all good. Primes range over every
product with at most as many F groups. For k=0 use only the
unprimed comparison. The first inequality by itself covers
the case of no all-good pattern. Otherwise factor out the
untouched masses at all good. Each hitting pattern contributes
at least its pattern mass times the smallest primed surplus.
Their pattern masses sum to w. This proves domination in
every fiber even for overlapping triggers. The selected
assigned items may include any of the opening partners.

For clarity, the score is depth plus change of assigned
entropy and expected debt. Add the multiplier times expected
change of assigned weight plus group targets. At fixed outside
list the old conditional entropy and mass terms are bounded
above by log input mass by log-sum. Normalize the weighted
output masses to attain log output mass with the reference
log probabilities. With the actual answer, the reference
log term after averaging is at most minus its actual entropy.
With public modes the divergence to the reference bounds
the mutual information cost. These are precisely the two
uses of log-sum in Revisit. No newly assigned pattern has to
agree with old private values, only with all public restrictions.
The compact convex hull argument of Public mean gives a
nonnegative score at zero expected weight change conditional
on the public history. A vertical separating direction can
be perturbed as there. This uses the true scores after
averaging and independent public mixing.

## 5. Bare double contact

For x and one companion require a hit, using mass 2(U-V).
In F use V=0. Either naming of x is allowed on a fresh triple.
For the bare query b,c after the opening use prediction .565.
On a miss the only word is x alone defective. On a hit project
the positive pair b,c. The pair is isolated, since the only
extra clause involves x and old assignments. Assign x and the
spare. The output mass divided by z is

    2[(1-.565)+.565*2 L (1+z)],

where L=1+z in A and z in F. The extra factor two is for
the projection. These masses dominate Q at every multiplier.
The projected and unprojected branches are different public
answers, so one uses the joint entropy of the answer and
assigned word minus the answer entropy. This is the same
argument as section 4, without a redraw. This case does not
presume that a padded hit identifies a positive pair.

## 6. Tails, arithmetic and exact count

Outside the checked interval retain old padding. For small z
each Q is at most 8 z^.25 <= 1/8. For large z, Q<=8 sqrt(z)
and U>=z^2. Even 2(1-u) times the full product suffices
in the table. The bare joint has constant term .87 and
leading coefficient 2.26, and the guaranteed bare hit has
constant and leading coefficients at least two. The same
tails apply.

Run python -B -m unittest test_three_labels test_hidden_triples
test_anchor test_pendant on one line. The first test checks
1793 points spaced 1/64 apart in log z. Each numerator in
the comparisons is a polynomial with nonnegative coefficients
of degree at most six, since U-V has nonnegative coefficients.
Its base-two log has second derivative at most 36 ln(2)/4
in log z, by the variance formula. Log denominators are
convex. The endpoint factor 1.001 exceeds the chord error
factor exp(36 ln(2)^2/(8*64^2)). The arithmetic uses the
directed log intervals of Exact scores and powers of Anchor
with an upper relative allowance 10^-12. Bounds on z use
72 fractional bits. The lower evaluation of a numerator
including a subtraction uses the same lower z throughout,
so monotonicity applies to the combined polynomial.
The word tests and estimates do not formally verify the
entropy transfer or the preceding prefix.

Use the incidence cutoff, buffer and block reports of Revisit
section 6. Every new trigger has at most two assigned partners.
A redraw changes at most three old labels and hence O(n^(1/5))
group descriptions after freezing high incidence labels.
Remove revealed goods from padding and answer any known hit.
For a waiting group a revealed padding hit means A permanently,
and a completely removed padding with no hit means F permanently.
Every remaining group has an interval of feasible weights
and an interior target a fixed distance from both ends.
The projection steps consume boundedly many labels and their
booked weight is included in discrepancy. All modes lift
before stopping. There are O(n) operations, since silent
assignments consume groups and each paid depth reduces
remaining height. Distinct terminal assigned lists give
distinct feasible completions of the current problem. Thus
the same argument bounds terminal losses, reports and hub
disclosures by O(n^(4/5)).
