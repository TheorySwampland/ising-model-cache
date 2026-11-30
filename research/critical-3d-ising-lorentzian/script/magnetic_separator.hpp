// Mandatory sites and bypass edges on the marked paths of a connected graph.
#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

struct MagneticSeparators {
    bool disconnected=false;
    std::vector<int> sites,edges,components_after_erasure;
};

struct SiteAccess {
    double bridge_bound=0,bound=0;
    bool paid=false,mandatory=false,has_partner=false;
};

class MagneticSeparatorGraph {
    const std::vector<std::pair<int,int>>& edges;
    std::vector<std::vector<int>> adjacent;
    int a,b;
    MagneticSeparators original;
    std::vector<unsigned char> mandatory;

    MagneticSeparators separate(int removed,bool keep_components) const {
        MagneticSeparators cut;
        if (removed==a || removed==b) {cut.disconnected=true;return cut;}
        int n=static_cast<int>(adjacent.size());
        std::vector<int> pre(n,-1),low(n),parent_edge(n,-1),next(n),stack{a};
        std::vector<unsigned char> contains_b(n);
        if (keep_components) {cut.components_after_erasure.assign(n,1);cut.components_after_erasure[a]=0;}
        int time=0; pre[a]=low[a]=time++; contains_b[b]=1;
        while (!stack.empty()) {
            int v=stack.back();
            if (next[v]<static_cast<int>(adjacent[v].size())) {
                int e=adjacent[v][next[v]++]; if (e==parent_edge[v]) continue;
                int u=v^edges[e].first^edges[e].second;
                if (u==removed) continue;
                if (pre[u]>=0) {low[v]=std::min(low[v],pre[u]);continue;}
                parent_edge[u]=e;pre[u]=low[u]=time++;stack.push_back(u);
            } else {
                stack.pop_back(); if (stack.empty()) continue;
                int p=stack.back();
                if (low[v]>=pre[p]) {
                    if (keep_components) ++cut.components_after_erasure[p];
                    if (contains_b[v] && p!=a) cut.sites.push_back(p);
                }
                if (contains_b[v] && low[v]>pre[p]) cut.edges.push_back(parent_edge[v]);
                low[p]=std::min(low[p],low[v]); contains_b[p]|=contains_b[v];
            }
        }
        cut.disconnected=pre[b]<0;
        if (!cut.disconnected) {cut.sites.push_back(a);cut.sites.push_back(b);}
        return cut;
    }
public:
    MagneticSeparatorGraph(int n,const std::vector<std::pair<int,int>>& topology,int first,int last)
        :edges(topology),adjacent(n),a(first),b(last),mandatory(n) {
        for (int i=0;i<static_cast<int>(edges.size());++i) {
            auto [v,u]=edges[i];adjacent[v].push_back(i);adjacent[u].push_back(i);
        }
        original=separate(-1,true);
        if (original.disconnected) throw std::logic_error("missing magnetic path");
        for (int v:original.sites) mandatory[v]=1;
    }
    const std::vector<int>& required_sites() const {return original.sites;}
    std::vector<int> required_without(int z) const {return separate(z,false).sites;}
    SiteAccess access(int z,const std::vector<unsigned char>& odd) const {
        SiteAccess result;
        if (mandatory[z]) {result.bridge_bound=result.bound=1;result.mandatory=result.paid=true;return result;}
        auto cut=separate(z,false);
        if (cut.disconnected) throw std::logic_error("missed mandatory site");
        std::vector<unsigned char> gates(edges.size());
        for (int e:cut.edges) {gates[e]=1;result.paid|=!odd[e];}
        if (!cut.edges.empty()) {
            DSU parts(static_cast<int>(adjacent.size()));int components=static_cast<int>(adjacent.size());
            for (int e=0;e<static_cast<int>(edges.size());++e) {
                auto [u,v]=edges[e]; if (!gates[e] && parts.join(u,v)) --components;
            }
            int rank=static_cast<int>(cut.edges.size())+1-components;
            result.bridge_bound=1-std::ldexp(1.,-rank);
        }
        result.bound=result.bridge_bound;
        for (int v:cut.sites) if (!mandatory[v]) {
            result.has_partner=true;
            int rank=static_cast<int>(adjacent[v].size())-original.components_after_erasure[v];
            if (rank<0) throw std::logic_error("negative incident-edge rank");
            result.bound=std::max(result.bound,std::ldexp(1.,-rank));
            bool empty=std::none_of(adjacent[v].begin(),adjacent[v].end(),[&](int e){return odd[e];});
            result.paid|=empty;
        }
        return result;
    }
    std::vector<unsigned char> marked_odd_component(const std::vector<unsigned char>& odd) const {
        std::vector<unsigned char> seen(adjacent.size());std::vector<int> queue{a};seen[a]=1;
        for (size_t j=0;j<queue.size();++j) for (int e:adjacent[queue[j]]) if (odd[e]) {
            int v=queue[j]^edges[e].first^edges[e].second;
            if (!seen[v]) {seen[v]=1;queue.push_back(v);}
        }
        if (!seen[b]) throw std::logic_error("invalid source parity");
        return seen;
    }
};
