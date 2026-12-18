#include "../../size/src/cube.hpp"
#include "local.hpp"
// Aligned planes at the same depth in each slab. Adjacent insertions
// always lie in different slabs. Measure time and correlated X,Y noise,
// without ever substituting a predicted signal for an observed one.
template <int L> struct Profile {
    using G = Cube<L>;
    static constexpr int S = L * L;
    G &g;
    int b, layers, half;
    Stars tab;
    vector<int> h;
    vector<Insert> sum;
    Profile(G &g, int width, int margin)
        : g(g), b(width), layers(L / b), half(margin), h((3 + 2 * half) * S),
          sum((2 * half + 1) * layers * S) {
        if (b < 4 || b % 2 || L % b || layers < 4 || half < 0 || b / 2 - half < 2)
            throw invalid_argument("invalid slab schedule");
    }
    void step(int offset) {
        for (int lane = 0; lane < layers; lane++) {
            int base = (offset + lane * b) % L;
            for (int parity = 0; parity < 2; ++parity)
                for (int m = 1; m < b; m++)
                    g.plane((base + m) % L, parity);
            int head = base + b / 2 - half;
            for (int j = 0; j < 3 + 2 * half; ++j) {
                int plane = G::offset(head + j - 1);
                for (int i = 0; i < S; ++i)
                    h[S * j + i] = g.total(plane + i);
            }
            for (int j = 0; j <= 2 * half; ++j) {
                int plane = G::offset(head + j);
                for (int y = 0; y < L; y++)
                    for (int x = 0; x < L; x++) {
                        int u = y * L + x, k = (j + 1) * S + u;
                        int s = g.s[plane + u];
                        int p = tab.base.outer(h[G::up(k, x, 1)] - s, h[G::down(k, x, 1)] - s);
                        int q = tab.base.outer(h[G::up(k, y, L)] - s, h[G::down(k, y, L)] - s);
                        int r = tab.base.outer(h[k + S] - s, h[k - S] - s);
                        auto v = tab.get(p, q, r);
                        auto &t = sum[(j * layers + lane) * S + u];
                        t.j += v.j;
                        t.d += v.d;
                        t.s += v.s;
                    }
            }
        }
    }
    Moment read(int radius, int k) const {
        Moment m;
        for (int j = half - radius; j <= half + radius; ++j)
            for (int l = 0; l < layers; l++) {
                auto get = [&](int a, int i) {
                    auto v = sum[(j * layers + (l + a + layers) % layers) * S + i];
                    return Insert{v.s / k, v.j / k, v.d / k};
                };
                for (int i = 0; i < S; ++i)
                    m.put(get(-1, i), get(0, i), get(1, i));
            }
        return m;
    }
};
template <int L>
void execute(int b, int rad, int maxinner, int count, int seed, int gap, int burn,
             const string &dump) {
    Cube<L> g(seed, seed % 2 == 0);
    Profile<L> p(g, b, rad);
    auto c = cpu();
    for (int i = 0; i < burn; ++i)
        g.step(L / 8);
    cout << setprecision(16) << "# range L=" << L << " n=" << b << " seed=" << seed
         << " radius=" << rad << " burn=" << burn << " count=" << count << " inner=" << maxinner
         << " gap=" << gap << " K=" << Kc << " warm_s=" << cpu() - c << "\n"
         << "outer,n,k,radius,q,t,A,M,X,Y,H,seconds,offset\n"
         << flush;
    for (int i = 0; i < count; i++) {
        double start = cpu();
        for (int j = 0; j < gap; j++)
            g.step(L / 8);
        int offset = g.rng.index(b);
        fill(p.sum.begin(), p.sum.end(), Insert{});
        for (int k = 1; k <= maxinner; ++k) {
            p.step(offset);
            if (k == maxinner || (k >= 256 && !(k & (k - 1)))) {
                double elapsed = cpu() - start;
                for (int r = 0; r <= rad; r++) {
                    auto m = p.read(r, k);
                    cout << i << ',' << b << ',' << k << ',' << r;
                    m.write(cout, double((2 * r + 1) * p.layers) * L * L);
                    cout << ',' << elapsed << ',' << offset << '\n';
                }
                if (i == 0 && !dump.empty() && k == maxinner) {
                    ofstream f(dump);
                    f << offset << '\n' << setprecision(17);
                    for (auto x : g.s)
                        f << int(x) << ' ';
                    f << '\n';
                    for (auto v : p.sum)
                        f << v.s / k << ' ' << v.j / k << ' ' << v.d / k << '\n';
                }
            }
        }
        cout.flush();
    }
}
int main(int argc, char **argv) {
    if (argc != 9 && argc != 10)
        throw invalid_argument("range L width radius maxinner count seed gap burn [dump]");
    int L = stoi(argv[1]), b = stoi(argv[2]), rad = stoi(argv[3]), k = stoi(argv[4]),
        count = stoi(argv[5]), seed = stoi(argv[6]), gap = stoi(argv[7]), burn = stoi(argv[8]);
    if (k < 1 || count < 1 || gap < 1 || burn < 0 || rad < 0 || b < 4)
        throw invalid_argument("invalid schedule");
    const string path = argc == 10 ? argv[9] : "";
#define RUN(sz)                                                                                    \
    case sz:                                                                                       \
        execute<sz>(b, rad, k, count, seed, gap, burn, path);                                      \
        break
    switch (L) {
        RUN(24);
        RUN(32);
        RUN(40);
        RUN(48);
        RUN(64);
        RUN(80);
        RUN(96);
    default:
        throw invalid_argument("unknown L");
    }
}
