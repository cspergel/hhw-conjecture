#set document(title: "Counterexamples to the Hu–Hwang–Wang conjecture for adaptive group testing at every d ≥ 9", author: "Craig David Spergel, DO")
#let ink = rgb("#172d42")
#let teal = rgb("#00665f")
#let meta(it) = text(font: "Libertinus Serif", size: 9pt, fill: teal, it)
#set page(paper: "us-letter", margin: (x: 1.03in, top: 0.86in, bottom: 0.84in),
  header: [#meta[CRAIG DAVID SPERGEL, DO  /  ADAPTIVE GROUP TESTING] #h(1fr) #meta[RESEARCH PREPRINT   ·   v1.4.0]],
  footer: context [#meta[24 December 2026   /   Unreviewed] #h(1fr) #meta[HHW   /   #counter(page).display()]])
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en", fill: ink)
#set par(justify: true, leading: 0.67em, spacing: 0.88em)
#show heading: set text(fill: teal, size: 15pt)
#show link: set text(fill: teal)
#show raw: set text(size: 9pt)
#let repo = "https://github.com/cspergel/hhw-conjecture"
#let tab(cols, ..args) = block(width: 100%, breakable: false, sticky: true)[#set text(size: 10.5pt)
#table(columns: cols, inset: 5pt, stroke: (x,y) => (bottom: 0.4pt + rgb("#b3c8c8")),
 fill: (x,y) => if y==0 {rgb("#e3f0ee")}, align: (x,y) => if x==0 {left} else {right}, ..args)]
#block[
#set par(justify: false)
#text(size: 21pt, weight: "bold")[Counterexamples to the Hu–Hwang–Wang \
conjecture for adaptive group testing \
at every _d_ ≥ 9]]
#v(5pt)
#text(size: 14pt)[Craig David Spergel, DO]
#v(8pt)
#line(length: 100%, stroke: 1pt + teal)

*Abstract.* Hu, Hwang and Wang conjectured that individual testing is optimal for exactly $d$ defectives among $n <= 3d$ items. On 15 December 2026 NickPlaysCrypto [6] posted a counterexample, a strategy that identifies nine defectives among 27 items in at most 25 noiseless adaptive OR tests, one fewer than the conjecture predicts. We prove that failures persist. If individual testing is not optimal for $d$ defectives among $n$ items, where $0<d<n$, then it is not optimal for $d+1$ among $n+3$. With [6], the conjectured equality at $n=3d$ therefore fails for every $d >= 9$. The largest $n$ for which individual testing is optimal grows by two or three when $d$ increases by one. A saving of two tests also persists. We also give a different decision tree for $(9,27)$ and finite calculations showing that $M(9,27)=25$ and $M(10,30)=28$. We find no exception with $n<3d$, and it remains open whether individual testing is optimal below every fixed ratio $n\/d<3$ for large $d$.

= 1. The boundary case

An input is a set $X subset.eq {0, dots, n-1}$ of known size $d$. A test selects a nonempty pool $Q$ and reports whether $Q inter X != emptyset$. The pool may depend on previous answers. Write $M(d,n)$ for the minimum possible worst-case number of tests needed to identify $X$ exactly. Testing items individually takes at most $n-1$ queries, because the known weight determines the last bit. No test is needed when the answer is already known, so $M(0,n)=M(n,n)=0$.

Hu, Hwang and Wang [1] conjectured that this bound is optimal for $0 < d < n <= 3d$. Leu [2] discusses equivalent formulations. The point $(9,27)$ lies on the conjectured boundary.

NickPlaysCrypto [6] settled this case negatively on 15 December 2026 with an explicit 25-test strategy and an exhaustive verifier. Our tree first appeared in our repository on 23 December. The two trees differ, as their leaf-depth counts show. The note [6] claims only the upper bound.

The lower bounds in Theorem 2 follow from earlier reported values. Section 7 of [3] lists $M(9,26)=25$ in its table and $M(8,25)=23$ under “Matching upper bounds”, and $M(d,n)$ does not decrease with $n$. They also follow from $M(8,24)=23$, reported in [3] and [4], by monotonicity and Corollary 2 below. We have not checked those computations. Section 4 gives a separate one. Version 1.2.0 of this paper said that we knew of no earlier statement of these bounds. That was an oversight.

