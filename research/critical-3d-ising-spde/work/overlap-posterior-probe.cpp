// Exact discrete overlap and genie posteriors of two independent free Ising boxes.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

namespace overlap {
using Vec = std::vector<double>;
using Mat = std::vector<Vec>;
using Mask = unsigned;
using Engine = std::mt19937_64;
constexpr double beta_star = .221654626;
constexpr std::array<double, 5> strengths{.00390625, .0625, .25, 1., 4.};
constexpr int groups = 48;
int bits(Mask mask) {
    return __builtin_popcount(mask);
}
double cpu() {
    return double(std::clock()) / CLOCKS_PER_SEC;
}
double dot(const Vec &a, const Vec &b) {
    return std::inner_product(a.begin(), a.end(), b.begin(), 0.);
}
Vec multiply(const Mat &a, const Vec &b) {
    Vec y(a.size());
    for (size_t i = 0; i < a.size(); ++i)
        y[i] = dot(a[i], b);
    return y;
}
void check_near(double a, double b, const char *label, double tolerance = 3e-9) {
    if (std::abs(a - b) > tolerance * (1 + std::abs(a) + std::abs(b)))
        throw std::runtime_error(std::string(label) + ": " + std::to_string(a) + " vs " +
                                 std::to_string(b));
}
void walsh(Vec &a) {
    for (size_t n = 1; n < a.size(); n *= 2)
        for (size_t i = 0; i < a.size(); i += 2 * n)
            for (size_t j = i; j < i + n; ++j) {
                double x = a[j], y = a[j + n];
                a[j] = x + y;
                a[j + n] = x - y;
            }
}
Mat cholesky_shift(const Mat &a, double s) {
    int n = int(a.size());
    Mat l(n, Vec(n));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j <= i; ++j) {
            double v = (i == j) + s * a[i][j];
            for (int k = 0; k < j; ++k)
                v -= l[i][k] * l[j][k];
            l[i][j] = i == j ? std::sqrt(v) : v / l[j][j];
        }
    return l;
}
Vec solve(const Mat &l, Vec b) {
    int n = int(l.size());
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < i; ++j)
            b[i] -= l[i][j] * b[j];
        b[i] /= l[i][i];
    }
    for (int i = n - 1; i >= 0; --i) {
        for (int j = i + 1; j < n; ++j)
            b[i] -= l[j][i] * b[j];
        b[i] /= l[i][i];
    }
    return b;
}
using Features = std::array<double, 8>;
struct Box {
    int dx, dy, dz, n, ne = 0;
    Mask states, full;
    double beta, chi = 0, J = 0, sum_spin2 = 0, sum_overlap2 = 0, deficit = 0;
    Vec spin, cdf, spin_walsh, partition, subset_two, prior, phi, ap, am, total_prior;
    Mat G, Q;
    Vec phi_cov, mark_cov;
    std::vector<Features> feature;
    Box(int x, int y, int z, double b) : dx(x), dy(y), dz(z), n(x * y * z), beta(b) {
        if (n <= 0 || n > 18 || std::min({x, y, z}) <= 0 || b < 0)
            throw std::runtime_error(
                "shape must have 1..18 sites, positive lengths and nonnegative beta");
        states = 1u << n;
        full = states - 1;
        std::vector<Mask> adj(n);
        auto add = [&](int i, int j) {
            adj[i] |= 1u << j;
            adj[j] |= 1u << i;
            ++ne;
        };
        for (int k = 0; k < z; ++k)
            for (int j = 0; j < y; ++j)
                for (int i = 0; i < x; ++i) {
                    int v = (k * y + j) * x + i;
                    if (i)
                        add(v, v - 1);
                    if (j)
                        add(v, v - x);
                    if (k)
                        add(v, v - x * y);
                }
        std::vector<int> edges(states), pop(states);
        for (Mask m = 1; m < states; ++m) {
            Mask q = m & (m - 1);
            int i = __builtin_ctz(m);
            edges[m] = edges[q] + bits(q & adj[i]);
            pop[m] = pop[q] + 1;
        }
        spin.resize(states);
        Vec weight(2 * ne + 1);
        for (int k = -ne; k <= ne; ++k)
            weight[k + ne] = std::exp(2 * b * k);
        double Z = 0, m4 = 0;
        for (Mask m = 0; m < states; ++m) {
            int same = edges[m] + edges[full ^ m], v = 2 * pop[m] - n;
            double w = std::exp(b * (2 * same - ne));
            spin[m] = w;
            Z += w;
            sum_spin2 += w * v * v;
            m4 += w * v * v * v * v;
        }
        for (double &v : spin)
            v /= Z;
        sum_spin2 /= Z;
        chi = sum_spin2 / n;
        J = chi * chi / n;
        deficit = 3 - m4 / (Z * sum_spin2 * sum_spin2);
        cdf.resize(states);
        std::partial_sum(spin.begin(), spin.end(), cdf.begin());
        cdf.back() = 1.;
        spin_walsh = spin;
        walsh(spin_walsh);
        G = Mat(n, Vec(n));
        Q = G;
        phi_cov.resize(n);
        mark_cov.resize(n);
        for (int i = 0; i < n; ++i) {
            double row = 0;
            for (int j = 0; j < n; ++j) {
                double g = spin_walsh[(1u << i) ^ (1u << j)];
                G[i][j] = g;
                Q[i][j] = g * g;
                row += g;
                phi_cov[i] += g * g;
                sum_overlap2 += g * g;
            }
            mark_cov[i] = row * row / sum_spin2;
        }
        for (double &v : phi_cov)
            v /= std::sqrt(sum_overlap2);
        partition.resize(states);
        subset_two.resize(states);
        for (Mask s = 0; s < states; ++s) {
            double zz = 0, jj = 0;
            Mask p = s;
            while (true) {
                int energy = 2 * (edges[p] + edges[s ^ p]) - edges[s];
                int mag = 2 * pop[p] - pop[s];
                double w = weight[ne + energy];
                zz += w;
                jj += w * mag * mag;
                if (!p)
                    break;
                p = (p - 1) & s;
            }
            partition[s] = zz;
            subset_two[s] = jj / zz;
        }
        prior.resize(states);
        phi.resize(states);
        ap.resize(states);
        am.resize(states);
        feature.resize(states);
        total_prior.resize(n + 1);
        Vec wp(states), wu(states);
        double norm = 0, phi2 = 0, cross = 0;
        for (Mask s = 0; s < states; ++s) {
            Mask c = s ^ full;
            double w = partition[s] * partition[c] / (Z * Z);
            norm += w;
            prior[s] = w;
            total_prior[pop[s]] += w;
            double p = (2 * pop[s] - n) / std::sqrt(sum_overlap2);
            phi[s] = p;
            phi2 += w * p * p;
            double A = 2 * subset_two[s] / sum_spin2, D = 2 * subset_two[c] / sum_spin2;
            ap[s] = A;
            am[s] = D;
            double even = (A + D) / 2 - 1, odd = (A - D) / 2;
            double product = odd * odd - even * even;
            cross += w * product;
            feature[s] = {w,       w * p,       w * p * p,   w * even,
                          w * odd, w * product, w * p * odd, w * p * even};
            wp[s] = w * A;
            wu[s] = w;
        }
        check_near(norm, 1, "sum of complementary partitions");
        check_near(phi2, 1, "overlap variance");
        check_near(cross, deficit / 2, "complementary-square covariance");
        walsh(wp);
        walsh(wu);
        check_near(wp[0], 1, "source-square mean");
        for (int i = 0; i < n; ++i)
            check_near(-wp[1u << i], mark_cov[i], "square/overlap one-site covariance");
        for (Mask s = 0; s < states; ++s)
            check_near(wu[s], spin_walsh[s] * spin_walsh[s], "all overlap Walsh coefficients");
    }
    Mask draw(Engine &gen) const {
        double u = std::generate_canonical<double, 53>(gen);
        return std::lower_bound(cdf.begin(), cdf.end(), u) - cdf.begin();
    }
};
struct Regression {
    const Box &b;
    double t, s, eta, risk, genie_risk = 0, linear_L, weight_second;
    Vec wphi, wmark;
    Mat genie_kernel;
    Regression(const Box &box, double strength)
        : b(box), t(strength), s(t / b.J), eta(std::sqrt(s)) {
        Mat l = cholesky_shift(b.Q, s);
        wphi = solve(l, b.phi_cov);
        wmark = solve(l, b.mark_cov);
        risk = 1 - s * dot(b.phi_cov, wphi);
        linear_L = s * dot(b.mark_cov, wmark);
        for (double &x : wphi)
            x *= eta;
        for (double &x : wmark)
            x *= eta;
        auto g = cholesky_shift(b.G, s);
        for (int i = 0; i < b.n; ++i) {
            genie_kernel.push_back(solve(g, b.G[i]));
            genie_risk += dot(b.G[i], genie_kernel.back()) / b.sum_overlap2;
        }
        double tanh = std::tanh(s), total = 0;
        for (Mask m = 0; m < b.states; ++m) {
            double a = b.spin_walsh[m];
            total += std::pow(tanh, bits(m)) * a * a * a * a;
        }
        weight_second = std::pow(std::cosh(s), b.n) * total;
    }
};
struct Posterior {
    double mean = 0, var = 0, even = 0, odd = 0, cov = 0, cov_odd_phi = 0, cov_even_phi = 0, gm = 0,
           gv = 0, logL = 0;
};
// Normalize each site's two Gaussian factors by its larger one, then contract
// two half-mask lookup tables. The same weights serve the overlap and genie sums.
void expand(Vec &weights, const Vec &h, int start, int count) {
    weights[0] = 1;
    for (int i = 0; i < count; ++i) {
        double x = h[i + start], a = x > 0 ? std::exp(-2 * x) : 1, b = x < 0 ? std::exp(2 * x) : 1;
        int step = 1 << i;
        for (int j = 0; j < step; ++j) {
            double old = weights[j];
            weights[j] = old * a;
            weights[j + step] = old * b;
        }
    }
}
using Marginal = std::array<double, 3>;
using Sites = std::array<Marginal, 18>;
template <bool genie, bool spatial = false>
Posterior posterior(const Box &b, const Regression &reg, const Vec &z, Mask tau, Vec &lo, Vec &hi,
                    Sites *site_totals = nullptr) {
    Vec h = z;
    double offset = 0;
    for (double &x : h) {
        x *= reg.eta;
        offset += std::abs(x);
    }
    int split = b.n / 2;
    expand(lo, h, 0, split);
    expand(hi, h, split, b.n - split);
    Features total{};
    double g0 = 0, g1 = 0, g2 = 0;
    std::vector<Marginal> lm, hm;
    if constexpr (spatial) {
        lm.resize(lo.size());
        hm.resize(hi.size());
    }
    Mask flip = b.full ^ tau;
    for (Mask j = 0; j < hi.size(); ++j) {
        Features inner{};
        double v0 = 0, v1 = 0, v2 = 0;
        Mask base = j << split;
        for (Mask i = 0; i < lo.size(); ++i) {
            Mask m = base + i;
            double w = lo[i];
            const auto &f = b.feature[m];
            for (size_t k = 0; k < f.size(); ++k)
                inner[k] += w * f[k];
            if constexpr (spatial) {
                lm[i][0] += hi[j] * f[0];
                lm[i][1] += hi[j] * f[3];
                lm[i][2] += hi[j] * f[4];
            }
            if constexpr (genie) {
                double weight = w * b.spin[m ^ flip], y = b.phi[m];
                v0 += weight;
                v1 += weight * y;
                v2 += weight * y * y;
            }
        }
        for (size_t k = 0; k < inner.size(); ++k)
            total[k] += hi[j] * inner[k];
        if constexpr (spatial)
            hm[j] = {inner[0], inner[3], inner[4]};
        if constexpr (genie) {
            g0 += hi[j] * v0;
            g1 += hi[j] * v1;
            g2 += hi[j] * v2;
        }
    }
    double den = total[0];
    for (double &x : total)
        x /= den;
    Posterior q;
    q.mean = total[1];
    q.var = total[2] - q.mean * q.mean;
    q.even = total[3];
    q.odd = total[4];
    q.cov = total[5] - (q.odd * q.odd - q.even * q.even);
    q.cov_odd_phi = total[6] - q.mean * q.odd;
    q.cov_even_phi = total[7] - q.mean * q.even;
    q.logL = std::log(den) + offset - .5 * reg.s * b.n;
    if constexpr (spatial) {
        double ao = 0, bo = 0;
        for (int i = 0; i < b.n; ++i) {
            bool left = i < split;
            const auto &table = left ? lm : hm;
            const auto &weights = left ? lo : hi;
            Mask bit = 1u << (left ? i : i - split);
            Marginal plus{};
            for (Mask m = 0; m < table.size(); ++m)
                if (m & bit)
                    for (int k = 0; k < 3; ++k)
                        plus[k] += weights[m] * table[m][k] / den;
            double cov_even = 2 * (plus[1] - q.even * plus[0]),
                   cov_odd = 2 * (plus[2] - q.odd * plus[0]);
            double ca = cov_odd + cov_even, cb = cov_odd - cov_even;
            if (std::min(ca, cb) < -2e-9)
                throw std::runtime_error("negative one-site marked covariance");
            (*site_totals)[i][0] += ca;
            (*site_totals)[i][1] += cb;
            (*site_totals)[i][2] += ca * cb / b.J;
            ao += ca;
            bo += cb;
        }
        check_near(ao / std::sqrt(b.sum_overlap2), q.cov_odd_phi + q.cov_even_phi,
                   "sum of signed plus site covariances");
        check_near(bo / std::sqrt(b.sum_overlap2), q.cov_odd_phi - q.cov_even_phi,
                   "sum of signed minus site covariances");
    }
    if constexpr (genie) {
        q.gm = g1 / g0;
        q.gv = g2 / g0 - q.gm * q.gm;
    }
    if (q.var < -1e-9 || q.cov < b.sum_overlap2 / (b.sum_spin2 * b.sum_spin2) * q.var - 1e-9 ||
        q.gv < -1e-9)
        throw std::runtime_error("negative posterior variance or FKG covariance");
    return q;
}
double scalar_mean(const Box &b, const Regression &reg, double z) {
    double den = 0, num = 0;
    for (int i = 0; i <= b.n; ++i) {
        int mag = 2 * i - b.n;
        double residual = z - reg.eta * mag / std::sqrt(b.n);
        double w = b.total_prior[i] * std::exp(-.5 * residual * residual);
        den += w;
        num += w * mag;
    }
    return num / (den * std::sqrt(b.sum_overlap2));
}
constexpr std::array<const char *, 26> fields{"risk",
                                              "genie_risk",
                                              "nonlinear_gain",
                                              "genie_nonlinear_gain",
                                              "genie_gain",
                                              "site_gain_over_scalar",
                                              "scalar_error",
                                              "L",
                                              "residual_L",
                                              "L_excess_over_linear",
                                              "odd_extra",
                                              "even_square",
                                              "odd_square",
                                              "mark_var",
                                              "post_cov_plus_psi",
                                              "post_cov_minus_signed_psi",
                                              "phi2_tower",
                                              "L_tower",
                                              "genie_tower",
                                              "white_wrong_risk",
                                              "white_wrong_L",
                                              "white_weight",
                                              "white_weighted_risk",
                                              "white_weighted_L",
                                              "white_log_weight",
                                              "planted_log_weight"};
