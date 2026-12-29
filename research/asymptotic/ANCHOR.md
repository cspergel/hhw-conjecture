# Closing the path comparison with an assigned root

Unreviewed AI-assisted research draft. This replaces the path
policy of [Five Pool](FIVE_POOL.md). It uses the new
[one-private-endpoint lemma](PENDANT.md). No pool-size bound,
private companions, or reserve from earlier tests are needed for
the assigned partner. The result is about paths. The general
asymptotic conjecture remains open.

## 1. Statement

Use the noiseless fixed-count height model of [Pending](PENDING.md).
Start with any number of pending paths P_m (m positive pairs,
2 <= m <= 27), free positions, and assigned positions carrying
arbitrary positive clauses among themselves. Keep a single exact
total. The assigned list Y is hidden data, supported on its logical
constraints, with no assumption of independent values. As in
[Reopening](REOPEN.md), assume the expected absolute difference
between the remaining required weight and the sum of unassigned
target means is O(n^(2/3)) initially. Here n is initial size.

**Path theorem.** Under the comparison hypotheses above, minimum
height is at least

    entropy(Y) + sum W(s) - O(n^(2/3)),

where the sum includes all paths and free positions. Use base-two
logs, p=(3-sqrt(5))/4, q=1-p and

    W(s) = -M(s) log p - (size(s)-M(s)) log q - H(s).

Use the Five Pool table with P_2 changed to (M,H)=(1.7016,2.175)
and P_4 to (3.073,4.2955). Free positions have (p,0).
There is no restriction on the adaptive queries in this theorem.
In particular a test can reuse a position that has already
participated in a paid contact. In larger inventories use the
same policy on queries involving only these types and the new
state below. Other types still require separate rules.

The change is to keep the partner y assigned after a hit while
leaving its attached path pending. The mean and price of the
three remaining positions depend on its hidden value. There
is no public disclosure of y. This distinction lets the same
move handle both a positive six-set and much more complicated
obligations at y. It also avoids treating the hit as an isolated
four-position path when exterior clauses still use y.

## 2. The new state

Call the state an anchor. Its clauses are yx, xb, bc. The
assigned root y may occur in any old assigned clauses. The three
pending positions x,b,c occur nowhere else. A root belongs to
at most one anchor. Use M,H for the new P_2 parameters and put

    m0 = 2.425,  m1 = 1.455,  c0 = .7379,  c1 = 1.677.
    M_i = m_i,   H_i = H+1-log(c_i),   i = value of y.

Only x,b,c receive this conditional price and target. Keep y in
the assigned entropy term. When y=0 the three positions require
x defective and bc positive. When y=1 they require just xb and
bc positive. Thus the conditional weight intervals are [2,3]
and [1,3]. The targets are strictly interior.

Preserve a root and its state through moves not selecting them.
Do not use a live root as ordinary padding to be redrawn. If it
is proposed in a test, count it as an anchor contact even if its
value happens to be determined. One may always retain the old
clauses and constant values in the representation. If a subset
hit is used, ignore other labels entirely. Assigned clauses may
link different roots. A private hit adds only its chosen positive
restriction, which implies the actual answer.

### Why the conditional prices work

Use expected W, with hidden root values in all unresolved anchors.
In a local replacement retain the other assigned data X. Erase
the selected roots and any selected ordinary assigned labels B.
For each X take the increasing family of allowed old words on B,
before imposing the total. Each selected old state has a factor

    z^M 2^(-H)

using its target and price at that old word. Multiply these factors
by (pz)^weight q^(size-weight) for the word, then sum over the
allowed old words. This gives the input mass. Use the same rule
for each output mode with its new states and assigned words,
including fixed bits in the word weight and multiplying by 2 to
the power of the depth earned. Retained states on X cancel.

As in Reopening section 3, it suffices for every z>0 to find
public reference probabilities on the modes whose weighted
output mass dominates input mass **in each fiber**. To see the
extension, in the log-sum bound for the old word add the terms
M_i log z - H_i inside the expectation, using the actual old
values. In the output variational identity include the corresponding
terms at the new word. The change of assigned entropy is still

    entropy(new word | X,mode) - I(X;mode) - entropy(B | X).

