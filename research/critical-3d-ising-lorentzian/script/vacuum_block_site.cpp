#include "interface_site_access.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_separator.hpp"
#include "marked_vacuum_color.hpp"

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: vacuum_block_site R half beta burn samples seed\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]);RNG seeds(seed);Lattice g(h,0,0);int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    DoubledMagneticChain rc(g,beta,seeds.rng(),a,b),bc(g,beta,seeds.rng(),c,d);
    MarkedColor red(g),blue(g);RNG fill(seeds.rng());
    auto inner=[&](Point p){return 4*std::abs(p.z)<=r && 2*std::max(std::abs(p.x),std::abs(p.y))<=r;};
    for (int j=0;j<burn;++j) {rc.sweep();bc.sweep();}
    std::cout<<"R half beta burn seed sample common trails eligible narrow best narrow_best actual visit expected rank_sum\n";
    for (int sample=0;sample<samples;++sample) {
        for (int j=0;j<4;++j) {rc.sweep();bc.sweep();}
        red.draw(rc,t*t,fill);blue.draw(bc,t*t,fill);
        MagneticSeparatorGraph rg(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        MagneticSeparatorGraph bg(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        auto ro=rg.marked_odd_component(red.odd),bo=bg.marked_odd_component(blue.odd);
        auto rt=odd_trail_sites(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        auto bt=odd_trail_sites(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        std::vector<int> ri(red.support.size(),-1),bi(blue.support.size(),-1);
        int common=0,trails=0,eligible=0,narrow=0,actual=0,visit=0,rank=0;double best=0,old=0,expected=0;
        for (int v=0;v<red.support.size();++v) if (inner(red.support.location(v))) {
            int u=blue.support.local_site(red.support.lattice_site(v));if (u<0) continue;++common;
            actual+=ro[v] && bo[u];
            if ((ro[v] && !rt[v]) || (bo[u] && !bt[u])) throw std::logic_error("magnetic site outside an Euler trail");
            if (!rt[v] || !bt[u]) continue;
            ++trails;
            ri[v]=bi[u]=0;
            auto rq=block_projection(red.edges,ri,1,red.marks[0],red.marks[1],0);
            auto bq=block_projection(blue.edges,bi,1,blue.marks[0],blue.marks[1],0);
            ri[v]=bi[u]=-1;rank+=static_cast<int>(rq.chords.size()+bq.chords.size());
            bool feasible=mixed_arms(rq) && mixed_arms(bq);
            double s=rg.access(v,red.odd).bridge_bound*bg.access(u,blue.odd).bridge_bound;
            narrow+=s>0;old=std::max(old,s);
            if (!feasible) {if (s>0) throw std::logic_error("missing a bridge witness");continue;}
            ++eligible;double p=site_price(rq)*site_price(bq);best=std::max(best,p);expected+=p;
            if (p+1e-12<s) throw std::logic_error("single-site port observations lost a bridge certificate");
            auto rcode=magnetic_labels::possible_labels(rq,rq.project(red.odd));
            auto bcode=magnetic_labels::possible_labels(bq,bq.project(blue.odd));
            bool hit=rcode.active[0] && rcode.modes.empty() && bcode.active[0] && bcode.modes.empty();
            if (hit && (!ro[v] || !bo[u])) throw std::logic_error("unpaid block-site certificate");visit+=hit;
        }
        std::cout<<r<<' '<<h<<' '<<std::setprecision(12)<<beta<<' '<<burn<<' '<<seed<<' '<<sample<<' '
                 <<common<<' '<<trails<<' '<<eligible<<' '<<narrow<<' '<<best<<' '<<old<<' '<<actual<<' '
                 <<visit<<' '<<expected<<' '<<rank<<'\n';
    }
}
