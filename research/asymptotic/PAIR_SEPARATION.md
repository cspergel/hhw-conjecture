# Charging balanced pair tests through later separations

Unreviewed AI-assisted research draft. A balanced split earns
zero in the bias estimate of [Reserved replay](RESERVED_REPLAY.md).
Here a pair from a large interchangeable class earns a positive
charge even at exact balance. Follow-up tests can mix arbitrarily
many previously opened pairs. The asymptotic cutoff remains open.

## 1. A height bound for ordinary trees

Let an OR tree of height H identify all inputs of one fixed
weight satisfying given positive clauses. Stop at identification.
Use any law pi on these inputs, possibly with smaller support.
Its largest atom is pmax. Logs are base two.

Start with all labels unused. Count a test as an opening if,
after deleting previously missed labels, it consists of two
unused members of a class of at least five unused labels with

* identical membership in every initial clause and every
  earlier query, and
* invariance of the initial pi under permutations of the class.

Use a deterministic rule based on the public history, never
on the unknown input. One may skip eligible openings. Mark
both labels used forever on either answer. Write n for the
number counted from classes of size at least 64, and l for
the number counted from classes of size 5 through 63.
This definition includes testing two fresh
labels from a sufficiently large untouched free set under
the law in Reserved replay.

With pi-probability at least 13/16,

    H >= -log2 pmax + .00025 n + .00002 l - 18.                         (1)

This is a statement about tree height using the number of
openings on a sampled path. The sampled path itself need
not be this long. We use a first-moment bound for hidden
orientations, a second bound for answer strings and an
estimate on how many pairs have two defectives.

## 2. The orientation calculation

Each positive opening starts a pending pair. For each
subsequent test let k be the number of pending pairs with
exactly one member tested. Process these k pairs as follows.

* For k=1 or 2 remove them from pending on either answer.
* For k>=3 remove them on a miss. Keep them all on a hit.
* Pairs with zero or two tested members stay pending.

These are public decisions. A pending pair is still positive.
Neither member can be in earlier miss padding, since the pair opened positive and a
miss separating it would have removed it.
An opening has k=0.

Let B be the product of the following factors along the path.

| k | hit | miss |
|---|---:|---:|
| 0 | 1 | 1 |
| 1 | .98 | 1.02 |
| >=2 | .60 | 2.10 |

Let D1 count k=1 removals of pairs with two defectives.
Then

    E_pi [ B (.98)^(-D1) ] <= 1.                            (2)

To prove this, propagate an auxiliary nonnegative measure
down the tree. Start with pi. At a node retain inputs
consistent with the answer and multiply by the table factor
and any D1 correction. The only relaxation is for k>=3
on the hit child. Send **all** incoming words there with
factor .60, even words that would miss. Keep the ordinary
miss child too, with its factor 2.10. This is an upper
bound on the contributions of genuine paths.

At each node the incoming measure is invariant under
independent swaps in the pending pairs. At creation the
new swap preserves pi and all earlier query memberships.
It does not change earlier corrections since labels are
never reused for openings. Later steps that separate a
surviving pair must be relaxed hit steps, so they impose
no orientation condition. Tests using both or neither
preserve symmetry. Earlier misses remain enforced, including
on relaxed paths. Thus, conditional on the other coordinates
and the number of defectives in each pending pair, the
single-defective orientations are independent fair choices.

For k=1 with a double the hit is certain and the correction
cancels .98. With a single the hit probability is at least
one half. For k=2 the miss probability is at most 1/4, so
the outgoing multiplier averages at most
.60 + (2.10-.60)/4 = .975. For k>=3 it is at most
.60 + 2.10/8 < 1 even with the relaxation. For k=0
the ordinary split preserves mass. Missing children may
be dropped. This proves (2) by summing at leaves. In
particular we never pay for arbitrarily many separations
by treating a single hit as an answer about every pair.

## 3. A bound from answer strings

Let h count positive openings, a count tests with k>=2
and m count those with k=1. For a transcript put

    Z = B^(-1/4) 2^(.016 a - .0001 m + .0015(.49(n+l)-h)).

Under fair independent answers at each node its one-step
multiplier has mean at most one. Indeed for k>=2 use

    2^.016 (.60^(-1/4)+2.10^(-1/4))/2 < 1,

and for k=1 use

    2^(-.0001) (.98^(-1/4)+1.02^(-1/4))/2 < 1.

At openings the mean is
2^(.0015 times .49) (1+2^(-.0015))/2 < 1.
These rules are disjoint. Consequently the sum over leaves
of 2^(-L) Z is at most one, where L is the leaf depth.
Under pi, except with probability at most 1/16,

    L >= -log2 pmax + log2 Z - 4.

Indeed each leaf has probability at most pmax, and the
violating leaves have 2^(-L) Z > 16 pmax. By (2) and
Markov, except with probability at most another 1/16,

    -.25 log2 B >= -.25 D1 log2(.98) - 1 >= .006 D1 - 1.

## 4. Accounting for the doubles

