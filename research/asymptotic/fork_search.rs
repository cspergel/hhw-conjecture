//! See FREE_FORKS.md. Run python -B test_free_forks.py for the certificate.
use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};
type Mask = u32;
type Cost = i64;
const S: i64 = 1_000_000;
const Z: i64 = 509540;
const D: i128 = 10000;
const SCALE: i128 = 1_000_000_000_000_000_000_000_000;
const CAP: i64 = 6_000_000_000;
const N: usize = 12;
const M: usize = 4 * N + 1;
fn sq(x: i64) -> i64 {
    x.max(0).pow(2)
}
fn bits(mut a: Mask) -> impl Iterator<Item = Mask> {
    std::iter::from_fn(move || {
        if a == 0 {
            None
        } else {
            let b = a & a.wrapping_neg();
            a ^= b;
            Some(b)
        }
    })
}
#[derive(Clone, Copy, Debug, Eq, PartialEq, Hash, Ord, PartialOrd)]
struct State {
    d: Mask,
    s: Mask,
    h: [Mask; N],
    n: usize,
}
impl State {
    fn masks(&self) -> &[Mask] {
        &self.h[..self.n]
    }
    fn used(&self) -> Mask {
        self.masks().iter().fold(0, |a, b| a | b)
    }
    fn add(mut self, a: Mask) -> Self {
        self.h[self.n] = a;
        self.n += 1;
        self
    }
    fn clear(self, i: Mask) -> Self {
        let mut out = Self {
            d: self.d | (self.s & i),
            s: self.s & !i,
            h: [0; N],
            n: 0,
        };
        for &a in self.masks() {
            if a != i {
                out = out.add(a & !i)
            }
        }
        out
    }
}
struct Sym {
    maps: Vec<[Mask; 64]>,
    choices: Vec<Vec<usize>>,
}
impl Sym {
    fn new() -> Self {
        let mut maps = vec![];
        for rev in [0, 1] {
            for a in 0..3 {
                for b in 0..3 {
                    if b != a {
                        let col = [a, b, 3 - a - b];
                        let mut map = [0; 64];
                        for j in 1usize..64 {
                            let i = j.trailing_zeros() as usize;
                            map[j] = map[j & (j - 1)] | (1 << (((i / 3) ^ rev) * 3 + col[i % 3]));
                        }
                        maps.push(map);
                    }
                }
            }
        }
        let mut choices = vec![];
        for j in 0..4096 {
            let val = |m: &[Mask; 64]| (m[j / 64], m[j % 64]);
            let best = maps.iter().map(val).min().unwrap();
            choices.push((0..12).filter(|&k| val(&maps[k]) == best).collect());
        }
        Self { maps, choices }
    }
    fn canon(&self, k: State) -> State {
        let mut best = None;
        for &idx in &self.choices[(k.d * 64 + k.s) as usize] {
            let m = &self.maps[idx];
            let mut rows = [(0, 0, 0); N];
            for (j, &a) in k.masks().iter().enumerate() {
                rows[j] = (m[(a & 63) as usize], a.count_ones(), a & !63);
            }
            rows[..k.n].sort_unstable();
            let mut v = State {
                d: m[k.d as usize],
                s: m[k.s as usize],
                h: [0; N],
                n: k.n,
            };
            let mut cols = [0u32; 32];
            for (j, &(x, _, b)) in rows[..k.n].iter().enumerate() {
                v.h[j] = x;
                for i in bits(b) {
                    cols[i.trailing_zeros() as usize] |= 1 << j
                }
            }
            let mut n = 0;
            for j in 6..32 {
                if cols[j] > 0 {
                    cols[n] = cols[j];
                    n += 1
                }
            }
            cols[..n].sort_unstable();
            for (j, &col) in cols[..n].iter().enumerate() {
                for i in bits(col) {
                    v.h[i.trailing_zeros() as usize] |= 1 << (6 + j)
                }
            }
            best = Some(best.map_or(v, |b: State| b.min(v)));
        }
        best.unwrap()
    }
}
// Scaled floors of the core mass times q^j. Each assignment involves
// at most eleven rounded products. Sum over 32 assignments, then j<=48.
fn table(p: i128) -> Vec<[i128; M]> {
    let mut a = vec![[0; M]; 4096];
    for d in 0u32..64 {
        for s in 0u32..64 {
            if d & s != 0 {
                continue;
            }
            let row = &mut a[(64 * d + s) as usize];
            for g in 0u32..32 {
                let mut need = 0;
                for j in 0..6 {
                    if g & ((1 << (j / 3)) | (1 << (2 + j % 3))) == 0 {
                        need |= 1 << j
                    }
                }
                if need & d != 0 {
                    continue;
                }
                let mut v = SCALE;
                for _ in 0..(g.count_ones() + (s & need).count_ones()) {
                    v = v * p / D
                }
                for _ in 0..(5 - g.count_ones()) {
                    v = v * (D - p) / D
                }
                row[0] += v;
            }
            for j in 1..M {
                row[j] = row[j - 1] * (D - p) / D
            }
        }
    }
    a
}
struct Law {
    lo: i128,
    hi: i128,
    a: Vec<[i128; M]>,
    b: Vec<[i128; M]>,
}
impl Law {
    fn new(lo: i128, hi: i128) -> Self {
        Self {
            lo,
            hi,
            a: table(lo),
            b: table(hi),
        }
    }
    fn mass(&self, k: State) -> (i128, i128) {
        let mut l = 0;
        let mut u = 0;
        let mut union = [0u32; 1 << N];
        for j in 0usize..(1 << k.n) {
            if j > 0 {
                union[j] = union[j & (j - 1)] | k.h[j.trailing_zeros() as usize]
            }
            let b = union[j];
            let t = j.count_ones();
            let idx = (((k.d | (b & k.s)) * 64) + (k.s & !b)) as usize;
            let n = (t + b.count_ones()) as usize;
            if t % 2 == 0 {
                l += self.a[idx][n];
                u += self.b[idx][n]
            } else {
                l -= self.a[idx][n];
                u -= self.b[idx][n]
            }
        }
        let err = 400i128 << k.n;
        ((l - err).max(0), u + err)
    }
}
fn reserve(h: &[Mask]) -> usize {
    let mut m = 0;
    for (j, &a) in h.iter().enumerate() {
        if a < 64 {
            m |= 1 << j
        }
    }
    m
}
fn cover(h: &[Mask], m: usize, w: Cost) -> Cost {
    if m == 0 {
        return 0;
    }
    let a = h[m.trailing_zeros() as usize];
    let mut best = w + cover(h, m & (m - 1), w);
    if best > CAP {
        for i in bits(a) {
            let mut rest = m;
            for (j, &v) in h.iter().enumerate() {
                if v & i != 0 {
                    rest &= !(1 << j)
                }
            }
            best = best.min(CAP + cover(h, rest, w))
        }
    }
    best
}
struct Search {
    law: Law,
    sym: Sym,
    cut: Cost,
    w: Cost,
    pre: [Cost; 4],
    seen: HashMap<State, Cost>,
    queue: BinaryHeap<Reverse<(Cost, State)>>,
    bound: usize,
}
impl Search {
    fn new(lo: i128, hi: i128, cut: Cost, bound: usize) -> Self {
        let mut pre = [0; 4];
        for k in [2, 3] {
            let den = D.pow(k + 1) - (D - lo).pow(k + 1);
            let num = lo * D.pow(k);
            pre[k as usize] = sq((S as i128 * (D * D * den - (D - lo).pow(2) * (den - num))
                / (D * D * den)) as i64
                - Z);
        }
        Self {
            law: Law::new(lo, hi),
            sym: Sym::new(),
            cut,
            w: sq((D * S as i128 / (2 * D - lo)) as i64 - Z),
            pre,
            seen: HashMap::new(),
            queue: BinaryHeap::new(),
            bound,
        }
    }
    fn put(&mut self, k: State, mut c: Cost) {
        if c >= self.cut {
            return;
        }
        let mut v = State {
            h: [0; N],
            n: 0,
            ..k
        };
        for &a in k.masks() {
            if a.is_power_of_two() {
                if a < 64 {
                    if a & k.s == 0 {
                        return;
                    }
                } else if k.masks().iter().all(|&b| a == b || a & b == 0) {
                    let count = k.masks().iter().filter(|&&b| b == a).count();
                    if count == 1 {
                        c += self.w;
                        continue;
                    }
                    if count == 2 {
                        continue;
                    }
                }
            }
            v = v.add(a)
        }
        let h = v.masks();
        let mut r = cover(h, reserve(h), self.w);
        if c + r >= self.cut {
            return;
        }
        for (j, &a) in h.iter().enumerate() {
            if a & 63 != 0
                && a & v.s == 0
                && h.iter().enumerate().all(|(i, b)| j == i || a & b == 0)
            {
                r += self.pre[a.count_ones() as usize];
                if c + r >= self.cut {
                    return;
                }
            }
        }
        let key = self.sym.canon(v);
        let old = self.seen.entry(key).or_insert(self.cut);
        if c < *old {
            *old = c;
            self.queue.push(Reverse((c, key)))
        }
    }
    fn hit(&mut self, v: State, c: Cost, l: i128, u: i128) {
        let (a, b) = self.law.mass(v);
        let low = (a * S as i128 / u) as i64;
        let high = if l <= b {
            S
        } else {
            ((b * S as i128 + l - 1) / l) as i64
        };
        self.put(v, c + sq((low - Z).max(Z - high)))
    }
    fn run(&mut self, limit: usize) {
        for d in [0, 3, 9] {
            self.put(
                State {
                    d,
                    s: 0,
                    h: [0; N],
                    n: 0,
                },
                0,
            )
        }
        let mut peak = 0;
        let mut mark = 250000;
        while let Some(Reverse((c, k))) = self.queue.pop() {
            if self.seen[&k] != c {
                continue;
            }
            peak = peak.max(k.n);
            if self.seen.len() >= mark {
                println!("progress {} peak {} cost {}", self.seen.len(), peak, c);
                mark += 250000
            }
            assert!(
                self.seen.len() <= limit && k.n < N && !(k.d == 63 && k.n == 0),
                "inconclusive {} {} {:?}",
                self.seen.len(),
                c,
                k
            );
            let (l, u) = self.law.mass(k);
            let used = k.used();
            let mut prob = [self.law.lo as i64 * 100; 32];
            for i in bits(k.s | used) {
                let v = k.clear(i);
                let mut b = self.law.mass(v).1;
                for _ in v.n..k.n {
                    b = (b * self.law.hi + D - 1) / D
                }
                let top = b * (D - self.law.lo);
                let x = if top >= D * l {
                    0
                } else {
                    S - ((top * (S as i128) + D * l - 1) / (D * l)) as i64
                };
                let j = i.trailing_zeros() as usize;
                prob[j] = prob[j].max(x);
                if i & (k.s | !63) != 0 {
                    self.put(v, c + sq(x - Z).min(CAP))
                }
            }
            for i in bits(63 & !(k.d | k.s)) {
                if i & used == 0 {
                    self.hit(State { d: k.d | i, ..k }, c, l, u)
                }
                self.hit(State { s: k.s | i, ..k }, c, l, u)
            }
            if k.n == self.bound {
                continue;
            }
            let fresh = 1u32 << 32u32.saturating_sub((used | 63).leading_zeros());
            let rem = self.cut - c - cover(k.masks(), reserve(k.masks()), self.w);
            for size in 1..=3 {
                let mut allowed = 0;
                for i in bits((63 & !k.d) | (used & !63)) {
                    let q = D - self.law.lo;
                    let den = D.pow(size);
                    let x = prob[i.trailing_zeros() as usize];
                    let lower = S - (((S - x) as i128 * q.pow(size) + den - 1) / den) as i64;
                    if sq(lower - Z) >= rem || (size >= 2 && k.masks().contains(&i)) {
                        continue;
                    }
                    allowed |= i
                }
                for i in bits(allowed & 63) {
                    if size == 1 {
                        if k.s & i != 0 {
                            self.hit(k.add(i), c, l, u)
                        }
                        continue;
                    }
                    self.hit(
                        k.add(i | fresh | if size == 3 { fresh << 1 } else { 0 }),
                        c,
                        l,
                        u,
                    );
                    for j in bits(allowed & !(2 * i - 1)) {
                        self.hit(k.add(i | j | if size == 3 { fresh } else { 0 }), c, l, u);
                        if size == 3 {
                            for t in bits(allowed & !(2 * j - 1)) {
                                self.hit(k.add(i | j | t), c, l, u)
                            }
                        }
                    }
                }
            }
        }
        println!(
            "{} {} {} states {} peak {}",
            if self.bound == N { "PASS" } else { "BOUNDED" },
            self.law.lo,
            self.law.hi,
            self.seen.len(),
            peak
        )
    }
}
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let arg = |i: usize| a[i].parse::<i64>().unwrap();
    let (lo, hi) = (arg(1) as i128, arg(2) as i128);
    assert!(1640 <= lo && lo <= hi && hi <= 1842);
    if a[3] == "mass" {
        use std::io::BufRead;
        let law = Law::new(lo, hi);
        for line in std::io::stdin().lock().lines() {
            let row: Vec<Mask> = line
                .unwrap()
                .split_whitespace()
                .map(|v| v.parse().unwrap())
                .collect();
            let mut k = State {
                d: row[0],
                s: row[1],
                n: 0,
                h: [0; N],
            };
            for &m in &row[2..] {
                k = k.add(m)
            }
            let (l, u) = law.mass(k);
            println!("{} {}", l, u)
        }
        return;
    }
    let bound = if a[4] == "full" {
        N
    } else {
        let n = arg(4) as usize;
        assert!(n < N);
        n
    };
    assert!(arg(3) > 0 && arg(3) <= 15000000000 && arg(5) > 0);
    Search::new(lo, hi, arg(3), bound).run(arg(5) as usize);
}
