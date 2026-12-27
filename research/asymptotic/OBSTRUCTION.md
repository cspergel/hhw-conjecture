# A 17-item test of the global accounting rule

Local unreviewed calculation accompanying GLOBAL.md. This example defeats a proposed upper bound on B based only on feasible histories. It gives no upper bound on minimax height.

## Construction

Use the reduced problem with n=3d+1 and d a large multiple of 6000. Start a fresh component with the following six positive triples, followed by the eight positive links shown.

    012  034  {5,6,7}  {8,9,10}  {11,12,13}  {14,15,16}
    {1,5} {2,8} {3,11} {4,14} {6,9} {10,12} {13,15} {16,7}

The first two triples share label 0. Query {0} last. Rule 1 fixes it defective. The four outer triples form a cycle with four dangling links, one per vertex. All four vertices have three ports. Per complete component there are 15 tests, no P,R,c,L, one K and four detachments. Thus B increases by .402. The center query has two possible answers.

Repeat with disjoint labels. In the opening, all six triples are created literally, the second by rule 4. The switch occurs after creating the last triple of component H/6. D starts negative and never increases, so no correction or crossing occurs. In subsequent components use a fresh four-set instead of each free-only triple, then shorten it when first touched. Choose the labels of the subsequent queries according to the retained slots. The second triple is still made by rule 4. Unused fourth labels are free. Even allocating five extra labels per component is affordable.

This can continue to the stopping rule. Each finished component removes one defective and replaces 17 free labels by 16 live labels with at least eight defectives, since the eight positive pairs are disjoint. Thus A falls by at least 9−17p per component. Initially A=d−pn. Fewer than .075d components plus a constant suffice, consuming fewer than 1.66d labels even without reuse. Each component changes A by a bounded amount, so linearly many are required. The opening ends well before the stop. A partial last component contributes O(1). Feasibility up to this point follows also by taking a minimum hitting set in the components and padding in the free population. Any such prefix can be extended to a decision tree by individual testing. There is no assertion that this extension meets the target budget.

## Exact cost of the two answers

Use the independent reference bits of GLOBAL §4 and let E be the event of the fourteen positive answers. Let p be the defective probability there. The change in the reference score for answer x to the last query is

    15 + log₂ Pr(E and bit 0 = x).

This includes the fixed bit probability. It follows by applying the identity of GLOBAL §4 to the removed bit. It is a reference probability calculation, not the probability under a fixed total. For a fixed total the corresponding layer count is bounded above by the full event probability divided by the probability of one assignment of that weight. Thus even exact evaluation of the event cannot give a positive net counting margin for repeated hits by this method.

For a hit the last 16 labels require the cycle triples and eight links. For a miss they additionally require {1,2} and {3,4} positive. Enumerating every assignment of those 16 labels separately for each answer gives

| Answer | Score per component |
|---|---:|
| Hit under the current rule | between −.259 and −.258 |
| Miss with both residual pairs retained | between +.992 and +.993 |

The interval test in test_history.py includes the rounding error of p. Components factor under these reference bits. An incomplete component has bounded cost.

The miss helps by more than 1.25 bits on this example. It leaves two positive pairs whose members already belong to positive links. These pairs cannot be treated as isolated pending pairs. A next step is to allow paths of overlapping positive pairs in the state and control what happens on their later touches. This comparison alone does not establish that choosing a miss works against arbitrary continuations.
