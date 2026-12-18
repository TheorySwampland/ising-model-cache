#include "ising.hpp"
#include <ctime>
using namespace std;

// Within-chain ablation. The q(2n) normalization is present in both passes.
// Only the second pass also measures q(n) for the self-calibrated dimension.
struct Field {
    Lattice &g;
    Star table;
    vector<int> h;
    vector<double> spin;
    array<vector<double>, 3> J;
    explicit Field(Lattice &g) : g(g), table(g.beta), h(g.V), spin(g.V) {
        for (auto &v : J)
            v.resize(g.V);
    }
    void update() {
        for (int i = 0; i < g.V; i++)
            h[i] = g.sum(i);
        for (int i = 0; i < g.V; i++) {
            int p[3];
            for (int a = 0; a < 3; ++a)
                p[a] = table.outer(h[g.nb[i][2 * a]] - g.s[i], h[g.nb[i][2 * a + 1]] - g.s[i]);
            for (int a = 0; a < 3; ++a)
                J[a][i] = table.get(p[(a + 1) % 3], p[(a + 2) % 3], p[a]);
            double z = table.item[p[0]].logodds + table.item[p[1]].logodds + table.item[p[2]].logodds;
            spin[i] = 2. / (1. + exp(-z)) - 1.;
        }
    }
    using Data = array<array<double, 4>, 5>;
    template <bool self> __attribute__((noinline)) void read(Data &data) {
        int L = g.L, V = g.V;
        for (int a = 0, step = 1; a < 3; a++, step *= L) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            const auto &U = J[a];
            const auto &P = J[b];
            const auto &Q = J[c];
            for (int n = 4; n <= 8; n++) {
                double q = 0, t = 0, A = 0, M = 0;
                for (int base = 0; base < V; base += step * L) {
                    int lo = 0;
                    for (int e : {n, L - n, L}) {
                        int dp = (lo + n >= L ? n - L : n) * step, dm = (lo < n ? L - n : -n) * step;
                        int end = base + e * step;
                        for (int i = base + lo * step; i < end; i++) {
                            const double pair = spin[i + dp] * spin[i + dm];
                            if constexpr (self)
                                q += spin[i] * spin[i + dp];
                            t += pair;
                            A += U[i] * U[i + dp];
                            M += (Q[i] - P[i]) * pair;
                        }
                        lo = e;
                    }
                }
                auto &r = data[n - 4];
                r[0] += q;
                r[1] += t;
                r[2] += A;
                r[3] += M / 2;
            }
        }
    }
};
int main(int argc, char **argv) {
    if (argc != 7) {
        cerr << "normalization L blocks length burnin clusters seed\n";
        return 1;
    }
    int L = stoi(argv[1]), blocks = stoi(argv[2]), len = stoi(argv[3]), burn = stoi(argv[4]),
        moves = stoi(argv[5]);
    auto seed = stoull(argv[6]);
    if (L < 32 || len <= 0 || blocks <= 0)
        throw runtime_error("schedule");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Field field(g);
    cout << setprecision(14) << "# normalization L=" << L << " nmax=8 blocks=" << blocks
         << " stride=" << len << " warmup=" << burn << " wolff=" << moves << " seed=" << seed
         << " cold=" << (seed % 2 == 0) << " beta=" << Kc << "\n";
    cout << "block,n,q,t,A,M,energy,m2,m4,shared_s,known_s,self_s,cpu_s\n";
    for (int i = 0; i < burn; i++)
        g.step(moves);
    for (int ib = 0; ib < blocks; ib++) {
        double shared = 0, known = 0, self = 0, energy = 0, m2 = 0, m4 = 0;
        auto cpu = clock();
        Field::Data f{}, k{};
        for (int i = 0; i < len; i++) {
            double a = now();
            g.step(moves);
            field.update();
            double b = now();
            if (i % 2 == 0)
                field.read<true>(f);
            double c = now();
            field.read<false>(k);
            double d = now();
            if (i % 2 == 1)
                field.read<true>(f);
            double e = now();
            shared += b - a;
            known += d - c;
            self += c - b + e - d;
            int mag = 0, u = 0;
            for (int j = 0; j < g.V; j++) {
                mag += g.s[j];
                u += field.h[j] * g.s[j];
            }
            double r = pow(double(mag) / g.V, 2);
            m2 += r;
            m4 += r * r;
            energy += u / (6. * g.V);
        }
        double ct = double(clock() - cpu) / CLOCKS_PER_SEC;
        for (int n = 4; n <= 8; n++) {
            auto &r = f[n - 4];
            for (int j = 1; j < 4; j++) {
                if (abs(r[j] - k[n - 4][j]) > 1.e-9 * (1 + abs(r[j])))
                    throw runtime_error("paired values differ");
            }
            cout << ib << ',' << n;
            for (double v : r)
                cout << ',' << v / (3. * g.V * len);
            cout << ',' << energy / len << ',' << m2 / len << ',' << m4 / len << ',' << shared << ','
                 << known << ',' << self << ',' << ct << '\n';
        }
        cout.flush();
    }
}
