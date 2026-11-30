#include "interface_parity.hpp"
#include "interface_relay.hpp"
#include "magnetic_block_projection.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_separator.hpp"
#include "marked_vacuum_color.hpp"

int main(int argc,char** argv) {
    if (argc!=8 && argc!=9) {std::cerr<<"usage: vacuum_interface_parity R half beta burn samples seed draws [blocks|relay]\n";return 2;}
    std::string mode=argc==9 ? argv[8] : "bridges";
    bool relay_mode=mode=="relay",blocks=mode!="bridges";
    if (mode!="bridges" && mode!="blocks" && !relay_mode) return 2;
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
             <<"actual draws single parity exact active red_modes blue_modes max_search blocks";
    if (relay_mode) std::cout<<" actual_relay native_wired native_triple native_relay wired triple relay";
    std::cout<<'\n';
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
            bool actual_relay=false;
            if (relay_mode) {
                int offset=red.support.size();DSU combined(offset+blue.support.size());std::vector<int> match(shared);
                for (int v=0;v<offset;++v) if (ri[v]>=0) match[ri[v]]=v;
                for (int u=0;u<blue.support.size();++u) if (bi[u]>=0) combined.join(match[bi[u]],offset+u);
                for (int e=0;e<static_cast<int>(red.edges.size());++e) if (red.odd[e])
                    combined.join(red.edges[e].first,red.edges[e].second);
                for (int e=0;e<static_cast<int>(blue.edges.size());++e) if (blue.odd[e])
                    combined.join(offset+blue.edges[e].first,offset+blue.edges[e].second);
                actual_relay=combined.root(red.marks[0])==combined.root(offset+blue.marks[0]);
            }
            magnetic_labels::Test previous;
            magnetic_labels::Relay previous_relay;
            for (int collar:{-1,0,1,2,4}) {
                auto project=[&](const MarkedColor& color,const std::vector<int>& index) {
                    if (blocks) return block_projection(color.edges,index,shared,color.marks[0],color.marks[1],collar);
                    return ContactProjection(color.edges,index,shared,color.marks[0],color.marks[1],collar);
                };
                auto rproj=project(red,ri),bproj=project(blue,bi);
                auto original_r=rproj.project(red.odd),original_b=bproj.project(blue.odd);
                auto native=magnetic_labels::contact(magnetic_labels::possible_labels(rproj,original_r),
                                                     magnetic_labels::possible_labels(bproj,original_b));
                if ((native.forced && !actual) || (previous.forced && !native.forced)
                    || (previous.odd && !native.odd) || (previous.single && !native.single))
                    throw std::logic_error("invalid refinement of source-component constraints");
                previous=native;
                int singles=0,parities=0,exact=0,active=0,rmodes=0,bmodes=0;uint64_t max_search=0;
                magnetic_labels::Relay native_relay;int wires=0,threes=0,relays=0;
                auto transfer=[&](const auto& x,const auto& y) {
                    return magnetic_labels::relay(magnetic_labels::export_to_sites(rproj,x),
                                                  magnetic_labels::export_to_sites(bproj,y));
                };
                if (relay_mode) {
                    native_relay=transfer(original_r,original_b);
                    if ((native_relay.forced && !actual_relay) || (native.forced && !native_relay.forced)
                        || (previous_relay.forced && !native_relay.forced) || native.single!=native_relay.single)
                        throw std::logic_error("unpaid interface relay");
                    previous_relay=native_relay;
                }
                for (int k=0;k<draws && shared;++k) {
                    auto bits=[&](){return refresh.bit();};
                    auto x=rproj.draw(bits),y=bproj.draw(bits);
                    auto rlabel=magnetic_labels::possible_labels(rproj,x);
                    auto blabel=magnetic_labels::possible_labels(bproj,y);
                    auto q=magnetic_labels::contact(rlabel,blabel);
                    singles+=q.single;parities+=q.odd;exact+=q.forced;active+=q.sites;
                    rmodes+=q.red_rank;bmodes+=q.blue_rank;max_search=std::max(max_search,q.searches);
                    if (relay_mode) {
                        auto p=transfer(x,y);
                        if (p.single!=q.single || (q.forced && !p.forced)) throw std::logic_error("inconsistent direct and relay tests");
                        wires+=p.wired;threes+=p.triple;relays+=p.forced;
                    }
                }
                std::cout<<r<<' '<<h<<' '<<std::setprecision(12)<<beta<<' '<<burn<<' '<<seed<<' '<<sample<<' '
                         <<inside<<' '<<collar<<' '<<shared<<' '<<rproj.chords.size()<<' '<<bproj.chords.size()<<' '
                         <<native.single<<' '<<native.odd<<' '<<native.forced<<' '<<actual<<' '<<draws<<' '
                         <<singles<<' '<<parities<<' '<<exact<<' '<<active<<' '<<rmodes<<' '<<bmodes<<' '<<max_search<<' '<<blocks;
                if (relay_mode) std::cout<<' '<<actual_relay<<' '<<native_relay.wired<<' '<<native_relay.triple
                                         <<' '<<native_relay.forced<<' '<<wires<<' '<<threes<<' '<<relays;
                std::cout<<'\n';
            }
        }
    }
}
