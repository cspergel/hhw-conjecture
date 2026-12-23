#pragma once
#include "edge_search.hpp"
#include <map>
#include <set>

State problem(V pools) {
  State s{(1 << 26) - 1, 23 - (int)pools.size(), pools, {}};
  for (int x = 0; x <= s.live; x++)
    if (pc(x) == 8 &&
        all_of(pools.begin(), pools.end(), [&](int q) { return q & x; }))
      s.a.push_back(x);
  return s;
}

// Return all item masks in each incidence column, ordered by position.
map<int, V> columns(const V &p) {
  map<int, V> out;
  for (int b = 1; b < (1 << 26); b *= 2) {
    int c = 0;
    for (int x : p)
      c = 2 * c + !!(b & x);
    out[c].push_back(b);
  }
  return out;
}
// Match equally ranked members in each column. This preserves the
// prefix convention used to enumerate query representatives.
int relabel(const V &p, const V &r, int q) {
  assert(p.size() == r.size());
  auto a = columns(p), b = columns(r);
  assert(a.size() == b.size());
  int result = 0;
  for (auto &[c, v] : a) {
    assert(v.size() == b.at(c).size());
    for (size_t i = 0; i < v.size(); i++)
      if (q & v[i])
        result |= b.at(c)[i];
  }
  return result;
}

State answer(const State &s, int q, bool hit) {
  State v{s.live, s.h - 1, s.p, {}};
  if (hit)
    v.p.push_back(q);
  else {
    v.live ^= q;
    for (int &x : v.p)
      x &= ~q;
  }
  for (int x : s.a)
    if (bool(x & q) == hit)
      v.a.push_back(x);
  v.normalize();
  return v;
}
struct Row {
  int mask, size, depth;
  int side = 0; // Optional specified answer, +1 for hit and -1 for miss.
};
void screen(const State &s, const vector<V> &generators, vector<Row> rows,
            int depth = 7) {
  auto moves = s.moves();
  set<int> left;
  for (auto m : moves)
    if (!s.reject(m, depth))
      left.insert(m.q);
  printf("height %d: %zu survivors\n", s.h, left.size());
  fflush(stdout);
  for (Row row : rows) {
    V orbit{row.mask};
    for (size_t i = 0; i < orbit.size(); i++)
      for (auto &p : generators) {
        int x = relabel(s.p, p, orbit[i]);
        if (find(orbit.begin(), orbit.end(), x) == orbit.end())
          orbit.push_back(x);
      }
    assert(orbit.size() == row.size);
    for (int x : orbit)
      assert(left.erase(x) == 1);
    printf("mask %d, size %d, depth %d\n", row.mask, row.size, row.depth);
    fflush(stdout);
    if (!row.depth)
      continue;
    auto it = find_if(moves.begin(), moves.end(),
                      [&](Move m) { return m.q == row.mask; });
    assert(it != moves.end());
    if (row.side)
      assert(answer(s, row.mask, row.side > 0).bad(row.depth));
    else
      assert(s.reject(*it, row.depth));
  }
  assert(left.empty());
}
