#include "edge_orbits.hpp"
int main() {
  State f = answer(problem({7, 56, 448, 3584}), 28672, false);
  assert(f.a.size() == 120447 && f.h == 18);
  vector<V> gens;
  for (int i = 1; i < 4; i++) {
    V p = f.p;
    swap(p[0], p[i]);
    gens.push_back(p);
  }
  screen(
      f, gens,
      {{9, 6, 0}, {32769, 4, 0}, {98305, 4, 0}, {98304, 1, 0}, {229376, 1, 0}},
      9);
  State m = answer(f, 98304, false);
  assert(m.a.size() == 65097 && m.h == 17);
  screen(m, gens, {{131073, 4, 9}}, 8);
  auto edge = answer(f, 98305, true);
  assert(edge.a.size() == 84492 && edge.h == 17);
  relabel({7, 98305, 56, 448, 3584, 28672}, {7, 28, 224, 1792, 14336, 114688},
          0);
  auto five = answer(f, 229376, true);
  assert(five.a.size() == 74358 && five.h == 17);
  relabel({7, 56, 448, 3584, 229376, 28672}, {7, 56, 448, 3584, 28672, 917504},
          0);
  auto bridge = answer(f, 9, true);
  assert(bridge.a.size() == 81827 && bridge.h == 17);
  assert(bridge.p == V({9, 7, 56, 448, 3584}));
  V a = bridge.p, b = bridge.p;
  swap(a[1], a[2]);
  swap(b[3], b[4]);
  screen(bridge, {a, b}, {{32770, 2, 9, -1}, {32832, 2, 10, 1}}, 8);
  puts("Checks passed");
}
