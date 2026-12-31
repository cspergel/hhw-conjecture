# Two positive triples with two base defectives

Unreviewed AI-assisted research draft. Use the notation of
[Weighted minimum](WEIGHTED_MIN.md). Here n=2+g is the **base**
population. A list B of q disjoint positive pools has 2+q defectives
among n+q labels. A pool can contain multiple defectives. Denote
the height by H(B), and write F=M(2,n). Requiring a positive pair
in each pool and contracting proves H(B)>=F+q. Equality is tightness.

## Classification

For n>=4, two triples are tight exactly at

    n = 4, 5, 6, 8, 11, 16.

At each of these sizes a single four-pool is tight too. The
converse fails. Here are exact heights from the finite checks.

| n | g | F | H(4) | H(3,3) |
|---|---|---|---|---|
| 9 | 7 | 6 | 7 | 9 |
| 12 | 10 | 7 | 8 | 10 |

This distinguishes the two shapes in [Crossing pairs](CROSS_MIN.md).
It does not rule out a substitution under that draft's additional
hypotheses or prove the forward implication for arbitrary base weight.

## Ordinary upper bounds

The following C_h are achievable populations at height h, starting
at h=0. We do not require maximality.

    2,2,3,4,5,7,10,15,22,31,44,62,87
    C_(11+2i)=62*2^i, C_(12+2i)=87*2^i   (i>=0).

For h through 10 use direct labelled searches. At 11 and 12 the
separate replay in bin_replay.py checks every singleton and pair
of occupied bins (1953 and 3828 inputs respectively). Thus we may
replace each bin by 2^i items, testing whole bins in the first
phase. Two occupied bins need i binary tests each. With one occupied
bin, locate the first and last defective separately by prefix and
suffix tests, each in i tests. Padding with known goods covers
smaller populations.

## Exclusions

Write h for the first index with n<=C_h. Tightness requires

    Z(n)=9 binom(n-4,2)+18(n-4)+15 <= 2^(h+2).

Indeed there are n-4 outsiders, with two, one or zero defective
outsiders giving the three terms. For n>=88 the right side divided
by (n-1)^2 is at most max(32768/87^2,65536/124^2)=32768/87^2
by the preceding capacity at each parity. Meanwhile
Z(n)/(n-1)^2 = 4.5 - 13.5/(n-1) + 15/(n-1)^2 increases there
and Z(88)=32901. Thus none qualify.

For 7<=n<=87 counting leaves 7,8,9,11,12,13,16,17,23,32,45.
The following prefix lengths already refute height h+2.

| n | 7 | 9 | 12 | 13 | 17 | 23 | 32 | 45 |
|---|---|---|---|---|---|---|---|---|
| levels | 7 | 8 | 9 | 2 | 3 | 4 | 5 | 1 |

For all six claimed tight cases and both converse examples we
check F>=h by ruling out h-1, and search both lists at h+q.
For the two failed searches we also verify feasibility one test
higher. Run python -B -m unittest test_two_triples without -O.

The direct procedure from [Two base defectives](TWO_BASE.md)
enumerates legal words and tests up to permutations within each
pool and outside it, refining these classes by the whole test history.
Equal answer masks need only one representative because the children
have the same word sets. Each retained class remains exchangeable.
A prefix stops successfully whenever the remaining count fits its
budget at the cutoff. Failure therefore excludes a full tree. At
full depth success isolates every word. For tight examples and the
two converse examples a second search uses incidence signatures.
The larger bin searches use signatures to choose queries, then
reconstruct each actual pool and split explicit labelled inputs.
At an individual-testing shortcut they check that live labels
distinguish all remaining words within budget.
