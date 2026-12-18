#include "ball.hpp"
#include <ctime>
using namespace std;
struct Result {
    double q = 0, t = 0, a = 0, m = 0;
    void print(double w) const { cout << ',' << q * w << ',' << t * w << ',' << a * w << ',' << m * w; }
};
struct Measure {
    Lattice &g;
    Ball ball;
    vector<int> h;
    vector<double> tau, spin, spin1;
    array<vector<double>, 3> field, cut;
    explicit Measure(Lattice &g) : g(g), ball(g.beta), h(g.V), tau(g.V), spin(g.V), spin1(g.V) {
        for (int a = 0; a < 3; a++) {
            field[a].resize(g.V);
            cut[a].resize(g.V);
        }
    }
    void compute() {
        for (int i = 0; i < g.V; ++i) {
            h[i] = g.sum(i);
            tau[i] = g.conditional[6 + h[i]];
        }
        for (int i = 0; i < g.V; ++i) {
            auto cell = ball.at(g, h, i);
            spin[i] = cell.spin;
            spin1[i] = cell.spin1;
            for (int a = 0; a < 3; a++) {
                field[a][i] = cell.J[a];
                cut[a][i] = cell.cut[a];
            }
        }
    }
    void read(vector<Result> &out) {
        int L = g.L, V = g.V;
        for (int a = 0, step = 1; a < 3; ++a, step *= L) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            const auto &B = field[b], &C = field[c], &F = field[a], &T = cut[a];
            for (size_t ix = 0; ix < out.size(); ix++) {
                int n = 4 + ix;
                double q = 0, t = 0, A = 0, M = 0;
                const auto &pair = n == 4 ? tau : (n == 5 ? spin1 : spin);
                const auto &qspin = n < 6 ? spin1 : spin;
                // Each run [i0,i1) has constant offsets, including at periodic seams.
                for (int base = 0; base < V; base += step * L) {
                    const int stop[4] = {n, L - 2 * n, L - n, L};
                    int lo = 0;
                    for (int e : stop) {
                        int dp = (lo + n >= L ? n - L : n) * step;
                        int dm = (lo < n ? L - n : -n) * step;
                        int dt = (lo + 2 * n >= L ? 2 * n - L : 2 * n) * step;
                        int end = base + e * step;
                        for (int i = base + lo * step; i < end; ++i) {
                            q += qspin[i] * qspin[i + dp];
                            t += spin[i] * spin[i + dt];
                            if (n == 4)
                                A += T[i] * T[i + dp];
                            else if (n == 5)
                                A += 0.5 * (T[i] * F[i + dp] + F[i] * T[i + dp]);
                            else
                                A += F[i] * F[i + dp];
                            M += (C[i] - B[i]) * pair[i + dm] * pair[i + dp];
                        }
                        lo = e;
                    }
                }
                out[ix].q += q;
                out[ix].t += t;
                out[ix].a += A;
                out[ix].m += 0.5 * M;
            }
        }
    }
};

int main(int argc, char **argv) {
    if (argc < 8) {
        cerr << "distance L nmax nblock blocksize warmup clusters seed [cold=0] [gap=1]\n";
        return 1;
    }
    int l = stoi(argv[1]), nmax = stoi(argv[2]), blocks = stoi(argv[3]), stride = stoi(argv[4]),
        burn = stoi(argv[5]), k = stoi(argv[6]);
    uint64_t seed = stoull(argv[7]);
    bool cold = argc > 8 && stoi(argv[8]);
    int gap = argc > 9 ? stoi(argv[9]) : 1;
    if (nmax < 4 || 4 * nmax > l || stride <= 0 || blocks <= 0 || burn < 0 || k < 0 || gap < 1)
        throw runtime_error("need 4 <= nmax <= L/4");
    Lattice g(l, seed, Kc, cold);
    Measure measure(g);
    cout << setprecision(14) << "# distance L=" << l << " nmax=" << nmax << " blocks=" << blocks
         << " stride=" << stride << " warmup=" << burn << " wolff=" << k << " seed=" << seed
         << " cold=" << cold << " beta=" << Kc << " gap=" << gap << "\n";
    cout << "block,n,q,t,A,M,energy,m2,m4,flips,update_s,compute_s,read_s,cpu_s\n";
    for (int j = 0; j < burn; j++)
        g.step(k);
    for (int block = 0; block < blocks; block++) {
        double tU = 0, tB = 0, tR = 0, mag2 = 0, mag4 = 0, energy = 0, flips = 0;
        vector<Result> data(nmax - 3);
        auto start = clock();
        for (int j = 0; j < stride; ++j) {
            double t0 = now();
            for (int m = 0; m < gap; m++)
                flips += g.step(k);
            double t1 = now();
            measure.compute();
            double t2 = now();
            measure.read(data);
            double t3 = now();
            tU += t1 - t0;
            tB += t2 - t1;
            tR += t3 - t2;
            int m = 0, u = 0;
            for (int i = 0; i < g.V; ++i) {
                m += g.s[i];
                u += g.s[i] * measure.h[i];
            }
            double m2 = pow(double(m) / g.V, 2);
            mag2 += m2;
            mag4 += m2 * m2;
            energy += 0.5 * u;
        }
        double cpu = double(clock() - start) / CLOCKS_PER_SEC;
        double norm = 1. / (3. * stride * g.V);
        for (size_t i = 0; i < data.size(); i++) {
            cout << block << ',' << i + 4;
            data[i].print(norm);
            cout << ',' << energy * norm << ',' << mag2 / stride << ',' << mag4 / stride << ','
                 << flips / (gap * stride * double(g.V)) << ',' << tU << ',' << tB << ',' << tR << ','
                 << cpu << '\n';
        }
        cout.flush();
    }
}
