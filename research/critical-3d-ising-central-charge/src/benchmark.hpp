#pragma once
#include "ising.hpp"
#include <ctime>
using namespace std;

// Benchmark several estimators on identical spin histories. FK decoration uses
// a separate random stream, so its cost and its effect on the chain are distinct.
struct Result {
    double q = 0, t = 0, A = 0, M = 0;
    void put(double a, double b, double c, double d) {
        q += a;
        t += b;
        A += c;
        M += 0.5 * d;
    }
};
struct FK {
    vector<int> parent, root;
    vector<array<uint64_t, 6>> key;
    Random rng;
    explicit FK(int V, uint64_t seed) : parent(V), root(V), key(V), rng(seed ^ 0x37f74e6ba51ce837ULL) {}
    int find(int i) {
        int t = i;
        while (parent[t] >= 0)
            t = parent[t];
        while (i != t) {
            int a = parent[i];
            parent[i] = t;
            i = a;
        }
        return t;
    }
    void join(int i, int j) {
        int a = find(i), b = find(j);
        if (a == b)
            return;
        if (parent[a] > parent[b])
            swap(a, b);
        parent[a] += parent[b];
        parent[b] = a;
    }
    // After averaging the independent cluster signs, a spin pair represents
    // the empty parity set or an unordered pair of distinct cluster indices.
    static uint64_t label(int x, int y) {
        return x == y ? 0 : (uint64_t(min(x, y)) << 32) | uint32_t(max(x, y));
    }
    void draw(const Lattice &g) {
        fill(parent.begin(), parent.end(), -1);
        for (int i = 0; i < g.V; i++)
            for (int a = 0; a < 6; a += 2) {
                int j = g.nb[i][a];
                if (g.s[i] == g.s[j] && rng.next() < g.link)
                    join(i, j);
            }
        for (int i = 0; i < g.V; i++)
            root[i] = find(i);
    }
    void setup(const Lattice &g) {
        for (int i = 0; i < g.V; i++)
            for (int k = 0; k < 6; k++)
                key[i][k] = label(root[i], root[g.nb[i][k]]);
    }
    inline int diff(int i, int a, uint64_t p) const {
        int b = (a + 1) % 3, c = (a + 2) % 3;
        return int(key[i][2 * b] == p) + int(key[i][2 * b + 1] == p) - int(key[i][2 * c] == p) -
               int(key[i][2 * c + 1] == p);
    }
    void read(const Dist &d, Result &v) const {
        int64_t q = 0, t = 0, A = 0, M = 0;
        for (int a = 0; a < 3; a++) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            for (int i = 0; i < int(root.size()); i++) {
                int j = d.plus[a][i], k = d.minus[a][i];
                q += (root[i] == root[j]);
                t += (root[i] == root[d.twice[a][i]]);
                A += diff(i, a, key[j][2 * b]) + diff(i, a, key[j][2 * b + 1]) -
                     diff(i, a, key[j][2 * c]) - diff(i, a, key[j][2 * c + 1]);
                uint64_t pair = label(root[j], root[k]);
                M += diff(i, c, pair) - diff(i, b, pair);
            }
        }
        v.put(q, t, 0.25 * A, 0.5 * M);
    }
};
template <typename T> struct Field {
    vector<T> s;
    array<vector<T>, 3> j;
    explicit Field(int V) : s(V) {
        for (auto &v : j)
            v.resize(V);
    }
    void read(const Dist &d, Result &v) const {
        using Acc = conditional_t<is_same_v<T, int>, int64_t, double>;
        Acc q = 0, t = 0, A = 0, M = 0;
        for (int a = 0; a < 3; a++) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            for (int i = 0; i < int(s.size()); i++) {
                int u = d.plus[a][i], w = d.minus[a][i];
                q += s[i] * s[u];
                t += s[i] * s[d.twice[a][i]];
                A += j[a][i] * j[a][u];
                M += (j[c][i] - j[b][i]) * s[u] * s[w];
            }
        }
        v.put(q, t, A, M);
    }
};
enum Method { Plain, Center, Neighbor, Cluster, Local, Nmethod };
const char *names[] = {"direct", "center", "neighbor", "fk", "star"};
struct Benchmark {
    Lattice &g;
    Field<int> plain;
    Field<double> smooth;
    Star tab;
    FK fk;
    vector<int> h;
    Benchmark(Lattice &g, uint64_t seed)
        : g(g), plain(g.V), smooth(g.V), tab(g.beta), fk(g.V, seed), h(g.V) {}
    void measure(int m, const vector<Dist> &dist, vector<Result> &out, double &fkdraw) {
        auto &s = g.s;
        if (m == Plain) {
            plain.s = s;
            for (int i = 0; i < g.V; i++) {
                int x = g.dir(i, 0), y = g.dir(i, 1), z = g.dir(i, 2);
                plain.j[0][i] = s[i] * (y - z) / 2;
                plain.j[1][i] = s[i] * (z - x) / 2;
                plain.j[2][i] = s[i] * (x - y) / 2;
            }
            for (size_t k = 0; k < dist.size(); k++)
                plain.read(dist[k], out[k]);
        } else if (m == Cluster) {
            double t = now();
            fk.draw(g);
            fkdraw += now() - t;
            fk.setup(g);
            for (size_t k = 0; k < dist.size(); k++)
                fk.read(dist[k], out[k]);
        } else {
            for (int i = 0; i < g.V; i++) {
                int z = g.sum(i);
                smooth.s[i] = g.conditional[6 + z];
                if (m == Local)
                    h[i] = z;
            }
            if (m == Center) {
                for (int i = 0; i < g.V; i++) {
                    int x = g.dir(i, 0), y = g.dir(i, 1), z = g.dir(i, 2);
                    double v = smooth.s[i] * 0.5;
                    smooth.j[0][i] = v * (y - z);
                    smooth.j[1][i] = v * (z - x);
                    smooth.j[2][i] = v * (x - y);
                }
            } else if (m == Neighbor) {
                for (int i = 0; i < g.V; i++) {
                    auto &p = g.nb[i];
                    auto &t = smooth.s;
                    double x = t[p[0]] + t[p[1]], y = t[p[2]] + t[p[3]], z = t[p[4]] + t[p[5]];
                    double v = s[i] * 0.5;
                    smooth.j[0][i] = v * (y - z);
                    smooth.j[1][i] = v * (z - x);
                    smooth.j[2][i] = v * (x - y);
                }
            } else {
                for (int i = 0; i < g.V; i++) {
                    int p[3];
                    for (int a = 0; a < 3; a++)
                        p[a] = tab.outer(h[g.nb[i][2 * a]] - s[i], h[g.nb[i][2 * a + 1]] - s[i]);
                    for (int a = 0; a < 3; a++)
                        smooth.j[a][i] = tab.get(p[(a + 1) % 3], p[(a + 2) % 3], p[a]);
                }
            }
            for (size_t k = 0; k < dist.size(); k++)
                smooth.read(dist[k], out[k]);
        }
    }
};
