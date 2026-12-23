// Computer-assisted research checks for FRESH_SEVEN.md.
#include "edge_orbits.hpp"

int main() {
  State root = problem({7, 28, 224, 1792, 14336, 114688});
  State f = answer(root, 1966080, true);
  assert(f.a.size() == 47250 && f.h == 16);
  // Signed representative, size after normalization, sufficient depth.
  for (auto [q, n, d] : vector<tuple<int, int, int>>{{-65011712, 22140, 9},
                                                     {-3, 23922, 9},
                                                     {-2097161, 23274, 9},
                                                     {11, 27054, 10},
                                                     {131081, 28377, 9},
                                                     {288, 28830, 9},
                                                     {2228256, 29214, 9}}) {
    State t = answer(f, abs(q), q > 0);
    printf("answer %d height %d size %zu depth %d\n", q, t.h, t.a.size(), d);
    fflush(stdout);
    assert(t.a.size() == n && t.h == 15);
    assert(t.bad(d));
  }
  auto a = answer(f, 11, false), b = answer(f, 2097155, false);
  assert(a.a.size() == 20196 && b.a.size() == 20196);
  assert(a.key() == b.key());
  puts("Checks passed");
}
