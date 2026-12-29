# One remaining path length and a sharp local obstruction

Unreviewed AI-assisted research draft. This revises [Reopening
assigned positions](REOPEN.md). The statements use its conditional
entropy comparison, including the O(n^(2/3)) count error. They do
not settle the asymptotic conjecture.

## 1. What remains in this family

Consider tests of pending path positions and assigned labels, after
removing known goods and skipping forced tests. The supported paths
P_m have 2 through 27 edges. The comparison now pays every such
contact touching a path, with one possible exception.

* The test consists of one endpoint x of P_2 and one assigned y.
  The active positive clauses constrain y. Even here the old
  sufficient conditions from Reopen remain available. In particular,
  if f is the probability that setting y good would violate an
  exterior clause given the other assigned values, only
  .000001 < f < .205 needs further work.
* A uniform allowance of .062205 tests suffices in this exception.
  The previous allowance was .081. Section 4 gives an almost
  matching obstruction for a specified local menu.
* There is no charge if y belongs to an active positive clause of
  size 2, 3 or 4 whose other labels occur in no other active clause.
  Here y itself may occur elsewhere. This last test uses more of
  the exterior than the menu in the obstruction.

A paid move can assign a component without spending depth. In that
case the query must be reconsidered. This result makes no assertion
that all other pending types in the full argument are covered, or
that the remaining charges are sublinear.

## 2. Table change and the two closed lengths

Use Reopen throughout, including H(P_3)=3.287, with these changes.

| Path | Mean M | Price H | Premature assignment allowance |
|---|---:|---:|---:|
| P_4 | 3.063 | 4.2905 | .130 |
| P_6 | 4.314 | 6.307 | .105 |

In particular the allowance for discarding P_4 early rises from
.105 to .130. Do not apply the new table partway through a history
priced with the previous one. The new parameters jointly change
the payment when a P_6 miss leaves P_4. Changing just the price
of P_6 can instead leave the preceding arm move unpaid.

Here and below logs are base two. Write p=(3-sqrt(5))/4 and q=1-p.
Use Reopen's support test (1) at all z>0. For a path let A be the
sum of (pz)^weight q^(size-weight) over its allowed assignments,
and N the part with the selected endpoint good. Write F=q+pz and
G=H+log A-M log z. For one assigned partner the no-test and
full-assignment hit bounds are at least

    G,    G+1+log(1-qN/(FA)).

For P_6 the first suffices up to z=1.046 and the second above
that split. For P_4 use the first up to .950 and the second
from 1.160. Between these splits use the miss retaining P_2
and the full-assignment hit. As in Reopen section 6 the bound is

    G+1-log(1+N/D),   D=pqz 2^(-H(P_2)) z^M(P_2).

In both calculations the allowance is zero. The verifier uses the
log derivative signs and rational interval method of Reopen. It also
checks the odd lengths again, including the P_7 calculation, and
the synthetic unconstrained-bit tests for all longer paths.

The earlier conditional endpoint policies are superseded on the
closed lengths. In particular, a previous high-miss witness for
P_6 fails with the revised parameters. The new unconditional
bound above replaces it. For P_2 the old sufficient ranges for
the actual probability that y is good, at most .57 or at least
.995, are retained. This probability is different from 1-f.

## 3. P_2 with an exterior partner

Let the path be x-b-c and the query be {x,y}. Write X for all
assigned labels except y. Its two possible contexts are unforced
(both values of y are allowed) and forced (only y=1 is allowed).
These are logical fibers before imposing the common exact count.
The path and y need not have independent posterior laws with the
rest of the problem. Put

    M=1.680,  H=2.164,  R=M(P_3)=2.410,  K=H(P_3)=3.287,
    r=pz,     A=r F^2 + q r^2,     N=q r F,
    D=q N,    J=2^(-K) z^R,        T=2^H z^(-M).

For each public option the following entries are its tilted masses
divided by the old conditional mass of y, before multiplying by T.
This is the convention of Reopen section 3. A zero denotes an
unavailable option in that context.

| Mode | Unforced | Forced |
|---|---:|---:|
| Assign everything without a test | A | A |
| Hit and assign everything | 2(A-D/F) | 2A |
| Miss and assign the spare | 2D/F | 0 |
| Hit and keep an isolated P_3 | 2J/F | 0 |
| Set y defective, hit, keep P_2 | 2r/(F T) | 2/T |
| Set x defective, hit, project b,c | 4r^2 F | 4r^2 F |

On a miss, x and y are good, b is defective and c is free. This
gives D=q^2 r F. For the fourth row require all old clauses
containing y to hit without y. This public restriction is allowed
on the unforced context, since all supported X selected for this
option satisfy the shortened clauses. Now the new positive pair
xy makes an isolated P_3. The fifth row includes the retained P_2 factor 1/T.
On the last row the isolated positive
pair b,c reserves a defective and a depth unit, leaving a spare.
The old y can be redrawn within its fiber. All rows retain X.
The selection rule is allowed to depend on X and pays the
information cost in Reopen.

Define z0 by J=D. It is unique since the logarithmic derivative
of D/J is 1+r/F-R<0 and the ratio ranges from infinity to zero.
The verifier gives

    1.17936 < z0 < 1.17937,
    .062202 < delta = -log(T(z0) A(z0)) < .062205.

