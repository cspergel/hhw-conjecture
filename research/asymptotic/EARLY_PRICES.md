# Width five after a forced prefix

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. We transfer the small-width conclusion of
[Miss prices](MISS_PRICES.md) to a conditional law at an earlier
cut. This is a separate construction from [Recharge](RECHARGE.md).
It does not assert that its late stopping point or repeated-hit
count can be retained.

## 1. Statement

Suppose a tree for d defectives on 3d items has height at most
3d-S with S tending to infinity. There is a contracted prefix
as below, leaving K defectives, G goods and t disjoint positive
triples with G=Omega(S). Write M for the number of mixed hits
fixed by the prefix rule. Use the uniform law on compatible
K-sets in the contracted continuation.

A first contact is a test touching any cut triple untouched
since the cut. Count a test once even if it touches several.
Write n_w for misses of reduced width w that are **not** first
contacts, and m_w for all misses of reduced width w. These
counts concern only the contracted continuation. With probability
at least 1-1/G,

    S + max(M+.28t, .0016 G)
      + sum_{w>=5} (.01 + 1.3(w-5)) m_w
      <= .755 n_2 + 1.141 n_3 + .976 n_4
                              + O(sqrt(G ln G)).             (1)

In particular even after deleting every first contact, there
must be linearly many misses at widths two through four in G.
This law depends on the strategy. A contacted triple can be
tested again, and those later tests are included in n_w.

## 2. Prefix

Use the disjoint triples and isolated pair reductions of
[Short clocks](SHORT_CLOCKS.md). Start at K=d, G=2d, t=0.
Remove fixed goods, skip empty tests and skip hits forced by fixed
defectives. In order of priority use the following moves.

* If a test takes at least two labels of one triple, require
  their pair positive on the hit, erase the triple and project
  the pair.
* For a singleton in a triple, miss it and project the remaining
  pair, erasing the triple.
* On any remaining contact fix one tested triple member
  defective, hit and erase its triple. Optionally when two
  different triples are contacted, fix one tested member of
  each defective and erase both. Count one mixed hit M either
  way. The second choice gives an actual two-defective hit.
* On a free test of width at least three hit and retain any three
  tested positions as a positive triple. Use the independent
  singleton cycle miss, miss, hit and pair cycle miss, hit on
  shorter free tests. Project the positive pair on a pair hit.

Stop at the first completed move with

    K - .65t <= .496 G.                                      (2)

Write Delta=G/2-K. The remaining height H satisfies

    H <= K+G-t-S-Y,       Y >= max(M, Delta/2) - O(1).

Indeed if a step removes D defectives, E goods and b net rows,
and costs c tests including projection, Y increases by
c+b-D-E. Creating a row costs one and adds zero to Y.
The first two rules add two and one respectively. Either
mixed rule adds one. Each such increment covers half the
increase D-E/2 in Delta. Complete short cycles have zero net
change in both quantities and incomplete cycles cost O(1).
The height reduction is on a contracted identifying tree as
in Short clocks. We do not count a future inserted test as
already observed in a transcript.

We always have Delta>=-O(1). Before stopping, and with bounded
overshoot at the stop, K+G>=S-O(1), K<=G/2+O(1), and
t<=.004G/.65+O(1). Thus G=Omega(S) and K-t>=.49G for
large S. These estimates justify feasibility inductively.
One witness per triple leaves ample spare defectives and
goods for each prescribed move. A leaf cannot occur before
the cut and every move spends depth. At the cut

    Delta + .65t = .004 G + O(1).

In particular the number of prefix moves is Omega(G) by
bounded increments from zero.

## 3. Choosing the conditional product law

Let a_i count compatible i-sets on the remaining positions.
These are coefficients of

    (3x+3x^2+x^3)^t (1+x)^(K+G-3t).

They are log-concave by [Layer transfer](LAYER_TRANSFER.md).
Take z=a_(K-1)/a_K and R=1+z. Independent bits with odds z
conditioned on satisfying the triples give count K probability
at least 1/(K+G+1), since the K term is maximal. Given count
K this law is uniform on compatible words.