The output mode kernel and new word law may depend on X. The
averaged divergence to the common mode reference probabilities
bounds I(X;mode). The multiplier log z now applies to the change
of fixed and assigned weight plus the change of pending means,
including the hidden means. All terms other than the channel
entropy terms are affine. Hence the same concave separation
argument yields a policy with nonnegative expected height payment
and zero mean discrepancy increment given public history. A
no-test full assignment can match the old target by retaining
old values and drawing conditional pending words at their means.
For menus with only a hit, the inequalities for all multipliers
already imply feasibility by the two limiting weight slopes.

The conditional inventory causes no cost on intervening observations.
Retained root values stay unchanged on the actual hidden sample.
Posterior changes of their expected W telescope by iterated
expectation. Conditional on the assigned list the pending feasible
weights still fill an interval, including for the anchors. Use the
300-position buffer and randomized block reports in Reopening
section 2. The anchor increments are bounded and have conditional
mean zero given the public past. The same O(n^(2/3)) expected
terminal discrepancy and information cost follow. All conditional
means are a fixed distance from both endpoints, so only O(n^(2/3))
positions in expectation remain pending at stop. Height at stop
dominates assigned entropy as every supported assignment has a
completion. Zero-depth moves consume pending positions, and only
test-bearing moves can replenish them, in bounded number per
test. This gives the claimed bound by telescoping. No limiting
independence or lower bound on the probability of revisiting a
particular root is needed.

## 3. Opening and retiring one anchor

For z>0 write

    r=pz,  F=q+r,  B=r(F+q),  A=r F^2 + q r^2,
    S=r A + q r B,   v=2^(-H) z^M,   v_i=c_i 2^(-H-1) z^m_i.

Here B,A,S are the masses of a positive pair, P_2 and P_3.
In the next table each pair of entries describes an unforced
root (both values allowed) and a forced defective root (divide
both sides by r). Set

    D=(q v_0 + r v_1, v_1),    R=(S,A),    I=(2 F r B, 2 r B).

**Opening.** On the exact query {x,y} with x an endpoint of
the pending path x-b-c and y an ordinary assigned position,
the input is (F v,v). Use the following alternatives.

| Mode | Output mass |
|---|---|
| Assign without testing | (F A,A) |
| Hit, assign all | 2 R |
| Hit, keep the anchor | 2 D |
| Miss, set b defective and assign c | (2 q^2 r F,0) |

**Retirement.** For a single tested position of an anchor with
no extras the input is D. In each row one can assign without a
test, with mass R. Additional choices are as follows.

| Tested | Options besides R |
|---|---|
| y | (4 q r^2 F,0), (2 r A,2 A), (2 r v,2 v) |
| x | I, (2 q r^2 F,2 q r F) |
| b | (2 F r B,2 r F^2) |
| c | (2 r A,2 r B), (2 q r B,2 q r F), (4 q r^2 F,4 q r^2) |

On y miss, x is defective and the remaining positive pair bc
can be projected. On y hit, assign or keep P_2. The x and b
hits are full assignments, and x miss fixes y,b defective.
The c row uses a hit, a raw miss and a projected miss. For the
last, c is good and b defective. The old xy pair remains, with
x now private. Apply the pendant lemma to reserve x defective
and one more depth unit, leaving y in its old clauses. The input
count slack ensures another good is available and the smaller
family is nonempty for the selected words. This projection is
public in the mode, not conditional on a hidden y.

**Padding.** For a selected anchor position and one ordinary
assigned partner w, use a no-test assignment or a private hit
on the two, even with extras. A sufficient comparison is

    input F D,    outputs F R and
    (2(F r A + q r^2 B), 2 F r (B+q r)).

The hit row uses c,w, which is worst in both ordinary root
contexts. Here w was counted as unrestricted. For the general
case condition on the rest and split according to w. The allowed
pairs (y,w) form an increasing family. Their sections at w=0,1
are empty, forced y or unforced y. Weight the displayed inequalities
by the masses of those sections, dividing out the artificial F
and restoring r for a forced root. The no-test and input masses
are exact. On the hit side this gives a lower bound. Indeed for
each y, any restriction on w only increases its tilted hit chance.
Equivalently, in the comparison replace the tested w by a fresh
independent bit of the same tilt. The anchor position marginal is
unchanged and the hit chance cannot increase. Endpoint c is worst
for an unrestricted y by path counts, and for y forced by the P_2
counts. The verifier checks the comparison coefficientwise for all
five nonempty increasing families and all four masks. Two distinct
positions inside one anchor suffice as well, by comparing to the
same row with an artificial independent bit and cancelling F.

