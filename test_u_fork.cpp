#include "edge_orbits.hpp"
int main() {
  State s =
      answer(answer(answer(answer(problem({7, 56, 448, 3584}), 28672, false),
                           32769, true),
                    65544, true),
             32770, true);
  assert(s.a.size() == 22092 && s.h == 15 &&
         s.p == V({32769, 32770, 65544, 7, 56, 448, 3584}));
  V a = s.p, b = a;
  swap(a[0], a[1]);
  swap(b[5], b[6]);
  screen(s, {a, b},
         {{131136, 2, 9},
          {917504, 1, 9},
          {20, 1, 0},
          {68, 2, 10, 1},
          {393232, 1, 11, -1},
          {1966080, 1, 0},
          {393220, 1, 0},
          {80, 2, 0},
          {393280, 2, 0}},
         8);
  State m = answer(s, 20, false);
  assert(m.h == 14 && m.a.size() == 10248);
  screen(m, {}, {{917504, 1, 8, -1}}, 7);
  State f = answer(s, 1966080, true);
  assert(f.h == 14 && f.a.size() == 13452);
  screen(f, {}, {{80, 1, 9, 1}, {528, 1, 9, 1}}, 7);
  State g = answer(s, 393280, true);
  assert(g.h == 14 && g.a.size() == 13659);
  screen(g, {},
         {{132, 1, 8, 1},
          {131076, 1, 8, 1},
          {1572868, 1, 8, 1},
          {1572992, 1, 8, -1},
          {1703936, 1, 8, -1}},
         7);
  State v = answer(s, 80, true);
  assert(v.h == 14 && v.a.size() == 12651);
  screen(v, {},
         {{132, 1, 8, -1},
          {393220, 1, 0},
          {544, 1, 9, -1},
          {65568, 1, 9, -1},
          {640, 1, 9, 1},
          {393344, 1, 9, -1},
          {131584, 1, 8, -1},
          {196608, 1, 9, -1},
          {1966080, 1, 9, 1}},
         7);
  State w = answer(v, 393220, true);
  assert(w.h == 13 && w.a.size() == 7076);
  for (auto m : w.moves())
    if (!w.reject(m, 7)) {
      printf("cross %d\n", m.q);
      fflush(stdout);
      if (m.q == 524289 || m.q == 524290)
        assert(answer(w, m.q, true).bad(10));
      else
        assert(w.reject(m, 8));
    }
  State u = answer(s, 393220, true);
  assert(u.h == 14 && u.a.size() == 12960);
  for (int d = 7; d < 11; d++)
    if (u.bad(d))
      break;
  assert(u.bad(11));
  puts("All checks passed");
}
