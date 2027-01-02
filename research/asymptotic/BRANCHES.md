# Repeated path entries and branching queries

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. See [exact checks](test_branches.py) and [Path chains](PATH_CHAINS.md).
We keep the basic framework of [Packet cuts](PACKET_CUTS.md).

Use L=2.091, R=1.0224, x=y³, u=1+x, w=Ly. We obtain simultaneous
bounds on coefficient sums, not counts of real tests.

* Any ordinary-only test costs at most (1+E)/L < .963 for E=1.011994.
* Testing any vertex of an isolated positive pair path together
  with one free label costs at most one. This includes an interior
  vertex whose hit creates a branch. Reentry after ordinary-only
  probes has no separate charge.
* A clean arm attached to an arbitrary ordinary root has an additional
  option. After entry costing at most 1.445, tip tests with one free
  label cost at most one however often the arm grows or shrinks.
  Exit is free. Arms can share roots.

The measure design was motivated partly by
[measure and conquer](https://fedorvf.github.io/articles/2009/2009e.pdf).

## A reserve defined by partial assignments

Let H be the positive clauses on ordinary labels. Keep unit clauses
and redundant clauses, including supersets. Count duplicates once.
Substitution drops satisfied clauses and erases good labels from the
rest. A partial assignment is admissible if no empty clause results,
before conditioning on the defect count.

Write D=1.017. Each connected component consisting exactly of a path
of positive pairs contributes D_n from Path chains, including D_1=1
for an isolated vertex. Every other component contributes one.
Let B(H) be their product. Define

    J(H) = max over admissible partial assignments A
           of R^(-|A|) B(H after A).

Divide the ordinary price by J(H). This reserve is at least one,
is multiplicative over components and satisfies

    J(H after A) <= R^|A| J(H).

Compose assignments to prove this. It is the smallest function
dominating B and satisfying these substitution inequalities.

On a path J equals D_n exactly. Removing a vertex with i and j
vertices on either side gives D_i D_j <= R D_(i+j+1). For n through
15 check the table with D_0=1. For n>=16 use D² < R times
1.016(1-.61^18). Iterate over removed vertices. Residual unit
clauses can only suppress path factors.

Inserting any positive clause raises J by at most a factor E.
Use a maximizing assignment after insertion also before insertion.
The residual new clause can only increase B by creating a path,
in which case it joins two paths at their ends. Indeed

    D_(i+j) <= E D_i D_j   (i,j>=1).

Check sums through 15 directly. For larger sums one part is at
least 8 with factor at least 1.004245, and the numerator is at
most 1.016(1+.61^19). Equality occurs for joining 1 and 6.
A unit insertion costs at most one. Thus an ordinary-only test
can partition the actual words, inserting a clause on hit and
substituting all tested goods on miss. Coefficients E/L and 1/L
suffice since each deletion saves R on the ordinary price.

## Branching from a path

Isolated path endpoints retain the previous menus by multiplicativity.
For an interior vertex a with fresh companion, freeze exterior words
except for a, its two neighbors and the next vertex on each side
when present. Ignore inconsistent fibers. Given a defective, write
V for the other mass, omitting R discounts. Given a good, let Z
be that mass with both neighbors necessarily defective. Then

    Z/V <= u²/(u+1)².

Indeed on each side the fraction with neighbor defective is x/u
for a lone neighbor or forced next vertex, and u/(u+1) for an
unrestricted positive pair. These factors multiply before the
global count is imposed.

Take b=.33550, h=.63856. The comparison is

    b Z + h [u(Z+xV)-Z] >= y(Z+xV).

Check ratios zero and u²/(u+1)² by linearity. The check applies
to a finite list of actual fibers, so the common kernel applies.
On miss substitute a good and both neighbors defective. On hit
append a fresh ordinary label and the positive pair. Coefficients
b and h R E cover these moves, with total below .997. This shows
why the branch itself is affordable. Subsequent tip tests on that
branch are a different matter.

## Clean arms on an arbitrary base

Take a root r in the ordinary base and n>=1 further ordinary vertices
in a line starting at r. These n vertices occur only in consecutive
positive pairs, including the first pair with r. The tip is the end
opposite r. Several such arms may have common roots in the base,
but their nonroot vertices are disjoint and outside the base.

For an active arm replace J(full) by J(base) T_n in the denominator,
keeping all constraints on words and all ordinary R discounts.
Use the product of T factors for several arms. We use T_0=1 and
D<=T_n<=1.42 for n>=1. In fact

    J(base)/D <= J(full) <= D J(base)

for adjoining one arm. For the lower bound extend a maximizing base
assignment without assigning arm vertices. Only the root component
can lose a factor. For the upper bound restrict a maximizing assignment
to the base. If k arm vertices were assigned, at most k+1 intervals
remain, each able to increase the product by at most D. A new unit
at the root cannot improve the product. Use D(D/R)^k <= D.
Thus entry costs at most 1.42 D < 1.445 and dropping the arm price
is free. These inequalities iterate when other arms are present.
Enter and exit at query boundaries without cost-free recursion.

Freeze all ordinary labels except this arm and its root. The root
is forced defective or unrestricted since all clauses are positive.
Removing the common forced factor when present, these give ordinary
path polynomials P_k with k=n or n+1, respectively. Use the **same**
coefficients on both. A hit appends the fresh label. A miss removes
the tip and fixes the preceding vertex defective. For n=1 keep
the root in the base with a unit clause, which does not increase J.
This also works with other arms on that root.

With m_k=x P_(k-2) for k>=2 and m_1=1, check

    b R^e m_k + c P_(k+1)/R >= y P_k     (k=n,n+1),
    b T_max(0,n-2) + c T_(n+1) <= T_n,

where e=1 for n=1 and 2 otherwise. In the recursion use b and c
multiplied by the corresponding child to parent T ratios.
The table in test_branches.py gives b,c,T_n scaled by 10^7 for
1 through 33. From n=34 on use

    T_n=1.42(1-.82^n/2),
    b=1/3+2n .61^n,     c=2/3+2n .61^n.

The table at 32 and 33 is below the continued tail formula.
The budget follows from

    4n (.61/.82)^n <= (.82^(-2)+2(.82)-3)/6,

checked at 34 and decreasing on the left.

## Why the same tail works for both fibers

Use λ, ρ=1/(1+λ), a, y0, F_k, p_k, d_k, C_k of the tail calculation
in [Path chains](PATH_CHAINS.md), with subscript indicating length.
Before introducing T, the coefficients on the ordinary R basis are

    b_k=ρ(C_k-d_k),   c_k=λ C_k.

Indeed y0/R²=ρ and Ry0=λ. Multiply the comparison there by y0 P_k,
using f P_k=m_k and (u-f)P_k=P_(k+1). The same two fixed kernel
inequalities suffice if b>=b_k and c>=c_k for both k.

As a varies, put a=(1-ρ)²/ρ. The path recurrence gives

    F_k=ρ(1-(-ρ)^k)/(1-(-ρ)^(k+2)),
    p_k=[ρ(1-ρ)/(1+ρ)] dF_k/dρ.

At the chosen a we have .60<ρ<.61. The limiting values are
F=ρ and p=ρ(1-ρ)/(1+ρ). Substitution into the formulas for d,C
gives b_infinity=1/3, c_infinity=2/3. For k>=34,

    |F_k-F| <= .61^k,    |p_k-p| <= k .61^k.

Differentiate the difference ρ(ρ²-1)(-ρ)^k/(1-(-ρ)^(k+2)).
The factor ρ(ρ²-1) has magnitude and absolute derivative at most
one, the denominator exceeds .99 and ρ(1-ρ)/(1+ρ)<.16. Thus
the second difference is bounded by

    .16 [.99^(-1)(1+k/.60)+.99^(-2)(k+2).61^(k+1)] .61^k.

Both aF+(1+a)p and its finite version exceed .32 by the rectangle
in Path chains. With δ=k .61^k,

    |d_k-d| <= .49(.256/k+1.256) δ / (3·.32²) < 2.1 δ.

Use d<.52 and C=(1+dF)/(1+a),
C-d=(1-d(1+a-F))/(1+a). Since F_k<=.608 and 1+a-F_k<.66,
both C and C-d change by less than 1.2 δ. As λ and ρ are below
one, the simultaneous bound follows by monotonicity of k .61^k.
Increasing coefficients preserves the common multiplier checks.

## Combining the menus and what is still missing

As a conservative fallback drop active arm prices before any
uncovered query. Use the basic single-query menus of Packet cuts
sections 1–3 (without optional lookahead or formation reserves).
For a raw hit adjoining fresh labels or released packets, these
new disjoint components initially have J=1. Each is an isolated
vertex or a single positive clause, whose restrictions can produce
at most one pair with D_2=1. Inserting the hit clause costs at most E.
On a miss with j selected ordinary labels multiply its coefficient
by R^j to cancel the deletion credit used in the old inequality.
Any further old padding fixed good pays for its own substitution.
Other moves with unchanged ordinary clauses need no adjustment.
In particular the ordinary mixed table and basic packet releases
have j<=3, so even 1.178 R³ < 1.26 suffices. This loose bound is
only to give a complete policy.

All additional denominators are at least one, so the terminal estimate
is preserved. No reserve is needed on entry to the original scored
subtree. Multiplying the ordinary weights by state scalars leaves
their support unchanged. The finite-list kernel argument applies
with the two fixed comparisons above, and the recursion retains
the necessary exponential growth condition of
[Recursive cost](RECURSIVE_COST.md).

For example, consider any such policy with at most A arm activations
and U uncovered mixed or packet queries on every surviving history,
counting each fallback that might exceed unit cost. Then

    S+(3d-n)/2 <= A log_L(1.445) + U log_L(1.26) + O(n^(1/3)),

where n again denotes total items and S the saving from n.
This follows by bounding the recursive sum by its local coefficient
sum times the maximum child cost at each step. We have no sublinear
bound on A or U. Repeated creation of short arms, overlapping clauses
on their interiors and other mixed tests remain obstacles.

Run python -B -m unittest test_branches test_path_chains in this
directory. The exact tests check scalar and polynomial inequalities.
The general graph and adaptive arguments have not been formalized.
