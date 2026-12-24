// Expand the pair recursion and restrictions of the 27-item certificate.
// Usage: build_1030 tree927.bin tree1030.bin
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using U = uint32_t;
using It = std::vector<U>::iterator;
void require(bool b) {
  if (!b)
    throw std::runtime_error("construction failed");
}
struct Node {
  U q, yes;
};
std::vector<Node> src;
std::ofstream out;
U low(U x) { return x & -x; }
U read(std::istream &in, int depth) {
  unsigned char b[4];
  require(bool(in.read(reinterpret_cast<char *>(b), 4)));
  U q = 0;
  for (int i = 3; i >= 0; --i)
    q = q * 256 + b[i];
  require(q < (1u << 27) && depth <= 25);
  U i = src.size();
  src.push_back({q, 0});
  if (q) {
    read(in, depth + 1);
    U yes = read(in, depth + 1);
    src[i].yes = yes;
  }
  return i;
}
void emit(U q) {
  unsigned char b[4];
  for (int i = 0; i < 4; ++i) {
    b[i] = q & 255;
    q >>= 8;
  }
  out.write(reinterpret_cast<char *>(b), 4);
}
struct Family {
  It a, b;
  int h;
  // Prune forced answers. Only actual splits consume height.
  template <class F> void ask(U q, F next) const {
    require(a < b);
    if (b - a == 1) {
      emit(0);
      return;
    }
    It m = std::partition(a, b, [q](U x) { return !(x & q); });
    bool split = a < m && m < b;
    if (split) {
      require(h > 0);
      emit(q);
    }
    if (a < m)
      next(Family{a, m, h - split}, false);
    if (m < b)
      next(Family{m, b, h - split}, true);
  }
};
struct Labels {
  std::array<U, 27> image{};
  U fixed = 0, pending = 0;
};
// In each of j triples, the two low bits form an isolated positive pair.
// Until its first touch, its survivor is stored in the low slot.
void project(Family f, U i, Labels map) {
  if (f.b - f.a == 1) {
    emit(0);
    return;
  }
  const U q = src.at(i).q, yes = src.at(i).yes;
  require(q != 0);
  if (q & map.fixed) {
    project(f, yes, map);
    return;
  }
  for (U p = map.pending; p; p &= p - 1) {
    U a = low(p);
    if (q & (3 * a)) {
      U x = low(q & (3 * a));
      if (x == a)
        std::swap(map.image[__builtin_ctz(a)], map.image[__builtin_ctz(a) + 1]);
      map.fixed |= x;
      map.pending ^= a;
      project(f, yes, map);
      return;
    }
  }
  U mask = 0;
  for (U p = q; p; p &= p - 1)
    mask |= map.image[__builtin_ctz(p)];
  f.ask(mask, [&](Family child, bool hit) {
    project(child, hit ? yes : i + 1, map);
  });
}
void individual(Family f, U live) {
  if (f.b - f.a == 1) {
    emit(0);
    return;
  }
  require(live != 0);
  f.ask(low(live),
        [&](Family child, bool) { individual(child, live & (live - 1)); });
}
// Locate one defective by halving a positive pool, keeping every other
// position for the next search even if its value can already be inferred.
void small(Family f, U live, U pool) {
  if (f.b - f.a == 1) {
    emit(0);
    return;
  }
  require(pool != 0);
  if (pool == low(pool)) {
    small(f, live ^ pool, live ^ pool);
    return;
  }
  U q = 0;
  for (int i = __builtin_popcount(pool) / 2; i > 0; --i)
    q |= low(pool ^ q);
  f.ask(q, [&](Family child, bool hit) {
    small(child, live, hit ? q : pool ^ q);
  });
}
void base(Family f, int k, U live) {
  if (k == 10) {
    individual(f, live);
    return;
  }
  if (k <= 2) {
    small(f, live, live);
    return;
  }
  Labels map;
  U i = 0;
  int n = 27;
  U omit = 0;
  if (k <= 8) {
    require(src.at(i).q == ((1u << 26) | 1));
    i = src[i].yes;
    require(src.at(i).q == (1u << 26));
    i = src[i].yes;
    n = 26;
    for (int j = 0; j < 8 - k; ++j) {
      U a = 1u << (3 * j);
      require(src.at(i).q == 7 * a);
      i = src[i].yes;
      map.pending |= a;
      omit |= 2 * a;
    }
  }
  // Fill unused slots with known goods if there are fewer physical items.
  for (int b = 0; b < n; ++b)
    if (!(omit & (1u << b))) {
      map.image[b] = low(live);
      live &= live - 1;
    }
  require(!live);
  project(f, i, map);
}
void solve(Family f, int k, U live) {
  if (f.b - f.a == 1) {
    emit(0);
    return;
  }
  require(k > 0);
  U a = low(live), b = low(live ^ a);
  f.ask(a | b, [&](Family child, bool hit) {
    if (!hit)
      base(child, k, live ^ a ^ b);
    else
      child.ask(a, [&](Family next, bool first) {
        solve(next, k - 1, first ? live ^ a : live ^ a ^ b);
      });
  });
}
int main(int argc, char **argv) {
  require(argc == 3);
  std::ifstream in(argv[1], std::ios::binary);
  read(in, 0);
  require(src.size() == 9373649 && in.peek() == EOF);
  out.open(argv[2], std::ios::binary);
  require(bool(out));
  std::vector<U> xs;
  xs.reserve(30045015);
  for (U x = 0; x < (1u << 30); ++x)
    if (__builtin_popcount(x) == 10)
      xs.push_back(x);
  require(xs.size() == 30045015);
  solve({xs.begin(), xs.end(), 28}, 10, (1u << 30) - 1);
  require(out.tellp() == std::streamoff(4 * (2 * xs.size() - 1)));
  out.close();
  require(bool(out));
  std::cout << "Built 30-item strategy\n";
}
