#pragma once
#include "../../src/ising.hpp"
#include <ctime>
#include <fstream>
using std::string;
inline double cpu() { return static_cast<double>(std::clock()) / CLOCKS_PER_SEC; }

// Array offsets are generated on demand. No neighbor array of size 6*L^3.
template <int L> struct Cube {
    static_assert(L >= 8 && L % 2 == 0);
    static constexpr int S = L * L, V = L * S;
    Random rng;
    vector<int8_t> s;
    vector<int> queue;
    array<uint64_t, 13> heat{};
    array<double, 13> conditional{};
    uint64_t link;
    explicit Cube(uint64_t seed, bool cold = false) : rng(seed), s(V) {
        for (auto &i : s)
            i = cold ? 1 : ((rng.next() >> 63) ? 1 : -1);
        link = Random::threshold(-std::expm1(-2 * Kc));
        for (int h = -6; h <= 6; h += 2) {
            conditional[6 + h] = std::tanh(Kc * h);
            heat[6 + h] = Random::threshold((1 + conditional[6 + h]) / 2);
        }
    }
    static int offset(int p) { return (p < 0 ? p + L : (p >= L ? p - L : p)) * S; }
    static int up(int i, int a, int w) { return i + (a == L - 1 ? 1 - L : 1) * w; }
    static int down(int i, int a, int w) { return i + (a == 0 ? L - 1 : -1) * w; }
    inline int total(int i) const {
        int x = i % L, y = i / L % L, z = i / S;
        return s[up(i, x, 1)] + s[down(i, x, 1)] + s[up(i, y, L)] + s[down(i, y, L)] + s[up(i, z, S)] +
               s[down(i, z, S)];
    }
    void plane(int z, int parity) {
        int base = offset(z), pu = offset(z + 1), pd = offset(z - 1);
        for (int y = 0; y < L; ++y) {
            int v = base + y * L, l1 = up(v, y, L), l2 = down(v, y, L);
            int f = pu + y * L, b = pd + y * L;
            for (int x = (y + z + parity) & 1; x < L; x += 2) {
                int i = v + x;
                int h = s[up(i, x, 1)] + s[down(i, x, 1)] + s[l1 + x] + s[l2 + x] + s[f + x] + s[b + x];
                s[i] = rng.next() < heat[6 + h] ? 1 : -1;
            }
        }
    }
    void bath() {
        for (int color = 0; color < 2; color++)
            for (int z = 0; z < L; ++z)
                plane(z, color);
    }
    int wolff() {
        int start = rng.index(V), spin = s[start];
        queue.clear();
        queue.push_back(start);
        s[start] = -spin;
        for (size_t m = 0; m < queue.size(); ++m) {
            int i = queue[m], x = i % L, y = i / L % L, z = i / S;
            for (int j :
                 {up(i, x, 1), down(i, x, 1), up(i, y, L), down(i, y, L), up(i, z, S), down(i, z, S)})
                if (s[j] == spin && rng.next() < link) {
                    s[j] = -spin;
                    queue.push_back(j);
                }
        }
        return int(queue.size());
    }
    long long step(int clusters) {
        bath();
        long long u = 0;
        for (int k = 0; k < clusters; k++)
            u += wolff();
        return u;
    }
    array<double, 2> monitor() const {
        int M = 0, E = 0;
        for (int i = 0; i < V; i++) {
            int x = i % L, y = i / L % L, z = i / S;
            M += s[i];
            E += s[i] * (s[up(i, x, 1)] + s[up(i, y, L)] + s[up(i, z, S)]);
        }
        return {double(E) / (3. * V), double(M) / V};
    }
    void save(const string &name) {
        std::ofstream out(name, std::ios::binary);
        out.write(reinterpret_cast<char *>(rng.state), sizeof(rng.state));
        out.write(reinterpret_cast<char *>(s.data()), V);
        out.close();
        if (!out)
            throw std::runtime_error("save");
    }
    void load(const string &name) {
        std::ifstream in(name, std::ios::binary);
        in.read(reinterpret_cast<char *>(rng.state), sizeof(rng.state));
        in.read(reinterpret_cast<char *>(s.data()), V);
        if (!in || in.peek() != EOF)
            throw std::runtime_error("load");
    }
};
