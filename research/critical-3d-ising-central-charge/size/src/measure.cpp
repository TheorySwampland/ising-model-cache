#include "panel.hpp"
using namespace std;
template <int L>
void measure(const string &file, int seed, int count, int inner, int gap, int moves, int last,
             const string &output) {
    Cube<L> g(seed);
    g.load(file);
    Panel<L> panel(g);
    vector<int> distances;
    for (int n : {4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32})
        if (n <= last)
            distances.push_back(n);
    if (last < 4 || last > L / 4 || inner < 1 || count < 1)
        throw runtime_error("bad schedule");
    cout << setprecision(14) << "# L=" << L << " base=" << seed << " outer=" << count
         << " inner=" << inner << " gap=" << gap << " wolff=" << moves << " beta=" << Kc
         << " tiles=" << panel.tiles << " used_z=" << panel.Z << "\n"
         << "step,n,offset,q,t,A,M,parallel,energy,m,nq,na,nm,update_s,inner_s,read_s,total_s,wall_s";
    for (int i = 0; i < panel.bins; i++)
        cout << ",c" << i;
    cout << "\n" << flush;
    for (int j = 0; j < count; j++) {
        double w = now(), t = cpu();
        for (int k = 0; k < gap; k++)
            g.step(moves);
        int off = g.rng.index(L);
        double t1 = cpu();
        panel.sample(off, inner);
        double t2 = cpu();
        vector<typename Panel<L>::Result> result;
        for (int n : distances)
            result.push_back(panel.read(n));
        double t3 = cpu();
        auto [e, m] = g.monitor();
        double t4 = cpu(), w4 = now() - w;
        for (size_t i = 0; i < result.size(); i++) {
            auto &r = result[i];
            cout << j << ',' << distances[i] << ',' << off << ',' << r.q << ',' << r.t << ',' << r.A
                 << ',' << r.M << ',' << r.H << ',' << e << ',' << m << ',' << r.nq << ',' << r.na
                 << ',' << r.nm << ',' << t1 - t << ',' << t2 - t1 << ',' << t3 - t2 << ',' << t4 - t
                 << ',' << w4;
            for (double c : r.col)
                cout << ',' << c;
            cout << '\n';
        }
        cout.flush();
    }
    if (output != "-")
        g.save(output);
}
int main(int argc, char **argv) {
    if (argc != 10) {
        cerr << "measure L checkpoint seed observations inner gap moves max_n newcheckpoint\n";
        return 1;
    }
    int l = stoi(argv[1]), seed = stoi(argv[3]), obs = stoi(argv[4]), inner = stoi(argv[5]),
        gap = stoi(argv[6]), moves = stoi(argv[7]), last = stoi(argv[8]);
    if (l == 348)
        measure<348>(argv[2], seed, obs, inner, gap, moves, last, argv[9]);
    else if (l == 96)
        measure<96>(argv[2], seed, obs, inner, gap, moves, last, argv[9]);
    else if (l == 32)
        measure<32>(argv[2], seed, obs, inner, gap, moves, last, argv[9]);
    else
        throw runtime_error("L");
}
