#include "block-sample.hpp"

#include <iomanip>
#include <iostream>
#include <numeric>
#include <stdexcept>

struct PairMoments {
    double xx=0, yy=0, xy=0;
    int raw=0, mix=0, rawZero=0, mixZero=0;

    void add(double x,double y,double u,double v) {
        xx+=x*x+u*u; yy+=y*y+v*v; xy+=x*y+u*v;
        const double a[]={x,u,x+u,x-u}, b[]={y,v,y+v,y-v};
        for (int i=0;i<4;++i) {
            (i<2 ? raw : mix)+=(a[i]>0 && b[i]<0) || (a[i]<0 && b[i]>0);
            (i<2 ? rawZero : mixZero)+=a[i]==0 || b[i]==0;
        }
    }
};

int main(int argc,char** argv) {
    if (argc!=4) throw std::invalid_argument("central-probe torus|free SEED COLD");
    std::string boundary=argv[1];
    if(boundary!="free" && boundary!="torus") throw std::invalid_argument("unknown boundary");
    const int m=14,s=6,side=m*s,records=512,skip=16,cold=std::stoi(argv[3]);
    Rng rng(std::stoull(argv[2]));
    Lattice grid(m,s,boundary=="torus");
    Chain first(grid,rng(),cold,0.221654626),second(grid,rng(),cold,0.221654626);
    for(auto* c:{&first,&second}) { c->multicluster(96); c->update(12000); }
    struct Location { Point offset; int x,y; };
    std::vector<Location> centers;
    for (int z=-2;z<=2;++z) for (int y=-2;y<=2;++y) for (int x=-2;x<=2;++x) {
        Point p{m+2*x,m+2*y,m+2*z},q=p;
        ++q[0];
        for(int axis=0;axis<3;++axis)
            if (p[axis]*(s/2)-s<0 || q[axis]*(s/2)+s-1>=side) throw std::logic_error("kernel touches a torus seam");
        centers.push_back({{x,y,z},index(p,2*m),index(q,2*m)});
    }
    std::cout<<"quarter,x,y,z,n,xx,yy,xy,raw,mix,raw_zero,mix_zero,global2_sum\n"<<std::setprecision(17);
    for (int quarter=0;quarter<4;++quarter) {
        std::vector<PairMoments> moments(centers.size());
        double global2=0;
        for (int j=0;j<records/4;++j) {
            auto a=first.read("ising",skip,s/2), b=second.read("ising",skip,s/2);
            for (auto* chain:{&first,&second}) {
                double m0=std::accumulate(chain->spins.begin(),chain->spins.end(),0.0)/chain->spins.size();
                global2+=m0*m0/2;
            }
            for (size_t i=0;i<centers.size();++i) {
                auto [offset,x,y]=centers[i];
                moments[i].add(a[x],a[y],b[x],b[y]);
            }
        }
        for(size_t i=0;i<centers.size();++i) {
            const auto& a=moments[i];
            const auto& p=centers[i].offset;
            std::cout<<quarter<<','<<p[0]<<','<<p[1]<<','<<p[2]<<','<<records/2<<','<<a.xx<<','<<a.yy<<','<<a.xy
                     <<','<<a.raw<<','<<a.mix<<','<<a.rawZero<<','<<a.mixZero<<','<<global2<<'\n';
        }
    }
    return 0;
}
