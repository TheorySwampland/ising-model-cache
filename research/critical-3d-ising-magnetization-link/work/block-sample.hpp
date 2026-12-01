#pragma once

#include <array>
#include <cmath>
#include <cstdint>
#include <random>
#include <string>
#include <utility>
#include <vector>

using Point = std::array<int, 3>;
using Rng = std::mt19937_64;
using Field = std::vector<double>;

inline int wrap(int x, int n) { return (x % n + n) % n; }
inline int index(Point p, int n) {
    return wrap(p[0], n) + n * (wrap(p[1], n) + n * wrap(p[2], n));
}

struct Lattice {
    int side, coarse, spacing;
    std::vector<std::array<int,6>> neighbors;
    std::array<std::vector<int>,3> weights;
    double weightSum = 1;

    Lattice(int m, int s) : side(m*s), coarse(m), spacing(s), neighbors(side*side*side) {
        for (int z=0; z<side; ++z) for (int y=0; y<side; ++y) for (int x=0; x<side; ++x) {
            Point p{x,y,z}; auto& row = neighbors[index(p,side)];
            for (int axis=0; axis<3; ++axis) for (int sign : {-1,1}) {
                Point q=p; q[axis]+=sign;
                row[2*axis+(sign==1)] = index(q,side);
            }
        }
        const double skew[3]={0.17,0.31,-0.43};
        for (int a=0; a<3; ++a) {
            int sum=0;
            for (int k=-s; k<s; ++k) {
                double u=(k+0.5)/s;
                int w=int(std::lround(1000*s*std::exp(1-1/(1-u*u))*(1+skew[a]*u)));
                weights[a].push_back(w); sum+=w;
            }
            weightSum*=sum;
        }
    }

    Field smooth(const Field& raw) const {
        // Separately convolve and decimate each coordinate of the periodic field.
        Field src=raw;
        Point shape{side,side,side};
        for (int a=0; a<3; ++a) {
            Point next=shape; next[a]=coarse;
            Field dst(next[0]*next[1]*next[2]);
            for (int z=0; z<next[2]; ++z) for (int y=0; y<next[1]; ++y) for (int x=0; x<next[0]; ++x) {
                Point q{x,y,z};
                int base=q[a]*spacing; double value=0;
                for (int k=-spacing; k<spacing; ++k) {
                    q[a]=wrap(base+k,side);
                    value+=weights[a][k+spacing]*src[q[0]+shape[0]*(q[1]+shape[1]*q[2])];
                }
                dst[x+next[0]*(y+next[1]*z)]=value;
            }
            src=std::move(dst);
            shape=next;
        }
        for (auto& value:src) value/=weightSum;
        return src;
    }
};

struct Chain {
    const Lattice& grid;
    Rng rng;
    Field spins;
    std::vector<int> queue;
    double open;
    Chain(const Lattice& g, uint64_t seed, bool cold, double beta)
        : grid(g),rng(seed),spins(g.neighbors.size(),1),queue(spins.size()),open(-std::expm1(-2*beta)) {
        if(!cold) for(auto& v:spins) v=(rng()&1)?1:-1;
    }
    void update(int count) {
        std::uniform_int_distribution<int> point(0,int(spins.size())-1);
        std::uniform_real_distribution<double> coin;
        for (int step=0; step<count; ++step) {
            int start=point(rng),sign=int(spins[start]),tail=1;
            queue[0]=start; spins[start]=-sign;
            for(int i=0;i<tail;++i) for(int v:grid.neighbors[queue[i]]) {
                if(spins[v]==sign && coin(rng)<open) {
                    spins[v]=-sign; queue[tail++]=v;
                }
            }
        }
    }
    Field read(const std::string& model,int skips) {
        if(model=="ising") { update(skips); return grid.smooth(spins); }
        if(model=="iid") {
            for(auto& x:spins)x=(rng()&1)?1:-1;
        } else {
            // A correlated Gaussian geometry control. The common mode is centered.
            std::normal_distribution<double> normal;
            const double bulk=normal(rng);
            double norm=1;
            for(const auto& weights:grid.weights){
                double sum=0,ss=0;
                for(int w:weights){sum+=w;ss+=double(w)*w;}
                norm*=std::sqrt(ss)/sum;
            }
            for(auto& x:spins)x=normal(rng)+0.6*norm*bulk;
        }
        return grid.smooth(spins);
    }
};
