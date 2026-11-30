#pragma once
#include <algorithm>
#include <array>
#include <map>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

// The connected multigraph includes vertex zero with its four edges to the marks.
// Label zero is its three-edge-connected class. Other labels are maximal two-cut shores.
inline std::vector<int> four_arm_cut(int n,const std::vector<std::pair<int,int>>& edges) {
    std::vector<std::vector<std::pair<int,int>>> adj(n);
    for (int e=0;e<static_cast<int>(edges.size());++e) {
        auto [v,w]=edges[e];
        if (v!=w) {adj[v].push_back({w,e}); adj[w].push_back({v,e});}
    }
    for (const auto& list:adj) if (list.size()%2) throw std::logic_error("odd degree in extended graph");
    std::vector<int> pre(n,-1),end(n),parent(n,-1),enter(n,-1),next(n),order={0},stack={0};
    std::vector<std::pair<int,int>> back;
    pre[0]=0;
    while (!stack.empty()) {
        int v=stack.back();
        if (next[v]==static_cast<int>(adj[v].size())) {
            end[v]=static_cast<int>(order.size());
            stack.pop_back(); continue;
        }
        auto [w,e]=adj[v][next[v]++];
        if (e==enter[v]) continue;
        if (pre[w]<0) {
            pre[w]=static_cast<int>(order.size()); order.push_back(w);
            parent[w]=v; enter[w]=e; stack.push_back(w);
        } else if (pre[w]<pre[v]) back.push_back({v,w});
    }
    if (static_cast<int>(order.size())!=n) throw std::logic_error("disconnected four-arm query");
    std::vector<int> count(n);
    for (auto [v,w]:back) {++count[v]; --count[w];}
    for (int i=n-1;i>0;--i) count[parent[order[i]]]+=count[order[i]];

    // Extremal descendant endpoints of the back edges crossing each tree edge.
    // Once assigned in this order a tree edge can be skipped for the rest of the pass.
    std::sort(back.begin(),back.end(),[&](auto e,auto f) {return pre[e.first]<pre[f.first];});
    auto extrema=[&]() {
        std::vector<int> jump(n),result(n,-1);
        std::iota(jump.begin(),jump.end(),0);
        auto find=[&](int v) {
            while (jump[v]!=v) {jump[v]=jump[jump[v]]; v=jump[v];}
            return v;
        };
        for (auto [desc,anc]:back) {
            int v=find(desc);
            while (pre[v]>pre[anc]) {
                result[v]=pre[desc];
                jump[v]=find(parent[v]);
                v=jump[v];
            }
        }
        return result;
    };
    auto low=extrema();
    std::reverse(back.begin(),back.end());
    auto high=extrema();
    std::map<std::array<int,3>,std::pair<int,int>> classes;
    std::vector<int> erased(n+1);
    auto erase=[&](int a,int b) {++erased[a]; --erased[b];};
    for (int v:order) if (v!=0) {
        if (count[v]<=0 || low[v]<0 || high[v]<low[v]) throw std::logic_error("invalid Eulerian tree cut");
        if (count[v]==1) {
            erase(pre[v],end[v]);
        } else {
            auto [it,fresh]=classes.emplace(std::array<int,3>{count[v],low[v],high[v]},std::pair<int,int>{v,v});
            if (!fresh) it->second.second=v;
        }
    }
    for (const auto& group:classes) {
        auto [top,bottom]=group.second;
        if (top==bottom) continue;
        if (end[bottom]>end[top]) throw std::logic_error("cut-pair subtrees not nested");
        erase(pre[top],pre[bottom]); erase(end[bottom],end[top]);
    }
    std::vector<int> label(n,0);
    int cover=0,groups=0;
    for (int v:order) {
        cover+=erased[pre[v]];
        if (cover) label[v]=-1;
    }
    for (int v:order) if (label[v]<0) {
        ++groups;
        int boundary=0;
        stack={v}; label[v]=groups;
        while (!stack.empty()) {
            int u=stack.back(); stack.pop_back();
            for (auto arc:adj[u]) {
                int w=arc.first;
                if (label[w]<0) {label[w]=groups; stack.push_back(w);}
                else if (label[w]==0) ++boundary;
            }
        }
        if (boundary!=2) throw std::logic_error("maximal shore does not have two exits");
    }
    return label;
}
