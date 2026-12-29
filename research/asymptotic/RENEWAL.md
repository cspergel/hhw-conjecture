# Three successive outside items defeat the local recovery bound

Unreviewed AI-assisted research draft. This concerns the auxiliary
experiment of [Paired side tests](SIDE_MATCH.md). It limits the
extension of [Six local observations](LOCAL_SIX.md) to outside items
that can change. It does not give a strategy beating individual
testing at a fixed total.

## 1. Result

After a side hit, allow one new independent p-bit at a time, where
p=(3-sqrt(5))/4. A replacement is permitted only when the currently
available bit has been completely determined. The component may use
at most three outside bits in total. Stop only when the component
and all bits introduced for it have been identified.

The following explicit policies have small expected gain, where each
test earns one minus its conditional binary answer entropy. Depth and
the number of outside bits are worst-case counts from the side hit.

| Starting component | Gain below | Depth | Outside bits | Expected outside bits below |
|---|---:|---:|---:|---:|
| First hit, two A components joined by bb' | .08248 | 19 | 3 | 1.845 |
| Second hit, five-edge path | .08299 | 14 | 3 | 1.860 |

The previous seven-observation result allowed only one fixed
outside item. In the variant here even continuing to complete
local identification cannot guarantee enough gain. In particular
these are upper witnesses, with no optimality assumption.

## 2. Aggregate deficit

Use m independent openings with distinct free partners. Take the
same public matching and side queries as in Paired side tests.
Each opening has expected score below -.01696. The expected number
of matches is at most .26 m. Conditional on the opening history,
each match earns less than .0034 from its side tests. The two hit
branches have probabilities below .467 and .272, respectively.
Use the indicated policy on each hit, with independent outside
items. The score through these local identifications is below

    m [-.01696 + .26(.0034 + .467(.08248) + .272(.08299))]
       < -.00019 m.

This calculation leaves untouched the opening-miss spares, any
unmatched hit, free partners on a double side miss and unused
outside items. It does not price the rest of a full tree. No
new projections or disclosures are made in this experiment.

A common pool of ceil(.36 m) additional independent p-bits suffices
for the same upper bound up to O(1). In an unlimited pool, let L
be the number of matches and R the sum of additional bits used.
In the opening history the hit count is binomial and L is its
half rounded down, so Var(L)=O(m). Given the opening history the
match costs in bits are independent and identically distributed
in [0,3], including zero on the double miss. Thus Var(R)=O(m)
by total variance. Also

    E[R] < .26 m [.467(1.845)+.272(1.860)] < .356 m.

Couple to that experiment until the first request exceeding the
pool, an event of probability O(1/m) by Chebyshev. On exhaustion
identify the remaining local components individually, introducing
no more bits. Previous bits are known at every replacement request.
The change in total score is bounded above by O(m) on this event,
so the expected increase is O(1). Here tests are chosen by public
history and unused p-bits remain independent. The count excludes
the m original free partners.

## 3. Certificates

Run python -B -m unittest test_renewal test_local_six test_side_match.
The files renew0.json and renew1.json are decision diagrams for the
first and second hits. Row zero is terminal. Start at the last row.
Each other row gives the OR mask, the miss child and the hit child.
Both children have smaller indices. The low eight bits follow the
labels and live masks of Six local observations. Bit 256 is the
current outside item. Start with one such item present. Immediately
after either answer, if the outside bit is fixed, the surviving
word set has more than one element and a replacement remains,
exchange that constant for a new independent bit. On the third
item keep any determined value as a constant. The verifier rejects
empty branches, invalid masks, unreachable rows and leaves with
more than one word. It revisits a shared row separately when the
possible words or remaining replacement count differ.

The search tried splits close to half the proxy mass, ranking a
small number of candidates by estimated immediate gain plus both
continuations. Only the explicit diagrams enter the proof. The
replay uses no floating-point search results.

## 4. Score verification

Before each test the live law is product weight restricted to the
current word set. Indeed each answer just filters that set. At
renewal the removed bit is constant over all surviving words, so
its weight cancels in normalization. Multiplying by the new bit
weight proves the invariant. The comparison to proxy masses
therefore uses at most nine factors at a time.

As in Six local observations use integer proxy numerators 190648
for private positions and 190983 for the original partners and
current outside item, with denominator one million. The true mass
of either answer is at least its normalized proxy probability times
f=99998/100002. If y is f times the smaller proxy probability,
the immediate gain is at most

    1 - y lg(1/y) - (1-y) lg(1/(1-y)),

where lg rounds log base two down. This uses monotonicity of
binary entropy up to one half. For either continuation cost let
C be the larger child upper bound, c the smaller one and b the
proxy probability of the cheaper child. An upper bound on the
expected continuation is C-(C-c)fb. Round the resulting totals
up to units of 10^(-10). Apply the same recursion to count
replacements, adding one for the initial item. This proves the
displayed bounds including the effects of adaptive selection.

The two diagrams were found for the special product experiment.
They neither assume nor prove that a height-optimal tree at a
specified total realizes these queries. Any extension to the
full conjecture must account for other resources, change the
comparison law, or rule out repeated use of this pattern.
