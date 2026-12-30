# A fourth test can pay for three distinct contacts

Unreviewed AI-assisted research draft. This extends the
[three-contact calculation](THREE_CONTACT_LIMIT.md) beyond
its stopping point. It gives an adaptive rule for overlapping
triple histories, including explicit charges for interruptions.
The global asymptotic conjecture remains open.

## 1. Rule

Use the initial and terminal hypotheses of [Two originals](TWO_ORIGINALS.md).
Start a block at a fresh positive triple x,b,c. Use the actual
query x OR y with one unlinked assigned item y. After a hit,
the allowed next contact is b OR t, then after two hits c OR u.
Adjacent contacts need not be consecutive. Choose the order
of the companions publicly as needed. The pads y,t,u are
distinct, unlinked and publicly unfixed when acquired.
Reserve each for this triple until it is resolved.

* At a miss close this triple. On the first miss project the
  isolated b,c pair as usual, retaining a spare and booking
  one defective and one depth. On a later miss assign the
  full triple subject to all its previous hits and this miss.
* After three hits a query containing **any two of x,b,c,y,t,u**
  can close the triple with no charge. Require a hit on just
  those two and assign the triple. Ignore arbitrary extras.
  A repeated known pair need not be tested and cannot supply
  fictitious depth.
* One can also close earlier on certain subsets, listed below.
  Between contacts observe assigned items not reserved for a
  current or preexisting group, start other fresh triples by
  this rule, or advance those already started. The next triple,
  pad and closing pair may depend on previous answers. Multiple
  live triples can share exterior constraints but not pads.
* At any point one can instead interrupt a live triple,
  silently assigning it and releasing its pads. At one, two,
  three previous hits charge respectively log2(1.14),
  log2(1.18), log2(1.51) bits. A pending test remains available.
  At block end interrupt every triple still live.

Fix the block policy publicly in advance, including its
answer-dependent choices. On one path open at most B triples,
where B may be any fixed positive integer. There is no separate
bound on the number of ordinary assigned tests other than the
remaining height. All older pending groups and their partners
are left unchanged. Use the usual removal of known goods
and skip known answers. Use only real tests. At a projection
one may resume on a chosen optimal tree for the smaller full
family by the [projection lemma](STAR_LIFT.md).

There is a public mixture of this block and a second option
that stops immediately after the opening. For the **resulting**
policy the increment to the height comparison is at least

    E[.001 N - log2(1.14) I_1 - log2(1.18) I_2 - log2(1.51) I_3],

where N is the number of fresh triples opened here and I_j
counts interruptions at j hits. This replaces all previous
charges and gains for these moves. In particular it gives
at least .001 per block when no interruptions are needed on
any allowed path. The direct opening option is not an
interruption. Do not select a posterior minimum of policies.

## 2. Supporting calculation

Use odds z>0, M=1+z, V=M^2, L=2+z, U=V+L,
s=mu-1 and T=2^W z^s as in Three-contact limit.
All logs are base two. A fresh triple has mass z T. Count
one power of z per assigned defective or booking and a
factor two per depth. Divide triple formulas by z.

For z <= 33/200 use the direct opening option. On a hit
assign the triple and on a miss project the isolated pair.
As in Three-contact limit the reference hit probability
2M/(2M+L) gives ratio F=4 M U/((2M+L)T) at either old y.
F decreases up to 33/200 by the increasing slope function
there, checked against s at that endpoint. Here F exceeds
2^.001. This option processes only one triple.

For z >= 33/200 put C=2.682+5.828z. This majorizes
2^.001 T by the tangent to the concave power at 33/200.
Use the four reference weights in thousandths

    p = (459,246,123,172).

For each triple use conditional predictions from this list:
after j previous hits let S_j be the sum from index j
onward, starting with index zero. Predict the next miss with
probability p_j/S_j, the next hit with S_(j+1)/S_j.
A closing test has predicted hit probability one.
These local predictions need not agree with the actual law.

