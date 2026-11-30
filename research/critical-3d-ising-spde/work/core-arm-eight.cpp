// Reuse the frozen heat-bath and graph implementations without changing their CLI.
// The standard headers are included at global scope before isolating its old main.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
namespace previous {
#include "core-arm-probe.cpp"
}
namespace eight {
namespace base=previous::core;
using previous::Rng;
using previous::Spins;
using previous::U64;
using previous::key;
using base::Grid;
using base::Detector;
constexpr int L=8;
constexpr double age=512.,sd=.3535533905932737622;
constexpr int depth_limit=2; // four equal closed intervals cover the same certified bracket.

using SiteRates=std::vector<std::array<double,7>>;
struct Workspace {
    Grid grid;
    base::Rates rates;
    SiteRates replay_upper,replay_lower;
    std::vector<double> field,edge_mark;
    Detector detector;
    Workspace(int inner=L,int outer=3*L):grid(inner,outer),rates(grid.n),replay_upper(grid.n),replay_lower(grid.n),
        field(grid.n),edge_mark(grid.edges.size()),detector(grid.core,int(grid.edges.size())+grid.n) {}
};

double midpoint(double b) {return -std::expm1(-2*b);}
void prepare(Workspace& w,U64 k) {
    Rng fields(k),first_gate(k+7),second_gate(k+8);
    std::normal_distribution<double> normal(0,1);
    for(int i:w.grid.mobile) {
        double h=sd*normal(fields);w.field[i]=h;
        for(int j=0;j<=6;++j) {
            int s=2*j-6;
            w.rates[i].ordinary[j]=base::heat(h+previous::beta*s);
            w.rates[i].upper[j]=base::heat(h+(s<0?base::beta_lo:base::beta_hi)*s);
            w.rates[i].lower[j]=base::heat(h+(s<0?base::beta_hi:base::beta_lo)*s);
        }
    }
    // Every physical edge gets a canonical pair of independent replica midpoints.
    // Later refinements therefore see precisely the same marks on any shared edge.
    for(double& mark:w.edge_mark) mark=std::min(first_gate.unit(),second_gate.unit());
}
int classify(Workspace& w,const Spins& first,const Spins& second,double b) {
    w.detector.clear();double cutoff=midpoint(b);
    for(unsigned e=0;e<w.grid.edges.size();++e) {
        auto [i,j]=w.grid.edges[e];
        if(first[i] && !second[i] && first[j] && !second[j] && w.edge_mark[e]<cutoff)
            w.detector.edge(i,j);
    }
    return w.detector.classify(w.grid.wall);
}

void replay_chain(const Grid& g,const SiteRates& rates,Spins& state,U64 seed,int expected) {
    Rng clock(seed),sites(seed+1),choice(seed+2);
    int n=std::poisson_distribution<int>(age*g.mobile.size())(clock);
    if(n!=expected)throw std::runtime_error("clock replay changed");
    const int side=g.side,plane=side*side;
    for(int k=0;k<n;++k) {
        int i=g.mobile[sites.site(unsigned(g.mobile.size()))];
        double u=choice.unit();int j=base::neighbours(state,i,side,plane);
        state[i]=u<rates[i][j];
    }
}
int replay_interval(Workspace& w,U64 seed,double lo,double hi,int n1,int n2) {
    for(int i:w.grid.mobile) for(int j=0;j<=6;++j) {
        int s=2*j-6;double h=w.field[i];
        w.replay_upper[i][j]=base::heat(h+(s<0?lo:hi)*s);
        w.replay_lower[i][j]=base::heat(h+(s<0?hi:lo)*s);
    }
    Spins plus(w.grid.n,1),minus(w.grid.n,0);
    replay_chain(w.grid,w.replay_upper,plus,seed+1,n1);
    replay_chain(w.grid,w.replay_lower,minus,seed+4,n2);
    return classify(w,plus,minus,hi);
}

struct Record {
    int nominal=0,coarse=0,certified_double=0,replays=0,unresolved=0,first=0,second=0;
};
bool refine_positive(Workspace& w,U64 seed,double lo,double hi,int depth,int& credit,Record& row) {
    if(depth==depth_limit) return true;
    double middle=(lo+hi)/2;
    for(auto part:{std::pair<double,double>{middle,hi},std::pair<double,double>{lo,middle}}) {
        if(!credit) {row.unresolved=1;return true;}
        --credit;++row.replays;
        if(replay_interval(w,seed,part.first,part.second,row.first,row.second)==base::two_arms &&
           refine_positive(w,seed,part.first,part.second,depth+1,credit,row)) return true;
    }
    return false;
}

Record sample(Workspace& w,U64 seed,int& credit,bool verify_full=false) {
    prepare(w,seed);
    base::PairState first(w.grid.n,true),second(w.grid.n,false);
    Record row;
    row.first=base::evolve<true>(w.grid,w.rates,age,first,seed+1);
    row.second=base::evolve<false>(w.grid,w.rates,age,second,seed+4);
    row.nominal=classify(w,first.ordinary,second.ordinary,previous::beta);
    row.coarse=classify(w,first.envelope,second.envelope,base::beta_hi);
    if(row.nominal>row.coarse)throw std::runtime_error("full bracket lost the numerical graph");
    if(verify_full && replay_interval(w,seed,base::beta_lo,base::beta_hi,row.first,row.second)!=row.coarse)
        throw std::runtime_error("same-bracket replay mismatch");
    if(row.coarse==base::two_arms)
        row.certified_double=refine_positive(w,seed,base::beta_lo,base::beta_hi,0,credit,row);
    if(row.nominal==base::two_arms && !row.certified_double)
        throw std::runtime_error("refinement lost the numerical-temperature path");
    return row;
}

int entry(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="check") {
        base::check();
        Workspace tiny(0,1);
        int checked_positive=0,checked_negative=0;
        const double mid=(base::beta_lo+base::beta_hi)/2;
        std::array<double,5> ends{base::beta_lo,(base::beta_lo+mid)/2,mid,
                                  (mid+base::beta_hi)/2,base::beta_hi};
        for(int j=0;j<192;++j) {
            U64 seed=key(22,0,1,j);
            int budget=6;
            Record z=sample(tiny,seed,budget);
            int any=0;
            for(int b=0;b<4;++b){
                int cl=replay_interval(tiny,seed,ends[b],ends[b+1],z.first,z.second);
                if(cl>z.coarse)throw std::runtime_error("small-cube nested graphs");
                if(cl==base::two_arms)any=1;
            }
            if(any!=z.certified_double || z.unresolved)
                throw std::runtime_error("small-cube lazy and complete subdivision disagree");
            if(any)++checked_positive;else ++checked_negative;
            if(z.coarse==base::two_arms) {
                int no_credit=0;Record conservative=z;conservative.unresolved=0;
                if(!refine_positive(tiny,seed,base::beta_lo,base::beta_hi,0,no_credit,conservative) ||
                   !conservative.unresolved)throw std::runtime_error("replay credit fallback");
            }
        }
        std::cout<<"small_cube_lazy_vs_all_four="<<checked_negative<<','<<checked_positive<<'\n';
        Workspace w;int credit=50;
        // Check an independent whole-cube seed, without publishing an event readout.
        sample(w,key(22,L,1,0),credit,true);
        std::cout<<"radius_eight_full_replay=match\n";
        std::cout<<"R8_sites_mobile_core_edges="<<w.grid.n<<','<<w.grid.mobile.size()<<','
                 <<std::count(w.grid.core.begin(),w.grid.core.end(),1)<<','<<w.grid.edges.size()<<'\n';
        return 0;
    }
    bool timing=argc==2 && std::string(argv[1])=="time";
    bool production=argc==4 && std::string(argv[1])=="run";
    if(!timing && !production)throw std::runtime_error("core-arm-eight check | time | run N csv");
    int n=timing?12:std::stoi(argv[2]);if(n<1)throw std::runtime_error("nonpositive N");
    // This cap affects only replays. Exhausted refinements are counted as positive.
    int credit=timing?72:n/5;
    Workspace w;std::ofstream out;
    if(production) {
        out.open(argv[3]);if(!out)throw std::runtime_error("cannot open raw data");
        out<<"sample,class_numeric,class_wide,upper_double,replays,unresolved,attempts_first,attempts_second\n";
    }
    auto start=std::clock();
    for(int i=0;i<n;++i) {
        auto z=sample(w,key(timing?20:21,L,1,i),credit);
        if(production) {
            out<<i<<','<<z.nominal<<','<<z.coarse<<','<<z.certified_double<<','<<z.replays<<','
               <<z.unresolved<<','<<z.first<<','<<z.second<<'\n';
            if((i+1)%8==0)out.flush();
            if((i+1)%128==0)std::cerr<<"complete "<<i+1<<"/"<<n<<" cpu "
                 <<double(std::clock()-start)/CLOCKS_PER_SEC<<'\n';
        }
    }
    std::cerr<<(timing?"blind":"production")<<" n="<<n<<" CPU_seconds="
             <<std::fixed<<std::setprecision(5)<<double(std::clock()-start)/CLOCKS_PER_SEC<<'\n';
    return 0;
}
}
int main(int argc,char** argv) {
    try {return eight::entry(argc,argv);}
    catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
