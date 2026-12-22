# What survives a wing link?

**Unreviewed research draft.** Assume [COUNTER_FLOOR](COUNTER_FLOOR.md) with the network rules of [BRIDGE](BRIDGE.md), [SETTLEMENT](SETTLEMENT.md) and [QUEUE](QUEUE.md). On the terminal I=1 branch before raw absorption a counterexample requires $R>1.25590H$ for sufficiently large H. The earlier L bound persists. This is conditional on the underlying comparison and on network vertices staying under the network rules.

## Charge only the first loss

Mark each row six or seven of the wing table in COUNTER_FLOOR. For a link to a free position (six), mark the converted vertex and its two dangling links. For a link between two M blocks (seven), mark both converted vertices, their joining link and their two dangling links. Every marked vertex has two specified links. Further links on unused positions are allowed.

The mark ends at the first removal of any specified vertex or link. Until then neither a singleton degree-one cancellation K nor a rule for isolated triples can remove a specified vertex. A double-outside cleanup cannot delete a specified link with its marked vertex still present. Within the no-switch rules the first removal must therefore be q, J or Y. This includes fixing a port on an additional link if it removes a marked vertex. A newly dangling end on an additional link does not itself break a mark.

At any time distinct unbroken marks use disjoint vertices and specified links. This follows at birth because the selected M blocks are outside the network. A q or J deletes one vertex and at most one incident link before cleanup. A specified internal link has both vertices in the same mark, and a specified dangling link has only its own marked vertex. Consequently one such move ends at most one mark. A Y deletes one dangling link. These facts also explain why charging each vertex separately at first removal would be unsafe. Removing one end of a two-M link can break the degree-two guarantee at both ends.

If $n_i$ counts births and $s_i$ counts intact marks at the terminal time, then
$$n_6+n_7-s_6-s_7\le q+J+Y,\qquad v\ge s_6+2s_7,\qquad u\ge 2(s_6+s_7).$$
These statements allow recycling after a mark ends. No history of repeated examinations is charged merely for touching the same bit.

## Refine the terminal mean only

A linked vertex of degree i with a dangling links has at most i-a distinct genuine neighbors. In the notation of BRIDGE section 4, at odds 1/4 set $y_i=(4/9)^i(4/5)^{3-i}$ and $s=.715$. Its conditional failure probability satisfies $p\le y_i/s^{i-a}$. To see this, remove the neighboring success events from the conditioning. The remaining events are independent of failure of this vertex under the product of link laws. Reinsert the neighbors in the denominator one at a time. Each has at least one absent neighbor (the vertex being bounded). Induction on the number of conditioning events gives conditional success at least s for any such neighbor of degree j, since $y_j/s^{j-1}<1-s$ for j from one to three. Multiple links to the same vertex only reduce the number of reinsertions.

Substitution in the BRIDGE mean formula bounds the vertex contribution above $\mu$ by .466 with at least one dangling link and .443 with at least two. These improve .502 by .036 and .059. Apply these savings only to the terminal $7.5X$ bound on free population. An intact terminal mark need not have existed at the time of the earlier pure misses, so leave $3X$ untouched.

## Prices

Use $\lambda,\beta,A_0$ of COUNTER_FLOOR. The endpoint estimate retained slack $U=(8.0035/2-3.3415)\lambda$ per surviving outside end. The remaining coefficient per linked vertex is $V=.012+\beta-5.271\lambda$. Both are positive. For a surviving mark the gain is at least
$$g_6=2U+V+7.5(.059)\lambda,\qquad g_7=2U+2V+15(.036)\lambda.$$

Subtract these gains from the respective wing prices at birth. A broken mark can lose at most the larger gain. The unused coefficients $.045+\beta-12.1615\lambda$ on q and $.040+\beta-4.66325\lambda$ on J each cover it. Increase the Y price by that larger gain. Thus disjoint first removals pay for every missing terminal gain.

Apply the previous counter adjustment with the revised row seven price, again equalizing rows one and seven. The maximum adjusted price is about .56953147, above every other row and the adjusted Y allowance. The ratio of $A_0$ to that price lies strictly between 1.25590 and 1.256. This rules out the earlier scalar near-equality at 1.243 on this branch. It leaves open a large stock of intact marks and does not rule out high fallback in general.

[Exact tests](test_link_floor.py) verify the insertion constants, the terminal improvements, the first-removal prices and the rounding. A negative control shows that using three genuine neighbors in the same numerical estimate would lose the .466 bound. Run python -m unittest -v test_link_floor test_counter_floor. The first-removal argument itself is structural.
