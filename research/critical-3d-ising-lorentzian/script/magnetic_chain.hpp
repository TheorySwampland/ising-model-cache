#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

class MagneticChain {
    FKSampler fk;
    const Source& start;
    const Source& other;
    double t, bias;
    std::vector<double> first_mass, other_mass;
    Current state, measured;
    bool cross_only, crossed = false;

    Current draw(bool cross, double weight) {
        const auto& finish = cross ? other : start;
        const auto& mass = cross ? other_mass : first_mass;
        double roll = fk.rng.unit() * weight;
        int a = -1;
        for (auto s : start) {
            double term = s.w * mass[fk.d.root(s.u)];
            if (term == 0) continue;
            a = s.u;
            if ((roll -= term) <= 0) break;
        }
        if (a < 0) throw std::logic_error("missing first mark");
        int root = fk.d.root(a);
        roll = fk.rng.unit() * mass[root];
        int b = -1;
        for (auto s : finish) if (fk.d.root(s.u) == root) {
            b = s.u;
            if ((roll -= s.w) <= 0) break;
        }
        if (b < 0) throw std::logic_error("missing connected second mark");
        return fk.parity(a,b);
    }

public:
    double q = 0, cross_weight = 0;
    MagneticChain(const Lattice& g, double beta, uint64_t seed, const Source& a,
                  const Source& b, double bias_in, bool fixed_sector)
        : fk(g,beta,seed), start(a), other(b), t(std::tanh(beta)), bias(bias_in),
          first_mass(g.point.size()), other_mass(g.point.size()),
          state{a.front().u, a.front().u, std::vector<unsigned char>(g.edge.size())}, cross_only(fixed_sector) {
        if (!cross_only) return;
        auto maximum = [](const Source& f) {
            return std::max_element(f.begin(), f.end(), [](Site x, Site y){return x.w < y.w;})->u;
        };
        state.a = maximum(a);
        state.b = maximum(b);
        Point target = g.point[state.b];
        int v = state.a;
        while (v != state.b) {
            Point p = g.point[v];
            int dir = p.x != target.x ? (p.x < target.x ? 0 : 1)
                    : p.y != target.y ? (p.y < target.y ? 2 : 3) : (p.z < target.z ? 4 : 5);
            int edge = g.adj[v][dir];
            state.odd.at(edge) = 1;
            v = g.edge[edge].a ^ g.edge[edge].b ^ v;
        }
    }

    void sweep() {
        fk.d.clear();
        fk.forest.clear();
        fk.chord.clear();
        for (int i = 0; i < static_cast<int>(fk.g.edge.size()); ++i) {
            if (!state.odd[i] && fk.rng.unit() >= t) continue;
            auto edge = fk.g.edge[i];
            (fk.d.join(edge.a,edge.b) ? fk.forest : fk.chord).push_back(i);
        }
        std::fill(first_mass.begin(),first_mass.end(),0);
        std::fill(other_mass.begin(),other_mass.end(),0);
        for (auto s : start) first_mass[fk.d.root(s.u)] += s.w;
        for (auto s : other) other_mass[fk.d.root(s.u)] += s.w;
        double self = 0;
        cross_weight = 0;
        for (auto s : start) {
            int root = fk.d.root(s.u);
            self += s.w * first_mass[root];
            cross_weight += s.w * other_mass[root];
        }
        q = cross_only ? 1 : bias * cross_weight / (self + bias * cross_weight);
        crossed = fk.rng.unit() < q;
        state = draw(crossed, crossed ? cross_weight : self);
    }

    const Current& cross_record() {
        if (crossed) return state;
        measured = draw(true,cross_weight);
        return measured;
    }
    const FKSampler& open_graph() const {return fk;}
};
