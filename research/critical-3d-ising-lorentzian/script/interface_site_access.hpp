#pragma once
#include "interface_parity.hpp"
#include "magnetic_block_projection.hpp"

// Real interior vertices can wire several arms. Each unobserved block can relay one arm at no additional cost.
inline bool mixed_arms(const ContactProjection& q) {
    if (q.sites!=1) throw std::logic_error("single-site projection required");
    if (q.a==0 || q.b==0) return true;
    auto reaches_end=[&](int vertex,int edge) {
        DSU d(q.vertices);
        for (int i=0;i<static_cast<int>(q.edges.size());++i) if (i!=edge) {
            auto [u,v]=q.edges[i];if (u!=vertex && v!=vertex) d.join(u,v);
        }
        return d.root(0)==d.root(q.a) || d.root(0)==d.root(q.b);
    };
    for (int v=0;v<q.vertices;++v) if (!q.solid[v] && !reaches_end(v,-1)) return false;
    for (int e=0;e<static_cast<int>(q.edges.size());++e) if (!reaches_end(-1,e)) return false;
    return true;
}

inline double site_price(const ContactProjection& q) {
    if (q.a==0 || q.b==0) return 1;
    if (!mixed_arms(q)) return 0;
    if (q.chords.size()>=30) throw std::logic_error("single-site price exceeds the cubic rank bound");
    int total=1<<q.chords.size(),paid=0;
    for (int mask=0;mask<total;++mask) {
        int j=0;auto odd=q.draw([&](){return (mask>>j++)&1;});
        auto code=magnetic_labels::possible_labels(q,odd);
        paid+=code.active[0] && code.modes.empty();
    }
    if (!paid) throw std::logic_error("two mixed arms did not pay a site visit");
    return double(paid)/total;
}

inline std::vector<unsigned char> odd_trail_sites(int n,const ContactProjection::EdgeList& edges,int a,int b) {
    auto augmented=edges;augmented.emplace_back(a,b);DSU d(n);
    for (const auto& block:vertex_blocks(n,augmented,a)) if (block.edge.size()>1)
        for (auto [u,v]:block.edge) d.join(u,v);
    std::vector<unsigned char> possible(n);
    for (int v=0;v<n;++v) possible[v]=d.root(v)==d.root(a);
    return possible;
}
