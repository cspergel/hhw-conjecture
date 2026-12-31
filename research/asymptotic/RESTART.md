# Restarting from exact excess three

Unreviewed AI-assisted research draft. This removes the extra
lower-bound assumption for target **four** in [Descent, section
5](DESCENT.md). It does not remove the one-test allowance or
prove the asymptotic cutoff.

**Theorem.** If the fixed-ratio cutoff fails, then at arbitrarily
large base weights k there is a list of q disjoint positive pools
of sizes at least three, of total excess four, with height at most

    F(k,G) + q + 1.

As in Descent, F(k,G)=M(k,k+G), the constrained family has k+q
defectives and G goods, and excess is the sum of sizes minus 2q.
The lower bound is F(k,G)+q. The possible lists are (6), (5,3),
(4,4), (4,3,3) and (3,3,3,3). The claim is existential and does
not specify which list occurs.

## 1. Numerical setup

Choose 0<e<.01 as in [Affine](AFFINE.md). Use the same minimizing
instances, changing the coefficients to

    a=.399,   A=2+a,   B=(1-a)/2-e=.3005-e.

The argument of Affine applies since A+2B=3-2e and
A+4B<=3.601<log2(3125/256). With t=F(d,g), at bounded offsets
x>=0, 0<=y<=2x put

    r=2x-y,
    D=F(d-x,g-y)-t+Ax+By,
    W=F(d-x,g-y)-t+3x-floor(r/3).

We have D>=0 for all sufficiently large chosen instances. At
x>0, W<=0 implies r>=3 since W=D+2ex+Br-floor(r/3).
At the origin the first query has size at least three by the
same transfer argument as in Affine.

We start once with the empty forest at the origin. Every later
restart is at an ordinary base with x>0,

    W<=0,    0<=D<=.394.                                   (1)

Write h=F(d-x,g-y) for the current ordinary cost. All counters
in the next section are offsets from this current base.

## 2. Two ways to start the forest

At a restart apply [Descent, section 1](DESCENT.md). If an
ordinary row (i,z,c) holds, move directly to (x+i,y+z).
The reserve r changes by 2i-z>=-3. The five rows give

    change in D <= Ai+Bz-c <= -.0985,
    change in W <= 3i-c-floor((2i-z)/3) <= 0.

This is another restart satisfying (1).

Otherwise the proof of the five rows produces a tight list of
excess three at local offsets (2,0) or (2,2). The ordinary cost
there equals h-4 or h-5 respectively. Indeed the constructed
budget, after subtracting the pool count, is h-4 or h-5
and a strict inequality would give row three or five.
Start the forest with this list, using initial counters

    T=2,  b=0 or 1 respectively,  z=2b,  J=0.

Here T includes the two selected hits, b includes any initial
pair miss, z counts removed goods and J counts current links.
For the very first forest at the origin use all zeros instead.

## 3. Stop at the first failed equality

Use the core forest and cleanup of [Descent, sections 3 and
4](DESCENT.md). With m cores and links combined and excess E,
the base and upper budget are

    (d-x-T-J, g-y-z),      h-2(T+J)-b+m,      z<=2b.

Put u=T-b. In the first forest u<=E. In every later forest
u<=E-1, since it starts at E=3 with u<=2. A triple hit raises
both by one, a link changes neither, and a miss decreases u
by one and E by at most one.

Before E=4, fixing the child endpoints leaves one representative
per component, hence

    F(d-x-T,g-y-z) <= h-2T-b.

If this is equality, every representative choice is tight.
The same root rule and all three transitions in Descent apply.
They use equality here, with no assumption that the original
linked family is tight. If the inequality is strict, stop and
restart at the ordinary representative base. In this case let
i=T and let l>=1 be the difference between h-2i-b and the
ordinary cost there.

At E=4 instead prune two-item cores and project as in Descent.
The last move was a triple hit, so at most two effective links
remain by its count of large cores. Put i=T+J' with J'<=2.
The disjoint list has upper budget h-2i-b+q at local offsets
(i,z). Let l be h-2i-b minus the ordinary cost there. If l<=1
we have the theorem. Otherwise restart at that ordinary base
with l>=2.

## 4. Why the restarts terminate

For either type of forest restart put v=i-b. Since z<=2b,

    change in D <= a v - l - 2eb,
    change in W <= v - l - floor(2v/3).                    (2)

The second bound uses floor((r+2i-z)/3)>=floor(r/3)+floor(2v/3).
Here are the largest possible changes, dropping the -2eb term.

| Forest | Reason | max v | min l | max change in D | max change in W |
|---|---|---:|---:|---:|---:|
| first | representatives | 3 | 1 | .197 | 0 |
| first | projection | 6 | 2 | .394 | 0 |
| later | representatives | 2 | 1 | -.202 | 0 |
| later | projection | 5 | 2 | -.005 | 0 |

The first forest starts at D=W=0. Its failure therefore gives
(1). Every subsequent failure decreases D by at least .005,
including ordinary rows. Nonnegativity of D permits at most
78 subsequent failures. This is why we changed .4 to .399.

For completeness, none of these comparisons crosses the lower
boundary r=0. At every representative check including the stop,

    0 <= D_new <= D + a u - 2eb,                           (3)

where D_new uses the ordinary representative cost. In the first
forest reaching u=0 after the initial hit is impossible by
(3), as b>0 then. In later forests reaching u=-1 is impossible
since D<=.394<a. At the proposed first such step support is
available because the new reserve is at least r+2u, nonnegative
in the first case and at least one in the second. The projected
endpoint has at least as much reserve. Any actual forest failure
has v>0 by (2) and D<=.394, so the new x is positive.
The comparison in (3) at the stop only needs the representative
restriction, which is valid before projection regardless of
tightness.

All uses of bounded offsets can be fixed in advance. By (3)
and u<=4, b<=1/e, T<=b+4. Link additions are bounded by T+2
since each joins components, a later forest starts with at
most two components, and only triple hits can add components.
Every step increases one of the counts of hits, misses and
added links. Thus no forest can run indefinitely. For example
100(3 ceil(1/e)+30) bounds cumulative x including the first
proposed exit from these bounds and every comparison endpoint.
The upper boundary of the minimizing domain is linearly far
away. Counts remain large enough for every fixed local
restriction. This proves the theorem.

The proof uses only the previously stated forest, projection and
five-row arguments. See [Rate bounds](RATE_BOUNDS.md) for a
separate alternative at arbitrary fixed targets. Run python -B
-m unittest test_restart test_descent on one line. These finite
checks do not establish the general theorem by exhaustion.
