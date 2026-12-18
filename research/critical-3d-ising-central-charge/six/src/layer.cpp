#include "../../src/slab.hpp"
#include "local.hpp"
// The slab class averages J, D (called B there) and s conditional on
// separated planes. Only distinct open slabs are multiplied. The left,
// middle and right insertions all have their whole star inside a slab.
struct Triple {
    int n, margin;
    vector<int> centers;
    Moment sum{};
    explicit Triple(int n, const Slab &v) : n(n), margin(0) {
        int L = v.L, b = v.b;
        // Take the deepest admissible symmetric triples, up to depth 4.
        for (int e = min(4, b / 2); e >= 2 && centers.empty(); --e) {
            for (int z = 0; z < L; ++z) {
                int l = (z + L - n) % L, r = (z + n) % L;
                auto valid = [&](int i) { return i % b >= e && b - i % b >= e; };
                if (!valid(z) || !valid(l) || !valid(r))
                    continue;
                if (l / b == z / b || r / b == z / b || l / b == r / b)
                    continue;
                centers.push_back(z);
            }
            if (!centers.empty())
                margin = e;
        }
    }
    void read(const Slab &v, int off) {
        const int L = v.L, S = v.S;
        auto atom = [&](int i) { return Insert{v.spin[i], v.J[i], v.B[i]}; };
        for (int z : centers) {
            int l = (z + off + L - n) % L * S, m = (z + off) % L * S, r = (z + off + n) % L * S;
            for (int i = 0; i < S; ++i)
                sum.put(atom(l + i), atom(m + i), atom(r + i));
        }
    }
};
int main(int argc, char **argv) {
    if (argc != 10 && argc != 11) {
        cerr << "layer L seed burn moves blocks stride width inner gap [single-layer-dump]\n";
        return 1;
    }
    int L = stoi(argv[1]), burn = stoi(argv[3]), moves = stoi(argv[4]), blocks = stoi(argv[5]),
        stride = stoi(argv[6]), width = stoi(argv[7]), inner = stoi(argv[8]), gap = stoi(argv[9]);
    auto seed = stoull(argv[2]);
    if (L < 16 || L > 128 || L % 2 || stride < 1 || blocks < 1 || moves < 0 || burn < 0 ||
        width < 4 || L % width || L / width < 4 || inner < 1 || gap < 1)
        throw invalid_argument("schedule");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Slab v(g, width);
    vector<Triple> obs;
    for (int n = 4; n <= min(16, L / 4); ++n) {
        Triple t(n, v);
        if (!t.centers.empty())
            obs.push_back(t);
    }
    cout << setprecision(16) << "# layer L=" << L << " seed=" << seed << " burn=" << burn
         << " wolff=" << moves << " blocks=" << blocks << " stride=" << stride << " width=" << width
         << " inner=" << inner << " gap=" << gap << " K=" << Kc << "\n"
         << "block,n,q,t,A,M,X,Y,H,bond,m2,cpu_s,planes,margin\n"
         << flush;
    for (int k = 0; k < burn; ++k)
        g.step(moves);
    for (int block = 0; block < blocks; ++block) {
        for (auto &t : obs)
            t.sum = {};
        clock_t start = clock();
        double m2 = 0, bond = 0;
        for (int i = 0; i < stride; i++) {
            for (int k = 0; k < gap; ++k)
                g.step(moves);
            int offset = g.rng.index(width);
            v.sample(offset, inner);
            if (argc == 11 && i == 0 && block == 0) {
                ofstream dump(argv[10]);
                dump << offset << '\n' << setprecision(17);
                for (int j = 0; j < g.V; ++j)
                    dump << v.spin[j] << ' ' << v.J[j] << ' ' << v.B[j] << ' ' << g.s[j] << '\n';
            }
            for (auto &t : obs)
                t.read(v, offset);
            double m = 0, b = 0;
            for (int j = 0; j < g.V; ++j) {
                m += g.s[j];
                b += g.s[j] * g.sum(j);
            }
            m /= g.V;
            m2 += m * m;
            bond += b / (6. * g.V);
        }
        double sec = double(clock() - start) / CLOCKS_PER_SEC;
        for (auto &t : obs) {
            cout << block << ',' << t.n;
            t.sum.write(cout, double(v.S) * t.centers.size() * stride);
            cout << ',' << bond / stride << ',' << m2 / stride << ',' << sec << ','
                 << t.centers.size() << ',' << t.margin << '\n';
        }
        cout.flush();
    }
}
