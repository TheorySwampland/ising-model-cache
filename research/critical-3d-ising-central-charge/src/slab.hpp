#pragma once
#include "ising.hpp"

// Freeze every b-th plane along e3. Conditional on these planes all open slabs
// are independent. At stationarity, time averages inside distinct slabs are
// independent even when heat-bath observations within one slab are correlated.
// The signs on frozen planes may appear as fixed factors.
struct Slab {
    Lattice &g;
    int L, V, S, b;
    Star tab;
    vector<int> h;
    vector<double> J, B, spin;
    vector<int> active;
    Slab(Lattice &g, int b)
        : g(g), L(g.L), V(g.V), S(L * L), b(b), tab(g.beta), h(V), J(V), B(V), spin(V) {}
    // Distinct slabs for a pair, or at least one site on a frozen plane.
    bool ok(int z1, int z2) const {
        z1 = (z1 + L) % L;
        z2 = (z2 + L) % L;
        return z1 % b == 0 || z2 % b == 0 || z1 / b != z2 / b;
    }
    void sample(int offset, int inner) {
        active.clear();
        fill(J.begin(), J.end(), 0.);
        fill(B.begin(), B.end(), 0.);
        fill(spin.begin(), spin.end(), 0.);
        for (int i : g.checker)
            if ((i / S + b - offset) % b)
                active.push_back(i);
        for (int k = 0; k < inner; k++) {
            for (int i : active)
                g.local(i);
            for (int z = 0; z < L; z++) {
                int r = (z + b - offset) % b;
                if (r == 0)
                    continue;
                for (int i = z * S; i < (z + 1) * S; i++)
                    h[i] = g.sum(i);
            }
            for (int z = 0; z < L; z++) {
                int r = (z + b - offset) % b;
                if (r == 0)
                    continue;
                if (r == 1 || r == b - 1) {
                    for (int i = z * S; i < (z + 1) * S; i++)
                        spin[i] += g.conditional[6 + h[i]];
                    continue;
                }
                for (int i = z * S; i < (z + 1) * S; i++) {
                    int p[3];
                    for (int a = 0; a < 3; a++)
                        p[a] = tab.outer(h[g.nb[i][2 * a]] - g.s[i], h[g.nb[i][2 * a + 1]] - g.s[i]);
                    J[i] += tab.get(p[0], p[1], p[2]);
                    B[i] += 0.5 * (tab.get(p[2], p[0], p[1]) - tab.get(p[1], p[2], p[0]));
                    spin[i] += g.conditional[6 + h[i]];
                }
            }
        }
        for (int z = 0; z < L; z++) {
            bool fixed = (z + b - offset) % b == 0;
            for (int i = z * S; i < (z + 1) * S; i++) {
                J[i] /= inner;
                B[i] /= inner;
                spin[i] = fixed ? g.s[i] : spin[i] / inner;
            }
        }
    }
};
