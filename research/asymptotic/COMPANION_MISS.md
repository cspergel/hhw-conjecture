# Charging only a companion miss

Unreviewed AI-assisted research draft. Continue the policy of
[Two partners](TWO_PARTNERS.md). The sharp limit in
[Two-test limit](TWO_TEST_LIMIT.md) concerns a block beginning
at the opening. Here the opening has already been processed.
There may have been arbitrary intervening steps preserving
the waiting group. The forms below use different sampling
laws. The asymptotic conjecture remains open.

## 1. Result

On a remaining three-label test b,t,u let x be the previously
probed member, c the third member of its triple and y the
original assigned partner. The two assigned labels t,u are
unlinked. Omit the C,R entries of this test in Two partners
and choose one of the following replacement costs publicly
before its answer. Subtract expected costs from the height
lower bound. Every rule assigns the entire triple.

| Choice | Cost |
|---|---:|
| Flat | .059 |
| Negative answer only | .212 if negative, zero otherwise |
| Sole defective only | .368 if negative with x the sole defective, zero otherwise |
| Return after miss | Zero if the condition below holds |

The third row refers to the actual private word at assignment,
before any subsequent redraws. Its charged outcome has b,c,t,u
all good and x defective. It does not require the original
partner to be good. Do not take the minimum of the realized
costs after seeing an answer or a private value.

For the last row inspect the current tree. If the negative
child of this test starts with **any query containing x**, use
the return rule. On the negative branch require x defective,
assign c and use that next query for a guaranteed hit. It
contributes no further gains or charges, even if it touches
other groups. No extra public group constraints are imposed
on its other labels. If no such query is available do not
use this row. This is a conditional improvement, not a claim
that optimal trees must return. In particular it uses depth
outside the block of Two-test limit.

The flat or miss rule can be used throughout. Alternatively
one can charge three-item losses only on the indicated sole
defectives, skipping even these when a return is guaranteed.
The singleton and pair terms are unchanged.

## 2. Calculation

Use the odds and masses of Two partners, with hit prediction
r>=1/2. Reconsider all three assigned labels y,t,u together.
Use a row (I,J,K) to mean 2r J+2(1-r) K >= I. A cost in
bits adds to the target score for this comparison. Hence a
uniform cost f multiplies both outputs by 2^f, and a cost
depending on the word multiplies just that word's mass.
This follows directly by adding the cost to the conditional
entropy objective before normalizing. Upper rounding of a
cost weakens a lower bound on height.

Let h and k be the adjusted missed masses in states A and
F respectively, after dividing out z. The flat adjustment
is separate.

| Rule | h | k |
|---|---|---|
| Flat | L | M |
| Negative | 2^.212 L | 2^.212 M |
| Sole | L+.29 | M+.29 |
| Return | 2M | 2M |

Indeed the missed words on xbc are 100,001,101 in A,
and 100,101 in F. Word 100 has divided mass one.
The sole adjustment uses log2(1.29)<.368. The return
restricts to 100,101 and counts a further depth. This is
a single bounded step including the actual next query on
a miss. Use the current optimal tree until after that query,
then resume on the restricted public family. The imposed
condition on x is a positive singleton clause and is public
on this branch. The change in mean includes all assignments
in the step.

When the all-good pattern on y,t,u is permitted, all eight
patterns are permitted. The row is

    ((B+z A)V, (V+z U)V-(M+z L), k+z h).

Otherwise if t,u can both be zero, this requires y=1.
Bundle the four patterns with y=1, cancelling its weight.
They give the row

    (A V, V U-L, h).

All remaining patterns hit the padding. Check also
(A,U,0) and (B,V,0). No other unfinished group depends
on these three assigned values. Both the all-good and
restricted cases must work with the same r. These rows
also explain why charging a sole defective can work even
though that outcome has only a single word.

Run python -B -m unittest test_companion_miss test_two_partners.
As in Two partners the checker intersects prediction
intervals for common endpoints, with factor 1.0009.
All numerators after expansion have nonnegative coefficients
and exponent width at most six. On the tails keep padding
and use r=.6. For the return in A the adjusted missed
mass 2M is at least L, and in F it exceeds M. Thus the
old tails still suffice. The three-label redraw limit and
the stopping error are unchanged. No general bound on
the number of charged events is known from this argument.
