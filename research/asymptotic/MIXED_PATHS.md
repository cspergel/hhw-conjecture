# Mixed observations on pending paths

Unreviewed AI-assisted research draft. Use [Path crossings](PATH_CROSSINGS.md)
and its parameter changes to [Pending](PENDING.md). All claims are local
height comparisons in that framework. The asymptotic conjecture remains
open.

## 1. Scope

Write P_m for a pending path of m positive pairs on m+1 positions,
2 <= m <= 27. Count distinct positions after removing known goods.
A free position is unassigned and has no clause. An assigned position
has a value in the hidden list Y. A paid move has nonnegative expected
gain and makes progress by spending depth or assigning positions. It
need not spend depth on every branch.

The following contacts admit a paid move even with arbitrary extra
positions in the proposed query.

* An internal position of any pending path.
* At least two path positions, on the same or on different paths.
* One endpoint and at least two free positions. For m >= 8 one free
  position suffices.

On a branch that assigns without a test, reconsider the query under
the new inventory. Only the selected components or free positions are
accounted for. Other components in the query may still require work.
In particular an assignment can supply difficult padding later.

Now suppose the only unassigned position in the test is a single
path endpoint. Call the OR of the assigned part E, and put

    t = Pr(E=0 | public history).

Use the actual comparison law after the present continue decision.
There is no independence or product assumption on Y. The following
are sufficient bounds per observation. The two outer ranges pay
without an allowance. The last column bounds the loss for every t,
in thousandths of a test.

| m | Paid if t at most | Also paid if t at least | Uniform cost |
|---|---:|---:|---:|
| 2 | .57 | .995 | 118 |
| 3 | .73 | .990 | 64 |
| 4 | .65 | .955 | 43 |
| 5 | .73 | .970 | 27 |
| 6 | .71 | .995 | 46 |
| 7 | .73 | .985 | 35 |
| 8 | .73 | .995 | 42 |
| 9 | .73 | .985 | 40 |
| 10-16 | .73 | .960 | 33 |
| 17-27 | .73 | .920 | 22 |

The verifier gives individual bounds within the grouped rows,
down to 14 for m=27. These are upper bounds on charges. There
is no assertion that any loss is necessary. For example t=.81
is still in the gap for every row. Counting assigned positions
does not by itself bound t. One can assign a free position as
a p-bit before observing it, subject to the usual cutoff rule.

## 2. Mixing assignment without a test and a private hit

Take the selected disjoint inputs with total size v, target M and
price H. Ignore all other positions in the proposed query. In the
first option assign the inputs using any distribution on their
allowed words. Do **not** impose the proposed answer. Take zero
depth, retain the full logical family and reconsider after the
assignment. In the other option impose a positive restriction on
the selected queried subset, which guarantees a hit regardless of
all padding. Take one depth and use the usual positive menu,
including any justified projections.

For either option let L count the mean weight assigned or fixed
plus the means of retained components. Use the gain coordinate
of Pending with the actual depth. In particular if the first
option assigns a word of entropy h and mean L its coordinate
including the input price is

    H + h - a L - B(v-L),

where a=-log2 p, B=-log2(1-p), p=(3-sqrt(5))/4. Choose between
the options publicly, independently of the old hidden list, to
average L to M. The linear terms then give the actual expected
change of entropy plus unpaid debt and earned depth, as in
Pending. This allows the assignment option to use a mean different
from M. Charging its usual fixed-mean fallback cost would miss
the effect. No answer to an ignored query is given for free.

Here are sufficient gains checked by test_mixed_paths.py. A mask
is a decimal bit mask in path order, starting at bit zero.

| Inputs and selected mask | Gain above |
|---|---:|
| P_2 both endpoints (5) | .122 |
| P_4 center (4) | .0044 |
| P_4 both endpoints (17) | .031 |
| Two P_2, one endpoint each (9) | .012 |

For P_2 both endpoints a hit closes a triangle. Use the immediate
triangle reduction of Pending. For the center of P_4 a hit fixes
the center defective, leaving two isolated pairs. Project both.
For both endpoints of P_4 impose the endpoint pair and assign the
result. For two P_2 a hit joins the paths into P_5. As an example,
the no-test word counts by weight in that last case are
(0,0,1,6,11,6,1). At tilt .930342 the mean is about 2.885.
On a hit keep P_5 with mean 3.630. These bracket 3.360, and the
averaged gain exceeds .012 even if the query contains other items.

For the other single-path masks the inherited private positive
menus suffice by containment. Specifically for m=2 through 6
the only internal singleton without a private payment is the
center of P_4. The only unpaid pairs of endpoints under the old
private menu are those of P_2 and P_4. For m>=7 use the internal
and both-endpoint rows of Pending. For two distinct paths other
than P_2 with P_2 use the private crossing checks of Path crossings.
This proves the first two statements of section 1.

For an endpoint with free positions apply the same mixture with
the free bits included in both options. The no-test counts are
the convolution with the binomial counts. For m>=8 one free bit
gives gain above .0048. With two free bits at m=2,4,6 the gain
exceeds .001. For m=3,5,7 the old two-free private hit suffices.

