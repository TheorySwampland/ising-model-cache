#pragma once
#include <map>
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include "four_port_block.hpp"

// Reduce a four-terminal uniform parity graph, keeping the exact conditional
// probability that an effective even edge still joins its two endpoints.
struct ReducedCenter {double lower,upper; int rank,vertices,groups; bool resolved;};

class TerminalNetwork {
    std::vector<std::map<int,double>> adj;
    std::vector<int> marks,queue;
    void insert(int u,int v,double p) {
        if (u==v) return;
        auto it=adj[u].find(v);
        if (it!=adj[u].end()) p=1-(1-p)*(1-it->second)/2;
        adj[u][v]=adj[v][u]=p;
    }
    void simplify() {
        queue.clear();
        for (int i=0;i<static_cast<int>(adj.size());++i)
            if (!marks[i] && !adj[i].empty() && adj[i].size()<=2) queue.push_back(i);
        for (size_t j=0;j<queue.size();++j) {
            int v=queue[j];
            if (marks[v] || adj[v].empty() || adj[v].size()>2) continue;
            auto first=*adj[v].begin(),last=*adj[v].rbegin();
            adj[first.first].erase(v);
            if (first.first!=last.first) {adj[last.first].erase(v); insert(first.first,last.first,first.second*last.second);}
            adj[v].clear();
            for (int u:{first.first,last.first})
                if (!marks[u] && !adj[u].empty() && adj[u].size()<=2) queue.push_back(u);
        }
    }
    bool contract_coins(RNG& rng) {
        int n=static_cast<int>(adj.size()); DSU dsu(n);
        bool has_coin=false;
        for (int v=0;v<n;++v) for (auto [u,p]:adj[v]) if (v<u && p>0) {
            has_coin=true;
            if (rng.unit()<p) dsu.join(v,u);
        }
        if (!has_coin) return false;
        auto old=std::move(adj);
        std::vector<int> rid(n,-1),image(n,-1),new_marks;
        for (int v=0;v<n;++v) if (marks[v] || !old[v].empty()) {
            int root=dsu.root(v);
            if (rid[root]<0) {rid[root]=static_cast<int>(new_marks.size()); new_marks.push_back(0);}
            image[v]=rid[root]; new_marks[image[v]]|=marks[v];
        }
        marks=std::move(new_marks); adj.clear(); adj.resize(marks.size());
        for (int v=0;v<n;++v) for (auto [u,p]:old[v]) if (v<u) insert(image[v],image[u],0);
        return true;
    }
    double small_rank(int rank) const {
        int n=static_cast<int>(adj.size());
        DSU forest(n);
        std::vector<std::vector<int>> tree(n);
        std::vector<std::pair<int,int>> chord;
        std::array<int,4> ports{};
        for (int v=0;v<n;++v) {
            for (int j=0;j<4;++j) if (marks[v] & (1<<j)) ports[j]=v;
            for (auto [u,p]:adj[v]) if (v<u) {
                if (forest.join(v,u)) {tree[v].push_back(u); tree[u].push_back(v);}
                else chord.emplace_back(v,u);
            }
        }
        if (static_cast<int>(chord.size())!=rank) throw std::logic_error("incorrect reduced rank");
        std::vector<int> order{ports[0]},parent(n,-2),charge(n);
        parent[ports[0]]=-1;
        for (int v:ports) charge[v]^=1;
        for (size_t j=0;j<order.size();++j) for (int u:tree[order[j]]) if (parent[u]==-2) {
            parent[u]=order[j]; order.push_back(u);
        }
        int hits=0,total=1<<rank;
        for (int bits=0;bits<total;++bits) {
            forest.clear(); auto parity=charge;
            for (int k=0;k<rank;++k) if (bits&(1<<k)) {
                auto [v,u]=chord[k]; parity[v]^=1; parity[u]^=1; forest.join(v,u);
            }
            for (auto it=order.rbegin();it!=order.rend();++it) {
                int v=*it;
                if (parent[v]>=0 && parity[v]) {parity[parent[v]]^=1; forest.join(v,parent[v]);}
            }
            int root=forest.root(ports[0]);
            hits+=std::all_of(ports.begin()+1,ports.end(),[&](int u){return forest.root(u)==root;});
        }
        return double(hits)/total;
    }
public:
    TerminalNetwork(int n,const std::vector<std::pair<int,int>>& edges,const std::array<int,4>& port,double t)
        :adj(n),marks(n) {
        for (auto [v,u]:edges) insert(v,u,t);
        for (int j=0;j<4;++j) marks[port[j]]|=1<<j;
    }
    ReducedCenter reduce(RNG& rng) {
        while (true) {
            simplify();
            if (!contract_coins(rng)) break;
        }
        // Contraction can turn a two-vertex separator into a new articulation.
        // Integrate one-versus-three arms again before counting the remaining rank.
        std::vector<int> id(adj.size(),-1);
        std::array<int,4> ports{};
        std::vector<std::pair<int,int>> edges;
        int n=0,groups=0;
        for (int v=0;v<static_cast<int>(adj.size());++v) if (marks[v] || !adj[v].empty()) {
            id[v]=n++;
            for (int j=0;j<4;++j) if (marks[v] & (1<<j)) ports[j]=id[v];
            groups+=marks[v]!=0;
        }
        for (int v=0;v<static_cast<int>(adj.size());++v)
            for (auto [u,p]:adj[v]) if (v<u) edges.emplace_back(id[v],id[u]);
        auto active=active_blocks(n,edges,ports);
        ReducedCenter result{1,1,0,0,groups,true};
        bool impossible=false;
        std::vector<int> local_id(n);
        for (const auto& b:active) {
            int size=static_cast<int>(b.vertex.size()),rank=static_cast<int>(b.edge.size())+1-size;
            result.rank+=rank; result.vertices+=size;
            if (rank>10) {result.lower=0; result.resolved=false; continue;}
            for (int i=0;i<size;++i) local_id[b.vertex[i]]=i;
            std::vector<std::pair<int,int>> local;
            for (auto [v,u]:b.edge) local.emplace_back(local_id[v],local_id[u]);
            std::array<int,4> local_ports{};
            int j=0;
            for (size_t i=0;i<b.port.size();++i)
                for (int k=0;k<b.count[i];++k) local_ports[j++]=local_id[b.port[i]];
            TerminalNetwork piece(size,local,local_ports,0);
            double prob=piece.small_rank(rank);
            impossible|=prob==0;
            result.lower*=prob; result.upper*=prob;
        }
        if (impossible) result.resolved=true;
        return result;
    }
};
