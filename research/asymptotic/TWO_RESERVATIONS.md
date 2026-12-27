# Count the new reservation when a leaf hits

Unreviewed refinement of LOWER_CARRY. Its notation, graph hypothesis, projection and stopping arithmetic apply. This changes the low policy on a small range and replaces the final summation of charges.

## Result

Put θ=log₂(8/7)/.30, w=(1+θ)/(4+θ) and λ=(2θ−1)/(4+θ). Numerically w≈.353748 and λ≈.0612433. The revised conditional bound is

    T ≥ n − λd − o(n)                         if W=o(n), 2d<n≤3d.

At n=3d the coefficient is greater than .97958. For the finite bound replace o(n) by the explicit 250L+2H+(3Q+1)n/L+2100000 nL/H from LOWER_CARRY. The assumption W=o(n) and the positive loss λd remain.

## Local cost

Use the isolated fork policy all the way up to w, and the active policy above w. In a low epoch put l₀=c−c′, the number of input forks not retained. Define

    N₀=D+l₀=f+r+s−c′+P.

This counts newly fixed defectives and newly booked matching pairs, excluding redemptions. We claim

    t+P ≥ aD+bG + θ(1−u)l₀ − λN₀ − 3r.                         (1)

For u>w this follows immediately from LOWER_CARRY since θ(1−w)−w=λ and N₀≥l₀.

For 0≤u≤w use the early-policy rules of LOWER_CARRY with δ=1−2u. We give the accounting explicitly because a literal checkpoint need not match the auxiliary choices. Include the fictitious singleton tests for the P matching edges. Let i,j,k count incoming forks first handled by a leaf hit, first handled by a center hit, and never handled, respectively. Let A,J count the auxiliary fixed defectives and outstanding auxiliary pending pairs at the end. Put E=A+k−c. Then E+J≥i. Each leaf hit gives one fixed defective and one pending reservation. Redemption replaces one reservation by one fixed defective. Each center hit contributes one defective. All other contributions are nonnegative.

Direct scoring gives

    t+P ≥ aE + bG + (1−2u)i + j + (a−1)J.                    (2)

Indeed include J on the left before subtracting it, using a(E+J) on the right. A leaf hit and booking cost two and raise E+J by one. A center hit costs one without raising E+J. A free pair and booking pay two for a unit of E+J. Redemption just spends the credit. Missed singleton goods cost one each. This proves (2) without treating an unredeemed booking as an actual test.

Let m count untouched input forks that are not retained at the checkpoint. Every residual star without an auxiliary fixed defective must be an intact untouched input fork. This follows from the terminal argument of LOWER_CARRY since the only other auxiliary clauses are disjoint pairs. Such a star is retained. Thus at most k−m residual stars lack a fixed defective, while all F and matching edges each have a distinct one. Consequently

    E ≥ f+s+P−c+m = D−r+m.

Write S=E−D+r≥m. Since l₀≤i+j+m and i≤E+J,

    l₀−D ≤ S+J+j+m.

Substitute in (2). Beyond aD+bG+δl₀−3r the surplus is at least

    aS−δm + 2u(j+J) ≥ 2u(S+m+j+J),

using S≥m and a−2u=δ+2u=1. It follows that the surplus is at least 2u max(0,l₀−D).

The required extra charge per lost fork is e=θ(1−u)−δ. If e≤λ the result follows since D≥0. Otherwise 2u≥λ, because e=θ−1+(2−θ)u≤2u. Also e≤2λ by evaluation at w. Therefore

    e l₀ ≤ 2λ l₀ ≤ λ(l₀+D) + 2u max(0,l₀−D).

This proves (1).

## No repeat charge

Every item counted by a low fixed-defective event stays fixed. Every new low pending pair keeps both positions hidden until redemption, which permanently fixes one of them. Assign that reservation to this fixed defective or, if still pending at the final stop, to one defective in the pair in the common completion. No such representative can be counted in a later low epoch or as a three-leaf center in the upper counter. It is hidden until fixed. The other member, if later charged after release, is a different label. Thus Σ_low N₀+Σ_down z≤d. Since β(.70)<.029<λ, summing (1) in the two-regime proof gives the claimed bound.

## Limit of this price

On one marked fork, test a leaf and stop immediately. Under these checkpoint reductions a miss leaves one permanent charge and offers u in credit. A hit leaves one fixed defective and one booked pair, hence two permanent charges and credit 1−2u. At w the shortfalls per permanent charge coincide at λ. Improving this bound may require using information beyond that checkpoint.
