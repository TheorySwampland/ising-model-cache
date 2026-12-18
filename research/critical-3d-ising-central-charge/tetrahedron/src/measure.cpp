// Equal-sided triangles and regular tetrahedra embedded in the cubic lattice.
#include "../../src/ising.hpp"
#include <ctime>
#include <fstream>
#include <stdexcept>
using namespace std;

constexpr double OFFSET = 0.33; // exact algebraic shift, removed using the measured mean
struct Local {
    double spin, energy;
};
struct Average {
    Star star;
    array<Local, 21 * 21 * 21> table;
    Average() {
        for (int i = 0; i < 21; ++i)
            for (int j = 0; j < 21; ++j)
                for (int k = 0; k < 21; ++k) {
                    auto a = star.item[i], b = star.item[j], c = star.item[k];
                    double p = 1. / (1. + exp(-(a.logodds + b.logodds + c.logodds)));
                    double e =
                        (p * (a.pos + b.pos + c.pos) - (1. - p) * (a.neg + b.neg + c.neg)) / 6.;
                    table[(i * 21 + j) * 21 + k] = {2 * p - 1., e - OFFSET};
                }
    }
    double fields(const Lattice &g, vector<int> &h, vector<Local> &f) const {
        for (int i = 0; i < g.V; ++i)
            h[i] = g.sum(i);
        double e = 0;
        for (int i = 0; i < g.V; ++i) {
            int p = 0;
            for (int d = 0; d < 6; d += 2)
                p = p * 21 + star.outer(h[g.nb[i][d]] - g.s[i], h[g.nb[i][d + 1]] - g.s[i]);
            f[i] = table[p];
            e += f[i].energy;
        }
        return e / g.V;
    }
};

struct Sum {
    double ss = 0, ssss = 0, ee = 0, sse = 0, eee = 0;
    inline void add(Local a, Local b, Local c, Local d) {
        const double ab = a.spin * b.spin, cd = c.spin * d.spin;
        const double u = a.spin + b.spin, v = c.spin + d.spin;
        const double ef = a.energy * b.energy, gh = c.energy * d.energy;
        const double x = a.energy + b.energy, y = c.energy + d.energy;
        ss += ab + cd + u * v;
        ssss += ab * cd;
        ee += ef + gh + x * y;
        sse += ab * y + cd * x + (a.energy * b.spin + b.energy * a.spin) * v +
               (c.energy * d.spin + d.energy * c.spin) * u;
        eee += ef * y + gh * x;
    }
};
// Both orientations in every translated cube. All vertex pairs have graph
// distance 2*n >= 4, so the seven-site stars are separated by at least one site.
void observe(int L, const Local *f, int n, Sum &sums) {
    for (int z = 0; z < L; ++z)
        for (int y = 0; y < L; ++y) {
            int z1 = (z + n) % L, y1 = (y + n) % L;
            int a = (z * L + y) * L, b = (z * L + y1) * L, c = (z1 * L + y) * L,
                d = (z1 * L + y1) * L;
            for (int lo = 0; lo < L;) {
                int hi = lo == 0 ? L - n : L;
                int shift = lo == 0 ? n : n - L;
                for (int x = lo; x < hi; ++x) {
                    int t = x + shift;
                    sums.add(f[a + x], f[b + t], f[c + t], f[d + x]);
                    sums.add(f[a + t], f[b + x], f[c + x], f[d + t]);
                }
                lo = hi;
            }
        }
}
int main(int argc, char **argv) {
    if (argc != 8 && argc != 9) {
        cerr << "measure L seed burn moves blocks stride max_n [single-spin-dump]\n";
        return 1;
    }
    int L = stoi(argv[1]), burn = stoi(argv[3]), moves = stoi(argv[4]), blocks = stoi(argv[5]),
        stride = stoi(argv[6]), last = stoi(argv[7]);
    auto seed = stoull(argv[2]);
    if (L < 10 || L > 256 || L % 2 || stride < 1 || blocks < 1 || moves < 0 || burn < 0 ||
        last < 2 || last > L / 4)
        throw invalid_argument("invalid schedule");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    vector<int> ns;
    for (int n : {2, 3, 4, 5, 6, 8, 10, 12, 16})
        if (n <= last)
            ns.push_back(n);
    vector<Local> f(g.V);
    vector<int> h(g.V);
    Average avg;
    cout << setprecision(16) << "# tetrahedron L=" << L << " seed=" << seed << " burn=" << burn
         << " wolff=" << moves << " blocks=" << blocks << " stride=" << stride << " max_n=" << last
         << " K=" << Kc << " shift=" << OFFSET << "\n";
    cout << "block,n,e,ss,ssss,ee,sse,eee,m2,m4,bond,cpu_s\n" << flush;
    for (int k = 0; k < burn; ++k)
        g.step(moves);
    for (int block = 0; block < blocks; ++block) {
        clock_t t = clock();
        vector<Sum> sums(ns.size());
        double e = 0, m2 = 0, m4 = 0, bond = 0;
        for (int i = 0; i < stride; ++i) {
            g.step(moves);
            if (argc == 9 && i == 0 && block == 0) {
                ofstream dump(argv[8]);
                for (int s : g.s)
                    dump << s << ' ';
                dump << '\n';
            }
            e += avg.fields(g, h, f);
            double m = 0, b = 0;
            for (int j = 0; j < g.V; ++j) {
                m += g.s[j];
                b += g.s[j] * h[j];
            }
            m /= g.V;
            m2 += m * m;
            m4 += m * m * m * m;
            bond += b / (6. * g.V);
            for (size_t j = 0; j < ns.size(); j++)
                observe(L, f.data(), ns[j], sums[j]);
        }
        double sec = double(clock() - t) / CLOCKS_PER_SEC;
        double count = 2. * g.V * stride;
        for (size_t i = 0; i < ns.size(); ++i) {
            auto r = sums[i];
            cout << block << ',' << ns[i] << ',' << e / stride << ',' << r.ss / (6 * count) << ','
                 << r.ssss / count << ',' << r.ee / (6 * count) << ',' << r.sse / (12 * count)
                 << ',' << r.eee / (4 * count) << ',' << m2 / stride << ',' << m4 / stride << ','
                 << bond / stride << ',' << sec << '\n';
        }
        cout.flush();
    }
}
