// Unreviewed computer-assisted exclusion in SIXTH_MISS.md.
#include "edge_orbits.hpp"
int main() {
  V pools{7, 28, 224, 1792, 14336};
  State s = answer(problem(pools), 114688, false);

  assert(s.a.size() == 84492 && s.h == 17);
  vector<V> generators;
  for (auto [i, j] : vector<pair<int, int>>{{0, 1}, {2, 3}, {2, 4}}) {
    V p = s.p;
    swap(p[i], p[j]);
    generators.push_back(p);
  }
  screen(s, generators, {{131073, 2, 0}, {131104, 3, 0}}, 8);
  State endpoint = answer(s, 131073, true);
  assert(endpoint.a.size() == 44388 && endpoint.h == 16);
  assert(endpoint.p == V({131073, 7, 28, 224, 1792, 14336}));
  V u = endpoint.p, v = u;
  swap(u[3], u[4]);
  swap(v[3], v[5]);
  screen(endpoint, {u, v},
         {{34, 3, 9, 1}, {393216, 1, 9, 1}, {1835008, 1, 9, -1}}, 8);
  State isolate = answer(s, 131104, true);
  assert(isolate.a.size() == 47629 && isolate.h == 16);
  screen(isolate, {}, {{393216, 1, 9, -1}}, 8);
  // Disjoint prefix. Clear three unused positions beyond the largest pool.
  for (int width : {3, 4, 5}) {
    State u = answer(problem({7, 56, 448, 3584, ((1 << width) - 1) << 12}),
                     917504, false);
    assert(u.h == 17 && pc(u.live) == 23);
    if (width == 3) {
      assert(u.a.size() == 74358);
      vector<V> swaps;
      for (int i = 1; i < 5; i++) {
        V p = u.p;
        swap(p[0], p[i]);
        swaps.push_back(p);
      }
      screen(u, swaps, {{32769, 5, 0}, {1146880, 1, 0}}, 8);
    } else {
      assert(u.a.size() == (width == 4 ? 88803 : 99495));
      assert(u.bad(width == 4 ? 9 : 7));
    }
  }
  puts("Checks passed");
}
