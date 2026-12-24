#include "edge_orbits.hpp"
int main() {
  State s =
      answer(answer(answer(answer(problem({7, 56, 448, 3584}), 28672, false),
                           32769, true),
                    65544, true),
             163840, true);
  assert(s.a.size() == 22092 && s.h == 15 &&
         s.p == V({32769, 65544, 163840, 7, 56, 448, 3584}));
  V a = s.p;
  swap(a[5], a[6]);
  screen(s, {a},
         {{18, 1, 0},
          {66, 2, 10, 1},
          {786434, 1, 0},
          {80, 2, 0},
          {65552, 1, 0},
          {131088, 1, 0},
          {786448, 1, 0},
          {48, 1, 10},
          {262208, 2, 11, -1},
          {786496, 2, 9, 1},
          {327680, 1, 0},
          {393216, 1, 0},
          {1835008, 1, 10},
          {3932160, 1, 10, 1}},
         8);
  for (int q : {65552, 327680}) {
    auto t = answer(s, q, false);
    assert(pc(t.live) == 20 && pc(t.a.front()) == 7 && t.h == 14 &&
           t.a.size() == 10692 && t.p == V({32769, 163840, 7, 448, 3584}));
  }
  auto u = answer(s, 393216, false);
  assert(pc(u.live) == 20 && pc(u.a.front()) == 7 && u.h == 14 &&
         u.a.size() == 10800 && u.p == V({65544, 7, 56, 448, 3584}));
  puts("All checks passed");
}
