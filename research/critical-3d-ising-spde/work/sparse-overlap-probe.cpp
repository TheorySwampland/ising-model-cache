// Exact FK color integration for sparse hard-overlap measurements in a free
// cubic box.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <ctime>
#include <fstream>
#include <string>

namespace sparse {
constexpr int m = 12, masks = 1 << m;
constexpr double beta = .221654626;
using QSites = std::array<int, m>;
using Coeff =
    std::array<double, 3>; // spin product, M times product, M^2 times product
using Table = std::array<Coeff, masks>;
using Coord = std::array<int, 3>;
double elapsed() { return double(std::clock()) / CLOCKS_PER_SEC; }
uint64_t mix(uint64_t x) {
  x += 0x9e3779b97f4a7c15ULL;
  x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
  return x ^ (x >> 31);
}
Coord permute(Coord p, int axis, int sign, bool swap) {
  Coord q{};
  q[axis] = sign * p[0];
  q[(axis + (swap ? 2 : 1)) % 3] = p[1];
  q[(axis + (swap ? 1 : 2)) % 3] = p[2];
  return q;
}
std::array<Coord, m> queries(int R) {
  std::array<Coord, m> out{};
  int k = 0;
  for (int x : {R / 4, 3 * R / 4})
    for (int y : {-R / 2, R / 2})
      for (int z : {-R / 4, R / 4})
        out[k++] = {x, y, z};
  for (int x : {R / 4, 3 * R / 4})
    for (int z : {-R / 4, R / 4})
      out[k++] = {x, 0, z};
  return out;
}
// Each compatible subset has an even count in every FK cluster. The remaining
// contributing masks have one odd cluster (M) or two odd clusters (M^2).
void color(Table &t, const QSites &roots, const std::vector<double> &mass,
           double V, int active = m) {
  std::array<int, m> key{}, rep{};
  int used = 0, n = 1;
  std::array<int, masks> neutral;
  neutral[0] = 0;
  for (int p = 0; p < active; ++p) {
    int i = 0;
    for (; i < used && key[i] != roots[p]; ++i) {
    }
    if (i == used) {
      key[used] = roots[p];
      rep[used++] = 1 << p;
      continue;
    }
    int flip = rep[i] ^ (1 << p);
    for (int j = 0; j < n; ++j)
      neutral[n + j] = neutral[j] ^ flip;
    n *= 2;
  }
  for (int j = 0; j < n; ++j) {
    auto &out = t[neutral[j]];
    out[0] += 1;
    out[2] += V;
  }
  for (int i = 0; i < used; ++i) {
    double w = mass[key[i]];
    if (w == 0)
      continue;
    for (int j = 0; j < n; ++j)
      t[neutral[j] ^ rep[i]][1] += w;
    for (int k = 0; k < i; ++k) {
      double pair = 2 * w * mass[key[k]];
      if (pair == 0)
        continue;
      int base = rep[i] ^ rep[k];
      for (int j = 0; j < n; ++j)
        t[neutral[j] ^ base][2] += pair;
    }
  }
}
struct Result {
  Table coeff{};
  std::array<double, 4>
      stats{}; // source V, fourth moment, full-box susceptibility, M fourth
               // before color average check
  int count = 0;
};
struct Box {
  Lattice graph;
  std::array<Source, 6> source;
  std::array<std::array<QSites, 2>, 6> query;
  std::vector<double> mass;
  std::vector<int> marked;
  explicit Box(int R) : graph(R, 0, 0), mass(graph.point.size()) {
    if (R < 4 || R % 4)
      throw std::invalid_argument("R must be a positive multiple of four");
    auto src = profile(graph, R, -.5, 0, .5);
    auto qs = queries(R);
    for (int axis = 0; axis < 3; ++axis)
      for (int b = 0; b < 2; ++b) {
        int v = 2 * axis + b, sign = b ? -1 : 1;
        for (auto site : src) {
          auto pt = graph.point[site.u];
          auto p = permute({pt.x, pt.y, pt.z}, axis, sign, false);
          source[v].push_back({graph.id(p[0], p[1], p[2]), site.w});
        }
        for (int f = 0; f < 2; ++f)
          for (int i = 0; i < m; ++i) {
            auto p = permute(qs[i], axis, sign, f);
            query[v][f][i] = graph.id(p[0], p[1], p[2]);
          }
      }
  }
  void measure(FKSampler &fk, Result &r) {
    double chi = 0;
    for (int n : fk.d.p)
      if (n < 0)
        chi += double(n) * n / graph.point.size();
    r.stats[2] += chi;
    for (int v = 0; v < 6; ++v) {
      double V = 0, four = 0, spin = 0;
      for (auto site : source[v]) {
        int root = fk.d.root(site.u);
        if (mass[root] == 0)
          marked.push_back(root);
        mass[root] += site.w;
        spin += site.w * (fk.spin[site.u] ? 1 : -1);
      }
      for (int k : marked) {
        double sq = mass[k] * mass[k];
        V += sq;
        four += sq * sq;
      }
      r.stats[0] += V / 6;
      r.stats[1] += (3 * V * V - 2 * four) / 6;
      r.stats[3] += std::pow(spin, 4) / 6;
      for (auto qs : query[v]) {
        for (int &k : qs)
          k = fk.d.root(k);
        color(r.coeff, qs, mass, V);
      }
      for (int k : marked)
        mass[k] = 0;
      marked.clear();
    }
    ++r.count;
  }
};
void save(std::ostream &out, Result &r, int R, int chain, int block) {
  int32_t header[] = {R, chain, block, r.count};
  out.write(reinterpret_cast<char *>(header), sizeof(header));
  for (double &x : r.stats)
    x /= r.count;
  for (auto &c : r.coeff)
    for (double &x : c)
      x /= 12 * r.count;
  out.write(reinterpret_cast<char *>(r.stats.data()), sizeof(r.stats));
  out.write(reinterpret_cast<char *>(r.coeff.data()), sizeof(r.coeff));
  if (!out)
    throw std::runtime_error("output write failed");
  out.flush();
}
void check() {
  std::vector<double> sums = {.08, .24, .19, 0, .49};
  std::array<int, m> roots = {0, 0, 1, 2, 0, 1, 4, 3, 1, 4, 3, 2};
  double V = std::inner_product(sums.begin(), sums.end(), sums.begin(), 0.);
  Table a{}, expected{};
  color(a, roots, sums, V);
  for (int z = 0; z < 32; ++z) {
    double M = 0;
    for (int j = 0; j < 5; ++j)
      M += sums[j] * ((z >> j & 1) ? 1 : -1);
    for (int mask = 0; mask < masks; ++mask) {
      int prod = 1;
      for (int j = 0; j < m; ++j)
        if ((mask >> j) & 1)
          prod *= ((z >> roots[j] & 1) ? 1 : -1);
      expected[mask][0] += prod / 32.;
      expected[mask][1] += M * prod / 32.;
      expected[mask][2] += M * M * prod / 32.;
    }
  }
  for (int mask = 0; mask < masks; ++mask)
    for (int k = 0; k < 3; ++k)
      if (std::abs(a[mask][k] - expected[mask][k]) > 2e-13)
        throw std::runtime_error("exact FK color test failed");
  std::cout << "exact_5_clusters_12_queries_all_4096_Walsh_coefficients=pass\n";
}
int run(int argc, char **argv) {
  if (argc == 2 && std::string(argv[1]) == "check") {
    check();
    return 0;
  }
  if (argc != 9)
    throw std::invalid_argument(
        "bench|sample R first_chain chains burn blocks draws path");
  std::string mode = argv[1];
  int R = std::stoi(argv[2]), first = std::stoi(argv[3]),
      count = std::stoi(argv[4]), burn = std::stoi(argv[5]),
      nb = std::stoi(argv[6]), draws = std::stoi(argv[7]);
  bool bench = mode == "bench";
  if (!bench && mode != "sample")
    throw std::invalid_argument("unknown mode");
  if (count < 1 || burn < 0 || nb <= 0 || draws <= 0)
    throw std::invalid_argument("invalid schedule");
  std::ofstream file;
  if (!bench) {
    file.open(argv[8], std::ios::binary);
    if (!file)
      throw std::runtime_error("cannot open result");
  }
  double start = elapsed();
  Box b(R);
  for (int c = first; c < first + count; ++c) {
    uint64_t seed = mix(0x70d102bc51200ULL + uint64_t(R) * 16384 + c +
                        (bench ? 0x1000000 : 0));
    FKSampler fk(b.graph, beta, seed);
    if (c % 2 == 0)
      std::fill(fk.spin.begin(), fk.spin.end(), 1);
    for (int j = 0; j < burn; ++j)
      fk.sweep(false);
    for (int block = 0; block < nb; ++block) {
      Result raw;
      for (int j = 0; j < draws; ++j) {
        fk.sweep(false);
        b.measure(fk, raw);
      }
      if (!bench)
        save(file, raw, R, c, block);
    }
  }
  std::cerr << std::setprecision(8) << mode << " R=" << R << " first=" << first
            << " chains=" << count << " CPU=" << elapsed() - start << '\n';
  return 0;
}
} // namespace sparse
int main(int argc, char **argv) {
  try {
    return sparse::run(argc, argv);
  } catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
  }
}
