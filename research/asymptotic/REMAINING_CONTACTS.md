# What a linear saving would still require

Unreviewed research synthesis with AI assistance. This is a
conditional reduction, not a resolution of the asymptotic question.
It uses the earlier lemmas in the branch. The new observations
here concern the order of the rules and the quantifiers.

## Target and inputs

For each fixed epsilon>0 the target is individual optimality for
large d and d<n<=(3-epsilon)d. Use the dense case for n<=2d.
Suppose instead there is a sequence of saving trees of heights
T<=n-2 with 2d<n<=(3-epsilon)d and n tending to infinity.

Use [Full ports](FULL_PORTS.md) to remove the terminal exposed-arm
term, then [Pending](PENDING.md) for the terminal comparison.
The finite certificate there handles any single ordinary pending
component together with any number of free bits. In particular
an arbitrarily delayed contact can be answered without inspecting
all intervening queries in advance. [Collisions](COLLISIONS.md)
pays every contact with four ordinary pending components by one
private hit. Both facts refer to the comparison inventory.
A slot assigned by an earlier move is no longer free.

## One policy

Fix any integer h>=1 before starting. Use [Pivot gate](PIVOT_GATE.md)
for exact tests of a single member of an ordinary A_0 with
nonempty assigned padding. Repeat at that member whenever eligible,
including with empty padding. Do not use the switched variant
in this estimate. At each comparison query use the following
priorities, with deterministic public tie breaks.

1. Use any applicable paid local or private rule from Pending
   or Collisions, including the six-free-item hit. Private
   hits can ignore gated members. Exact rules require equality.
2. Process an eligible gate opening or repeat as above.
3. Observe an assigned-only query or assign free positions
   one at a time as needed. Prioritize paid rules again after
   each assignment. In particular an all-free query can be
   converted to an assigned-only query without a discharge.
4. If needed, release a participating gate or prematurely
   assign one participating ordinary component. Reconsider
   the query. Record each such step separately. Do not
   discharge an untested component.

A test using a single A_0 member and assigned plus free padding
can be made eligible for step 2 by assigning the free padding.
A forced answer may be skipped. Use the cutoff of Collisions
and clear triangles as in Pending. An exact local turn never
requires an unearned negative branch on ignored padding.

Let D count ordinary premature discharges. For each gate released
after j<h hits let beta be its public probability that every
earlier padding pool on the gate hit. Set

    R_h = sum of beta over those early releases.

Equivalently E[R_h] is the expected number of early releases
where the hidden assignment really covers every earlier pivot
test by its other items. There is no need for the policy to
recognize such hidden events. This identity follows by conditioning
on the public history just before each release. A miss closes
a gate without release. Ignore gates still open at cutoff.

## A necessary frequency

With the constants C_h of Pivot gate, these trees must satisfy

    .177 E[D] + .0951 E[R_h]
        >= (3d-n)/2 - n C_h - O(sqrt(n)).                  (1)

Indeed every ordinary charge in Pending is at most .177.
Each opening is attached to a real test dropping minimum
height, so there are at most n openings. Releasing a gate
early costs at most .0951 beta over its initial reserve.
All other terms on the left of the Full ports comparison
are nonnegative, as are the optional Collision credits.
Dropping these terms proves (1). There is no summation of
two bounds obtained by incompatible policies.

Since n<=3d, choose any fixed h with C_h<=epsilon/12.
The bound C_h<=.0951(.213)^h guarantees such a choice.
Then necessarily

    E[D+R_h] >= epsilon n / (12 times .177) - O(sqrt(n)).

For example h=3 suffices at epsilon=.01, using C_3<.00077.
This forces at least .0047 n minus a term of order sqrt(n)
in the expected count there. The observation applies on
**every** such saving sequence and for each permitted deterministic
tie rule. It does not say that the same path works for different
rules. The constants hidden in the error need not be effective
for small instances.

At each discharge or early release at most three ordinary
pending components and at most five free positions are in the
proposed test. Otherwise a private hit had priority. A gate
is not an ordinary pending component. There can still be
arbitrarily many assigned positions and other gates. The
number of step-4 events is not necessarily the number of
distinct physical tests in a proposed tree.

## What would finish this route

It would suffice, for every fixed epsilon, to choose the indicated
h and a permissible policy for which E[D+R_h]=o(n) on hypothetical
saving sequences. A quantitatively small enough linear bound
would also suffice. Neither follows from the local inequalities.
[Shared budget](SHARED_BUDGET.md) gives a reason to distinguish
legal continuations from optimal ones when arguing that a
later test must occur.

[Switched gate](SWITCHED_GATE.md) is an alternative to releasing
immediately at a change of tested member. It can move the
difficulty to a residual pair whose members are subject to
old positive tests. Its charge is different and is not used
in (1). A concrete next problem is to pay when, following
hits on x with old padding and a miss on b, the next contact
uses c instead of x. A conditional pair may be unrestricted
on some old assignments and already have x forced on others.

The local test modules are test_full_ports, test_pending,
test_collisions, test_pivot_gate and test_switched_gate. Run
them with python -B -m unittest followed by the module names
in this directory. Their arithmetic and labeled checks do not
certify the analytic dependencies of (1).