There are also nonpath examples. In the notation of Path crossings,
the method pays A mask 6 and A_3 masks 6, 8 and 34 with arbitrary
extras. These checks do not cover all nonpath masks.

## 3. A hidden law for the remaining endpoint

For a given endpoint, write c0,c1 for the path counts by weight
when the endpoint is zero or one. Write M,H for the path parameters.
Use the following comparison, with rational witnesses in ROWS.

* When E=0, mix a low option (miss) and high option (hit) to
  average to M. Write s for the probability of the miss. On a hit
  assign from c1. On a miss either assign from c0 or use the
  following reduction. Fix the endpoint good and its neighbor
  defective. For m>=4 keep P_(m-2). For m=3 contract the remaining
  isolated pair, assign its spare and credit the extra depth.
* When E=1 always hit. Assign from c0+c1 with mean M, privately
  mixing two tilts as necessary. Do not expose the tilt or E.

On a public hit retain the actual padded positive clause. All
path positions are assigned on that branch under both laws.
The conditional endpoint restriction in the E=0 hit row is
hidden and earns no projection. On a public miss E is known
zero and the assigned padding is good. Only then can the
stated miss reduction be applied. The old list is retained.
Thus every retained pending component is separate from the
assigned constraints before imposing the total.

Let u,v be the low and high gain coordinates including one test
and input price, and w the corresponding lower bound when E=1.
These include conditional assignment entropies but no public
answer cost. Write h for binary entropy. Conditional on the old
list, the joint entropy of the answer and appended data includes
h(s) when E=0. Subtract the entropy h(ts) of the public answer.
Concavity bounds the entropy of the private tilt mixture from
below by the weighted average. The resulting gain is at least

    t [s u + (1-s) v + h(s)] + (1-t) w - h(ts).

For any fixed miss prediction r in (0,1), cross entropy gives
the affine lower bound t g + (1-t) f, where

    g = s u + (1-s) v + s log2(r/s) + (1-s) log2((1-r)/(1-s)),
    f = w + log2(1-r).

No estimate of the conditional distribution of individual
assigned bits is required. Check both endpoints of each interval
using the same witness throughout that interval. The two witnesses
per ROWS entry are for the lower range and the uniform allowance.
HIGH supplies the upper ranges from m=10 on. The additional
multi-position rows provide an alternative check when the only
padding is assigned.

## 4. Coordinating a private hit with the assigned OR

For m=2 through 9 use a different upper-range move. Take an
unpadded endpoint miss option of weight L and a private endpoint
hit option of weight R bracketing M. Put s=(R-M)/(R-L). When
t>=s, choose the low option with probability s/t if E=0 and
never if E=1. Otherwise take the high option. Thus a public hit
always uses the private endpoint restriction, even if the padding
already hits. Both restrictions imply the actual answer.
The two options have the desired marginal probabilities s,1-s.

Let G be their ordinary unpadded averaged gain. The only additional
entropy cost is the information about the old list carried by the
option, at most

    h(s) - t h(s/t).

Indeed the assignment within each option is independent of the
old data. The cost is decreasing in t by differentiation, or by
concavity of h with h(0)=0. It suffices to check the stated left
endpoint of each upper range.

For m>=4 the options keep P_(m-2) after fixing a good and its
defective neighbor, or P_(m-1) after fixing the endpoint defective.
For m=3 project the last pair on the low branch and keep P_2 on
the high branch. For m=2 the miss leaves one free item and the
hit leaves an isolated pair. Assign the resulting free item or
spare with the specified tilt. The verifier also checks this
coupling on P_2 both endpoints, using direct triangle reduction,
and on the P_4 center. For P_2 both endpoints this gives a second
proof with assigned padding, since the ranges t<=.78 from section
3 and t>=.75 from this calculation overlap.

## 5. Fixed total and verification

The first two moves have the required weight mean even conditional
on the private past. Section 4 requires care. Its branch probabilities
depend on the old list. Split the consumption error into the actual
weight minus the selected option mean, and that option mean minus
M. The first is a bounded martingale difference in the private
history. The second is a bounded martingale difference in the public
history because the selected option is public and its probability
given the public past is s or 1-s. Include all stop decisions before
choosing the moves. Pad unused steps by zero and bound the two sums
separately as in [Compensation](COMPENSATION.md). With O(n) steps
this still gives O(sqrt(n)) expected absolute error. Zero-depth moves
permanently assign at least one previously pending position. The
other moves spend depth. The cutoff and public stop-index argument
of Pending therefore still applies with its earlier hypotheses.

Run python -B -m unittest test_mixed_paths test_path_crossings.
For the affine and coupled checks the laws actually use the rational
proxy P from test_pending, including for tilt interpolation. Thus
the weight means in these checks are rational identities. The
linear log prices differ from the true prices by less than 1e-15 per
move here. Directed logs have error below 2^-43 per evaluation.
The affine tests reserve 1e-8, and the coupled checks exceed .00051
before these errors. Section 2 uses the same bracketing and error
bounds as Pending, subtracting one unit explicitly on the assignment
option. The finite checks do not establish a global bound on the
number of intermediate-probability contacts or verify the prefix
arguments.
