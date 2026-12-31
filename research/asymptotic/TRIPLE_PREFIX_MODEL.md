# A numerical model with legal triple prefixes

Unreviewed AI-assisted research draft. The numbers below are
artificial. They do not give a testing algorithm. They show a
limitation of trying to force exact excess four from the
[weighted minimum](WEIGHTED_MIN.md) comparisons and bounded
lookahead alone.

## 1. A model on a whole range of weights

Write k for base defectives and g for goods. Let

    tau=.0005,   w=1-6 tau=.997,   c=2+w/3,
    F=ceil(c k + g/3),
    C_E=ceil(c k + g/3 + w E/3),
    K_E=min(F+1,C_E).

For the model assign a list of q disjoint positive pools of excess E height
K_E+q. This treats all shapes at a given excess alike. Since
0<w<1 and 4w>3, K_E=C_E for E<=3 and K_E=F+1 for E>=4.
Thus no list of excess four is tight in the model. Use it only
for bounded pool sizes and ample free labels as below. It need
not handle pools so large that they are automatically positive.

Use a=.399, A=2+a, e=.0004, B=(1-a)/2-e and eta=1-3B as
in Weighted minimum. On the diagonal the limiting saving per
defective is 2 tau>2e. In the minimization domain E<=3,
k<=L, 2k+2E<=g<=4k, removing the ceiling gives

    K_E - Ak - Bg - aE
        >= (eta/3)(g-2k-2E) - 2(tau-e)(k+E)
        >= -2(tau-e)(L+3).

Equality holds at k=L, g=2L+6, E=3 whenever L+3 is a
multiple of 1000. Indeed the expression inside C_3 is
3L+3-2 tau (L+3), integral there. Also K_3=F at that
point. All three excess-three shapes realize the minimizing
value, including the lone five-pool.

## 2. Comparisons respected

* Adding one or two goods increases F by zero or one.
  Deleting one defective at fixed goods lowers F by two or
  three. These give the ordinary pair upper bound via its
  miss term, restoration, two more items, downward transfer
  and monotonicity in defectives at fixed population in the
  large saving region considered here.
* At fixed excess deleting a defective reduces K_E by at
  least two. Shortening a pool cannot increase normalized
  cost. Insertion of a positive pair has exactly the required
  one-test overhead in total cost.
* K_(E+1)(k,g+j)<=K_E(k,g)+1 for j=1,2. For E<=3 use
  j+w<=3 and K_(E+1)<=C_(E+1). For E>=4 use the ordinary
  bound. This includes the two-good numerical comparison of
  [Pool growth](POOL_GROWTH.md). Its one-test doubling
  inequality follows from F<=K_E<=F+1.

## 3. Legal splits through linear depth

Test three fresh labels, avoiding every constrained pool.
A miss removes three goods. A hit adds a positive triple,
leaving total defectives unchanged and reducing the base
weight by one. The assigned budgets satisfy

    1 + K_E(k,g-3) = K_E(k,g),
    2 + K_(E+1)(k-1,g) <= K_E(k,g).

The first is periodicity of the ceiling. For E<=3 the second
uses c-w/3=2. For E>=4 use the ordinary vertical inequality.
The coefficient two accounts for both the test and the new pool.
No projection or conditional independence is required.

Start at k=L, g=2L+6 with any fixed list, or the empty list.
Use fresh triples for floor(L/10000) steps. At every node
k>=.9999 L, g>=1.9997 L and q<=q_initial+.0001 L.
There are enough free labels, both answers are feasible
and all constraints can be filled to the required weight.
The all-miss path goes slightly below 2k, where we still
use the same formulas.

For sufficiently large L the assigned heights respect
individual testing at every node. Indeed

    k+g-1-K_E >= (2/3)(g-2k)+.001k-3 > 0.

They also pass counting even if positivity is ignored.
With x=2^(-2.28), y=2^(-1/3), one has x+y<1. For instance
x<.2062 and y<.7938 by raising to powers 25 and 3.
The binomial theorem gives

    log2 binom(k+g+q,k+q) <= 2.28(k+q)+g/3 <= K_E+q,

using q<=k/100 for large L and c>2.32.

This supplies genuine prefix trees with assigned budgets,
including for growing numbers of positive triples. No
continuation trees at their frontier have been supplied.
An inequality involving additional legal queries, interactions
between separate candidate trees, or behavior farther from
these layers might exclude the model. We claim consistency
only with the displayed comparisons and bounds, with no
claim about the true values of M.

Run python -B -m unittest test_cross_min. The tests sample
the formulas in integer arithmetic and check all hit counts
at each depth in one example.
