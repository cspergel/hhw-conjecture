# Counting only positive answers that expose a hidden block

**Unreviewed conditional research draft.** In the OR setting below
one can replace the entropy budget of [REUSE_SHADOW](REUSE_SHADOW.md)
by a count of particular positive answers. The claim concerns the
exact law. It does not require the hidden blocks to stay independent
under that law.

## Result

Keep the source, return, flip and input assumptions of REUSE_SHADOW,
including $\delta=D_2(P\Vert Q)=o(H)$ for the full record. This
time require that the *only* accesses to unrevealed blocks before
retirement be OR observations on specified coordinates. Private
OR disclosures also count. In the proof record, first check the
exposed part of each OR. On a known hit, do nothing further.
Otherwise visit the touched hidden blocks in any predictable order
until the first local hit or exhaustion. Reveal that entire winning
block to the proof record. On a local miss remember just the zeros.
Only the requested answer goes to the public policy. A block once
revealed stays exposed.

Let D count winners where the local subquery includes the original
recipient coordinate. Let $B_A,B_P$ count the other winners by
opening type. All counts below are expectations under P. Then

$$
.07253N_{AA}+.14157N_{AP}+.02810N_{PA}+.12319N_{PP}
\le D+.41907B_A+.55258B_P+o(H).
$$

There is at most one winner per positive OR and none on any miss.
Each block wins at most once. An OR already satisfied by an exposed
item earns nothing even when it touches many hidden blocks. For
instance, if the total number of winners is sublinear, so are all
four return counts. The price units here are wins, not bits.

## A bounded score

An opening with source one has an automatic hit. Hide its fresh
block. Write $I$ for the tested coordinate, $p=P_Q(I=1)$ at birth,
$m=1-p$. Until retirement give this block score

$$ F(s)=(s-p)_+/m, $$

where s is the **Q** probability of $I=1$ given its accumulated
local zeros. On full exposure set $s=I$, so the score becomes I.
The initial score is zero. Do not create scores for source zeros.

Under Q, conditional on the proof record, the still hidden blocks
are independent with their original laws restricted to their
respective zeros. Induct on the sequential local observations.
New input kernels are unchanged by the hidden values. A local
miss restricts just one factor, a local hit reveals and removes
one factor, and the public answer is determined by the record.
At retirement also reveal and remove the factor, but assess the
score **before** that reveal. The record may retain all past
labels. Independence here would generally fail if only the
public pooled result had been recorded.

For a local probe let a be its conditional Q hit probability,
t the mean of I on a hit and v its mean on a miss. Terms on
null branches are omitted. The Q expected score increment is

$$ a t +(1-a) F(v)-F(a t+(1-a)v). $$

It is nonnegative by convexity and $F(t)\le t$. If $v\le p$ it
is at most $at$. Otherwise use $F(s)\ge(s-p)/m$ to bound it by
$ap(1-t)/m$. Both are at most a since $p<1/2$. Testing I first
attains equality. For probes omitting I, exact enumeration of
the four-bit law bounds the increment by $.41907a$ on a wing
block and $.55258a$ on a pendant block. For reproducibility, take
each zero mask Z and probe S, sum weights $z^{|x|}$ on legal
assignments avoiding Z, and partition by whether x meets S.
The [rational test](test_reuse_positive.py) checks every mask
pair, including overlaps. The maxima divided by a for $a>0$
lie within .00001 below the two upper bounds.

## Transfer without a pool-width restriction

Skip known zeros and empty local probes. Every local miss then
adds at least one new zero. A first hit ends probing, so each
block has at most four local steps including its possible win.
There is at most one retirement per opening. Thus even if the
original pools are arbitrarily wide, the number of steps where
score comparisons are needed is at most $5T=O(H)$.

At each local step subtract the corresponding winner price times
the local hit indicator from the score increment. The resulting
bounded variable has nonpositive Q conditional mean. At a selected
retirement use $(I-p)/m-F(s)$ instead, which also has nonpositive
Q mean. This includes exposed blocks, for which the inequality
holds pointwise. Selection is predictable before the reveal.
Other retirements simply discard a nonnegative score.

The enriched record is a common projection of the full experiment,
with divergence at most $\delta$. Apply the chain rule, Pinsker and
Cauchy-Schwarz to these bounded increments as in
[REUSE_EXACT](REUSE_EXACT.md). Replacing Q means by P means costs
$O(\sqrt{T\delta})=o(H)$ in total. The bound applies to adaptive
numbers of probes by padding with null steps. Telescoping from
zero and dropping unused scores bounds the expected selected sum
of $(I-p)/m$ on source-one returns by the displayed winner budget
plus $o(H)$.

For the first L returns per source, use the separate public and
label records of REUSE_EXACT, never the proof record for the flip.
For each type pair write N for selected returns, U for source
zeros and V for source and original coordinate both one, all in
expectation. Then $U\ge rN-o(H)$ and $V\ge zU-o(H)$ for fixed L,
with $r=\ell_j/m_j$. Hence the contribution is

$$
\frac{V-p(N-U)}m\ge\frac{(p+z)r-p}m N-o(H).
$$

Round down and remove the cutoff by REUSE_EXACT section 3.
This proves the claim.

## Consequence for assignments

Under the additional low-fallback assignment hypotheses of
[REUSE_WITNESS](REUSE_WITNESS.md), suppose every extra assignment
is a counted return. Write E for expected remaining exceptions,
J for expected ordinary weight and Q here for expected discharges.
With $W=D+.41907B_A+.55258B_P$, the minimum price gives

$$
1.097(E+W/.02810)\ge .007J+.876Q-o(H).
$$

In the regime there forcing more than $.000370H$ exceptions plus
extra assignments, $E=o(H)$ would therefore require
$W>.00001039H$ for sufficiently large H. This counts first
positive local probes, even when there are many earlier pooled
observations or many hidden recipients in the same test.

## Limits

The bound permits many intervening misses, which can themselves
raise a posterior. Their gains are paid in conditional expectation
using the possible winning branch. It is not a pathwise claim.
Other disclosures that depend on hidden values invalidate the
factorization unless handled separately. A linear supply of wins
remains possible under these assumptions. No upper bound here
converts those wins to an unconditional depth surplus or controls
high fallback.
