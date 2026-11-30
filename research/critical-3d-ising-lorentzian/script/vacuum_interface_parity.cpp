#include "interface_parity.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_separator.hpp"
#include "marked_vacuum_color.hpp"

int main(int argc,char** argv) {
    if (argc!=8) {std::cerr<<"usage: vacuum_interface_parity R half beta burn samples seed draws\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int draws=std::stoi(argv[7]);double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 || draws<1) return 2;
    auto seed=std::stoull(argv[6]);RNG seeds(seed);Lattice g(h,0,0);int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    DoubledMagneticChain rc(g,beta,seeds.rng(),a,b),bc(g,beta,seeds.rng(),c,d);
    MarkedColor red(g),blue(g);RNG fill(seeds.rng()),refresh(seeds.rng());
    auto inner=[&](Point p){return 4*std::abs(p.z)<=r && 2*std::max(std::abs(p.x),std::abs(p.y))<=r;};
    for (int j=0;j<burn;++j) {rc.sweep();bc.sweep();}
    std::cout<<"R half beta burn seed sample inner collar common red_rank blue_rank native_single native_odd native_exact "
             <<"actual draws single parity exact active red_modes blue_modes max_search\n";
    for (int sample=0;sample<samples;++sample) {
        for (int j=0;j<4;++j) {rc.sweep();bc.sweep();}
        red.draw(rc,t*t,fill);blue.draw(bc,t*t,fill);
        MagneticSeparatorGraph rg(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        MagneticSeparatorGraph bg(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        auto ro=rg.marked_odd_component(red.odd),bo=bg.marked_odd_component(blue.odd);
        for (int inside=0;inside<2;++inside) {
            int shared=0;bool actual=false;
            std::vector<int> ri(red.support.size(),-1),bi(blue.support.size(),-1);
            for (int v=0;v<red.support.size();++v) {
                if (inside && !inner(red.support.location(v))) continue;
                int u=blue.support.local_site(red.support.lattice_site(v));if (u<0) continue;
                ri[v]=bi[u]=shared++;actual|=ro[v] && bo[u];
            }
            magnetic_labels::Test previous;
            for (int collar:{-1,0,1,2,4}) {
                ContactProjection rproj(red.edges,ri,shared,red.marks[0],red.marks[1],collar);
                ContactProjection bproj(blue.edges,bi,shared,blue.marks[0],blue.marks[1],collar);
                auto native=magnetic_labels::contact(
                    magnetic_labels::possible_labels(rproj,rproj.project(red.odd)),
                    magnetic_labels::possible_labels(bproj,bproj.project(blue.odd)));
                if ((native.forced && !actual) || (previous.forced && !native.forced)
                    || (previous.odd && !native.odd) || (previous.single && !native.single))
                    throw std::logic_error("invalid refinement of source-component constraints");
                previous=native;
                int singles=0,parities=0,exact=0,active=0,rmodes=0,bmodes=0;uint64_t max_search=0;
                for (int k=0;k<draws && shared;++k) {
                    auto bits=[&](){return refresh.bit();};
                    auto rlabel=magnetic_labels::possible_labels(rproj,rproj.draw(bits));
                    auto blabel=magnetic_labels::possible_labels(bproj,bproj.draw(bits));
                    auto q=magnetic_labels::contact(rlabel,blabel);
                    singles+=q.single;parities+=q.odd;exact+=q.forced;active+=q.sites;
                    rmodes+=q.red_rank;bmodes+=q.blue_rank;max_search=std::max(max_search,q.searches);
                }
                std::cout<<r<<' '<<h<<' '<<std::setprecision(12)<<beta<<' '<<burn<<' '<<seed<<' '<<sample<<' '
                         <<inside<<' '<<collar<<' '<<shared<<' '<<rproj.chords.size()<<' '<<bproj.chords.size()<<' '
                         <<native.single<<' '<<native.odd<<' '<<native.forced<<' '<<actual<<' '<<draws<<' '
                         <<singles<<' '<<parities<<' '<<exact<<' '<<active<<' '<<rmodes<<' '<<bmodes<<' '<<max_search<<'\n';
            }
        }
    }
}
