// Independent lower bound for the optional single outside item.
// rustc -O -C overflow-checks=yes renew_fast.rs
type Set = [u128; 2];
const UNIT: u128 = 100000000;
const N: usize = 1 << 22;
struct Solver {
    filters: Vec<Set>,
    mass_table: Vec<[u64; 256]>,
    cache: Vec<(Set, u128, u8, bool)>,
    gain: [u128; 5002],
    calls: u64,
}
fn entropy_table() -> [u128; 5002] {
    // 1-H_2(y) = sum_{j>=1} (1-2y)^(2j)/((2j)(2j-1) ln(2)).
    let mut tab = [0; 5002];
    const M: u128 = 100000000000000;
    for i in 0..5000u128 {
        let mut power = M;
        let mut sum = 0;
        for j in 1..=256u128 {
            power = power * (5000 - i) * (5000 - i) / 25000000;
            sum += power / (2 * j * (2 * j - 1));
            if power == 0 {
                break;
            }
        }
        tab[i as usize] = sum * UNIT * 1000000 / (M * 693148);
    }
    tab
}
impl Solver {
    fn mass(&self, s: Set) -> u128 {
        let mut x = 0u64;
        for i in 0..2 {
            let mut w = s[i];
            while w != 0 {
                let j = (w.trailing_zeros() / 8) as usize;
                x += self.mass_table[16 * i + j][((w >> (8 * j)) & 255) as usize];
                w &= !(255u128 << (8 * j));
            }
        }
        x as u128
    }
    fn cost(&mut self, s: Set, k: u8, m: u128, budget: u128) -> u128 {
        if s[0].count_ones() + s[1].count_ones() <= 1 {
            return 0;
        }
        let goal = budget.min(m * 40000000);
        let h1 = s[0].wrapping_mul(0xd6e8feb86659fd93a9f45a0b3fcf72cb);
        let h2 = s[1].wrapping_mul(0x8538ecb5bd456ea342a21498dabfc221);
        let slot = ((h1 ^ h2 ^ h1.rotate_left(51) ^ h2.rotate_left(37)) as usize
            ^ (k as usize * 56387))
            & (N - 1);
        let (prev, value, num, exact) = self.cache[slot];
        if prev == s && num == k && (exact || value >= goal) {
            return value.min(goal);
        }
        self.calls += 1;
        let mut best = goal;
        if k > 0 && s.contains(&0) {
            let child = [s[0] | s[1]; 2];
            let a = self.mass(child);
            let q = self.cost(child, k - 1, a, (a * goal + m - 1) / m);
            best = best.min(q * m / a);
        }
        let mut splits = Vec::new();
        for f in &self.filters {
            let h = [s[0] & f[0], s[1] & f[1]];
            if h == s || h == [0, 0] {
                continue;
            }
            let n = self.mass(h);
            let g = m * self.gain[(n.min(m - n) * 10000 / m) as usize + 2];
            if g < best {
                splits.push((g, h, n));
            }
        }
        splits.sort_unstable();
        splits.dedup();
        for (g, h, n) in splits {
            if g >= best {
                break;
            }
            let w = [s[0] ^ h[0], s[1] ^ h[1]];
            let (a, b, z) = if n >= m - n { (h, w, n) } else { (w, h, m - n) };
            let cost = g + self.cost(a, k, z, best - g);
            if cost < best {
                best = best.min(cost + self.cost(b, k, m - z, best - cost));
            }
        }
        self.cache[slot] = (s, best, k, best < goal);
        best
    }
}
fn run(clauses: &[u16], live: u16, target: u128) -> u128 {
    let words: Vec<_> = (0..256u16)
        .filter(|w| w & !live == 0 && clauses.iter().all(|a| w & a != 0))
        .collect();
    assert!(words.len() < 128);
    let root = [(1u128 << words.len()) - 1, 0];
    let mut filters = vec![];
    for mask in 1..512 {
        if mask & !(live | 256) != 0 {
            continue;
        }
        let mut pass = 0;
        for (i, w) in words.iter().enumerate() {
            if mask & w == 0 {
                pass |= 1u128 << i;
            }
        }
        if pass != 0 {
            filters.push([pass, if mask & 256 == 0 { pass } else { 0 }]);
        }
    }
    let mut table = vec![[0u64; 256]; 32];
    for (i, w) in words.iter().enumerate() {
        for j in 0..2 {
            let mut a = 100000000000000u128;
            for b in (0..9).map(|i| 1u16 << i) {
                if b & (live | 256) == 0 {
                    continue;
                }
                let p = if b & 392 != 0 { 190983 } else { 190648 };
                let t = if (w | ((j as u16) << 8)) & b != 0 {
                    p
                } else {
                    1000000 - p
                };
                a = a * t / 1000000;
            }
            assert!(a > 30000000);
            for v in 0..256 {
                if v & (1 << (i % 8)) != 0 {
                    table[j * 16 + i / 8][v] += a as u64;
                }
            }
        }
    }
    let mut s = Solver {
        filters,
        mass_table: table,
        cache: vec![([0, 0], 0, 0, false); N],
        gain: entropy_table(),
        calls: 0,
    };
    let m = s.mass(root);
    let result = s.cost(root, 1, m, m * target);
    let floor = result * 9998 * 1000000000 / (10000 * UNIT * m);
    println!(
        "{} core words, {} evaluations, lower bound {} billionths",
        words.len(),
        s.calls,
        floor
    );
    floor
}
fn main() {
    assert!(run(&[5, 9, 80, 144, 68], 221, 10000000) >= 99980000);
    assert!(run(&[7, 9, 112, 144, 34], 255, 9000000) >= 89980000);
}
