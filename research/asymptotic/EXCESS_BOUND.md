# Bounding the total excess of disjoint positive pools

Unreviewed AI-assisted research draft. This improves the exponential
dependence in [Two base defectives, section 5](TWO_BASE.md).
It does not exclude the linear excess in [Records](RECORDS.md).

Let k>=1, g>=0, n=k+g. Put F(k,g)=M(k,n). A tight list of q>=1
disjoint pools of sizes r_i>=3 has optimal height F(k,g)+q on
n+q items with exactly k+q defectives and all q pools known
positive. Put E=sum_i(r_i-2), B_k=k! (4/k)^k. Then

    E <= max(20, 6k, 2(k+1)B_k) = O(k^(3/2) (4/e)^k).

At fixed k for all sufficiently large n, E<=floor(2B_k-2).
One may use the smaller of B_k and the earlier R_k when k>=2.

## 1. Batch size

If g>=k choose the largest power of two m<=g/k, including m=1.
Test m labels, removing m goods on a miss and finding a defective
by halving on a hit. Ignore extra information after removing that
defective. When fewer than m goods remain, select a guaranteed
positive group of size m, padding with known goods if necessary.
With x=g/(km) in [1,2), this gives

    F(k,g) <= k(1+log2 m)+floor(g/m),
    2^F(k,g) / binom(n,k) <= k! (2 * 2^x / (kx))^k <= B_k.

Use binom(n,k)>=g^k/k! and the chord bound 2^x<=2x.

## 2. Counting designations

Designate one defective in each pool uniformly and independently,
then choose k more labels uniformly among the remaining n.
Let A_i count extra defectives in pool i. Every legal assignment
has exactly product_i(1+A_i) designations. Dividing the assignment
count by 2^q binom(n,k) therefore gives exactly

    product_i(r_i/2) times the expectation of product_i 1/(1+A_i).

The integrand is jointly convex since its log is convex. With
p=k/n, the means are p(r_i-1). By Jensen and the leaf bound,
for n>=6k we get

    B_k >= product_i f(r_i),    f(r)=r/[2(1+p(r-1))].

The derivative of log f is (1-p)/(r(1+p(r-1))), positive and
decreasing. Thus moving a unit from a smaller size above three
to a larger size only decreases the product. Concentrate all
excess beyond triples in one pool of size E-q+3. Since r_i-1<=n
and f(3)>=9/8,

    2(k+1)B_k >= (E-q+3)(9/8)^(q-1).

The right side is log concave in q on [1,E]. For E>=20 its
minimum is E+2 at q=1, since 3(9/8)^(E-1)>=E+2 at 20 and the
left side grows faster thereafter. This proves the uniform bound
using E<=n-q for n<6k and Stirling's formula. At fixed k finitely
many lists remain. Along any recurring list let n tend to infinity
to obtain B_k>=product_i(r_i/2)>=1+E/2, as claimed.

## 3. A limitation of charging each ordered search separately

Consider one binary prefix code for the number j>=0 of goods
before the next defective, valid on the whole nonnegative axis.
Suppose the length is charged at most a+bj with b>0. For each
m=2^l, l a nonnegative integer, necessarily

    a+bm >= l+2.

Indeed otherwise with t=bm Kraft's sum is at least

    sum_{j>=0} 2^(-floor(a+bj))
      >= integral_0^infinity 2^(-floor(a+bx)) dx
       > (1/(4t)) integral_(-t)^infinity 2^(-floor(u)) du.

The strict inequality follows by substituting u=a+bx-l-2.
The last integral is at least 4t. It starts at 2 for t=0,
has slopes 2 then 4 on the first two unit intervals and slopes
at least 8 thereafter. This contradicts Kraft's inequality.

Thus for g=km the affine charge ka+bg is at least k(l+2).
Testing successive m-blocks and bisecting the first positive
block attains the charge with a=l+1, b=1/m. As k grows with
m/k^2 tending to infinity, binom(k+km,k) is asymptotic to
(km)^k/k! by the product formula, so the best such charged
ratio is asymptotic to B_k. This is a barrier for this particular
upper-bound calculation. It gives no lower bound on optimal OR
height. Finite horizons, state-dependent codes and reusing
partial information are outside the argument.

Run python -B -m unittest test_records. The tests compare the
Jensen bound to exact inclusion-exclusion for up to four pools
of sizes 3 through 8 with 0, 1 or 7 outside labels, and check
the batch inequality through k=50, k<=g<=1000.
