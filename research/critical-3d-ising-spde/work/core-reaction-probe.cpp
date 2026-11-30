// Self-consistent deterministic fields and independent, bounded heat-bath readouts.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <stdexcept>
#include <sstream>
#include <string>
#include <vector>
namespace frozen {
#include "core-arm-probe.cpp"
}
namespace probe {
using frozen::key;
using frozen::Rng;
using frozen::Spins;
using frozen::U64;
using frozen::core::Detector;
using frozen::core::Grid;
using Vec = std::vector<double>;
using Triple = std::array<int, 3>;
constexpr double beta = frozen::beta;
constexpr int epochs = 28;
struct Cube {
    Grid g;
    int n, d;
    double v;
    std::vector<Triple> pos;
    std::vector<int> orb, mult;
    Vec rootmult;
    std::vector<std::pair<int, int>> free_edges;
    std::vector<int> wall_bonds;
    explicit Cube(int L, int outer = -1)
        : g(L, outer < 0 ? 3 * L : outer), n(g.mobile.size()), d(0), v(8. / (L * L)), orb(g.n, -1),
          wall_bonds(g.n) {
        std::map<Triple, int> ids;
        for (int i : g.mobile) {
            Triple p{std::abs(i % g.side - g.outer), std::abs(i / g.side % g.side - g.outer),
                     std::abs(i / g.side / g.side - g.outer)};
            std::sort(p.begin(), p.end());
            ids.emplace(p, 0);
        }
        for (auto &e : ids) {
            e.second = d++;
            pos.push_back(e.first);
        }
        mult.assign(d, 0);
        for (int i : g.mobile) {
            Triple p{std::abs(i % g.side - g.outer), std::abs(i / g.side % g.side - g.outer),
                     std::abs(i / g.side / g.side - g.outer)};
            std::sort(p.begin(), p.end());
            orb[i] = ids.at(p);
            ++mult[orb[i]];
        }
        for (int j : mult)
            rootmult.push_back(std::sqrt(j));
        for (auto [i, j] : g.edges) {
            if (g.wall[i])
                ++wall_bonds[j];
            else if (g.wall[j])
                ++wall_bonds[i];
            else
                free_edges.emplace_back(i, j);
        }
    }
};
double dot(const Vec &a, const Vec &b) {
    return std::inner_product(a.begin(), a.end(), b.begin(), 0.);
}
// Edwards-Sokal conditionals. Wall bonds are ordinary site fields. Bond clusters
// receive independent exact conditional colors in arbitrary signed site fields.
struct ClusterChain {
    const Cube &c;
    Rng rng;
    Spins spin;
    std::vector<int> parent, label;
    Vec total, mean;
    ClusterChain(const Cube &grid, U64 seed, bool initial)
        : c(grid), rng(seed), spin(c.g.n, initial), parent(c.g.n), label(c.g.n), total(c.g.n),
          mean(c.g.n) {}
    int root(int i) {
        int r = i;
        while (parent[r] >= 0)
            r = parent[r];
        while (i != r) {
            int t = parent[i];
            parent[i] = r;
            i = t;
        }
        return r;
    }
    void step(const Vec &field, Vec *raw = nullptr, Vec *rb = nullptr) {
        for (int i : c.g.mobile) {
            parent[i] = -1;
            total[i] = 0;
        }
        for (auto [i, j] : c.free_edges)
            if (spin[i] == spin[j] && rng.unit() < frozen::bond) {
                int a = root(i), b = root(j);
                if (a != b) {
                    if (parent[a] > parent[b])
                        std::swap(a, b);
                    parent[a] += parent[b];
                    parent[b] = a;
                }
            }
        for (int i : c.g.mobile) {
            label[i] = root(i);
            total[label[i]] += field[i];
        }
        for (int i : c.g.mobile)
            if (parent[i] < 0) {
                mean[i] = std::tanh(total[i]);
                spin[i] = rng.unit() < (1 + mean[i]) / 2;
            }
        if (raw)
            std::fill(raw->begin(), raw->end(), 0.);
        if (rb)
            std::fill(rb->begin(), rb->end(), 0.);
        for (int i : c.g.mobile) {
            spin[i] = spin[label[i]];
            int j = c.orb[i];
            if (raw)
                (*raw)[j] += 2 * spin[i] - 1;
            if (rb)
                (*rb)[j] += mean[label[i]];
        }
        if (raw)
            for (int j = 0; j < c.d; ++j)
                (*raw)[j] /= c.rootmult[j];
        if (rb)
            for (int j = 0; j < c.d; ++j)
                (*rb)[j] /= c.rootmult[j];
    }
};
Vec site_field(const Cube &c, const Vec &m, int wall) {
    Vec f(c.g.n);
    for (int i : c.g.mobile)
        f[i] = wall * beta * c.wall_bonds[i] - c.v * m[c.orb[i]];
    return f;
}
// Regularized empirical Newton step in orthonormal orbit coordinates. The unit
// term is the exact strong-convexity term, including outside the sample span.
Vec newton(const std::vector<Vec> &centered, const Vec &b, double v) {
    Vec x(b.size()), r = b, p = b, ap(b.size());
    double norm = dot(r, r), base = norm;
    for (int k = 0; k < 35 && norm > 1e-10 * base; ++k) {
        ap = p;
        for (const Vec &s : centered) {
            double coef = v * dot(s, p) / (centered.size() - 1);
            for (size_t j = 0; j < p.size(); ++j)
                ap[j] += coef * s[j];
        }
        double alpha = norm / dot(p, ap);
        for (size_t j = 0; j < p.size(); ++j) {
            x[j] += alpha * p[j];
            r[j] -= alpha * ap[j];
        }
        double next = dot(r, r);
        for (size_t j = 0; j < p.size(); ++j)
            p[j] = r[j] + (next / norm) * p[j];
        norm = next;
    }
    return x;
}
Vec solve(const Cube &c, int wall, int phase, int sweeps, std::ostream *log) {
    Vec m(c.d), sum(c.d);
    int kept = 0;
    for (int j = 0; j < c.d; ++j)
        m[j] = wall * (wall > 0 ? .42 : .65) * std::exp(-.4 * (c.g.outer - 1 - c.pos[j][2]));
    ClusterChain chain(c, key(phase, c.g.inner, wall > 0 ? 0 : 1, 0), wall > 0);
    for (int k = 0; k < epochs; ++k) {
        Vec f = site_field(c, m, wall);
        int n = k < 8 ? sweeps / 2 : sweeps;
        for (int it = 0; it < (k ? 8 : 80); ++it)
            chain.step(f);
        std::vector<Vec> snapshots(n, Vec(c.d));
        Vec avg(c.d), rawmean(c.d), rb(c.d);
        for (int it = 0; it < n; ++it) {
            chain.step(f, &snapshots[it], &rb);
            for (int j = 0; j < c.d; ++j) {
                avg[j] += rb[j] / n;
                rawmean[j] += snapshots[it][j] / n;
            }
        }
        for (Vec &s : snapshots)
            for (int j = 0; j < c.d; ++j)
                s[j] -= rawmean[j];
        Vec grad(c.d);
        for (int j = 0; j < c.d; ++j)
            grad[j] = avg[j] - c.rootmult[j] * m[j];
        Vec step = newton(snapshots, grad, c.v);
        double maxstep = 0;
        for (int j = 0; j < c.d; ++j)
            maxstep = std::max(maxstep, std::abs(step[j] / c.rootmult[j]));
        double damping = std::min(k < 8 ? .45 : .32, .14 / std::max(maxstep, 1e-12));
        for (int j = 0; j < c.d; ++j)
            m[j] = std::clamp(m[j] + damping * step[j] / c.rootmult[j], -1., 1.);
        if (k >= epochs / 2) {
            for (int j = 0; j < c.d; ++j)
                sum[j] += m[j];
            ++kept;
        }
        if (log)
            *log << c.g.inner << ',' << wall << ',' << k << ',' << std::sqrt(dot(grad, grad) / c.n)
                 << ',' << maxstep << ',' << damping << '\n';
    }
    for (double &x : sum)
        x /= kept;
    return sum;
}
Vec load_profile(const Cube &c, const std::string &file) {
    std::ifstream in(file);
    if (!in)
        throw std::runtime_error("missing profile");
    std::string line;
    std::getline(in, line);
    Vec m;
    while (std::getline(in, line)) {
        std::replace(line.begin(), line.end(), ',', ' ');
        std::istringstream row(line);
        int l, j, x, y, z, n;
        double plus, minus, mean;
        row >> l >> j >> x >> y >> z >> n >> plus >> minus >> mean;
        if (!row || l != c.g.inner || j != int(m.size()) || j >= c.d || n != c.mult[j] ||
            Triple{x, y, z} != c.pos[j] || !std::isfinite(mean) || std::abs(mean) > 1)
            throw std::runtime_error("profile shape");
        m.push_back(mean);
    }
    if (int(m.size()) != c.d)
        throw std::runtime_error("short profile");
    return m;
}
using Table = std::vector<std::array<double, 7>>;
Table heat_table(const Cube &c, const Vec &m) {
    Table p(c.d);
    for (int j = 0; j < c.d; ++j)
        for (int k = 0; k <= 6; ++k)
            p[j][k] = frozen::core::heat(-c.v * m[j] + beta * (2 * k - 6));
    return p;
}
struct Bounds {
    Spins lo, hi;
    int unequal;
    explicit Bounds(const Cube &c) : lo(c.g.n, 1), hi(c.g.n, 1), unequal(c.n) {
        for (int i : c.g.mobile)
            lo[i] = 0;
    }
};
void advance(const Cube &c, const Table &p, Bounds &s, double age, U64 seed) {
    Rng clock(seed), sites(seed + 1), choices(seed + 2);
    int events = std::poisson_distribution<int>(age * c.n)(clock);
    int d = c.g.side, plane = d * d;
    for (int k = 0; k < events; ++k) {
        int i = c.g.mobile[sites.site(c.n)];
        double u = choices.unit();
        const auto &a = p[c.orb[i]];
        if (s.unequal) {
            s.unequal -= s.hi[i] - s.lo[i];
            s.lo[i] = u < a[frozen::core::neighbours(s.lo, i, d, plane)];
            s.hi[i] = u < a[frozen::core::neighbours(s.hi, i, d, plane)];
            s.unequal += s.hi[i] - s.lo[i];
        } else {
            s.hi[i] = u < a[frozen::core::neighbours(s.hi, i, d, plane)];
            s.lo[i] = s.hi[i];
        }
    }
}
std::array<int, 2> classify(const Cube &c, const Bounds &a, const Bounds &b, U64 seed) {
    Rng rng(seed);
    Detector lo(c.g.core, c.g.edges.size() + c.g.n), hi(c.g.core, c.g.edges.size() + c.g.n);
    double p = -std::expm1(-4 * beta);
    for (auto [i, j] : c.g.edges) {
        if (rng.unit() >= p || !a.hi[i] || !a.hi[j] || !b.hi[i] || !b.hi[j])
            continue;
        hi.edge(i, j);
        if (a.lo[i] && a.lo[j] && b.lo[i] && b.lo[j])
            lo.edge(i, j);
    }
    return {lo.classify(c.g.wall), hi.classify(c.g.wall)};
}
std::array<int, 6> trial(const Cube &c, const Table &p, int sample, int phase, bool extend,
                         Vec *lower_mean = nullptr, Vec *upper_mean = nullptr) {
    double t = 8 * c.g.inner * c.g.inner;
    U64 seed = key(phase, c.g.inner, 0, sample);
    Bounds a(c), b(c);
    advance(c, p, a, t, seed);
    advance(c, p, b, t, seed + 4);
    if (lower_mean)
        for (int i : c.g.mobile) {
            auto j = c.orb[i];
            (*lower_mean)[j] += int(a.lo[i]) + int(b.lo[i]) - 1;
            (*upper_mean)[j] += int(a.hi[i]) + int(b.hi[i]) - 1;
        }
    auto z = classify(c, a, b, seed + 8);
    std::array<int, 6> row{z[0], z[1], z[0], z[1], 0, a.unequal + b.unequal};
    if (extend && z[0] != z[1]) {
        Bounds aa(c), bb(c);
        advance(c, p, aa, 3 * t, seed + 12);
        advance(c, p, bb, 3 * t, seed + 16);
        advance(c, p, aa, t, seed);
        advance(c, p, bb, t, seed + 4);
        auto y = classify(c, aa, bb, seed + 8);
        if (!(z[0] <= y[0] && y[0] <= y[1] && y[1] <= z[1]))
            throw std::runtime_error("coupling inclusion");
        row[2] = y[0];
        row[3] = y[1];
        row[4] = 1;
    }
    if (row[0] > row[1])
        throw std::runtime_error("extremes order");
    return row;
}
void check();
int run(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "check") {
        check();
        return 0;
    }
    if (argc < 3)
        throw std::runtime_error("expected mode and radius");
    std::string mode = argv[1];
    int L = std::stoi(argv[2]);
    if (L != 4 && L != 6)
        throw std::runtime_error("expected production radius 4 or 6");
    Cube c(L);
    double start = double(std::clock()) / CLOCKS_PER_SEC;
    if (mode == "time") {
        Vec m(c.d);
        for (int j = 0; j < c.d; ++j)
            m[j] = .45 * std::exp(-.45 * (3 * L - 1 - c.pos[j][2]));
        ClusterChain sw(c, key(61, L, 0, 0), true);
        auto f = site_field(c, m, 1);
        Vec raw(c.d), rb(c.d);
        int n = 160;
        for (int i = 0; i < n; ++i)
            sw.step(f, &raw, &rb);
        double s = double(std::clock()) / CLOCKS_PER_SEC;
        auto p = heat_table(c, m);
        int ntest = L == 4 ? 12 : 4;
        for (int i = 0; i < ntest; ++i)
            trial(c, p, i, 61, false);
        double t = double(std::clock()) / CLOCKS_PER_SEC;
        std::cout << L << ',' << c.n << ',' << c.d << ',' << (s - start) / n << ','
                  << (t - s) / ntest << '\n';
        return 0;
    }
    if (mode == "fit" && argc == 6) {
        int sweeps = std::stoi(argv[3]);
        std::ofstream log(argv[5]);
        if (sweeps < 4 || !log)
            throw std::runtime_error("invalid fit batch or trace path");
        log << "L,wall,epoch,observed_gradient_rms,max_proposed_step,damping\n";
        Vec plus = solve(c, 1, 62, sweeps, &log), minus = solve(c, -1, 62, sweeps, &log);
        std::ofstream out(argv[4]);
        if (!out)
            throw std::runtime_error("cannot open profile output");
        out << std::setprecision(15) << "L,orbit,x,y,z,multiplicity,fit_plus,fit_minus,frozen_m\n";
        for (int j = 0; j < c.d; ++j)
            out << L << ',' << j << ',' << c.pos[j][0] << ',' << c.pos[j][1] << ',' << c.pos[j][2]
                << ',' << c.mult[j] << ',' << plus[j] << ',' << minus[j] << ','
                << (plus[j] - minus[j]) / 2 << '\n';
    } else if ((mode == "validate" || mode == "recheck") && argc == 7) {
        Vec m = load_profile(c, argv[3]);
        int groups = std::stoi(argv[4]), take = std::stoi(argv[5]);
        auto f = site_field(c, m, 1);
        std::ofstream out(argv[6]);
        if (!out || groups < 1 || take < 1)
            throw std::runtime_error("invalid validation settings");
        out << std::setprecision(12) << "L,batch,orbit,rb_mean\n";
        for (int a = 0; a < groups; ++a) {
            bool long_history = mode == "recheck";
            ClusterChain sw(c, key(long_history ? 67 : 63, L, 0, a), a % 2 == 0);
            for (int i = 0; i < (long_history ? 512 : 96); ++i)
                sw.step(f);
            Vec mean(c.d), rb(c.d);
            for (int i = 0; i < take; ++i) {
                sw.step(f, nullptr, &rb);
                for (int j = 0; j < c.d; ++j)
                    mean[j] += rb[j] / take;
            }
            for (int j = 0; j < c.d; ++j)
                out << L << ',' << a << ',' << j << ',' << mean[j] / c.rootmult[j] << '\n';
        }
    } else if (mode == "refine" && argc == 7) {
        auto table = heat_table(c, load_profile(c, argv[3]));
        std::ifstream first(argv[4]);
        int limit = std::stoi(argv[5]), used = 0;
        std::ofstream out(argv[6]);
        if (!out || !first)
            throw std::runtime_error("cannot open refinement files");
        std::string line;
        std::getline(first, line);
        out << "L,sample,low_4T,high_4T,low_final,high_final,replayed\n";
        int half = L == 4 ? 1536 : 448;
        double t = 8 * L * L;
        for (int i = 0; i < half; ++i) {
            if (!std::getline(first, line))
                throw std::runtime_error("missing preassigned trial");
            std::replace(line.begin(), line.end(), ',', ' ');
            std::istringstream input(line);
            int radius, index, early_lo, early_hi, low, high, old_used, diff;
            input >> radius >> index >> early_lo >> early_hi >> low >> high >> old_used >> diff;
            if (!input || radius != L || index != i)
                throw std::runtime_error("trial mismatch");
            int new_lo = low, new_hi = high, replayed = 0;
            if (low < 2 && high == 2 && used < limit) {
                U64 seed = key(64, L, 0, i);
                Bounds a(c), b(c);
                advance(c, table, a, 4 * t, seed + 20);
                advance(c, table, b, 4 * t, seed + 24);
                advance(c, table, a, 3 * t, seed + 12);
                advance(c, table, b, 3 * t, seed + 16);
                advance(c, table, a, t, seed);
                advance(c, table, b, t, seed + 4);
                auto z = classify(c, a, b, seed + 8);
                new_lo = z[0];
                new_hi = z[1];
                ++used;
                replayed = 1;
                if (!(low <= new_lo && new_lo <= new_hi && new_hi <= high))
                    throw std::runtime_error("8T nested history");
            }
            out << L << ',' << i << ',' << low << ',' << high << ',' << new_lo << ',' << new_hi
                << ',' << replayed << '\n';
        }
    } else if (mode == "zero" && argc == 5) {
        int n = std::stoi(argv[3]);
        auto table = heat_table(c, Vec(c.d, 0.));
        std::ofstream out(argv[4]);
        if (!out || n < 1)
            throw std::runtime_error("invalid control output or count");
        out << "L,sample,low_T,high_T,low_last,high_last,replayed,unequal_spins_T\n";
        for (int i = 0; i < n; ++i) {
            auto z = trial(c, table, i, 66, true);
            out << L << ',' << i;
            for (int x : z)
                out << ',' << x;
            out << '\n';
        }
    } else if (mode == "arm" && argc == 7) {
        Vec m = load_profile(c, argv[3]);
        int n = std::stoi(argv[4]), extended = std::stoi(argv[5]);
        auto p = heat_table(c, m);
        std::string path = argv[6];
        std::ofstream out(path);
        out << "L,sample,low_T,high_T,low_last,high_last,replayed,unequal_spins_T\n";
        auto split = path.rfind(".arm.csv");
        if (split == std::string::npos)
            throw std::runtime_error("arm data path must end in .arm.csv");
        std::ofstream means(path.substr(0, split) + ".heat.csv");
        if (!out || !means || n < 1 || extended < 0 || extended > n)
            throw std::runtime_error("invalid arm settings");
        means << std::setprecision(11) << "L,block,trials,orbit,lower_mean,upper_mean\n";
        Vec lo(c.d), hi(c.d);
        int in_block = 0;
        for (int i = 0; i < n; ++i) {
            auto row = trial(c, p, i, 64, i < extended, &lo, &hi);
            out << L << ',' << i;
            for (int x : row)
                out << ',' << x;
            out << '\n';
            if (i % 16 == 0)
                out.flush();
            ++in_block;
            if (in_block == 32 || i + 1 == n) {
                for (int j = 0; j < c.d; ++j)
                    means << L << ',' << i / 32 << ',' << in_block << ',' << j << ','
                          << lo[j] / (in_block * c.mult[j]) << ',' << hi[j] / (in_block * c.mult[j])
                          << '\n';
                std::fill(lo.begin(), lo.end(), 0.);
                std::fill(hi.begin(), hi.end(), 0.);
                in_block = 0;
            }
        }
    } else
        throw std::runtime_error("invalid mode or arguments");
    std::cerr << mode << " L=" << L
              << " CPU_seconds=" << double(std::clock()) / CLOCKS_PER_SEC - start << '\n';
    return 0;
}
} // namespace probe
int main(int argc, char **argv) {
    try {
        return probe::run(argc, argv);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
namespace probe {
void check() {
    const Vec b{.61, -.14, .28};
    const double v = .5;
    auto exact = [&](const Vec &x) {
        Vec m(3);
        double z = 0;
        for (int mask = 0; mask < 8; ++mask) {
            Vec s(3);
            for (int j = 0; j < 3; ++j)
                s[j] = ((mask >> j) & 1) ? 1 : -1;
            double energy = beta * (s[0] * s[1] + s[1] * s[2]);
            for (int j = 0; j < 3; ++j)
                energy += (b[j] - v * x[j]) * s[j];
            double w = std::exp(energy);
            z += w;
            for (int j = 0; j < 3; ++j)
                m[j] += w * s[j];
        }
        for (double &p : m)
            p /= z;
        return std::make_pair(std::log(z) + v * dot(x, x) / 2, m);
    };
    Vec m(3);
    for (int i = 0; i < 160; ++i) {
        auto f = exact(m).second;
        for (int j = 0; j < 3; ++j)
            m[j] += .4 * (f[j] - m[j]);
    }
    auto x = exact(m);
    double maxerr = 0;
    for (int j = 0; j < 3; ++j) {
        Vec p = m, n = m;
        p[j] += .0001;
        n[j] -= .0001;
        double g = (exact(p).first - exact(n).first) / .0002;
        maxerr = std::max({maxerr, std::abs(m[j] - x.second[j]), std::abs(g)});
        if (exact(p).first <= x.first || exact(n).first <= x.first)
            throw std::runtime_error("convex minimum");
    }
    double zthermo =
        exact(Vec(3, 0))
            .first; // independently integrate the wall magnetization norm in v in Python.
    if (maxerr > 1e-8)
        throw std::runtime_error("small graph fixed point");
    std::cout << std::setprecision(15) << "three_spin_F0=" << zthermo << " Fhalf=" << x.first
              << " m=" << m[0] << ',' << m[1] << ',' << m[2] << " derivative_error=" << maxerr
              << '\n';
    double l = -1, h = 1, bsite = 6 * beta;
    for (int k = 0; k < 70; ++k) {
        double mid = (l + h) / 2;
        if (mid < std::tanh(bsite - v * mid))
            l = mid;
        else
            h = mid;
    }
    double m1 = (l + h) / 2;
    double plus = (1 + m1) / 2, p = -std::expm1(-4 * beta);
    double no = 1 - plus * plus * (1 - std::pow(1 - p, 6));
    double one = plus * plus * 6 * p * std::pow(1 - p, 5);
    frozen::core::Grid g(0, 1);
    Detector det(g.core, 40);
    std::array<double, 3> probs{};
    for (int mask = 0; mask < 64; ++mask) {
        int k = 0;
        det.clear();
        for (int j = 0; j < 6; ++j)
            if (mask & (1 << j)) {
                ++k;
                det.edge(g.edges[j][0], g.edges[j][1]);
            }
        probs[det.classify(g.wall)] += plus * plus * std::pow(p, k) * std::pow(1 - p, 6 - k);
    }
    probs[0] += 1 - plus * plus;
    if (std::abs(probs[0] - no) + std::abs(probs[1] - one) > 1e-12)
        throw std::runtime_error("one spin graph");
    std::cout << "one_spin_m=" << m1
              << " Fhalf=" << std::log(2 * std::cosh(bsite - v * m1)) + v * m1 * m1 / 2
              << " equilibrium_classes=" << no << ',' << one << ',' << 1 - no - one << '\n';
    Cube tiny(1, 1);
    tiny.v = v;
    for (int i = 0; i < tiny.g.n; ++i)
        tiny.g.core[i] = !tiny.g.wall[i];
    Vec profile{m1}, rb(1);
    ClusterChain cluster(tiny, key(65, 1, 0, 0), false);
    cluster.step(site_field(tiny, profile, 1), nullptr, &rb);
    if (std::abs(rb[0] - m1) > 1e-12)
        throw std::runtime_error("cluster mean at fixed point");
    auto table = heat_table(tiny, profile);
    constexpr int samples = 50000;
    std::array<int, 2> hits{};
    for (int i = 0; i < samples; ++i) {
        auto row = trial(tiny, table, i, 65, false);
        for (int j = 0; j < 2; ++j)
            hits[j] += row[j] == frozen::core::two_arms;
    }
    for (int j = 0; j < 2; ++j) {
        double active = plus + (j - plus) * std::exp(-8.);
        double prob = active * active * (1 - std::pow(1 - p, 6) - 6 * p * std::pow(1 - p, 5));
        if (std::abs(hits[j] - samples * prob) > 7 * std::sqrt(samples * prob * (1 - prob)))
            throw std::runtime_error("coupled one-spin clock");
        std::cout << "one_spin_clock_bound=" << j << " hits=" << hits[j] << "/" << samples
                  << " exact_probability=" << prob << '\n';
    }
    for (int L : {4, 6}) {
        Cube c(L);
        if (std::accumulate(c.mult.begin(), c.mult.end(), 0) != c.n)
            throw std::runtime_error("orbit sum");
        std::cout << "geometry=" << L << ',' << c.n << ',' << c.d << '\n';
    }
}
} // namespace probe
