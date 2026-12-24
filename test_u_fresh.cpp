#include "edge_orbits.hpp"
int main() {
  State s =
      answer(answer(answer(answer(problem({7, 56, 448, 3584}), 28672, false),
                           32769, true),
                    65544, true),
             917504, false);
  assert(s.a.size() == 17989 && s.h == 15 &&
         s.p == V({32769, 65544, 7, 56, 448, 3584}));
  V a = s.p, b = a;
  swap(a[0], a[1]);
  swap(a[2], a[3]);
  swap(b[4], b[5]);
  screen(s, {a, b},
         {{66, 4, 10},
          {32770, 2, 10},
          {1048578, 2, 12},
          {1081344, 2, 9, 1},
          {18, 1, 11, 1},
          {1048640, 2, 0}},
         8);
  State t = answer(s, 1048640, true);
  assert(t.h == 14 && t.a.size() == 10630 &&
         t.p == V({32769, 65544, 1048640, 7, 56, 448, 3584}));
  a = t.p;
  b = a;
  swap(a[0], a[1]);
  swap(a[3], a[4]);
  swap(b[0], b[2]);
  swap(b[3], b[5]);
  screen(t, {a, b},
         {{514, 3, 8},
          {32770, 3, 9},
          {2097154, 3, 9},
          {2129920, 3, 8},
          {14680064, 1, 8},
          {18, 3, 10, 1},
          {2097664, 1, 11, -1}},
         7);
  State m = answer(t, 2097664, false);
  assert(m.h == 12 && m.a.size() == 2643);
  puts("All checks passed");
}
