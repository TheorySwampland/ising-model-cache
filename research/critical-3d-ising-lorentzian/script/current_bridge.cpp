// Axial thermal pulse and independent tree hits of actual double-current pivotal bonds.
#include "current_bridge.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include <sstream>
#include <string>

int main(int argc,char** argv) {
    bool shell=argc>1 && std::string(argv[argc-1])=="shell";
    int positional=argc-int(shell);
    if (positional!=8 && positional!=9) {
        std::cerr<<"usage: current_bridge R half beta power[,power...] burn samples seed [lag] [shell]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[5]),n=std::stoi(argv[6]);
    double beta=std::stod(argv[3]);
    std::vector<double> powers;
    std::istringstream list(argv[4]);
    for (std::string item;std::getline(list,item,',');) {
        double power=std::stod(item);
        if (!(power>0) || !std::isfinite(power) || std::find(powers.begin(),powers.end(),power)!=powers.end()) return 2;
        powers.push_back(power);
    }
    uint64_t seed=std::stoull(argv[7]);
    int lag=positional==9 ? std::stoi(argv[8]) : r;
    if (r<4 || h<1 || h>70 || lag<1 || lag>2*h || burn<0 || n<1 ||
        powers.empty() || !(beta>0) || !std::isfinite(beta)) return 2;
    Lattice g(h,0,0);
    auto a=time_disk_pair(g,r,-1,-lag/2),b=time_disk_pair(g,r,1,-lag/2+lag);
    MagneticChain magnetic(g,beta,seed,a,b,1,true);
    FKSampler vacuum(g,beta,seed^0xd74477ee32267285ULL);
    std::vector<SlabHole> holes;
    for (double power : powers) holes.emplace_back(g,r,power,true);
    CurrentBridge query(g,std::tanh(beta),seed^0x60e2928ebf65d677ULL);
    for (int i=0;i<burn;++i) {magnetic.sweep(); vacuum.sweep(false);}
    std::cout<<std::setprecision(12)<<"R half beta lag power seed sample total median marked hit native";
    if (shell) {
        for (int stride=0;stride<=2*h;stride=stride ? 2*stride : 1)
            std::cout<<" pairs_"<<stride<<" joint_"<<stride<<" independent_"<<stride;
    }
    std::cout<<'\n';
    for (int i=0;i<n;++i) {
        for (int j=0;j<4;++j) {magnetic.sweep(); vacuum.sweep(j==3);}
        auto even=vacuum.parity(0,0);
        query.sample(magnetic.cross_record(),even);
        for (size_t k=0;k<powers.size();++k) {
            auto result=query.read(holes[k]);
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<powers[k]<<' '<<seed<<' '<<i<<' '
                     <<result.total<<' '<<result.median<<' '<<result.marked<<' '<<result.hit<<' '<<result.native;
            if (shell) for (auto band : query.pair_spectrum(holes[k],result))
                std::cout<<' '<<band.pairs<<' '<<band.joint<<' '<<band.independent;
            std::cout<<'\n';
        }
    }
}
