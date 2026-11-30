// Read the four magnetic marks in the symmetric difference of the two original parity currents.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

double log_cosh(double x) {
    double s=std::abs(x);
    return s+std::log1p(std::exp(-2*s))-std::log(2.);
}

double two_step(const Lattice& g,DSU& d,int left,int right,double coupling) {
    int direct=0;
    std::vector<std::array<int,2>> count(g.point.size());
    std::vector<int> used;
    for (auto [v,w]:g.edge) {
        int x=d.root(v),y=d.root(w);
        if (x==y) continue;
        if (y==left || y==right) std::swap(x,y);
        if (x!=left && x!=right) continue;
        if (y==left || y==right) {++direct; continue;}
        if (count[y][0]==0 && count[y][1]==0) used.push_back(y);
        ++count[y][x==right];
    }
    double field=direct*coupling;
    for (int u:used) {
        auto [x,y]=count[u];
        if (x && y) field+=.5*(log_cosh((x+y)*coupling)-log_cosh((x-y)*coupling));
    }
    return std::tanh(field);
}

int main(int argc,char** argv) {
    if (argc!=7) {
        std::cerr<<"usage: parity_pair R half beta burn samples seed\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),theta=std::pow(std::tanh(beta),2);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    RNG coin(seeds.rng());
    DSU rho(g.point.size()),odd(g.point.size()),physical(g.point.size());
    for (int i=0;i<burn;++i) {red.sweep(); blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample pattern odd physical matched_relay\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red.sweep(); blue.sweep();}
        const auto& x=red.cross_record(); const auto& y=blue.cross_record();
        rho.clear(); odd.clear(); physical.clear();
        for (size_t e=0;e<g.edge.size();++e) {
            auto [v,w]=g.edge[e];
            if (x.odd[e]!=y.odd[e]) rho.join(v,w);
            if (x.odd[e] || y.odd[e]) {odd.join(v,w); physical.join(v,w);}
            else if (coin.unit()<theta) physical.join(v,w);
        }
        int ra=rho.root(x.a),rb=rho.root(x.b),rc=rho.root(y.a),rd=rho.root(y.b);
        int pattern;
        if (ra==rb && rc==rd) pattern=(ra==rc) ? 3 : 0;
        else if (ra==rc && rb==rd) pattern=1; // Both pairs within their respective time slices.
        else if (ra==rd && rb==rc) pattern=2; // The other pairing between time slices.
        else throw std::logic_error("four-source parity component has odd source count");
        bool pure=odd.root(x.a)==odd.root(y.a),connected=physical.root(x.a)==physical.root(y.a);
        if ((pattern!=0 && !pure) || (pure && !connected)) throw std::logic_error("missing forced contact");
        double relay=pattern==0 ? two_step(g,rho,ra,rc,std::atanh(theta)) : 0;
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<pattern<<' '
                 <<pure<<' '<<connected<<' '<<relay<<'\n';
    }
}
