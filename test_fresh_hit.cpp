// Unreviewed computer-assisted checks for EDGE_MISSES.md.
#include "edge_orbits.hpp"

int main() {
  State root = problem({7, 28, 224, 1792, 14336, 114688});

  State f = answer(root, 1966080, true);
  assert(f.a.size() == 47250 && f.h == 16);
  assert(f.p == V({7, 28, 224, 1792, 14336, 114688, 1966080}));
  vector<V> generators;
  for (auto [i, j] : vector<pair<int, int>>{{0, 1}, {2, 3}, {2, 4}, {2, 5}}) {
    V p = f.p;
    swap(p[i], p[j]);
    generators.push_back(p);
  }
  screen(f, generators,
         {{131081, 1, 0},
          {2097161, 1, 0},
          {6291465, 1, 0},
          {11, 2, 0},
          {33, 8, 0},
          {131073, 2, 0},
          {2228225, 2, 0},
          {14680065, 2, 0},
          {3, 2, 0},
          {2097155, 2, 0},
          {288, 6, 0},
          {131104, 4, 0},
          {2228256, 4, 0},
          {6291488, 4, 0},
          {14680096, 4, 0},
          {14811136, 1, 0},
          {65011712, 1, 0}},
         8);
  puts("Checks passed");
}
