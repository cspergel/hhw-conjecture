# Paying for queries that touch many unfinished groups

Unreviewed AI-assisted research draft. Use the policy and notation
of [Hidden triples](HIDDEN_TRIPLES.md). A group here is an intact
triple or a two-position remainder, irrespective of hidden status.
Width counts distinct groups, ignoring assigned padding.

**Result.** In this comparison no query of width eight or more
needs to lose anything. The same holds at width six or seven
if even one contacted group is an intact triple. There is no
bound on the assigned padding or its prior use. This is a local
statement and leaves the asymptotic conjecture open.

## 1. Two possible subset sizes

At a test, before any of its operations, publicly choose g
contacted groups and one tested member per group. Order these
groups publicly. In the short mode assign the first three groups.
In the long mode assign all g. Require the chosen members in
the assigned groups to give a hit between them. This suffices
for the actual test. Ignore every other position, keeping the
other groups as they were. The mode is public, but need not be
chosen independently of the old hidden list Y.

All gains below are in addition to the old debt, in bits.
The reference probability is for the short mode.

| g | Reference | Hypothesis | Gain at least |
|---|---|---|---|
| 8 | .555 | None | .0065 |
| 6 | .130 | No supported list has six active pairs here | .0235 |
| 6 | .210 | None | .054 - .092 u |
| 7 | .438 | None | .048 - .058 u |

Here u is the conditional probability of the union of two
events among the g groups. Either all are active pairs, or all
are inactive and all chosen members are free. For example, in
the last row it suffices that u <= 24/29. In the second row
one can include a contacted intact triple among the six.
Additional groups can be ignored.

To apply a row, replace the entire step of Hidden triples and
add the displayed gain in expectation. Do not count J,K,P,C,R
on that step. This convention applies also to sections 3 and 4.
The new assigned words are appended to Y. Unchosen groups are
not visited for purposes of the loss classification. Use a
stop buffer of 100 instead of 30 since up to 24 positions
can change at once. The other stop arguments are unchanged.

## 2. Verification of the mode cost

Condition on the public history and then a particular Y.
A mode and its complete new word have a joint law. Let D
denote its mode marginal and R the reference distribution.
For this list use the score

    1 + entropy(new word | mode,Y) - E[debt removed | Y]
        - KL(D || R).

The first entropy here is evaluated at this particular list.
Averaging pays the actual information lost from Y since the
average divergence is I(Y;mode) plus the divergence of the
average mode law from R. The answer is always positive.
Match the old target in conditional expectation at this Y,
averaging over both modes. Equivalently the mean of the
weight assigned minus target removed must vanish. This is
enough for the stopped martingale. There is no need to
match the two modes separately. Only the mode and the test
answer become public, in addition to the usual stop decisions.

For either prefix of groups let i,j,k,f be the numbers of
active triples, active pairs, inactive free selections and
inactive forced selections. Keep all other forced bits and
use independent p-bits for unselected free positions in
inactive groups being assigned. These factors cancel.
With w a counting variable the total and miss polynomials
for the remaining positions are

    C=(3w+3w^2+w^3)^i (2w+w^2)^j (1+w)^k,
    N=(2w+w^2)^i w^j if f=0, and 0 otherwise.

