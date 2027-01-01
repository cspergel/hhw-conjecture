# A record obstruction with interleaved tests

Unreviewed AI-assisted research draft. This extends the batch
argument at the end of [Pooled ledger](POOLED_LEDGER.md).
It gives a necessary condition on actual adaptive transcripts,
including strategies that resolve earlier hits while opening
new pools. The asymptotic conjecture remains open.

## 1. A deadline for the next opening

Write s_d=3d-1-M(d,3d). Suppose d>=2 is a strict record,
meaning s_d>s_k for every 1<=k<d. Take a pruned optimal
tree. On one path we will open d positive pools, keeping
some unresolved. The first has width at least two, and
at a record with s_d>=2 **all d openings have width at
least three**. Width deletes earlier missed goods only.

Each opening avoids every active pool and every previously
fixed defective. An item released from an earlier pool is
allowed to recur. Between openings there can be arbitrary
queries. The rule below labels each test either an opening,
a fixation of one active pool, or an extra test. At any
prefix after the first opening through the d-th, write

* j for openings so far,
* t for active pools,
* B for extra tests,
* z for goods already covered by misses.

For j<d put k=d-j. Then

    z <= 2B,      B <= j - (s_d - s_k) <= j-1.               (1)

In particular at most

    t + j - (s_d - s_k) - B                                 (2)

further tests can occur before the next opening. At most t
can be fixations, with no assumption on when they occur.
Every test of width at most two after the first is either
a fixation or an extra test. Even wide tests can count
against the deadline when they reuse active positions.

For records of s_d-lambda*d with lambda>0, (1) gives
B<(1-lambda)j. A failure of the fixed-ratio conjecture
would supply such records with unbounded s_d by
[Records](RECORDS.md), section 2.

## 2. Actual responses

A singleton first query is impossible at a strict record.
Take its miss. If the next query has width at least two,
take its hit requiring a selected pair positive. Projection
costs one more test, leaving d-1 defectives and 2d-1 goods.
If the second query is a singleton, take its miss and fix
a queried defective on the next hit. Either way the cost
is at least 3+M(d-1,3(d-1)), contradicting the record.
Pruning and d>=2 justify the tests. If s_d>=2, the mark
criterion of [Saving grid](SAVING_GRID.md) excludes even
a pair opening, since the positive diagonal saving increment
is a mark.

Take the first query positive and retain its whole pool.
Active pools are disjoint, have size at least two and must
each contain a defective. Maintain only these requirements
besides the fixed bits and the exact count. At each later
test remove previously missed goods and use the first
applicable rule.

1. If the test now vanishes or contains a fixed defective,
   take the implied answer. Count an extra test.
2. If it meets some active pool in at least two positions,
   hit and replace that pool by its intersection with the
   test. Count an extra test, even for an unchanged pool.
3. If width is at most two and no contacted pool has size
   two, miss and delete these labels everywhere. Count an
   extra test. Optionally extend the width limit here to
   2+2B-z using the counts before the test.
4. If an active pool is contacted, fix its queried member
   defective on the hit and retire the pool. Release all its
   other labels as unrestricted. Count a fixation.
5. Otherwise hit and retain the whole reduced query as a
   new active pool. Count an opening.

Any tie among eligible pools is allowed. Whenever a miss
is taken each pool loses at most one member and stays of
size at least two. The optional wider miss preserves z<=2B.
Each fixation is witnessed by the opening and the new hit.
All previous answers persist on the retained family. The
tree sees only answers. No query is removed or inserted
in the construction.

## 3. Proof of the deadline

The elapsed length is L=2j-t+B. There are j-t fixed
defectives and 2d-z goods left outside earlier misses.
For a comparison at this node only, restrict each active
pool to hit a chosen pair. Project those t disjoint pairs.
The isolated-pair argument in [Record prefix](RECORD_PREFIX.md)
applies since after fixing one member of each pair there
remain k=d-j defectives and 2d-z goods. Consequently if
j<d and B<=j,

    3d-1-s_d >= L+t+M(k,k+2d-z)
              >= 2j+B+3k-1-s_k.                            (3)

The second line uses z<=2j and monotonicity in goods.
This proves (1) including exclusion of equality B=j.

There is no assumption that B<=j forever. It holds at the
first opening, and every step before its first possible
violation starts with B<=j-1. The new state has B<=j
even before applying (3). All restrictions are feasible.
Choose one witness per active pool and fill the remaining
k positions arbitrarily among unused labels. While j<d,
at least 2(d-j) goods and k>=1 extra defectives give
multiple completions, so identification is impossible.
At the d-th opening one witness per pool suffices. Since
the tree is finite this proves arrival at j=d as well as
the deadline. The argument works for every tie choice.

The d openings have distinct defective witnesses on any
final completion. For a retired pool use its fixed member,
and for a surviving pool choose its final witness. Every
later opening avoids that witness, whether the earlier
pool was still active or already retired. Thus the opening
incidence matrix on these columns is triangular with unit
diagonal. No all-hit transcript or independence of past
choices is assumed.

## 4. An interior bound and a terminal bound

Write a=j-B. There is a prefix with k<=a<=k+1. Indeed
a-k starts at 2-d, increases by two at each new opening,
stays unchanged on fixation and decreases by one on an
extra test. At j=d it is positive. For large records
take the first nonnegative value.

Let e=2B-z. At this prefix the projected unrestricted
problem in (3) has k defectives and 2k+2a+e goods.
Hence

    3k+a-1-s_d >= log2 binom(3k+2a+e,k).

When k=0 the left side would be negative for s_d>=1,
so this crossing is earlier. Comparing the binomial to
binom(5k,k) yields

    s_d + .26 min(e,k)
       <= (4-log2(3125/256)) k + log2(5k+1).                 (4)

For the base term take the mode of Binomial(5k,1/5).
Each of the next k multiplicative ratios is at least
6/5, whose log exceeds .26. Since the coefficient of k
is strictly below 25/64, for sufficiently large s_d this
forces a>=k>2.56 s_d. This is a required excess of
openings over extra tests, not a bound on simultaneous
active pools.

At j=d all remaining defectives must supply one per
active pool. If their sizes are r_i, the exact count of
completions is product r_i, so

    B + ceil(sum_i log2(r_i/2)) <= d-1-s_d.                  (5)

Thus retaining larger pools instead of immediately
projecting them can increase the terminal obstruction.

## 5. Scope and checks

For example, after a single opening no extra test is
possible until the next opening. A single intervening
fixation is allowed. This excludes an initial wide guard
followed by an extended pair schedule even with adaptive
resolutions. The obstruction does not exclude strategies
that keep introducing enough new wide pools. Nor does
it assert that a path chosen by a different probability
law meets (1).

Run python -B -m unittest test_interleaved_record. The
local checks enumerate compatible restricted families and
test the constants in (4). The certificate test reads
hhw_927.bin.gz from the repository root or HHW_927.
It verifies the decompressed digest and replays section 2
with the ordinary width limit. For the published tree the
d-th opening is reached after 18 queries, with j=9, B=3,
six fixed defectives, six covered goods and three live
triples. The first pool was a pair, as permitted at saving
one. The replay checks one tree and is independent of the
conditional asymptotic claim. It is not a proof that the
asymptotic cutoff holds.
