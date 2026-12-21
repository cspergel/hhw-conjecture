# Omitting a positive answer from the comparison law

Unreviewed alternative to [PINNING](PINNING.md). Use the actual rolling process and assumptions of [BATCH](BATCH.md), including the near-balanced openings, $D(P\Vert Q)=o(T)$ and its labels. The following is an aggregate estimate. It does not claim that ignoring a hit is free.

**Claim.** At a nonopening real query touching at least 92 distinct active registrations on their remaining members, use the following rule before any private split. On a hit keep all registrations. On a miss retire all touched registrations, including their value losses in the estimate below. Count each registration once, even if several members are queried. Arbitrary mixtures of first and second returns, third members and exterior padding are allowed at this step. A deleted zero alone does not count as a contact.

Keep the other BATCH rules, without the PINNING extension. Use the unconditional-in-history versions of the reference estimates, e.g. for BATCH §5 require its hypothesis under every applicable updated reference below. The product tests on the actual law need no change. Retire unsupported contacts as exceptions. With $E$ the expected sum of the ordinary exception prices ($a$ or $B(L)$) **outside** the new rule, the initial height satisfies
$$
\mathrm{height}\ \ge H(P)+.0878786\,T-E-o(T).
$$
This retains more than $-\log_2(2(1-q^3))=.0877594\ldots$ before ordinary exceptions. It is a local coefficient, not a new bound on the conjectured ratio.

## 1. Conditional divergence with an omitted hit

Keep the real transcript and the actual law exactly as before. At every node compare the actual conditional distribution on the original assignments with a normalized reference distribution on the same space. Projections and queries are deterministic maps at the given history. For ordinary observations update both distributions by conditioning. At a query of the new type, condition both on a miss, but on a hit condition only the actual distribution. This reference need not be the posterior of one globally consistent tester. It dominates the actual support by induction.

Write $y$ for the actual miss probability, $r_0$ for the current reference miss probability, and $h$ for binary entropy. Subtract the expected next divergence from the current divergence. For an ordinary observation the difference is the divergence of its outcome laws. At the new query it is
$$y\log_2(1/r_0)-h(y). \tag{1}$$
Indeed the usual chain rule gives the binary divergence, and omitting the hit conditioning adds $\log_2(1/(1-r_0))$ to the hit child's divergence. Use the zero-mass convention on unreachable branches. The real query still contributes $1-h(y)$ to the ordinary entropy calculation when no extra inspection records are present.

The comparison reference has only lost clauses. A missed query still fixes all its examined bits zero. A privately settled ordinary positive query still has its witnessing positive clause. A retained registration is therefore untouched in this reference except for its original positive component, opening probes and any ordinary first-return miss. Freshness and mask exclusions are as in JOINT. In particular later openings touching a retained registration must still follow the exception rules. Dropping clauses does not reveal extra information to the tester or modify the actual minimax contractions.

## 2. Separate inspections by color

Use 81 separate copies of the preceding comparison, one per color. All copies follow the same real and BATCH-refined histories. For each ordinary group needing reference transfer, mark the at most eight registrations in BATCH §6, including auxiliary witnesses, and their relevant masks. At most 40 original positions matter. Give this group a color different from every prior inspection group whose recorded triple positions meet these positions. At most 80 colors are excluded since an original triple is examined at most twice. Fix the smallest available color. In that copy alone record the examined triples' original bits jointly with the group subanswer. Extra witnesses are never recorded. New wide queries receive no color and record no bits.

The colors depend only on history and identities, never on the extra records. Thus in its assigned copy each ordinary comparison has no earlier inspection conflict. In a given copy the extra records may change the actual probabilities. Conditional on the common history, averaging those actual probabilities over the extra records restores the original ones. For the reference, mix the conditional outcome distributions with the **same actual weights**. The ordinary comparisons hold for this mixture because the lower bounds transferred in JOINT, FIRST and BATCH are affine before entropy minimization. Use any necessary fixed tangent or convex combination there. This is why one cannot just average conditional entropy deficits.

