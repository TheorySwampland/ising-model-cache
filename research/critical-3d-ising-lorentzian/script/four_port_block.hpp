#pragma once
#include <algorithm>
#include <array>
#include <stdexcept>
#include <utility>
#include <vector>

struct Block {
    std::vector<std::pair<int,int>> edge;
    std::vector<int> vertex,port,count,edge_index;
};

inline std::vector<Block> vertex_blocks(int n,const std::vector<std::pair<int,int>>& edges,int root) {
    std::vector<std::vector<int>> adj(n);
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        adj[edges[i].first].push_back(i); adj[edges[i].second].push_back(i);
    }
    std::vector<int> stack{root},history,parent(n,-1),seen(n,-1),low(n),cursor(n),listed(n,-1);
    std::vector<Block> blocks;
    int clock=0; seen[root]=low[root]=clock++;
    while (!stack.empty()) {
        int v=stack.back();
        if (cursor[v]<static_cast<int>(adj[v].size())) {
            int e=adj[v][cursor[v]++]; if (e==parent[v]) continue;
            int u=edges[e].first^edges[e].second^v;
            if (seen[u]>=0) {
                if (seen[u]<seen[v]) {history.push_back(e); low[v]=std::min(low[v],seen[u]);}
                continue;
            }
            history.push_back(e); stack.push_back(u);
            parent[u]=e; seen[u]=low[u]=clock++;
            continue;
        }
        stack.pop_back();
        if (stack.empty()) continue;
        int p=stack.back();
        low[p]=std::min(low[p],low[v]);
        if (low[v]<seen[p]) continue;
        int id=static_cast<int>(blocks.size()); blocks.emplace_back();
        auto& b=blocks.back();
        int e;
        do {
            e=history.back(); history.pop_back();
            auto f=edges[e]; b.edge.push_back(f);b.edge_index.push_back(e);
            for (int u:{f.first,f.second}) if (listed[u]!=id) {listed[u]=id; b.vertex.push_back(u);}
        } while (e!=parent[v]);
    }
    return blocks;
}

inline std::vector<Block> active_blocks(int n,const std::vector<std::pair<int,int>>& edges,const std::array<int,4>& marks) {
    auto blocks=vertex_blocks(n,edges,0);
    // The incidence tree includes all original vertices, not just articulation points.
    std::vector<std::vector<int>> tree(n+blocks.size());
    for (int i=0;i<static_cast<int>(blocks.size());++i) for (int v:blocks[i].vertex) {
        tree[v].push_back(n+i); tree[n+i].push_back(v);
    }
    std::vector<int> order{0},up(tree.size(),-2),below(tree.size());
    up[0]=-1;
    for (int m:marks) ++below[m];
    for (size_t j=0;j<order.size();++j) {
        int v=order[j];
        for (int u:tree[v]) if (up[u]==-2) {up[u]=v; order.push_back(u);}
    }
    if (order.size()!=tree.size()) throw std::logic_error("disconnected block-cut tree");
    for (auto i=order.rbegin();i!=order.rend();++i) if (up[*i]>=0) below[up[*i]]+=below[*i];
    std::vector<Block> active;
    for (int i=0;i<static_cast<int>(blocks.size());++i) {
        auto& b=blocks[i];
        for (int v:b.vertex) {
            int k=up[n+i]==v ? 4-below[n+i] : below[v];
            if (k>0) {b.port.push_back(v); b.count.push_back(k);}
        }
        if (b.port.size()<2 || (b.port.size()==2 && b.count[0]!=2)) continue;
        active.push_back(std::move(b));
    }
    return active;
}
