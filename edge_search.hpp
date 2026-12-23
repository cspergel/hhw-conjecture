#pragma once
// Shared bounded checker for the one-intersection family.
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
