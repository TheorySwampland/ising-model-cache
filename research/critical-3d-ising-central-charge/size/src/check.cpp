#include "panel.hpp"
#include <numeric>
using namespace std;
double largest = 0, quant = 0;
size_t checks = 0;
void close_to(double x, double y, double tol = 1.e-12) {
    checks++;
    double d = abs(x - y);
    largest = max(largest, d);
    if (!isfinite(d) || d > tol)
        throw runtime_error("different values: " + to_string(x) + " and " + to_string(y));
}
template <int L> void test(int seed, int offset, int inner) {
    Cube<L> g(seed);
    Lattice r(L, seed);
    auto same = [&]() {
        if (!equal(g.s.begin(), g.s.end(), r.s.begin()))
            throw runtime_error("spin trajectory");
        if (!equal(begin(g.rng.state), end(g.rng.state), begin(r.rng.state)))
            throw runtime_error("RNG");
    };
    same();
    for (int count : {0, 1, 5, 9, 12}) {
        g.step(count);
        r.step(count);
        same();
    }
    auto other = g;
    Panel<L, double> p(g);
    Panel<L, float> f(other);
    p.sample(offset, inner);
    f.sample(offset, inner);
    if (g.s != other.s)
        throw runtime_error("mixed precision changed the trajectory");
    int S = L * L, Z = p.Z;
    Star t;
    vector<double> J(g.V), B(g.V), U(g.V);
    for (int start = 0; start < Z; start += 8) {
        int w = (start + offset) % L;
        for (int i = w * S; i < w * S + S; i++)
            U[i] = r.s[i];
        for (int k = 0; k < inner; k++) {
            for (int color = 0; color < 2; color++)
                for (int j = 1; j <= 7; j++) {
                    int z = (w + j) % L;
                    for (int i = z * S; i < (z + 1) * S; i++)
                        if (((i % L + i / L % L + z) % 2) == color)
                            r.local(i);
                }
            for (int j = 1; j <= 7; j++) {
                int z = (w + j) % L;
                for (int i = z * S; i < (z + 1) * S; i++) {
                    U[i] += tanh(Kc * r.sum(i)) / inner;
                    if (j == 1 || j == 7)
                        continue;
                    int a[3];
                    for (int k1 = 0; k1 < 3; k1++)
                        a[k1] = t.outer(r.sum(r.nb[i][2 * k1]) - r.s[i],
                                        r.sum(r.nb[i][2 * k1 + 1]) - r.s[i]);
                    J[i] += t.get(a[0], a[1], a[2]) / inner;
                    B[i] += (t.get(a[2], a[0], a[1]) - t.get(a[1], a[2], a[0])) / (2 * inner);
                }
            }
        }
    }
    same();
    for (int i = 0; i < Z * S; i++) {
        const int j = r.shift(i, 2, offset);
        close_to(U[j], p.U[i]);
        close_to(B[j], p.B[i]);
        close_to(J[j], p.J[i]);
    }
    for (int n = 4; n <= min(L / 4, 32); n++) {
        auto v = p.read(n);
        auto a = f.read(n);
        double A = 0, H = 0, M = 0, q = 0, twice = 0;
        int qa = 0, ma = 0, aa = 0;
        for (int i = 0; i < r.V; i++) {
            int z = (i / S + L - offset) % L;
            if (z < 0 || z + n >= Z)
                continue;
            int upper = r.shift(i, 2, n), lower = r.shift(i, 2, -n);
            auto separate = [](int x, int y) {
                return (x % 8 == 0) || (y % 8 == 0) || ((x >> 3) != (y >> 3));
            };
            if (!separate(z, z + n))
                continue;
            q += U[i] * U[upper];
            qa++;
            int d = p.edge(n);
            if (min(z % 8, 8 - z % 8) >= d && min((z + n) % 8, 8 - (z + n) % 8) >= d) {
                A += J[i] * J[upper];
                H += B[i] * B[upper] + J[i] * J[upper] / 4;
                aa++;
            }
            if (z < n || z % 8 < 2 || z % 8 > 6 || !separate(z - n, z) || !separate(z - n, z + n))
                continue;
            M += B[i] * U[upper] * U[lower];
            twice += U[upper] * U[lower];
            ma++;
        }
        close_to(v.A, A / aa);
        close_to(v.H, H / aa);
        close_to(v.q, q / qa);
        close_to(v.t, twice / ma);
        close_to(v.M, M / ma);
        close_to(v.A, accumulate(v.col.begin(), v.col.end(), 0.) / p.bins);
        quant = max({quant, abs(v.A - a.A), abs(v.H - a.H)});
        if (abs(v.A - a.A) > 2e-11 || abs(v.q - a.q) > 2e-8 || abs(v.M - a.M) > 2e-9)
            throw runtime_error("precision");
    }
}
int main() {
    test<32>(91911, 0, 2);
    test<36>(92015, 35, 3);
    test<36>(92017, 11, 19);
    test<132>(81428, 125, 2);
    cout << checks << " reference comparisons passed. Largest double-precision difference " << largest
         << ". Largest shear difference after float storage " << quant << ".\n";
}
