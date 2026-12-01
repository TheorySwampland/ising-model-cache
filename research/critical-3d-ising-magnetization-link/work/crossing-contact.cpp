#include "crossing.hpp"
#include <iomanip>
#include <iostream>
#include <unordered_map>

namespace {
using crossing::Partition;
struct Cell { int i,j; double mass; };
enum Metric { Product,Distinct,Left,Right,Both,S,MarkedA,MarkedB,Count };
using Stats=std::array<double,Count>;
constexpr std::array<const char*,Count> names{"product","distinct","left","right","both","sxy","marked_a","marked_b"};

class Contact {
public:
    explicit Contact(const Lattice& g) : grid(g),taps(g),first(g.neighbors.size()),second(g.neighbors.size()) {}
    Stats read(std::vector<int>& f,std::vector<int>& h,int axis,int u,int v) {
        first.masses.clear(); second.masses.clear();
        left.clear(); right.clear(); leftJoint.clear();
        taps.visit(axis,u,v,3*grid.spacing,[&](int x,int y,Weight raw) {
            double w=raw/grid.weightSum;
            auto add=[&](int vertex,bool isLeft) {
                int i=first.record(Chain::clusterRoot(f,vertex),w,isLeft);
                int j=second.record(Chain::clusterRoot(h,vertex),w,isLeft);
                (isLeft ? left : right).push_back({i,j,w});
            };
            add(x,true); add(y,false);
        });
        auto a=first.finish(), b=second.finish();
        Stats out{};
        out[Product]=a.s*b.s; out[Distinct]=(a.distinct+b.distinct)/2;
        out[S]=(a.s+b.s)/2; out[MarkedA]=(a.markedA+b.markedA)/2; out[MarkedB]=(a.markedB+b.markedB)/2;
        for (const auto& x : left) {
            auto& c=first.masses[x.i]; auto& d=second.masses[x.j];
            out[Left]+=x.mass*(c.cross()*d.b+d.cross()*c.b)/2;
            if (c.b>0 && d.b>0) leftJoint[key(x)]+=x.mass;
        }
        for (const auto& y : right) {
            auto& c=first.masses[y.i]; auto& d=second.masses[y.j];
            out[Right]+=y.mass*(c.cross()*d.a+d.cross()*c.a)/2;
            if (c.a==0 || d.a==0) continue;
            auto it=leftJoint.find(key(y));
            if (it!=leftJoint.end()) out[Both]+=y.mass*it->second*(c.cross()+d.cross())/2;
        }
        double hit=out[Left]+out[Right]-out[Both];
        if (out[Both]>std::min(out[Left],out[Right])+1e-12 || hit>out[Product]+1e-12)
            throw std::logic_error("inconsistent endpoint weights");
        return out;
    }
private:
    static uint64_t key(const Cell& c) { return (uint64_t(c.i)<<32)|uint32_t(c.j); }
    const Lattice& grid;
    ReflectedTaps taps;
    Partition first,second;
    std::vector<Cell> left,right;
    std::unordered_map<uint64_t,double> leftJoint;
};

void check() {
    Lattice g(14,4,false); Contact measure(g);
    std::vector<int> singletons(g.neighbors.size(),-1),one(g.neighbors.size(),0);
    one[0]=-int(one.size());
    auto same=measure.read(one,one,0,0,0);
    auto mixed=measure.read(one,singletons,1,0,2);
    if (std::abs(same[Product]-1)>1e-12 || std::abs(same[Both]-1)>1e-12 ||
        std::abs(same[MarkedA]-1)>1e-12 || mixed[Product]!=0 || mixed[Left]!=0 || mixed[Right]!=0)
        throw std::logic_error("contact fixtures");
    // Partition by the parity of y. With the same partition in the independent slot,
    // touching one endpoint of an already connected pair is equivalent to touching both.
    std::vector<int> planes(one.size());
    int odd=g.side;
    for (int i=0;i<int(planes.size());++i) planes[i]=((i/g.side)%2) ? odd : 0;
    planes[0]=planes[odd]=-int(one.size()/2);
    auto halves=measure.read(planes,planes,0,0,0);
    if (halves[Both]<=0 || halves[Both]>=halves[Product] ||
        std::abs(halves[Left]-halves[Both])+std::abs(halves[Right]-halves[Both])>1e-12)
        throw std::logic_error("endpoint inclusion-exclusion");
    std::cout<<"independent-cluster contact checks passed\n";
}
}

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--check") { check(); return 0; }
    if (argc!=6) throw std::invalid_argument("crossing-contact BOX_RATIO SPACING SEED1 SEED2 COLD1");
    int m=std::stoi(argv[1]),s=std::stoi(argv[2]),cold=std::stoi(argv[5]);
    if ((m!=14 && m!=20) || (s!=4 && s!=8) || (cold!=0 && cold!=1)) throw std::invalid_argument("setting");
    Lattice g(m,s,false);
    crossing::GraphSampler a(g,Rng(std::stoull(argv[3])),cold),b(g,Rng(std::stoull(argv[4])),!cold);
    a.warm(); b.warm();
    std::vector<int> f,h;
    Contact measure(g);
    std::cout<<"quarter,u,v,n";
    for (auto key:names) std::cout<<','<<key;
    std::cout<<'\n'<<std::setprecision(17);
    for (int q=0;q<4;++q) {
        std::array<std::array<Stats,3>,3> sums{};
        for (int r=0;r<64;++r) {
            a.draw(f); b.draw(h);
            for (int ui=0;ui<3;++ui) for (int vi=0;vi<3;++vi) for (int axis=0;axis<3;++axis) {
                auto reading=measure.read(f,h,axis,2*ui-2,2*vi-2);
                for (size_t k=0;k<Count;++k) sums[ui][vi][k]+=reading[k];
            }
        }
        for (int ui=0;ui<3;++ui) for (int vi=0;vi<3;++vi) {
            std::cout<<q<<','<<2*ui-2<<','<<2*vi-2<<",192";
            for (double value:sums[ui][vi]) std::cout<<','<<value;
            std::cout<<'\n';
        }
    }
}
