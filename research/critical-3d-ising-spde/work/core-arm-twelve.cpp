// Free-core double arms in Q36. Each wall has its own continuous-time rate-one clocks.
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
namespace archived {
#include "core-arm-probe.cpp"
}

namespace twelve {
using archived::Rng;
using archived::U64;
using archived::core::Grid;
using archived::core::Detector;
using Bits=std::uint32_t;
constexpr int cells=16,wide=16,nominal_bound=17,nominal=18,lanes=19,shards=4;
constexpr Bits all=(1U<<lanes)-1,mesh=(1U<<cells)-1;
constexpr U64 master=0xBA6347D0ED2A915CULL;
constexpr double guard=0x1p-38, step53=0x1p-53, sd=.23570226039551584147;
constexpr std::array<int,3> ages{72,288,1152};
constexpr int phase_timing=111,phase_production=112,phase_audit=113;
struct Budget {};

// A process handles one parameter mesh at a time. Half meshes use identical
// sample, field, clock and edge keys to the original 16-cell parent experiment.
int half_mesh=-1;
double endpoint(int j) {
    double fraction=half_mesh<0?double(j)/cells:double(half_mesh*cells+j)/(2*cells);
    return (21642.0+1298.0*fraction)/100000;
}
Rng stream(int phase,int sample,int part) {
    return Rng(archived::master^master^(archived::key(phase,12,0,sample)|U64(part)));
}
double logit(double u) {
    if(u<=0)return -std::numeric_limits<double>::infinity();
    if(u>=1)return std::numeric_limits<double>::infinity();
    return .5*(std::log(u)-std::log1p(-u));
}
double coefficient(int lane,int sum,bool plus) {
    if(lane==nominal || lane==nominal_bound) return archived::beta;
    double lo=endpoint(lane==wide?0:lane), hi=endpoint(lane==wide?cells:lane+1);
    return (sum>=0)==plus?hi:lo;
}
struct Action { int k; Bits mask; };
struct Counts {
    Bits one,two,four;
    Counts(Bits a,Bits b,Bits c,Bits d,Bits e,Bits f) {
        Bits ab=a^b,de=d^e,s0=ab^c,s1=de^f,c0=(a&b)|(ab&c),c1=(d&e)|(de&f);
        Bits carry=s0&s1,partial=c0^c1;
        one=s0^s1;two=partial^carry;four=(c0&c1)|(partial&carry);
    }
    Bits ge(int k) const {
        switch(k) {
            case 0:return all;
            case 1:return one|two|four;
            case 2:return two|four;
            case 3:return (one&two)|four;
            case 4:return four;
            case 5:return four&(one|two);
            case 6:return four&two;
            default:return 0;
        }
    }
};

// For a given logit(U)-h, at most one of the seven neighbour counts has
// different decisions across temperature lanes. All larger counts give plus.
struct Decisions {
    static constexpr int bins=65536,density=8192,dbins=4*density;
    std::array<double,bins+1> logit_edge;
    std::array<unsigned short,dbins> start;
    std::vector<double> cut;
    std::array<std::vector<Action>,2> action;
    Decisions() {
        for(int i=0;i<=bins;++i) logit_edge[i]=logit(double(i)/bins);
        double thresholds[2][lanes][7];
        for(int p=0;p<2;++p)for(int lane=0;lane<lanes;++lane)for(int k=0;k<=6;++k) {
            int s=2*k-6;
            double v=coefficient(lane,s,p)*s+(lane==nominal?0.:p?guard:-guard);
            thresholds[p][lane][k]=v;cut.push_back(v);
        }
        std::sort(cut.begin(),cut.end());cut.erase(std::unique(cut.begin(),cut.end()),cut.end());
        for(int b=0;b<dbins;++b) {
            double left=double(b)/density-2;
            start[b]=std::upper_bound(cut.begin(),cut.end(),left)-cut.begin();
        }
        for(int p=0;p<2;++p) for(unsigned r=0;r<=cut.size();++r) {
            Action a{7,0};
            for(int k=0;k<=6;++k) {
                Bits mask=0;
                for(int lane=0;lane<lanes;++lane)
                    if(r==0 || thresholds[p][lane][k]>cut[r-1]) mask|=1U<<lane;
                if(mask && a.k==7) a={k,mask};
                else if(a.k<k && mask!=all) throw std::logic_error("two split neighbour counts");
            }
            action[p].push_back(a);
        }
    }
    unsigned region(double x) const {
        if(x<=-2)return 0;
        if(x>=2)return unsigned(cut.size());
        int b=std::min(dbins-1,int((x+2)*density));
        unsigned r=start[b];
        // Floating arithmetic in the grid address can round onto the next bin.
        while(r && x<cut[r-1])--r;
        while(r<cut.size() && x>=cut[r])++r;
        return r;
    }
    void apply(std::vector<Bits>& state,int i,int side,int plane,double h,U64 random,bool plus) const {
        const unsigned q=random>>48;
        double lower=logit_edge[q]-h-guard,upper=logit_edge[q+1]-h+guard;
        unsigned r=region(lower),physical=r;
        if(r<cut.size() && upper>=cut[r]) {
            const double u=double(random>>11)*step53;
            physical=region(logit(u)-h);
            r=plus?physical:region(logit(u+step53)-h);
        }
        const auto a=action[plus][r];
        if(physical==r && (a.k==7 || (a.k==0 && a.mask==all))) {
            state[i]=a.k==7?0:all;return;
        }
        Counts counts(state[i-1],state[i+1],state[i-side],state[i+side],state[i-plane],state[i+plane]);
        auto next=[&](Action e){return counts.ge(e.k+1)|(counts.ge(e.k)&e.mask);};
        Bits v=next(a);
        if(physical!=r) v=(v&~(1U<<nominal))|(next(action[plus][physical])&(1U<<nominal));
        state[i]=v;
    }
};

struct Classes {
    Bits contact=0,two=0;
    int lane(int i) const {return int((contact>>i)&1U)+int((two>>i)&1U);}
};
struct Record {
    int id=0,diagnostic=0,last=-1,censored=0,passes=0;
    Classes early{},final{};
    std::array<int,2> counts{};
};
struct Workspace {
    Grid g;
    Decisions decisions;
    Detector detector;
    std::vector<double> field;
    std::vector<Bits> positive,negative,edge_mask;
    std::vector<std::array<int,3>> available;
    std::array<int,3> horizon;
    int phase,id=0,attempts[2][3]{};
    double end_cpu=std::numeric_limits<double>::infinity();
    Workspace(int inner,int outer,std::array<int,3> times,int phase):
        g(inner,outer),detector(g.core,int(g.edges.size())+g.n),field(g.n),positive(g.n),negative(g.n),
        edge_mask(g.edges.size()),horizon(times),phase(phase) {
        available.reserve(g.edges.size()/2);
    }
    void check_budget() const {
        if(double(std::clock())/CLOCKS_PER_SEC>=end_cpu)throw Budget{};
    }
    void prepare(int sample) {
        id=sample;auto fields=stream(phase,id,0),e1=stream(phase,id,1),e2=stream(phase,id,2);
        std::normal_distribution<double> norm(0,sd);
        for(int i:g.mobile)field[i]=norm(fields);
        // The two independent midpoint marks have persistent physical edge identities.
        std::vector<std::pair<double,Bits>> edges;
        for(int lane=0;lane<lanes;++lane) {
            double b=lane==wide?endpoint(cells):lane>=nominal_bound?archived::beta:endpoint(lane+1);
            double p=-std::expm1(-2*b)+(lane==nominal?0.:guard);
            edges.push_back({p,1U<<lane});
        }
        std::sort(edges.begin(),edges.end());
        std::vector<double> thresholds;
        std::vector<Bits> mask{all};
        for(auto [p,bit]:edges){thresholds.push_back(p);mask.push_back(mask.back()&~bit);}
        for(auto& m:edge_mask) {
            double u=std::min(e1.unit(),e2.unit());
            m=mask[std::upper_bound(thresholds.begin(),thresholds.end(),u)-thresholds.begin()];
        }
        for(int p=0;p<2;++p)for(int seg=0;seg<3;++seg) {
            auto clock=stream(phase,id,8+8*seg+4*p);
            const int span=horizon[seg]-(seg?horizon[seg-1]:0);
            attempts[p][seg]=std::poisson_distribution<int>(double(span)*g.mobile.size())(clock);
        }
    }
    void chain(bool plus,int last) {
        auto& state=plus?positive:negative;
        std::fill(state.begin(),state.end(),plus?all:0);
        const int side=g.side,plane=side*side;
        for(int seg=last;seg>=0;--seg) {
            int role=8+8*seg+4*int(plus);
            auto sites=stream(phase,id,role+1),choices=stream(phase,id,role+2);
            const int n=attempts[plus][seg];
            for(int step=0;step<n;++step) {
                if((step&1048575)==0) check_budget();
                int i=g.mobile[sites.site(static_cast<unsigned>(g.mobile.size()))];
                decisions.apply(state,i,side,plane,field[i],choices(),plus);
            }
        }
    }
    Classes classify() {
        available.clear();
        for(unsigned e=0;e<g.edges.size();++e) {
            auto [i,j]=g.edges[e];
            Bits active=positive[i]&~negative[i]&positive[j]&~negative[j]&edge_mask[e];
            if(active)available.push_back({i,j,int(active)});
        }
        Classes out;
        for(int lane=0;lane<lanes;++lane) {
            Bits bit=1U<<lane;detector.clear();
            for(auto ij:available) if(unsigned(ij[2])&bit)detector.edge(ij[0],ij[1]);
            int c=detector.classify(g.wall);
            if(c>=archived::core::one_only)out.contact|=bit;
            if(c==archived::core::two_arms)out.two|=bit;
        }
        for(int j=0;j<cells;++j) if(out.lane(j)>out.lane(wide))throw std::logic_error("parent lost cell");
        if(out.lane(nominal)>out.lane(nominal_bound))throw std::logic_error("nominal bound failed");
        if(endpoint(0)<=archived::beta && archived::beta<=endpoint(cells)) {
            int nominal_cell=0;
            while(endpoint(nominal_cell+1)<archived::beta)++nominal_cell;
            if(out.lane(nominal_bound)>out.lane(nominal_cell))
                throw std::logic_error("mesh lost nominal chain");
        }
        return out;
    }
    Record sample(int index,bool force_terminal=false,bool scheduled_diagnostic=true,Bits target=mesh) {
        Record row;row.id=index;row.diagnostic=scheduled_diagnostic&&(index/shards)%8==0;
        try {
            check_budget();prepare(index);
            for(int p=0;p<2;++p)for(int n:attempts[p])row.counts[p]+=n;
            for(int j=0;j<3;++j) {
                if(j==1 && (row.diagnostic || force_terminal))continue;
                chain(true,j);chain(false,j);
                Classes result=classify();
                if(row.last>=0 && ((result.contact&~row.final.contact)||(result.two&~row.final.two)))
                    throw std::logic_error("earlier initial time enlarged a final graph class");
                row.last=j;++row.passes;row.final=result;
                if(j==0)row.early=result;
                if(!(row.final.two&target) && !row.diagnostic && !force_terminal)break;
            }
        } catch(const Budget&) {
            row.censored=1;
            if(row.last<0)row.final={all,all};
        }
        return row;
    }
};

void audit() {
    archived::core::check();
    Workspace small(0,2,{1,3,7},phase_audit);
    auto rng=stream(phase_audit,0,90);
    for(bool plus:{false,true}) {
        std::vector<Bits> packed(small.g.n,plus?all:0);
        std::array<archived::Spins,lanes> scalar;
        for(auto& s:scalar)s.assign(small.g.n,plus);
        std::vector<double> h(small.g.n);
        for(auto& f:h)f=2*rng.unit()-1;
        for(int m=0;m<80000;++m) {
            int i=small.g.mobile[rng.site(small.g.mobile.size())];U64 mark=rng();
            double u=double(mark>>11)*step53;
            small.decisions.apply(packed,i,small.g.side,small.g.side*small.g.side,h[i],mark,plus);
            for(int lane=0;lane<lanes;++lane) {
                auto& s=scalar[lane];int k=archived::core::neighbours(s,i,small.g.side,small.g.side*small.g.side);
                int sum=2*k-6;double b=coefficient(lane,sum,plus),x=h[i]+b*sum;
                if(lane!=nominal)x+=plus?guard:-guard;
                s[i]=u+((lane!=nominal&&!plus)?step53:0)<archived::core::heat(x);
                if(s[i]!=((packed[i]>>lane)&1U))throw std::logic_error("packed versus direct scalar update");
            }
        }
    }
    for(int j=0;j<24;++j) {
        auto lazy=small.sample(j),full=small.sample(j,true);
        if((lazy.final.two&mesh)!=(full.final.two&mesh) ||
           (lazy.final.lane(nominal)==2 && full.final.lane(nominal)!=2))
            throw std::logic_error("adaptive versus full terminal mesh");
    }
    for(int j=0;j<12;++j) {
        half_mesh=-1;small.decisions=Decisions();auto parent=small.sample(j,true);
        for(int half:{1,0}) {
            half_mesh=half;small.decisions=Decisions();auto child=small.sample(j,true);
            if(parent.final.lane(nominal)!=child.final.lane(nominal))
                throw std::logic_error("replayed nominal marks differed");
            for(int k=0;k<cells;++k)if(child.final.lane(k)>parent.final.lane(half*8+k/2))
                throw std::logic_error("refined terminal graph exceeded its parent");
        }
    }
    half_mesh=-1;
    small.end_cpu=0;
    auto censored=small.sample(81);
    if(!censored.censored || censored.last!=-1 || censored.final.two!=all || censored.final.contact!=all)
        throw std::logic_error("unstarted budget-censored trial must charge every event");
    Grid g(12,36);
    if(g.n!=389017 || g.mobile.size()!=357911 ||
       std::count(g.core.begin(),g.core.end(),1)!=15625)throw std::logic_error("cube geometry");
    std::cout<<"radius12_geometry="<<g.n<<','<<g.mobile.size()<<",15625,"<<g.edges.size()
             <<"\nscalar 19-lane updates, backward nesting, adaptive double-arm and full history passed\n";
}

void run(bool timing,int count,int shard,const std::string& file) {
    if(count%32 || shard<0 || shard>=shards)throw std::runtime_error("invalid shard design");
    std::ofstream out;
    if(!timing) {
        if(std::ifstream(file).good())throw std::runtime_error("output exists");
        out.open(file);if(!out)throw std::runtime_error("cannot open output");
        out<<"sample,diagnostic,last_stage,censored,passes,early_contact,early_two,last_contact,last_two,"
             "attempts_minus_1152,attempts_plus_1152\n";
    }
    const auto start=std::clock();
    const auto wall=std::chrono::steady_clock::now();
    Workspace w(12,36,ages,timing?phase_timing:phase_production);
    if(!timing)w.end_cpu=double(start)/CLOCKS_PER_SEC+3200;
    for(int j=shard;j<count;j+=shards) {
        auto z=w.sample(j);
        if(!timing) {
            out<<j<<','<<z.diagnostic<<','<<z.last<<','<<z.censored<<','<<z.passes<<','
               <<z.early.contact<<','<<z.early.two<<','<<z.final.contact<<','<<z.final.two
               <<','<<z.counts[0]<<','<<z.counts[1]<<'\n';
            if((j/shards+1)%8==0 || j+shards>=count) {
                out.flush();if(!out)throw std::runtime_error("raw write failed");
                std::cerr<<"shard "<<shard<<" completed "<<j/shards+1<<'/'<<count/shards
                         <<" CPU_seconds "<<(std::clock()-start)/double(CLOCKS_PER_SEC)<<'\n';
            }
        }
    }
    std::cout<<(timing?"blind":"production")<<"_shard,"<<shard<<",pairs,"<<count/shards
             <<",cpu_seconds,"<<std::setprecision(10)<<(std::clock()-start)/double(CLOCKS_PER_SEC)
             <<",wall_seconds,"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-wall).count()<<'\n';
}

