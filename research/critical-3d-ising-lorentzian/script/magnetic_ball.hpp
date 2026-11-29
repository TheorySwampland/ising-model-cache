#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

inline Source ball(const Lattice& g, int r, Point sign) {
    Source out;
    double total = 0;
    for (int i = 0; i < static_cast<int>(g.point.size()); ++i) {
        Point p = g.point[i];
        double x = double(p.x)/r - .25*sign.x, y = double(p.y)/r - .25*sign.y;
        double z = double(p.z)/r - .25*sign.z;
        double q = (x*x + y*y + z*z)/(.21*.21);
        if (q >= 1) continue;
        double w = std::exp(1 - 1/(1-q));
        if (w > 0) { out.push_back({i,w}); total += w; }
    }
    if (out.empty()) throw std::invalid_argument("empty magnetic source");
    for (auto& s : out) s.w /= total;
    return out;
}

inline Source time_disk_pair(const Lattice& g,int r,int diagonal,int time,int select_x=0) {
    Source source;
    double total=0;
    for (int i=0;i<static_cast<int>(g.point.size());++i) {
        Point p=g.point[i];
        if (p.z!=time) continue;
        int sign=p.x>=0 ? 1 : -1;
        if (select_x && sign!=select_x) continue;
        double x=double(p.x)/r-.25*sign,y=double(p.y)/r-.25*sign*diagonal;
        double q=(x*x+y*y)/.01;
        if (q>=1) continue;
        double weight=std::exp(1-1/(1-q));
        if (weight>0) {source.push_back({i,weight}); total+=weight;}
    }
    if (source.empty()) throw std::invalid_argument("empty magnetic time disk");
    for (auto& s : source) s.w/=total;
    return source;
}
