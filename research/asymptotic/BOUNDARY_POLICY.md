# No short-end charge for links starting at length eight

Unreviewed AI-assisted research draft. The certificate is the
small text file end_prices.txt and the replay scripts below.
This strengthens [Long join](LONG_JOIN.md). Use the new inventory
from the start. The conclusion is local and does not establish
the asymptotic conjecture.

## 1. Result

Consider two ordinary A arms with lengths from 8 through 100,
each with its original positive triple x,b,c and the path at x.
If a query contains one of b,c on each side, impose the positive
pair on the two selected positions and earn one depth unit.
Allow arbitrary extras. Call the selected positions b on their
respective sides. This opens a link.

The comparison can now process **every sequence of exact tests
of the link with any number of free items**, without a charge
for shortening either arm. This includes repeated tests at
either end. Other operations may intervene if they leave the
link intact. The menu sometimes assigns the whole link, at
which point the statement about a pending link ends. There is
no bound on how many steps are taken before that happens.

The additional paid cases of section 5 allow interactions with
other groups. Other continuations can still require release.
The uniform early release bound is .028 per link. It is not
charged on an ordinary paid closure or merely for reaching
a short length. At the global cutoff use the same vanishing
relative error as in Long join.

## 2. Ordinary inputs

Use Long join with the following changes.

* For P_k, 7 through 13, use M=(618k+655+20(k-7))/1000,
  H=k+.311.
* For A_k, 8 through 13, use M=.618k+1.270, except replace
  1.270 by 1.300 at 9. Keep H=k+1.

The ordinary endpoint extensions, single-component menus,
fallback and multi-component coverage are rechecked for every
affected row by check_boundary_inventory.py. It includes all
small menus, A_6 through A_13 and P_7 through P_15. The latter
range includes the paths whose reductions can use P_12 or P_13.
No higher ordinary row depends on a changed option except
through the extension means, also checked. Use the earlier
verifiers for unchanged rows.

## 3. The certificate

For lengths i<=j write L(i,j) for the physical component
formed by the two arms and the new pair. Its baseline price
is i+j+3. For i>=16 use the single standard state of Long join,
with ordinary target sum and baseline price. At a new link
with i from 8 through 15, or on first arriving there from a
standard state, make the conversion below.

Each line of end_prices.txt contains five integers i,j,k,d,z.
It offers the same physical L(i,j) at target and price

    M=.618(i+j)+2.540+.025(k-32),
    H=i+j+3+d/10^8.

If z=1 immediately assign the entire component with no test
credit. If z=0 keep it pending. The 281 immediate assignments
are paid at their listed parameters. There are 4,412 pending
variants. A listed price can be either higher or lower than
baseline. Changing a price without paying for the change
would not be legitimate.

At conversion choose one variant or mix two publicly, independent
of the hidden data. Require mean target equal to the incoming
sum and mean d at most zero. This is possible by the 716 entry
checks. Indeed the pending debt is linear in the target and
decreases by one per unit of price. The inequality therefore
pays the conversion. This selection reveals nothing about
the true number of defectives. If the conversion is part of
opening the link the only new public constraint is the selected
pair hit. It is also legitimate to convert immediately after
a standard extension, before another test.

## 4. Extension checks

At a pending variant test the last position on a path of
length a with one free bit. Let b denote the opposite *length*
in this paragraph. Allow the following outcomes.

* Hit. The successor lengths are a+1,b if a<100. No fixed
  defective is added.
* Miss. The successor lengths are a-2,b. Remove two goods
  and fix the preceding neighbor defective. This deletes the
  last two path clauses and no other clause.

The minimum pending length in the file is five, so the miss
has exactly this form. Sort the lengths after the move.
Use any listed variant of that physical component, or the
standard state when the new shorter length is 16. Standard
states have d=0. Immediate assignments are allowed successors.

For each option form the coordinates

    X = successor target + indicator of miss,
    C = successor d / 10^8.

