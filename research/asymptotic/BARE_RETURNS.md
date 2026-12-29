# Returns when the original partner has no other clause

Unreviewed AI-assisted research draft. Use [Two partners](TWO_PARTNERS.md)
and [Companion miss](COMPANION_MISS.md). Suppose the assigned
partner y of x appears in no other constraint before the total,
after removing fixed positions. In particular y is not fixed.

The following can be removed from the charges under this
condition. Assign the whole group in the new steps.

* A singleton on any of x,b,c.
* A test containing x with unlinked assigned padding.
* The remaining three-label test b,t,u with unlinked padding
  when its negative child starts by testing c alone.

For the second rule require x defective, ignoring the padding.
For the third, after a negative answer require x defective
and c good, and consume the singleton for a known miss.
Use the actual tree up through that query. As before,
account for this depth only once.

Reconsider y even though untested. Both values are legal in
each exterior fiber, even when t,u are reconsidered too. Use
the notation of Two partners and put

    D=B+z A,   G=V+z U,   H=M+z L.

A guaranteed hit via x needs 2 V M >= D, since either y
and arbitrary companions are allowed when x is defective.
For a singleton at b or c use (D,G-H,H) with unrestricted
hit prediction. For the last rule redraw t,u as well. If
00 is allowed both are arbitrary and the row is

    (D V, G V-H, 2 M).

The last term comes from the further depth and the choice
of either y. Otherwise use (D,G,0). The last two rows
share a prediction at least one half. No additional link
can be affected. Each of these operations replaces the
corresponding charge and earns at least zero.

Run python -B -m unittest test_bare_returns test_two_partners.
The earlier endpoint and curvature proof applies. On both
tails the x ratio is at least eight since V M >= V and
V M >= z V, with B,A <= V/8. The b singleton can simply
use equal predictions. For the last rule on the low tail
use equal predictions and the missed output 2M, with
D V <= (1+z)^3/8. On the high tail guarantee a hit via b
by requiring x and b defective, with c and y arbitrary.
Its doubled output is 2z M^2, while D <= 8 sqrt(z) M.
This settles the tails. Nothing here controls partners
that participate in arbitrary other clauses.
