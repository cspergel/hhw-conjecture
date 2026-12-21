# Charging comparison error against local surplus

Unreviewed refinement of [OMIT](OMIT.md), using the same rolling process and assumptions. This note replaces the comparison-error estimate and the wide-query threshold. It uses the pair-at-a-time second-return rule in BATCH §4 throughout. It does not use the private groups of three in JOINT §7.

**Claim.** On entry to a nonopening real query, count distinct touched registrations as in OMIT. Give each one weight $.2928$, increased to $.44116$ for a state-0 registration testing an originally probed member with a live opposite mask. If there is a choice of such members, select one by history. Use the omission rule if the total weight is at least $16.53$. Equivalently for the two uniform cases it suffices to have

- 38 qualifying first returns, or
- 57 arbitrary registrations, including mixed and third-member contacts.

On a hit keep the registrations and omit the clause only in the comparison laws. On a miss retire the touched registrations. Do this before any private split. Keep the other rules from OMIT, including its treatment of later exceptions. With $E$ the expected sum of ordinary exception prices outside the omission rule,
$$
\mathrm{height}\ \ge H(P)+.0877766\,T-E-o(T).
$$
This trades some of OMIT's coefficient for more permitted queries. The remaining excess over $-\log_2(2(1-q^3))$ is about $.0000172$ per opening. It is not a global lower bound at the conjectured ratio.

## 1. Twenty-five comparison laws

Color ordinary groups for separate inspection as in OMIT §2. A current state-0 triple has never had its own bits recorded in any copy. It has two opening masks, each capable of conflicting with at most two earlier inspection colors. A state-1 pair can itself have one earlier inspection and has one remaining mask with at most two conflicting colors. An earlier inspection of a position as a mask does not record its bit. Only actually examined triples are recorded.

Thus $k$ first and $j$ second registrations exclude at most $4k+3j$ colors. For a shared-mask private pair include the third witness in $j$. For BATCH §5 with six first returns, the two extra state-0 witnesses used for the eightfold mask flip have never been inspected and need no new mask flips. Indeed fixing their other masks still gives the $1/g$ factor per appearance of the common mask by the triple likelihood table, even if an earlier record fixed another mask zero. Neither witness has a prior recorded member. Only the six selected triples' masks need protection. For any other use of BATCH §5 require its stated condition to hold under the actual conflict-free comparison copies. The maximum number of excluded colors is 24.

For each wide query, one remaining member of every unrecorded component misses with probability at most $q$ conditional on the exterior. At most one copy has inspected the component itself, giving average negative log miss at least $.305(24/25)=.2928$ per registration. For a qualifying first return the component itself has never been inspected. In at most two colors the opposite mask was recorded. In all others we obtain the improved bound $t$ of JOINT §3. To see the simultaneous bound, first require all selected tested-side masks one, which is necessary for those tested members to miss. Average the other components' uniform $q$ bounds conditional on the exterior by factoring out these constants before averaging the selected components. Among the selected components, a previous miss sharing an opposite mask leaves its net likelihood ratio at least $\nu/(qg)>1$. The current component contributes $1/g$, and masks fixed one meet the bound automatically. Thus the sequential miss bounds multiply, even for overlapping masks. In the two possibly conflicting colors use $q$ instead. Since $-\log_2 t>.453$, this gives $(23(.453)+2(.305))/25=.44116$ per qualifying registration.

Writing $W$ for the sum of weights, the divergence balance of OMIT (2) now reads
$$R_o+R_t\le D+\mathbb E\sum_{\rm wide}(h(y)-Wy).$$
Here $R_o,R_t$ are the average ordinary and terminal divergences over the 25 copies. The terminal argument of OMIT still works with $.2928$ per pending registration.

## 2. Transfer without a global entropy error

