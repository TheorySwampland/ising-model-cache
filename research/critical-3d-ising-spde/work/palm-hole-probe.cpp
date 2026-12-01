// Two independent zero-field SW replicas on the actual punctured cubic graph.
// Their restricted bond union gives a nonnegative exchange-cluster estimator.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <ctime>
#include <fstream>
#include <string>
namespace palm {
constexpr double beta = .221654626;
constexpr int sources = 2, kinds = 4, fields = 15;
using M = std::array<double, sources>;
using Pair = std::array<int, 2>;
using Obs = std::array<double, fields>;
using C = std::array<int, 3>;
uint64_t mix(uint64_t x) {
  x += 0x9e3779b97f4a7c15ULL;
  x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
  return x ^ (x >> 31);
}
double cpu() { return double(std::clock()) / CLOCKS_PER_SEC; }
C endpoint(int a, int sign, int normal, int f = 0, int g = 0) {
  C p{};
  p[a] = normal * sign;
  p[(a + 1) % 3] = f;
  p[(a + 2) % 3] = g;
  return p;
}
struct Geometry {
  Lattice grid;
  std::vector<std::pair<int, M>> source;
  std::array<std::vector<Pair>, kinds> pairs;
  std::vector<int> endpoint_ids;
  std::array<int, 6> star{};
  int removed = 0, R, d;
  Geometry(int rh, int dh) : grid(rh, 0, 0), R(rh), d(dh) {
    if (R < 4 || d < 1 || d > R / 4)
      throw std::invalid_argument("unsupported cavity geometry");
    std::vector<char> hole(grid.point.size());
    M sum{};
    for (int j = 0; j < (int)grid.point.size(); ++j) {
      auto p = grid.point[j];
      hole[j] = std::max({abs(p.x), abs(p.y), abs(p.z)}) < d;
      removed += hole[j];
      if (hole[j])
        continue;
      double radius = std::sqrt(double(p.x * p.x + p.y * p.y + p.z * p.z)) / R;
      M w{};
      for (int s = 0; s < sources; ++s) {
        double center = s == 0 ? .575 : .775;
        double t = (radius - center) / .175;
        if (std::abs(t) < 1)
          w[s] = std::exp(1 - 1 / (1 - t * t));
        sum[s] += w[s];
      }
      if (w[0] || w[1])
        source.emplace_back(j, w);
    }
    for (auto &site : source)
      for (int s = 0; s < sources; ++s)
        site.second[s] /= sum[s];
    auto &edges = grid.edge;
    edges.erase(std::remove_if(edges.begin(), edges.end(),
                               [&](Edge e) { return hole[e.a] || hole[e.b]; }),
                edges.end());
    std::vector<int> index(grid.point.size(), -1);
    auto id = [&](C p) {
      int v = grid.id(p[0], p[1], p[2]);
      if (hole[v])
        throw std::runtime_error("query in cavity");
      if (index[v] < 0) {
        index[v] = endpoint_ids.size();
        endpoint_ids.push_back(v);
      }
      return index[v];
    };
    int patch = (d - 1) / 2;
    for (int a = 0; a < 3; ++a)
      for (int sg = 0; sg < 2; ++sg)
        star[2 * a + sg] = id(endpoint(a, sg ? 1 : -1, d));
    for (int a = 0; a < 3; ++a) {
      pairs[0].push_back({id(endpoint(a, -1, d)), id(endpoint(a, 1, d))});
      for (int b = 0; b < a; ++b)
        for (int i : {-1, 1})
          for (int j : {-1, 1})
            pairs[1].push_back({id(endpoint(a, i, d)), id(endpoint(b, j, d))});
      for (int i : {-1, 1})
        for (int k = 1; k <= 2; ++k)
          for (int sign : {-1, 1}) {
            auto p = endpoint(a, i, d), q = p;
            q[(a + k) % 3] += sign;
            pairs[2].push_back({id(p), id(q)});
          }
      for (int f = -patch; f <= patch; ++f)
        for (int g = -patch; g <= patch; ++g)
          for (int h = -patch; h <= patch; ++h)
            for (int l = -patch; l <= patch; ++l)
              pairs[3].push_back(
                  {id(endpoint(a, -1, d, f, g)), id(endpoint(a, 1, d, h, l))});
    }
    if (removed != (2 * d - 1) * (2 * d - 1) * (2 * d - 1))
      throw std::runtime_error("wrong cavity size");
  }
};
struct ClusterMass {
  std::vector<M> mass;
  std::vector<int> marked;
  explicit ClusterMass(int n) : mass(n) {}
  void reset() {
    for (int i : marked)
      mass[i] = {};
    marked.clear();
  }
  void add(int i, const M &w) {
    if (mass[i][0] == 0 && mass[i][1] == 0)
      marked.push_back(i);
    for (int s = 0; s < sources; ++s)
      mass[i][s] += w[s];
  }
  M second() const {
    M v{};
    for (int i : marked)
      for (int s = 0; s < sources; ++s)
        v[s] += mass[i][s] * mass[i][s];
    return v;
  }
};
struct Sum {
  std::array<std::array<Obs, kinds>, sources> data{};
  M V{}, spinV{};
  std::array<std::array<double, 4>, sources> rein{};
  double wall = 0, chi = 0;
  int count = 0;
};
struct At {
  std::array<int, 3> root;
  bool sector;
};
struct Chain {
  Geometry &g;
  FKSampler a, b;
  DSU ex;
  std::array<ClusterMass, 3> m;
  std::vector<At> pt;
  Chain(Geometry &geo, uint64_t seed, int c)
      : g(geo), a(g.grid, beta, mix(seed)), b(g.grid, beta, mix(seed + 1)),
        ex(g.grid.point.size()),
        m{ClusterMass(g.grid.point.size()), ClusterMass(g.grid.point.size()),
          ClusterMass(g.grid.point.size())},
        pt(g.endpoint_ids.size()) {
    if (c % 4 == 0 || c % 4 == 2)
      std::fill(a.spin.begin(), a.spin.end(), 1);
    if (c % 4 == 0 || c % 4 == 3)
      std::fill(b.spin.begin(), b.spin.end(), 1);
  }
  void burn(int n) {
    for (int i = 0; i < n; ++i) {
      a.sweep(false);
      b.sweep(false);
    }
  }
  static void recolor(FKSampler &k) {
    for (int i = 0; i < (int)k.spin.size(); ++i)
      if (k.d.p[i] < 0)
        k.color[i] = k.rng.bit();
    for (int i = 0; i < (int)k.spin.size(); ++i)
      k.spin[i] = k.color[k.d.root(i)];
  }
  void reinsertion(Sum &out, const M &va, const M &vb) {
    std::array<double, 2> W{};
    std::array<M, 2> extra{};
    for (int r = 0; r < 2; ++r) {
      std::array<int, 6> root{}, count{};
      int nr = 0;
      for (int k : g.star) {
        int j = 0;
        for (; j < nr && root[j] != pt[k].root[r]; ++j) {
        }
        if (j == nr)
          root[nr++] = pt[k].root[r];
        ++count[j];
      }
      W[r] = 1 / std::pow(std::cosh(beta), 6);
      M force{}, sq{};
      for (int j = 0; j < nr; ++j) {
        W[r] *= std::cosh(beta * count[j]);
        double t = std::tanh(beta * count[j]);
        for (int s = 0; s < sources; ++s) {
          double v = m[r].mass[root[j]][s] * t;
          force[s] += v;
          sq[s] += v * v;
        }
      }
      for (int s = 0; s < sources; ++s)
        extra[r][s] = force[s] * force[s] - sq[s];
    }
    out.wall += (W[0] + W[1]) / 2;
    for (int s = 0; s < sources; ++s)
      out.rein[s][3] += .5 * ((va[s] - vb[s]) * (W[0] - W[1]) +
                              W[0] * extra[0][s] + W[1] * extra[1][s]);
    static const double t = std::tanh(beta);
    static const std::array<double, 3> power = {t * t, std::pow(t, 4),
                                                std::pow(t, 6)};
    for (int mask = 1; mask < 64; ++mask) {
      int deg = __builtin_popcount(unsigned(mask));
      if (deg % 2)
        continue;
      std::array<int, 6> key{}, member{};
      int n = 0;
      for (int j = 0; j < 6; ++j)
        if (mask & (1 << j)) {
          int p = g.star[j], r = pt[p].root[2], k = 0;
          for (; k < n && key[k] != r; ++k) {
          }
          if (k < n) {
            key[k] = key[--n];
            member[k] = member[n];
          } else {
            key[n] = r;
            member[n++] = p;
          }
        }
      if (n != 2 || pt[member[0]].sector == pt[member[1]].sector)
        continue;
      for (int s = 0; s < sources; ++s)
        out.rein[s][deg / 2 - 1] += 4 * power[deg / 2 - 1] *
                                    m[2].mass[key[0]][s] * m[2].mass[key[1]][s];
    }
  }
  void step(Sum &out) {
    a.d.clear();
    b.d.clear();
    ex.clear();
    for (auto &mm : m)
      mm.reset();
    for (auto [i, j] : g.grid.edge) {
      bool eqA = a.spin[i] == a.spin[j], eqB = b.spin[i] == b.spin[j];
      bool A = eqA && a.rng.unit() < a.p, B = eqB && b.rng.unit() < b.p;
      if (A)
        a.d.join(i, j);
      if (B)
        b.d.join(i, j);
      if (eqA && eqB && (A || B))
        ex.join(i, j);
    }
    M sa{}, sb{}, overlap{};
    for (const auto &[i, w] : g.source) {
      m[0].add(a.d.root(i), w);
      m[1].add(b.d.root(i), w);
      m[2].add(ex.root(i), w);
      for (int s = 0; s < sources; ++s) {
        sa[s] += w[s] * (a.spin[i] ? 1 : -1);
        sb[s] += w[s] * (b.spin[i] ? 1 : -1);
        overlap[s] += w[s] * (a.spin[i] == b.spin[i] ? 1 : -1);
      }
    }
    M va = m[0].second(), vb = m[1].second();
    for (int s = 0; s < sources; ++s) {
      out.V[s] += (va[s] + vb[s]) / 2;
      out.spinV[s] += (sa[s] * sa[s] + sb[s] * sb[s]) / 2;
    }
    double ctot = 0;
    for (int z : a.d.p)
      if (z < 0)
        ctot += double(z) * z;
    for (int z : b.d.p)
      if (z < 0)
        ctot += double(z) * z;
    out.chi +=
        (ctot - 2 * g.removed) / (2. * (g.grid.point.size() - g.removed));
    for (int k = 0; k < (int)pt.size(); ++k) {
      int i = g.endpoint_ids[k];
      pt[k] = {{a.d.root(i), b.d.root(i), ex.root(i)},
               bool(a.spin[i] ^ b.spin[i])};
    }
    if (g.d == 1)
      reinsertion(out, va, vb);
    for (int kind = 0; kind < kinds; ++kind) {
      std::array<Obs, sources> part{};
      for (auto [u, v] : g.pairs[kind]) {
        const auto &U = pt[u];
        const auto &W = pt[v];
        bool ia = U.root[0] == W.root[0], ib = U.root[1] == W.root[1],
             opp = U.sector != W.sector;
        for (int s = 0; s < sources; ++s) {
          double au = m[0].mass[U.root[0]][s], av = m[0].mass[W.root[0]][s],
                 bu = m[1].mass[U.root[1]][s], bv = m[1].mass[W.root[1]][s];
          double ux = m[2].mass[U.root[2]][s], vx = m[2].mass[W.root[2]][s];
          double positive = opp ? 4 * ux * vx : 0.;
          auto &o = part[s];
          o[0] += positive;
          o[1] += .5 * (va[s] - vb[s]) * (int(ia) - int(ib)) +
                  (ia ? 0. : au * av) + (ib ? 0. : bu * bv);
          o[2] += (au + bu) / 2;
          o[3] += (av + bv) / 2;
          o[4] += (au * bv + bu * av) / 2;
          o[5] += (int(ia) + int(ib)) / 2.;
          o[6] += positive > 0;
          o[7] += opp;
          o[8] += positive * positive;
          o[9] += .5 * (int(ia) * va[s] + int(ib) * vb[s]) +
                  (ia ? 0. : au * av) + (ib ? 0. : bu * bv);
          if (opp) {
            o[10] += ux;
            o[11] += vx;
            o[12] += std::sqrt(ux * vx);
            double z = (U.sector ? -1 : 1) * overlap[s];
            double f = z == 0 ? .5 : double(z > 0);
            o[13] += ux * f;
            o[14] += vx * f;
          }
        }
      }
      for (int s = 0; s < sources; ++s)
        for (int k = 0; k < fields; ++k)
          out.data[s][kind][k] += part[s][k] / g.pairs[kind].size();
    }
    recolor(a);
    recolor(b);
    ++out.count;
  }
};
void calibrate_legs(Geometry &g, int first, int n, int burn, int blocks,
                    int draws, bool bench) {
  if (g.d != 1)
    throw std::invalid_argument(
        "leg calibration uses the single physical vacancy");
  constexpr int entries = 10;
  double t = std::tanh(beta);
  if (!bench)
    std::cout << "R,chain,block,draws,source,leg_D,weighted_center,weighted_"
                 "neighbor,star_weight,even2,even4,even6,odd1,odd3,odd5\n";
  std::cout << std::setprecision(17);
  for (int c = first; c < first + n; ++c) {
    FKSampler fk(g.grid, beta,
                 mix(0xfc2935a1700ULL + uint64_t(g.R) * 65536 + c +
                     (bench ? 0x1000000000ULL : 0)));
    if (c % 2 == 0)
      std::fill(fk.spin.begin(), fk.spin.end(), 1);
    for (int i = 0; i < burn; ++i)
      fk.sweep(false);
    ClusterMass mass(g.grid.point.size());
    for (int b = 0; b < blocks; ++b) {
      std::array<std::array<double, entries>, sources> total{};
      for (int l = 0; l < draws; ++l) {
        fk.sweep(false);
        mass.reset();
        for (const auto &[i, weight] : g.source)
          mass.add(fk.d.root(i), weight);
        std::array<int, 6> root{}, count{}, pos{};
        int nr = 0;
        for (int k = 0; k < 6; ++k) {
          int r = fk.d.root(g.endpoint_ids[g.star[k]]), j = 0;
          for (; j < nr && root[j] != r; ++j) {
          }
          if (j == nr)
            root[nr++] = r;
          pos[k] = j;
          ++count[j];
        }
        double W = 1 / std::pow(std::cosh(beta), 6);
        M center{}, base{}, uncoupled{};
        double meanbias = 0;
        for (int j = 0; j < nr; ++j) {
          double z = std::tanh(beta * count[j]);
          W *= std::cosh(beta * count[j]);
          meanbias += count[j] * z / 6.;
          for (int s = 0; s < sources; ++s) {
            double w = mass.mass[root[j]][s];
            center[s] += w * z;
            base[s] += w * count[j] / 6.;
            uncoupled[s] += count[j] * w * (1 - z * z) / 6.;
          }
        }
        std::array<double, 3> even{};
        std::array<M, 3> odd{};
        for (int mask = 1; mask < 64; ++mask) {
          int parity = 0;
          for (int k = 0; k < 6; ++k)
            if (mask & (1 << k))
              parity ^= 1 << pos[k];
          int degree = __builtin_popcount(unsigned(mask));
          if (!parity)
            ++even[degree / 2 - 1];
          else if (!(parity & (parity - 1))) {
            int q = __builtin_ctz(unsigned(parity));
            for (int s = 0; s < sources; ++s)
              odd[(degree - 1) / 2][s] += mass.mass[root[q]][s];
          }
        }
        double balance = 1;
        for (int j = 0; j < 3; ++j)
          balance += std::pow(t, 2 * j + 2) * even[j];
        if (std::abs(balance - W) > 3e-14)
          throw std::runtime_error("star even polynomial lost normalization");
        for (int s = 0; s < sources; ++s) {
          double f0 = W * center[s],
                 fn = W * (uncoupled[s] + meanbias * center[s]);
          double f0check = 0, fncheck = 0;
          for (int j = 0; j < 3; ++j) {
            int k = 2 * j + 1;
            f0check += std::pow(t, k) * odd[j][s];
            fncheck += (k * std::pow(t, k - 1) + (6 - k) * std::pow(t, k + 1)) *
                       odd[j][s] / 6.;
          }
          if (std::max(std::abs(f0check - f0), std::abs(fncheck - fn)) > 2e-12)
            throw std::runtime_error("star odd moment mismatch");
          auto &v = total[s];
          v[0] += base[s];
          v[1] += f0;
          v[2] += fn;
          v[3] += W;
          for (int j = 0; j < 3; ++j) {
            v[4 + j] += even[j];
            v[7 + j] += odd[j][s];
          }
        }
      }
      if (!bench)
        for (int s = 0; s < sources; ++s) {
          std::cout << g.R << ',' << c << ',' << b << ',' << draws << ',' << s;
          for (double x : total[s])
            std::cout << ',' << x / draws;
          std::cout << '\n';
        }
      if (!bench)
        std::cout.flush();
    }
  }
}

int run(int ac, char **av) {
  if (ac != 9)
    throw std::invalid_argument(
        "bench|sample R d first_chains num_chains burn blocks draws");
  std::string mode = av[1];
  int R = std::stoi(av[2]), d = std::stoi(av[3]), first = std::stoi(av[4]),
      n = std::stoi(av[5]), burn = std::stoi(av[6]), blocks = std::stoi(av[7]),
      draws = std::stoi(av[8]);
  if (mode == "leg" || mode == "leg-bench") {
    double tic = cpu();
    Geometry g(R, d);
    calibrate_legs(g, first, n, burn, blocks, draws, mode == "leg-bench");
    std::cerr << std::setprecision(8) << mode << " R=" << R
              << " first=" << first << " chains=" << n << " CPU=" << cpu() - tic
              << '\n';
    return 0;
  }
  bool bench = mode == "bench";
  if (!bench && mode != "sample")
    throw std::invalid_argument("unknown mode");
  double start = cpu();
  Geometry g(R, d);
  if (!bench)
    std::cout << "R,d,side,deleted,chain,block,draws,source,kind,pair_count,V,"
                 "spin_V,chi,positive,direct,leg_u,leg_v,cross_leg_product,G_"
                 "uv,hit,sector_split,positive_squared,joint,op_leg_u,op_leg_v,"
                 "op_sqrt,bin_u,bin_v,palm_weight,reinsertion_2,reinsertion_4,"
                 "reinsertion_6,reinsertion_direct\n";
  std::cout << std::setprecision(17);
  for (int c = first; c < first + n; ++c) {
    auto seed = 0xa91b7c1e500ULL + uint64_t(R) * 65536 + uint64_t(d) * 512 +
                4 * c + (bench ? 0x1000000000ULL : 0);
    Chain chain(g, seed, c);
    chain.burn(burn);
    for (int t = 0; t < blocks; ++t) {
      Sum s;
      for (int j = 0; j < draws; ++j)
        chain.step(s);
      if (!bench)
        for (int z = 0; z < sources; ++z)
          for (int k = 0; k < kinds; ++k) {
            std::cout << R << ',' << d << ',' << 2 * R + 1 << ',' << g.removed
                      << ',' << c << ',' << t << ',' << s.count << ',' << z
                      << ',' << k << ',' << g.pairs[k].size() << ','
                      << s.V[z] / s.count << ',' << s.spinV[z] / s.count << ','
                      << s.chi / s.count;
            for (double x : s.data[z][k])
              std::cout << ',' << x / s.count;
            std::cout << ',' << s.wall / s.count;
            for (double x : s.rein[z])
              std::cout << ',' << x / s.count;
            std::cout << '\n';
          }
      if (!bench)
        std::cout.flush();
    }
  }
  std::cerr << std::setprecision(8) << mode << " R=" << R << " d=" << d
            << " first=" << first << " chains=" << n << " CPU=" << cpu() - start
            << '\n';
  return 0;
}
} // namespace palm
int main(int ac, char **av) {
  try {
    return palm::run(ac, av);
  } catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
  }
}
