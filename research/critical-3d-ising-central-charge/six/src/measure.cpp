#include "local.hpp"
// All translations and all cyclic choices of the axis. n=2 uses planar
// five-spin conditional means, n=3 a central five and two full stars,
// n>=4 three full stars. Adjacent integrated regions never share a bond.
struct Measurement {
    Lattice &g;
    Stars table;
    vector<int> h;
    vector<array<int, 3>> key;
    vector<Insert> seven, five;
    explicit Measurement(Lattice &g) : g(g), h(g.V), key(g.V), seven(g.V), five(g.V) {}
    void fields() {
        for (int i = 0; i < g.V; i++)
            h[i] = g.sum(i);
        for (int i = 0; i < g.V; i++)
            for (int a = 0; a < 3; a++)
                key[i][a] =
                    table.base.outer(h[g.nb[i][2 * a]] - g.s[i], h[g.nb[i][2 * a + 1]] - g.s[i]);
    }
    void read(vector<Moment> &out) {
        fields();
        for (int a = 0, len = 1; a < 3; a++, len *= g.L) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            for (int i = 0; i < g.V; i++) {
                auto k = key[i];
                seven[i] = table.get(k[b], k[c], k[a]);
                five[i] = table.get(k[b], k[c], table.base.fixed(g.dir(i, a)));
            }
            for (int n = 2; n < int(out.size()); n++) {
                const Insert *center = n < 4 ? five.data() : seven.data();
                const Insert *end = n < 3 ? five.data() : seven.data();
                auto &row = out[n];
                int period = len * g.L, step = n * len;
                for (int i = 0; i < g.V; i += period) {
                    for (int j = 0; j < period;) {
                        int hi = (j < step ? step : (j < period - step ? period - step : period));
                        int dl = j < step ? period - step : -step;
                        int dr = j < period - step ? step : step - period;
                        for (; j < hi; ++j)
                            row.put(end[i + j + dl], center[i + j], end[i + j + dr]);
                    }
                }
            }
        }
    }
};

int main(int argc, char **argv) {
    if (argc != 8 && argc != 9) {
        cerr << "measure L seed burn moves blocks stride max_n [single-spin-dump]\n";
        return 1;
    }
    int L = stoi(argv[1]), burn = stoi(argv[3]), moves = stoi(argv[4]), blocks = stoi(argv[5]),
        stride = stoi(argv[6]), last = stoi(argv[7]);
    auto seed = stoull(argv[2]);
    if (L < 12 || L > 160 || L % 2 || stride < 1 || blocks < 1 || moves < 0 || burn < 0 ||
        last < 2 || last > L / 4)
        throw invalid_argument("invalid schedule");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Measurement obs(g);
    cout << setprecision(16) << "# local L=" << L << " seed=" << seed << " burn=" << burn
         << " wolff=" << moves << " blocks=" << blocks << " stride=" << stride << " max_n=" << last
         << " K=" << Kc << "\n"
         << "block,n,q,t,A,M,X,Y,H,bond,m2,cpu_s\n"
         << flush;
    for (int k = 0; k < burn; ++k)
        g.step(moves);
    for (int block = 0; block < blocks; ++block) {
        clock_t start = clock();
        vector<Moment> sums(last + 1);
        double m2 = 0, bond = 0;
        for (int i = 0; i < stride; i++) {
            g.step(moves);
            if (argc == 9 && i == 0 && block == 0) {
                ofstream dump(argv[8]);
                for (int s : g.s)
                    dump << s << ' ';
                dump << '\n';
            }
            obs.read(sums);
            double m = 0, b = 0;
            for (int j = 0; j < g.V; ++j) {
                m += g.s[j];
                b += g.s[j] * obs.h[j];
            }
            m /= g.V;
            m2 += m * m;
            bond += b / (6. * g.V);
        }
        double sec = double(clock() - start) / CLOCKS_PER_SEC;
        for (int n = 2; n <= last; ++n) {
            cout << block << ',' << n;
            sums[n].write(cout, 3. * g.V * stride);
            cout << ',' << bond / stride << ',' << m2 / stride << ',' << sec << '\n';
        }
        cout.flush();
    }
}
