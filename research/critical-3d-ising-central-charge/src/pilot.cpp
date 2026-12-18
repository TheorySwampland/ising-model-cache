#include "ising.hpp"
#include <ctime>
using namespace std;

struct Result {
    double q = 0, t = 0, a = 0, m = 0;
    Result &operator+=(const Result &o) {
        q += o.q;
        t += o.t;
        a += o.a;
        m += o.m;
        return *this;
    }
    void print(double w) const { cout << ',' << q * w << ',' << t * w << ',' << a * w << ',' << m * w; }
};
struct Measure {
    const Lattice &g;
    vector<Dist> dist;
    Star star;
    array<vector<int>, 3> J;
    array<vector<double>, 3> plane, full;
    vector<int> h;
    vector<double> tau;
    Measure(const Lattice &g, int nmax) : g(g), star(g.beta), h(g.V), tau(g.V) {
        for (int a = 0; a < 3; ++a) {
            J[a].resize(g.V);
            plane[a].resize(g.V);
            full[a].resize(g.V);
        }
        for (int n = 2; n <= nmax; n++)
            dist.emplace_back(g, n);
    }
    void direct(vector<Result> &out) {
        auto &s = g.s;
        for (int i = 0; i < g.V; i++) {
            int x = g.dir(i, 0), y = g.dir(i, 1), z = g.dir(i, 2);
            J[0][i] = s[i] * (y - z) / 2;
            J[1][i] = s[i] * (z - x) / 2;
            J[2][i] = s[i] * (x - y) / 2;
        }
        for (size_t k = 0; k < dist.size(); ++k) {
            auto &d = dist[k];
            int64_t q = 0, t = 0, A = 0, M = 0;
            for (int a = 0; a < 3; ++a) {
                int b = (a + 1) % 3, c = (a + 2) % 3;
                // Contract each axial spin pair with the difference of the two orthogonal J's.
                for (int i = 0; i < g.V; ++i) {
                    int u = d.plus[a][i], v = d.minus[a][i];
                    q += s[i] * s[u];
                    t += s[i] * s[d.twice[a][i]];
                    A += J[a][i] * J[a][u];
                    M += (J[c][i] - J[b][i]) * s[u] * s[v];
                }
            }
            out[k] += Result{double(q), double(t), double(A), 0.5 * M};
        }
    }
    void smooth(vector<Result> &out) {
        auto &s = g.s;
        for (int i = 0; i < g.V; ++i) {
            h[i] = g.sum(i);
            tau[i] = g.conditional[6 + h[i]];
        }
        for (int i = 0; i < g.V; ++i) {
            int p[3];
            for (int a = 0; a < 3; ++a)
                p[a] = star.outer(h[g.nb[i][2 * a]] - s[i], h[g.nb[i][2 * a + 1]] - s[i]);
            for (int a = 0; a < 3; ++a) {
                int b = (a + 1) % 3, c = (a + 2) % 3;
                plane[a][i] = star.get(p[b], p[c], star.fixed(g.dir(i, a)));
                full[a][i] = star.get(p[b], p[c], p[a]);
            }
        }
        for (size_t k = 0; k < dist.size(); ++k) {
            auto &d = dist[k];
            double q = 0, t = 0, A = 0, M = 0;
            for (int a = 0; a < 3; ++a) {
                int b = (a + 1) % 3, c = (a + 2) % 3;
                for (int i = 0; i < g.V; ++i) {
                    int u = d.plus[a][i], v = d.minus[a][i];
                    q += tau[i] * tau[u];
                    t += tau[i] * tau[d.twice[a][i]];
                    if (d.n == 2)
                        A += plane[a][i] * plane[a][u];
                    else if (d.n == 3)
                        A += 0.5 * (plane[a][i] * full[a][u] + full[a][i] * plane[a][u]);
                    else
                        A += full[a][i] * full[a][u];
                    M += (full[c][i] - full[b][i]) * (d.n == 2 ? s[u] * s[v] : tau[u] * tau[v]);
                }
            }
            out[k] += Result{q, t, A, 0.5 * M};
        }
    }
};

int main(int argc, char **argv) {
    if (argc < 8) {
        cerr << "pilot L nmax nblock blocksize warmup clusters seed [cold=0] [mode=both|direct|star] "
                "[beta]\n";
        return 1;
    }
    int l = stoi(argv[1]), nmax = stoi(argv[2]), blocks = stoi(argv[3]), stride = stoi(argv[4]),
        burn = stoi(argv[5]), k = stoi(argv[6]);
    uint64_t seed = stoull(argv[7]);
    bool cold = argc > 8 && stoi(argv[8]);
    string mode = argc > 9 ? argv[9] : "both";
    double beta = argc > 10 ? stod(argv[10]) : Kc;
    if (nmax < 2 || 4 * nmax > l || stride <= 0 || blocks <= 0 || burn < 0 || k < 0)
        throw runtime_error("need 2 <= nmax <= L/4, positive count");
    if (mode != "both" && mode != "direct" && mode != "star")
        throw runtime_error("mode");
    Lattice g(l, seed, beta, cold);
    Measure measure(g, nmax);
    cout << setprecision(14) << "# pilot L=" << l << " nmax=" << nmax << " blocks=" << blocks
         << " stride=" << stride << " warmup=" << burn << " wolff=" << k << " seed=" << seed
         << " cold=" << cold << " beta=" << beta << " mode=" << mode << "\n";
    cout << "block,n,q,t,A,M,qstar,tstar,Astar,Mstar,energy,m2,m4,flips,update_s,direct_s,star_s,cpu_"
            "s\n";
    for (int j = 0; j < burn; j++)
        g.step(k);
    for (int block = 0; block < blocks; block++) {
        double tU = 0, tD = 0, tS = 0, mag2 = 0, mag4 = 0, energy = 0, flips = 0;
        vector<Result> raw(nmax - 1), rb(nmax - 1);
        auto start = clock();
        for (int j = 0; j < stride; ++j) {
            double t0 = now();
            flips += g.step(k);
            double t1 = now();
            bool rev = (j % 2 == 0);
            if (rev && mode != "star")
                measure.direct(raw);
            double t2 = now();
            if (mode != "direct")
                measure.smooth(rb);
            double t3 = now();
            if (!rev && mode != "star")
                measure.direct(raw);
            double t4 = now();
            tU += t1 - t0;
            tD += t2 - t1 + t4 - t3;
            tS += t3 - t2;
            int m = 0, u = 0;
            for (int i = 0; i < g.V; ++i) {
                m += g.s[i];
                auto &p = g.nb[i];
                u += g.s[i] * (g.s[p[0]] + g.s[p[2]] + g.s[p[4]]);
            }
            double m2 = pow(double(m) / g.V, 2);
            mag2 += m2;
            mag4 += m2 * m2;
            energy += u;
        }
        double cpu = double(clock() - start) / CLOCKS_PER_SEC;
        double norm = 1. / (3. * stride * g.V);
        for (size_t i = 0; i < raw.size(); i++) {
            cout << block << ',' << i + 2;
            raw[i].print(norm);
            rb[i].print(norm);
            cout << ',' << energy * norm << ',' << mag2 / stride << ',' << mag4 / stride << ','
                 << flips / (stride * double(g.V)) << ',' << tU << ',' << tD << ',' << tS << ',' << cpu
                 << '\n';
        }
        cout.flush();
    }
}
