#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

class Contacts {
    const Lattice& g;
    std::vector<unsigned char> visited;
    std::vector<int> queue;
    template<class Open>
    void explore(int source, unsigned char bit, Open open) {
        queue.clear();
        queue.push_back(source);
        visited[source] |= bit;
        for (size_t i = 0; i < queue.size(); ++i) {
            int u = queue[i];
            for (int e : g.adj[u]) {
                if (e < 0) continue;
                int v = g.edge[e].a ^ g.edge[e].b ^ u;
                if ((visited[v] & bit) || !open(e)) continue;
                visited[v] |= bit;
                queue.push_back(v);
            }
        }
    }
public:
    std::vector<int> red_sites, blue_sites;
    explicit Contacts(const Lattice& grid) : g(grid), visited(grid.point.size()) {}
    int native_count(const Current& red,const Current& blue,bool keep_sites) {
        std::fill(visited.begin(),visited.end(),0);
        explore(red.a,1,[&](int e){return red.odd[e];});
        if (keep_sites) red_sites = queue;
        explore(blue.a,2,[&](int e){return blue.odd[e];});
        if (keep_sites) blue_sites = queue;
        if (!(visited[red.b]&1) || !(visited[blue.b]&2)) throw std::logic_error("broken source path");
        int common = 0;
        for (int v : queue) if (visited[v]&1) ++common;
        return common;
    }
    std::pair<int,bool> count(const Current& red, const Current& blue, double even_open, RNG& rng,
                              bool keep_sites) {
        int common=native_count(red,blue,keep_sites);
        if (common) return {common,true};
        // Every edge joining a reached vertex to a new vertex is tried at most once.
        explore(red.a,4,[&](int e){return red.odd[e] || blue.odd[e] || rng.unit() < even_open;});
        return {0,(visited[blue.a]&4) != 0};
    }
};
