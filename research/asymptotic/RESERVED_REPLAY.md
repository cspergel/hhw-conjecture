# Keeping extra defectives for a late continuation

Unreviewed AI-assisted research draft. This removes the
early-entry hypothesis from the cumulative conclusion in
[Layer replay](LAYER_REPLAY.md), on the path with double
returns. It also charges biased splits in the continuation.
The asymptotic conjecture remains open.

## 1. Result

Use the setting of [Paid misses](PAID_MISSES.md), d defectives
on 3d items, height at most 3d-S, S sufficiently large. On
one path retain the disjoint returns and the inequalities

    M=X+J >= S/2.78,
    R+u+N >= S+M-2,
    2.78 M >= S+.14 N.                                      (1)

Here N counts the designated free pair misses only up to
the new stopping rule below. Later misses belong to R.
There is an absolute constant C such that

    u <= C log2(d+2),
    W <= C [log2(d+2) + r log2(3 e d/r)]                    (2)

for the total reduced width W of **any** r>=1 misses on
the lifted path. Here e is Euler's number. This includes
misses after arbitrarily many hits. We make no claim of
majority timing on this path. The constants in (2) are
large and the statement is asymptotic.

In particular, a proportional saving S>=epsilon d forces
a linear number of contributing misses in R and N together.
Indeed their total width is at least S+M-2-u, whereas
o(d) misses have total width o(d). If M<=.4 S then R
alone needs linearly many, since (1) implies R+u>=.6 S-2.
In each assertion already a bounded range of widths starting
at two contains linearly many such misses. This follows
by discarding widths above a sufficiently large constant,
since their number is at most 2d divided by that constant.

## 2. Two counts at the same node

Follow [Double returns](DOUBLE_RETURNS.md) to its cut. Write
K,G,t for actual defectives, goods and rows there. We have
G<=4.12 K+O(1), t<=.53 K+O(1), and K grows at least linearly
in S. If X>=.55 S we already have enough returns. Take the
ordinary continuation in Layer replay section 4, with
K-t>=.47 K-O(1). Its B is bounded, so (4) there and the
lifting argument give (2), and (1) follows as at the old
crossing stop.

At the other cuts take

    j=floor(10^(-8) K).

Track a virtual count of K-j defectives and G+j goods
on the same positions and with the same positive constraints.
The identifying tree always operates on the actual count.
The j additional defectives have no appointed labels yet.
At every state any supported virtual word can be extended
to an actual word by changing any j current goods into
defectives. Positions in earlier misses have been deleted.
All surviving restrictions are positive. When a restriction
fixes one or two defectives we subtract the same number
from both counts. A miss subtracts the same goods from both.
We check below that the reserve always fits.

Use the U of [Wide timing](WIDE_TIMING.md). At the initial
marked cut let Z_i be its total mass with K-i defectives
and b isolated marks. Then

    Z_j >= 32^(-j) Z_0.                                      (3)

For i<j remove one exterior defective without changing
the residual index r=K-i-b-|A| of exterior word A. At
most t-b exterior defectives are sole witnesses of clauses.
At least K-i-t-r deletions are legal. This exceeds K/4
for large K since r<=1+.381b and t<=.53K+O(1).
The target has at most 6K inverse additions. All moves
preserve U(b,r). Double counting proves (3).

## 3. How far to simulate

Use the marked rules of Double returns and Paid misses
with the virtual mass, including the free pair rule.
Write g for the current virtual goods. Check these stops
before taking another step.

1. If g<=j+9, finish on any actual continuation.
2. If no marks remain, go to section 4.
3. At an exterior test of reduced width at least ten
   with virtual miss fraction at least one half, go to
   section 4 **before answering**. Release all marks into
   ordinary positive clauses.

Every other exterior test this wide hits. A marked-touch
miss has width at most two. Exterior misses can still have
widths three through nine, which is why stop 1 uses nine
rather than the earlier two. Thus g never falls below j,
and there is a real good for every pair projection, even
after a two-item miss from g>=j+10. Before a stop the
actual problem cannot be identified, since the different
j-subsets of the virtual goods already give distinct
actual inputs for j>=1. Forced queries can be retained
with their actual answers. If the current projected
tree skips a test hitting a fixed defective there is
nothing to simulate for that test.

The score comparisons until stopping are exactly the
local virtual inequalities. They use the weights to choose
a feasible restriction and record the score spent, not
to assume the tree identifies virtual words. For example
a projected positive pair fixes one defective in both
counts and leaves its partner as a slot. In the actual
tree use the first-touch naming rule of Paid misses.
Until first touch neither name was tested after projection.
Every proposed virtual child with positive weight has an
actual extension. The actual projected tree must identify
the actual residual family, including whichever j additions
are used later. In particular a projected leaf reached
without touch must keep both members defective by symmetry.
The usual last-miss exchange for the extra unit of length
is performed on actual words only. It need not preserve
the virtual word or the eventual choice of j labels.
The removed member of the untouched pair was in no inner
assigned query. Earlier fixed double witnesses are retained.
These are the same lifting conditions as in Paid misses.