Fix the old pad bits a for a live triple. Let K_i(a) be the
divided word mass on a first miss at contact i+1, including
an extra two for a projection. Thus K_0 is 2M at y good and
zero otherwise. For i=1,2 sum z^(weight-1) over the seven
nonzero triple words satisfying the first i hits and the
following miss. No future pad bit is used. Define

    R_j(a) = 1000 C - sum_{i<j} 2^(i+1) p_i K_i(a),
    D_j(a) = R_j(a)/(2^j S_j).

The provisional mass of a live triple is z D_j(a).
In particular D_0=C. The following are all R_j in increasing
binary order of the pads, with y the low bit. Each entry
lists constant and linear coefficient.

    j=1  (846,3992) (2682,5828)
    j=2  (-138,3008) (714,4844) (846,3992) (2682,5828)
    j=3  (-138,2024) (-270,3860) (-138,3008) (714,4844)
         (-138,3008) (714,4844) (846,3992) (2682,5828)

All are strictly positive on the high range. A hit adds
one new reserved pad but does not assign the triple yet.
By subtraction,

    D_j = 2 (p_j/S_j) K_j + 2 (S_(j+1)/S_j) D_(j+1).

This identity holds separately for every value of the new
pad, whatever its correlations. At opening replacing T by
C gives the claimed gain. The provisional D_j need not
be valid prices at low odds. We use a single multiplier for
the entire block and eliminate all provisional masses before
the mean adjustment.

## 3. Closing a live triple

Redraw just its j pads and any designated extra assigned
labels, holding the rest of the list fixed. Without the
total, allowed pad patterns form a nonempty increasing
family E if the extras are summed out. With no designated
extras write J(a) for the sum of z^(weight-1) over triple
words meeting all j earlier pairs and the proposed closing
subset. The required inequality is

    sum_{a in E} z^|a| [ 2^(j+1) S_j J(a) - R_j(a) ] >= 0.   (1)

At j=3 the factor is 2752. There are 19 nonempty increasing
families on three bits and 15 possible pairs. For every
one of these 285 comparisons all coefficients after shifting
z=33/200+w are nonnegative. For instance one can compute
each polynomial by assigning 1836 M to the projected first
miss when y is good, 984 per weighted word to either later
first miss, and 2752 per weighted word to a successful
fourth hit. Subtract 2682+5828z per pattern and include
the pad weight. This is independent of any proposed law
on the assigned exterior.

The following table gives the other checks. A string denotes
a subset sufficient for a hit. k additional unlinked, unfixed
assigned labels outside the triple and its pads join that
subset. A dash denotes no required inside item. Arbitrary
further query items may be ignored.

| Hits j | k | Alternative inside subsets |
|---|---:|---|
| 1 | 0 | xb, xc, xy |
| 1 | 1 | bcy |
| 1 | 2 | x, bc, by, cy |
| 1 | 3 | b, c, y |
| 1 | 5 | - |
| 2 | 0 | xb, xy, bt, yt, bcy, xct |
| 2 | 1 | xc, bc, by, cy, xt, ct |
| 2 | 2 | y, t |
| 2 | 3 | x, b |
| 2 | 4 | c |
| 2 | 6 | - |
| 3 | 0 | every pair among xbcytu |
| 3 | 4 | x, b, c |
| 3 | 5 | y, t, u |
| 3 | 10 | - |

For k>0 the check uses all extra patterns with Bernoulli
odds z. This suffices even with correlations. At a fixed
pad pattern the extra all-good word has relative mass at
most 1/M^k, since if possible all patterns are allowed.
Only that word can require a hit inside. The total extra
mass divided by M^k is an increasing function of the pad
pattern, since raising a pad never removes choices. Decompose
it by its positive levels into a nonnegative sum of indicators
of increasing families. Thus the same check with free extras
for each family proves the general inequality.

For interruption replace J by the unrestricted word mass
meeting the earlier hits and replace 2^(j+1) by 2^j times
the specified cost factor. This time the checks use a shift
on the ray starting at 33/200+2 and eight intervals of
length 1/4 below it. On [l,r], for degree at most n check
nonnegative coefficients of (1+x)^n f((l+r x)/(1+x)).
This proves nonnegativity up to the right endpoint by
continuity. On the other hand, trying to close at three hits
by forcing a **single** inside item fails (1) at 33/200 for
each choice on at least one family. That only excludes this
specific forced-hit calculation.

