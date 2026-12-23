// Unreviewed bounded exclusions for EDGE_HIT.md. clang++ -O3 -std=c++17
#ifdef NDEBUG
#error This research test needs assertions
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using V = vector<int>;
using U = uint64_t;
int pc(int x) { return __builtin_popcount(x); }
// Query-depth thresholds. A pass merely means the screen was inconclusive.
struct Info {
  int pass = 0;
  int fail = 100;
};
unordered_map<string, Info> high, low;
long long nodes = 0;
struct Move {
  int q, z;
};
struct State {
  int live, h;
  V p, a;
  // Rows are required positive. Keep only inclusion-minimal rows.
  // For each isolated pair or singleton fix its first item defective.
  void normalize() {
    sort(p.begin(), p.end(),
         [](int x, int y) { return pc(x) == pc(y) ? x < y : pc(x) < pc(y); });
    V t;
    for (int x : p) {
      bool keep = true;
      for (int y : t)
        if ((x & y) == y) {
          keep = false;
          break;
        }
      if (keep)
        t.push_back(x);
    }
    p.clear();
    int need = 0;
    for (int x : t) {
      bool alone = pc(x) <= 2;
      if (alone)
        for (int y : t)
          if (x != y && (x & y)) {
            alone = false;
            break;
          }
      if (alone) {
        h -= pc(x) - 1;
        need |= x & -x;
      } else
        p.push_back(x);
    }
    if (need) {
      live ^= need;
      int j = 0;
      for (int x : a)
        if ((x & need) == need)
          a[j++] = x ^ need;
      a.resize(j);
    }
  }
  string key() const {
    // The signature is an actual relabeling, not a graph hash.
    assert(p.size() <= 23);
    V t = p;
    int pos = live;
    for (int round = 0; round < 2; round++) {
      int cols[26], n = 0;
      for (int b = pos; b; b &= b - 1) {
        int c = 0;
        for (int x : t)
          c = c * 2 + !!(x & b & -b);
        cols[n++] = c;
      }
      sort(cols, cols + n);
      int i = 0;
      for (int &x : t) {
        x = 0;
        int m = 1 << (t.size() - 1 - i++);
        for (int j = 0; j < n; j++)
          x = x * 2 + !!(m & cols[j]);
      }
      sort(t.begin(), t.end());
      pos = (1 << n) - 1;
    }
    string s;
    s += char(h);
    s += char(pc(live));
    s += char(pc(a[0]));
    for (int x : t)
      s.append((const char *)&x, sizeof x);
    return s;
  }
  vector<Move> moves() const {
    int n = a.size(), cap = 1 << (h - 1), L = (n + 63) / 64;
    int all0 = live, all1 = live;
    for (int x : a) {
      all0 &= ~x;
      all1 &= x;
    }
    // Known ones cannot split and known zeros can be dropped.
    // Remaining items are exchangeable within each membership column.
    V g;
    for (int b = live & ~(all0 | all1); b; b &= b - 1) {
      int m = live;
      for (int x : p)
        m &= (x & b & -b) ? x : ~x;
      if ((m & -m) == (b & -b))
        g.push_back(m);
    }
    // One candidate bitmap per item, then 27 scratch maps for
    // partial ORs along a recursion path, starting with the empty OR.
    vector<U> bits((26 + 27) * L, 0);
    for (int i = 0; i < n; i++)
      for (int x = a[i]; x; x &= x - 1)
        bits[__builtin_ctz(x) * L + i / 64] |= U(1) << (i & 63);
    vector<Move> r;
    auto visit = [&](auto &&self, int start, int q, U *set) -> void {
      for (int j = start; j < (int)g.size(); j++) {
        int u = q;
        U *cur = set;
        for (int t = g[j]; t; t &= t - 1) {
          int b = t & -t;
          u |= b;
          U *next = cur + L, *col = &bits[__builtin_ctz(b) * L];
          int hits = 0;
          for (int w = 0; w < L; w++) {
            next[w] = cur[w] | col[w];
            hits += __builtin_popcountll(next[w]);
          }
          if (hits > cap || hits == n)
            break;
          if (n - hits <= cap)
            r.push_back({u, n - hits});
          self(self, j + 1, u, next);
          cur = next;
        }
      }
    };
    visit(visit, 0, 0, &bits[26 * L]);
    return r;
  }
  // A split fails if either answer fails. Try the denser answer first.
  bool reject(Move m, int d) const {
    State miss{live ^ m.q, h - 1, p, {}}, hit{live, h - 1, p, {}};
    for (int &x : miss.p)
      x &= ~m.q;
    hit.p.push_back(m.q);
    miss.a.reserve(m.z);
    hit.a.reserve(a.size() - m.z);
    for (int x : a)
      ((x & m.q) ? hit : miss).a.push_back(x);
    assert(miss.a.size() == m.z);
    hit.normalize();
    miss.normalize();
    State *l = &miss, *r = &hit;
    if (hit.a.size() * (1 << max(miss.h, 0)) >
        miss.a.size() * (1 << max(hit.h, 0)))
      swap(l, r);
    if (d > 2 && (l->bad(1) || r->bad(1)))
      return true;
    if (d > 5 && (l->bad(4) || r->bad(4)))
      return true;
    if (d > 7 && (l->bad(d - 1) || r->bad(d - 1)))
      return true;
    return l->bad(d) || r->bad(d);
  }
  bool bad(int d) const {
    if (a.size() <= 1)
      return false;
    if (h <= 0 || a.size() > (1u << h))
      return true;
    if (d == 0)
      return false;
    d = min(d, h);
    if (a.size() <= 3)
      return false;
    auto &memo = h >= 7 ? high : low;
    auto s = key();
    auto it = memo.find(s);
    if (it != memo.end()) {
      if (it->second.fail <= d)
        return true;
      if (it->second.pass >= d)
        return false;
    }
    ++nodes;
    // On a loose state, try singletons before materializing the menu.
    if (a.size() <= (1u << (h - 1))) {
      for (int b = live; b; b &= b - 1) {
        int z = 0;
        for (int x : a)
          z += !(x & b & -b);
        if (z && z != a.size() && !reject({b & -b, z}, d - 1))
          return false;
      }
    }
    auto r = moves();
    if (d >= 2)
      sort(r.begin(), r.end(), [&](Move x, Move y) {
        return abs(2 * x.z - int(a.size())) + pc(x.q) <
               abs(2 * y.z - int(a.size())) + pc(y.q);
      });
    bool fail = true;
    for (auto m : r)
      if (!reject(m, d - 1)) {
        fail = false;
        break;
      }
    if (memo.size() > 1500000)
      memo.clear();
    auto &v = memo[s];
    if (fail)
      v.fail = d;
    else
      v.pass = d;
    return fail;
  }
};

