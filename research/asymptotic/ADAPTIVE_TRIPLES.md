# Adaptive probes before a joint test

Unreviewed AI-assisted research draft. This extends the last
calculation of [Public mean](PUBLIC_MEAN.md). The three earlier
padding pools need not agree. The probes may be interleaved with
arbitrarily informative observations.

## Statement

Use the [Hidden triples](HIDDEN_TRIPLES.md) comparison with no
redraws affecting the waiting triples. We can start a sequence
at a public time. On each of its first three moves test a member
of a fresh intact triple with any assigned padding. Stop the
sequence on its first miss. After three hits test a second
member of each of these triples together with arbitrary assigned
padding. There must be no other unassigned members in this last
test. Assign all three groups there.

The choice of triples, members, padding and times can depend
on the public past. Different sequences can be in progress at
once. Give each of these four moves to just one sequence.
Between its moves other tests and comparison steps are allowed
provided the waiting triples and their actual private records
stay unchanged. For example, reports and observations that
change the posterior law of old padding are allowed. Silent
changes that redraw a trigger and thereby change an active
flag are excluded. A test already certified by a private hit
elsewhere can ignore a waiting triple as an extra.

Remove the ordinary gains and charges for the moves belonging
to these sequences. A replacement lower bound for their joint
contribution is

    .00032 E[number started] - .137 E[number abandoned].

Abandonment includes any sequence left open at stop. It can
be announced before a move that would violate its conditions.
Keep all already established clauses and records on abandonment,
as well as on ending by a miss. No future gains are counted
for that sequence. In particular one can tolerate o(n)
abandonments. There is no claim that all adaptive histories
allow such a schedule.

## Calculation

Use base-two logs. For the first three moves use public hit
predictions .495, .487, .472 in order. As in Hidden triples
the actual expected gain at an ordinary move is one minus
the answer entropy given the public past. It is at least the
expectation of one plus the log prediction. This inequality
is applied before conditioning on a private flag. We next
bound the expectation of the surrogate, which may be negative
on some lists.

Let V(j,i) be the following value after j hits of which i have
left their triple active. For j=3 use the score in Group width
section 4 with hit prediction .78 and profile

    (active triples, active pairs, free selections, spares)
        = (i,0,3-i,3-i).

Every inactive case has its first member forced and its two
remaining bits free, so the stated spares are available.
Choose the laws of that calculation with conditional mean
matching. The score includes the log prediction for the
selected OR, which lower bounds that for the actual OR
including padding. Again the information inequality applies
after averaging over private lists.

For j=2,1,0 let r be the prediction on the next probe,
a=1+log r, b=1+log(1-r), alpha=2p. Set

    V(j,i) = min{a+V(j+1,i+1),
                 alpha (a+V(j+1,i)) + (1-alpha)b}.

If the assigned padding hits the first entry applies. Otherwise
the exposed member is positive with probability alpha, and
a miss ends the sequence with zero remaining value. This
minimum works even if the new padding OR is chosen adversarially
given the private past. The public prediction is fixed by j.

| j | V(j,i), rounded in order from i=0 |
|---|---|
| 0 | .000334 |
| 1 | -.007854, .014879 |
| 2 | -.042473, .040897, .052885 |
| 3 | -.155248, .063018, .134856, .136026 |

The expected surrogate plus change in waiting value is
nonnegative at each operation after start. Waiting does not
change the actual value, even if the public distribution is
updated. Starting adds V(0,0) and discarding a waiting value
costs at most .137. Telescope over the whole comparison,
with zero value after a miss or the joint assignment. This
proves the bound without conditioning on eventual completion.

Run python -B -m unittest test_adaptive_triples test_group_width.
The first test checks both the recursion and the eight fixed
padding patterns using the rational arithmetic of Group width.
The second test supplies the underlying word-count checks.
The finite calculation is local. It does not verify the
prefix or imply a bound on abandonment in a general tree.