For z<=z0 use the first row. The log slope of TA is increasing
since its derivative with respect to log z is proportional to a
variance. The slope is negative at z0. The resulting bound is at
least -delta.

For z>=z0 use reference probabilities J/(J+D) on the second row
and D/(J+D) on the fourth. In either context the resulting weighted
mass, including T, is

    2 T A / (1+D/J).

At z0 this is TA. Its logarithmic slope is

    slope(TA) + [D/(D+J)] (R-1-r/F).

From z0 to 2 the first term is greater than -.17, the fraction
exceeds 1/3 since D/J>1/2 at 2, and r/F<.33. Beyond 2 the
first term is positive and the second stays positive. This
proves the uniform allowance by the support argument. The
reference probabilities do not purport to be the probabilities
in the final mean-matched policy.

## 4. Why optimizing this menu alone stalls

This is a sharp statement for the abstract one-step problem with
the six rows above, the given prices, no changes to X, and
arbitrary input distributions. No reachability in a long adaptive
history is asserted.

Evaluate all quantities at z0. Give the forced context probability

    f0 = 1 - A F/(2D) = 1 - A/(2q^2 r).

It lies between .04362 and .04364. Within each context give y the
normalized tilted law. In particular in the unforced context its
defective probability is r/F. Such fibers occur for instance with
one old positive five-set containing y. The other four labels
can be all good with probability f0 and have exactly one defective
otherwise. Leave enough untouched positions outside this local
description for count slack if needed. The obstruction concerns the
local score with this input law, without a claim about how to
generate the law from a saving tree.

For each of the first four rows the arithmetic mean of its two
entries under these context probabilities is A. For the second
row this uses (1-f0)D/F=A/2. For the fourth it uses J=D. The
last two rows have strictly smaller means, checked in the verifier.

For clarity, the converse uses an upper bound rather than the
sufficient test alone. Take any channel choosing the public mode
given X, with marginal probabilities s_o. Even if the old y is
used as additional randomness this induces such a channel. Add the
multiplier log z0 times the discrepancy in the required mean.
For the old y the log-sum identity is exact under the chosen law.
For the new assignments the log-sum inequality is an upper bound.
The public information cost I(X;O) is the expected divergence of
the conditional mode probabilities to s. Applying the same log-sum
inequality over modes bounds the perturbed gain above by

    E_X log( T sum_o s_o entry_o(X) )
       <= log( T sum_o s_o E_X entry_o(X) ) <= log(T A).

The multiplier vanishes for a mean-matched policy. Thus the best
uniform allowance for this menu is delta, within the stated price
precision. In particular a new option or a restriction on the
actual histories is needed to get zero. This does not lower-bound
the loss of any other comparison, or upper-bound a group-testing
decision tree.

## 5. A larger exterior block that pays

Suppose y occurs in a positive clause of size k between two
and four, with k-1 other assigned labels that are private to that
clause. Reopen the entire clause. Other assigned clauses can
still force y. Conditional on the rest of the assigned list,
either y is forced or the only requirement on this block is the
positive k-set. The latter case is worst for a private hit on xy.
Under the tilted law it has probability

    Pr(y=1) = (r/F) / (1-(q/F)^k),

which is smallest at k=4. Thus it suffices to use k=4 as a
lower comparison for the hit. No-test assignment still gives TA
in either context.

In odds w=r/q let a be the path count polynomial, d the positive
four-set polynomial and c the joint count polynomial with the
additional positive pair xy. Then

    a=w+3w^2+w^3,    d=(1+w)^4-1,
    c=a d - (w+w^2) ((1+w)^3-1).

The subtraction fixes x and y good. The hit bound before taking
a log is 2 T q^3 c/d. Up to z=.9446 the no-test assignment
pays. At that split the hit bound has log greater than .066.
Its log derivative has numerator

    (w c') d - c (w d') - M c d.

All coefficients after shifting the origin to the split odds
are nonnegative. Thus the hit bound pays on the remaining range.
Both modes simply assign the selected block and path, so extra
query positions do not affect the proof.

Here the maximum number of reopened labels increases from three
to four. The feedback proof in Reopen section 2 works with this
new constant. The four-label move returns no positions to pending
status. It consumes the path even on the no-test option. The
same cutoff buffer and O(n^(2/3)) error apply.

## 6. Checks and dependencies

Run python -B -m unittest test_last_path test_reopen test_mixed_paths
test_path_crossings on one line in this directory. The new tests
install the changed rows temporarily and restore them afterward.
They check the inherited single-component and crossing menus,
revised discharge costs, interval witnesses, derivative signs,
short-path bracket and direct counts. The P_6 result is checked
both by the raw one-bit interval test and the direct split.
For P_2 the tests also retain the old f threshold and the
conditional miss-probability criteria. They do not require every
old witness to work under the new table.

The verifier uses the same rational proxy and directed logarithms
as Reopen. One may use the proxy throughout the local support
calculation and return to the original linear prices after mean
matching. The local price error is below 1e-12, and the bracket
test reserves more than 1e-8 at the two stated delta endpoints.
For the fifth row in section 4, multiplying its average by T gives
at most 2(f0+r/F)<.9, while TA exceeds 2^(-.07)>.9. The sixth
row is checked directly against A.

The computations do not independently prove the entropy and
separation arguments, the exact-count transfer or the earlier
prefix lemmas. No priority claim is made.