Three other recent preprints do not settle this case. The working paper [3] reports the conjectured equality for every $d <= 8$. It also reduces the case $(9,27)$ to the question whether $M(8,26) >= 24$. Jung [4] reports $M(7,21)=20$ and $M(8,24)=23$ and asks whether $M(9,27)=26$. Wu and Peng [5] report that individual testing is optimal for $n <= c d$ and all sufficiently large $d$, for each fixed $c$ below $2.98457$. The strategy in [6] and the one here both give $M(8,26) <= 23$, which answers the question in [3] negatively.

*Theorem 1* (NickPlaysCrypto [6]). $M(9,27) <= 25$. In particular the universal conjecture is false.

*Proof.* We give a separate proof. Section 2 specifies a binary decision tree and the exhaustive verification that every leaf identifies one input, with maximum depth 25. Section 3 describes how the tree was obtained. The verification needs only the tree. $square$

*Theorem 2.* $M(9,27) = 25$ and $M(8,26) = 23$. The lower bounds follow in Section~4.

*Theorem 3.* Let $0<d<n$. If $M(d,n) <= n-2$, then $M(d+1,n+3) <= n+1$. Hence, for a fixed integer $c$, if $M(d_0,3d_0+c) <= 3d_0+c-2$ for some $d_0$ with $0<d_0<3d_0+c$, then $M(d,3d+c) <= 3d+c-2$ for every $d >= d_0$.

*Corollary 1.* $M(d,3d) <= 3d-2$ for every $d >= 9$. If the equality reported in [3] for $d <= 8$ is correct, then $M(d,3d)=3d-1$ exactly when $d <= 8$.

*Corollary 2.* For $d >= 1$ let $N(d)$ be the largest $n>d$ with $M(d,n)=n-1$. Among the integers $n>d$, equality $M(d,n)=n-1$ holds exactly when $n <= N(d)$. Moreover
$ N(d)+2 <= N(d+1) <= N(d)+3, $
and $N(d+1)=N(d)+2$ if and only if $M(d,N(d)+2)=N(d)-1$.

*Corollary 3.* Let $0<d<n$. If $M(d,n) <= n-3$, then $M(d+1,n+3) <= n$.

The conjecture says that $N(d)=3d$ for every $d$. By Corollary 2 the shortfall $3d-N(d)$ stays the same or increases by one at each step. A single exception with $n<3d$ would therefore give one for every larger $d$. Corollary 3 does not show that a saving of two tests occurs at $n=3d$.

*Theorem 4.* $M(8,28)=24$, $M(9,29)=26$ and $M(10,30)=28$.

Section 5 proves Theorems 3 and 4 and the corollaries. None of these results gives an exception strictly below the boundary.

= 2. A certificate for the upper bound

The certificate [7] is a full binary tree. Each internal node stores a single unsigned integer $q$ with $0 < q < 2^27$. Its set bits specify the physical items in the next pool. In the preorder file a zero word denotes a leaf. A nonzero word is followed by the complete miss subtree and then the complete hit subtree. The words have 32 bits each and are stored in little-endian order.

Let $S$ be a family of candidate masks and $b$ the unused budget. Begin with all weight-nine masks of length 27 and $b=25$. The following recursion reads a single tree from a stream. Here the expression `x AND q` denotes bitwise intersection.

#block(fill: rgb("#f2f6f6"), width: 100%, inset: 10pt, breakable: false)[```text
Visit(S, b)
    read one word q, failing on end of stream
    if q = 0, require |S| = 1 and return
    require 0 < q < 2^27 and b > 0
    A = { x in S with (x AND q) = 0 }
    require A and S minus A both nonempty
    Visit(A, b - 1)
    Visit(S minus A, b - 1)