The target is m=i mu+j(1+p)+k p on n'=3i+2j+k positions.
Use a tilt z>0 on the words counted by C-N, with individual
weight p^a q^(n'-a) z^a for a ones. Write Z for the sum of
weights. The expected excess weight is delta=E[a]-m.
Before the mode cost the corresponding score, plus
delta log(p/q), is

    1 + log Z - E[a] log z + i - j log(2p).

Indeed each active triple subtracts one from its linear debt
and each active pair subtracts -log(2p). The extra linear
term cancels at zero average discrepancy.

The verifier proposes a rational tilt and a rational short
probability, then evaluates the two scores including the
reference cost. It brackets zero expected discrepancy with
two such laws and interpolates. This is a private mixture.
The score is concave in the joint law because the mode entropy
in minus KL completes the conditional word entropy to the
joint entropy, and all remaining terms are linear. Thus the
interpolation gives a lower bound without revealing a coin.
The all-forced profile already has zero discrepancy.

There are 20 possible profiles for the first three groups
and 56 for the next five. This gives 1120 checks at width
eight. For width six the second row uses 399 of 400 checks.
The third and fourth rows cover all 400 and 700 profiles.
In these rows the two exceptional profiles have score at
least -.038 and -.010 respectively, and all others earn at
least .054 and .048. The groups can be arbitrarily correlated.

When all g selected groups are pairs, write A for the
probability of all active and V for that of all free selections
in inactive pairs. By varying the reference we get further
sufficient conditions for nonnegative gain.

| g | Reference | Condition |
|---|---|---|
| 6 | .103 | A <= .44 |
| 6 | .480 | V <= .19 |
| 7 | .390 | A <= .55 |
| 7 | .530 | V <= .26 |

Each row takes the score of the indicated exceptional profile
at its probability limit and checks it against each other
profile, which must also pay by itself. Thus a loss at width
seven requires both A > .55 and V > .26 under these rules.
The conditions need not be necessary for payment.

## 3. Other private hits

For smaller subsets, assign all g selected groups with the
same hit requirement. There is only one mode. When f>0 just
assign each active group separately at its silent cost as in
Hidden triples. Otherwise use C-N as above and match the
target by mixing two tilts.

| g | Sufficient condition on every list with f=0 | Gain |
|---|---|---|
| 2 | At least one active pair or two active triples | .190 |
| 3 | At least one active group | .094 |
| 4 | At least one active group | .196 |
| 5 | At least one active group | .029 |
| 6 | At most four pairs among the selected groups, on all lists | .077 |

For g=5 one may allow all-free selections too if in that
case there are two additional free bits in the five groups.
Include them in the tilted law by multiplying both polynomials
by (1+w)^2 and adding 2p to the target. This earns at least
.075 in that case. For example two intact triples with at
most one previously processed member each supply the needed
spares when inactive with a free selection.

## 4. Answering instead of requiring a hit

Here take all contacted groups. Additional tested positions
in those groups and arbitrary assigned padding are allowed.
Use a reference hit probability pi >= 1/2. For a sampled
word use the actual answer. Subtracting the answer entropy
in the telescope is at least as favorable as adding the
expected log reference probability of the answer. Replacing
the actual answer by the OR of just the selected bits in
this log term only lowers it. Thus multiply the hit word
weights by pi and miss weights by 1-pi. Use the same score
formula with this modified Z, now including the log prediction
instead of the mode cost. When f>0 use the separate silent
assignments and add 1+log pi to their net gain before depth.

Let h count guaranteed intact triples with at most one
previously processed position each, or any smaller nonnegative
integer. Then j <= g-h. When f=0 include l=max(0,h-i)
extra free bits as in section 3. This many are available
among the inactive triples. In particular these bounds hold
without any posterior restriction.

| g | h | pi | Gain |
|---|---|---|---|
| 4 | 2 | .77 | .008 |
| 5 | 1 | .94 | .059 |

The following additional sufficient conditions pay at least
zero. Here v is the conditional probability that every group
is inactive and every selected member free. For each row
the verifier checks the nonexceptional scores individually
and also mixed with the exceptional score at the limit on v.
The use of a reference prediction is important when averaging.
The conditional entropies of the answers given Y alone would
not account for the information about Y.

| g | h | pi | Maximum v |
|---|---|---|---|
| 3 | 0 | .821 | .146 |
| 3 | 1 | .759 | .198 |
| 3 | 2 | .765 | .248 |
| 3 | 3 | .773 | .288 |
| 4 | 0 | .945 | .195 |
| 4 | 1 | .881 | .488 |
| 5 | 0 | .995 | .060 |

## 5. Why the general cutoff is eight for this rule class

Here is a converse for a single step. Start with g pairs,
2 <= g <= 7, and test the second member of each. In hidden case
A of probability .67 all pairs are active. In case F of probability
.33 the first member of every pair is forced one and the second
is free. This is the form of the records after hits at first
members padded by a common y followed by misses at third members
of the original triples. The flag is y. This history has
positive likelihood in each case, so an appropriate initial
odds ratio realizes the indicated posterior in the abstract
comparison. No frequency under an actual saving tree is asserted.

Consider **any** public mode that does one of the following.

* Answer positively and assign a nonempty subset of whole pairs
  giving a hit on their tested members.
* Answer negatively and assign all pairs with tested members zero.
* Assign a nonempty subset of whole pairs without taking a test.

Allow arbitrary joint distributions and arbitrary dependence of
the choice on y. The rule retains y, leaves unchosen groups and
the rest unchanged and matches the target in expectation given
y, across all modes. The public mode specifies the subset and
whether and how the test is answered. It may carry additional
information. None of these mixtures can pay the old debt in one
step, even without any imposed positive gain.

To see this, let R be the **actual** public mode marginal, so
the average mode penalty in section 2 is now exactly the mutual
information. Write z_A=1.937 and z_F=.288. For each y and mode,
sum over permitted new words the masses

    2^(depth - removed debt) (p z_y/q)^(weight - target).

Call this sum B(y,mode). For each y, adding the expected log
of the last factor to the score changes nothing by conditional
target matching. The log-sum inequality on the mode and word
then gives an upper bound on the average score of

    E_y log(sum_m R(m) B(y,m)) <= log(sum_m R(m) E_y B(y,m)).

For a single pair before depth, the full and miss factors are

    A   z_A^(-p) ((2q+p z_A)/2, q/2),
    F   z_F^(-p) (q+p z_F, q).

For example, A has words 10,01,11 and debt 1+h(p).
F has words 10,11 and debt h(p). The forced one cancels.
For k pairs take kth powers of the full and miss entries
separately. For a hit take twice their difference. For a
miss take twice the miss power with k=g. For a silent step
take the full power. Restrictions on the word support can
only lower these sums. The verifier checks the .67/.33
averages for every k through seven. They are below .996,
.87 and .95 respectively for the three allowed types.
Thus even the upper bound is negative.

This proves sharpness for the stated public subset and
conditional target rules. It does not exclude matching the
target across hidden lists, changing the old assigned bits,
retaining a different kind of group after contact, or pooling
gains over several tests. The threshold concerns a proof
method, not the complexity of an OR test.

## 6. An obstruction at three

One cannot remove every posterior restriction just by choosing a
better complete assignment. Consider the following abstract input
to a local rule. There are three triples (x_i,b_i,c_i). Each
has previously recorded a hit at x_i padded by the same assigned
bit y. If y=0 each x_i is forced one, otherwise all triples are
active. Test the three b_i together. Require the rule to preserve
y, assign all nine bits, use only the one test, change nothing
else, and match the target even just in overall expectation.
We do not require this posterior to be reached under a particular
prefix or claim that the tree itself suffers a loss.

Take t=.19, r=1-t. For a comparison law Q use independent
t-bits on the six free bits if y=0. If y=1 use independent
triples of t-bits each conditioned to be positive. The two
miss probabilities are

    a=r^3, b=(1-t/(1-r^3))^3.

Use Pr(y=1)=rho=(a-1/2)/(a-b) in the input and Q. Thus the
answer under Q is fair. For any candidate law L with this
same y marginal, the conditional entropy of its word given
y is its conditional cross entropy against Q minus KL(L||Q).
The gain 1-entropy(answer) is at most this KL by projecting to
the answer. Revealing more public information cannot improve
the bound for a complete assignment.

Write m=(1-rho)6p+rho 3mu and n'=6+3rho, excluding forced ones.
The log of Q is affine in the weight with the same slope in
both cases, so the score is at most

    -m log t - (n'-m) log r + 3rho log(1-r^3)
       - (1-rho)6h(p) - 3rho W < -.02560.

Here h(p) again denotes binary entropy. This calculation does
not impose a target on Q. It rules out this one local rule
class. Keeping conditional groups in play, as Hidden triples
does, avoids having to charge the full assignment immediately.

## 7. Checks

Run python -B -m unittest test_hidden_triples test_group_width
test_eight_groups on one line with assertions enabled.
The rational calculations use the fixed proxy for p from
Pending. The exact p differs by less than 10^-19. Tilted
laws and mode probabilities are fixed rationals after proposal,
so only targets, debts and linear corrections need adjustment.
With at most 24 bits the target error is below 10^-16 and the
debt error below 10^-14 by the log derivative on [.19,.82].
Brackets have slack above 10^-8 on both sides and endpoint
scores differ by less than one, so interpolation error from
the target shift is below 10^-8. The directed logs of Pending
have error below 10^-12 each, covered by the verifier guards.
For the separate silent costs use the bounds of Hidden triples.
The tests check these finite inequalities, not the global tree
comparison or any claim that the remaining losses are sublinear.
