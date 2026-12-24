#include "edge_search.hpp"

// Explicit assignment check for the lower bounds in BOUNDARY_FAMILY.md.
void exclude(int n, int k, int height, int depth, size_t size) {
  State s{(1 << n) - 1, height, {}, {}};
  for (int x = 0; x <= s.live; ++x)
    if (pc(x) == k)
      s.a.push_back(x);
  assert(s.a.size() == size);
  assert(s.bad(depth));
  printf("Excluded height %d on (%d,%d) with %zu inputs at depth %d\n", height,
         k, n, size, depth);
  high.clear();
  low.clear();
}

int main() {
  exclude(28, 8, 23, 11, 3108105);
  fflush(stdout);
  exclude(29, 10, 26, 10, 20030010);
}