Each ordinary comparison uses a supporting tangent of $f=1-h$. Write its linearized surplus as a constant plus a statistic $U$ of the inspected data. Suppose its reference mean including the constant is at least $\gamma$ and its range has length at most $w_0$. With $D_g$ the conditional divergence in bits of the actual group data from the corresponding mixed reference law of OMIT §3, the actual surplus is at least
$$
\gamma-w_0\sqrt{(\ln 2)D_g/2}
\ \ge\ \gamma-\frac{(\ln 2)w_0^2}{8F}-F D_g,\qquad F=2600.
$$
This is Pinsker followed by completing the square. It applies after mixing over the extra inspection records with actual weights. The tangent is fixed by the common history. Summing the $F D_g$ costs at most $A R_o$ with $A=25F=65000$. A singleton first return pays directly by $B(b)>a$ and nonnegative hit credit. A singleton second return pays by $M\subseteq Z$ and $B(L)$. Neither needs transfer. Actual-law private tests also need no transfer.

### How the finite checks are obtained

[The checker](test_local.py) computes the following comparisons by substitution using the previous notes. Run python -B test_local.py to print the margins and the break-even values of $F$. These are numerical checks, not formal proofs of the earlier analytic lemmas.

- In JOINT and FIRST write $G$ for the random credit whose expectation is bounded below by $d+sy$. Take the tangent at the minimizer of $f(y)+(kb+s)y$. Then $U=G-s{\bf1}_M$ and $\gamma=d+B(kb+s)-ka-jb$. On a miss $G=j\lambda$ exactly because all second returns have joint zero and all first hit credits vanish. On a hit $G$ lies between zero and $(k+j)\lambda$. Thus $w_0\le(k+j)\lambda+\max(0,s-j\lambda)$. For FIRST cap $s$ at 3, which only weakens its lower bound. For the JOINT hinge rows choose the slope cancelling the derivative at the hinge.
- For a BATCH second pair with labels $L,J$ the miss credit is exactly $L+J$. With the BATCH lower supporting slope $s$, the range length is at most $\max(L+J,s)$. For different masks use the private estimate even on an ordinary pair. For shared masks use $s=\epsilon-f'(w^2 S_{2+\epsilon})$ where $\epsilon$ indicates private inspection and $w$ is the pair constant in BATCH.
- For the BATCH §5 private six use the tangent there. On hits the statistic lies in $[0,6\lambda]$, on misses in $[\sigma-6(2.24-\lambda),\sigma]$. Its range length is at most $6(2.24)-\sigma$. Use the conservative reference margin $.0032-.005(.569)$.

All checked rows have $\gamma\ge(\ln 2)w_0^2/(8F)$ except the following. The last column upper bounds the shortfall per group.

| Group | Reference margin at least | Extra cost |
|---|---:|---:|
| Two distinct masks, both labels 2.24 | .001785 | .00038 |
| Ordinary shared mask, both labels 2.24 | .0002978 | .00038 |
| Private six using BATCH §5 | .000355 | .00495 |

Each registration can occur in at most one first group and at most one second group. The expected number registered is $((1-x)/2+o(1))T$ by the two real opening rates, with $(1-x)/2<.263$. Hence these three rows together cost at most
$$
.263(.00495/6+.00038/2)T+o(T)=.000266945T+o(T).
$$
This counts both stages even if a registration incurs both costs. The terminal losses fit inside $A R_t$.

## 3. Width calculation

As in OMIT §4, a wide query of size $k$ contributes at least
$$
1-(A+1)h(y)+(AW-.723k)y
\ \ge\ 1-(A+1)\log_2(1+2^{-(AW-.723k)/(A+1)}).
$$
Since $k\le W/.2928$, this is positive for $W\ge16.53$. Subtracting the extra local costs from $.0880436$ and discarding the wide surpluses proves the displayed estimate up to $AD=o(T)$ and the inherited lower-order errors.

The unresolved pure first-return widths with live masks are now among 6 through 37. The calculation does not exclude frequent smaller mixed contacts, guarantee the opening hypotheses, or bound finite losses at the endpoint.
