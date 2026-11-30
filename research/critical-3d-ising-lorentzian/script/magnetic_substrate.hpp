#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

class Substrate {
    const Lattice& g;
    std::vector<unsigned char> open;
    std::vector<int> sign,index,sites;
    DSU components;
public:
    explicit Substrate(const Lattice& grid):g(grid),open(g.edge.size()),sign(g.point.size()),
        index(g.point.size(),-1),components(static_cast<int>(g.point.size())) {}
    bool sample_currents(const Current& x,const Current& y,double theta,RNG& fill) {
        components.clear();
        for (size_t e=0;e<g.edge.size();++e) {
            open[e]=x.odd[e] || y.odd[e] || fill.unit()<theta;
            if (open[e]) components.join(g.edge[e].a,g.edge[e].b);
        }
        return components.root(x.a)==components.root(y.a);
    }
    const std::vector<unsigned char>& support() const {return open;}
    bool lift(const Current& x,const Current& y,double theta,double add,RNG& fill,RNG& color) {
        bool physical=sample_currents(x,y,theta,fill);
        for (int i=0;i<static_cast<int>(sign.size());++i) if (components.p[i]<0) sign[i]=color.bit();
        for (int i=0;i<static_cast<int>(sign.size());++i) sign[i]=sign[components.root(i)];
        for (size_t e=0;e<g.edge.size();++e) if (!open[e]) {
            const auto& f=g.edge[e];
            open[e]=sign[f.a]==sign[f.b] && color.unit()<add;
        }
        return physical;
    }
    bool marked(const std::array<int,4>& original,std::vector<std::pair<int,int>>& edges,
                std::array<int,4>& marks) {
        for (int v:sites) index[v]=-1;
        sites={original[0]}; index[sites.front()]=0;
        for (size_t i=0;i<sites.size();++i) {
            int v=sites[i];
            for (int e:g.adj[v]) if (e>=0 && open[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (index[u]<0) {index[u]=static_cast<int>(sites.size()); sites.push_back(u);}
                if (v<u) edges.emplace_back(index[v],index[u]);
            }
        }
        for (int j=0;j<4;++j) marks[j]=index[original[j]];
        return *std::min_element(marks.begin(),marks.end())>=0;
    }
    Point location(int v) const {return g.point[sites[v]];}
    int lattice_site(int v) const {return sites[v];}
    int local_site(int v) const {return index[v];}
    std::vector<unsigned char> marked_parity(const std::vector<std::pair<int,int>>& edges,
                                             const Current& current) const {
        std::vector<unsigned char> odd;
        odd.reserve(edges.size());
        for (auto [j,k]:edges) {
            int u=sites[j],v=sites[k],delta=std::abs(v-u);
            int axis=delta==1 ? 2 : delta==g.n ? 1 : 0;
            int e=g.adj[u][2*axis+(u>v)];
            if (e<0 || (g.edge[e].a^g.edge[e].b^u)!=v) throw std::logic_error("lost lattice edge");
            odd.push_back(current.odd[e]);
        }
        return odd;
    }
    int size() const {return static_cast<int>(sites.size());}
};
