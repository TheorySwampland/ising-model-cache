#include "cube.hpp"
using namespace std;
template <int L> void run(Cube<L> &g, int steps, int moves, int block) {
    for (int j = 0; j < steps; j += block) {
        double wall = now(), start = cpu();
        long long flips = 0;
        for (int m = 0; m < block; m++)
            flips += g.step(moves);
        double t = cpu() - start, w = now() - wall;
        auto [e, mag] = g.monitor();
        cout << L << ',' << j + block << ',' << e << ',' << mag << ','
             << double(flips) / (g.V * double(block)) << ',' << t << ',' << w << '\n'
             << flush;
    }
}
template <int L> void prepare(int seed, int coarse, int burn, int moves, const string &dest) {
    Cube<L> g(seed);
    if (coarse) {
        Cube<L / 2> c(seed + 18853);
        run(c, coarse, moves / 2, 8);
        for (int z = 0; z < L; z++)
            for (int y = 0; y < L; y++)
                for (int x = 0; x < L; x++)
                    g.s[(z * L + y) * L + x] = c.s[(z / 2 * (L / 2) + y / 2) * (L / 2) + x / 2];
    }
    run(g, burn, moves, 8);
    g.save(dest);
}
int main(int argc, char **argv) {
    if (argc != 7) {
        cerr << "warm L seed coarse_sweeps burn_in wolff checkpoint\n";
        return 1;
    }
    int L = stoi(argv[1]), seed = stoi(argv[2]), coarse = stoi(argv[3]), burn = stoi(argv[4]),
        moves = stoi(argv[5]);
    if (burn % 8 || coarse % 8 || moves < 1)
        throw runtime_error("use positive moves and multiples of 8");
    cout << setprecision(12) << "# L=" << L << " seed=" << seed << " coarse=" << coarse
         << " burn=" << burn << " wolff=" << moves << " beta=" << Kc << "\n";
    cout << "L,step,energy,m,flips_over_V,cpu_s,wall_s\n";
    if (L == 348)
        prepare<348>(seed, coarse, burn, moves, argv[6]);
    else if (L == 96)
        prepare<96>(seed, coarse, burn, moves, argv[6]);
    else if (L == 32)
        prepare<32>(seed, coarse, burn, moves, argv[6]);
    else
        throw runtime_error("L");
}
