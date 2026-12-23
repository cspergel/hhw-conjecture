# An information bound for repeated uses across many pooled tests

**Unreviewed research draft.** This complements [POOL_REUSE](POOL_REUSE.md).
It drops conditional independence between previously tested blocks,
at the price of weaker numerical bounds. Everything below is in the
public comparison law, before exact-count conditioning.

## Statement

Use a finite adaptive experiment. Just before an ordinary query with
one old padding bit u and one fresh recipient i, the new Gibbs block
is independent of the past including hidden old labels. The recipient
is a wing A or pendant P. After a hit, track the first later eligible
ordinary use of u as padding. Track at most one pending use per bit,
and count it before seeing the new answer. Any selection or retirement
rule must be public. Allow a new tracked interval after the reuse.

On every counted reuse require the live flip of [REUSE_WITNESS](REUSE_WITNESS.md)
with mass ratio at least z=.235, preserving the earlier recipient
value. Require access only to the usual public transcript, including
any auxiliary disclosures. Drop intervals where these rules fail.
Later ORs may mix any number of the old blocks. In particular they
need not leave the old recipients conditionally independent.

Write N_ij for the expected number of counted transitions from i
to j. Then

$$
.0080 N_{AA}+.0307 N_{AP}+.0009 N_{PA}+.0174 N_{PP}
\le \sum_t I(X_t;Y_t\mid F_t).
$$

Here F_t is public history just before an observation, X_t is the
vector defined below after any retirements and before new births,
and Y_t is the next public observation. Pad stopped runs with null
observations. Information is in bits. Each binary answer costs at
most one on the right, regardless of pool size. An answer independent
of the vector given history contributes zero. Public multi-bit
reveals must be included at their own information cost.

## A hidden Bernoulli variable

Let p be the initial probability the recipient is one. At a tracked
hit create the following auxiliary variable, never shown to the policy.

* If u is one, store the actual recipient bit.
* If u is zero, store an independent Bernoulli(p) draw instead.

Given u=1 the hit was automatic and left the fresh recipient
untouched in distribution. Given u=0 the dummy draw has exactly
that same distribution. Thus even conditional on the hit and all
earlier hidden labels the variable is Bernoulli(p). Insert it right
after the OR answer, before processing further disclosures. This
step would fail if one stored the actual bit in both cases.

At reuse let q be the public probability u is zero. The actual
recipient must be one on this event. The flip injects these cases
into cases with u and recipient both one, with mass at least zq.
Because the dummy was never consulted, the stored variable now has
public probability at least q(p+z) of being one. This argument
uses no independence between old recipients.

For next type A take q>.639 and for P take q>.739. The initial p
is about .269276 for A or .366832 for P. The lower bound exceeds
p in all four cases. The binary relative entropy from the initial
law is at least 2.88 times the squared gap by Pinsker in bits.
Rounding down gives the four prices above.

## Why correlations do not duplicate the budget

At each public history use the relative entropy of the joint
posterior of all active auxiliary variables from the product of
their respective birth laws. It starts at zero.

1. Inserting a variable as above adds zero.
2. Conditioning on a new observation raises this potential in
   conditional expectation by exactly the mutual information
   displayed in the statement, by the chain rule.
3. Removing one variable decreases it by its marginal relative
   entropy plus its mutual information with the remaining vector
   under the current posterior. Thus a counted removal pays at least
   the stated price. Uncounted removals cannot increase the potential.

For simultaneous retirements apply step 3 in a fixed order, taking
marginals without revealing the removed values. Nonnegativity of
the terminal potential proves the inequality. All conditional
laws are on the current public branch, so changes of dimension
create no additional entropy term.

## Limits

The single-test bound is much stronger when its hypotheses hold.
Here even a modest number of informative tests could cover many
reuses. A useful next estimate would bound this mutual information
by surplus already present in the rolling inequality. Counting all
answers at one bit each is too weak. No such surplus estimate,
transfer to exact counts, or high-fallback conclusion is claimed.
In particular the expectation here cannot simply be substituted
into the exact-experiment exception inequality in CHOICE.

Run python -B -m unittest test_reuse_information beside
[test_reuse_witness.py](test_reuse_witness.py). The
[tests](test_reuse_information.py) verify prices with rational
bounds and check the potential numerically on two pendant hits
followed by a pooled OR. The adaptive argument is mathematical.
