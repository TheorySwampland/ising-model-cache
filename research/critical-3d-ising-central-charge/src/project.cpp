#include "slab.hpp"
#include <ctime>
using namespace std;
struct Result {
    double q = 0, t = 0, A = 0, M = 0, H = 0;
    double T[2] = {}, N[2] = {};
    void print(double w) const {
        for (double x : {q, t, A, M, H + A / 4, T[0] + N[0] / 2, N[0], T[1] + N[1] / 2, N[1]})
            cout << ',' << x * w;
    }
};
struct Project : Slab {
    using Slab::Slab;
    // Endpoints lie in different open slabs or on frozen planes.
    // Displacing both endpoints in x or y leaves this independence intact.
    void read(int offset, int n, Result &res, int margin, vector<double> &pair) {
        double Q = 0, T = 0, A = 0, M = 0, H = 0, Mt[2] = {}, Mn[2] = {};
        int nA = 0, nQ = 0, nM = 0;
        for (int z = 0; z < L; z++) {
            int d = z % b, r = (z + n) % b;
            int start = ((z + offset) % L) * S, dp = ((z + offset + n) % L) * S - start,
                dm = ((z + L + offset - n) % L) * S - start;
            if (!ok(z, z + n))
                continue;
            nQ += S;
            for (int i = start; i < start + S; i++)
                Q += spin[i] * spin[i + dp];
            int edge = max(2, min(margin, n / 2));
            if (d >= edge && b - d >= edge && r >= edge && b - r >= edge) {
                nA += S;
                for (int i = start; i < start + S; i++) {
                    A += J[i] * J[i + dp];
                    H += B[i] * B[i + dp];
                }
            }
            if (d < 2 || b - d < 2 || !ok(z, z - n) || !ok(z - n, z + n))
                continue;
            nM += S;
            for (int i = start; i < start + S; i++) {
                double P = spin[i + dp] * spin[i + dm];
                T += P;
                M += B[i] * P;
                pair[i - start] = P;
            }
            for (int k = 0; k < 2; k++) {
                int m = k == 0 ? (2 * n + 1) / 3 : n;
                for (int dir = 0; dir < 2; dir++) {
                    int stride = dir == 0 ? 1 : L;
                    double s = 0, u = 0;
                    for (int base = 0; base < S; base += L * stride) {
                        int lo = 0;
                        for (int e : {m, L - m, L}) {
                            int ip = (lo + m >= L ? m - L : m) * stride;
                            int im = (lo < m ? L - m : -m) * stride;
                            for (int j = base + lo * stride; j < base + e * stride; j++) {
                                double W = pair[j + ip] + pair[j + im];
                                s += B[start + j] * W;
                                u += J[start + j] * W;
                            }
                            lo = e;
                        }
                    }
                    Mt[k] += 0.25 * s;
                    Mn[k] += (dir == 0 ? 0.25 : -0.25) * u;
                }
            }
        }
        if (!nA || !nM || !nQ)
            throw runtime_error("no independent slabs available");
        res.q += Q / nQ;
        res.t += T / nM;
        res.A += A / nA;
        res.M += M / nM;
        res.H += H / nA;
        for (int k = 0; k < 2; k++) {
            res.T[k] += Mt[k] / nM;
            res.N[k] += Mn[k] / nM;
        }
    }
};
int main(int argc, char **argv) {
    if (argc != 12) {
        cerr << "project L nmax blocks length burnin clusters seed inner b gap margin\n";
        return 1;
    }
    int L = stoi(argv[1]), N = stoi(argv[2]), blocks = stoi(argv[3]), len = stoi(argv[4]),
        burn = stoi(argv[5]), moves = stoi(argv[6]);
    uint64_t seed = stoull(argv[7]);
    int inner = stoi(argv[8]), b = stoi(argv[9]), gap = stoi(argv[10]), margin = stoi(argv[11]);
    if (4 * N > L || b < 6 || b > 8 || L % b != 0 || L / b < 4 || inner < 1 || gap < 1 || N < 4 ||
        margin < 2)
        throw runtime_error("slab parameters");
    Lattice g(L, seed, Kc, seed % 2 == 0);
    Project slab(g, b);
    vector<double> pair(L * L);
    cout << setprecision(14) << "# project L=" << L << " nmax=" << N << " blocks=" << blocks
         << " stride=" << len << " warmup=" << burn << " wolff=" << moves << " seed=" << seed
         << " cold=" << (seed % 2 == 0) << " beta=" << Kc << " inner=" << inner << " b=" << b
         << " gap=" << gap << " margin=" << margin << "\n";
    cout << "block,n,q,t,A,M,parallel,T1,N1,T2,N2,energy,m2,m4,update_s,sample_s,read_s,cpu_s\n";
    for (int i = 0; i < burn; i++)
        g.step(moves);
    for (int ib = 0; ib < blocks; ib++) {
        double tu = 0, ts = 0, tr = 0, energy = 0, m2 = 0, m4 = 0;
        auto cpu = clock();
        vector<Result> res(N - 3);
        for (int i = 0; i < len; i++) {
            double start = now();
            for (int j = 0; j < gap; j++)
                g.step(moves);
            int offset = g.rng.index(b);
            double t0 = now();
            slab.sample(offset, inner);
            double t1 = now();
            for (int n = 4; n <= N; n++)
                slab.read(offset, n, res[n - 4], margin, pair);
            tu += t0 - start;
            ts += t1 - t0;
            tr += now() - t1;
            int u = 0, m = 0;
            for (int j = 0; j < g.V; j++) {
                u += g.s[j] * g.sum(j);
                m += g.s[j];
            }
            energy += double(u) / (6 * g.V);
            double x = pow(double(m) / g.V, 2);
            m2 += x;
            m4 += x * x;
        }
        double ct = double(clock() - cpu) / CLOCKS_PER_SEC;
        double w = 1. / len;
        for (int n = 4; n <= N; n++) {
            cout << ib << ',' << n;
            res[n - 4].print(w);
            cout << ',' << energy * w << ',' << m2 * w << ',' << m4 * w << ',' << tu << ',' << ts << ','
                 << tr << ',' << ct << '\n';
        }
        cout.flush();
    }
}
