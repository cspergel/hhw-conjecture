// Research check for U_CHAIN.md.
#include "edge_orbits.hpp"
int main() {
  State q =
      answer(answer(problem({7, 56, 448, 3584}), 28672, false), 32769, true);
  State s = answer(q, 98304, true);
  State m = answer(s, 131080, false);
  assert(m.h == 14 && m.a.size() == 10692);
  assert(m.bad(12));
  puts("Link miss rejected");
  fflush(stdout);
  State f = answer(s, 196608, false);
  assert(f.h == 15 && f.a.size() == 19008);
  assert(f.p == V({7, 56, 448, 3584}));
  vector<V> swaps;
  for (int i = 1; i < 4; i++) {
    V p = f.p;
    swap(p[0], p[i]);
    swaps.push_back(p);
  }
  screen(f, swaps, {{262145, 4, 0}}, 7);
  State a = answer(f, 262145, true);
  assert(a.a.size() == 10800 && a.h == 14);
  assert(a.p == V({262145, 7, 56, 448, 3584}));
  V x = a.p, y = x;
  swap(x[2], x[3]);
  swap(y[2], y[4]);
  screen(a, {x, y}, {{524296, 3, 12, -1}, {3670016, 1, 8, -1}}, 7);
  puts("All checks passed");
}
