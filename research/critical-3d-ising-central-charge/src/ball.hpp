#pragma once
#include "ising.hpp"

// Conditional expectations in a radius-two graph ball. The 18 outer sites
// (6 collinear and 12 face diagonals) and the center can all be summed
// independently once the six inner spins are given. The latter form three
// opposite pairs of four states apiece. No Monte Carlo is needed inside.
struct Ball {
    struct Field {
        double spin, spin1;  // conditional means of the center in balls of radius 2, 1
        double J[3], cut[3]; // J normal to a, and with the two axial tips held fixed
    };
    using Vec = array<double, 4>;
    using Mat = array<Vec, 4>;
    array<Vec, 36> axial{};
    array<Mat, 625> diag{};
    array<double, 7> ch{}, sh{};
    array<Vec, 4> fixed{};
    static constexpr int spin(int i, int bit) { return 2 * ((i >> bit) & 1) - 1; }
    static constexpr int half(int i) { return (spin(i, 0) + spin(i, 1)) / 2; }
    static constexpr int index(int x, int y, int z, int t) { return ((x * 5 + y) * 5 + z) * 5 + t; }
    explicit Ball(double K = Kc) {
        for (int i = 0; i <= 6; i++) {
            ch[i] = std::cosh(2 * K * (i - 3));
            sh[i] = std::sinh(2 * K * (i - 3));
        }
        for (int m = 0; m < 4; m++)
            for (int i = 0; i < 4; i++)
                fixed[m][i] = std::exp(K * (spin(m, 0) * spin(i, 0) + spin(m, 1) * spin(i, 1)));
        for (int m = 0; m < 36; m++)
            for (int i = 0; i < 4; i++) {
                int p = m / 6 * 2 - 5, q = m % 6 * 2 - 5;
                axial[m][i] = std::cosh(K * (p + spin(i, 0))) * std::cosh(K * (q + spin(i, 1)));
            }
        for (int m = 0; m < 625; m++)
            for (int i = 0; i < 4; i++)
                for (int j = 0; j < 4; j++) {
                    int code = m;
                    double v = 1;
                    for (int bit = 3; bit >= 0; --bit) {
                        int h = 2 * (code % 5) - 4;
                        code /= 5;
                        v *= std::cosh(K * (h + spin(i, bit / 2) + spin(j, bit % 2)));
                    }
                    diag[m][i][j] = v;
                }
    }
    inline Field at(const Lattice &g, const vector<int> &h, int x) const {
        const auto &p = g.nb[x];
        const auto &s = g.s;
        Vec d[3], ratio[3];
        const Mat *edge[3];
        double odds[2] = {1, 1};
        for (int a = 0; a < 3; a++) {
            int b = (a + 1) % 3;
            int i = p[2 * a], j = p[2 * a + 1], k = p[2 * b], l = p[2 * b + 1];
            int u = g.nb[i][2 * a], v = g.nb[j][2 * a + 1];
            int ac = (h[u] - s[i] + 5) / 2 * 6 + (h[v] - s[j] + 5) / 2;
            int mc = (s[u] + 1) / 2 + (s[v] + 1);
            d[a] = axial[ac];
            for (int t = 0; t < 4; t++)
                ratio[a][t] = fixed[mc][t] / d[a][t];
            int f = (h[i] - s[x] + 5) / 2 * 6 + (h[j] - s[x] + 5) / 2;
            odds[0] *= axial[f][0];
            odds[1] *= axial[f][3];
            int mm = index((h[g.nb[i][2 * b]] - s[i] - s[k] + 4) / 2,
                           (h[g.nb[i][2 * b + 1]] - s[i] - s[l] + 4) / 2,
                           (h[g.nb[j][2 * b]] - s[j] - s[k] + 4) / 2,
                           (h[g.nb[j][2 * b + 1]] - s[j] - s[l] + 4) / 2);
            edge[a] = &diag[mm];
        }
        Vec z[3] = {}, num[3] = {};
        double S = 0;
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 4; j++) {
                double base = d[0][i] * d[1][j] * (*edge[0])[i][j];
                for (int k = 0; k < 4; k++) {
                    int m = 3 + half(i) + half(j) + half(k);
                    double w = base * d[2][k] * (*edge[1])[j][k] * (*edge[2])[k][i];
                    double C = w * ch[m], H = w * sh[m];
                    z[0][i] += C;
                    z[1][j] += C;
                    z[2][k] += C;
                    S += H;
                    num[0][i] += H * (half(j) - half(k));
                    num[1][j] += H * (half(k) - half(i));
                    num[2][k] += H * (half(i) - half(j));
                }
            }
        }
        double Z = z[0][0] + z[0][1] + z[0][2] + z[0][3];
        Field out{};
        out.spin = S / Z;
        out.spin1 = (odds[1] - odds[0]) / (odds[1] + odds[0]);
        for (int a = 0; a < 3; a++) {
            double v = 0, w = 0, u = 0;
            for (int t = 0; t < 4; t++) {
                v += num[a][t];
                w += num[a][t] * ratio[a][t];
                u += z[a][t] * ratio[a][t];
            }
            out.J[a] = v / Z;
            out.cut[a] = w / u;
        }
        return out;
    }
};
