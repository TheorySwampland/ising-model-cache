#pragma once
#include "../../src/ising.hpp"
#include <ctime>
#include <fstream>
#include <stdexcept>
using namespace std;

struct Insert {
    double s, j, d;
};
// For an axis a, b=(a+1)%3, c=(a+2)%3, use J=P_b-P_c,
// D=P_a-(P_b+P_c)/2.  Code k=21,22,23 holds the axial neighbours fixed.
struct Stars {
    Star base;
    array<Insert, 21 * 21 * 24> table;
    Stars() {
        for (int i = 0; i < 21; i++)
            for (int j = 0; j < 21; j++)
                for (int k = 0; k < 24; k++) {
                    auto b = base.item[i], c = base.item[j], a = base.item[k];
                    double p = 1. / (1. + exp(-a.logodds - b.logodds - c.logodds));
                    auto bond = [&](Star::Pair z) { return .5 * (p * z.pos - (1. - p) * z.neg); };
                    double axial = k >= 21 ? (2 * p - 1) * (k - 22) : bond(a);
                    table[Star::id(i, j, k)] = {2 * p - 1, bond(b) - bond(c),
                                                axial - .5 * (bond(b) + bond(c))};
                }
    }
    Insert get(int b, int c, int a) const { return table[Star::id(b, c, a)]; }
};

struct Moment {
    double q = 0, t = 0, A = 0, M = 0, X = 0, Y = 0, H = 0;
    inline void put(Insert l, Insert m, Insert r) {
        q += m.s * r.s;
        t += l.s * r.s;
        A += m.j * r.j;
        M += l.s * m.d * r.s;
        X += l.d * m.d * r.d;
        Y += l.j * m.d * r.j;
        H += m.d * r.d;
    }
    void write(ostream &out, double norm) const {
        for (double u : {q, t, A, M, X, Y, H})
            out << ',' << u / norm;
    }
};