At a wide query with $k$ contacts let $b_c$ count those already inspected in copy $c$. Only a surviving second return can have such a record, and then in just one copy. Thus $\sum_c b_c\le k$. Given the exterior, unrecorded active components factor under the updated reference. Each is a positive triple or positive pair with some originally probed bits possibly forced one. Any chosen remaining member misses with probability at most $q$. This follows directly by conditioning a Bernoulli product on a positive clause or forcing an independent coordinate. Even if other queried positions are recorded, ignoring them only increases the miss bound. Consequently $r_0\le q^{k-b_c}$.

Let $R$ be the sum of expected ordinary observation divergences plus expected terminal conditional divergence, averaged over the 81 copies. Telescope (1), using concavity of $h$ to remove the extra records. With $d=.305(80/81)$, since $-\log_2 q>.305$,
$$
R\le D+\mathbb E\sum_{\rm wide}[h(y)-dky]. \tag{2}
$$
Here and below $y$ is on the common history. The original opening-value and contraction estimates still use the original process without omissions or extra inspections. They are unaffected because the real queries, answers and replacements have not changed.

## 3. Explicit cost of transferring the ordinary payments

Let $R_o,R_t$ be the ordinary and terminal portions of $R$. There are at most $2T$ ordinary inspection groups in expectation. Each consumes at least one registration stage. In its designated copy the expected divergence of the observed group data bounds the divergence between the actual and mixed reference laws by joint convexity. Hence the sum of these latter divergences in expectation is at most $81R_o$.

For each such comparison replace $f=1-h$ temporarily by its tangent continuation outside $[1/(1+2^{16}),1-1/(1+2^{16})]$. This convex function lies below $f$, has Lipschitz constant 16 and differs by at most $\eta=\log_2(1+2^{-16})$. The linear terms in a group surplus have combined range at most $6(2.24)+6(.723)$. Indeed per first return the signed joint-zero term has range at most $2.24$, and per second return the joint-zero term has at most that range. The coefficient of the miss indicator has magnitude at most $6(.723)$ including the private cost adjustment. Thus the loss is at most $\eta+34\,\mathrm{TV}$ per group. The actual-law comparisons need no such estimate.

Set $A=2^{27}$. By Pinsker in bits, Cauchy-Schwarz and completing the square, the aggregate loss is at most
$$
2\eta T+34\sqrt{81(\ln 2)T R_o}
\ \le\ A R_o+\left(2\eta+\frac{81(\ln 2)34^2}{4A}\right)T
< A R_o+.000165 T. \tag{3}
$$

At a terminal history the residual assignment is determined under the actual law. In a fixed copy each unrecorded active component has maximum conditional atom at most $q$ given the exterior. Here it matters that the third member was never individually forced by a retained clause. If a probed member is forced, the third remains free. Otherwise check the positive pair and triple directly. The atom assertion would fail if all members were forced. Factorization and data processing as in TERMINAL §2 now give $R_t\ge d\,\mathbb E N_{\rm pending}$ after averaging colors. Hence $A R_t$ pays all pending prices.

## 4. Paying the wide queries

A real wide miss loses at most $.723k$ in registration values. A hit loses none. Subtract (3) and the terminal cost in the ordinary rolling estimate and substitute (2). Apart from $AD=o(T)$, each wide contribution is bounded below by
$$
1-(A+1)h(y)+(Ad-.723)ky
\ \ge\ 1-(A+1)\log_2(1+2^{-k(Ad-.723)/(A+1)}).
$$
The right side exceeds $.12$ at 92 and increases with $k$. Discarding it gives the claimed coefficient from $.0880436-.000165$. The factor $A$ is fixed but large, so this asymptotic step gives no small finite threshold.

[The checks](test_omit.py) cover the omission identity, color averaging, conditional atoms, tangent error and cutoff arithmetic. The expression at 91 is negative for these conservative constants. That does not demonstrate an obstruction at 91.

## 5. Limitations

The rule applies at entry to a real query. Never use the real unit twice by applying it to a residual after a private split. Any future live-mask checks and exception counts use the new statuses. In particular retaining groups today might increase tomorrow's exceptions. The unresolved pure first-return widths in this scheme are now among 6 through 91. Smaller mixed and third-member contacts, frequent qualifying openings and the finite endpoint remain separate problems.