void refine(const std::string& schedule,const std::string& destination,double seconds) {
    if(seconds<0 || seconds>13680 || std::ifstream(destination).good())
        throw std::runtime_error("invalid refinement budget or existing destination");
    std::ifstream in(schedule);std::ofstream out(destination);
    if(!in || !out)throw std::runtime_error("cannot open refinement files");
    out<<"sample,half,completed,last_stage,fine_double\n";
    const auto cpu=std::clock();
    Workspace w(12,36,ages,phase_production);
    w.end_cpu=double(cpu)/CLOCKS_PER_SEC+seconds;
    int sample,half,parents;
    while(in>>sample>>half>>parents) {
        if(sample<0 || sample>=640 || half<0 || half>1 || parents<=0 || parents>=256)
            throw std::runtime_error("bad refinement schedule");
        if(double(std::clock())/CLOCKS_PER_SEC>=w.end_cpu)break;
        if(half_mesh!=half){half_mesh=half;w.decisions=Decisions();}
        Bits target=0;
        for(int p=0;p<8;++p)if(parents&(1<<p))target|=3U<<(2*p);
        auto z=w.sample(sample,false,false,target);
        out<<sample<<','<<half<<','<<!z.censored<<','<<z.last<<','<<(z.final.two&target)<<'\n';
        out.flush();if(!out)throw std::runtime_error("refinement write failed");
        if(z.censored)break;
    }
    std::cout<<"refinement_cpu_seconds,"<<std::setprecision(10)
             <<(std::clock()-cpu)/double(CLOCKS_PER_SEC)<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        if(argc==2 && std::string(argv[1])=="check"){twelve::audit();return 0;}
        if(argc==3 && std::string(argv[1])=="timing"){twelve::run(true,32,std::stoi(argv[2]),"");return 0;}
        if(argc==5 && std::string(argv[1])=="run"){
            int n=std::stoi(argv[2]);if(n<64||n>1152||n%64)throw std::runtime_error("invalid N");
            twelve::run(false,n,std::stoi(argv[3]),argv[4]);return 0;
        }
        if(argc==5 && std::string(argv[1])=="refine") {
            twelve::refine(argv[2],argv[3],std::stod(argv[4]));return 0;
        }
        std::cerr<<"usage: core-arm-twelve check | timing SHARD | run N SHARD NEW_CSV | "
                   "refine SCHEDULE NEW_CSV CPU_SECONDS\n";return 2;
    } catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
