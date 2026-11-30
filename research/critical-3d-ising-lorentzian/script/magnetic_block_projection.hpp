#pragma once
#include "contact_projection.hpp"
#include "four_port_block.hpp"

// Block incidence stars retain attached real vertices. Their incident parities are fixed by the port observations.
inline ContactProjection block_projection(const ContactProjection::EdgeList& edges,const std::vector<int>& index,
                                          int shared,int a,int b,int collar) {
    int n=static_cast<int>(index.size()),anchors=shared;
    std::vector<int> vertex=index;
    for (int v:{a,b}) if (vertex[v]<0) vertex[v]=anchors++;
    int original_vertices=anchors;
    for (int v=0;v<n;++v) if (vertex[v]<0) vertex[v]=original_vertices++;
    std::vector<std::vector<int>> adj(n);std::vector<unsigned char> observed(n);std::vector<int> queue;
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        auto [u,v]=edges[i];adj[u].push_back(i);adj[v].push_back(i);
    }
    for (int v=0;v<n;++v) if (vertex[v]<anchors) {observed[v]=1;queue.push_back(v);}
    size_t head=0;
    for (int j=0;j<collar && head<queue.size();++j) {
        size_t stop=queue.size();
        while (head<stop) {
            int v=queue[head++];
            for (int e:adj[v]) {auto [x,y]=edges[e];int u=x^y^v;if (!observed[u]) {observed[u]=1;queue.push_back(u);}}
        }
    }
    ContactProjection::EdgeList raw;std::vector<std::vector<int>> forms;
    std::vector<unsigned char> solid(original_vertices,1);DSU parts(n);
    for (int e=0;e<static_cast<int>(edges.size());++e) {
        auto [u,v]=edges[e];
        if (observed[u] || observed[v]) {raw.emplace_back(vertex[u],vertex[v]);forms.push_back({e});}
        else parts.join(u,v);
    }
    std::vector<std::vector<int>> pieces(n);
    for (int e=0;e<static_cast<int>(edges.size());++e) {
        auto [u,v]=edges[e];if (!observed[u] && !observed[v]) pieces[parts.root(u)].push_back(e);
    }
    std::vector<int> local(n,-1),slot(n,-1);
    auto make_star=[&](const std::vector<int>& ids) {
        // A one-edge block is already an exact connection.
        if (ids.size()==1) {
            auto [u,v]=edges[ids[0]];raw.emplace_back(vertex[u],vertex[v]);forms.push_back(ids);return;
        }
        int hub=static_cast<int>(solid.size());solid.push_back(0);std::vector<int> touched;
        for (int e:ids) {
            auto [u,v]=edges[e];
            for (int x:{u,v}) {
                if (slot[x]<0) {
                    slot[x]=static_cast<int>(forms.size());raw.emplace_back(vertex[x],hub);
                    forms.emplace_back();touched.push_back(x);
                }
                forms[slot[x]].push_back(e);
            }
        }
        for (int v:touched) slot[v]=-1;
    };
    for (const auto& region:pieces) if (!region.empty()) {
        if (collar<0 || region.size()==1) {make_star(region);continue;}
        ContactProjection::EdgeList compact;std::vector<int> members;
        for (int e:region) {
            auto [u,v]=edges[e];
            for (int x:{u,v}) if (local[x]<0) {local[x]=static_cast<int>(members.size());members.push_back(x);}
            compact.emplace_back(local[u],local[v]);
        }
        for (const auto& block:vertex_blocks(static_cast<int>(members.size()),compact,0)) {
            std::vector<int> ids;ids.reserve(block.edge_index.size());
            for (int i:block.edge_index) ids.push_back(region[i]);
            make_star(ids);
        }
        for (int v:members) local[v]=-1;
    }
    return ContactProjection(raw,forms,solid,shared,anchors,vertex[a],vertex[b]);
}
