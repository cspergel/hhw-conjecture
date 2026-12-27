# When the second item leads back to the same triple

Local unreviewed addendum to EVEN_PATHS. This extends the triangle and square construction in the earlier local SHORT_PATHS draft. All estimates below are conditional on the earlier accounting. The changes apply to the two-item cases left after §3 of EVEN_PATHS, just before the R or R₂ fallback.

## 1. Rule

Suppose two different positions x and y of a triple lead to the two queried items. For either position allow a path of length zero when the position itself is a queried private member. Otherwise follow its dangling path of length one, two or three to the queried outside endpoint. At least one length is positive. Write i,j for the lengths.

Require every edge of the cycle consisting of these two paths, the query edge and the edge xy to be positive. This forces the actual hit and implies the removed triple, since xy is positive. Its length is m=i+j+2 between three and eight. The block is isolated because the arms were dangling, the positions distinct and any length-zero position private. Release the unused position of the removed triple from that clause only. Handle detachment and cleanup on this third position as usual. Count z separately for each nonzero arm, with its existing distinction. Count by Y the total number of length-three arms consumed by these cycles.

For a two-edge outside endpoint paired with a private position of a **different** group, extend the path to a genuine three-edge path instead of R₂. Shorten a four-set if needed. Count one z and one M, generalizing the two-consumption M of EVEN_PATHS. This extension is neutral in W and cannot increase h′ or D. The same algebra applies, but the .326M term now need not be paid completely by the single z.

Remaining R and R₂ tests are between different groups. They must involve either a length-three outside endpoint or two outside endpoints at least one of which has length two. All other pairs with outside endpoints have been covered by earlier rules.

## 2. Deferred cycle cost

Set r=ceil(m/2). Reserve r defectives and m−r virtual free spares. Book one future unit for a first touch of the block and one additional future unit if m is odd. Include the actual creation test separately.

Here is why the first unit is legitimate. In a minimum-height tree with forced tests removed, every longest path touches the isolated cycle. A nonconstant legal cycle pattern has another orientation by rotation, and all good is forbidden. Thus an untouched terminal cycle must be all defective. At depth zero with a good outside one can exchange that good for a cycle defective. Otherwise the longest untouched leaf has a sibling leaf, also untouched and all defective on the cycle. Move one exterior defective present only in the sibling into the first assignment, making a cycle member good. All exterior restrictions are increasing before the total is imposed. All prior negative queries on the common prefix avoid the added item. This would give three possibilities at a node with two leaf children. The comparison is on the restricted decision problem, with any previously assigned labels fixed. The required good exists by the stopping feasibility bounds.

At each first touch rotate the labels locally to include vertex 0 in the test. Prior answers are unaffected. Fix vertex 0 defective and skip that hit. Every original longest path loses a step. For even m voluntarily fix the other even-numbered vertices defective. For odd m fix the even vertices through m−3 inclusive. This leaves one isolated required pair on m−2,m−1. Contract it using the isolated-pair lemma. All other remaining positions are free. This realizes the booked comparison at the global total, whenever the reduced problem is feasible.

In the literal supplied tree use the same restriction at the first nonforced touch, labeling one queried member 0. The actual query replaces the first deferred credit. For odd m leave the final pair pending, retaining its unit. Untouched blocks cannot supply real fresh labels. On simultaneous touches settle one block only. At the stopping comparison contract all outstanding blocks separately. Feasibility uses the same virtual count as for pending pairs. In particular one may lift an assignment by putting the reserved defectives on the even vertices (including m−1 in the odd case), with arbitrary values at the remaining positions.

## 3. Accounting

Count cycles with a given r by Cᵣ. Before cleanup the move has

    Δk=Δl=−r,   ΔW=1−r/3,   Δ(k−l/3)=−2r/3.

There are m−1 actual clauses removed and 2+[m odd] total credits. Deleting one triple lowers the direct component count by at most one, so D decreases. Only the third position can expose an endpoint or isolate another triple, giving Δh′≤1−s on this move. For r=2,3,4 and s=0,1 the score change is therefore at least

    1−r/3−.083·2r/3−.0225(1−s) > .165+.022s−.390(r−2).

The stopping tolerance is unchanged. A cycle removes at most seven clauses and one additional path on cleanup, with at most four primary virtual deletions. All reserved labels other than those deletions are unconstrained spares. In the conditional mean comparison one may drop the old incident clauses first, and then discard r now-free cycle labels. The extra operations remain within the original fifty-unit allowance. For the uniform error estimate include the cycle counts in Z. Each contributes at most 8/3 to the bound on the loss of k−l/3, and earns .005 of slack. The earlier linear bound l≤800+70Z still holds.

In B₂ of EVEN_PATHS add

    Σᵣ (.390(r−2)−.160) Cᵣ.

In its diagnostic upper bound add this same sum **minus .325Y**, since now V+X+Q+G+Y=2J+M. Keep the z and s terms as written there. The right side remains a+(Δ+S)/2−O(1).

The cycle adjustment including its own z charges, but before any possible extra detachment, is nonpositive in all cases. Indeed

    .390(r−2)−.160−.325([i=3]+[j=3])−.226([i>0]+[j>0]) ≤ 0.

Any nondistinguished arm receives an additional .034 discount already included in z₀. These are existing credits, not additional ones. A detachment at the remaining position still costs .238 in the diagnostic estimate and may require further analysis. The rule does not exclude repeated tests between distinct groups.
