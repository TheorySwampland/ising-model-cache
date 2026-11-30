// Load the archived radius-six driver as a library without changing its source.
// Its two entry points and graph/RNG helpers remain in a separate namespace.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
namespace archived_six {
#include "annular-mesh.cpp"
}

namespace eight {
using archived_six::Graph;
using archived_six::Rng;
using archived_six::U64;
using archived_six::mesh::Bits;
using archived_six::mesh::Envelope;
using archived_six::mesh::Events;
using archived_six::mesh::Table;
constexpr U64 seed=0xE83A1D594B70C62FULL;
constexpr int radius=8, phase=98, blind_trials=8;
constexpr double horizon=512;

Rng stream(int arm,int j,int role) {
    return Rng(archived_six::master^seed^(archived_six::key(phase,radius,arm,j)|U64(role)));
}

Graph shell() {
    auto g=archived_six::lattice(radius,true);
    if (g.size()!=114274 || g.mobile.size()!=98910) throw std::logic_error("wrong radius-eight shell");
    return g;
}

void advance(Envelope& env,const Graph& g,const Table& table,int arm,int j,int role) {
    auto count=stream(arm,j,role),site=stream(arm,j,role+1),choice=stream(arm,j,role+2);
    int n=std::poisson_distribution<int>(horizon*g.mobile.size())(count);
    for(int step=0;step<n;++step) {
        int i=g.mobile[site.site(static_cast<unsigned>(g.mobile.size()))];
        env.apply(g,table,i,archived_six::mesh::draw(choice));
    }
}

Events trial(const Graph& g,int arm,int j) {
    auto field=stream(arm,j,0),edges=stream(arm,j,7);
    std::normal_distribution<double> normal(0,std::sqrt(8.0/(radius*radius)));
    std::vector<double> h(g.size());
    for(int i:g.mobile) h[i]=normal(field);
    Table table(g,h);
    Envelope positive(g,true),negative(g,false);
    advance(positive,g,table,arm,j,1);
    advance(negative,g,table,arm,j,4);
    std::vector<Bits> marks(g.edges.size());
    for(auto& u:marks) u=archived_six::mesh::draw(edges);
    return archived_six::mesh::read(g,positive,negative,marks);
}

void run(bool timing,int count,const std::string& destination) {
    std::ofstream out;
    if(!timing) {
        if(std::ifstream(destination).good()) throw std::runtime_error("output file exists");
        out.open(destination);
        if(!out) throw std::runtime_error("cannot open output");
        out<<"trial,lower_mask,upper_mask\n";
    }
    const auto g=shell();
    const auto cpu=std::clock();
    const auto wall=std::chrono::steady_clock::now();
    for(int j=0;j<count;++j) {
        auto result=trial(g,timing?17:1,j);
        if(!timing) {
            out<<j<<','<<result.low<<','<<result.high<<'\n';
            if((j+1)%16==0 || j+1==count) {
                out.flush();
                if(!out) throw std::runtime_error("could not write results");
                std::cerr<<"completed "<<j+1<<'/'<<count<<" CPU_seconds "
                         <<(std::clock()-cpu)/double(CLOCKS_PER_SEC)<<'\n';
            }
        }
    }
    std::cout<<(timing?"blind":"production")<<"_trials,"<<count<<",cpu_seconds,"
             <<std::setprecision(9)<<(std::clock()-cpu)/double(CLOCKS_PER_SEC)<<",wall_seconds,"
             <<std::chrono::duration<double>(std::chrono::steady_clock::now()-wall).count()<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        if(argc==2 && std::string(argv[1])=="check") {
            archived_six::mesh::audit();
            (void)eight::shell();
            std::cout<<"passed radius-eight geometry check\n";
            return 0;
        }
        if(argc==2 && std::string(argv[1])=="timing") {eight::run(true,eight::blind_trials,"");return 0;}
        if(argc==4 && std::string(argv[1])=="run") {
            int n=std::stoi(argv[2]);
            if(n<32 || n>384 || n%32) throw std::runtime_error("invalid sample count");
            eight::run(false,n,argv[3]);return 0;
        }
        std::cerr<<"usage: annular-mesh-eight check | timing | run N NEW_CSV\n";return 2;
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
