# Assigned partners on paths, cycles and overlapping clauses

Unreviewed AI-assisted research draft. Continue [One remaining path
length](LAST_PATH.md) with exactly its prices. This is a local
height comparison, conditional on the entropy and count arguments
of [Reopening](REOPEN.md). The asymptotic conjecture remains open.

## 1. Result

Take the outstanding query {x,y} with x an endpoint of a pending
two-edge path and y an assigned position. Use only active positive
clauses on assigned positions, after public simplifications. A pair
means a positive two-set. All clauses below have size at least two.
A component refers to connectivity through these clauses.

**If the assigned component of y consists of pairs forming a simple
path or cycle, the query pays with zero allowance, regardless of
length or the location of y.** An isolated vertex is covered already
by Reopening. This concerns the logical component. Its values may
be correlated with the rest of the private list.

Here are sufficient local conditions even for more complicated
components. Temporarily ignore all clauses containing y except
the indicated pairs. Count each remaining clause only once.

1. There are pairs yb and yc with distinct b,c and at most two
   remaining clauses in total meeting {b,c}.
2. There is a pair yb and b meets either no remaining clause or
   exactly one remaining clause of size at least three.
3. There is a pair yb and b meets just one remaining clause bu.
   There is another pair uv and v meets at most one remaining
   clause besides uv. The four vertices y,b,u,v are distinct.

The last case needed for the path result is an **entire detached**
two-edge component y-b-u with y an endpoint. Here do not ignore
any clauses. A separate move handles this case.

Indeed a path interior or cycle vertex satisfies condition 1.
An endpoint of a one-edge path satisfies 2 and an endpoint of a
path of at least three edges satisfies 3. Nothing here exhausts
all assigned components. For example a lone positive five-set
has no such witness.

## 2. A tilted marginal test

Use r=pz, F=q+r, alpha=r/F, beta=q/F. Write

    A = r F^2 + q r^2,    N = q r F,    T = 2^2.164 z^(-1.680).

Reopen a block B containing y and at most four other assigned
labels specified below. In every nonempty fiber given the exterior
word X, put independent Bernoulli(alpha) weights on B conditioned
on satisfying its old clauses. Let V be the resulting probability
that y is defective. This auxiliary probability is taken before
imposing the common total. It is not a posterior assumption.

The no-test assignment and the hit assigning the whole block
and pending path give respective support ratios

    T A,    2 T (A - N (1-V)).

Indeed the excluded words for a hit have both endpoints good.
Reopening (1) applies if for each z the same choice has ratio
at least one in every fiber. No-test assignment pays through
z=.9446 by Last Path section 5.

Let V_j be the tilted defective probability at an endpoint of an
isolated j-edge path. Conditioning on its neighbor gives

    V_0 = alpha,    V_(j+1) = alpha/(alpha + beta V_j).

For z>=.9446 the hit pays whenever V>=V_4, by section 4 below.
The following useful comparison is uniform in z.

    V_4 <= alpha/(alpha + beta/(1+beta+beta^2)).

Indeed V_1=1/(1+beta) and V_2=(1-beta^2)/(1+beta-beta^2)
is at most alpha(1+beta). Thus V_3>=1/(1+beta+beta^2),
which gives the displayed inequality.

## 3. Local witnesses

Dropping extra y-clauses can only decrease V. It leaves the mass
with y defective unchanged and may add words with y good. Keep
the selected block the same in this comparison.

For condition 1 include b,c in B. For each remaining clause
meeting them choose a two-element subset containing one of them
and include both elements in B. At most two new labels are
needed. Write E for all remaining obligations not meeting b,c.
After fixing X these are increasing requirements on the other
reopened labels. If y is good, b and c are both defective, so
the probability of satisfying the constraints given y good is
alpha^2 Pr(E). Given y defective it is at least

    Pr(E) (1-beta^2)^2.

Indeed requiring both selected pairs to hit suffices, using
fewer factors if necessary. Increasing events under independent
bits have intersection probability at least the product, even
with shared labels. To see this for two events, condition on the
last bit and induct. The covariance of the conditional means is
nonnegative since both are increasing functions of one bit.
Iterate on intersections. This uses independence before imposing
E, with no association assumption under conditioning.

Thus the ratio of the two likelihoods, good over defective,
is at most 1/(1+beta)^2 <= 1/(1+beta+beta^2). Multiplying by
beta/alpha gives the odds, proving V>=V_4.

For condition 2 include b and, if needed, two other members of
the single remaining clause. The same argument gives likelihood
ratio at most alpha/(1-beta^3)=1/(1+beta+beta^2), or just alpha
if there is no such clause.

For condition 3 include b,u,v and, if necessary, one other
member of the extra clause at v. Delete y,b and their incident
clauses for a moment. In this remaining system the tilted
probability U that u is defective is at least V_2. Indeed keep
uv and drop any other u-clauses for a lower comparison. When u
is good, v must be defective. When u is defective, it suffices
to hit the chosen pair in the extra clause at v, if present,
besides the obligations away from v. As above the likelihood
ratio is at most alpha/(1-beta^2)=V_1. This proves the bound
on U. Restoring bu gives b probability alpha/(alpha+beta U)
of being defective, at most V_3. Restoring yb then gives
V>=V_4. Each restoration here adds a new leaf. All ignored
y-clauses may now be reinstated.

## 4. Numerical certificates and the detached two-edge case

Put w=r/q and let d_j(w) count words on a j-edge path by
defective weight. The joint hit joins two paths into one, so
for V=V_j the second support ratio is

    2 T q^3 d_(j+3)(w)/d_j(w).

For j=4 at z=.9446 its base-two log exceeds .08. For j=2
at z=1 the log exceeds .008. Both ratios increase to the
right of their respective splits. With c=d_(j+3), d=d_j,
the verifier expands

    (w c') d - c (w d') - 1.680 c d

in powers of w minus the split odds. Every coefficient is
positive in each case.

For the detached two-edge case reopen all three assigned labels.
Between .9446 and 1 take the hit and keep the whole joined path
as pending P_5. There are no exterior clauses on its vertices.
The old assigned mass is A, so the ratio is

    2 T 2^(-5.288) z^3.630 / A.

At the left split its log exceeds .016. Its logarithmic slope
is positive through 1 since the log slope of A increases
(by the variance identity) and stays below 3.630-1.680 at 1.
Use the j=2 full assignment hit from 1 onwards. This proves
payment on the entire range without changing any path prices.

## 5. Scope and checks

The enlarged block has at most five assigned positions. The
only return to pending status in these moves spends a depth
unit and returns three assigned positions. No-test assignment
consumes the original pending path. Thus the bounded increment,
linear step count and 300-position buffer of Reopening still
suffice, with the same O(n^(2/3)) error. This use of P_5 requires
its ordinary future comparisons including any applicable early
assignment charges. Local payment does not remove those charges.

Run python -B -m unittest test_partner_paths test_last_path.
The new tests check the polynomial signs and split inequalities
using the earlier rational proxy and directed logarithms. As a
regression check they apply the witness selector to all simple
graphs on five vertices with a distinguished y, alone and with
one additional clause of size three to five. Whenever it selects
a witness, they compare the good-endpoint fractions by polynomial
cross multiplication in every nonempty exterior fiber. They also
check selection along paths and cycles through 49 edges. These
finite checks supplement the general argument. They do not
verify the inherited global entropy framework independently.
