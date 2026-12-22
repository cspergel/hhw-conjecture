# When can the same padding bit come back?

**Unreviewed research draft.** Conditional on [CHOICE §4](CHOICE.md) and its comparison hypotheses. Section 1 is a public comparison-law argument. Section 3 reweights the same rolling policy and does not remove its early stop. Neither establishes an asymptotic ratio.

## 1. Necessary observations between uses

Consider a live padding bit f in a pre-tail ordinary attempt whose only padding is f. Write i for the queried bit of its fresh recipient M with clauses xab, xy. Use odds z=.235. Suppose f later pads another ordinary attempt, possibly with additional items. The first answer must have been a hit. At the later public history the zero marginal of f must exceed .639 for a wing (A) and .739 for a pendant (P), by the fresh factors in [TRANSFER](TRANSFER.md). A P attempt cannot have two live padding bits under the joint flip cap .853².

Apply the following only where the public path has the following representation. The old source admits the flip f=0 to f=1 with weight ratio at least z. The old recipient has its original Gibbs factor, subject to retained OR observations. Fix all exterior labels except f, keeping the chosen public path. The flip must preserve every other retained observation when the recipient is kept fixed. These conditions hold for ordinary Gibbs labels with just the unchanged product weights, positive constraints and observed zeros off the live source. Exclude any change of kernel, projection or private information that invalidates this representation. The weaker global flip factor .147/.853 alone is insufficient.

On f=1 the original contact imposes no condition on M. On f=0 it requires i=1. All later OR constraints on M with f=0 imply those with f=1. If the conditional probability of i=1 with f=1 is at most u uniformly in the exterior, the zero-to-one odds of f are at most u/z. Thus a new A needs u above .41596 and a new P needs u above .66538. This uses likelihoods under the comparison law only. It does not condition the exact-count law on a selected future return.

**Earlier A, i=a.** A repeat of either type requires at least one of the following between uses.

* A retained hit containing a.
* A retained miss containing x or b.

Indeed a miss on a would make f=0 impossible. Otherwise condition on y. If y=0 then x is forced and a has its free law. If y=1 the base is a positive triple. Additional hits not using a impose increasing conditions on x,b. Only x=b=0 forces a, and deleting this possibility can only lower its one probability. Thus u is at most
$$(1+z)^2/(3+3z+z^2) < .406.$$
Arbitrarily many positive examinations of the other three positions, including ones mixed with outside items, cannot suffice by themselves.

**Earlier P, i=y.** A repeat as P requires a hit containing y or a miss containing x. Otherwise condition on a,b. Either x is forced or xy is a positive pair. Further positive conditions on x can only reduce y's one probability. Thus u is at most
$$(1+z)/(2+z)<.553.$$
For a repeat as A there is a third option, a hit using a or b. Without that option the one probability is at most the original .367 upper bound. Indeed any remaining positive constraint can only force x, and setting wings zero can only make x more likely. With x=1 the wing assignments are free, while x=0 requires a wing hit.

Two earlier P recipients both lacking direct y hits and x misses cannot remain outstanding for the same f at its next use, even as A. On the f=1 side the probability of both pendants being one is at most .553² by conditioning on the other block in turn. The bound is uniform with that other pattern fixed, so tower averaging and the product rule apply. No independence between posterior blocks is required.

**Counterchecks.** Under a product source marginal .77 for zero, f plus a fresh pendant has miss probability about .488. After this hits, a singleton hit on wing a gives f zero probability
$$.77u/(.23+.77u),\qquad u=(1+z)/(2+z).$$
The next A miss probability is about .474, eligible. Thus a direct pendant retest cannot be required in general. At marginal .66, f plus a fresh wing is eligible and confirming the wing by a singleton hit restores .66 exactly. This can repeat arbitrarily on a possible local path. Neither example asserts frequency or reachability from the full rolling start.

## 2. Counting repeat events

Keep the predictable assignments of CHOICE. Among its exceptions E, put discharges in Q. Count a remaining ordinary exception in D if it uses a previously assigned identical bit, the immediately preceding selected use had that bit as sole padding, and §1 applies. Choose one such predecessor predictably, maintaining a last-use pointer for each chosen bit, including these repeats. Let X be the other ordinary exceptions. Each edge counted in D needs one of the observations above. Charge the earliest qualifying observation before reuse to its previous recipient. One recipient can be charged only once because the previous use had one padding bit. A pooled observation can pay multiple debts, so let I count distinct recipient blocks with qualifying observations before the end of the window, including ones never reused, not the number of queries. Use the union of the listed options for each original type. Then D ≤ I, and CHOICE implies
$$1.097\,\mathbb E(X+I)+.221\,\mathbb E Q
\ge .007\,\mathbb E J-o(H).$$
This separates repeats of a single label from changes to another label of the same block, which can still enter X. For P-hit parents keep the original restriction to A children. No new exact posterior transfer is necessary because the event implication holds pathwise for the comparison eligibility decisions. No upper bound on I follows from this argument.

## 3. Separating cheap and expensive wing fallbacks

Keep [SHIELD](SHIELD.md) unchanged, including the early stop R ≥ H/10. Otherwise replace .558W by the smaller of the two **column totals** below, summing each entry times its actual row count in [QUEUE §2](QUEUE.md). Never take the minimum separately on each row.

| W move | price at .113 | price at .682 |
|---|---:|---:|
| old W | .557 | 0 |
| singleton miss | −.330 | −.318 |
| wing and free miss | .041 | .243 |
| two-wing miss | .339 | .363 |
| link to private vertex | .279 | .327 |
| link to free bit | .548 | .596 |
| link two M wings | .558 | .652 |

Each column bounds the row loss including stock, plus its multiplier times the change of the W counter. Its sum drops a nonnegative terminal counter. At .682 the old row is fully financed by the positive increments on other rows. In particular, if the only W moves are singleton misses and old W, their aggregate loss is nonpositive. The exact row split retains the gain on singleton misses even when these are frequent.

Let L be the smaller column total plus .270V+.156Y+.430O. On the terminal branch where the early stop was avoided, L ≤ .0000558H suffices in place of R ≤ .0001H for the CHOICE conclusion. In fact gB ≥ .0002342H and the expected ordinary weight J is at least B−O(1). Consequently
$$\mathbb E(X+I)+(.221/1.097)\mathbb E Q > .000370H$$
for sufficiently large H. For instance the numerical criterion tolerates .001H wing-and-free miss rows with no other losses. This example describes the accounting only.

Even at the early stop, more than .734 of W moves must be non-old if W is nonzero. Each old move spends 8/3−η while each other move adds at most η−4/3 to the initially zero counter. Hence at least .0734H moves at that stop are V, Y, O or non-old W. This restriction does not recover a terminal entropy bound after stopping. Large numbers of expensive links, other fallback classes and changes of padding bit remain unresolved.

[Exact rational checks](test_recovery.py) cover the local thresholds, examples and row prices. The transfer and rolling induction are inherited assumptions.
