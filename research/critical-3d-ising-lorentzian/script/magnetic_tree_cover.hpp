#pragma once
#include "magnetic_separator.hpp"
#include "marked_vacuum_color.hpp"
#include <numeric>

class TreeCover {
    const MarkedColor& color;
    std::vector<unsigned char> retained;
    std::vector<int> order;
    std::vector<std::vector<int>> adjacent;
    void uniform_tree(RNG& random) {
        int n=color.support.size();
        std::vector<unsigned char> in_tree(n),tree_edge(color.edges.size());
        std::vector<int> last(n);in_tree[0]=1;
        for (int start=1;start<n;++start) {
            int v=start;
            while (!in_tree[v]) {
                std::uniform_int_distribution<int> step(0,static_cast<int>(adjacent[v].size())-1);
                int e=adjacent[v][step(random.rng)];last[v]=e;
                v^=color.edges[e].first^color.edges[e].second;
            }
            v=start;
            while (!in_tree[v]) {
                in_tree[v]=1;int e=last[v];tree_edge[e]=1;
                v^=color.edges[e].first^color.edges[e].second;
            }
        }
        for (int e:order) retained[e]&=tree_edge[e];
    }
public:
    TreeCover(const MarkedColor& current,bool uniform):color(current),retained(current.edges.size(),1),
        order(current.edges.size()) {
        std::iota(order.begin(),order.end(),0);
        if (uniform) {
            adjacent.resize(color.support.size());
            for (int e:order) {
                auto [u,v]=color.edges[e];adjacent[u].push_back(e);adjacent[v].push_back(e);
            }
        }
    }
    void thin(RNG& random) {
        if (!adjacent.empty()) {uniform_tree(random);return;}
        std::shuffle(order.begin(),order.end(),random.rng);
        DSU forest(color.support.size());
        for (int e:order) {
            auto [u,v]=color.edges[e];
            if (!forest.join(u,v)) retained[e]=0;
        }
    }
    std::vector<std::pair<int,int>> topology(bool final) const {
        std::vector<std::pair<int,int>> cover;
        for (int e=0;e<static_cast<int>(color.edges.size());++e)
            if (color.odd[e] || (!final && retained[e])) cover.push_back(color.edges[e]);
        return cover;
    }
    std::vector<int> mandatory(bool final) const {
        auto cover=topology(final);
        MagneticSeparatorGraph graph(color.support.size(),cover,color.marks[0],color.marks[1]);
        return graph.required_sites();
    }
};
