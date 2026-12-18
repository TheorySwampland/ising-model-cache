#pragma once
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using Clock = std::chrono::steady_clock;
using std::array;
using std::vector;

inline double now() { return std::chrono::duration<double>(Clock::now().time_since_epoch()).count(); }
constexpr double Kc = 0.221654626; // Ferrenberg, Xu, Landau, PRE 97, 043301
struct Random {
#ifdef ISING_VALIDATE_MT
    std::mt19937_64 engine;
    explicit Random(uint64_t seed) : engine(seed) {}
    uint64_t next() { return engine(); }
#else
    // xoshiro256++ seeded with SplitMix64
    uint64_t state[4];
    explicit Random(uint64_t seed) {
        for (auto &v : state) {
            uint64_t t = seed += 0x9e3779b97f4a7c15ULL;
            t = (t ^ (t >> 30)) * 0xbf58476d1ce4e5b9ULL;
            t = (t ^ (t >> 27)) * 0x94d049bb133111ebULL;
            v = t ^ (t >> 31);
        }
    }
    static uint64_t rot(uint64_t a, int s) { return (a << s) | (a >> (64 - s)); }
    uint64_t next() {
        uint64_t r = rot(state[0] + state[3], 23) + state[0], t = state[1] << 17;
        state[2] ^= state[0];
        state[3] ^= state[1];
        state[1] ^= state[2];
        state[0] ^= state[3];
        state[2] ^= t;
        state[3] = rot(state[3], 45);
        return r;
    }
#endif
    uint32_t index(uint32_t n) { return uint32_t((__uint128_t(next()) * n) >> 64); }
    static uint64_t threshold(double p) { return uint64_t(std::ldexp(p, 64)); }
};

struct Lattice {
    int L, V;
    double beta;
    Random rng;
    vector<int> s, queue, checker;
    vector<array<int, 6>> nb;
    array<uint64_t, 13> heat{};
    array<double, 13> conditional{};
    uint64_t link;
    Lattice(int l, uint64_t seed, double K = Kc, bool cold = false)
        : L(l), V(l * l * l), beta(K), rng(seed), s(V), queue(V), checker(V), nb(V) {
        if (L < 4 || L % 2 != 0 || K < 0 || K > 0.9)
            throw std::runtime_error("invalid L or beta");
        int color[2] = {0, V / 2};
        for (int i = 0; i < V; ++i) {
            int x = i % L, y = i / L % L, z = i / L / L;
            checker[color[(x + y + z) % 2]++] = i;
            for (int a = 0, d = 1; a < 3; ++a, d *= L) {
                int t = i / d % L;
                nb[i][2 * a] = i + (t == L - 1 ? 1 - L : 1) * d;
                nb[i][2 * a + 1] = i + (t == 0 ? L - 1 : -1) * d;
            }
            s[i] = cold ? 1 : (rng.next() >> 63 ? 1 : -1);
        }
        link = Random::threshold(-std::expm1(-2 * beta));
        for (int h = -6; h <= 6; h += 2) {
            conditional[6 + h] = std::tanh(beta * h);
            heat[6 + h] = Random::threshold((1 + conditional[6 + h]) / 2);
        }
    }
    int sum(int i) const {
        auto &p = nb[i];
        return s[p[0]] + s[p[1]] + s[p[2]] + s[p[3]] + s[p[4]] + s[p[5]];
    }
    int dir(int i, int a) const {
        auto &p = nb[i];
        return s[p[2 * a]] + s[p[2 * a + 1]];
    }
    int shift(int i, int a, int r) const {
        int d = a == 0 ? 1 : (a == 1 ? L : L * L), t = (i / d) % L;
        return i + (((t + r + L) % L) - t) * d;
    }
    void local(int i) { s[i] = rng.next() < heat[6 + sum(i)] ? 1 : -1; }
    void bath() {
        for (int i : checker)
            local(i);
    }
    int wolff() {
        int start = rng.index(V), spin = s[start], end = 1;
        s[start] = -spin;
        queue[0] = start;
        for (int m = 0; m < end; m++) {
            for (int j : nb[queue[m]])
                if (s[j] == spin && rng.next() < link) {
                    s[j] = -spin;
                    queue[end++] = j;
                }
        }
        return end;
    }
    // Use a fixed number of cluster moves. Stopping at a realized total size would bias the sample.
    int step(int clusters) {
        bath();
        int changed = 0;
        for (int j = 0; j < clusters; j++)
            changed += wolff();
        return changed;
    }
};

// Conditional means of J. Integrate the central spin and four planar neighbors,
// or the central spin and all six neighbors. The remaining spins are fixed.
struct Star {
    struct Pair {
        double logodds = 0, pos = 0, neg = 0;
    };
    array<Pair, 24> item{};
    array<int, 36> key{};
    array<double, 21 * 21 * 24> table{};
    static int id(int i, int j, int k) { return (i * 21 + j) * 24 + k; }
    explicit Star(double K = Kc) {
        int p = 0;
        for (int i = 0; i <= 5; i++)
            for (int j = 0; j <= i; j++) {
                key[i * 6 + j] = key[j * 6 + i] = p;
                for (int h : {2 * i - 5, 2 * j - 5}) {
                    item[p].logodds += std::log(std::cosh(K * (h + 1)) / std::cosh(K * (h - 1)));
                    item[p].pos += std::tanh(K * (h + 1));
                    item[p].neg += std::tanh(K * (h - 1));
                }
                p++;
            }
        for (int j = 0; j < 3; ++j)
            item[21 + j].logodds = 2 * K * (2 * j - 2);
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++)
                for (int k = 0; k < 24; k++) {
                    auto u = item[i], v = item[j];
                    double prob = 1 / (1 + std::exp(-u.logodds - v.logodds - item[k].logodds));
                    table[id(i, j, k)] = 0.5 * (prob * (u.pos - v.pos) - (1 - prob) * (u.neg - v.neg));
                }
    }
    int outer(int a, int b) const { return key[6 * ((a + 5) / 2) + (b + 5) / 2]; }
    double get(int a, int b, int c) const { return table[id(a, b, c)]; }
    int fixed(int sum) const { return 21 + (sum + 2) / 2; }
};

struct Dist {
    int n;
    array<vector<int>, 3> plus, minus, twice;
    Dist(const Lattice &g, int step) : n(step) {
        for (int a = 0; a < 3; a++)
            for (int i = 0; i < g.V; i++) {
                plus[a].push_back(g.shift(i, a, n));
                minus[a].push_back(g.shift(i, a, -n));
                twice[a].push_back(g.shift(i, a, 2 * n));
            }
    }
};
