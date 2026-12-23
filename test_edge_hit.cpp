// Unreviewed bounded exclusions for EDGE_HIT.md. clang++ -O3 -std=c++17
#include "edge_search.hpp"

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
