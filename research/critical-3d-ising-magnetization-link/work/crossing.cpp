#include "crossing.hpp"

#include <iomanip>
#include <iostream>
#include <numeric>

namespace {
constexpr std::array<int,4> halfDistances{1,4,6,8};
enum Metric { A,B,S,AB,Ssq,Diff,Quad,Max,Old,Any,Multi,SMulti,SharedCount,SpinXY,SpinX2Y2,Count };
using Stats=std::array<double,Count>;
constexpr std::array<const char*,Count> names{"a","b","sxy","ab","s_sq","distinct","quad","max_sq","old_sq",
                                            "any","multi","s_multi","shared_count","spin_xy","spin_x2y2"};
struct Mass {int root; Weight a=0,b=0;};

Stats readMasses(const std::vector<Mass>& clusters,double normalization,Weight x,Weight y) {
    Stats out{};
    double inv=1/normalization;
    for (const auto& cluster:clusters) {
        double a=cluster.a*inv,b=cluster.b*inv,c=a*b;
        out[A]+=a*a; out[B]+=b*b;
        out[Diff]+=2*out[S]*c;
        out[S]+=c; out[Quad]+=c*c;
        out[Max]=std::max(out[Max],c*c);
        out[SharedCount]+=(cluster.a>0 && cluster.b>0);
    }
    double best=-1;
    for (const auto& cluster:clusters) {
        double a=cluster.a*inv,b=cluster.b*inv,score=a*a/out[A]+b*b/out[B];
        if (score>best) {best=score;out[Old]=(a*b)*(a*b);}
    }
    out[AB]=out[A]*out[B]; out[Ssq]=out[S]*out[S];
    out[Any]=out[SharedCount]>0; out[Multi]=out[SharedCount]>1;
    out[SMulti]=out[Multi]*out[S];
    out[SpinXY]=(x*inv)*(y*inv); out[SpinX2Y2]=out[SpinXY]*out[SpinXY];
    if(std::abs(out[Quad]+out[Diff]-out[Ssq])>1e-13 || out[Quad]-out[Max]>out[Diff]/2+1e-13)
        throw std::logic_error("cross-cluster decomposition");
    return out;
}

class ReflectedPair {
public:
    explicit ReflectedPair(const Lattice& grid):grid(grid),taps(grid),slot(grid.neighbors.size(),-1) {}

    Stats read(std::vector<int>& forest,const Field& spins,int n,int u,int v,int dist) {
        Weight x=0,y=0;
        masses.clear();
        taps.visit(n,u,v,dist,[&](int i,int j,Weight w) {
            add(forest,i,w,true); add(forest,j,w,false);
            x+=int(spins[i])*w; y+=int(spins[j])*w;
        });
        for(const auto& m:masses) slot[m.root]=-1;
        return readMasses(masses,grid.weightSum,x,y);
    }
private:
    const Lattice& grid;
    ReflectedTaps taps;
    std::vector<int> slot;
    std::vector<Mass> masses;
    void add(std::vector<int>& forest,int v,Weight w,bool left) {
        int root=Chain::clusterRoot(forest,v);
        if(slot[root]<0) {slot[root]=int(masses.size());masses.push_back({root});}
        auto& m=masses[slot[root]];
        (left?m.a:m.b)+=w;
    }
};

void check() {
    auto separate=readMasses({{0,2,0},{1,0,2}},2,2,-2);
    auto single=readMasses({{0,1,2},{1,1,0}},2,2,2);
    auto balanced=readMasses({{0,1,2},{1,2,1}},3,3,3);
    if(separate[Any]!=0 || single[Diff]!=0 || single[Quad]!=single[Max] ||
       std::abs(balanced[Quad]-balanced[Max]-balanced[Diff]/2)>1e-14)
        throw std::logic_error("crossing multiplicity fixtures");
    Lattice g(14,4,false); ReflectedPair pair(g); Field spins(g.neighbors.size(),1);
    std::vector<int> forest(spins.size(),-1);
    for(int n=0;n<3;++n) {
        auto a=pair.read(forest,spins,n,2,-2,12);
        auto b=pair.read(forest,spins,n,2,-2,2);
        if(a[Any]!=0 || b[Multi]!=1 || std::abs(a[SpinXY]-1)>1e-13 ||
           std::abs(a[A]-a[B])>1e-13) throw std::logic_error("separated singleton sites");
    }
    std::fill(forest.begin(),forest.end(),0); forest[0]=-int(forest.size());
    for(int n=0;n<3;++n) {
        auto c=pair.read(forest,spins,n,-2,2,16);
        if(c[Diff]!=0 || std::abs(c[Max]-1)>1e-13) throw std::logic_error("single through-cluster");
    }
    std::cout<<"crossing mass and reflected support checks passed\n";
}
} // namespace

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--check") { check(); return 0; }
    if (argc!=5) throw std::invalid_argument("crossing BOX_RATIO SPACING SEED COLD");
    int m=std::stoi(argv[1]),s=std::stoi(argv[2]),cold=std::stoi(argv[4]);
    if ((m!=14 && m!=20) || (s!=4 && s!=8) || (cold!=0 && cold!=1)) throw std::invalid_argument("setting");
    Lattice g(m,s,false);
    crossing::GraphSampler sampler(g,Rng(std::stoull(argv[3])),cold);
    sampler.warm();
    std::vector<int> forest;
    ReflectedPair pair(g);
    std::cout<<"quarter,twice_distance,u,v,n,global2_sum";
    for(auto k:names) std::cout<<','<<k;
    std::cout<<'\n'<<std::setprecision(17);
    for(int q=0;q<4;++q) {
        std::array<std::array<std::array<Stats,3>,3>,4> sums{};
        double global=0;
        for(int record=0;record<64;++record) {
            sampler.draw(forest);
            const auto& spins=sampler.spins();
            double mag=std::accumulate(spins.begin(),spins.end(),0.)/spins.size();
            global+=mag*mag;
            for(size_t d=0;d<halfDistances.size();++d) for(int ui=0;ui<3;++ui) for(int vi=0;vi<3;++vi)
                for(int n=0;n<3;++n) {
                    auto val=pair.read(forest,spins,n,2*ui-2,2*vi-2,halfDistances[d]*s/2);
                    for(size_t h=0;h<Count;++h) sums[d][ui][vi][h]+=val[h];
                }
        }
        for(size_t d=0;d<halfDistances.size();++d) for(int ui=0;ui<3;++ui) for(int vi=0;vi<3;++vi) {
            std::cout<<q<<','<<halfDistances[d]<<','<<2*ui-2<<','<<2*vi-2<<",192,"<<global;
            for(double x:sums[d][ui][vi]) std::cout<<','<<x;
            std::cout<<'\n';
        }
    }
}
