// Keep the interface and the bridges of its complement. Source parities on the reduced graph are uniform.
#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

struct ContactProjection {
    using EdgeList=std::vector<std::pair<int,int>>;
    int sites,a,b,vertices=0;
    EdgeList edges;
    std::vector<int> original;
    std::vector<std::vector<int>> source_forms;
    std::vector<unsigned char> solid;
    std::vector<int> order,parent_edge,chords;

    ContactProjection(const EdgeList& topology,const std::vector<int>& index,int shared,int first,int last,
                      int collar):sites(shared) {
        int n=static_cast<int>(index.size());
        std::vector<std::vector<int>> adjacency(n);
        for (int e=0;e<static_cast<int>(topology.size());++e) {
            auto [u,v]=topology[e];adjacency[u].push_back(e);adjacency[v].push_back(e);
        }
        // Negative collar wires every connected complement component. Otherwise preserve its bridges.
        std::vector<unsigned char> kept(n),bridge(topology.size());std::vector<int> queue;
        for (int v=0;v<n;++v) if (index[v]>=0 || v==first || v==last) {kept[v]=1;queue.push_back(v);}
        size_t begin=0;
        for (int step=0;step<collar;++step) {
            size_t end=queue.size();
            while (begin<end) {
                int v=queue[begin++];
                for (int e:adjacency[v]) {
                    auto [x,y]=topology[e];int u=x^y^v;
                    if (!kept[u]) {kept[u]=1;queue.push_back(u);}
                }
            }
        }
        if (collar>=0) {
            std::vector<int> pre(n,-1),low(n),parent(n,-1),next(n),stack;int time=0;
            for (int root=0;root<n;++root) if (!kept[root] && pre[root]<0) {
                pre[root]=low[root]=time++;stack={root};
                while (!stack.empty()) {
                    int v=stack.back();
                    if (next[v]<static_cast<int>(adjacency[v].size())) {
                        int e=adjacency[v][next[v]++];if (e==parent[v]) continue;
                        auto [x,y]=topology[e];int u=x^y^v;if (kept[u]) continue;
                        if (pre[u]>=0) {low[v]=std::min(low[v],pre[u]);continue;}
                        parent[u]=e;pre[u]=low[u]=time++;stack.push_back(u);
                    } else {
                        stack.pop_back();if (stack.empty()) continue;
                        int p=stack.back();bridge[parent[v]]=low[v]>pre[p];low[p]=std::min(low[p],low[v]);
                    }
                }
            }
        }
        DSU groups(n);
        for (int e=0;e<static_cast<int>(topology.size());++e) {
            auto [x,y]=topology[e];if (!kept[x] && !kept[y] && !bridge[e]) groups.join(x,y);
        }
        std::vector<int> group=index;
        int anchors=shared;
        for (int v:{first,last}) if (group[v]<0) group[v]=anchors++;
        int total=anchors;
        for (int v=0;v<n;++v) {
            int root=groups.root(v);if (group[root]<0) group[root]=total++;
            group[v]=group[root];
        }
        std::vector<unsigned char> known(total);
        for (int v=0;v<n;++v) if (groups.p[v]==-1) known[group[v]]=1;
        EdgeList raw;std::vector<int> source;
        for (int e=0;e<static_cast<int>(topology.size());++e) {
            auto [u,v]=topology[e];int x=group[u],y=group[v];if (x==y) continue;
            raw.emplace_back(x,y);source.push_back(e);
        }
        finish(raw,source,known,anchors,group[first],group[last]);
    }
    ContactProjection(const EdgeList& raw,std::vector<std::vector<int>>& forms,const std::vector<unsigned char>& known,
                      int shared,int anchors,int first,int last):sites(shared) {
        std::vector<int> source(raw.size());std::iota(source.begin(),source.end(),0);
        finish(raw,source,known,anchors,first,last);
        for (int e:original) source_forms.push_back(std::move(forms[e]));
    }
private:
    void finish(const EdgeList& raw,const std::vector<int>& source,const std::vector<unsigned char>& known,
                int anchors,int first,int last) {
        int total=static_cast<int>(known.size());std::vector<std::vector<int>> adj(total);
        for (int i=0;i<static_cast<int>(raw.size());++i) {
            auto [x,y]=raw[i];adj[x].push_back(i);adj[y].push_back(i);
        }
        std::vector<int> degree(total),leaves;
        std::vector<unsigned char> used(raw.size());
        for (int v=0;v<total;++v) {
            degree[v]=static_cast<int>(adj[v].size());if (v>=anchors && degree[v]==1) leaves.push_back(v);
        }
        for (size_t j=0;j<leaves.size();++j) {
            int v=leaves[j];
            for (int e:adj[v]) if (!used[e]) {
                used[e]=1;int u=raw[e].first^raw[e].second^v;
                --degree[v];if (--degree[u]==1 && u>=anchors) leaves.push_back(u);
            }
        }
        std::vector<int> reduced(total,-1);
        for (int v=0;v<total;++v) if (v<anchors || degree[v]>=3) {
            reduced[v]=vertices++;solid.push_back(known[v]);
        }
        a=reduced[first];b=reduced[last];
        for (int v=0;v<total;++v) if (reduced[v]>=0) for (int start:adj[v]) if (!used[start]) {
            int u=v,e=start;
            do {
                used[e]=1;u^=raw[e].first^raw[e].second;
                if (reduced[u]>=0) break;
                int next=-1;for (int f:adj[u]) if (!used[f]) {next=f;break;}
                if (next<0) throw std::logic_error("broken series path in the magnetic projection");
                e=next;
            } while (true);
            if (u!=v) {edges.emplace_back(reduced[v],reduced[u]);original.push_back(source[start]);}
        }
        // Prepare one fixed spanning tree for independent conditional draws.
        DSU forest(vertices);std::vector<std::vector<int>> tree(vertices);
        for (int e=0;e<static_cast<int>(edges.size());++e) {
            auto [x,y]=edges[e];
            if (forest.join(x,y)) {tree[x].push_back(e);tree[y].push_back(e);} else chords.push_back(e);
        }
        order={a};parent_edge.assign(vertices,-1);
        for (size_t i=0;i<order.size();++i) {
            int v=order[i];for (int e:tree[v]) if (e!=parent_edge[v]) {
                int u=edges[e].first^edges[e].second^v;parent_edge[u]=e;order.push_back(u);
            }
        }
        if (static_cast<int>(order.size())!=vertices) throw std::logic_error("disconnected reduced magnetic graph");
    }
public:
    std::vector<unsigned char> project(const std::vector<unsigned char>& full) const {
        std::vector<unsigned char> bits;bits.reserve(original.size());
        if (source_forms.empty()) {for (int e:original) bits.push_back(full[e]);}
        else for (const auto& form:source_forms) {
            unsigned char value=0;for (int e:form) value^=full[e];bits.push_back(value);
        }
        return bits;
    }
    template<class Bit> std::vector<unsigned char> draw(Bit bit) const {
        std::vector<unsigned char> charge(vertices),bits(edges.size());charge[a]^=1;charge[b]^=1;
        for (int e:chords) if (bit()) {auto [x,y]=edges[e];bits[e]=1;charge[x]^=1;charge[y]^=1;}
        for (auto it=order.rbegin();it!=order.rend();++it) {
            int v=*it,e=parent_edge[v];if (e<0 || !charge[v]) continue;
            bits[e]=1;charge[edges[e].first^edges[e].second^v]^=1;
        }
        if (charge[a]) throw std::logic_error("invalid projected boundary");
        return bits;
    }
};
