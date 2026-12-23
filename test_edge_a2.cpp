// Unreviewed computer-assisted checks for EDGE_A2.md.
#include "edge_orbits.hpp"

int main() {
  State s = problem({28, 7, 393217, 224, 1792, 14336, 114688});
  assert(s.a.size() == 45900);
  V p = s.p;
  swap(p[0], p[2]);
  vector<V> generators{p};
  for (int i = 4; i < 7; i++) {
    p = s.p;
    swap(p[3], p[i]);
    generators.push_back(p);
  }
  screen(s, generators,
         {{1, 2, 8, 1},
          {7864320, 1, 8, -1},
          {655368, 1, 8},
          {524298, 2, 0},
          {1572874, 2, 0},
          {34, 4, 0},
          {524322, 4, 0},
          {3670018, 1, 0},
          {7864322, 1, 0},
          {40, 8, 0},
          {524328, 8, 9},
          {131080, 1, 0},
          {1572872, 2, 0},
          {3670024, 2, 0},
          {288, 6, 0},
          {524320, 4, 9},
          {1572896, 4, 0},
          {3670048, 4, 0},
          {16252928, 1, 0}});
  State common = answer(s, 1, true);
  assert(common.a.size() == 25920 && common.p.size() == 5);
  State fresh = answer(s, 7864320, false);
  assert(fresh.a.size() == 24678 && pc(fresh.live) == 22);
  puts("Checks passed");
}