```]

After the root call require end of stream. Induction on subtrees shows that a successful call identifies each member of $S$ within $b$ queries. At a leaf the sole member is the decoder. At an internal node the physical OR answer selects exactly the child whose family contains the input. Thus the next query depends only on the preceding answers. No auxiliary labels are supplied during play.

#tab((1fr,1.3fr,1fr,1.3fr,1fr,1.3fr,1fr,1.3fr),
 [Tests],[Leaves],[Tests],[Leaves],[Tests],[Leaves],[Tests],[Leaves],
 [10],[1],[14],[762],[18],[24,048],[22],[379,354],
 [11],[11],[15],[2,082],[19],[48,070],[23],[730,692],
 [12],[61],[16],[5,110],[20],[94,445],[24],[1,265,096],
 [13],[240],[17],[11,440],[21],[188,741],[25],[1,936,672])
#meta[Table 1. Leaf depths of the complete certificate. The 4,686,825 leaves account for all inputs.]

The Python verifier implements this partition check. A second verifier in C++ parses the file first. It loops over every 27-bit integer of weight nine, follows the stored queries and rejects any repeated leaf. Both give Table 1. The last column shows that a substantial fraction of inputs use the full budget.

The file contains 9,373,649 words after decompression. Its SHA-256 digest is
#raw("e6d416922b0e74105fdb5466cf347624e1bd1ec5c37edbaefab2be5647a5b378", block: true)
The digest identifies the artifact. Correctness follows from the exhaustive check.

= 3. Construction of the strategy

Test items 0 and 26 together. A miss leaves nine defectives among 25 items, so at most 24 more tests suffice. On a hit, test item 26. A singleton hit fixes that item defective and leaves eight defectives among 26. A singleton miss fixes item 0 defective instead. This latter problem embeds in the former by using a known good in the slot for item 0 and omitting that slot from subsequent tests. The two initial hits give a complete 23-test strategy for $(8,26)$.

#tab((2.3fr,1.3fr,1.3fr),[Initial answers],[Inputs],[Tests left],
 [Pair misses],[2,042,975],[24],
 [Pair hits, singleton misses],[1,081,575],[23],
 [Both hit],[1,562,275],[23])

*The 26-item strategy.* Test disjoint triples 7 and 56 in that order, using decimal masks. A first miss leaves 23 items and 22 tests. A second miss leaves a specified positive triple on 23 items with 21 tests. The builder handles this case by testing outside pairs, resolving a positive pair by one singleton, and using binary search once only one defective remains.

After two hits, 707,617 assignments remain with 21 tests. This is a family with two disjoint positive triples, of the kind Jung [4] uses for lower bounds at smaller $d$. Test the disjoint triples 448, 3584 and 28672, stopping the schedule early after two initial misses. With two hits among these three tests, exchange triples so that 28672 is the missed one. The positive pools are now 7, 56, 448 and 3584. The following part of the construction is shared by all three such histories.

#tab((1fr,1fr,1fr,1fr,1fr),[Query mask],[Inputs],[Budget],[Miss],[Hit],
 [32769],[120,447],[18],[50,238],[70,209],
 [65544],[70,209],[17],[30,593],[39,616],
 [163840],[39,616],[16],[17,524],[22,092],
 [18],[22,092],[15],[10,248],[11,844])
#meta[Table 2. Each subsequent row follows a hit. Budgets include the query shown.]

The strategy in [6] has the same overall plan of a pair, a singleton and then disjoint triples. It also reaches the 120,447-input family in the first row, and its first test there gives the same split.

The first two pairs each attach a new item to a different triple. The third pair extends the first at its new endpoint. The final query joins items 1 and 4 from the original triples. Its miss and hit admit height-14 trees beginning with masks 262208 and 262180, respectively. The query on this last row is especially sensitive to the preceding incidence pattern. A different pair extension can give equal branch sizes and a different feasibility outcome.

The builder composes the component trees, substitutes physical labels and deletes forced tests. The full tree includes every branch omitted from this description. Rebuilding it from the supplied components reproduces the raw bytes exactly.

= 4. A matching lower bound

Call an item set positive if it must intersect the defective set. We use a version of the positive-pair bound. The bound and its first-contact argument are due to Hu, Hwang and Wang [1, Section 3, Lemma 3]. Leu [2, Lemmas 2.7–2.8] states the bound and equality for a positive pair without other pool constraints. The search needs the following extension, which also appears as Lemma 3 in Section 6 of [3]. We include a proof for completeness.

*Lemma.* Fix the total weight and a nonempty family defined by positive pools, one of which is a pair $P={a,b}$ disjoint from every other pool. Suppose at least one item is good. Fix $a$ defective, remove it, decrement the weight, drop $P$ and leave $b$ free. If the reduced family needs $r$ tests, the original family needs at least $r+1$.

*Proof.* Take an optimal tree without redundant tests. Every longest path touches $P$. Otherwise both pair members must be defective at the leaf, since interchanging them preserves the answers. Its sibling is also a deepest leaf with both members defective. By equal weight some outside item is defective at the sibling and good at the first leaf. Add this item to the first defective set and remove $a$. The pair remains positive and every other positive pool is preserved. No earlier miss queried the added item, since it was defective at the sibling. Thus a third input reaches the parent of two leaves, a contradiction. A tree consisting of one leaf is impossible by interchange or by exchanging one of two defective pair members for a good outside item.

At each first touch interchange the labels of the pair throughout that subtree if needed to include $a$ in the test. The family reaching that node is invariant under this swap. Fixing $a$ defective now permits skipping that test and following its hit branch. Every formerly longest path loses at least one test. This gives the reduction. $square$

*Finite checks.* A state records the live items, weight, positive pools and budget $h$. More than $2^h$ candidates proves failure. Otherwise enumerate informative tests for which neither child exceeds $2^(h-1)$ candidates. Items with identical incidence in the pools can be permuted, so only the number drawn from each incidence class matters. On a miss remove queried items. On a hit add the pool. Drop redundant supersets, remove forced defective singletons and apply the lemma to isolated pairs, charging one further test per pair.

Reject a test if a child fails. Reject a state only if every possible test fails. The rule is sound by induction on the lookahead, with an inconclusive cutoff unless capacity already fails. Two implementations, one counting by inclusion–exclusion and one explicitly listing assignments, give
$ M(9,26) >= 24 quad "(six levels)," quad M(8,26) >= 23 quad "(ten levels)." $

*Proof of Theorem 2.* A singleton opening costs at least 25 by its miss. For any larger opening, restrict its hit to the family with a specified pair inside it positive. This costs at least $1+M(8,26)$ after the opening. Section 3 supplies both upper bounds. $square$

= 5. Failures of individual testing persist

We use three facts.

(a) Let $n>d>0$. Suppose that nothing is known except that there are exactly $d$ defectives among the $n$ items and that one specified pool of at least two items is positive. Then at least $1+M(d-1,n-1)$ further tests are needed. This is due to Hu, Hwang and Wang [1, Section 3, Lemma 3]. See also Leu [2, Lemma 2.7].

(b) Leu [2, Lemma 2.5]: $M(d,n) <= M(d+1,n)$ for $n>d+1>0$.

(c) $M(d,n) <= M(d,n+1)$, since an item known to be good can be added.

*Relation to earlier work.* The downward transfer below is also due to Hu, Hwang and Wang [1, Section 3, Lemma 4], in a form that removes several defectives at once. Our references to Lemmas 3 and 4 of [1] rest on the citations in Wu and Peng [5] and on a machine-read copy of [1] with damaged symbols. We have not checked them against the printed pages. We include a proof in the form used here. Version 1.3.0 of this paper said that we had found no earlier statement of the transfer. That was an oversight. The pair recurrence appears in Leu's proof of [2, Proposition 3.8]. The step criterion below extends Leu's Theorem 3.4 and equation (10) of [3], which concern $n=3d$. We found no earlier statement of Theorem 3, Corollary 2 or Corollary 3. We could not consult the book of Du and Hwang or the 2002 paper of Leu, Lin and Weng cited in [2]. The results follow quickly once the transfer and the recurrence are combined.

*Pair recurrence.* For $d >= 1$ and $n >= d+2$,
$ M(d,n) <= max{1+M(d,n-2), 2+M(d-1,n-1)}. $
Test two items. A miss removes two goods. After a hit, test the first item. If it is defective, remove it. Otherwise the second is defective, and the first stays as a known good.

*Lemma (restoration).* For $N>r >= 1$,
$ M(r,N+1) <= 1+max{M(r,N), M(r-1,N)} = 1+M(r,N). $

*Proof.* Test one item. A miss leaves $r$ defectives among $N$ items, and a hit leaves $r-1$ among $N$. If $r=1$, then $M(r-1,N)=M(0,N)=0$. If $r >= 2$, then $M(r-1,N) <= M(r,N)$ by (b), since $N>r$. $square$

The condition $N>r$ is needed. For $N=r=2$ we have $M(2,3)=2$ but $1+M(2,2)=1$.

*Lemma (downward transfer).* Let $0<d<n$. If $M(d,n) <= n-2$, then $M(d-1,n-1) <= M(d,n)-2$.

*Proof.* Let $g=n-d$ be the number of good items and take a tree of depth $t=M(d,n)$. Delete known goods from its pools and remove tests whose answer is forced. Follow misses from the root while the tests are singletons. A singleton miss shows only that the tested item is good. After $s$ of them every $d$-subset of the remaining $n-s$ items is still possible, so what remains is the full problem $(d,n-s)$. While $s <= g-1$ at least one good item remains, so there are at least two candidates and the tree must test again.

Suppose the first $g-1$ tests on this path were all singletons. The problem $(d,d+1)$ would then remain. Its only unknown is the single good item, and every pool of two or more items is certain to be positive. Only singleton tests give information, and if they keep hitting, $d$ are needed. So $M(d,d+1)=d$, and the tree has depth at least $g-1+d=n-1$, a contradiction.

Hence after some $s <= g-2$ singleton misses the next test contains at least two items. By (a) its hit needs at least $1+M(d-1,n-s-1)$ further tests, so
$ M(d-1,n-s-1) <= t-s-2. $
If $d=1$, then $M(d-1,n-1)=0 <= t-2$, since this inequality gives $t >= s+2$. If $d >= 2$, restore the $s$ good items one at a time. Each step starts from $N$ items of which $d-1$ are defective and at least $g-s >= 2$ are good, so the restoration lemma applies and adds at most one test. Therefore $M(d-1,n-1) <= t-2$. $square$

*Lemma (two more items).* Let $0<d<n$. If $M(d,n) <= n-2$, then $M(d,n+2) <= M(d,n)+1$.

*Proof.* Put $t=M(d,n)$ and use induction on $d$. The pair recurrence gives
$ M(d,n+2) <= max{1+t, 2+M(d-1,n+1)}. $
If $d=1$ the second term is 2, and $t >= 2$ by the downward transfer. If $d >= 2$, the downward transfer gives $M(d-1,n-1) <= t-2 <= (n-1)-3$. The hypothesis therefore holds at $(d-1,n-1)$, and by induction $M(d-1,n+1) <= M(d-1,n-1)+1 <= t-1$. $square$

*Lemma (step criterion).* Let $0<d<n$. Then $M(d+1,n+1) <= n-1$ if and only if $M(d,n) <= n-3$.

*Proof.* If $M(d+1,n+1) <= n-1$, the downward transfer gives $M(d,n) <= n-3$. Conversely, let $M(d,n) <= n-3$. Since $M(d,d+1)=d$, we have $n >= d+2$. The pair recurrence gives
$ M(d+1,n+1) <= max{1+M(d+1,n-1), 2+M(d,n)} <= n-1, $
because $M(d+1,n-1) <= n-2$ by individual testing, or is 0 when $n=d+2$. $square$

*Proof of Theorem 3.* Put $t=M(d,n) <= n-2$. The pair recurrence, individual testing for $(d+1,n+1)$ and the last lemma give
$ M(d+1,n+3) <= max{1+M(d+1,n+1), 2+M(d,n+2)} <= max{1+n, 3+t} <= n+1. $
This is the hypothesis at $(d+1,n+3)$, so the second statement follows by iteration. $square$

The condition $d<n$ is needed. We have $M(2,2)=0$ but $M(3,5)=4$.

*Proof of Corollary 1.* Apply Theorem 3 with $c=0$ and $d_0=9$, using only the bound in [6]. There is also a route that avoids (a) and (b). The file `hhw_1030.bin.gz` holds a 28-test tree for $(10,30)$ that contains explicit strategies for $k$ defectives and 18 good items within $2k+7$ tests, for $1 <= k <= 9$. The pair recurrence extends these to every $d >= 9$ by induction [7, `BOUNDARY_FAMILY.md`]. $square$

*Proof of Corollary 2.* We have $M(d,d+1)=d$, and $M(d,n)<n-1$ for $n>3d$ [2, Lemma 2.4], so $N(d)$ exists. By [2, Lemma 2.3], equality at $n>d+1$ implies equality at $n-1$, which gives the first claim. Put $m=N(d)$. Individual testing is not optimal for $(d,m+1)$, so by Theorem 3 it is not optimal for $(d+1,m+4)$. Hence $N(d+1) <= m+3$.

If individual testing were not optimal for $(d+1,m+2)$, then $M(d+1,m+2) <= m$ and the downward transfer would give $M(d,m+1) <= m-2$. But $M(d,m+1) >= M(d,m)=m-1$ by (c). Hence $N(d+1) >= m+2$.

So $N(d+1)=m+2$ exactly when individual testing is not optimal for $(d+1,m+3)$. By the step criterion with $n=m+2$ this means $M(d,m+2) <= m-1$. Since $M(d,m+2) >= m-1$ by (c), this is equality. $square$

*Proof of Corollary 3.* By the step criterion $M(d+1,n+1) <= n-1$. Two more items give $M(d+1,n+3) <= M(d+1,n+1)+1 <= n$. $square$

Larger savings need not persist. Exact computation gives $M(1,8)=3$ and $M(2,11)=7$, so a saving of four tests becomes a saving of three. We do not know whether a saving of exactly three can be lost in this way.

*Proof of Theorem 4.* Start from $M(9,27) <= 25$. The downward transfer gives $M(8,26) <= 23$. Two more items give $M(8,28) <= 24$ and $M(9,29) <= 26$, and Theorem 3 gives $M(10,30) <= 28$. For the lower bounds, the search of Section 4 gives $M(8,28) >= 24$ with eleven levels and $M(10,29) >= 27$ with ten. For $(9,29)$ a singleton opening costs at least $1+M(9,28) >= 1+M(9,27)=26$, and a larger one at least $2+M(8,28)=26$. For $(10,30)$ the same two cases cost at least $1+M(10,29) >= 28$ and $2+M(9,29)=28$. The table in [3] lists $M(10,29)=28$, which also implies $M(10,30) >= 28$. $square$

*What remains open.* We know of no exception with $d<n<3d$. By the step criterion, $M(11,32) <= 30$ if and only if $M(10,31)=28$, since $M(10,31) >= M(10,30)=28$. We do not know whether this holds. The fixed-ratio form of the question asks whether, for each fixed $c<3$, individual testing is optimal for all sufficiently large $d$ and all $n$ with $d<n <= c d$. Theorem 3 keeps the offset $n-3d$ fixed and does not decide this. Wu and Peng [5] report a positive answer for $c<2.98457$. It is also open whether the saving at $n=3d$ can exceed one test.

= 6. Reproducibility and scope

*Certificate check.* Release v1.4.0 [7] contains the complete compressed certificate, verifiers and construction files. A reader interested only in the counterexample can download `hhw_927.bin.gz` and `test_927.py` into one directory and run the first command below. The second command checks the lower bounds in Theorem 2. The third checks the finite lower bounds used for Theorem 4 and the explicit strategies in `hhw_1030.bin.gz`. The fourth computes $M(d,n)$ exactly for $2 <= d<n <= 8$ and for 15 larger cases with $d <= 4$ and $n <= 13$, and uses $M(1,n)=ceil(log_2 n)$. On these values it tests the restoration lemma, the pair recurrence, the other lemmas of Section 5, Theorem 3 and Corollaries 2 and 3. It finds $N(d)=3d$ for $d <= 4$, so it sees only steps of three in Corollary 2. It is a check and not part of the proofs, except that it computes the value $M(2,11)=7$ quoted above. All use Python 3.10 or later with the standard library.

#block(fill: rgb("#f2f6f6"), width: 100%, inset: 10pt, breakable: false)[```text
python -B test_927.py
python -B -m unittest -v test_lower_927
python -B -m unittest -v test_1030
python -B test_offset.py
```]

*Formal upper bound.* The file `formal/HHW.lean` defines exact-weight inputs by adjoining good and defective bits. A strategy of budget $h$ is either a leaf predicting a mask or, for positive budget, a legal test with two strategies of budget $h-1$. The evaluation rule examines only the OR answer. The theorem `HHW.upper` states that a strategy of budget 25 returns the correct input mask for every nine-defective assignment on 27 items.

The proof shows that the enumeration covers every input and that successful checking of any proposed sequence of masks implies existence of a correct strategy. It then uses Lean 4.12.0 and `native_decide` for the concrete finite computation. This step trusts the Lean compiler and runtime through `Lean.ofReduceBool`. The theorem concerns existence. It does not certify the file format, the lower bounds, the search history or anything in Section 5.

*Provenance.* The tree first appeared in repository commit #link(repo+"/commit/67de02a2bab81a8f5c28b65dbaef033a5c1861a4")[`67de02a`]. OpenAI Codex assisted with the search, proofs, software and drafting. A separate AI-assisted audit using Claude checked the tree by both input traversal and per-leaf counting, repeated the lower-bound search with separate code and compiled the Lean proof. It also checked the tree in [6] on every input and derived the strategies with 18 good items in Section 5 from that tree alone. The audit and the original lower-bound programs share the pair reduction. Codex found the 30-item tree and the propagation argument used with it. Claude found the proof that failures at $n=3d$ persist while auditing them, and assisted with revising this paper. Codex refereed that proof, reaching its verdict before reading the audit, and reported no error. Codex then proposed the general form in Theorem 3. Claude refereed it, supplied the condition $0<d<n$ and added a first form of Corollary 2 with the weaker lower bound $N(d)+1$. In a further review Codex proposed the bound $N(d)+2$, the criterion for equality and Corollary 3. Claude refereed these, checked them against a separate exact solver, and found that a saving of four tests need not persist. Because both systems contributed to this work, neither check replaces an outside review. This preprint has not undergone human peer review. The counterexample was first posted in [6], and we claim no priority for it. Version 1.1.0 of this paper did not cite [6], which we found after its release.

= References

#show: set text(size: 10.4pt)
[1] M. C. Hu, F. K. Hwang and J. K. Wang. A boundary problem for group testing. _SIAM Journal on Algebraic Discrete Methods_ *2* (1981), 81–87. #link("https://doi.org/10.1137/0602011")[doi:10.1137/0602011].

[2] M.-G. Leu. A note on the Hu–Hwang–Wang conjecture for group testing. _The ANZIAM Journal_ *49* (2008), 561–571. #link("https://doi.org/10.1017/S1446181108000175")[doi:10.1017/S1446181108000175].

[3] Yolanda101. #link("https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md#7-finite-certificates-at-the-boundary")[A weighted Kraft inequality for adaptive group testing]. Working paper, 10 December 2026, Section 7, revision `0529b29`.

[4] H. C. Jung. Two boundary cases of the Hu–Hwang–Wang conjecture in adaptive group testing. Preprint, version 1.0.3, 22 December 2026. #link("https://doi.org/10.5281/zenodo.25531922")[doi:10.5281/zenodo.25531922].

[5] P. Wu and Q. Peng. Individual testing below 2.984575d in adaptive group testing. Preprint, version 2.0.0, 12 December 2026. #link("https://doi.org/10.5281/zenodo.25121706")[doi:10.5281/zenodo.25121706].

[6] NickPlaysCrypto. #link("https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933")[Nine defectives among 27 items can be identified in 25 tests]. Research note prepared with Codex assistance, left-to-solve-biology pull request 933, 15 December 2026.

[7] C. D. Spergel. #link(repo+"/releases/tag/v1.4.0")[HHW decision trees, construction and checks, v1.4.0]. #link(repo)[github.com/cspergel/hhw-conjecture].

#meta[© 2026 Craig David Spergel, DO. Paper and both certificates licensed under #link("https://creativecommons.org/licenses/by/4.0/")[CC BY 4.0].]
