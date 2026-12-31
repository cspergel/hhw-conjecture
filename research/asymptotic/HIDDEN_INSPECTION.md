# Inspecting pairs without revealing their orientation

Unreviewed AI-assisted research draft. In the local model of
[Reserve inspection](RESERVE_INSPECTION.md), identification
allows a payment of order p instead of p squared if repeated
sole hits count. This is a different argument from the
worst-case choice in [Projected reserve](PROJECTED_RESERVE.md).

## Result

Fix a base defective set D. Add a uniform j-subset of the
remaining g labels, with 0<j<g. The tree must identify all
these inputs. Let p=j/g and q=1-p. Put E equal to the sum
of w-1 over misses of positive reduced width w. Let C be
the number of positive answers minus the number of distinct
defectives serving as sole witnesses of positive answers.
For z>0 let a>0 solve

    (q exp(a)+p)(q exp(a)+p exp(-z)) = 1.

The left side increases from a value below one to infinity.
For every 0<eta<1, except with probability at most eta,

    z C >= a E - ln((g+1)/eta).                             (1)

Implicit differentiation at zero gives a/z tending to
p/(2q). At p=1/3 this limit is 1/4. The bound does not
give a unit payment. It applies directly to the ordinary
mixture in Reserved replay by conditioning on D and then
averaging. The credits may overlap other positive counts.

## A private computation

Start with independent Bernoulli(p) bits outside D. Give
the public tree only true answers. Private records consist
of known statuses, independent unseen bits, and pending
pairs each containing a single uniformly oriented defective.
Here unseen means not yet inspected privately. A public
query may have included unseen items.

For each query stop immediately on a known defective or a
whole pending pair. Otherwise privately inspect partially
met pending pairs one at a time by revealing the tested
member. Record both statuses and retire that pair. Stop
this query on the first hit. Only if no hit has occurred
inspect the unseen queried positions, two at a time in
fixed order.

* Two goods become known. Continue.
* Two defectives become known. Stop with a hit.
* For a single defective record only the count. Create a
  pending pair and stop with a hit.

If a single unseen position remains, inspect it. Answer
by the information obtained. Stopping at the first hit
keeps all unexamined bits and orientations independent.
In particular no extra information comes from the public
answer, which is determined by the private record.
Impossible branches outside the required layer may stop.

Count in B the two-defective inspections and the hits
from revealing a pending orientation. Each uses a distinct
test. A pending hit either is multi or repeats its own
opening's sole protection, provided the opening was sole.
If that opening was multi, charge the opening itself
instead. Such openings are distinct and are not tests
already used by another inspection success. Thus B<=C.

Let U count pending pairs and let G count goods encountered
in two-position inspections, including one per newly
pending pair. A miss resolves any partial pending contacts
it reaches, and cannot meet a whole pending pair. All
its newly covered goods are in G except possibly the
last singleton inspection. An earlier singleton inspection
revealing a good necessarily occurred in a miss, so that
label cannot be newly covered. Hence E<=G.

## Exponential estimate

Write r=(1+exp(-z))/2. The process

    exp(a G - z B) r^U

starts at one and has conditional expected multiplier one.
For a pending contact the expected multiplier is r/r.
For a new pair it is

    q^2 exp(2a) + 2pq exp(a) r + p^2 exp(-z) = 1.

This is the factored equation in the statement. Singleton
inspections and deterministic operations have no cost.
There are finitely many inspections. On the j-layer no
pending pair survives identification, since swapping its
two labels preserves the total and every public answer.
A skipped contact always had another private witness, or
included the entire pair. Consequently the terminal product
on that layer is at least exp(a E-z C). Conditioning on the
binomial mode costs at most g+1. Markov proves (1).

Run python -B -m unittest test_hidden_inspection. The tests
use rational factors chosen to make the equation exact.
They do not certify the general probabilistic argument.
