# An entropy correction for interval overload

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. In [An interval condition](INTERVAL_QUEUES.md) a
run of misses could contribute a large positive count even when
its answers were very far from the comparison probabilities.
Here we charge a divergence on the same intervals, on one path.
For example, when .0228(B-8)>12 log2(n+1)+1, an interval of
only F misses with less than nine units of high room throughout
has negative high score.

## 1. The strengthened condition

Use the setting, two counters, rules and signed sequences L and Hq
of the interval note. Thus a correct tree of height H=n-S<=n-2
for 0<d<n<=3d starts with G=S+(3d-n)/2. Fix an integer B>=9.
There is a feasible scored prefix for which

    G <= P_L + P_H + .76 B + O(n^(1/3)).

The quantities P_X are maxima over disjoint nonempty intervals of
real tests. The empty collection is allowed. The two collections
can overlap each other. Write X=L or Hq and take

| X | lambda | b | number of forecast classes k |
|---|---|---|---|
| L | .057 | B-2 | 3 |
| Hq | .0228 | B-8 | 10 |

For each X maximize the sum of the following interval scores.

    lambda (sum_I X - b) - K_X(I) + (k+2) log2(n+1) + 1.

Here K_X(I) is the sum over the indicated binary classes of

    N D_2(z || p),    D_2(z || p) = z log2(z/p)
                                     + (1-z) log2((1-z)/(1-p)).

N counts attempts in that class within I. The fraction z is the
realized frequency of the designated event. Use zero for absent
classes and the continuous convention at endpoints. Define the
classes by the rule in use **before** choosing the action.

| counter | class | designated event | p |
|---|---|---|---|
| low | ordinary nonprivate mixed pair | M miss | .4438 |
| low | mixed triple with one fresh label | J1 miss | .39306 |
| low | mixed triple with two fresh labels | J2 miss | .2903 |
| high | F type with high room below nine | F miss | .23 |
| high | three fresh labels, high level j=0,...,8 | O hit | 30/(39-j) |

The last row is nine distinct classes. F tests with room for nine
and O tests with high level at least nine are deterministic under
the comparison. They contribute to the signed counts only. A test
of a waiting second endpoint alone (I in the interval note) has
high increment five regardless of answer. Other moves keep their
signed increments. We can optionally use the two-test actions
of section 4, whose tests have zero increments and no forecast class.

The extra logarithmic cost per interval reduces the effective
capacity. To keep the bound informative take B substantially
larger than log n, for example ceil(n^(1/3)) asymptotically.
The O term is uniform in B.

## 2. Proof with one path

We use log-loss prediction on the adversary's actions. For each
counter independently take experts indexed by all families of
disjoint intervals of [1,n]. Give a family with m intervals prior
weight proportional to

    2^(-m (2 log2(n+1)+1)).

The normalizer is at most two, since there are at most (n+1)^(2m)
ordered endpoint lists when sorted by position. We need existence
only. No efficient enumeration is assumed.

Outside its intervals an expert predicts the reference probability
p of the designated event. Within an interval it uses a fresh
Laplace predictor for each class. With a successes in t previous
attempts of the same class in that interval it predicts (a+1)/(t+2).
Take the Bayesian mixture of the experts, updating on the chosen
binary events of that counter. Within the event or its complement
divide probability between actions in the reference proportions.
In particular the two ways to answer a mixed triple positively
remain separate actions. With no class use the original law.
Use the real test clock, starting at scored entry. Multi-test
blocks outside the classes advance that clock without updating
the forecasts.

For clarity, p_i denotes a reference action probability, q_i the
resulting forecast probability, and W_i the actual boosted child
weight including elapsed time, booking changes and the counter
shifts. Omit zero-reference actions. Keep positive-reference
actions even when they are infeasible, with weight zero. Fix
the menu before forecasting. Choose the action maximizing

    p_i W_i / q_i.

This maximum is at least sum_i p_i W_i, precisely the local
comparison used in the interval proof. The chosen action thus
earns an additional log2(q_i/p_i) in the potential inequality
relative to that comparison. These signed terms can be negative.
Positive mass persists. The finite support and terminal counting
arguments of the earlier proof do not require a lower bound on
intermediate mass beyond positivity.

Over any realized prefix the forecast product dominates the
product of any one expert times its prior, by the mixture update
identity. This is valid for adaptive menus, variable attempt
counts and stopping, as an identity on the realized history.
For one binary class with N attempts and a successes the Laplace
product is 1/[(N+1) binom(N,a)]. Using
binom(N,a) z^a (1-z)^(N-a)<=1 with z=a/N proves a log ratio to
the reference product of at least

    N D_2(z || p) - log2(n+1).

The conditional split of actions cancels. Consequently the
total extra log gain for each counter is at least the sum of
K_X(I) minus the displayed per-interval penalties and one bit,
for **every** family, including one chosen in hindsight. Forecast
classes are disjoint between counters, so both bounds apply
simultaneously.

