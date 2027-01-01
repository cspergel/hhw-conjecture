# An entropy surplus for disjoint positive blocks of any size

Unreviewed research draft. This builds on [Fresh pools](FRESH_POOLS.md) and [Pending](PENDING.md). The result applies to arbitrary subsequent adaptive OR queries. It does not force the initial configuration.

## Statement

Take disjoint positive blocks of sizes $j_i\ge2$ and any free labels, n labels in total. Require exactly d defectives. Let N be the positive number of possible assignments. Under independent Bernoulli p labels conditioned on all block hits, let $\rho$ be the probability of weight d. For $.17\le p\le .30$ every identifying tree has height

$$H\ge\log_2 N+\sum_i c_{j_i}-2\log_2(1/\rho),\qquad
 c_j=.0041(20/41)^{j-2}.$$

Thus a triple contributes .002 bits, even if its first test is padded to give a perfectly balanced split. At integer mean d the last penalty is at most $2\log_2(n+1)$.

## Proof

Logs are base two. Use the uniform law on the N inputs as the true law. Start a reference measure with the block-conditioned product law before fixing the weight. Initially all blocks are pending. At each true history its reference measure contains every true candidate with its original mass. After normalization, pending blocks are independent of each other and of the exterior, with their original Bernoulli parameter conditioned on positivity. The exterior may have arbitrary dependencies.

Let k count pending blocks met by a test. For $k<12$ restrict the measure to the actual answer. Move all touched blocks to the exterior, except that on a miss keep each residual block of size at least two pending. Indeed a miss fixes all tested bits zero separately, so the residual block laws still factor. Fixed bits are exterior. For $k\ge12$ ignore a hit entirely, retaining the pending list and measure. On a miss restrict to the miss and retire all touched blocks. Untouched pending blocks always persist.

Let u be the two true answer probabilities and r the two ratios of child reference mass to parent mass. For wide contacts the hit ratio is one, so r need not sum to one. Let T be the sum of credits of the k touched blocks. We prove

$$1-h_2(u)+2\sum_a u_a\log(u_a/r_a)
\ \ge\ \mathbb E_u[\text{drop in pending credit}].$$

Zero true terms are omitted. For ordinary contacts the left side is nonnegative and at least $4(r_{\rm hit}-1/2)^2/(3\ln 2)$, by binary Pinsker applied to both divergences and minimizing the quadratic in the true hit probability. Binary Pinsker follows by differentiating twice in the first probability, since $1/[x(1-x)]\ge4$. This covers k zero.

* For $1\le k\le11$ suppose every block retains at least two unqueried members. On a miss, retained credit is at least $2.05T$. With true miss probability w it suffices that $1-h_2(w)+2.05Tw\ge T$. Its minimum on the left is $1-\log(1+2^{-2.05T})$, at least $2.05T/2-(\ln2)(2.05T)^2/8$ by the second derivative bound. This suffices for $T\le .0451$.
* Otherwise for an ordinary nonempty contact some block has at most one unqueried member. Its conditional miss probability is at most $q^{j-1}/(1+q+\cdots+q^{j-1})\le q/(1+q)$ with $q=1-p$. Each other touched block misses with probability at most .83. Hence the reference hit is at least $1-(83/183)(.83)^{k-1}$. For k equal to 1, 2 through 7, or 8 through 11, substitute the first k of each range into the Pinsker bound. It pays .0041 times the largest k in the range, hence all of T.
* For $k\ge12$, the miss ratio is at most $.83^k$. Only a miss retires blocks. After subtracting $.0041kw$ the left side is at least

$$1-3\log(1+(.83^2\,2^{.0041})^{k/3})>0.$$

This follows by minimizing $1-3h_2(w)-w\log(.83^{2k}2^{.0041k})$. Check positivity at 12 and use monotonicity.

Sum in expectation. Answer entropies sum to $\log N$ by identification. The log ratios telescope to the expected log of $(1/N)/R$, where R is the reference mass at the true leaf. Even if some hits were ignored, the true word has reference mass $\rho/N$. In a pending block every particular word has probability at most .83, by any zero bit or, for all ones, by $p^{j-1}$. With b blocks pending at the leaf this gives $\rho/N\le R(.83)^b$. Thus the expected log ratio is at most $\log(1/\rho)-\mathbb E[b]\log(1/.83)$. Twice this terminal deduction covers all remaining credit. Expected depth is bounded by height, proving the result.

## Centering the weight

The weight law is a convolution of binomials truncated below one for positive blocks and ordinary Bernoulli laws for free bits. These sequences are log-concave with interval support by adjacent ratios. Convolution preserves this property. Indeed the upper triangular Toeplitz matrices with entries $a_{j-i}$ have nonnegative order-two minors by the ratios and interval support. Matrix multiplication convolves the sequences and Cauchy-Binet preserves nonnegative minors of order two. Use indices 0 through n. Thus for weight probabilities $a_j$, linear interpolation of $\log a_j$ on the support is concave. At integer mean d, Jensen gives $\log a_d\ge\sum a_j\log a_j\ge-\log(n+1)$.

## A restricted opening at 3d

Suppose the first d tests are disjoint triples on 3d labels on all paths, with $d\ge20$. Put $p_*=1-2^{-1/3}$, $x_*=p_* /(1-p_*)$. Choose $t$ nearest $d/(6p_*)$. Force t hits and the remaining misses. This is feasible since $t\le d\le3t$ and works even with adaptive selection of the partition.

Choose p so the mean of the t positive triple weights is d in total. This exists in $[.17,.30]$ since $.782<t/d<.834$ and the mean per block is $1/(1-p+p^2/3)$. Write $y=\log(p/(1-p))$ and $y_*=\log x_*$. Then

$$\log N=\log\rho+F(y),\quad F(y)=t\log((1+2^y)^3-1)-dy.$$

This log sum of exponentials minus a linear function is convex (second derivative is a nonnegative multiple of a variance). At $y_*$ its value is $-dy_*$ and its derivative is $6p_*t-d$, of magnitude at most $3p_*<1$. Since $|y-y_*|<1$, the tangent gives $F(y)\ge-dy_*-1$. Including the d opening tests gives

$$H\ge (1-\log x_*+.002/(6p_*))d-3\log(3d+1)-1.001.$$

The coefficient is approximately 2.94547039. For comparison, the opening tests plus rounded information bound on **every** such transcript are at most $(1-\log x_*)d+1$, coefficient about 2.94385462, by evaluating the generating polynomial at $x_*$. This strictly improves the asymptotic rate obtainable from that count alone. There is still a linear gap to 3d, and the disjoint opening is an extra assumption.

Run `python -B -m unittest test_block_gain` for numerical and finite checks. These checks do not certify the general proof.