## 4. Combinations and closure

For one anchor and one ordinary path, select one tested position
in each. Use a private hit assigning both components and the root.
The smallest anchor hit probabilities are at an endpoint of P_3
in the unforced case and at an endpoint of P_2 in the forced case.
For every path length and position the verifier checks the
tilted mass inequality in both cases. For two anchors select one
position of each and apply either a private hit assigning both
or no-test assignment of both. On the middle range the hit alone
suffices, enumerating the five possible increasing families on
the two roots. On the outer ranges each anchor pays raw assignment
in either context. To combine the raw inequalities first sum over
one root with the other fixed, then over the other with the first
fixed. All factors are nonnegative.

Prioritize these moves whenever there is an anchor contact.
Otherwise use [Mixed paths](MIXED_PATHS.md) and Reopening with
the revised prices. In detail, an interior position or two path
positions suffice with arbitrary extras, including the two P_2
endpoint split. For a single endpoint and two or more assigned
positions the unconstrained-bit comparison of Reopening section 4
applies. With one assigned position use the new opening on P_2
and the earlier zero-allowance comparisons on all other lengths.
An endpoint alone has the ordinary path menu. Free positions may
first be assigned at p. For assigned-only tests use the actual
answer with its at most one bit of entropy cost. These rules
leave only paths, anchors, free and assigned positions. A triangle
is cleared immediately as in Pending.

## 5. Costs outside the theorem

To use this variant with the wider table, double the new P_2 row
for TWO. On the test joining one off-path side of each of two
A_1 arms, allow a new pending link L=(7,9,112,144,34), mean 4.035,
price 5.164. These decimal masks use the bit order of Cross arms.
The joining pair has mask 34. This additional hit choice pays
the two-arm test together with the option of retaining two P_2
on a miss. The verifier replays the small and long menus, crossing
checks and all exact queries on L with only free extras, reducing
larger masks by containment. This is a separate price table, not
a change to already pending states. Some earlier numerical
witnesses are replaced by new pairs of options.

Premature full-assignment costs at most .127 for P_2, .135 for
P_4, .023 for L and .180 for an anchor. Do not count these costs
on the closed path inventory. They are fallbacks for unsupported
mixed contacts. No claim here that all such charges are sublinear,
or that the initial triple and exterior inventory reduces to
paths without loss.

## 6. Verification

Run python -B -m unittest test_pendant test_anchor. The main six
menus use the variable d=log z on [-4,7]. For each subinterval
the verifier finds one common reference mixture of at most two
options working in both columns at both endpoints. Each numerator
is a nonnegative sum of powers of z with exponent spread at most
five. Its log has second derivative at most ln(2) times 25/4 by
the variance bound, so it falls below its chord by at most
25 times squared interval width divided by 32. Denominator logs
are convex. The verifier reserves this gap using 2^u<=1+u for
0<=u<=1, plus a numerical guard. The two-anchor test uses spread
eight on [-1,3]. For the tails the raw no-test option suffices,
using the lowest and highest terms separately in each of rB and
A against v_0,v_1, and in A against v. The same checks allow
the early anchor discharge comparison.

For an anchor with an ordinary path, the verifier lower bounds
the log hit mass by an affine function of d via the same
mean-matched entropy check as Pending. For a sum of two input
terms with different exponents it checks each exponent with the
sum of the coefficients. This dominates the sum at every z.
The mixed weights in this calculation are just witnesses for a
support inequality.

The local verifier uses the rational proxy of test_pending and
binary exponentiation by repeated square roots rounded down at
96 fractional bits. Discarding fractional exponent bits beyond
64 and the at most 64 rounded products give relative error below
2^-58 per power. All other arithmetic in the interval check is
rational, all masses there are positive sums or zero, and the
1e-8 guard exceeds the proxy and rounding errors. The entropy
checks use the earlier directed logarithms and measure gaps
before accepting a floating-point proposal. The tests supplement
the proof and do not audit the prefix hypotheses.
