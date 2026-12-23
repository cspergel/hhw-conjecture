# How many old padding items can one pooled answer restore?

**Unreviewed research draft.** A one-step result in the public
comparison law of [REUSE_WITNESS](REUSE_WITNESS.md). It gives a
bound independent of the number of blocks touched, with correlated
padding allowed. It does not cover general sequences of observations.

## Setting and result

Fix the history just before one binary OR test. Track distinct live
padding bits u, each used alone with its own fresh recipient i on
an earlier hit. Each recipient block has clauses xab and xy, Gibbs
weight proportional to z to the number of ones, z = .235. Its tested
bit i was a wing a (A) or pendant y (P). All padding is exterior to
the tracked blocks. Assume the following.

* Conditional on the exterior, the tracked blocks are independent.
  Each has its original law if its u is one, or that law conditioned
  on i being one if u is zero. This holds for disjoint fresh blocks
  with only the specified hit constraints and exterior evidence.
* On the full history before the OR, changing a live u from zero to
  one with all other positions held fixed preserves admissibility and
  multiplies mass by at least z. The same flip works on any branch
  where u remains live. A miss fixing u to zero cannot restore it.

Count a live bit as a **candidate** if its public probability of zero
after this OR is greater than .639, a necessary condition for ordinary
reuse by [RENEWAL](RENEWAL.md). Such a bit was below threshold before
the OR. This counts simultaneous possibilities, not a guarantee they
can all actually be used.

1. On a hit there are at most **two** candidates. Two are possible.
2. A miss can give arbitrarily many candidates. If the miss branch
   has n candidates its conditional probability is at most .595^n.
3. The expected number of candidates is at most **two** per test.
   The test may include arbitrary exterior positions and arbitrary
   subsets of any tracked block.

## Proof

Write p for the original probability that i is one, m = 1-p.
For A and P, p is respectively about .269276 and .366832.
If q is the posterior probability of u being zero on a candidate
branch, flipping u shows

$$P(i=1\mid u=1,\text{branch})\ge zq/(1-q)>.415.$$

Before testing, even conditional on the other padding bits,
the same flip gives a zero probability at most c = p/(p+z),
since given u=1 the recipient has its original law. This upper
bound is below .610. No independence of old padding is assumed.

For a local tested subset S put a = P(S misses) in the original
law and b = P(S misses given i=1). On conditioning on u=1, let t
be the probability the rest of the OR misses. The recipient is
independent of this rest under that conditioning. Thus the left
side of the flip bound on a hit is

$$p(1-bt)/(1-at).$$

It can exceed .415 only for a>b and then increases with t.
An empty S cannot qualify. For any other hit candidate the
conditional miss probability of its local part is either a or b,
hence at most a. Bounds for several other blocks multiply by
conditioning on the full exterior first.

Suppose three hit candidates exist and select any three. Enumerate
the 15 nonempty S for each type. Fourteen rows have a>b. Taking
the largest a among those rows, the other two selected blocks give
t at most the square of that maximum. Delete rows unable to reach
.415 and repeat until stable. The remaining rows in bit masks
(x,a,b,y) = (1,2,4,8) are

| Type | Local masks |
|---|---|
| A | 2 |
| P | 6, 8, 10, 12, 14 |

In a mixed triple the A row fails with t at most m_A times m_P.
For three P rows, mask 6 fails with t at most m_P squared.
Consequently the three have the same type and all have b=0 and
a at most m for that type.

Let L be the probability the entire OR misses. A miss requires
all three pads to be one, and then has probability at most m cubed.
Each pad has pretest zero probability greater than r(1-L), where
r=.639. The probability at least one of the first two pads is zero
is greater than (2-c)r(1-L), by counting the first zero plus the
second zero with first one, using the conditional cap c. Hence

$$L\le m^3[1-(2-c)r(1-L)].$$

But the posterior on a hit is at most

$$c/(1-L)\le c[1-(2-c)rm^3]/(1-m^3)<r$$

for both types. This contradicts three candidates.

On a miss the flip bound instead requires p b/a > .415, with a
positive. The only masks are 1 and 5 for A, and 1, 3 and 5 for P.
All have a<b<.595. Conditional independence gives the stated
probability bound. The two candidate lists for the same query are
disjoint since a-b has opposite signs.

If the miss has n at least three candidates, two hit candidates
are impossible. For either proposed hit candidate t is at most
the largest a among hit rows times .595 cubed, using the other
hit candidate and three miss candidates. No hit row reaches .415
there. Thus the expected count is at most 1+(n-1)(.595)^n, below
two since the extra term decreases from n=3. For n at most two
both branches already obey the bound.

## Examples and limits

Use independent old bits with zero probability s=1/(1+z).
For two pendant hits each with one old bit, take the OR of the two
pendants. Before it each old bit has zero probability
q=s(1-m_P)/(1-s m_P). Each pendant is zero with probability
f=(1-s)m_P/(1-s m_P). The pooled hit raises each old bit's zero
probability to q/(1-f^2). Multiplying by m_A gives about .474,
inside the ordinary wing window. This is a local example only.

Instead start n independent old bits with zero probability .76
and use pendant hits. A pooled miss on all n centers forces every
pendant positive and restores the .76 marginal on every old bit.
The next pendant miss probability is then inside the numerical
window. This disproves a pathwise two-candidate bound on misses.

The expectation bound sums over predictably selected tests under
these hypotheses. It does not count a later restoration after
several contacts have created dependencies, or give the transfer
to the exact-count experiment. In particular it cannot simply
replace the incidence term in REUSE_WITNESS. High fallback is
still open.

Run python -B -m unittest test_pool_reuse. The [rational checks](test_pool_reuse.py)
use the local law in [test_reuse_witness.py](test_reuse_witness.py).
