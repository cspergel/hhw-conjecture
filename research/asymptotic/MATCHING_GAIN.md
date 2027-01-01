# Constant error in the triple-miss bound

Unreviewed research draft. The asymptotic question remains open.

In [Forcing triple misses](TRIPLE_MISSES.md) replace the conclusion by

$$S\le m/2+O(1).$$

At the capacity stop after isolated pair projections, let r be the size of any maximal matching in the graph on remaining rows, adjacent when they share a label. With v triples and u fours one can subtract $(v+r)/128$ on the right. At the goods stop use zero for this bonus. The constant is absolute but has not been optimized.

Use the earlier notation $h=u+v$, $\Phi=u+v/2$ and $n=h+G$. It suffices to improve the count of satisfying h-sets to

$$\log_2 a_h\ge h+\min(\Phi,G/2)+(v+r)/128-O(1).$$

If $h\ge34r$, choose one common witness for each matched pair. These witnesses are distinct and absent from unmatched rows by degree two. Maximality makes the unmatched rows mutually disjoint. Put two defectives on each of r chosen unmatched rows and one on each other unmatched row. There are h defectives in total. All choices on unmatched rows can be read back. Each doubled row has at least as many choices as a single. Hence

$$a_h\ge 4^u3^v\binom{h-2r}{r}/16^r\ge 4^u3^v2^r.$$

For positive r use the product bound $\binom Nr\ge(N/r)^r$. For zero r there is no loss. This suffices since $3/\sqrt8>2^{1/128}$.

Otherwise $h<34r$. Discard free labels down to $n'=\min(n,4h)$, possible since there are at most 4h incidences. This preserves the target minimum since $3h\ge2\Phi$. Apply the earlier exact-layer proof here, with extraction loss $O(\sqrt h\log(h+2))$ and $1/3\le q<1$.

* For $q\le9/10$ the product estimate there earns at least $h/80$ extra bits. At the lower endpoint $G=\Phi$ the respective factors 3 and $12/5$ beat $2^{3/2}$ and $2^{5/4}$ by a factor exceeding $2^{1/80}$. At the upper endpoint $G=2\Phi$ use $q^{-2}+q^{-1}+1+q\ge100/81+3$ and $q^{-1}+1+q\ge3$. The same interpolation applies.
* For $q>9/10$, group the two hit events of each matched pair before applying positive association. For sizes a,b sharing j labels the ratio to the product of individual probabilities is

$$1+\frac{q^{a+b-j}(1-q^j)}{(1-q^a)(1-q^b)}
\ge1+\frac{q^7}{16(1-q)}>2^{9/25}.$$

Thus in the second case the gain is at least $9r/25$ bits. The first case gives at least $(v+r)/120$ since $r\le h/2$. The second gives more than $9(v+r)/875$ since $v+r<35r$. Both leave a fixed positive multiple of h beyond $(v+r)/128$ (in the second case use $r>h/34$). This absorbs the extraction loss up to an absolute constant. The response rules and path argument are unchanged.

In particular a tree with at most b width-three misses on each path can save at most $b/2+O(1)$ compared with 3d, independently of d. This does not bound b in unrestricted trees.

Run `python -B -m unittest test_block_gain` for arithmetic and finite checks.
