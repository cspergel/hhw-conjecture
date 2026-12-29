# Seven assigned shapes with a guaranteed credit

Unreviewed AI-assisted draft. Use [Assigned tail](TAIL_PROJECTION.md)
with the modifications here. This is an alternative to
[Counting clean triples](CLEAN_COUNT.md). It uses subset observations
instead of rearranging old labels.

## 1. Result

Track the following isolated connected components on assigned
ordinary positions. All positions of each component must be
ordinary. Masks in each row are positive clauses. Retain the
simplifications allowed in Assigned tail.

| Shape | Masks or description | Value |
|---|---|---:|
| T | one positive triple | .027 |
| P_3 | three-edge path | .027 |
| P_5 | five-edge path | .013 |
| P_7 | seven-edge path | .005 |
| A_2 | (7,9,24) | .005 |
| Bow | (7,9,10) | .027 |
| Full | (7,9,18,36) | .018 |

Mark each initial occurrence. A marked component stays in place
until touched. Count only the positions actually used by a
private restriction or subset observation. Retire all marks
touched by an action. Put new marks on every resulting listed
component and on any other newly isolated listed component.
There are no marks on fresh triples or on fixed positions.

Include two immediate projections, an isolated ordinary pair
at .055 and the triangle (3,5,6) at .360. Book each occurrence
once rather than keeping a mark after projection. If several
choices are available, take the projections first.

Most new values are available as extra gains. The exception
is a value already allocated below as a residual on a miss.
Call the sum of the initial and all other unallocated values
V. In particular count new listed shapes on hits. A miss
turning A_2 into a positive triple can use that triple to
pay for processing A_2. Do not add its value to V again.

Use the conventions, small-I exception and prefix of Assigned
tail. Then a necessary condition for a saving tree is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C_full
        + E[V + .12 J + .32 K] <= lambda E[N] + O(sqrt(n log(n+2))).

Here N counts only one-position observations on a fresh triple
with a single assigned ordinary partner, t>.665856 and **no
marked component touched**. Values available on other tests
not used for the table can also be retained as specified
below. This is a structural reduction. In particular it
leaves the case of a bare assigned partner open.

## 2. Priority and projections

Use the J and K rules of Shadow first on multiple fresh
contacts as before, ignoring all assigned extras. Otherwise
if at least five marked components are touched use section 4.
For one through four use section 3. With no marks touched
keep the previous observations and gains.

On an isolated ordinary triangle the original weight is two
or three. Apply the first-touch rotation of Zero cycles and
then the isolated pair lemma. Reserve two defectives and
retain a bit for whether the weight was three. This earns
two units and loses at most log2(3) units of entropy, since
each fiber has at most three elements. The auxiliary bit
is independent of its exterior. Make it special. After the
fee lambda/.38 of Assigned tail the credit exceeds .360.
No audit coin is required on triangles. The ordinary pair
rule is unchanged.

Apply projections whenever a good remains. If no good remains
the logical family is already a singleton. At most a bounded
number of residual projections can be lost from the last
action. For other unused values the terminal argument of
Clean count applies to all listed shapes and outstanding
projections. Conditional on each final public history of
the real process, the remaining assigned list is determined.
Each untouched listed component factors in the auxiliary law
and its maximum atom is bounded away from one uniformly.
Indeed it has at least two possible words and at most eight
ordinary positions of parameters in [.184,.222]. Including
the final list in the divergence bound gives O(log(n+2))
expected unused occurrences.

## 3. One through four marks

Observe the actual query. For an assigned-only observation
use y and G of Assigned tail. With one fresh member use t
and g there, increasing the cap .04 in g to .13. In the
clipped prediction case of Shadow one has

    2(.27)^2-11(.041)^2 > .98(.13) ln 2.

On turns touching a mark use g even if special padding is
present. No special-bit fee is needed for that turn. Keep
the earlier omissions on turns without marks.

For the nonempty selected mask of each participating component
let u_i upper bound its auxiliary miss probability, and let
v_i be the sum of values of its residual components and
immediate projections on a miss. These residuals are the
allocated values in section 1. Delete tested goods from the
clauses, drop supersets and duplicates, fix singleton clauses
defective, and take the remaining connected pieces. A real
miss cannot join any of them to the exterior. On a fresh
contact the fresh pair projection is already included in g
and is never added here.

Write u=product u_i, v=sum v_i and w for the sum of old
marks touched. The auxiliary miss probability of the assigned
part is at most u by separation. Any extra assigned positions
can only reduce it. The two checks for all y,t in [0,u] are

    2.88 min(.04,(.5-y)^2) + y v >= w,
    .98 min(.13,(.79944-t)^2) - .01717816 + .58 t v >= w.

The first uses 2/ln 2>2.88. The second uses t<=.691<t0,
lambda<.01717816 and S(z)>.58. The public discrepancy
estimate of Assigned tail applies to the residual values,
which are uniformly bounded per action. Consequently a
spent mark is paid for by the local score and its allocated
successors in expectation. Summing cancels all the allocated
values except unused terminal ones as considered above.
There is no induction on a presumed favorable continuation.

For the exact mask check, at any fixed values of the other
parameters the miss probability is a ratio of affine functions
of one parameter with positive denominator. Thus it attains
a maximum at an endpoint. Iterating gives all corners of
[.184,.222]^m. The verifier enumerates the labeled words and
uses subset sums for all masks. There are 137 nonempty masks
not containing a positive clause, summarized by 65 distinct
triples (u_i,v_i,w_i). Check one and two marks directly.
For three and four, the common bound u_i<.691 already
suffices with v=0 and w_i<=.027. The clipped quadratics
are checked by minimizing the unclipped quadratic and using
the constant cap separately.

## 4. Large contacts without a rearrangement

Select one tested position on each of five distinct marked
components. Observe just their OR. On a hit the answer to
the entire proposed test is positive, earning one. On a
miss restrict to the five goods and earn **zero**. Re-optimize
on either restriction. Do not infer any answer about ignored
positions on a miss. All new values on this move are unallocated.

The auxiliary miss probability y is at most .691^5<.16.
Predict a subset miss with probability .16. The expected
depth plus log prediction is at least

    1-y + y log2(.16) + (1-y) log2(.84) > 5(.027).

The left side decreases with y. This pays for all five marks.
The same public information comparison is applicable to
these two-outcome restrictions. For the guessed cutoff index
allow 0 through 2n in place of 0 through n. There are at
most n steps earning depth and at most n subset misses,
each fixing previously live goods. The same logarithmic
divergence bound follows. The private stop test remains
valid since no fresh position is assigned on this move.

## 5. Verification

Run python -B -m unittest test_component_credit test_tail_projection.
The inequalities, corner calculations, projection arithmetic
and large-contact bound use rational operations and directed
logarithms. The tests do not establish the full transfer,
the earlier prefix estimates, or a bound on E[N].
