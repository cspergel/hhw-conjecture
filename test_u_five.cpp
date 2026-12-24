// Conditional finite checks for U_FIVE.md.
#include "edge_orbits.hpp"
int main() {
  V pools{7, 56, 448, 3584, 28672};
  State s = problem(pools);
  assert(s.a.size() == 142155 && s.h == 18);
  State m = answer(s, 917504, false);
  assert(m.a.size() == 74358 && m.h == 17);
  State t = answer(m, 1146880, true);
  assert(t.a.size() == 41553 && t.h == 16 && t.bad(9));
  State link = answer(m, 32769, true);
  assert(link.a.size() == 40905 && link.h == 16);
  // Append the cleared set as an extra color to verify the A2 miss.
  V a = link.p;
  a.push_back(917504);
  relabel(a, {6, 28, 224, 1792, 14336, 114688, 393217}, 0);
  puts("Five triples on 23 checked");
  fflush(stdout);

  State edge = answer(s, 229377, true);
  assert(edge.a.size() == 98685 && edge.h == 17);
  for (bool hit : {false, true}) {
    State w = answer(edge, 3932160, hit);
    assert(w.h == 16 && w.a.size() == (hit ? 53730 : 44955));
    assert(w.bad(9));
  }
  puts("Enlarged endpoint checked");
  fflush(stdout);

  State five = answer(s, 1015808, true);
  assert(five.h == 17 && five.a.size() == 98010);
  vector<V> gens;
  for (int i = 1; i < 5; i++) {
    V p = five.p;
    swap(p[0], p[i]);
    gens.push_back(p);
  }
  screen(five, gens, {{32769, 5, 9, 1}, {3145729, 5, 0}}, 8);
  V reordered{7, 3145729, 56, 448, 3584, 28672, 1015808};
  V rows = reordered;
  sort(rows.begin(), rows.end());
  V req = answer(five, 3145729, true).p;
  sort(req.begin(), req.end());
  assert(rows == req);
  relabel(reordered, {7, 28, 224, 1792, 14336, 114688, 4063232}, 0);
  puts("Checks passed");
}
