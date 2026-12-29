# Exact cost of the three-path comparison

Unreviewed AI-assisted research draft. In the local calculation
of [Partner limit](PARTNER_LIMIT.md) the necessary loss in bits
is between .012286351 and .012286352. This does not concern
the height of an optimal tree.

Use its symbols. Outside 1/8 <= z <= 1/4 the earlier factor
.992/1.00014 or the tail rule already suffices. Inside, mix
the miss with either direct assignment or projection on a hit.
The following factors are achievable respectively.

    f = 2M U / (B U + A M(1-z))
    g = 4V / (2M B + A(1-2z))

Indeed give the hit reference probability f A/(2U) or
g A/(4V). These lie in [0,1] since B/A>.32>z and
M B/A>z. Substitution gives equality for every exterior
ratio. The common value at the positive root r of
3z^2+5z-1=0 suffices throughout.

Here are derivative details using z times logarithmic
derivatives. On this interval .32<B/A<.36 by the exponents.
Up to r<.181 the numerator of f has derivative in this
convention z/M+z(3+2z)/U < .34. In the denominator the
two terms have derivatives at least .42 and
.35-2z^2/(1-z^2)>.28. The first term is larger since
.32 U>1. Thus f decreases. Above r>.18 the denominator
derivative of g minus its numerator derivative has sign

    2M(B/A)(.42-z/M)+(.35-2z/M)(1-2z)-2z,

negative since 2.5(.36)(.268)+.046-.36<0. Thus g increases.

At r the exterior ratio w=M(1-r)/U=(1-2r)/(2M) equalizes
all three outputs. Hence no mixture beats the common
factor. Such w is approached by the trees in Partner limit.
Indeed 0<w-r<1. Take n neighbors each with k leaves,
so the product P is [r/(r+(r/M)^k)]^n. Take n nearest
to log(w-r) divided by the log of the bracket. The bracket
tends to one from below and P tends to w-r. Use continuity
of the largest of the three normalized outputs.

Run python -B -m unittest test_partner_exact test_partner_limit.
The new test isolates r and bounds log2 f there using the
earlier power and log tolerances.
