#include "ball.hpp"
#include <bit>
using namespace std;

// Independent exact spin sum. Gray code changes one spin at a time.
// Bin integer numerators by bond sum, then do only one exp per bin.
struct Exact {
    double spin = 0;
    array<double, 3> j{};
};
Exact enumerate(Lattice &g, int x, const vector<int> &sites) {
    if (sites.size() > 25)
        throw runtime_error("too many sites");
    constexpr int limit = 180;
    long long bin[2 * limit + 1][5] = {};
    vector<int> orig = g.s;
    int e = 0;
    for (int i : sites) {
        for (int j : g.nb[i]) {
            if (i < j || find(sites.begin(), sites.end(), j) == sites.end())
                e += g.s[i] * g.s[j];
        }
    }
    uint32_t count = (1u << sites.size());
    for (uint32_t m = 0; m < count; ++m) {
        if (m) {
            int i = sites[countr_zero(m)];
            e -= 2 * g.s[i] * g.sum(i);
            g.s[i] = -g.s[i];
        }
        auto &b = bin[e + limit];
        b[0]++;
        b[1] += g.s[x];
        for (int a = 0; a < 3; a++)
            b[2 + a] += g.s[x] * (g.dir(x, (a + 1) % 3) - g.dir(x, (a + 2) % 3)) / 2;
    }
    g.s = orig;
    double v[5] = {};
    for (int i = -limit; i <= limit; i++)
        for (int j = 0; j < 5; j++)
            v[j] += bin[i + limit][j] * exp(g.beta * i);
    return {v[1] / v[0], {v[2] / v[0], v[3] / v[0], v[4] / v[0]}};
}
double worst = 0;
void match(double a, double b) {
    worst = max(worst, abs(a - b));
    if (!isfinite(a + b) || abs(a - b) > 5e-13)
        throw runtime_error("incorrect spin sum " + to_string(a) + " vs " + to_string(b));
}
int main() {
    Lattice g(10, 98982);
    Star star;
    Ball ball;
    vector<int> h(g.V);
    for (int m = 0; m < 32; m++) {
        g.step(1);
        for (int i = 0; i < g.V; i++)
            h[i] = g.sum(i);
        int x = m == 0 ? 0 : g.rng.index(g.V);
        vector<int> c{x};
        auto &p = g.nb[x];
        c.insert(c.end(), p.begin(), p.end());
        int k[3];
        for (int a = 0; a < 3; a++)
            k[a] = star.outer(h[p[2 * a]] - g.s[x], h[p[2 * a + 1]] - g.s[x]);
        auto e = enumerate(g, x, c);
        auto cell = ball.at(g, h, x);
        match(cell.spin1, e.spin);
        for (int a = 0; a < 3; a++) {
            int b = (a + 1) % 3, t = (a + 2) % 3;
            match(e.j[a], star.get(k[b], k[t], k[a]));
            vector<int> plane{x, p[2 * b], p[2 * b + 1], p[2 * t], p[2 * t + 1]};
            match(enumerate(g, x, plane).j[a], star.get(k[b], k[t], star.fixed(g.dir(x, a))));
        }
        if (m >= 4)
            continue;
        vector<int> radius = c;
        for (int i : p)
            for (int j : g.nb[i])
                if (find(radius.begin(), radius.end(), j) == radius.end())
                    radius.push_back(j);
        if (radius.size() != 25)
            throw runtime_error("wrong graph");
        auto z = enumerate(g, x, radius);
        match(cell.spin, z.spin);
        for (int a = 0; a < 3; a++)
            match(cell.J[a], z.j[a]);
        for (int a = 0; a < 3; a++) {
            auto cut = radius;
            erase(cut, g.shift(x, a, 2));
            erase(cut, g.shift(x, a, -2));
            match(cell.cut[a], enumerate(g, x, cut).j[a]);
        }
    }
    cout << "Exact exterior checks passed. 32 stars and 96 planar stars, 4 balls of 2^25 states and 12 "
            "truncated balls of 2^23 states. Max absolute error "
         << worst << "\n";
}