using Obs = std::array<double, fields.size()>;
Obs observation(const Box &b, const Regression &reg, Engine &gen,
                std::normal_distribution<double> &normal, Vec &lo, Vec &hi, std::ostream *audit,
                int index, Sites *site_totals = nullptr) {
    Mask a = b.draw(gen), tau = b.draw(gen), U = b.full ^ (a ^ tau);
    Vec noise(b.n), z(b.n), sign(b.n), signed_z(b.n);
    double sum = 0;
    for (int i = 0; i < b.n; ++i) {
        sign[i] = ((tau >> i) & 1) ? 1 : -1;
        noise[i] = normal(gen);
        z[i] = noise[i] + reg.eta * (((U >> i) & 1) ? 1 : -1);
        signed_z[i] = sign[i] * z[i];
        sum += z[i];
    }
    auto q = site_totals ? posterior<true, true>(b, reg, z, tau, lo, hi, site_totals)
                         : posterior<true>(b, reg, z, tau, lo, hi);
    auto white = posterior<false>(b, reg, noise, 0, lo, hi);
    double lin = dot(reg.wphi, z), linmark = dot(reg.wmark, z),
           glin = reg.eta * dot(multiply(reg.genie_kernel, sign), signed_z) /
                  std::sqrt(b.sum_overlap2),
           scalar = scalar_mean(b, reg, sum / std::sqrt(b.n));
    auto sq = [](double x) { return x * x; };
    double oddextra = sq(q.odd - linmark), even = sq(q.even), L = sq(q.odd) - even,
           weight = std::exp(white.logL), wl = sq(white.odd) - sq(white.even),
           gg = sq(q.gm - q.mean);
    if (audit) {
        *audit << index << ',' << a << ',' << tau << ',' << U << ',' << q.mean << ',' << q.var
               << ',' << q.gm << ',' << q.gv << ',' << 1 + q.even + q.odd << ','
               << 1 + q.even - q.odd << ',' << q.cov << ',' << L << ',' << q.logL << ',';
        for (int i = 0; i < b.n; ++i)
            *audit << (i ? "|" : "") << z[i];
        *audit << '\n';
    }
    return {q.var,
            q.gv,
            sq(q.mean - lin),
            sq(q.gm - glin),
            gg,
            sq(q.mean - scalar),
            sq(b.phi[U] - scalar),
            L,
            q.cov,
            oddextra - even,
            oddextra,
            even,
            sq(q.odd),
            sq(q.odd) + even,
            q.cov_odd_phi + q.cov_even_phi,
            q.cov_odd_phi - q.cov_even_phi,
            q.var + sq(q.mean),
            q.cov + L,
            q.var - q.gv - gg,
            white.var,
            wl,
            weight,
            weight * white.var,
            weight * wl,
            white.logL,
            q.logL};
}
void checks() {
    Box b(2, 2, 2, beta_star);
    Regression r(b, .25);
    Vec z(b.n), lo(1u << (b.n / 2)), hi(b.states / lo.size());
    for (int i = 0; i < b.n; ++i)
        z[i] = .17 * (i - 3) - .21;
    Mask fixed = 101;
    Sites site{};
    auto q = posterior<true, true>(b, r, z, fixed, lo, hi, &site);
    for (int i = 0; i < b.n; ++i) {
        Vec upper = z, lower = z;
        constexpr double step = 1e-5;
        upper[i] += step;
        lower[i] -= step;
        auto u = posterior<false>(b, r, upper, 0, lo, hi);
        auto l = posterior<false>(b, r, lower, 0, lo, hi);
        double denom = 2 * step * r.eta;
        check_near((u.odd - l.odd + u.even - l.even) / denom, site[i][0],
                   "observed plus-mark derivative", 1e-7);
        check_near((u.odd - l.odd - u.even + l.even) / denom, site[i][1],
                   "observed negative-minus-mark derivative", 1e-7);
    }
    if (q.cov + 1e-12 < b.sum_overlap2 / (b.sum_spin2 * b.sum_spin2) * q.var)
        throw std::runtime_error("uniform diagonal FKG check");
    double den = 0, m = 0, v = 0, pp = 0, mm = 0, pm = 0, gden = 0, gm = 0, gv = 0;
    Vec prior(b.states), apo(b.states), amo(b.states);
    for (Mask a = 0; a < b.states; ++a)
        for (Mask t = 0; t < b.states; ++t) {
            Mask u = b.full ^ (a ^ t);
            double w = b.spin[a] * b.spin[t], y = 2 * bits(a) - b.n, h = 2 * bits(t) - b.n,
                   A = .5 * (y + h) * (y + h) / b.sum_spin2,
                   D = .5 * (y - h) * (y - h) / b.sum_spin2;
            prior[u] += w;
            apo[u] += w * A;
            amo[u] += w * D;
            double score = 0;
            for (int i = 0; i < b.n; ++i)
                score += r.eta * z[i] * (((u >> i) & 1) ? 1 : -1);
            w *= std::exp(score);
            double vphi = (2 * bits(u) - b.n) / std::sqrt(b.sum_overlap2);
            den += w;
            m += w * vphi;
            v += w * vphi * vphi;
            pp += w * A;
            mm += w * D;
            pm += w * A * D;
            if (t == fixed) {
                gden += w;
                gm += w * vphi;
                gv += w * vphi * vphi;
            }
        }
    for (Mask u = 0; u < b.states; ++u) {
        check_near(prior[u], b.prior[u], "brute mask");
        check_near(apo[u] / prior[u], b.ap[u], "brute plus projection");
        check_near(amo[u] / prior[u], b.am[u], "brute minus projection");
    }
    check_near(q.mean, m / den, "brute posterior mean");
    check_near(q.var, v / den - (m / den) * (m / den), "brute posterior variance");
    check_near(1 + q.even + q.odd, pp / den, "brute posterior plus");
    check_near(1 + q.even - q.odd, mm / den, "brute posterior minus");
    check_near(q.cov, pp * mm / (den * den) - pm / den, "brute signed cross");
    check_near(q.gm, gm / gden, "brute genie mean");
    check_near(q.gv, gv / gden - gm * gm / (gden * gden), "brute genie variance");
    Regression zero(b, 0);
    auto isolated = posterior<true>(b, zero, z, fixed, lo, hi);
    check_near(isolated.var, 1, "no observation");
    check_near(isolated.even, 0, "zero even");
    check_near(isolated.odd, 0, "zero odd");
    check_near(isolated.cov, b.deficit / 2, "zero residual");
    Box independent(2, 1, 1, 0);
    Regression s(independent, 1);
    Vec zz{-.2, .37}, left(2), right(2);
    for (Mask t = 0; t < 4; ++t) {
        auto d = posterior<true>(independent, s, zz, t, left, right);
        double exact = (1 / std::pow(std::cosh(s.eta * zz[0]), 2) +
                        1 / std::pow(std::cosh(s.eta * zz[1]), 2)) /
                       2;
        check_near(d.var, exact, "beta zero site formula");
        check_near(d.var, d.gv, "beta zero genie");
        check_near(d.even, 0, "beta zero even");
        check_near(d.cov, d.var / 2, "beta zero cov");
    }
    std::cout
        << std::setprecision(15) << "cube8_direct_pairs=65536 masks=256 fixed_genie=" << fixed
        << " posterior_phi_variance=" << q.var << " posterior_genie_variance=" << q.gv
        << " signed_posterior_cov=" << q.cov
        << "\nindependent_dimer_all_genie_posteriors=4 "
           "analytical_variance=pass\nzero_strength_all_Walsh_and_site_derivative_checks=pass\n";
}
std::ofstream output(const std::string &path) {
    std::ofstream f(path);
    if (!f)
        throw std::runtime_error("cannot open " + path);
    f << std::setprecision(16);
    return f;
}
std::string tag(const Box &b) {
    return std::to_string(b.dx) + "x" + std::to_string(b.dy) + "x" + std::to_string(b.dz) +
           (b.beta == 0 ? "_ind" : "");
}
std::uint64_t seed(const Box &b, int stage, int time, int batch) {
    return 0xd408a39128000000ULL + (std::uint64_t(b.n) << 39) + (std::uint64_t(b.dx) << 34) +
           (std::uint64_t(b.dy) << 29) + (std::uint64_t(b.beta == 0) << 28) +
           (std::uint64_t(stage) << 20) + (std::uint64_t(time) << 12) + batch;
}
void sample(const Box &b, int total, const std::string &prefix, int first_strength = 0) {
    if (total < groups || total % groups || (b.n == 18 && (total / groups) % 4))
        throw std::runtime_error("sample count must be divisible by 48");
    auto masks = output(prefix + ".mask.csv"), stat = output(prefix + ".exact.csv"),
         batches = output(prefix + ".batch.csv"), audit = output(prefix + ".record.csv"),
         site_file = output(prefix + ".site.csv");
    std::string id = tag(b);
    masks << "shape,mask,overlap_prior,psi,theta_plus,theta_minus,spin_prior,subset_partition_"
             "2beta\n";
    for (Mask u = 0; u < b.states; ++u)
        masks << id << ',' << u << ',' << b.prior[u] << ',' << b.phi[u] << ',' << b.ap[u] << ','
              << b.am[u] << ',' << b.spin[u] << ',' << b.partition[u] << '\n';
    stat << "shape,dx,dy,dz,N,beta,chi,J,overlap_sum_variance,physical_variance,spin_deficit,t,s,"
            "linear_risk,linear_genie_risk,linear_L,white_weight_second,L_prime0\n";
    batches << "shape,time,batch,size";
    for (auto s : fields)
        batches << ',' << s;
    batches << '\n';
    audit << "shape,time,sample,sigma,tau,overlap,posterior_psi,posterior_variance,genie_psi,genie_"
             "variance,theta_plus_z,theta_minus_z,conditional_cov_signed,L_integrand,log_"
             "likelihood,z_vector\n";
    site_file << "shape,time,batch,size,site,prior_mark_cov,cov_plus,cov_negative_minus,derivative_"
                 "integrand\n";
    Vec lo(1u << (b.n / 2)), hi(b.states / lo.size());
    for (int j = -1; j < int(strengths.size()); ++j) {
        double t = j < 0 ? 0 : strengths[j];
        Regression reg(b, t);
        stat << id << ',' << b.dx << ',' << b.dy << ',' << b.dz << ',' << b.n << ',' << b.beta
             << ',' << b.chi << ',' << b.J << ',' << b.sum_overlap2 << ','
             << b.sum_overlap2 / (b.chi * b.chi) << ',' << b.deficit << ',' << t << ',' << reg.s
             << ',' << reg.risk << ',' << reg.genie_risk << ',' << reg.linear_L << ','
             << reg.weight_second << ',' << dot(b.mark_cov, b.mark_cov) / b.J << '\n';
        if (j < first_strength)
            continue;
        for (int group = 0; group < groups; ++group) {
            Engine gen(seed(b, 2, j, group));
            std::normal_distribution<double> normal;
            Obs aggregate{};
            Sites spatial{};
            int site_n = 0;
            int n = (b.n == 18 && j > 0 ? 3 * total / 4 : total) / groups;
            for (int i = 0; i < n; ++i) {
                bool show = group == 0 && i < 6;
                if (show)
                    audit << id << ',' << t << ',';
                bool site = (i % 16 == 0);
                site_n += site;
                auto x = observation(b, reg, gen, normal, lo, hi, show ? &audit : nullptr, i,
                                     site ? &spatial : nullptr);
                for (size_t k = 0; k < x.size(); ++k)
                    aggregate[k] += x[k];
            }
            batches << id << ',' << t << ',' << group << ',' << n;
            for (double x : aggregate)
                batches << ',' << x / n;
            batches << '\n';
            batches.flush();
            for (int i = 0; i < b.n; ++i)
                site_file << id << ',' << t << ',' << group << ',' << site_n << ',' << i << ','
                          << b.mark_cov[i] << ',' << spatial[i][0] / site_n << ','
                          << spatial[i][1] / site_n << ',' << spatial[i][2] / site_n << '\n';
        }
    }
}
// Independently integrate out the entire oracle replica in the single-layer
// posterior covariance trace. No overlap mask or planted second copy is used here.
void trace_experiment(const Box &b, int n, const std::string &prefix) {
    if (n < groups || n % groups)
        throw std::runtime_error("invalid trace sample count");
    Vec spin_energy(b.states, b.sum_spin2);
    for (Mask m = 1; m < b.states; ++m) {
        Mask prev = m & (m - 1);
        int j = __builtin_ctz(m);
        double local = 0;
        for (int k = 0; k < b.n; ++k)
            if (k != j)
                local += b.G[j][k] * (((prev >> k) & 1) ? 1 : -1);
        spin_energy[m] = spin_energy[prev] + 4 * local;
    }
    auto out = output(prefix + ".trace.csv");
    out << "shape,time,batch,size,trace_risk,trace_nonlinear_gain\n";
    int split = b.n / 2;
    Vec lo(1u << split), hi(b.states / lo.size()), lm(lo.size()), hm(hi.size()), z(b.n), h(b.n),
        means(b.n), diff(b.n);
    for (int j = 0; j < int(strengths.size()); ++j) {
        Regression r(b, strengths[j]);
        for (int group = 0; group < groups; ++group) {
            Engine gen(seed(b, 3, j, group));
            std::normal_distribution<double> normal;
            double risk = 0, gain = 0;
            for (int trial = 0; trial < n / groups; ++trial) {
                Mask plant = b.draw(gen);
                for (int i = 0; i < b.n; ++i) {
                    z[i] = normal(gen) + r.eta * (((plant >> i) & 1) ? 1 : -1);
                    h[i] = r.eta * z[i];
                }
                expand(lo, h, 0, split);
                expand(hi, h, split, b.n - split);
                std::fill(lm.begin(), lm.end(), 0.);
                double den = 0, total_energy = 0;
                for (Mask v = 0; v < hi.size(); ++v) {
                    double sw = 0, se = 0;
                    for (Mask u = 0; u < lo.size(); ++u) {
                        Mask m = (v << split) + u;
                        double w = lo[u] * b.spin[m];
                        sw += w;
                        se += w * spin_energy[m];
                        lm[u] += hi[v] * w;
                    }
                    hm[v] = hi[v] * sw;
                    den += hm[v];
                    total_energy += hi[v] * se;
                }
                for (int i = 0; i < b.n; ++i) {
                    const Vec &marg = i < split ? lm : hm;
                    Mask bit = 1u << (i < split ? i : i - split);
                    double val = 0;
                    for (Mask m = 0; m < marg.size(); ++m)
                        if (m & bit)
                            val += marg[m];
                    means[i] = 2 * val / den - 1;
                    diff[i] = means[i] - r.eta * dot(r.genie_kernel[i], z);
                }
                double local_risk =
                    (total_energy / den - dot(means, multiply(b.G, means))) / b.sum_overlap2;
                if (local_risk < -1e-9)
                    throw std::runtime_error("negative genie trace");
                risk += local_risk;
                gain += dot(diff, multiply(b.G, diff)) / b.sum_overlap2;
            }
            out << tag(b) << ',' << strengths[j] << ',' << group << ',' << n / groups << ','
                << risk / (n / groups) << ',' << gain / (n / groups) << '\n';
        }
    }
}

