#pragma once
#include "bypass_rank.hpp"
#include "doubled_magnetic_chain.hpp"
#include "magnetic_substrate.hpp"

struct MarkedColor {
    Substrate support;
    std::vector<std::pair<int,int>> edges;
    std::vector<unsigned char> odd;
    std::array<int,4> marks{};
    explicit MarkedColor(const Lattice& graph):support(graph) {}
    void draw(const DoubledMagneticChain& chain,double theta,RNG& fill) {
        const auto& x=chain.one(); const auto& y=chain.two();
        support.sample_currents(x,y,theta,fill);edges.clear();
        if (!support.marked({x.a,x.b,x.a,x.b},edges,marks)) throw std::logic_error("missing endpoints");
        odd=support.marked_parity(edges,x);
    }
    double bypass(const MarkedColor& other,const std::vector<int>& required) const {
        std::vector<unsigned char> blocked(support.size());
        bool touches=false;
        for (int j:required) {
            int v=support.local_site(other.support.lattice_site(j));
            if (v>=0) {blocked[v]=1;touches=true;}
        }
        if (!touches) return 0;
        auto p=bypass_rank(support.size(),edges,blocked,odd,marks[0],marks[1]);
        return p.forced ? 1 : 1-std::ldexp(1.,-p.rank);
    }
};
