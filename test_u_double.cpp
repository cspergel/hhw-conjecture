#include "edge_orbits.hpp"
int main() {
  State s = answer(
      answer(answer(problem({7, 56, 448, 3584}), 28672, false), 32769, true),
      65544, true);
  assert(s.h == 16 && s.a.size() == 39616 &&
         s.p == V({32769, 65544, 7, 56, 448, 3584}));
  V a = s.p, b = s.p;
  swap(a[0], a[1]);
  swap(a[2], a[3]);
  swap(b[4], b[5]);
  screen(s, {a, b},
         {{18, 1, 0},
          {66, 4, 0},
          {32770, 2, 0},
          {65538, 2, 11, 1},
          {393218, 2, 0},
          {131136, 2, 0},
          {163840, 2, 0},
          {917504, 1, 0}},
         9);
  puts("All checks passed");
}
