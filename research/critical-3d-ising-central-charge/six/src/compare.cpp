#include "local.hpp"
// Three readings of precisely the same Ising IV products on one spin stream.
// Mode 0 multiplies the original lattice bonds. Mode 1 integrates out six
// neighbours with the centre fixed. Mode 2 integrates the centre as well.
constexpr int L = 32, N = 4;
struct Reading {
    double X = 0, Y = 0, secs = 0;
};
struct Benchmark {
    Lattice &g;
    Stars tab;
    vector<int> h;
    vector<array<int, 3>> key;
    vector<double> u, j, d;
    explicit Benchmark(Lattice &g) : g(g), h(g.V), key(g.V), u(g.V), j(g.V), d(g.V) {}
    template <int mode> void read(Reading &r) {
        clock_t before = clock();
        if constexpr (mode == 1)
            for (int i = 0; i < g.V; i++)
                u[i] = g.conditional[6 + g.sum(i)];
        if constexpr (mode == 2) {
            for (int i = 0; i < g.V; i++)
                h[i] = g.sum(i);
            for (int i = 0; i < g.V; i++)
                for (int k = 0; k < 3; k++)
                    key[i][k] =
                        tab.base.outer(h[g.nb[i][2 * k]] - g.s[i], h[g.nb[i][2 * k + 1]] - g.s[i]);
        }
        for (int a = 0, s = 1; a < 3; a++, s *= L) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            for (int i = 0; i < g.V; i++) {
                if constexpr (mode == 2) {
                    auto t = tab.get(key[i][b], key[i][c], key[i][a]);
                    j[i] = t.j;
                    d[i] = t.d;
                } else {
                    auto pair = [&](int axis) -> double {
                        if constexpr (mode == 0)
                            return g.dir(i, axis);
                        return u[g.nb[i][2 * axis]] + u[g.nb[i][2 * axis + 1]];
                    };
                    double x = pair(b), y = pair(c), z = pair(a), spin = g.s[i];
                    j[i] = .5 * spin * (x - y);
                    d[i] = .5 * spin * (z - .5 * (x + y));
                }
            }
            for (int base = 0; base < g.V; base += L * s) {
                const int w = L * s, shift = N * s;
                for (int p = 0; p < w;) {
                    int hi = p < shift ? shift : (p < w - shift ? w - shift : w);
                    int l = p < shift ? w - shift : -shift, v = p < w - shift ? shift : shift - w;
                    for (; p < hi; ++p) {
                        int i = base + p;
                        r.X += d[i + l] * d[i] * d[i + v];
                        r.Y += j[i + l] * d[i] * j[i + v];
                    }
                }
            }
        }
        r.secs += double(clock() - before) / CLOCKS_PER_SEC;
    }
};
int main(int argc, char **argv) {
    bool test = argc == 3 && string(argv[2]) == "test";
    const int blocks = test ? 1 : 128, stride = test ? 1 : 64;
    if (argc != 2 && !test)
        return 1;
    uint64_t seed = stoull(argv[1]);
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Benchmark b(g);
    for (int i = 0; i < 768; i++)
        g.step(4);
    cout << setprecision(16) << "block,mode,X,Y,bond,m2,update,read\n";
    for (int z = 0; z < blocks; z++) {
        array<Reading, 3> r{};
        double t = 0, e = 0, m2 = 0;
        for (int k = 0; k < stride; k++) {
            clock_t start = clock();
            g.step(4);
            t += double(clock() - start) / CLOCKS_PER_SEC;
            for (int a = 0; a < 3; a++) {
                int v = (stride * z + k + a) % 3;
                if (v == 0)
                    b.read<0>(r[0]);
                else if (v == 1)
                    b.read<1>(r[1]);
                else
                    b.read<2>(r[2]);
            }
            int sum = 0, bond = 0;
            for (int i = 0; i < g.V; i++) {
                sum += g.s[i];
                bond += g.s[i] * b.h[i];
            }
            e += bond / (6. * g.V);
            m2 += pow(double(sum) / g.V, 2);
        }
        for (int i = 0; i < 3; i++) {
            double div = 3. * stride * g.V;
            cout << z << ',' << i << ',' << r[i].X / div << ',' << r[i].Y / div << ',' << e / stride
                 << ',' << m2 / stride << ',' << t << ',' << r[i].secs << '\n';
        }
    }
}