The excursion and forwarding arguments in section 5 of the
interval note depend only on the realized requests and services.
Apply the gain bounds first to families maximizing the original
uncorrected excesses for this path. Subtract them from the old
right side, then maximize the corrected scores. This proves
section 1, absorbing two bits in the remainder.

## 3. Which intervals can pay?

For a class contributing r bits per designated event, its
contribution before the interval penalty is N times

    f(z)=rz-D_2(z || p)
        =log2(1-p+p 2^r) - D_2(z || p 2^r/(1-p+p 2^r)).

The first four classes have the following certified bounds. The
fraction intervals are outer bounds, not claimed to be exact.

| class | r | necessary z for f(z)>0 | upper bits per attempt |
|---|---|---|---|
| M | .171 | (.311,.638) | .0785 |
| J1 | .057 | (.316,.491) | .0227 |
| J2 | .171 | (.196,.444) | .0518 |
| F with high room below nine | .2052 | (.147,.376) | .0499 |

The checks use rational enclosures for logarithms and exponentials.
Concavity, f(p)>0 and strict negativity at both endpoints suffice
for each fraction assertion.

Once the low capacity penalty exceeds the logarithmic allowance,
a positive low interval must have at least one class in its
displayed range. For the high counter there is a further constraint.
Over any interval the total admitted high units minus offered
service is at most B, since the level increases by at most B.
Only the F attempts in the table and the five-unit singleton
requests made without enough room can be rejected. Thus its high
score is at most

    .114 N_I + N_F f(z_F) + .0228(8) + 12 log2(n+1) + 1,

where N_I counts high-rejected singleton requests, and N_F counts
attempts in the fourth class. We discarded nonnegative O divergences.
This permits high overload at ordinary frequencies, but removes
the apparent linear gain from a run of deterministic F misses
that merely fills available space.

For example, if G>=delta n with fixed delta>0, choose
B=floor(delta n/2). For large n the two maxima must sum to at
least delta n/2. Some interval has corrected score at least
delta/4 times its length. Its length exceeds delta n/20 by the
same maximum-increment argument as in the interval note, since
the logarithmic allowance is o(n). On such a low interval there
must be linearly many attempts in a class with positive f.
On such a high interval there must be linearly many rejected
singleton requests or linearly many F attempts with positive f.
This is a necessary condition. No step here excludes these
remaining alternatives.

## 4. Looking past a possible F hit

There are also F contacts that can be removed from the two
queues entirely. Suppose abc is deferred and the reduced query
is ad with d fresh. Inspect the hit child. The following options
use a single menu at the first test and leave both counters
unchanged. The choice whether to use such a menu is made before
forecasting. As in the interval note, priority rules apply at
entry. All exits are taken as blocks, with the cutoff checked
at block boundaries. Each drop in active size is below ten.

Write u=1+x, w=2x^(1/3), T=(4x)^1.3 and

    D=xu^3+2x^2+x^3,    S0=xu^2+x^2.

D prices the raw clauses abc and ad. S0 prices the star left
if b is good. A first miss fixes a,d good and books bc, giving
the ratio M0=4x/T including time and the booking. In each row
with two exits, the probabilities certify their weighted mean.
Select the best weighted child including time as usual.

* If the next query contains a, take both hits by forcing a
  defective and releasing b,c,d as slots, ignoring padding.
  Give this exit probability .45 and the first miss .55.
  The ratio for both hits is M0 w^2.
* For a singleton b,c or d, take the first hit then miss the
  singleton, imposing a defective and releasing the other two
  labels as slots. Give this exit probability .90 and the
  first miss .10. The second ratio is M0 w.
* If the follow-up contains two members of b,c,d, force that
  pair positive, retaining the raw clauses on all four labels
  and ignoring padding. Give this two-hit exit probability
  27/80 and the first miss the rest. Both selected bits good
  would force a defective and leave one bit free, of price xu.
  Thus the ratio for both hits is 4(D-xu)/(Tw).
* For exactly b and another fresh e, or symmetrically c and e,
  require the first hit. Release raw. Give the second hit
  probability .37 and the second miss .63. The comparison is
  1.48 D u + 1.04 S0 >= T w^2. The absence of padding matters
  in this row.

All averages are at least one on x>0, as verified by the script.
Include these finitely many comparisons in the common multiplier.
In particular every nonempty next query internal to the four
labels is covered. This does not settle the case d with another
fresh label, nor arbitrary intervening tests.

There is a pointwise obstruction for three natural exits when
the follow-up is exactly de with e fresh. At x=.251 the first
miss has ratio M0=(4x)^(-.3)<1. A second miss fixing d,e good
and a defective and releasing b,c has the same ratio. Two raw
hits have ratio 4(Du-xu^2)/(Tw^2)<1 as well, since d good leaves
price xu^2 and e must also be good to miss. Thus no mixture of
these exits gives a uniform unit comparison without counter
shifts. This is a limitation of these actions, not a lower or
upper bound on the actual strategy.

## Checks

Run python -B -m unittest test_interval_entropy test_interval_queues.
The tests cover arithmetic bounds, short binary histories and
local comparisons. They do not machine-check the path or
asymptotic arguments. These remain subject to mathematical review.
