// Two calibrated source radii on exactly the same 57^3 free lattice.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <cstdlib>
#include <map>
#include <string>
#include <sys/resource.h>
namespace source {
#if defined(__GNUC__)
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#include "bilayer-probe.cpp"
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif
}
namespace direct {
#include "lobe-cumulant.cpp"
}
#include "lobe-volume-reweight.hpp"

constexpr int half_width=28;

void common_calibration(const Lattice& graph,uint64_t seed,int burn,int blocks,int draws) {
    FKSampler fk(graph,source::beta,seed);
    const std::array<int,2> radii={20,28};
    const std::array<source::Probe,2> probes={source::Probe(graph,radii[0]),source::Probe(graph,radii[1])};
    std::vector<double> mass(graph.point.size());
    for (int b=0;b<burn;++b) fk.sweep(false);
    for (int block=0;block<blocks;++block) {
        std::array<std::vector<double>,2> sums;
        for (int i=0;i<2;++i) sums[i].resize(probes[i].orbits.size());
        for (int t=0;t<draws;++t) {
            fk.sweep(false);
            for (int i=0;i<2;++i) {
                const auto& probe=probes[i];
                for (auto [v,j]:probe.marks) mass[fk.d.root(v)]+=probe.orbits[j].mass;
                for (auto [v,j]:probe.marks) sums[i][j]+=mass[fk.d.root(v)];
                for (auto [v,j]:probe.marks) mass[fk.d.root(v)]=0;
            }
        }
        for (int i=0;i<2;++i) for (size_t j=0;j<probes[i].orbits.size();++j) {
            const auto& o=probes[i].orbits[j]; auto [x,y,z]=o.representative;
            std::cout<<radii[i]<<','<<block<<','<<j<<','<<x<<','<<y<<','<<z<<','<<o.multiplicity<<','
                     <<o.mass<<','<<sums[i][j]/(draws*o.multiplicity)<<'\n';
        }
    }
}

void fixed_field(const Lattice& graph,int radius,uint64_t seed,int burn,int blocks,int draws) {
    direct::Probe probe(graph,radius);
    direct::lobe::Environment env(probe,false);
    for (int c=0;c<4;++c) {
        direct::lobe::Chain chain(graph,env,direct::mix(seed+c),c%2==0);
        for (int n=0;n<burn;++n) chain.sweep();
        std::vector<direct::lobe::Sum> all(env.variants);
        for (int b=0;b<blocks;++b) {
            std::vector<direct::lobe::Sum> batch(env.variants);
            for (int n=0;n<draws;++n) chain.sweep(&batch);
            direct::lobe::print(env,batch[0],c,0,b,draws);
            for (int v=1;v<env.variants;++v) all[v].add(batch[v]);
        }
        for (int v=1;v<env.variants;++v) direct::lobe::print(env,all[v],c,v,-1,blocks*draws);
    }
}

int main(int argc,char** argv) {
    try {
        if (const char* text=std::getenv("ISING_LOBE_VOLUME_CPU_LIMIT")) {
            auto cap=static_cast<rlim_t>(std::stoull(text));
            struct rlimit limit{};
            if (!cap || getrlimit(RLIMIT_CPU,&limit)!=0) throw std::runtime_error("cannot read worker CPU limit");
            limit.rlim_cur=std::min(cap,limit.rlim_max);
            limit.rlim_max=limit.rlim_cur;
            if (setrlimit(RLIMIT_CPU,&limit)!=0) throw std::runtime_error("cannot bound worker CPU time");
        }
        if (argc!=6 && argc!=7) throw std::invalid_argument("cal or radius, seed, burn, blocks, draws, [paired thinning]");
        uint64_t seed=std::stoull(argv[2]);
        int burn=std::stoi(argv[3]),blocks=std::stoi(argv[4]),draws=std::stoi(argv[5]);
        if (burn<0 || blocks<1 || draws<1) throw std::invalid_argument("invalid schedule");
        std::cout<<std::setprecision(17);
        Lattice graph(half_width,0,0);
        if (std::string(argv[1])=="cal") common_calibration(graph,seed,burn,blocks,draws);
        else {
            int radius=std::stoi(argv[1]);
            if (radius!=20 && radius!=28) throw std::invalid_argument("unknown source radius");
            if (argc==6) fixed_field(graph,radius,seed,burn,blocks,draws);
            else {
                direct::Probe a(graph,radius); direct::lobe::Environment active(a,false);
                direct::Probe b(graph,radius); direct::lobe::Environment old(b,false);
                retune::go(graph,active,old,seed,burn,blocks,draws,std::stoi(argv[6]));
            }
        }
    } catch (const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
    return 0;
}
