#pragma once
#include "cube.hpp"
#include <cmath>
#include <algorithm>
using std::array;
using std::vector;

// An exact local conditional mean followed by a two-level product. Process
// one slab at a time, preserving the periodic spin measure and avoiding any
// halo replication in the Markov state.
template <int L, typename Real = float> struct Panel {
    using G = Cube<L>;
    static constexpr int S = L * L, Z = L / 8 * 8, tiles = L % 6 == 0 ? 6 : 4, width = L / tiles,
                         bins = tiles * tiles;
    static constexpr int HI = 32;
    G &g;
    struct Pair {
        double J, B;
    };
    array<uint8_t, 36> pair{};
    vector<Pair> table;
    vector<int8_t> h;
    vector<double> zJ, zB, zU;
    vector<Real> J, B, U;
    explicit Panel(G &g)
        : g(g), table(21 * 21 * 21), h(8 * S), zJ(8 * S), zB(8 * S), zU(8 * S), J(Z * S), B(Z * S),
          U(Z * S) {
        Star star;
        for (int i = 0; i < 36; i++)
            pair[i] = star.key[i];
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++)
                for (int k = 0; k < 21; k++) {
                    table[(i * 21 + j) * 21 + k] = {star.get(i, j, k),
                                                    0.5 * (star.get(k, i, j) - star.get(j, k, i))};
                }
    }
    void fields(int start) {
        auto &s = g.s;
        for (int r = 1; r < 8; ++r) {
            int base = G::offset(start + r), zp = G::offset(start + r + 1),
                zm = G::offset(start + r - 1);
            for (int y = 0; y < L; y++) {
                int j = base + y * L, jp = G::up(j, y, L), jm = G::down(j, y, L);
                int f = zp + y * L, b = zm + y * L;
                for (int x = 0; x < L; x++) {
                    int i = j + x;
                    int a = s[G::up(i, x, 1)] + s[G::down(i, x, 1)] + s[jp + x] + s[jm + x] + s[f + x] +
                            s[b + x];
                    h[r * S + y * L + x] = (a + 6) / 2;
                }
            }
        }
    }
    void add(int start) {
        for (int r = 1; r < 8; r++) {
            int base = G::offset(start + r);
            for (int y = 0; y < L; y++) {
                int i0 = r * S + y * L, up = G::up(i0, y, L), dn = G::down(i0, y, L);
                int p0 = base + y * L;
                for (int x = 0; x < L; x++) {
                    int i = i0 + x;
                    zU[i] += g.conditional[2 * h[i]];
                    if (r == 1 || r == 7)
                        continue;
                    int k = (g.s[p0 + x] + 1) / 2 * 7;
                    int a = pair[6 * h[G::up(i, x, 1)] + h[G::down(i, x, 1)] - k];
                    int b = pair[6 * h[up + x] + h[dn + x] - k];
                    int c = pair[6 * h[i + S] + h[i - S] - k];
                    auto v = table[(a * 21 + b) * 21 + c];
                    zJ[i] += v.J;
                    zB[i] += v.B;
                }
            }
        }
    }
    void one_slab(int base, int offset, int inner) {
        int start = (base + offset) % L;
        std::fill(zJ.begin(), zJ.end(), 0.);
        std::fill(zB.begin(), zB.end(), 0.);
        std::fill(zU.begin(), zU.end(), 0.);
        for (int m = 0; m < inner; m++) {
            for (int c = 0; c < 2; c++)
                for (int r = 1; r < 8; r++)
                    g.plane((start + r) % L, c);
            fields(start);
            add(start);
        }
        for (int j = 0; j < S; j++)
            U[base * S + j] = g.s[start * S + j];
        for (int j = S; j < 8 * S; j++) {
            int i = base * S + j;
            J[i] = zJ[j] / inner;
            B[i] = zB[j] / inner;
            U[i] = zU[j] / inner;
        }
    }
    void sample(int offset, int inner) {
        for (int base = 0; base < Z; base += 8)
            one_slab(base, offset, inner);
    }
    static bool apart(int a, int b) { return a % 8 == 0 || b % 8 == 0 || a / 8 != b / 8; }
    struct Result {
        double q = 0, t = 0, A = 0, M = 0, H = 0;
        int nq = 0, na = 0, nm = 0;
        array<double, bins> col{};
    };
    static int edge(int n) {
        int rem = n % 8;
        return n < 6 || (rem >= 3 && rem <= 5) ? 2 : 3;
    }
    // No incomplete slab is used for a measurement, and no pair wraps
    // around the cut. The global offset is uniform over the full torus.
    Result read(int n) const {
        Result v;
        int e = edge(n);
        for (int z = 0; z + n < Z; z++) {
            if (!apart(z, z + n))
                continue;
            int d = z % 8, r = (z + n) % 8;
            bool okA = d >= e && 8 - d >= e && r >= e && 8 - r >= e;
            bool okM = z >= n && d >= 2 && d <= 6 && apart(z, z - n) && apart(z - n, z + n);
            int base = z * S, shift = n * S;
            v.nq++;
            v.na += okA;
            v.nm += okM;
            double q = 0, t = 0, A = 0, M = 0, H = 0;
            for (int iy = 0; iy < tiles; iy++)
                for (int y = iy * width; y < (iy + 1) * width; y++)
                    for (int ix = 0; ix < tiles; ix++) {
                        int start = base + y * L + ix * width;
                        double sa = 0;
                        for (int i = start; i < start + width; i++) {
                            double u = U[i + shift];
                            q += double(U[i]) * u;
                            if (okA) {
                                sa += double(J[i]) * J[i + shift];
                                H += double(B[i]) * B[i + shift];
                            }
                            if (okM) {
                                double p = u * U[i - shift];
                                t += p;
                                M += double(B[i]) * p;
                            }
                        }
                        v.col[iy * tiles + ix] += sa;
                        A += sa;
                    }
            v.q += q;
            v.t += t;
            v.A += A;
            v.M += M;
            v.H += H;
        }
        if (!v.nq || !v.na || !v.nm)
            throw std::runtime_error("no eligible planes");
        v.q /= v.nq * S;
        v.t /= v.nm * S;
        v.A /= v.na * S;
        v.M /= v.nm * S;
        v.H = v.H / (v.na * S) + 0.25 * v.A;
        for (auto &y : v.col)
            y /= v.na * width * width;
        return v;
    }
};
