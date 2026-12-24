// Standalone exhaustive verifier. No search code or reduction lemmas.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

constexpr uint32_t count = 30045015; // binomial(30,10)
constexpr uint32_t end_mask = 1u << 30;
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
  require(q < end_mask, "query outside 30 items");
  auto i = tree.size();
  require(i < 2 * count - 1, "oversized tree");
  tree.push_back({q, 0});
  if (q) {
    require(depth < 28, "depth exceeds 28");
    read_tree(in, depth + 1);
    tree[i].yes = static_cast<uint32_t>(tree.size());
    read_tree(in, depth + 1);
  }
}

int main(int argc, char **argv) try {
  require(argc == 2, "usage: verify_1030 tree.bin");
  std::ifstream in(argv[1], std::ios::binary);
  tree.reserve(2 * count - 1);
  read_tree(in, 0);
  require(in.peek() == EOF && !in.bad(), "trailing data or read failure");
  require(tree.size() == 2 * count - 1, "wrong leaf count");
  std::vector<bool> used(tree.size());
  std::array<unsigned, 29> hist{};
  require(tree[0].query == 3 && tree[tree[0].yes].query == 1, "root prefix");
  unsigned inputs = 0, sub = 0, maxsub = 0;
  for (uint32_t x = 0; x < end_mask; ++x) {
    if (__builtin_popcount(x) != 10)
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
    if (x & 1) {
      ++sub;
      if (depth - 2 > maxsub)
        maxsub = depth - 2;
    }
  }
  require(sub == 10015005 && maxsub <= 26, "nine-defective subtree");
  std::cout << "Subtree " << sub << " maximum " << maxsub << "\n";
  require(inputs == count, "input count");
  for (unsigned d = 0; d < hist.size(); ++d)
    if (hist[d])
      std::cout << d << " " << hist[d] << "\n";
  std::cout << "Verified " << inputs
            << " distinct leaves at depth at most 28\n";
  return 0;
} catch (const std::exception &e) {
  std::cerr << e.what() << "\n";
  return 1;
}
