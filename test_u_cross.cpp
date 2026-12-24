#include "edge_orbits.hpp"
int main() {
  State s =
      answer(answer(answer(answer(problem({7, 56, 448, 3584}), 28672, false),
                           32769, true),
                    65544, true),
             18, false);
  assert(s.h == 15 && s.a.size() == 18625 &&
         s.p == V({5, 40, 32769, 65544, 448, 3584}));
  V a = s.p, b = a, c = a;
  swap(a[0], a[1]);
  swap(a[2], a[3]);
  swap(b[0], b[2]);
  swap(c[4], c[5]);
  screen(s, {a, b, c},
         {{32772, 2, 10, -1}, {131076, 4, 10}, {131136, 2, 0}, {917504, 1, 9}},
         8);
  State t = answer(s, 131136, true);
  assert(t.h == 14 && t.a.size() == 10736 &&
         t.p == V({5, 40, 32769, 65544, 131136, 448, 3584}));
  a = t.p;
  b = a;
  swap(a[0], a[1]);
  swap(a[2], a[3]);
  swap(b[0], b[2]);
  screen(t, {a, b},
         {{132, 4, 10},
          {32772, 2, 9, -1},
          {262148, 4, 9},
          {131200, 1, 9},
          {262656, 1, 11, -1},
          {393216, 1, 9},
          {1835008, 1, 11, -1}},
         8);
  puts("All checks passed");
}