// Item swaps realizing the triangle generators and the isolate exchange.
int perm(int q, int j) {
  static const vector<vector<pair<int, int>>> swaps = {
      {{1, 8}, {2, 16}},
      {{4, 8}, {2, 131072}},
      {{2048, 16384}, {4096, 32768}, {8192, 65536}}};
  for (auto [a, b] : swaps[j])
    if (bool(q & a) != bool(q & b))
      q ^= a | b;
  return q;
}

// After the forced link misses, 4096 and 8192 form an isolated
// positive pair. Keep 8192 as the spare and compact the columns.
void finalMiss(const State &s) {
  const int q = 2050, removed = 4096, spare = 8192;
  V order;
  for (int i = 1; i <= s.live; i *= 2)
    if (!(i & (q | removed | spare)))
      order.push_back(i);
  order.insert(order.begin() + 16, spare);
  assert(order.size() == 23);
  auto compact = [&](int x) {
    int z = 0;
    for (int i = 0; i < 23; i++)
      if (order[i] & x)
        z |= 1 << i;
    return z;
  };
  State w{(1 << 23) - 1, 12, {3, 160, 14, 112, 896, 7168, 8197, 49168}, {}};
  V rows;
  for (int x : s.p) {
    x &= ~q;
    if (x == (removed | spare))
      continue;
    assert(!(x & (removed | spare)));
    rows.push_back(compact(x));
  }
  sort(rows.begin(), rows.end());
  sort(w.p.begin(), w.p.end());
  assert(rows == w.p);
  for (int x : s.a)
    if (!(x & q) && (x & removed))
      w.a.push_back(compact(x));
  sort(w.a.begin(), w.a.end());
  assert(w.a.size() == 3638);
  V independent;
  for (int x = 0; x <= w.live; x++)
    if (pc(x) == 7 &&
        all_of(w.p.begin(), w.p.end(), [&](int y) { return x & y; }))
      independent.push_back(x);
  assert(independent == w.a);
  V menu;
  for (auto m : w.moves())
    if (!w.reject(m, 8))
      menu.push_back(m.q);
  sort(menu.begin(), menu.end());
  V expected{1032, 1280, 9216, 66304, 81928, 82176, 90112};
  assert(menu == expected);
  for (int mask : menu) {
    State miss{w.live ^ mask, 11, w.p, {}};
    for (int &x : miss.p)
      x &= ~mask;
    for (int x : w.a)
      if (!(x & mask))
        miss.a.push_back(x);
    miss.normalize();
    printf("Final miss %d height %d count %zu\n", mask, miss.h, miss.a.size());
    fflush(stdout);
    assert(miss.bad(10));
  }
}
int main(int argc, char **argv) {
  State s{(1 << 26) - 1,
          14,
          {320, 7, 28, 224, 1792, 14336, 114688, 131081, 786464},
          {}};
  sort(s.p.begin(), s.p.end());
  for (int x = 0; x <= s.live; x++)
    if (pc(x) == 8 &&
        all_of(s.p.begin(), s.p.end(), [&](int y) { return x & y; }))
      s.a.push_back(x);
  assert(s.a.size() == 14535);
  for (int j = 0; j < 3; j++) {
    V p = s.p;
    for (int &x : p)
      x = perm(x, j);
    sort(p.begin(), p.end());
    assert(p == s.p);
  }
  if (argc == 2 && string(argv[1]) == "final") {
    finalMiss(s);
    return 0;
  }
  auto r = s.moves();
  V left;
  for (auto m : r)
    if (!s.reject(m, 7))
      left.push_back(m.q);
  assert(left.size() == 26);
  // One entry per orbit. A zero depth leaves that orbit undecided.
  for (auto [q, d] : vector<pair<int, int>>{{1048594, 8},
                                            {1048640, 8},
                                            {15729152, 8},
                                            {7342080, 8},
                                            {3145858, 9},
                                            {2560, 9},
                                            {3146368, 10},
                                            {3408000, 10},
                                            {1310722, 10},
                                            {15728642, 10},
                                            {2050, 0}}) {
    V orbit{q};
    for (size_t i = 0; i < orbit.size(); i++)
      for (int j = 0; j < 3; j++) {
        int x = perm(orbit[i], j);
        if (find(orbit.begin(), orbit.end(), x) == orbit.end())
          orbit.push_back(x);
      }
    for (int x : orbit) {
      auto it = find(left.begin(), left.end(), x);
      assert(it != left.end());
      left.erase(it);
    }
    printf("%d size %zu depth %d\n", q, orbit.size(), d);
    fflush(stdout);
    if (!d)
      continue;
    if (q == 1048640) {
      // Its miss is known to fit. Check only the hit.
      State hit{s.live, s.h - 1, s.p, {}};
      hit.p.push_back(q);
      for (int x : s.a)
        if (x & q)
          hit.a.push_back(x);
      hit.normalize();
      assert(hit.bad(d));
      continue;
    }
    int mask = q;
    auto it =
        find_if(r.begin(), r.end(), [mask](Move m) { return m.q == mask; });
    assert(it != r.end());
    assert(s.reject(*it, d));
  }
  assert(left.empty());
  finalMiss(s);
  puts("All exclusions passed.");
}
