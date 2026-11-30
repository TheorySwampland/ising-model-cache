// Two independent currents with identical endpoints, sampled with the squared spin two-point weight.
#pragma once
#include "magnetic_chain.hpp"
#include <map>

class DoubledMagneticChain {
    const Lattice& graph;
    const Source& left;
    const Source& right;
    double t;
    RNG marks;
    FKSampler first,second;
    Current x,y;
    void complete(FKSampler& fk,const Current& current) {
        fk.d.clear(); fk.forest.clear(); fk.chord.clear();
        for (int i=0;i<static_cast<int>(graph.edge.size());++i)
            if (current.odd[i] || fk.rng.unit()<t) {
                auto e=graph.edge[i];
                (fk.d.join(e.a,e.b) ? fk.forest : fk.chord).push_back(i);
            }
    }
public:
    DoubledMagneticChain(const Lattice& g,double beta,uint64_t seed,const Source& a,const Source& b)
        :graph(g),left(a),right(b),t(std::tanh(beta)),marks(seed),first(g,beta,marks.rng()),
         second(g,beta,marks.rng()),x{a.front().u,b.front().u,std::vector<unsigned char>(g.edge.size())},y(x) {
        auto center=[](const Source& p){
            return std::max_element(p.begin(),p.end(),[](auto u,auto v){return u.w<v.w;})->u;
        };
        x.a=center(a); x.b=center(b);
        for (int v=x.a;v!=x.b;) {
            auto here=g.point[v],end=g.point[x.b];
            int dir=here.x!=end.x ? (here.x<end.x ? 0 : 1)
                : here.y!=end.y ? (here.y<end.y ? 2 : 3) : (here.z<end.z ? 4 : 5);
            int e=g.adj[v][dir]; x.odd[e]=1; v=g.edge[e].a^g.edge[e].b^v;
        }
        y=x;
    }
    void sweep() {
        complete(first,x); complete(second,y);
        auto key=[&](int v){return std::pair<int,int>{first.d.root(v),second.d.root(v)};};
        std::map<std::pair<int,int>,double> mass;
        for (auto s:right) mass[key(s.u)]+=s.w;
        double total=0;
        for (auto s:left) total+=s.w*mass[key(s.u)];
        if (!(total>0)) throw std::logic_error("no feasible doubled magnetic endpoints");
        int a=-1,b=-1; double u=marks.unit()*total;
        for (auto s:left) {
            double q=s.w*mass[key(s.u)];
            if (!q) continue;
            a=s.u; if ((u-=q)<=0) break;
        }
        auto label=key(a);
        u=marks.unit()*mass[label];
        for (auto s:right) if (key(s.u)==label) {
            b=s.u; if ((u-=s.w)<=0) break;
        }
        if (b<0) throw std::logic_error("doubled endpoint draw failed");
        x=first.parity(a,b); y=second.parity(a,b);
    }
    const Current& one() const {return x;}
    const Current& two() const {return y;}
};
