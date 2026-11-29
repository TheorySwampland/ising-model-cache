// Cross two independently sampled, spatially separated fixed magnetic disk pairs.
#include "current_bridge.hpp"
#include "current_contact.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include <string>

int main(int argc,char** argv) {
    bool trace=argc>1 && std::string(argv[argc-1])=="trace";
    int positional=argc-int(trace);
    if (positional!=7 && positional!=8) {
        std::cerr<<"usage: pivotal_contact R half beta burn samples seed [lag] [trace]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int lag=positional==8 ? std::stoi(argv[7]) : r;
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    uint64_t seed=std::stoull(argv[6]);
    if (r<4 || h<1 || h>70 || lag<1 || lag>2*h || !(beta>0) || !std::isfinite(beta) || burn<0 || samples<1)
        return 2;

    Lattice g(h,0,0);
    int lower=-lag/2,upper=lower+lag;
    auto a=time_disk_pair(g,r,-1,lower,1),b=time_disk_pair(g,r,1,upper,1);
    auto c=time_disk_pair(g,r,-1,lower,-1),d=time_disk_pair(g,r,1,upper,-1);
    RNG seeds(seed);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    FKSampler red_vacuum(g,beta,seeds.rng()),blue_vacuum(g,beta,seeds.rng());
    CurrentBridge first(g,t,seeds.rng()),second(g,t,seeds.rng());
    Contacts physical(g);
    RNG support(seeds.rng());

    auto step=[&](bool keep) {
        red.sweep(); blue.sweep();
        red_vacuum.sweep(keep); blue_vacuum.sweep(keep);
    };
    for (int i=0;i<burn;++i) step(false);
    std::cout<<std::setprecision(12);
    if (trace)
        std::cout<<"bridge_trace_v1 "<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<seed<<' '<<samples<<'\n';
    else
        std::cout<<"R half beta lag seed sample side bridges incidence native_incidence common_edges surface middle native_sites physical\n";
    for (int sample=0;sample<samples;++sample) {
        for (int i=0;i<4;++i) step(i==3);
        const auto& one=red.cross_record();
        const auto& two=blue.cross_record();
        first.sample(one,red_vacuum.parity(0,0));
        second.sample(two,blue_vacuum.parity(0,0));
        if (trace) {
            first.write_trace(std::cout);
            second.write_trace(std::cout);
            continue;
        }
        auto meeting=physical.count(one,two,t*t,support,false);
        int native_sites=meeting.first;
        bool connected=meeting.second;
        auto print=[&](int side,const CurrentBridge::Contact& hit) {
            if (hit.native_incidence && !native_sites)
                throw std::logic_error("native bridge contact missing from the source currents");
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<seed<<' '<<sample<<' '<<side<<' '
                     <<hit.bridges<<' '<<hit.incidence<<' '<<hit.native_incidence<<' '<<hit.common_edges<<' '
                     <<hit.surface<<' '<<hit.middle<<' '<<native_sites<<' '<<connected<<'\n';
        };
        print(0,first.contact(second,r));
        print(1,second.contact(first,r));
    }
}
