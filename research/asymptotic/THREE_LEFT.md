# Only pairs and assigned triples in the loss term

Unreviewed AI-assisted draft. Use the general comparison and conventions
of [Following bare partners](BARE_FOLLOW.md), with the following changes
throughout. This is another policy. It changes the prices, including
the value of a Bow. It does not prove that the total loss is sublinear.

## 1. Necessary inequality

Keep the same small-I exception, prefix, stopping mean, real law and
auxiliary law. Use V for unallocated values at the new prices. Then
a saving tree must satisfy

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C_full
      + E[V + .12 J + .32 K]
      <= lambda E[N_nonbare] + E[sum of shortfalls]
         + O(sqrt(n log(n+2))).

N_nonbare is unchanged in definition, with marks as below. The
remaining shortfalls can be taken to satisfy all the following.

* With a fresh member only a physical pair can cost anything.
  Besides N_nonbare the other possible partner is a side or end
  in one of the two marked components A and P below. The latter
  shortfall is at most .0357.
* With assigned positions alone only physical pairs and triples
  can cost anything. Each such shortfall touches A or P and is
  at most .0548. In particular no singleton can cost anything.
* Each A comes from a hit with a bare partner. Each P comes from
  a miss on one side of such an A. A given birth can participate
  first through A and then through P at most once each. Counting
  the fees separately does not impose any bound on the number
  of births.

These are statements about the comparison after deleting fixed
goods, with the same full logical families as before. They do not
restrict what can occur in the original optimal tree.

## 2. New prices

Use .053 per special spare from a pair and .093 per special spare
from a triangle, with the same .0001 pair audit probability.
These reserves work in place of the smaller ones. Pay for the
following ordinary isolated components in thousandths.

| Shape | Value |
|---|---:|
| immediate pair | 48 |
| immediate triangle | 320 |
| positive triple, three-edge path or Bow | 23 |
| five-edge path | 10 |
| seven-edge path or A_2 | 3 |
| Full | 14 |
| D | 36 |

Use no enhanced Bow. Basic residuals are evaluated at this table,
including D. Keep the A birth and price .0335. Add one more type
of mark P at .026. When the tested mask on A is a single side
(bit 2 or 4, row a), a miss leaves the pair from x to the opposite
side and the pair from x to e. This is an isolated two-edge path.
Put P on that residual and allocate its value to the miss. Only
this rule creates P. Other two-edge paths carry no such value.
If several A marks have that mask in a single test, apply the
rule to each of them. No other component can be joined to them
on a miss.

On a, improve the miss bound from .735 to .733. Indeed write
Q=1-z. The miss probability on the side alone is

    Q(1+Q theta)/(1+Q(1+Q) theta).

This follows by separating x defective from x good in the two
positive clauses. It decreases with theta and increases with Q
(the derivative numerator in Q is (1+Q theta)^2-Q^2 theta).
At t=.816 the mean equation gives z>.1903, proving the bound
by substitution with theta=.184. The common z matters here.

For P use the following rows with no miss allocation.

| Name | Mask | Miss bound |
|---|---|---:|
| p | either endpoint | .712 |
| q | both endpoints | .577 |
| r | center | .154 |

These follow by the same product corners, with x and the surviving
side in [.190,.192], e in [.184,.222]. Each endpoint has miss
probability above .65. The mask names p,q,r here are distinct from
the probability constants of Shadow.

## 3. A reserve for high parameters

Give any newly assigned ordinary bit with product parameter above
.206 a one-time reserve .0125. Initially none exist. The private
J,K draws have parameter .184. In the remaining case z>.206
implies t<.391 by the mean equation. No more than three ordinary
bits are created. With k marked contacts, 0<=k<=5, one has

    u = min(.391,.735^k),
    .98 min(.4,(.79944-u)^2) - .01717816 > .036 k + .0375.

This covers every touched mark and three reserves outright. On
these steps use this bound, keeping the same successor marks,
and claim no additional shortfall. No fresh assignment occurs on
the six-component subset rule. The cutoff fixes the unassigned
triples, so it cannot generate high live bits. A product parameter
stays attached to its bit under later positive tests even when
the actual conditional probability changes.

The reserve is used only on an assigned singleton test of e on A.
Such a singleton fixes e, so the reserve cannot be used twice even
if the same label has previously been a bare partner. For
theta<=.206 the corner lower bound on the singleton miss y is
above .6084. For theta up to .222 it is above .5856. With the
reserve in the second range, the assigned imbalance pays .0335
in either case. The other possible singleton masks on A or P
pay by imbalance as checked in the tests. The projections and
earlier basic rules still apply to separate components.

## 4. Three close fresh cases

Use the quadratics of Following bare partners. Only three cases
need a refinement for a fresh test of width at least three.
Write u for the upper bound on the assigned miss probability t,
v for the allocation on an answer miss and w for the spent marks.

| Assigned part | u | v | w | z0 |
|---|---:|---:|---:|---:|
| a and ordinary extra | .733 times .816 | .026 | .0335 | .198 |
| a and pair spare | .733 times .899 | .079 | .0335 | .1959 |
| a on each of two A | .733 squared | .052 | .067 | .2004 |

On t<=u-.01 the previous quadratic already suffices. Otherwise
the fresh prediction is unclipped. The mean equation at u
gives z>z0. Hence the answer miss probability x=t S(z) is at
most X=u S(z0). By the log-ratio identity of Shadow, the score
including the miss allocation is at least

    KL_bits(x || r) + x v - .01717816
       - 11(.041)^2 (.80945-u)^2/ln 2.

Here r is the reference probability in Shadow. The last term
uses |z-p|<=.041|t-t0|. Reduce r to .47493 since X<.47493<r.
The derivative in x of the first two terms at X is negative,
so by convexity the minimum on the interval is attained at X.
The three directed logarithm checks exceed w. This pays every
one of these contacts including the reserved P values.

## 5. Exact enumeration

Use the rules of Following bare partners on five or more marks.
All single rows fit the same two classes used there, and the
six-mark rule still observes only one position per selected mark.
For one through four, test the eight rows a,b,c,d,e,p,q,r and
the ten maximal basic rows. There are 7,314 multisets. For every
possible positive deficit, return to the labeled sizes of the
basic masks, testing zero through three additional positions
in all three categories. If at least three extras occur, any
three suffice. The used fees are bounded per step. The following
assigned-only improvements are included.

* On a or a single endpoint alone use the lower bounds on y.
  On e alone use section 3.
* For b on A with no extras, the two sides together produce two
  immediate pairs on a hit. The other two b masks produce a basic
  Bow. For a common upper bound on the shortfall one may use just
  .023 on a hit in all three cases.
* With no extras, d on A produces D on a hit and q on P produces
  an immediate triangle on a hit. The hit allocations and imbalance
  pay for those tests.

Use the positive part of spent value minus the indicated score
lower bound on the remaining cases. On unmarked tests keep the
earlier policy. The only losses with one fresh member in the
marked enumeration are a, e and p alone as assigned partners.
The program prints all the assigned exceptions and ceilings.
The cancellation, discrepancy and terminal arguments from
Following bare partners apply without a new stopping rule.
Both new marks have uniformly nontrivial independent auxiliary
component laws until touched. Unspent reserves need no terminal
credit since they were funded at creation.

Run python -B -m unittest test_three_left test_bare_follow.
The verifier checks the finite comparisons. It does not verify
the global entropy proof or show that the remaining patterns
cannot repeat.
