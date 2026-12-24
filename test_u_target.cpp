// Research check for the outstanding (8,23) problem.
#include "edge_orbits.hpp"
int main() {
  State s =
      answer(answer(problem({7, 56, 448, 3584}), 28672, false), 32769, true);
  assert(s.h == 17 && s.a.size() == 70209);
  assert(s.p == V({32769, 7, 56, 448, 3584}));
  V a = s.p, b = a;
  swap(a[2], a[3]);
  swap(b[2], b[4]);
  screen(s, {a, b},
         {{65538, 1, 10},
          {196610, 1, 10},
          {72, 3, 10},
          {196616, 3, 10},
          {10, 3, 11},
          {32770, 1, 11},
          {65544, 3, 0},
          {98304, 1, 0},
          {458752, 1, 0}},
         9);
  // Add the cleared labels as the last row to compare with EDGE_MISSES.
  State t = answer(s, 458752, true);
  assert(t.a.size() == 40905 && t.h == 16);
  V rows = t.p;
  rows.push_back(28672);
  relabel(rows, {6, 28, 224, 1792, 14336, 114688, 393217}, 0);
  State chain = answer(s, 98304, true);
  assert(chain.a.size() == 41067 && chain.h == 16);
  V x = chain.p, y = chain.p;
  assert(x == V({32769, 98304, 7, 56, 448, 3584}));
  swap(x[3], x[4]);
  swap(y[3], y[5]);
  screen(chain, {x, y}, {{131080, 3, 0}, {196608, 1, 0}, {917504, 1, 10}}, 9);
  puts("Checks passed");
}