For both choices of the tested side the verifier brackets
M+p by two X values with interpolated C at most the old
d/10^8. Select the two options with the corresponding
probabilities. The same answer may occur twice. The
probabilities are a device for averaging lower bounds on
height, as in [Pending](PENDING.md). The price comparison
uses baseline change +1 on a hit and -2 on a miss. The latter
is exactly offset by a defective and two goods with total
linear cost 3, minus the earned step. Here a+2B=3 in the
price notation of Pending. Thus only the displayed C
comparison remains. The replay checks 8,824 such transitions.

For a standard state use the standard extension rule, with
the just-described conversion when the smaller length becomes
14 or 15. The upper cap still uses the exact forced choice
at 100 for a standard state. In a listed state at the cap
only miss successors are admitted, with mixing still allowed.

There is no induction on arm length. The extension graph may
have cycles. Each transition uses an actual query and reduces
the available comparison height. Conversion and terminal
assignment do not start new cycles. At every step the choices
preserve the conditional total target and the debt inequality.
This is enough for the stopped martingale proof. No hypothetical
unbounded path has to reach a favorable exit.

## 5. All other local queries

Use the same four specified positions and complete submask
menu as Long join. Only the exact endpoint-plus-one cases
use section 4. For each other case verify the private or
exact draw at the *listed* target and price. The internal
path positions use the lower polynomial from
verify_long_envelope.py, with the two x and two b positions
checked separately. Every nonextension response in this
menu assigns the component. While pending, any one of the
variants can instead be released for at most .028. The
release brackets give strict interior means. All components
are bounded and the same cutoff 1000 applies.

For the four specified positions the product verification
gives homogeneous floors -.19 for two copies, .001 for two
copies with one free bit, and .001 for three copies.
Consequently the following private hits still work.

* Three ordinary or linked components, in any combination.
* Two such components and one free item.
* A link and an ordinary untouched A_0. Use the .194
  homogeneous floor for the A_0 from Collisions.

As in Long join, an individually paid position can simply
be used alone. These additional cases do not cover every
query on two links, every link with a different ordinary
component, or old padding on an exact test.

## 6. Reproduction and precision

Use Python 3.10+ with assertions enabled. Run the dependencies
of Long join and the following commands from this directory.

    python -B check_boundary_inventory.py
    python -B verify_boundary.py
    python -B verify_boundary_product.py
    python -B -m unittest test_boundary

The first replay checks 177 small rows, 274 additional local
rows and 4,007 modified pair checks. The second checks
entries and transitions, plus 4,693 release rows (a preliminary
.10 allowance on pending rows), 8,824 internal path envelopes,
17,648 x,b tests, 22,060 two-position private hits, 22,060
larger private hits and 39,708 exact menu rows. The third
tightens all 4,412 pending release bounds to .028 and checks
the three product floors. The unittest module is a quick
regression check and does not replace these loops.

For the entry and extension decisions all nonrational means
use p only linearly. Its rational proxy P is within 10^-19.
A single equal target is accepted only at an entry where the
target reduces to denominator at most 1000. An ordinary
entry involving A_100 contains -P and cannot have such a
denominator. Other brackets have gaps above 10^-10 and
signed cross-product margin above 10^-12 with absolute
adjustments below .05. These margins dominate the proxy error.

For the other rows use the directed moment and logarithm
bounds in Long join. The local verifier requires mean gaps
above 10^-8 and absolute scores at most 20. The required
interpolation numerator is greater than 10^-9 times the
mean span plus 10^-10. This covers a score error below
10^-10 times the span and two mean errors below 2 times
10^-12 multiplied by at most 20 each, including target
rounding. The product test uses the earlier margins.

The file is a witness, not a trusted solver. To reproduce
the exploratory search separately, use a scratch directory
with the Python modules and dp_end.rs. Run price_search.py
with NumPy and SciPy, compile dp_end.rs with rustc --edition=2021
-O, run the resulting program with arguments 0.00002 and
0.0000002, then run pack_prices.py. The search used a
little-endian machine, floating interpolation, and a grid
of candidate targets. Only the rational replay is used to
accept the resulting text file.
