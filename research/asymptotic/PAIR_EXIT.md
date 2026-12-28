# A sharp cost for immediate assignment of a conditional pair

Unreviewed AI-assisted research draft. This addresses the c contact
at the end of [Remaining contacts](REMAINING_CONTACTS.md) and gives
a limitation of the entropy calculation itself. The sharpness claim
is for a local optimization over posteriors. No claim is made that
an optimal tree reaches its worst posterior.

## Bound

Use [Changing the pivot](SWITCHED_GATE.md) after the first miss.
Suppose the next contact with the remaining positive pair x,c is
an exact test of c plus assigned padding V. Intervening observations
are allowed. Either position may play the role of c. Use the current
posterior of the hidden assigned data Y. Write D for the subset of
the pair forced by old hits given Y, and beta for Pr(D empty).
Use the conditional targets and debts already in that draft.

The pair can be closed at this test for a charge at most

    min(p beta, L),    L = -p log2(1-r*),    r* = 2^(-1/q),
    .1522 < L < .1523.

Here p=(3-sqrt(5))/4 and q=1-p. This replaces both pair release
and the test. Do not subtract another test credit. As before,
if every possible D is contained in {c}, use a private hit for
free instead. If V is empty and c is never forced, beta<=.43
also suffices for a free exit. This includes situations where
only x had hits before the switch and c is now tested alone.

## Proof

Use the common prediction calculation of [Switch exit](SWITCH_EXIT.md)
with two bits, no contraction, and public miss prediction 0<r<1.
The score below is the expected depth plus assigned entropy gain
less the old debt, using cross entropy to lower bound the score.
Write h for binary entropy.

* If D is empty and V misses, give xc=10,01,11 probabilities
  qr,q(1-r),p. This has mean 1+p and entropy h(p)+q h(r).
  Subtracting debt 1+h(p) and including depth and log prediction
  gives p log2(1-r).
* If D={x} and V misses, take x defective and c an independent
  p-bit. The debt is h(p). The score is
  1+q log2 r+p log2(1-r).
* Otherwise the test certainly hits given Y. Use the standard
  pair release law, yielding 1+log2(1-r) less p if D is empty
  and less zero otherwise.

Average by the actual row probabilities. At r=r* the first two
scores agree at -L and the third is positive. At r=1/2 the
bound is -p beta. At r=.7 the first two scores exceed -.3318
and .2519 respectively, proving the favorable case when only
those two rows occur. All choices preserve the required mean
for each Y and append the pair without revealing the row.
The cutoff argument of Switched gate therefore still applies.

## Why a uniform zero charge fails for this calculation

Consider only an unpadded c test with D either empty or {x}.
Allow **all** immediate draws of both labeled bits supported
on the conditional pair and preserving its mean separately for
each Y. Use just one depth unit and the exact assigned entropy
change. The best guaranteed score over arbitrary such posteriors
is exactly -L.

Indeed, choose the empty-row probability

    beta* = (q-r*) / (q(1-r*)).

It is strictly between zero and one. On the forced row the mean
determines the law. On the empty row the probability of 11 must
be p. The only freedom is to split q as qu,q(1-u), possibly
with u depending on Y. At prediction r*, the score with this
split is -L minus q times the binary relative entropy of u
against r*. Thus even the upper bound on the exact score
obtained by optimizing needs care, since cross entropy alone
bounds it from below.

To see the reverse inequality, let y be the actual miss
probability. The difference between the exact and predicted
scores is the relative entropy of y against r*. Under the
reference split u=r* the miss probability is indeed

    beta* q r* + (1-beta*) q = r*.

The two joint laws have the same marginal on Y. Their relative
entropy is exactly the expected empty-row penalty above, since
they differ only in the split. Projecting to the answer cannot
increase relative entropy by the log-sum inequality. This pays
the entire difference. Equality occurs at the reference split.
Hence at this posterior no immediate draw in the stated class
earns a nonnegative score.

This obstruction does not cover delayed assignment, alterations
of the conditional targets, depth gains from logical reductions,
or credit from the tests producing the posterior. In particular
it is not a lower bound on the charge needed by a global proof.

Run python -B -m unittest test_pair_exit test_switch_exit.
The checks bound the constants with directed logarithms and
enumerate one overlapping padding pattern. The optimality
argument uses the analytic inequality above.
