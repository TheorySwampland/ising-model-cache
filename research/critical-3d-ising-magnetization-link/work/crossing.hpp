#pragma once
#include "block-sample.hpp"

namespace crossing {
class GraphSampler {
public:
    GraphSampler(const Lattice& grid,Rng seeds,bool cold)
        : chain(grid,seeds(),cold,.221654626),bonds(seeds()),size(grid.side) {}
    void warm() {
        chain.multicluster(size<=80 ? 96 : (size<=112 ? 128 : 160));
        chain.update(size<=80 ? 12000 : (size<=112 ? 16000 : 24000));
    }
    void draw(std::vector<int>& forest,std::vector<uint8_t>* edges=nullptr) {
        chain.update(size<=80 ? 16 : (size<=112 ? 24 : 32));
        chain.sampleBonds(forest,bonds,edges);
    }
    const Field& spins() const { return chain.spins; }
private:
    Chain chain;
    Rng bonds;
    int size;
};

struct Mass {
    int root;
    double a=0, b=0;
    double cross() const { return a*b; }
};
struct Summary { double s=0, distinct=0, markedA=0, markedB=0, varA=0, varB=0; };
class Partition {
public:
    explicit Partition(size_t vertices) : slot(vertices,-1) {}
    int record(int root, double w, bool left) {
        if (slot[root]<0) {
            slot[root]=int(masses.size());
            masses.push_back({root});
        }
        auto& m=masses[slot[root]];
        (left ? m.a : m.b)+=w;
        return slot[root];
    }
    Summary finish() {
        Summary result;
        for (const auto& m : masses) {
            double c=m.cross();
            result.distinct+=2*result.s*c;
            result.s+=c;
            result.varA+=m.a*m.a; result.varB+=m.b*m.b;
            result.markedA+=c*m.a; result.markedB+=c*m.b;
            slot[m.root]=-1;
        }
        return result;
    }
    std::vector<Mass> masses;
private:
    std::vector<int> slot;
};
}

using Weight = int64_t;
struct Tap { int left, right; Weight weight; };

class ReflectedTaps {
public:
    explicit ReflectedTaps(const Lattice& grid) : grid(grid) {
        const int s = grid.spacing;
        for (int n=0; n<3; ++n) for (int k=-s; k<s; ++k)
            for (int v=-s; v<s; ++v) for (int w=-s; w<s; ++w) {
                Weight weight = Weight(grid.weights[0][k+s])*grid.weights[1][v+s]*grid.weights[2][w+s];
                if (!weight) continue;
                Point q{};
                q[n]=k; q[(n+1)%3]=v; q[(n+2)%3]=w;
                int left=offset(q);
                q[n]=-1-k;
                taps[n].push_back({left,offset(q),weight});
            }
    }

    template<class F> void visit(int n, int u, int v, int dist, F apply) const {
        Point p{grid.side/2,grid.side/2,grid.side/2};
        p[(n+1)%3]+=grid.spacing*u; p[(n+2)%3]+=grid.spacing*v;
        p[n]-=dist/2;
        int left=offset(p);
        p[n]+=dist;
        int right=offset(p);
        for (const auto& t : taps[n]) apply(left+t.left,right+t.right,t.weight);
    }

private:
    const Lattice& grid;
    std::array<std::vector<Tap>,3> taps;
    int offset(const Point& p) const { return p[0]+grid.side*(p[1]+grid.side*p[2]); }
};
