// One separately budgeted, deterministic continuation of a frozen L12 history.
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
#include <limits>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
namespace primary {
#include "core-arm-twelve.cpp"
}

namespace completion {
namespace run=primary::twelve;
using run::Bits;
using run::Decisions;
using run::Workspace;
constexpr double high_reference=.22939;

struct Window {
    int parts,group;
    double end(int j) const {
        return (21642.+1298.*(group*run::cells+j)/(parts*run::cells))/100000.;
    }
    double reference() const {return parts==1?primary::archived::beta:high_reference;}
    double theta(int lane,int sum,bool plus) const {
        if(lane>=run::nominal_bound)return reference();
        const double l=end(lane==run::wide?0:lane),h=end(lane==run::wide?run::cells:lane+1);
        return (sum>=0)==plus?h:l;
    }
};

// The archived decision lookup and bit-sliced update run unchanged. Each
// finer window supplies its own endpoints and simultaneously reads a real
// physical chain at beta=0.22939, just inside the external critical bracket.
void configure(Decisions& d,const Window& win) {
    d.cut.clear();d.action[0].clear();d.action[1].clear();
    double values[2][run::lanes][7];
    for(int p=0;p<2;++p)for(int lane=0;lane<run::lanes;++lane)for(int k=0;k<=6;++k) {
        const int s=2*k-6;
        double v=win.theta(lane,s,p)*s+(lane==run::nominal?0.:p?run::guard:-run::guard);
        values[p][lane][k]=v;d.cut.push_back(v);
    }
    std::sort(d.cut.begin(),d.cut.end());d.cut.erase(std::unique(d.cut.begin(),d.cut.end()),d.cut.end());
    for(int i=0;i<Decisions::dbins;++i) {
        double left=double(i)/Decisions::density-2;
        d.start[i]=std::upper_bound(d.cut.begin(),d.cut.end(),left)-d.cut.begin();
    }
    for(int p=0;p<2;++p) for(unsigned r=0;r<=d.cut.size();++r) {
        run::Action a{7,0};
        for(int k=0;k<7;++k) {
            Bits mask=0;
            for(int lane=0;lane<run::lanes;++lane)if(!r||values[p][lane][k]>d.cut[r-1])mask|=1U<<lane;
            if(mask && a.k==7)a={k,mask};
            else if(a.k<k && mask!=run::all)throw std::logic_error("noncontiguous update");
        }
        d.action[p].push_back(a);
    }
}

void prepare(Workspace& w,const Window& win,int id) {
    run::half_mesh=win.parts==1?-1:1;
    w.prepare(id);
    if(win.parts==1)return;
    configure(w.decisions,win);
    auto first=run::stream(w.phase,id,1),second=run::stream(w.phase,id,2);
    std::vector<std::pair<double,Bits>> cuts;
    for(int lane=0;lane<run::lanes;++lane) {
        double b=lane>=run::nominal_bound?win.reference():win.end(lane==run::wide?run::cells:lane+1);
        cuts.push_back({-std::expm1(-2*b)+(lane==run::nominal?0:run::guard),1U<<lane});
    }
    std::sort(cuts.begin(),cuts.end());
    std::vector<double> ends;std::vector<Bits> masks{run::all};
    for(auto [p,bit]:cuts){ends.push_back(p);masks.push_back(masks.back()&~bit);}
    for(auto& edge:w.edge_mask) {
        double u=std::min(first.unit(),second.unit());
        edge=masks[std::upper_bound(ends.begin(),ends.end(),u)-ends.begin()];
    }
}

run::Classes measure(Workspace& w,const Window& win,int id,int stage) {
    prepare(w,win,id);
    w.chain(true,stage);w.chain(false,stage);
    auto result=w.classify();
    if(win.end(0)<=win.reference() && win.reference()<=win.end(run::cells)) {
        int j=0;while(win.end(j+1)<win.reference())++j;
        if(result.lane(run::nominal_bound)>result.lane(j))throw std::logic_error("reference escaped its cell");
    }
    return result;
}

void audit() {
    run::half_mesh=-1;
    Decisions original,substitute;
    configure(substitute,{1,0});
    if(original.cut!=substitute.cut || original.start!=substitute.start)
        throw std::logic_error("primary thresholds changed");
    for(int p=0;p<2;++p) for(unsigned i=0;i<original.action[p].size();++i) {
        auto a=original.action[p][i], b=substitute.action[p][i];
        if(a.k!=b.k||a.mask!=b.mask)throw std::logic_error("primary packed decisions changed");
    }
    // The value of each temperature-cell lane is unaffected by the other
    // diagnostic lane's temperature. Compare every child to its actual parent.
    for(int seed=0;seed<20;++seed) {
        run::half_mesh=-1;Workspace base(0,2,{1,3,7},run::phase_audit);
        auto initial=measure(base,{1,0},seed,2);
        for(int group=0;group<2;++group) {
            run::half_mesh=1;Workspace half(0,2,{1,3,7},run::phase_audit);
            auto child=measure(half,{2,group},seed,2);
            for(int j=0;j<16;++j)if(child.lane(j)>initial.lane(8*group+j/2))
                throw std::logic_error("32-cell state exceeded its 16-cell parent");
            for(int d=0;d<2;++d) {
                run::half_mesh=1;Workspace quarter(0,2,{1,3,7},run::phase_audit);
                auto fine=measure(quarter,{4,2*group+d},seed,2);
                if(fine.lane(run::nominal)!=child.lane(run::nominal))
                    throw std::logic_error("physical high-beta replay differed");
                for(int j=0;j<16;++j)if(fine.lane(j)>child.lane(8*d+j/2))
                    throw std::logic_error("64-cell state exceeded its 32-cell parent");
            }
        }
    }
    std::cout<<"primary lookup identical; 16/32/64 graph nesting and high-beta physical chains passed\n";
}
}

int main(int argc,char** argv) {
    try {
        using namespace completion;
        if(argc==2&&std::string(argv[1])=="check"){audit();return 0;}
        if(argc!=7||std::string(argv[1])!="job")
            throw std::runtime_error("core-arm-twelve-complete check | job ID PARTS GROUP AGE_INDEX CPU_SECONDS");
        int id=std::stoi(argv[2]),parts=std::stoi(argv[3]),group=std::stoi(argv[4]),age=std::stoi(argv[5]);
        double limit=std::stod(argv[6]);
        if(id<0||id>=640||(parts!=1&&parts!=2&&parts!=4)||group<0||group>=parts||age<1||age>2||limit<=0)
            throw std::runtime_error("invalid job parameters");
        auto start=std::clock();run::half_mesh=parts==1?-1:1;
        Workspace w(12,36,run::ages,run::phase_production);
        w.end_cpu=double(start)/CLOCKS_PER_SEC+limit;
        bool ok=true;run::Classes result;
        try {result=measure(w,{parts,group},id,age);} catch(const run::Budget&) {ok=false;}
        std::cout<<id<<','<<parts<<','<<group<<','<<age<<','<<ok<<','<<result.contact<<','<<result.two
                 <<','<<std::setprecision(10)<<(std::clock()-start)/double(CLOCKS_PER_SEC)<<'\n';
        return 0;
    } catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
