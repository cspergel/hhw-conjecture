# Assigning a triple at a pivot switch

Unreviewed AI-assisted research draft. Use the inventory and cutoff of
[Changing the pivot](SWITCHED_GATE.md). The following paid exits may
replace the next test rule there or in [Pivot gate](PIVOT_GATE.md).
They finish the triple immediately. No residual pair needs to be
released later. The bounds concern the comparison law only.

After hits at just x of a positive triple x,b,c, **every informative
test confined to the triple can be processed without a charge**.
Use the repeat rule at x, the one-position exit at b or c, the
two-position exit at xb or xc, and projection at bc. Only the repeat
rule may keep the triple open. We also obtain partial coverage of
tests with assigned padding. Nothing here forces a confined test.

## Common calculation

Let Y be the hidden assigned data given the public past. Let D be the
members forced by earlier hits whose padding misses on Y. Put k=|D|.
For k=0 use mean M=1/2+4p and price H=1. Otherwise use M=k+(3-k)p
and H=ka, where p=(3-sqrt(5))/4, q=1-p, a=-log2 p, B=-log2 q.
The debt is W=aM+B(3-M)-H. Take an exact test of one or two triple
members and any assigned pool V, possibly empty. Use a **single**
public prediction r for the probability of a miss, even though
the draw of triple bits can depend on Y.

Append the triple assignment to Y and observe the actual answer A.
For the projected case below append its reduced encoding instead.
Write Z for the appended data, including any fixed bits as constants
given the answer. The answer is determined by Y,Z (or include A
in Z). Let j be the extra depth on this answer. The expected gain is

    1 + E[j] + Ent(Y,Z | A) - Ent(Y) - E[W]
      = 1 + E[j] + Ent(Z | Y) - Ent(A) - E[W].

Lower bound -Ent(A) by E[log2 r_A], with r_miss=r, r_hit=1-r.
For each Y separately use a distribution of mean original weight M.
Give each allowed encoded word of original weight w coefficient

    2^(1+j+H) p^w q^(3-w) r_A.

Let C_w be the sum at weight w. Choose weight probabilities v_w,
then draw proportionally to the coefficients within weight.
By expanding the entropy, the conditional contribution to the
lower bound is exactly

    sum_w v_w log2(C_w/v_w).

For the explicit three-weight laws below use v_3=z,
v_2=M-1-2z, v_1=2-M+z. At k=1 the factor 2^H cancels one p.
Other laws will be specified directly.

Only the answer is revealed. All former clauses on these bits become
assigned constraints, with fixed goods removed. The conditional mean
identity preserves the stopped weight estimate even when other gates
share padding. Their old hidden bits have not changed. The local
weight and endpoint changes are bounded by three. Use the same cutoff
as for Switched gate. Under the reserve convention of Pivot gate drop
the remaining reserve on a paid exit. Do not also claim the ordinary
gate slack on this step.

## One tested member

Separate Y into three events.

* A. D is empty and V misses. Use the three-weight law.
* B. D is nonempty, the tested bit is outside D and V misses.
  Set D to ones and draw the others independently with probability p.
  This gives 1+q log2 r+p log2(1-r).
* C. The answer is certain to hit given Y. Draw as in the triple
  release of Switched gate. This gives at least
  1+log2(1-r)-.0951, with the .0951 unnecessary for nonempty D.

Each row gives lower bounds for the same public prediction across
all three events. Weight them by the public probabilities of A,B,C.
A nonnegative sum pays.

| r | z on A | A | B | C |
|---|---|---|---|---|
| .88 | .0135 | .0181 | .2665 | -2.1540 |
| .90 | .0121 | .0200 | .2425 | -2.4171 |
| .30 | .0206 | -.2011 | -.5036 | .3903 |

Thus Pr(C)<=.0083 or Pr(C)>=.564 suffices. A singleton never
previously touched in the gate earns at least .0200 because C is
empty. These rules also work after hits on several different members.

## Two tested members

Use r=1/4. For empty D and missing V take z=.0179, giving at
least .2159. A certain hit earns at least .4898 by the same
release as in C. The only remaining case has D equal to the
complementary singleton and V missing. Use independent p-bits
on the tested positions, giving

    1 + q^2 log2 r + (1-q^2) log2(1-r) >= -.453.

Consequently a probability at most .32 for this last case suffices.
In particular testing x and one other member after hits only at x
pays for every V.

## Both untouched members without padding

Suppose only x had prior gate tests. Test b,c with V empty.
On a miss only x is defective. On a hit the original triple
clause is redundant and no other clause meets b,c. Apply the
isolated pair reduction of Pending, with its increasing outside
constraints and exact count. Reserve a defective and encode the
other bit as a spare. Thus j=1 on a hit and j=0 on a miss.
The projected hit words contain **one** copy of a singly occupied
pair and one copy of a doubly occupied pair for each allowed x.
The original weight includes the reservation. No orientation
entropy is counted. The miss fixes x and the hit retains all
old clauses at x.

For r=1/2 the sums C_1,C_2,C_3 are

    D empty     (6 p q^2, 8 p^2 q, 4 p^3)
    D={x}       (q^2, 2 p q, 2 p^2).

With z=.0233 and .0550 respectively these pay at least .0183
and .0454. In particular the same public projection works
without learning which prior padding pools actually covered x.
With extra padding a hit need not isolate the pair.

## Check and open cases

Run python -B -m unittest test_switch_exit test_switched_gate test_pivot_gate.
The first suite enumerates the words and uses rational intervals
and lower logarithms for the stated numerical bounds. It relies
on the preceding release estimate and does not prove the global
comparison. The intermediate probabilities for mixed queries
and contacts with other pending groups still matter. In the
policy of Remaining contacts, try these exits before charging
an early release, using the same proof with the resulting history.