At stop 1 the current b<=g, since each supported word needs
at least one good per mark. Also U(b,r)<=binom(b,r) is
bounded by the true completion count. The unearned potential
is at most

    1.834(j+9) + log2 binom(6K,j+9),                          (4)

using monotonicity of binomial coefficients up to the
middle. At most nine actual goods remain, so this
terminal part cannot cause a large miss.

## 4. Adding back the j defectives

Let F be the number of virtual ordinary words at entry,
including all triple completions. At stop 2 it equals
the virtual mass Z. At stop 3, [Wide cost](WIDE_COST.md)
sections 2-3 give

    log2 F >= 1.834 b + log2 Z - 5.

Indeed even the miss side has at least half the mass and
B(b,w)>-4 for w>=10. No answer has been fixed. We use
the full ordinary family at the parent.

Choose a uniform virtual word D and then a uniform j-subset
Y of its g goods. Feed the actual word D union Y to the
current identifying tree. Its law pi has

    max pi <= binom(6K,j) / F.                               (5)

A given actual input has at most binom(6K,j) decompositions,
each of probability 1/(F binom(g,j)). We have dropped a
helpful denominator.

**Condition on D only for the next estimate.** A query
touching D is a forced hit. All other queries are tests
on Y, and the tree identifies Y. Apply Layer replay to
the unrestricted j-of-g problem with

    B=(g-j)/(j+1) <= 6 times 10^8.

This bound follows by successive binomial ratios. Take
barrier 8B and error fraction 1/8 in Layer replay (4).
Except with probability at most 1/4, the uncovered goods
at the leaf are less than 8B (or zero) and simultaneously

    (1+1/B)^W < 8 (3d)(g+1) binom(3d,r)                     (6)

for all r selected misses. Use the original time indices,
including forced hits. Miss widths are unchanged because
a miss avoids D. This holds for every D, so it also holds
under pi. It does not require a lower bound on the number
of unprotected defectives at entry.

### Credit for biased answers

Now use the **unconditional** law pi. At a visited test
let p be the conditional probability of a hit given the
transcript under pi. Define

    A(p) = (sqrt(p)+sqrt(1-p))/sqrt(2),
    Q = sum over visited tests of -2 log2 A(p).

With probability at least 7/8 the suffix length L satisfies

    L >= log2 F - log2 binom(6K,j) + Q - 6.                  (7)

For answer probability v multiply a running product by
1/(sqrt(2v) A(p)). Its conditional expectation multiplier
is one, including forced tests. Stop at identification
in this finite tree. Markov bounds the product by eight
except with probability at most 1/8. The product of the
answer probabilities is the actual word probability by
identification. Taking logarithms and using (5) proves
(7). Hence (6), the leaf bound and (7) hold together on
some continuation. The score Q is recorded there before
lifting. It is not recomputed in the unrestricted tree.

For instance each test with p outside (.4,.6) pays more
than .014 bits. This includes narrow tests. The argument
cannot charge an exactly balanced test this way.

## 5. Budget and the lifted path

At a noncrossing cut [Star returns](STAR_RETURNS.md) and
Double returns with Wide timing provide a uniform linear
margin. More explicitly the comparison before bounded and
logarithmic errors has at least .0002 t after switching to
1.834 per mark. On the row boundary t/K>=.025-o(1), giving
at least .000005 K up to lower-order terms. On the upper
boundary G/K=4.12+o(1) use the same interpolation down to
t=0 as in Star returns. The empty endpoint margin

    5.12 H(1/5.12) - 2.389 - .3055 times 4.12

exceeds .000005, with H binary entropy. Thus the cut
potential 1.834 b + log2 Z_0 exceeds the residual height
budget by at least

    S - 1.778 X + .000005 K - o(K).

The losses (3), (4), (5)-(7) fit inside .000001 K for
large K. For example log2 binom(6K,j+9) is at most
(j+9) log2(6 e K/(j+9)), with e Euler's number. There is
only one terminal loss, and the depletion bound (4) and
ordinary bound (7) are alternatives. Consequently

    1.778 X + 2.78 J >= S + .14 N + Q                        (8)

at the marked cut, setting Q=0 at stop 1. The same
projection accounting retains the length credit if a final
miss changes to a hit. Only surviving designations count
in N. Earlier hit groups and their disjoint indices lift
as in Paid misses. Charge any new suffix misses to R.
This gives (1).

Finally (6) gives the width bound in (2) before lifting,
by binom(3d,r)<=(3 e d/r)^r. Earlier misses have width at
most nine. Skipped hits do not change widths. As in Layer
replay, terminal extensions can use only the uncovered
goods plus at most one restored last miss. Further changes
within such extensions reuse this same supply. The leaf
bound and (6) for r=1 therefore add at most O(log(d+2))
to total width and uncovered goods. This proves (2).

## 6. Remaining gap

The path no longer permits a few wide misses to account for
linear savings, regardless of entry time. But (8) can have
linear slack from J, and Q may be small when many splits
are close to balanced. There is no contradiction here to a
linear number of bounded-width misses.

Run python -B -m unittest test_reserved_replay. The checks
cover local inequalities, small extensions and adaptive
replay with repeated representations. They do not verify
the general induction, the inherited cut or the lift.
