// Unreviewed computer-assisted checks for EDGE_MISSES.md.
#include "edge_orbits.hpp"

// All permutations fix unused columns, including positions already cleared.
vector<V> sym(const State &s, V isolates, int a = 0, int b = 0) {
  vector<V> out;
  auto exchange = [&](int x, int y) {
    V p = s.p;
    auto i = find(p.begin(), p.end(), x), j = find(p.begin(), p.end(), y);
    assert(i != p.end() && j != p.end());
    iter_swap(i, j);
    out.push_back(p);
  };
  if (a)
    exchange(a, b);
  for (size_t i = 1; i < isolates.size(); i++)
    exchange(isolates[0], isolates[i]);
  return out;
}
int main() {
  State root = problem({7, 28, 224, 1792, 14336, 114688});
  V iso{224, 1792, 14336, 114688};
  State a = answer(root, 393217, false);
  assert(a.a.size() == 40905 && a.h == 16);
  screen(a, sym(a, iso),
         {{288, 6, 9},
          {3670016, 1, 9},
          {40, 4, 10},
          {10, 1, 11},
          {524320, 4, 11},
          {524290, 1, 12},
          {1572872, 1, 0}},
         8);
  State path = answer(a, 1572872, true);
  assert(path.a.size() == 23436 && path.h == 15);
  screen(path, sym(path, iso), {{6815744, 1, 0}}, 8);
  State pair = answer(path, 6815744, false);
  assert(pair.a.size() == 10368 && pair.h == 14);
  screen(pair, sym(pair, iso, 6, 1048584), {{48, 4, 10}, {8388640, 4, 9}}, 8);
  State f = answer(root, 1966080, false);
  assert(f.a.size() == 39555 && f.h == 16);
  screen(f, sym(f, iso, 7, 28),
         {{9, 1, 11},
          {33, 8, 9},
          {2097153, 2, 9},
          {14680064, 1, 9},
          {2097184, 4, 0}},
         8);
  State w = answer(f, 2097184, false);
  assert(w.a.size() == 10260 && w.h == 14);
  screen(w, sym(w, {1792, 14336, 114688}, 7, 28), {{384, 3, 0}}, 8);
  puts("Checks passed");
}
