// Shared-clock, temperature-cell heat-bath enclosures for the radius-six shell.
#define main annular_reference_main
#include "annular-probe.cpp"
#undef main
#include <ctime>

namespace mesh {
using Bits = std::uint32_t;
constexpr int cells=16, radius=6, phase=97, timing_trials=8;
constexpr U64 master_seed=0x6D78B42F91C37AE5ULL;
constexpr Bits full=UINT32_MAX, uniforms=1U<<31;
constexpr double guard=0x1p-43, time_limit=288.0;

double endpoint(int j) { return (21642.0+(22940.0-21642.0)*j/cells)/100000.0; }
Rng stream(int arm,int sample,int role) {
    return Rng(master ^ master_seed ^ (key(phase,radius,arm,sample)|U64(role)));
}
Bits draw(Rng& rng) { return Bits(rng()>>33); }
Bits lower(double p) { return Bits(std::max(0.0,p-guard)*uniforms); }
Bits upper(Bits low) { return std::min(uniforms,low+2U); }
double prob(double h) { return 1.0/(1.0+std::exp(-2.0*h)); }

struct Range { Bits lo,hi; };
using Knot = std::array<Bits,cells+1>;
struct Table {
    std::vector<std::array<Range,7>> range;
    std::vector<std::array<Knot,7>> knots;
    Table(const Graph& g,const std::vector<double>& field):range(g.size()),knots(g.size()) {
        std::array<std::array<double,cells+1>,13> factors;
        for (int s=-6;s<=6;++s) for(int j=0;j<=cells;++j)
            factors[s+6][j]=std::exp(-2.0*s*endpoint(j));
        for (int i:g.mobile) {
            const double fugacity=std::exp(-2*field[i]);
            for (int k=0;k<=g.degree[i];++k) {
                int s=2*k-g.degree[i];
                auto& row=knots[i][k];
                for(int j=0;j<=cells;++j) row[j]=lower(1/(1+fugacity*factors[s+6][j]));
                range[i][k]={std::min(row.front(),row.back()),upper(std::max(row.front(),row.back()))};
            }
        }
    }
    Bits temperature_mask(int i,int k,Bits u) const {
        const auto& row=knots[i][k];
        Bits result=0;
        for (int j=0;j<cells;++j) {
            Bits l=std::min(row[j],row[j+1]), h=upper(std::max(row[j],row[j+1]));
            result|=Bits(u<l)<<(2*j);
            result|=Bits(u<h)<<(2*j+1);
        }
        return result;
    }
};

// Two separately added flags give the lowest and highest possible number
// of positive neighbours across every lane. Six 32-bit payloads sum to <2^35.
U64 encode(Bits spins) {
    return U64(spins)|(U64(spins==full)<<40)|(U64(spins!=0)<<44);
}
struct Counts {
    Bits one,two,four;
    Counts(Bits a,Bits b,Bits c,Bits d,Bits e,Bits f) {
        const Bits ab=a^b,de=d^e;
        const Bits s0=ab^c,c0=(a&b)|(ab&c);
        const Bits s1=de^f,c1=(d&e)|(de&f);
        const Bits carry=s0&s1, partial=c0^c1;
        one=s0^s1; two=partial^carry; four=(c0&c1)|(partial&carry);
    }
    Bits at_least(int k) const {
        switch(k) {
            case 0:return full;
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

struct Envelope {
    std::vector<U64> states;
    Envelope(const Graph& g,bool positive):states(g.size()+1,encode(0xaaaaaaaaU)) {
        states.back()=0;
        for(int i=0;i<g.size();++i) if(g.wall[i]) states[i]=encode(positive?full:0);
    }
    void apply(const Graph& g,const Table& table,int i,Bits u) {
        const auto& near=g.near[i];
        const U64 a=states[near[0]],b=states[near[1]],c=states[near[2]],
                  d=states[near[3]],e=states[near[4]],f=states[near[5]],sum=a+b+c+d+e+f;
        const int first=(sum>>40)&7,last=(sum>>44)&7;
        const auto& range=table.range[i];
        if (u<range[first].lo) { states[i]=encode(full); return; }
        if (u>=range[last].hi) { states[i]=0; return; }
        if (first==last) { states[i]=encode(table.temperature_mask(i,first,u)); return; }
        const Counts count{Bits(a),Bits(b),Bits(c),Bits(d),Bits(e),Bits(f)};
        int k=first;
        while (u>=range[k].hi) ++k;
        Bits state=0;
        for (;k<=last && u>=range[k].lo;++k) {
            if(u<range[k].hi) {
                const Bits exact=count.at_least(k)^count.at_least(k+1);
                state|=exact&table.temperature_mask(i,k,u);
            }
        }
        if(k<=last) state|=count.at_least(k);
        states[i]=encode(state);
    }
    void advance(const Graph& g,const Table& table,int arm,int sample,int role,double time) {
        Rng clock=stream(arm,sample,role),site=stream(arm,sample,role+1),choice=stream(arm,sample,role+2);
        const int n=std::poisson_distribution<int>(time*g.mobile.size())(clock);
        for(int step=0;step<n;++step) {
            int i=g.mobile[site.site(static_cast<unsigned>(g.mobile.size()))];
            apply(g,table,i,draw(choice));
        }
    }
};

struct Events { Bits low=0,high=0; };
Events read(const Graph& g,const Envelope& plus,const Envelope& minus,const std::vector<Bits>& edge) {
    Events out;
    std::array<Spins,4> x;
    for(auto& state:x) state.resize(g.size()+1);
    for(int j=0;j<cells;++j) {
        for(int i=0;i<g.size();++i) {
            x[0][i]=(plus.states[i]>>(2*j))&1U; x[1][i]=(plus.states[i]>>(2*j+1))&1U;
            x[2][i]=(minus.states[i]>>(2*j))&1U; x[3][i]=(minus.states[i]>>(2*j+1))&1U;
            if (x[0][i]>x[1][i] || x[2][i]>x[3][i]) throw std::logic_error("spin enclosure inverted");
        }
        Bits pe_lo=lower(-std::expm1(-4*endpoint(j)));
        Bits pe_hi=upper(lower(-std::expm1(-4*endpoint(j+1))));
        bool l=no_cross(g,x[1],x[2],[&](int i){return edge[i]<pe_hi;});
        bool h=l || no_cross(g,x[0],x[3],[&](int i){return edge[i]<pe_lo;});
        out.low|=Bits(l)<<j; out.high|=Bits(h)<<j;
    }
    return out;
}
Graph shell() {
    auto g=lattice(radius,true);
    if(g.size()!=49322 || g.mobile.size()!=40678) throw std::logic_error("wrong shell");
    return g;
}
Events trial(const Graph& g,int arm,int sample) {
    auto rng=stream(arm,sample,0),edges=stream(arm,sample,7);
    std::normal_distribution<double> normal(0,std::sqrt(8.0/36));
    std::vector<double> h(g.size());
    for(int i:g.mobile) h[i]=normal(rng);
    Table table(g,h);
    Envelope plus(g,true),minus(g,false);
    plus.advance(g,table,arm,sample,1,time_limit); minus.advance(g,table,arm,sample,4,time_limit);
    std::vector<Bits> edge(g.edges.size());
    for(auto& u:edge) u=draw(edges);
    return read(g,plus,minus,edge);
}

void audit() {
    for(int half=0;half<2;++half) {
        std::array<Bits,6> n{};
        for(int lane=0;lane<32;++lane) for(int j=0;j<6;++j)
            n[j]|=Bits(((32*half+lane)>>j)&1) << lane;
        Counts count(n[0],n[1],n[2],n[3],n[4],n[5]);
        for(int k=0;k<=7;++k) for(int lane=0;lane<32;++lane)
            if(((count.at_least(k)>>lane)&1U)!=unsigned(__builtin_popcount(32*half+lane)>=k))
                throw std::logic_error("six-neighbour bit count mismatch");
    }
    Graph g({1,0,0,0,2},{{0,1},{1,2},{2,3},{3,4},{0,2}});
    const std::vector<double> field{0,0.84,-0.41,0.13,0};
    Table table(g,field);
    for(bool plus:{false,true}) {
        Envelope packed(g,plus);
        std::array<Spins,2*cells> scalar;
        std::array<Spins,3*cells> actual;
        for(int lane=0;lane<2*cells;++lane) {
            scalar[lane].resize(g.size()+1);
            for(int i=0;i<g.size();++i) scalar[lane][i]=g.wall[i]?plus:(lane&1);
        }
        for(int lane=0;lane<3*cells;++lane) {
            actual[lane].resize(g.size()+1);
            for(int i=0;i<g.size();++i) actual[lane][i]=g.wall[i]?plus:((lane+i)&1);
        }
        auto rng=stream(31,plus,1);
        for(int step=0;step<14000;++step) {
            const int i=g.mobile[rng.site(g.mobile.size())];
            const auto& n=g.near[i];
            // Include exact integer thresholds and their neighbours.
            int forced_k=rng.site(g.degree[i]+1), forced_j=rng.site(cells+1);
            Bits u=step%2?draw(rng):table.knots[i][forced_k][forced_j]+rng.site(5)-2;
            u=std::min(u,uniforms-1);
            packed.apply(g,table,i,u);
            for(int lane=0;lane<2*cells;++lane) {
                auto& s=scalar[lane];int k=0;
                for(int x:n) k+=s[x];
                auto lo=table.knots[i][k][lane/2],hi=table.knots[i][k][lane/2+1];
                s[i]=u<((lane&1)?upper(std::max(lo,hi)):std::min(lo,hi));
                if(s[i]!=((packed.states[i]>>lane)&1U)) throw std::logic_error("scalar update mismatch");
            }
            for(int lane=0;lane<3*cells;++lane) {
                int j=lane/3; auto& s=actual[lane]; int sum=0;
                for(int x:n) if(x<g.size()) sum+=2*int(s[x])-1;
                const double beta_j=endpoint(j)+(endpoint(j+1)-endpoint(j))*(lane%3)/2;
                s[i]=(u+0.5)/uniforms<prob(field[i]+beta_j*sum);
                if(s[i]<scalar[2*j][i] || s[i]>scalar[2*j+1][i])
                    throw std::logic_error("unrounded physical chain escaped");
            }
        }
    }
    // Exact endpoint, fixed-temperature and all-cell checks on a three-site graph.
    Graph one({1,0,2},{{0,1},{1,2}});
    for(int sample=0;sample<15000;++sample) {
        auto rng=stream(32,sample,0);
        const double h=0.37, retain=std::exp(-0.8);
        Table t(one,{0,h,0}); Envelope pos(one,true),neg(one,false);
        pos.advance(one,t,32,sample,1,0.8); neg.advance(one,t,32,sample,4,0.8);
        std::vector<Bits> edge{draw(rng),draw(rng)};
        const auto outcome=read(one,pos,neg,edge);
        for (int j=0;j<cells;++j) {
            auto bit=[&](const Envelope& x,int lane){return (x.states[1]>>lane)&1U;};
            double el=-std::expm1(-4*endpoint(j)),eh=-std::expm1(-4*endpoint(j+1));
            bool large=std::max(edge[0],edge[1])<upper(lower(eh));
            bool small=std::max(edge[0],edge[1])<lower(el);
            bool l=!(large && bit(pos,2*j+1) && !bit(neg,2*j));
            bool u=!(small && bit(pos,2*j) && !bit(neg,2*j+1));
            if(l!=((outcome.low>>j)&1U) || u!=((outcome.high>>j)&1U))
                throw std::logic_error("exact three-site connectivity mismatch");
            const double ph=double(upper(t.knots[1][2][j+1]))/uniforms;
            const double ml=double(t.knots[1][0][j+1])/uniforms;
            const double pl=double(t.knots[1][2][j])/uniforms;
            const double mh=double(upper(t.knots[1][0][j]))/uniforms;
            const double bh=double(upper(lower(eh)))/uniforms,bl=double(lower(el))/uniforms;
            const double lmean=1-bh*bh*(ph+(1-ph)*retain)*(1-ml+ml*retain);
            const double umean=1-bl*bl*pl*(1-mh)*(1-retain)*(1-retain);
            double mid=(endpoint(j)+endpoint(j+1))/2;
            double exact=std::pow(std::cosh(h),2)/(std::cosh(h+2*mid)*std::cosh(h-2*mid));
            if(exact<lmean || exact>umean) throw std::logic_error("exact equilibrium escaped");
        }
    }
    std::cout<<"passed bit-count, scalar/physical update and exact three-site graph checks for 16 cells\n";
}

void run(bool timing,int n,const std::string& path) {
    std::ofstream out;
    if(!timing) {
        if(std::ifstream(path).good()) throw std::runtime_error("output file exists");
        out.open(path);
        if(!out) throw std::runtime_error("cannot open output");
        out<<"trial,lower_mask,upper_mask\n";
    }
    auto g=shell(); auto start=std::chrono::steady_clock::now(); auto cpu=std::clock();
    for(int j=0;j<n;++j) {
        auto result=trial(g,timing?17:1,j);
        if(!timing) {
            out<<j<<','<<result.low<<','<<result.high<<'\n';
            if((j+1)%32==0 || j+1==n) {
                out.flush();
                if(!out) throw std::runtime_error("write failed");
                std::cerr<<"completed "<<j+1<<"/"<<n<<" CPU_seconds "
                         <<(std::clock()-cpu)/double(CLOCKS_PER_SEC)<<'\n';
            }
        }
    }
    std::cout<<(timing?"blind":"production")<<"_trials,"<<n<<",cpu_seconds,"
             <<std::setprecision(9)<<(std::clock()-cpu)/double(CLOCKS_PER_SEC)<<",wall_seconds,"
             <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        if(argc==2 && std::string(argv[1])=="check") { mesh::audit(); return 0; }
        if(argc==2 && std::string(argv[1])=="timing") { mesh::run(true,mesh::timing_trials,""); return 0; }
        if(argc==4 && std::string(argv[1])=="run") {
            int n=std::stoi(argv[2]); if(n<1 || n>1536 || n%32) throw std::runtime_error("invalid count");
            mesh::run(false,n,argv[3]); return 0;
        }
        std::cerr<<"usage: annular-mesh check | timing | run N NEW_CSV\n";return 2;
    } catch(const std::exception& e) { std::cerr<<e.what()<<'\n';return 1; }
}
