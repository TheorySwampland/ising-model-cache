#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

struct SpinReplica {
    DSU cluster;
    std::vector<unsigned char> spin, color;
    std::vector<double> source;
    explicit SpinReplica(int size) : cluster(size),spin(size),color(size),source(size) {}

    void recolor(const std::vector<unsigned char>& coins) {
        // Descending order gives each cluster the coin of its smallest site.
        for (int i=static_cast<int>(spin.size())-1;i>=0;--i)
            color[cluster.root(i)]=coins[i];
        for (size_t i=0;i<spin.size();++i) spin[i]=color[cluster.root(static_cast<int>(i))];
    }
    double leg(const Source& a,const Source& b) {
        for (auto s : a) source[cluster.root(s.u)]+=s.w;
        double value=0;
        for (auto s : b) value+=s.w*source[cluster.root(s.u)];
        for (auto s : a) source[cluster.root(s.u)]=0;
        return value;
    }
};
