# Counting at a wide miss

Unreviewed AI-assisted research draft. This strengthens
[Wide timing](WIDE_TIMING.md) when the return count is close
to its lower bound. The asymptotic conjecture remains open.

## 1. Result

In the setting of [Paid misses](PAID_MISSES.md), take d
defectives on 3d items and height at most 3d-S for sufficiently
large S. On one path retain the conclusions of both drafts.
Use their notation M=X+J, N for designated free pair misses,
h for hits before the current test and g for goods still
uncovered immediately before it. Put

    D = 2.78 M - S - .14 N,
    beta = 2^(1/w)-1,    a = log2(3/2).

Then D>=0 and at **every** miss of reduced width w>=10,

    d + X - h <= beta g + 2 beta (D + 4)/(a - 5.8/w).     (1)

For w>=14 one can also use

    d + X - h <= beta g + 2 beta D/(a - 8/w).               (2)

For example at w>=28 the second correction is at most
7 beta D. If D=o(d), the correction to beta g is o(d/w)
uniformly for w>=10. This replaces the term 1.06 beta d
in the first timing bound in that regime. Keep the previous
bounds when stronger. The assertion concerns one common
path for all widths.

## 2. Returning to ordinary inputs

Consider a state of the marked induction of Wide timing.
There are b disjoint positive triples and positive clauses
on the exterior only. For each legal exterior word A let
r=K-b-|A| for remaining defective count K. Its artificial
mass is U(b,r). Its actual number of completions is

    T(b,r) = [z^r] (3+3z+z^2)^b.

A key coefficient comparison is

    U(b,r) <= 2^(-.834 b) (4^r/3^b) T(b,r)                  (3)

on the support. Indeed use just the K0 option at every
step of the minimum, dropping truncations for an upper
bound. Coefficient by coefficient,

    1+4z+5z^2 <= (3+3(4z)+(4z)^2)/3.

All coefficients are nonnegative, so taking powers preserves
the comparison. In any subfamily defined by exterior words
with positive total mass Z', the ordinary count F satisfies

    log2 F >= log2 Z' + 1.834 b + a b - 2 E[r],             (4)

by summing (3) in reverse and using Jensen on 4^(-r).
The expectation uses normalized artificial mass in that
subfamily. Zero-mass words may contribute additional inputs.

## 3. How a large pool forces small r

Let b>0. Suppose an exterior pool Q of width w misses on
at least half the mass Z. Write Z' for the miss mass and
take expectations conditional on this miss. Add any j<=r
members of Q to the defective set of a miss word, keeping
everything else on the exterior fixed. Positive clauses
remain true. The target determines the source by removing
its intersection with Q. By iterating Wide timing (3),
its mass is at least the source mass times

    binom(r,j) / binom(4b,j).

The support is downward closed. Including j=0 and summing
over all subsets gives

    2 >= Z/Z' >= E[ sum_j binom(w,j) binom(r,j)/binom(4b,j) ].

Keeping j=0,1 gives E[r]<=4b/w. For w>=10 put
x=wr/(4b), delta=w/(4b), y=max(0,x-2 delta).
The terms j=1,2,3 are at least y, .45 y^2, .12 y^3
respectively. Indeed replace each falling denominator
factor by 4b, bound the numerator factors from r below
by r-2 when r>=3 and use

    binom(w,2)/w^2 >= .45,   binom(w,3)/w^3 >= .12.

For r<=2 the bounds are zero. The polynomial
f(y)=y+.45 y^2+.12 y^3 is increasing and convex on
nonnegative arguments. Thus f(E[y])<=1 by Jensen.
Since f(.725)>1, we have E[r]<=2.9 b/w+2.

Consequently (4) on the miss child gains at least

    B(b,w) = max( (a-8/w)b, (a-5.8/w)b - 4 )

over log2 Z' + 1.834 b for w>=10. This comparison
does not assume independent answers or prescribe a particular
word at the eventual leaf.

## 4. A single change of counting rule

Follow Wide timing. At a marked cut, on the first exterior
miss with w>=10, b>0 and B(b,w)>0, take the usual
larger-mass branch and then forget all marks as bookkeeping
devices. Keep their b positive triple constraints as ordinary
exterior clauses. Use precisely the b=0 continuation of Paid
misses, including its free pair rule. Make no new assignments.
The actual state at this switch consists of all the counted
inputs, since the only other constraints are exterior. The
switch is made in the reduced simulation before lifting.

Here is the score check. The b=0 continuation gives length
at least log2 F - 1 + .14 N_tail. The triggering test adds
one, and 1+log2 Z'>=log2 Z. Thus the usual inductive bound

    L + 2.78 J >= 1.834 b + log2 Z - 1 + .14 N_tail

at the parent gains B(b,w). Carry this single bonus unchanged
through earlier steps. Their branch choices and mass
inequalities are unchanged, and projection insertions still
give their unit of length. A last-miss exchange preserves the
length guarantee and can only remove a designation. No future
assignment needs any of the forgotten marks. The triggering
miss itself cannot be a final identifying test in the reduced
family, since (for b>0) any supported word has at least three
completions. Earlier openings of forgotten marks need no
excess-hit credit. Place the triggering miss in R and charge
subsequent misses as in the b=0 continuation.

Hence the marked cut comparison of Paid misses (5) gives

    1.778 X + 2.78 J >= S + .14 N + bonus,

where the bonus is zero if there is no switch. In particular
D covers the bonus. At the separate crossing stop N=J=0
and X>=.55 S, so D>=0 there too.

The hit ledger in Wide timing (6) survives the switch because
e increases by b as b becomes zero. Before and at the switch
every simulated miss with w>=10 satisfies D>=B(b,w) when
b>0, since any earlier eligible miss would have triggered it.
After the switch and at the crossing stop use b=0 throughout.
In all cases Wide timing (4) and the ledger give

    d + X - h <= beta (g + 2b).

Substituting the two upper bounds on b proves (1) and (2).
The denominators are positive in the stated ranges since
a>.58. For w>=28 use .58-8/28>2/7. On lifting, inserted hits
only improve timing. Appended segments with a wide miss have
h>=d+X by the terminal argument in Wide timing, which uses
only the ledger, the final b=0 rule and the earlier projection
conventions. This proves the claim on the lifted path.

The limitation is substantial. Even D=0 allows wide misses
once h reaches d+X, and no estimate here forces D=o(d).
This charges remaining marks at one switch. Summing the
bonus over successive misses would reuse the same triples.

Run python -B -m unittest test_wide_cost. The tests check
the polynomial comparison, subset counts, constants and
small constrained families. They do not certify the general
path induction or the earlier drafts.
