# After the first two positive answers

Unreviewed continuation of [ROOT §I](ROOT.md). No tilt, balance assumption or entropy transfer is used here. We obtain one constraint applying to all three root cases, then normalize the third query to at most 27 types. The list is necessary only. It does not eliminate the first counterexample.

## 1. Leave one triple intact

Adopt ROOT's notation for a first failing defective count $d+1$ and the reduced problem with $N=3d+2$ and budget $3d-1$. The earlier rows obey
$$M(k,3k)=M(k,3k+1)=3k-1,\qquad M(k,3k+2)=3k\quad(1\le k<d)$$
by [Leu's Theorem 3.4 and Lemmas 2.2–2.8](https://doi.org/10.1017/S1446181108000175). We can assume $d\ge3$. At $d=2$ a normalized first triple hit in eight items leaves $\binom82-\binom52=18$ states but only four remaining tests.

Write $H(k,n)$ for the height with one specified positive triple. Two useful facts are
$$H(k,3k+2)\ge 3k-1,\qquad H(k,3k)\le3k-2\quad(2\le k<d).$$
For the first, test the triple at the unconstrained root. On a miss individual testing takes at most $3k-2$ more, while the original optimum is $3k$. The lower bound also holds for $k=1$ by counting. For the second, test one triple member. On a hit the cost after this test is $M(k-1,3k-1)=3k-3$. On a miss a positive pair remains, of cost $1+M(k-1,3k-2)=3k-3$. For larger universes the lower bound persists by fixing extra items good.

Consider a prefix of $t$ tests deleting $g$ distinct goods. In the live items choose $r$ disjoint sets, one triple and $r-1$ singletons or pairs, with $j$ pairs. Require each positive pool to contain an entire chosen set. Impose that each chosen set contains a defective. For $2\le r\le d$ and $g\le2r-2$ we obtain
$$\boxed{t+j\le3r-3.}$$
Indeed fix the chosen singletons and contract the isolated pairs. The triple survives, with $k=d-r+1$ defectives in $N-g-r+1=3k+2r-g$ items. Thus $t+j+3k-1\le3d-1$. Replacing the triple by a pair would give $t+j\le3r-2$ by ROOT. That one lost test is decisive here.

## 2. All three openings

Normalize the first pool to a triple $C$. On a hit let $D$ be the second pool of size 3 or 4 as in ROOT. Suppose both hit. Irrespective of shape, choose a pair of $D$ outside $C$ and retain $C$. This forces
$$H(d-1,3d-1)=H(d-1,3d)=H(d-1,3d+1)=3d-4$$
by the pair contraction and monotonicity. In the disjoint size-four case one can also contract a pair of $C$ and retain the full positive four-set in the last entry, with the same height.

Let $Q$ be the third query. It cannot use a common item of $C,D$, since on a hit one defective would certify all three hits, violating ROOT §I. Now if $Q$ contains two members of $C$, use that pair to certify $C,Q$ and keep a triple of $D$. They are disjoint since common items were already excluded. On a hit this gives $t+j=4$ when the new bound allows only 3. Interchanging the roles of $C,D$ gives
$$|Q\cap C|\le1,\qquad |Q\cap D|\le1.$$
The restricted hit families above are nonempty since $d\ge3$.

If $C,D$ overlap, ROOT already requires $|Q|\ge3$. Otherwise, on a miss of size at most two, each earlier pool retains at least two members. If either retains three, the surviving triple and a pair in the other pool again violate the new bound. Thus a small query is possible only for disjoint triples and must take exactly one member of each.

## 3. A finite third-query menu

First cap $|Q|$ at five as in ROOT, keeping all incidences with $C,D$. After its miss individual testing suffices. For disjoint pools there are two further reductions. Each shrink keeps the old hit subtree by restriction. Each new miss must fit a budget of $3d-4$.

- If one triple loses a member and the other pool retains exactly three, reduce a larger query to four by removing outside items. Contract the surviving pair and keep the surviving triple. The cost is $1+H(d-1,3d-3)\le3d-4$.
- If both triples lose a member, shrink any size above three to three. On a miss the two isolated pairs cost $2+M(d-2,3d-3)=3d-4$. To see the identity put $k=d-1$. An optimal tree for $M(k,3k+1)=3k-1$ cannot start with a singleton because of the miss. Restrict its hit to a positive pair to get $2+M(k-1,3k)\le3k-1$. Monotonicity from $3(k-1)+2$ gives equality.

When the other pool retains four members the first reduction is unavailable. Replacing a positive four-set by a specified triple would restrict the family in the wrong direction for an upper bound. We keep the size-five case here.

In the table $(i,j)$ counts members of $Q$ taken from $C,D$. For two equal-size pools we can exchange them on the double-hit branch. Outside items are interchangeable.

| First two pool sizes and intersection | $(i,j)$ | Third sizes to keep |
|---|---|---|
| 3,3 overlap one | (0,0), (1,0), (1,1) | 3,4,5 |
| 3,3 disjoint | (0,0) | 3,4,5 |
| 3,3 disjoint | (1,0) | 3,4 |
| 3,3 disjoint | (1,1) | 2,3 |
| 3,4 disjoint | (0,0), (1,0), (0,1) | 3,4,5 |
| 3,4 disjoint | (1,1) | 3,4 |

These give $9+7+11=27$ types before any further exclusions, including the following conditional restrictions. [test_three.py](test_three.py) enumerates the sets with five outside representatives and checks the menu. It does not enumerate strategies.

## 4. Propagation to the next query

**A private item repeated.** If $Q$ hits and uses a member $x$ of $C$ outside $D$, then fixing $x$ defective and keeping a triple of $D$ saturates §1. The fourth query cannot contain $x$, since its hit would cost an additional test with the same certificates. A miss of size at most two cannot leave three live members of $D$ either. The same applies in reverse. Thus after a cross pair between disjoint triples, any fourth query of size at most two must again be a cross pair on unused members.

**A triangle.** For overlapping triples with common member $x$, suppose $Q$ hits and takes $y,z$ from the two private sides. Requiring at least two defectives among $x,y,z$ certifies all three hits. This restriction costs two contractions, so
$$M(d-2,3d)=3(d-2).$$
The lower bound comes from $3(d-2)+2$ and the upper bound from $3d-4$ remaining tests minus two contractions. Thus the row $d-2$ is flat from offset two through six. A fourth query cannot contain two triangle members, since a hit is then automatic on this restriction. Nor can it avoid the triangle with size at most four, since a miss still leaves at least $3(d-2)+2$ positions after the two contractions.

For the two contractions, first apply the first-touch argument of [DRAFT §1](DRAFT.md) to a symmetric isolated set in which at most one member may be good. If a longest path never tests the set, symmetry forces all its members defective at both terminal siblings. Add an exterior defective from the sibling to one assignment and drop one set member, obtaining a third candidate at the parent, impossible. The singleton-tree case is excluded by swapping with an exterior good. At each first touch permute the labels locally to include a designated member. Fix it defective and skip the test. For the triangle the two remaining items now form an isolated positive pair. This proof uses a positive good count, which holds in the stated applications.

**A cross-pair miss.** In the disjoint 3,3 case a third cross pair missing forces $2+M(d-2,3d-2)\le3d-4$, hence the row $d-2$ is flat through offset four. If that plateau fails, the size-two option is excluded.

None of these arguments forces a contradiction on every surviving branch. In particular, disjoint fresh queries need another mechanism.
