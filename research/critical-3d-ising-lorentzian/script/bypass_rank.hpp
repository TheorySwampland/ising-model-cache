// Which bridge parities are required by every path bypassing the actual blue base component?
#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

struct Bypass {bool forced=false,realized=false,actual_cut=false;int gates=0,rank=0;};

inline Bypass bypass_rank(int n,const std::vector<std::pair<int,int>>& edges,
                          const std::vector<unsigned char>& blocked,const std::vector<unsigned char>& odd,
                          int a,int b) {
    Bypass result;
    if (blocked[a] || blocked[b]) {result.forced=result.realized=result.actual_cut=true;return result;}
    std::vector<std::vector<int>> adj(n);
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        auto [u,v]=edges[i];
        if (!blocked[v] && !blocked[u]) {adj[v].push_back(i);adj[u].push_back(i);}
    }
    std::vector<int> order{a},tree{a},parent(n,-1),pre(n,-1),low(n),next(n);
    std::vector<unsigned char> contains(n),gates(edges.size());
    pre[a]=low[a]=0; contains[b]=1;
    while (!tree.empty()) {
        int v=tree.back();
        if (next[v]<static_cast<int>(adj[v].size())) {
            int e=adj[v][next[v]++]; if (e==parent[v]) continue;
            int u=edges[e].first^edges[e].second^v;
            if (pre[u]>=0) {low[v]=std::min(low[v],pre[u]);continue;}
            parent[u]=e;pre[u]=low[u]=static_cast<int>(order.size());order.push_back(u);tree.push_back(u);
        } else {
            tree.pop_back();
            if (v==a) continue;
            int p=tree.back();
            if (low[v]>pre[p] && contains[v]) {
                gates[parent[v]]=1;++result.gates;result.realized|=!odd[parent[v]];
            }
            low[p]=std::min(low[p],low[v]); contains[p]|=contains[v];
        }
    }
    if (pre[b]<0) {result.forced=result.realized=result.actual_cut=true;return result;}
    DSU all(n),actual(n);
    int components=n;
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        auto [v,u]=edges[i];
        if (!gates[i] && all.join(v,u)) --components;
        if (odd[i] && !blocked[u] && !blocked[v]) actual.join(v,u);
    }
    result.rank=result.gates+1-components;
    result.actual_cut=actual.root(a)!=actual.root(b);
    if (result.rank<0 || result.rank>result.gates || (result.realized && !result.actual_cut))
        throw std::logic_error("invalid bypass constraint rank");
    return result;
}
