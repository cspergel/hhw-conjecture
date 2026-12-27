# Four residual families required by a proportional saving

Local unreviewed corollary of SPLIT_GAP and AVERAGED_CONFIGURATIONS. The extraction uses the count reserves in the proof, not just the numerical value of a maximum packing.

## Statement

Suppose a noiseless adaptive OR tree for exactly d defectives, 2d<n≤3d, has depth at most (1−ε)n for fixed ε>0. For sufficiently large n the proposed proof produces a path with Ω_ε(n) distinct histories satisfying the following condition.

Fix some of the original item statuses at the history. On the unfixed labels the entire residual family is given by the single residual total and independent copies of **one** of these four requirements, together with free labels.

* A positive triple.
* The three positive pairs of a triangle.
* The three positive pairs of a path on four vertices.
* The four positive pairs of a cycle on four vertices.

There are at least Ω_ε(n) copies, on disjoint labels. One type occurs for Ω_ε(n) histories by pigeonholing, although its labels may change. Every choice of a satisfying assignment in each copy is allowed jointly, even if all copies change their defective counts at once. For every such choice the free labels have at least Ω_ε(n) defectives and Ω_ε(n) goods remaining. The free labels are constrained only by that count. The four alternatives are restrictions of the input family and are not necessarily actual queries of size three or two.

In particular define I(h) to be the largest m achievable by fixing statuses at history h with m copies of one type and at least m free defectives and m free goods for **every** joint satisfying choice. Set I(h)=0 when impossible. The same conditional T≥n−o(n) follows if the maximum over input paths of Σ_h I(h) is o(n²), even without assuming a bound on J. This is an alternative sufficient condition. No strict separation between the two conditions on whole trees is claimed.

## Extraction from an expensive epoch

Use the quantitative conclusion and the actual ordinary prefixes of AVERAGED_CONFIGURATIONS with the error removed by SPLIT_GAP. Here L=ceil(τn), with τ sufficiently small and fixed for the specified ε. Each selected history has a packing of Ω_ε(n) obstructions on at most K labels each, with K a constant depending only on ε. They lie in the ordinary minimal residual family after taking singleton labels and **before** taking the exceptional cover. This family includes the incoming forks. Each positive is an ordinary answer of this epoch or an incoming fork edge. The epoch has at most 2L ordinary queries. Other earlier answers are already certified by fixed defectives, earlier negatives, or hidden pairs. Orient a still hidden pair by fixing one of its members defective and using the other as its slot. Slots released before this history have their actual names.

At epoch start k,g≥88L count residual defectives and goods after the c fork reservations and pending-pair contractions. Thus the actual count on projected labels is k+c. There have been at most G≤40L newly negative labels. First fix these good. Fix singleton labels defective as required.

Make a graph on the disjoint packed supports. For every ordinary minimal residual requirement contained in their union but meeting two or more supports, join any two supports that it meets. There are at most 2L+2c≤3n such edges. With m original supports there is an independent set of size at least m²/(m+6n), by taking vertices preceding all neighbors in a random order and applying Cauchy–Schwarz. Thus linearly many remain. No requirement crossing these supports is contained entirely in their union. This remains true upon taking fewer supports.

Inside a support coming from a large minimal pool no other minimal requirement can occur. Keep three positions and fix the rest good. A triangle already has its required form. In a path support, if a triangle is present, keep those three vertices and fix the fourth defective. Otherwise the pair graph is a path or four-cycle. No additional minimal pool of size at least three is possible there since every triple of vertices contains a path edge. Select a common type and reduce the selected collection further, keeping linearly many supports but with at most L total original positions. Let S be their union before the internal fixings. No outside constraints can interfere with these internal choices once they have a witness outside S.

## Paying for the witnesses

A count of one witness per incoming edge could cost 2c, which the reserves need not support. Instead treat every incoming fork disjoint from S by using its center, or both leaves if its center is negative. The latter case costs at most G extra labels over all such forks. Each incoming fork meeting S needs at most two outside witnesses for its edges not already covered by the internal requirements. There are at most |S| such forks. Allow one witness for each new positive as well.

More precisely one need only cover the inclusion-minimal residual sets. For each one not contained in S take an outside position, using the preceding center choices on disjoint old forks. Singleton requirements are included in this count, never added separately. Every residual positive contains some minimal requirement. Every minimal requirement contained in S is internal to a single selected support by independence. Thus all noninternal requirements that still need witnesses admit them outside S. No negative label is used.

With the internal positions included, at most c+G+3|S|+2L≤c+45L defectives and G+|S|≤41L goods have been specified for any joint assignment. All fixed exterior choices are independent of the joint assignment. Hence at least 43L defectives and 47L goods remain to be placed on free labels. Conversely the chosen minimal requirements on the kept positions force precisely the indicated patterns. All other requirements have fixed witnesses or follow from these patterns, so any completion of the free count works.

This proves the asserted family inside each selected history. The argument does not prove that strategies must spend enough tests to resolve those families. In particular the ability to use a large number of these components together remains the central unrestricted case.