Here the useful estimate is

    K-.65t <= (G+1)z <= K.                                   (3)

The middle expression equals the expected number of removable
defectives on the K-layer by counting deletions. A triple
blocks one deletion exactly when it contains a single defective.
For a specified triple let b_i count K-words with i defectives
in it. Moving a removable outside defective inside gives

    2(G-1)b_2 >= 2(K-t)b_1,
    3G b_3 >= (K-t-1)b_2.

Indeed there are two choices of destination in the first move
and one in the second. At most t-1 outside defectives are
protected by other triples. In reverse choose an inside
defective and an outside good. Since K-t>=.49G with linear
slack by (2) and the bound on t, the singleton fraction is
at most 1/(1+.49+.49^2/3)<.65. This proves (3).

Consequently 1.496-O(1/G)<=R<=1.5+O(1/G), and

    t-K+zG >= .35t-O(1).

The latter credit compensates for conditioning on positive rows.

## 4. Charging first contacts separately

Under this product law subject to the positive triples, further
positive answers are increasing constraints after deleting
earlier misses. A miss at reduced width w therefore has
conditional probability at most R^(-w), by setting the pool
to zero as in Miss prices. At a first contact this upper bound
can be multiplied by .791. Indeed with q=1/R, the untouched
triple is independent of the rest conditional on its positivity.
Taking one of its members gives factor (1+q)/(1+q+q^2),
and taking more only decreases the factor. Eventually q>=.665,
which suffices.

Set a=sqrt(ln(G)/G), v=exp(a)-1. At each test other than
first contacts of widths one through four, multiply by
exp(-a), with an extra factor 1+v R^w on a miss. At each
exceptional first contact multiply instead by

    (1+1.07v)^(-1),   with extra factor 1+v Rw on a miss,

where Rw means R times w. Both conditional expectations are
at most one. For the second this uses .791 w R^(1-w)<1.07
for w=1,...,4, with slack at R=1.496. At most t tests use
the second rule.

As in Miss prices, each exact-layer identifying leaf also
accepts additions on all u uncovered goods, preserving the
initial constraints. Apply Markov to the final product times
R^u on the exact layer, with expectation at most K+G+1.
Taking natural logs and dividing by a, except on probability
1/G we have

    H + .07t >= sum_misses price + u ln(R)/a
                                      - O(sqrt(G ln G)).

Here price is F_a(Rw) on exceptional first contacts and
F_a(R^w) elsewhere, with F_a(x)=ln(1+vx)/a. We used
ln(1+1.07v)/a <= 1.07+O(a), H=O(G).

Compare prices with Rw. At bounded widths F_a(x)>=x-O(a)
uniformly for bounded x. The deficits Rw-R^w at widths
two through four decrease with R in this range, and at
1.496 they are strictly below .755, 1.141 and .976.
Singletons and exceptional contacts cost only O(a) error.
For widths at least five the surplus is at least
.01+1.3(w-5) for all sufficiently large G. At R=1.496
the limiting surplus at five exceeds .013 and the limiting
derivative of F_a(R^w) there exceeds 2.9, using
ln(R)>=2(R-1)/(R+1). Both value and price derivative increase
in R and the price is convex in w. These strict margins
absorb the O(1/G) endpoint discrepancy.

Finally sum w=G-u and ln(R)/a>=R eventually. Substitution
of the height bound and (3) leaves S+Y+.28t on the left.
Since Delta/2+.28t>=.4(Delta+.65t)-O(1), this proves (1).

## 5. Remaining issue

The proof uses the mode at this early stop. After arbitrary
further conditioning the same odds need not make the exact
count typical. In particular many singleton hits can leave
one defective among many goods. Nothing proved here rules
out the required number of non-first-contact narrow misses.

Run python -B -m unittest test_early_prices. The checks cover
local prices, prefix arithmetic, small layer counts and
adaptive conditional expectations. They do not certify the
general asymptotic argument or the inherited projection.