int run(int argc, char **argv) {
    if (argc == 2 && std::string(argv[1]) == "check") {
        checks();
        return 0;
    }
    if (argc != 7 && argc != 8)
        throw std::runtime_error("bench X Y Z beta count | sample X Y Z beta count part_prefix");
    std::string mode = argv[1];
    double t0 = cpu();
    Box b(std::stoi(argv[2]), std::stoi(argv[3]), std::stoi(argv[4]), std::stod(argv[5]));
    double prep = cpu() - t0;
    int n = std::stoi(argv[6]);
    if (mode == "bench" && argc == 7 && n > 0) {
        Regression r(b, 1);
        Vec lo(1u << (b.n / 2)), hi(b.states / lo.size());
        Engine gen(seed(b, 1, 2, 0));
        std::normal_distribution<double> normal;
        volatile double sink = 0;
        double start = cpu();
        for (int i = 0; i < n; ++i)
            sink += observation(b, r, gen, normal, lo, hi, nullptr, i)[0];
        std::cout << tag(b) << ',' << prep << ',' << (cpu() - start) / n << '\n';
        return 0;
    }
    if (mode == "trace" && argc == 8) {
        trace_experiment(b, n, argv[7]);
        std::cerr << tag(b) << " trace_cpu=" << cpu() - t0 << '\n';
        return 0;
    }
    if ((mode == "sample" || mode == "tail") && argc == 8) {
        sample(b, n, argv[7], mode == "tail" ? 1 : 0);
        std::cerr << tag(b) << " prep_cpu=" << prep << " total_cpu=" << cpu() - t0 << '\n';
        return 0;
    }
    throw std::runtime_error("invalid mode");
}
} // namespace overlap
int main(int argc, char **argv) {
    try {
        return overlap::run(argc, argv);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
