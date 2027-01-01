# Branching on disjoint triples

Unreviewed research draft. This upgrades [Constant error](MATCHING_GAIN.md) from one path to a family of paths. The asymptotic conjecture remains open.

## An embedded decision tree

Suppose a tree identifies d defectives among 3d items in at most $3d-S$ tests. There is an absolute constant C such that the following game can be played inside it until the score reaches $2S-C$.

* Follow a prescribed path to a test that, after removing only items in earlier negative tests, has exactly three items. The player may demand either answer. A miss adds one to the score. A hit adds three.
* Repeat, always using a triple disjoint from every previous selected triple on this path. The intervening tests have prescribed feasible responses. The player need not announce future choices.

Thus there is a subdivision of a full binary tree of depth at least $\max(0,\lfloor(2S-C)/3\rfloor)$. The disjointness is pathwise. Actual pools may include already excluded goods. There is no claim of disjointness between different branches.

More generally, the player may also veto items for future selections. Each newly vetoed item adds one to the score. This allows a fixed forbidden set or adaptive vetoes before each round. Without vetoes put z in (0,1) such that $z+z^3=1$. The number of distinct feasible prefixes at first crossing is at least $z^{-(2S-C)}$ for positive budget. Indeed assign branch probabilities z and $z^3$. Each crossing prefix has probability at most $z^{2S-C}$ and the probabilities sum to one. This distribution concerns selected paths, not uniform defective sets.

## Proof

Use [Forcing triple misses](TRIPLE_MISSES.md), including its stops, forced answers, controlled hits and repairs. In its notation M here counts **all** reduced triple misses, including skipped ones. With L elapsed tests, i fixed defectives, t live rows and z' goods fixed, set

$$A=3i+2t-L,\quad B=i+z'-L,\quad H=B-M/2,\quad \Phi=u+v/2$$

where u,v are counts of fours and triples. The threshold for a controlled hit stays $H\ge1$.

Modify only the final miss rule at width three, after every higher-priority rule has failed. If the triple meets a vetoed item or a previously selected triple, take the old miss. Otherwise offer the choice. For a hit add the **entire** positive triple as a row, leaving older rows unchanged. The three labels are free or private to distinct rows of size at least three. Degree stays at most two. The row uses one available witness slot just as an added four does. For a miss use the old update. Both branches preserve feasibility by the earlier witness argument.

The new hit changes $(A,B)$ by $(1,-1)$, so $A+B\le M$ and $H\le2$ persist. At the goods stop the earlier proof gives $S\le M/2+9$. At capacity $A-B=G$ for G remaining goods, hence $A\le G/2+M/2$.

Consider the suffix after the last controlled hit, or the entire path if absent. Initially $H\ge0$, so $A-\Phi\le M_{\rm start}/2$. Each offered hit raises $A-\Phi$ by half. A width-w miss lowers A by one and removes at most half a unit of $\Phi$ per missed label, since shared labels would have triggered another rule. Adding a four costs zero in this difference. A shared hit erases at most two units, a shrink at most one, and a repair erases a pair and at most one other row. The corresponding drops in A pay these amounts. A private pair fix does not change the difference. Thus at capacity

$$A\le\min(\Phi,G/2)+(M+h_{\rm tail})/2,$$

where $h_{\rm tail}$ counts offered hits in that suffix. The terminal estimate in [Constant error](MATCHING_GAIN.md) requires at least $t+\min(\Phi,G/2)-O(1)$ further tests. Since $3d-L-t=A$, at either stop $2S\le M+h_{\rm tail}+O(1)$.

Write m,h for selected misses and hits, and f for the number of distinct vetoes. Every skipped optional miss permanently removes a vetoed item or a member of a selected hit. Earlier missed items are already gone. At most two items in any selected hit can ever be missed because the entire prefix is feasible. Hence $M\le m+2h+f$. This proves the score guarantee, including the last step if the score crosses the threshold. A finite original tree and the feasibility of every move guarantee termination.

Run `python -B -m unittest test_branch_packing` for finite checks.