## 4. Interleaving and mean transfer

At a fixed multiplier use the conditional entropy of the
assigned list plus its expected weight times log2 z and
the expected log masses of unassigned groups. Keep fixed
bits on the list. Add booked weight and depth when incurred.
At each step condition on the unchanged outside list. For
a local input with masses I the entropy plus expected log
mass is at most log of their sum. Use the normalized output
masses including predicted answer probabilities and depth
factors. Subtracting public answer entropy costs at most
expected negative log prediction, averaged over the outside.
An assigned-only observation uses prediction 1/2 and changes
no values. An interruption has no test or answer cost.

The input and output inequalities above apply conditionally:
other live masses depend only on their own reserved bits
and are unchanged. They need not be statistically independent.
The new pads can be chosen after earlier answers. No step
requires knowing a future closing subset. This is why the
same p for all cases matters. Changes in the posterior of
untouched triples telescope in expectation. One may impose
an actual positive restriction on the named subset and
keep the tested extras unresolved. No negative branch of a
forced-hit rule is needed.

At the end there are no provisional masses. The net inequality
is the claimed score plus log2 z times the difference between
actual assigned and booked weight change and the removed
targets. For each z there is a policy attaining a nonnegative
adjusted score. By the public convex-hull separation argument
of [Public mean](PUBLIC_MEAN.md) take a public mixture at
the block start with zero expected discrepancy increment
and nonnegative score after charging. For clarity the hull
can include all feasible finite laws on the two public plans
with the stated restrictions, including limits. It is compact
and entropy is continuous. If strict separation from the
vertical ray used a zero score coefficient, perturb it
positively before rescaling. The predictions and provisional
prices are proof devices, not required from the algorithm.

All-redraw feasibility is checked before a block. Increase
the stop buffer by 30B plus a constant. On a path at most B
triples are opened. An opening and continuation retain the
assigned pads. Each closure or interruption redraws at most
three pads and ten other labels and consumes at most three
triple members including bookings. This counts changes
along a path, not the union over all counterfactual choices.
Untouched groups have the old feasible weight intervals.
One may complete live groups provisionally with all members
defective. The buffer thus allows every local choice while
retaining the common total. Intervening assigned observations
do not redraw anything. Treat the whole block as one public
step in the report argument. For fixed B the old O(n^(2/3))
error remains, with constants depending on B.

One can also take B=ceil(n^(1/6)) if an o(n) error suffices.
The discrepancy increments are then O(B) at O(n) public
steps. The same sign reports with length ceil(n^(1/3))
have total expected absolute drift O(B n^(2/3)) and cost
O(n^(2/3)) bits. The larger stop buffer contributes O(B)
more by the interior margins. This gives O(n^(5/6)).
It does not justify a linear number of simultaneous live
triples at that error.

## 5. Reproduction and scope

Run python -B -m unittest test_fourth_pair test_three_contact_limit.
The first test checks the tangent, residuals, 532 closure
comparisons, interruption bounds, singleton failures and two interleaved
triples with cross-pad clauses and adaptive closing pairs.
[FourthPair.lean](FourthPair.lean), run with Lean 4.37.1,
independently checks the central 285 cases by packing the
shifted coefficients in base 2^80. For degree k the integer
(33+2^80)^k 200^(5-k) encodes the coefficients after scaling
by 200^5 and substituting z=(33+X)/200. Each coefficient
is at most 200^5 by the sum of the coefficients at X=1.
The separate noCarry bound dominates the sum of all terms
on either side, so digit comparisons are sufficient. Lean
checks the packed arithmetic, not this interpretation,
the entropy argument, or the full conjecture.

The [three-contact obstruction](THREE_CONTACT_LIMIT.md)
still applies at its stated stopping point. This uses a
real fourth test. There is no proof an optimal tree must
supply it or that interrupting the other histories is cheap
enough on average.
