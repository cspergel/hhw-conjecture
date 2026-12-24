#include "edge_search.hpp"

// Lower bound for M(9,27). See COUNTEREXAMPLE.md for the first split.
void exclude(int k, int height, int depth, size_t size) {
  State s{(1 << 26) - 1, height, {}, {}};
  for (int x = 0; x <= s.live; ++x)
    if (pc(x) == k)
      s.a.push_back(x);
  assert(s.a.size() == size);
  assert(s.bad(depth));
  printf("Excluded height %d on (%d,26) with %zu inputs at depth %d\n", height,
         k, size, depth);
  high.clear();
  low.clear();
}

int main() {
  exclude(9, 23, 6, 3124550);
  exclude(8, 22, 10, 1562275);
}
