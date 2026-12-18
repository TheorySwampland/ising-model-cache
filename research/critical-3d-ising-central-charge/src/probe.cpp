#include "ising.hpp"
#include <ctime>
using namespace std;

// Extra geometries for diagnosing short-distance effects. The main ratio uses
// only q,t,A,M. Longitudinal stress and two displaced magnetic pairs below
// are independent tests of its approach to the scaling limit.
struct Record {
    double q = 0, t = 0, A = 0, M = 0, H = 0;
    double shift[2] = {}, null[2] = {};
    void print(double w) const {
        for (double x :
             {q, t, A, M, H + A / 4, shift[0] + null[0] / 2, null[0], shift[1] + null[1] / 2, null[1]})
            cout << ',' << x * w;
    }
};
struct Probe {
    Lattice &g;
    int L, V;
    Star tab;
    vector<int> h;
    vector<double> spin, P, H;
    array<vector<double>, 3> J;
    explicit Probe(Lattice &g) : g(g), L(g.L), V(g.V), tab(g.beta), h(V), spin(V), P(V), H(V) {
        for (auto &v : J)
            v.resize(V);
    }
    void setup() {
        for (int i = 0; i < V; i++)
            h[i] = g.sum(i);
        for (int i = 0; i < V; i++) {
            int p[3];
            for (int a = 0; a < 3; a++)
                p[a] = tab.outer(h[g.nb[i][2 * a]] - g.s[i], h[g.nb[i][2 * a + 1]] - g.s[i]);
            for (int a = 0; a < 3; a++)
                J[a][i] = tab.get(p[(a + 1) % 3], p[(a + 2) % 3], p[a]);
            double u = tab.item[p[0]].logodds + tab.item[p[1]].logodds + tab.item[p[2]].logodds;
            spin[i] = 2. / (1. + exp(-u)) - 1.;
        }
    }
    // Evaluate both signs of a transverse translation with symmetric wraparound.
    void displaced(int dir, int r, int a, double &avg, double &null, double sign) {
        int step = dir == 0 ? 1 : (dir == 1 ? L : L * L);
        const auto &B = J[a];
        for (int base = 0; base < V; base += step * L) {
            int lo = 0;
            for (int e : {r, L - r, L}) {
                int dp = (lo + r >= L ? r - L : r) * step;
                int dm = (lo < r ? L - r : -r) * step;
                int end = base + e * step;
                double q = 0, t = 0;
                for (int i = base + lo * step; i < end; ++i) {
                    double pair = P[i + dp] + P[i + dm];
                    q += H[i] * pair;
                    t += B[i] * pair;
                }
                avg += q / 4;
                null += sign * t / 4;
                lo = e;
            }
        }
    }
    void read(vector<Record> &out) {
        for (int a = 0, step = 1; a < 3; ++a, step *= L) {
            int b = (a + 1) % 3, c = (a + 2) % 3;
            for (int i = 0; i < V; i++)
                H[i] = 0.5 * (J[c][i] - J[b][i]); // P_a - (P_b + P_c)/2
            const auto &F = J[a];
            for (size_t ix = 0; ix < out.size(); ix++) {
                int n = 4 + ix;
                double q = 0, t = 0, A = 0, M = 0, Z = 0;
                for (int base = 0; base < V; base += step * L) {
                    int lo = 0;
                    for (int e : {n, L - n, L}) {
                        int dp = (lo + n >= L ? n - L : n) * step;
                        int dm = (lo < n ? L - n : -n) * step;
                        int end = base + e * step;
                        for (int i = base + lo * step; i < end; ++i) {
                            q += spin[i] * spin[i + dp];
                            t += (P[i] = spin[i + dp] * spin[i + dm]);
                            A += F[i] * F[i + dp];
                            Z += H[i] * H[i + dp];
                            M += H[i] * P[i];
                        }
                        lo = e;
                    }
                }
                auto &s = out[ix];
                s.q += q;
                s.t += t;
                s.A += A;
                s.M += M;
                s.H += Z;
                for (int k = 0; k < 2; k++) {
                    int r = k == 0 ? (2 * n + 1) / 3 : n;
                    displaced(b, r, a, s.shift[k], s.null[k], 1.);
                    displaced(c, r, a, s.shift[k], s.null[k], -1.);
                }
            }
        }
    }
};
int main(int argc, char **argv) {
    if (argc != 8) {
        cerr << "probe L nmax blocks length burnin clusters seed\n";
        return 1;
    }
    int L = stoi(argv[1]), N = stoi(argv[2]), blocks = stoi(argv[3]), len = stoi(argv[4]),
        burn = stoi(argv[5]), moves = stoi(argv[6]);
    auto seed = stoull(argv[7]);
    if (N < 4 || 4 * N > L)
        throw runtime_error("need 4 <= nmax <= L/4");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Probe p(g);
    cout << setprecision(14) << "# probe L=" << L << " nmax=" << N << " blocks=" << blocks
         << " stride=" << len << " warmup=" << burn << " wolff=" << moves << " seed=" << seed
         << " cold=" << (seed % 2 == 0) << " beta=" << Kc << "\n";
    cout << "block,n,q,t,A,M,parallel,T1,N1,T2,N2,energy,m2,m4,update_s,probe_s,cpu_s\n";
    for (int i = 0; i < burn; i++)
        g.step(moves);
    for (int ib = 0; ib < blocks; ib++) {
        auto start = clock();
        double tu = 0, tp = 0, e = 0, m2 = 0, m4 = 0;
        vector<Record> res(N - 3);
        for (int j = 0; j < len; j++) {
            double t0 = now();
            g.step(moves);
            double t1 = now();
            p.setup();
            p.read(res);
            tu += t1 - t0;
            tp += now() - t1;
            int m = 0, u = 0;
            for (int i = 0; i < g.V; i++) {
                m += g.s[i];
                u += p.h[i] * g.s[i];
            }
            double z = pow(double(m) / g.V, 2);
            m2 += z;
            m4 += z * z;
            e += u / (6. * g.V);
        }
        double cpu = double(clock() - start) / CLOCKS_PER_SEC;
        for (int n = 4; n <= N; n++) {
            cout << ib << ',' << n;
            res[n - 4].print(1. / (3. * len * g.V));
            cout << ',' << e / len << ',' << m2 / len << ',' << m4 / len << ',' << tu << ',' << tp
                 << ',' << cpu << '\n';
        }
        cout.flush();
    }
}
