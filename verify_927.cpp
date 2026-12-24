// Standalone exhaustive verifier. No search code or reduction lemmas.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

constexpr uint32_t count = 4686825; // binomial(27,9)
constexpr uint32_t end_mask = 1u << 27;
struct Node {
  uint32_t query, yes;
};
std::vector<Node> tree;

void require(bool ok, const char *reason) {
  if (!ok)
    throw std::runtime_error(reason);
}

// In preorder the no child is always at i+1.
void read_tree(std::istream &in, unsigned depth) {
  unsigned char bytes[4];
  require(bool(in.read(reinterpret_cast<char *>(bytes), 4)), "truncated tree");
  uint32_t q = 0;
  for (int j = 3; j >= 0; --j)
    q = 256 * q + bytes[j];
  require(q < end_mask, "query outside 27 items");
  auto i = tree.size();
  require(i < 2 * count - 1, "oversized tree");
  tree.push_back({q, 0});
  if (q) {
    require(depth < 25, "depth exceeds 25");
    read_tree(in, depth + 1);
    tree[i].yes = static_cast<uint32_t>(tree.size());
    read_tree(in, depth + 1);
  }
}

int main(int argc, char **argv) try {
  require(argc == 2, "usage: verify_927 tree.bin");
  std::ifstream in(argv[1], std::ios::binary);
  tree.reserve(2 * count - 1);
  read_tree(in, 0);
  require(in.peek() == EOF && !in.bad(), "trailing data or read failure");
  require(tree.size() == 2 * count - 1, "wrong leaf count");
  std::vector<bool> used(tree.size());
  std::array<unsigned, 26> hist{};
  unsigned inputs = 0;
  for (uint32_t x = 0; x < end_mask; ++x) {
    if (__builtin_popcount(x) != 9)
      continue;
    ++inputs;
    unsigned i = 0, depth = 0;
    while (tree[i].query) {
      i = (x & tree[i].query) ? tree[i].yes : i + 1;
      ++depth;
    }
    require(!used[i], "two inputs reach the same leaf");
    used[i] = true;
    ++hist[depth];
  }
  require(inputs == count, "input count");
  for (unsigned d = 0; d < hist.size(); ++d)
    if (hist[d])
      std::cout << d << " " << hist[d] << "\n";
  std::cout << "Verified " << inputs
            << " distinct leaves at depth at most 25\n";
  return 0;
} catch (const std::exception &e) {
  std::cerr << e.what() << "\n";
  return 1;
}