Let D be the total number of double openings. At most
2a doubles can leave at k>=2, since a miss cannot remove
a double and a hit with k>=3 removes none. Let U count
doubles pending at the leaf. At least 2U-a of their
defectives lack a sole hit. Indeed none could have a sole
hit in an initial clause, before opening, or at opening,
by identical membership. Later sole hits for them require
a separation with k>=3, and each such test protects at most
one of them.

Thus H >= L + max(0,2U-a-1). This uses the final exchange
of [Last swap](LAST_SWAP.md) in the ordinary family. If
there is an unprotected defective and an uncovered good,
swapping them contradicts identification. Otherwise the
last miss covers the last good. Replace any unprotected
defective with one fixed newly covered good. The hit sibling
must distinguish all these alternatives. Any query can
isolate at most one missing defective, so r alternatives
require at least r-1 further tests. This argument also
works when some alternatives have zero pi-probability.

Using .003 times (2U-a-1) as a lower bound on H-L gives

    .006 D1 + .016 a + H-L >= .006 D - .003.

It remains to supply doubles. Privately expose both statuses
after each opening. This does not affect the public rule.
Even given all earlier private exposures, the current class
is exchangeable since all exposed labels are used. For
class size f>=64 condition further on the count and write
x for the defective fraction. For indicators I of a hit
and J of a double at this opening,

    E[I-4J] = 2x - 5(x^2-x(1-x)/(f-1))
            <= .2 + 5/(4 times 63) < .22.

For any class of size at least five, sample a uniform
five-subset and then a uniform pair in it. This has the
same count law by exchangeability. With 0 through 5
defectives in the subset the conditional means of I-4J
are 0, .4, .3, -.3, -1.4 and -3 respectively. Hence .4
is a valid upper bound.

Subtract .24 on large openings and .41 on the others
from I-4J to obtain Y. Then E[Y]<=-.01 and |Y|<=3.41.
Using exp(z)<=1+z+z^2 for |z|<=1 with z=.0005 ln(2) Y
gives E[2^(.0005 Y)]<=1 since .0005 ln(2) (3.41)^2 < .01.
Multiplying conditionally over the finite tree and applying
Markov gives

    h-4D <= .24 n + .41 l + 8000

except with probability at most 1/16. The large constant
only affects the additive error. Combining the three good
events and m<=n+l yields

    H >= -log2 pmax + [.0015(.49-.24)-.0001] n
                     + [.0015(.49-.41)-.0001] l
                     - 5 - .003 - .0015 times 8000.

The coefficients are .000275 and .00002. This proves (1).

Four cannot replace five for a general positive charge.
Take many independent four-item blocks, a positive clause
on each, and as many defectives as blocks. Under the
uniform law there is one defective per block. Testing
two members and then distinguishing the remaining two
possibilities takes exactly two tests per block, attaining
-log2 pmax. Every block supplies an opening if four suffice.

## 5. On the path with replay

Use the ordinary suffix at stop 2 or 3 of Reserved replay.
Apply (1) to the actual reduced tree, retaining its whole
feasible input family, with the mixture pi there. Invariance
on a class follows from the initial ordinary clauses since
the virtual word is uniform and the added subset is uniform.
Stop at identification for the actual family. Conditional
replay still works if the restricted subproblem knows the
answer earlier, since the tree still distinguishes all
choices of the added subset. The failure probabilities for
replay, the bias bound and (1) total at most
1/4 + 1/8 + 3/16 < 1. Hence the same suffix path can be
chosen for all three statements.

Write Q for the bias credit in Reserved replay. Since H
bounds its sampled length and -log2 pmax >= log2 F -
log2 binom(6K,j), the ordinary height pays for the larger
of Q and .00025 n + .00002 l, up to the constant 18. Use the height
here even if a different suffix achieves it. All earlier
choices and assigned double endpoints are fixed before
entry. Any suffix path of height H lifts with the same
length payments for earlier projections, by the first-touch
and terminal exchange argument of Reserved replay. No
assignment or free pair designation is made inside the
suffix. A final miss exchange can only remove a designation
if it changes that designated step. The ordinary suffix
at these stops has distinct possible actual inputs since
g>=j+10 and j>=1, so there is a later test after the last
designation. The sampled path supplies the separate width
and excess-hit conclusions on its own lift.

The constant losses are absorbed by the same linear margin.
At the marked cut we can therefore strengthen (8) there to

    1.778 X + 2.78 J >= S + .14 N + max(Q, .00025 n + .00002 l).

Use n=l=Q=0 at stop 1. No new score claim is made at the
early crossing stop. Each count refers to the simulated
suffix before lifting. It does not include arbitrary tests
with two previously constrained items of different histories.

This is still insufficient to settle the asymptotic question.
A strategy may reuse labels outside the counted classes,
test larger pools, or have enough credit from J. The argument
does not assert that all small misses come from openings.

Run python -B -m unittest test_pair_separation. These tests
check numerical inequalities and small adaptive examples.
They do not certify the general argument or the lift.
