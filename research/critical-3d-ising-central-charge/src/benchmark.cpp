#include "benchmark.hpp"
int main(int argc, char **argv) {
    if (argc != 8 && argc != 9) {
        cerr << "benchmark L nmax blocks length burnin clusters seed [star]\n";
        return 1;
    }
    bool starOnly = argc == 9 && string(argv[8]) == "star";
    if (argc == 9 && !starOnly)
        throw runtime_error("unknown mode");
    int L = stoi(argv[1]), N = stoi(argv[2]), blocks = stoi(argv[3]), len = stoi(argv[4]),
        burn = stoi(argv[5]), moves = stoi(argv[6]);
    uint64_t seed = stoull(argv[7]);
    Lattice g(L, seed, Kc, (seed % 2) == 0);
    Benchmark b(g, seed);
    if (N < 4 || 4 * N > L)
        throw runtime_error("need 4 <= nmax <= L/4");
    vector<Dist> dist;
    for (int n = 4; n <= N; n++)
        dist.emplace_back(g, n);
    cout << setprecision(14) << (starOnly ? "# local L=" : "# benchmark L=") << L << " nmax=" << N
         << " blocks=" << blocks << " stride=" << len << " warmup=" << burn << " wolff=" << moves
         << " seed=" << seed << " cold=" << ((seed % 2) == 0) << " beta=" << Kc << "\n";
    cout << "block,n,method,q,t,A,M,update_s,measure_s,draw_s,cpu_s\n";
    for (int i = 0; i < burn; i++)
        g.step(moves);
    for (int ib = 0; ib < blocks; ib++) {
        double tu = 0, tm[Nmethod] = {}, tf = 0;
        auto cpu = clock();
        array<vector<Result>, Nmethod> res;
        for (auto &r : res)
            r.resize(dist.size());
        for (int i = 0; i < len; i++) {
            double start = now();
            g.step(moves);
            tu += now() - start;
            for (int m = 0; m < Nmethod; m++) {
                // Rotate the evaluation order across measurements.
                int j = (ib * len + i + m) % Nmethod;
                if (starOnly && j != Local)
                    continue;
                double begin = now();
                b.measure(j, dist, res[j], tf);
                tm[j] += now() - begin;
            }
        }
        double ct = double(clock() - cpu) / CLOCKS_PER_SEC;
        double w = 1. / (len * 3. * g.V);
        for (int m = starOnly ? Local : Plain; m < Nmethod; m++)
            for (size_t i = 0; i < dist.size(); i++) {
                auto &r = res[m][i];
                cout << ib << ',' << i + 4 << ',' << names[m] << ',' << r.q * w << ',' << r.t * w << ','
                     << r.A * w << ',' << r.M * w << ',' << tu << ',' << tm[m] << ','
                     << (m == Cluster ? tf : 0.) << ',' << ct << '\n';
            }
        cout.flush();
    }
}
