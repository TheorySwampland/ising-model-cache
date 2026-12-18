#include "benchmark.hpp"
// Reuse the same estimators under distinct transition kernels, with fixed work
// per observation. In SW mode the FK graph is a byproduct of the transition.
struct Kernel {
    Lattice &g;
    FK &fk;
    string kind;
    vector<int> sign;
    array<uint64_t, 7> prob{};
    Kernel(Lattice &g, FK &fk, const string &kind) : g(g), fk(fk), kind(kind), sign(g.V) {
        for (int i = 2; i <= 6; i += 2)
            prob[i] = Random::threshold(exp(-2 * g.beta * i));
    }
    void run() {
        if (kind == "metropolis") {
            for (int j = 0; j < g.V; j++) {
                int i = g.rng.index(g.V), h = g.s[i] * g.sum(i);
                if (h <= 0 || g.rng.next() < prob[h])
                    g.s[i] *= -1;
            }
        } else if (kind == "wolff") {
            for (int j = 0; j < g.L; j++)
                g.wolff();
        } else if (kind == "sw") {
            fk.draw(g);
            for (int i = 0; i < g.V; i++)
                if (fk.root[i] == i)
                    sign[i] = (g.rng.next() >> 63) ? 1 : -1;
            for (int i = 0; i < g.V; i++)
                g.s[i] = sign[fk.root[i]];
        } else if (kind == "bath")
            g.bath();
        else if (kind == "hybrid")
            g.step(g.L / 8);
        else
            throw runtime_error("unknown kernel");
    }
};
int main(int argc, char **argv) {
    if (argc != 7) {
        cerr << "sampler kind L blocks length burnin seed\n";
        return 1;
    }
    string kind = argv[1];
    int L = stoi(argv[2]), blocks = stoi(argv[3]), len = stoi(argv[4]), burn = stoi(argv[5]);
    auto seed = stoull(argv[6]);
    if (L < 20 || blocks < 1 || len < 1 || burn < 0)
        throw runtime_error("L or schedule");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Benchmark b(g, seed);
    Kernel step(g, b.fk, kind);
    vector<Dist> d;
    d.emplace_back(g, 4);
    d.emplace_back(g, 5);
    vector<int> methods = {Plain, Neighbor, Local};
    if (kind == "sw")
        methods.push_back(Cluster);
    cout << setprecision(14) << "# sampler L=" << L << " nmax=5 blocks=" << blocks << " stride=" << len
         << " warmup=" << burn << " seed=" << seed << " cold=" << ((seed % 2) == 0) << " beta=" << Kc
         << " mode=" << kind << "\n";
    cout << "block,n,method,q,t,A,M,energy,m2,m4,update_s,measure_s,cpu_s\n";
    for (int i = 0; i < burn; i++)
        step.run();
    for (int ib = 0; ib < blocks; ib++) {
        double tu = 0, tm[Nmethod] = {}, dummy = 0, energy = 0, m2 = 0, m4 = 0;
        auto cpu = clock();
        array<vector<Result>, Nmethod> res;
        for (auto &r : res)
            r.resize(d.size());
        for (int i = 0; i < len; i++) {
            double start = now();
            step.run();
            tu += now() - start;
            for (size_t j = 0; j < methods.size(); j++) {
                int m = methods[(ib * len + i + j) % methods.size()];
                double begin = now();
                if (m == Cluster) {
                    b.fk.setup(g);
                    for (size_t k = 0; k < d.size(); k++)
                        b.fk.read(d[k], res[m][k]);
                } else
                    b.measure(m, d, res[m], dummy);
                tm[m] += now() - begin;
            }
            int mag = 0, e = 0;
            for (int j = 0; j < g.V; j++) {
                mag += g.s[j];
                e += g.s[j] * g.sum(j);
            }
            double r = pow(double(mag) / g.V, 2);
            m2 += r;
            m4 += r * r;
            energy += e / (6. * g.V);
        }
        double ct = double(clock() - cpu) / CLOCKS_PER_SEC;
        double w = 1. / (len * 3. * g.V);
        for (int m : methods)
            for (size_t j = 0; j < d.size(); j++) {
                auto &r = res[m][j];
                cout << ib << ',' << j + 4 << ',' << names[m] << ',' << r.q * w << ',' << r.t * w << ','
                     << r.A * w << ',' << r.M * w << ',' << energy / len << ',' << m2 / len << ','
                     << m4 / len << ',' << tu << ',' << tm[m] << ',' << ct << '\n';
            }
        cout.flush();
    }
}
