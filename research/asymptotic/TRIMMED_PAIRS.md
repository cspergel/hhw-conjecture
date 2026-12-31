# Disjoint pairs with different histories

Unreviewed AI-assisted research draft. This gives a
conditional obstruction for the asymmetric openings excluded
from [Pair separation](PAIR_SEPARATION.md). It uses extra
hypotheses on the number of repeated protections and initial
constraints. It does not establish those hypotheses for HHW.

## 1. Statement

Consider ordinary OR trees indexed by a scale N, of height
H=O(N). Use the mixture of [Reserved replay](RESERVED_REPLAY.md).
A latent input consists of a uniform fixed-size set D satisfying
e positive clauses, then a uniform fixed-size subset Y of its
complement. The actual input is D union Y. The case Y empty
is allowed. Let pmax be the largest actual atom. The tree
identifies the actual input, with H+log2 pmax=o(N).

Count pair openings by any deterministic public rule. An
opening has reduced width two after earlier misses, and
its endpoints have never been used in another counted
opening, even one that missed. No exchangeability or
identical history condition is imposed. Write n for the
count, u for uncovered goods, and C for the number of
hits minus the number of distinct sole witnesses of hits
in this tree. Initial clauses do not count as hits.

For every fixed epsilon>0 and any s=o(N), the event

    n >= epsilon N,   C+e+u <= s

has probability tending to zero. The statement is about
the reduced tree. It does not compare C to excess hits
in a lifted path.

## 2. Trimming earlier constraints

Use the pending-pair rules of Pair separation for positive
openings, except that some positive openings are skipped.
All tracked openings have exactly one actual defective.
Specify skipped test indices by advice. For any fixed
advice the pending list is public. At a test separating k
pending pairs (meeting each exactly once), remove the
separated pairs if k=1,2 or the test misses. If k>=3
and the test hits keep them all and ignore that hit as
a constraint. Whole pairs do not count towards k.

To choose advice for a genuine latent input, keep the
initial positive clauses on D and the enforced hits on
the actual input. Each has one current descendant formed
by deleting labels. At a positive opening skip a double.
For a single, try deleting both endpoints from each older
descendant containing exactly one of them. If any such
clause would become false, skip the opening and make no
deletions. Otherwise perform all these deletions and
track the pair. Keep deletions even after retirement.
Add the new hit itself as a clause after this decision,
including for a skipped opening. Misses are always enforced.

Each failed single has a blocking descendant containing
its defective as the only remaining witness. Since this
label is permanently unavailable for new openings, the
descendant cannot block again. The original clause may
have had more witnesses. If initial, charge it to e.
If an earlier multi-defective hit, charge it to that hit.
If an earlier sole hit, charge the new opening as a
repeated protection. Double openings are charged directly
to multi-defective hits. A double opening could also block
a later single only if its two already used defective
endpoints had been deleted, which is impossible. Thus
the skip count is at most C+e.

## 3. Two measures for fixed advice

Fix the indices, without conditioning the input on the
correctness of that advice. At a nonskipped positive
opening retain only actual singles that pass the trimming
test, enforcing the new descendants. At a skipped positive
opening just enforce its hit. For k>=3 send all incoming
words to the hit child, dropping its hit requirement.
Send true misses also to the miss child. All other tests
use their actual answers. This includes the genuine path
with correct advice, possibly along with extra words.

The resulting measure is invariant under independently
swapping the latent statuses (D,Y,neither) of the members
of each pending pair. Indeed a new pair avoids all old
misses. After trimming, earlier enforced positive clauses
contain both members or neither. Membership in the trimmed
constraints implies membership in every earlier version,
since deletions were permanent. Earlier single restrictions
and separation weights involve only previously used labels.
For a fixed public history all deletions are specified by
the nonskipped positive openings. Thus no hidden condition
requiring that a skipped opening failed is imposed. This
last point is essential. Later ordinary separations remove
the affected pairs, and relaxed hits add no constraint.

Multiply weights by B, initially one. At k=2 use .60 on
a hit and 2.10 on a miss. At k>=3 use .60 on a relaxed
hit and 2.10 times 2^(.05 k) on a miss. Otherwise use one.
For k=2 the mean is at most .975. For k>=3 the outgoing
multiplier is at most .60+2.10 times 2^(-.95 k)<1.
This uses independent fair orientations of pending singles.
Consequently the expectation of B on genuine paths with
this advice correct (zero elsewhere) is at most one.

A second version also multiplies by 2^(z V - z^2) at each
k=1 step, for fixed 0<z<1. Here V is 1/2 minus the
indicator that the tested endpoint is defective. The
conditional mean factor is at most one by the fair sign
bound cosh(x)<=exp(x^2/2). This factor only involves a
retired pair, preserving the symmetry needed later.

## 4. Counting histories

There are 2^o(N) advice sets of size at most s, by the
binomial sum bound for H=O(N). In what follows o(N)
errors hold in probability on the indicated event. For
each fixed positive linear tolerance the tail bounds are
exponentially small before union over the advice sets.

Let B0 omit the 2^(.05 k) bonus and let a count k>=2
steps. Under fair answer strings the expectation of
B0^(-1/4) 2^(.016 a) is at most one by the local fair
bound of Pair separation. On actual strings the expectation
is at most 2^H pmax=2^o(N), by counting leaves. Hence

    .016 a <= .25 log2 B0 + o(N).

Meanwhile log2 B<=o(N) on genuine correctly advised paths
by the first measure. Thus a and the sum of k over k>=3
misses are o(N). Only o(N) pairs retire in batches and
log2 B>=-o(N), since each hit costs at worst a factor .60
at these a steps. The second measure now gives

    sum V <= z H + o(N)

for each fixed z. Taking z sufficiently small for any
desired tolerance shows that at least half the k=1 tests,
up to o(N), query the defective endpoint. Each such hit
counts towards C as a multi-hit or a repeated protection
after the pair opening. So there are only o(N) such tests.

The pending singles at the leaf number at most u, since
each has an uncovered good. Including skips, the number
of positive openings is therefore o(N). But fair answers
give n/2+o(N) positive openings. For example apply the
bounded fair-sign exponential bound at the predictable
opening times up to H, padding stopped paths by zero
increments. Transfer its exponential tail to actual leaves
by the factor 2^H pmax. This excludes n>=epsilon N as
claimed.

The obstruction left by this argument is explicit. A large
supply of initial clauses or a linear number of excess hits
can pay for the skipped openings. The height assumption
also cannot be dropped by this proof.

Run python -B -m unittest test_trimmed_pairs. The finite
tests check blocking, swaps and the two branch prices.
They do not verify the asymptotic argument.
