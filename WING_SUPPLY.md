# Which wing moves must recur near the fallback cutoff?

**Unreviewed conditional research draft.** Keep the experiment and
all transfer assumptions of [SWITCH_MIX](SWITCH_MIX.md). Consider a
putative counterexample reaching the terminal count stop with
$R<3.2H$ and $B\le12H$, where $H=\lfloor d/80\rfloor$. For sufficiently
large H, the following counts are necessary:

* More than $2.056H$ wing links using either a free partner or a wing
  of another M block. Call this count D2.
* More than $.174H$ old W moves fixing a wing and contracting its pair.
* More than $2.23H$ ordinary M creations and more than $4.112H$ new
  outside endpoints counted with multiplicity.

The two specified link types are the last two rows of
[QUEUE section 2](QUEUE.md). The private vertex partner is excluded
from D2. These bounds distinguish repeated tests of old positions from
moves that actually consume a new M creation.

## Reduce the O allowance

Use the three O cases of [SETTLEMENT section 3](SETTLEMENT.md) and
[REVISITS](REVISITS.md). The original triple lineage is accounted
for separately. A four-set uses four free positions at birth and
returns three on the chosen hit. An A uses two extra positions and
returns one, retaining the opposite triple. An M uses one and keeps
its triple on fixing the pendant. Thus each O needs just one net
unit in the free-stock comparison. This counts changes at each move,
including subsequent reuses, and leaves the E bound untouched.

With the same constants as SETTLEMENT the downward D allowance,
including A creation, is at most

$$\max(2/3,1+\mu-\eta,\mu+4/3-1845/949+.045)<.705.$$

Consequently the O price is at most
$.430+.013(1+10.5(.705))<.540$.
The old two-unit allowance would fail this test.

## Separate two wing rows

Use the first price row of SWITCH_MIX, changing only the multiplier on
the bounded W drift from .139 to .05. This changes the aggregate by
$O(1)$. With the same ordering of rows as QUEUE, the seven adjusted
prices are bounded above respectively by

$$.533,\quad -.404,\quad -.037,\quad .190,\quad .315,\quad .627,\quad .6291.$$

V and Y already cost less than .314. Hence the fallback total is at
most $.540R+.0891D2+O(1)$. Put $a=.039+.057/1.270715$.
Replacing the old $.620(3.2H)$ cap while keeping the startup correction
allowance gives

$$12aH\ge (.93349+3.2(.620-.540))H-.0891D2-o(H).$$

This proves the first claim. Every D2 contributes at least
$e=\eta-\mu-1/3$ to the wing counter. Only old W decreases it, by
$8/3-\eta$. Bounded drift therefore forces at least
$eD2/(8/3-\eta)-O(1)$ old W moves. Each of these and each D2 removes
at least one M from that class. By the creation convention of
[SWITCH_PRICE](SWITCH_PRICE.md), those removals require distinct M
birth events even if a later birth recycles positions. Each D2 also
adds two outside endpoints before cleanup.

This does not lower-bound the number of distinct physical positions or
surviving endpoints. It leaves open whether the required events can
coexist, what happens at raw absorption, and the upstream comparison.

[Exact tests](test_wing_supply.py) check the two caps and strict thresholds.
Run python -m unittest test_wing_supply test_switch_mix test_endpoint_price test_switch_price test_switch_supply test_split_cycles.
