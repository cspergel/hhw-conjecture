// Unreviewed computer-assisted checks for EDGE_C2.md.
#include "edge_orbits.hpp"

void audit(const State &s, int edges, vector<Row> rows) {
  // Pairs of consecutive pools are edges, then come the isolates.
  vector<V> generators;
  for (int i = 0; i < 2 * edges; i += 2) {
    V p = s.p;
    swap(p[i], p[i + 1]);
    generators.push_back(p);
    if (i) {
      p = s.p;
      swap(p[0], p[i]);
      swap(p[1], p[i + 1]);
      generators.push_back(p);
    }
  }
  for (int i = 2 * edges + 1; i < (int)s.p.size(); i++) {
    V p = s.p;
    swap(p[2 * edges], p[i]);
    generators.push_back(p);
  }
  screen(s, generators, rows);
}
int main() {
  V base{7, 28, 224, 393248, 1792, 14336, 114688};
  State s = problem(base);
  assert(s.a.size() == 50625);
  audit(s, 2,
        {{524297, 2, 0},
         {257, 12, 0},
         {65, 4, 9, -1},
         {524353, 4, 9, 1},
         {1572865, 4, 8},
         {3670017, 4, 9, 1},
         {1573120, 3, 0},
         {7864320, 1, 8},
         {16252928, 1, 8}});
  // Triangle plus edge in EDGE_HIT. Extra query is 524297.
  relabel({7, 28, 524297, 224, 393248, 1792, 14336, 114688},
          {7, 28, 131081, 224, 786464, 1792, 14336, 114688}, 0);
  // Path plus edge in AC_CLOSE. Extra query is 257.
  relabel({1792, 257, 7, 28, 224, 393248, 14336, 114688},
          {50, 3, 13, 98308, 448, 393280, 3584, 28672}, 0);
  State three = problem({7, 28, 224, 393248, 1792, 1573120, 14336, 114688});
  assert(three.a.size() == 28080);
  audit(three, 3,
        {{2097161, 3, 8},
         {2097217, 12, 0},
         {2049, 12, 9},
         {14680065, 6, 9},
         {6293504, 2, 8},
         {65011712, 1, 8}});
  assert(three.a == answer(s, 1573120, true).a);
  State v = answer(three, 2097217, true);
  assert(v.a.size() == 14991 && v.h == 14);
  V p{28, 7, 2097217, 224, 393248, 1792, 1573120, 14336, 114688};
  V sorted = p;
  sort(sorted.begin(), sorted.end());
  assert(sorted == v.p);
  set<int> last;
  for (auto m : v.moves())
    if (!v.reject(m, 7))
      last.insert(m.q);
  assert(last.size() == 6);
  for (int i : {0, 1})
    for (int j : {0, 1}) {
      V r = p;
      if (i)
        reverse(r.begin(), r.begin() + 5);
      if (j)
        swap(r[5], r[6]);
      assert(last.erase(relabel(p, r, 2097666)));
    }
  assert(last.erase(2099200));
  V r = p;
  swap(r[7], r[8]);
  assert(last.erase(relabel(p, r, 2099200)) && last.empty());
  for (int q : {2099200, 2097666}) {
    State w = answer(v, q, false);
    printf("miss %d height %d assignments %zu\n", q, w.h, w.a.size());
    fflush(stdout);
    bool pair = q == 2099200;
    assert(w.h == (pair ? 12 : 13) && w.a.size() == (pair ? 3846 : 7209));
    assert(w.bad(pair ? 8 : 9));
  }
  puts("Checks passed");
}
