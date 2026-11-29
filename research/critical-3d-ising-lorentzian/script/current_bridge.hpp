#pragma once
#include "tree_cut.hpp"

class CurrentBridge {
    const Lattice& g;
    double even_probability;
    RNG rng;
    std::vector<unsigned char> state;
    std::vector<int> tested,touched,first,low,parent,queue,points,pivotal,red_sites;
    struct Frame {int v,next;};
public:
    struct Reading {int total,median; double marked,hit,native;};
    CurrentBridge(const Lattice& grid,double t,uint64_t seed) : g(grid),even_probability(t*t),
        rng(seed),state(g.edge.size()),first(g.point.size()),low(g.point.size()),parent(g.point.size()) {}

    void sample(const Current& red,const Current& vacuum) {
        for (int e : tested) state[e]=0;
        tested.clear();
        for (int v : touched) first[v]=0;
        touched.clear();
        // Every source-current pivotal is contained in this native odd component.
        queue={red.a}; first[red.a]=1;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int e : g.adj[v]) if (e>=0 && red.odd[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (!first[u]) {first[u]=1; queue.push_back(u);}
            }
        }
        red_sites=queue;
        for (int v : red_sites) first[v]=0;
        first[red.a]=low[red.a]=1; parent[red.a]=-1; touched.push_back(red.a);
        std::vector<Frame> stack={{red.a,0}};
        while (!stack.empty()) {
            Frame& top=stack.back();
            int v=top.v;
            if (top.next==6) {
                stack.pop_back();
                if (parent[v]>=0) {
                    int u=g.edge[parent[v]].a^g.edge[parent[v]].b^v;
                    low[u]=std::min(low[u],low[v]);
                }
                continue;
            }
            int e=g.adj[v][top.next++];
            if (e<0 || e==parent[v]) continue;
            if (!state[e]) {
                tested.push_back(e);
                state[e]=(red.odd[e] || vacuum.odd[e] || rng.unit()<even_probability) ? 2 : 1;
            }
            if (state[e]==1) continue;
            int u=g.edge[e].a^g.edge[e].b^v;
            if (!first[u]) {
                touched.push_back(u); first[u]=low[u]=static_cast<int>(touched.size());
                parent[u]=e; stack.push_back({u,0});
            } else low[v]=std::min(low[v],first[u]);
        }
        if (!first[red.b]) throw std::logic_error("double current lost its magnetic connection");
        points.clear(); pivotal.clear();
        for (int v=red.b;v!=red.a;) {
            int e=parent[v],u=g.edge[e].a^g.edge[e].b^v;
            if (low[v]>first[u]) {
                if (!red.odd[e] || vacuum.odd[e]) throw std::logic_error("bridge has incorrect current parity");
                pivotal.push_back(e);
                points.push_back(u); points.push_back(v);
            }
            v=u;
        }
    }
    Reading read(const SlabHole& hole) const {
        int median=0; double marked=0;
        for (int e : pivotal) {
            double p=hole.bond_probability(g.edge[e]);
            if (p>0) {++median; marked+=p;}
        }
        double hit=hole.hit(points),native=hole.hit(red_sites);
        if (hit>native+1.e-10 || hit>marked+1.e-10) throw std::logic_error("invalid bridge hit probability");
        return {static_cast<int>(pivotal.size()),median,marked,hit,native};
    }

    void write_trace(std::ostream& out) const {
        out<<pivotal.size();
        for (size_t i=pivotal.size();i>0;--i) {
            Edge e=g.edge[pivotal[i-1]];
            int difference=e.b-e.a;
            int axis=difference==1 ? 2 : difference==g.n ? 1 : 0;
            int key=1+3*e.a+axis;
            out<<' '<<(points[2*(i-1)]==e.a ? key : -key);
        }
        out<<'\n';
    }

    struct Contact {
        int bridges, incidence=0, native_incidence=0, common_edges=0, surface=0, middle=0;
    };
    Contact contact(const CurrentBridge& other,int radius) const {
        std::vector<int> native=other.red_sites, bridges=other.pivotal;
        std::sort(native.begin(),native.end());
        std::sort(bridges.begin(),bridges.end());
        Contact result{static_cast<int>(pivotal.size())};
        for (int e : pivotal) {
            result.common_edges+=std::binary_search(bridges.begin(),bridges.end(),e);
            for (int v : {g.edge[e].a,g.edge[e].b}) if (other.first[v]) {
                ++result.incidence;
                result.native_incidence+=std::binary_search(native.begin(),native.end(),v);
                Point q=g.point[v];
                int depth=g.half-std::max({std::abs(q.x),std::abs(q.y),std::abs(q.z)});
                result.surface+=8*depth<=radius;
                result.middle+=6*std::abs(q.z)<=radius;
            }
        }
        if (2*result.common_edges>result.native_incidence)
            throw std::logic_error("a common pivotal has left the opposite native component");
        return result;
    }

    struct Band {long long pairs=0; double joint=0, independent=0;};
    std::vector<Band> pair_spectrum(const SlabHole& hole,const Reading& reading) const {
        std::vector<Edge> edges;
        std::vector<double> weight;
        for (int e : pivotal) {
            double p=hole.bond_probability(g.edge[e]);
            if (p>0) {edges.push_back(g.edge[e]); weight.push_back(p);}
        }
        std::vector<int> bin(2*g.half+1);
        for (size_t t=1;t<bin.size();++t) bin[t]=1+bin[t/2];
        std::vector<Band> bands(bin.back()+1);
        auto distance=[&](int x,int y) {
            Point a=g.point[x],b=g.point[y];
            return std::max({std::abs(a.x-b.x),std::abs(a.y-b.y),std::abs(a.z-b.z)});
        };
        double second=reading.marked;
        for (size_t i=0;i<edges.size();++i) for (size_t j=0;j<i;++j) {
            auto e=edges[i],f=edges[j];
            int d=std::min({distance(e.a,f.a),distance(e.a,f.b),distance(e.b,f.a),distance(e.b,f.b)});
            double p=hole.joint_bond_probability(e,f), separate=weight[i]*weight[j];
            if (p+1.e-10<separate || p>std::min(weight[i],weight[j])+1.e-10)
                throw std::logic_error("inconsistent double bridge marking probability");
            if (g.half<=2 && std::abs(p-weight[i]-weight[j]+hole.hit({e.a,e.b,f.a,f.b}))>1.e-10)
                throw std::logic_error("four-leaf recursion disagrees with inclusion-exclusion");
            auto& b=bands[bin[d]];
            b.pairs+=2; b.joint+=2*p; b.independent+=2*separate;
            second+=2*p;
        }
        if (reading.marked*reading.marked>reading.hit*second+1.e-9)
            throw std::logic_error("conditional second moment exceeds actual hit bound");
        return bands;
    }
};
