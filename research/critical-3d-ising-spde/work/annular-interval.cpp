// A single fixed design. Reuse the physical shell, clocks and connectivity from the earlier experiment.
#define main annular_reference_main
#include "annular-probe.cpp"
#undef main
#include <ctime>

namespace interval {
constexpr int radius=4, trials=3072, phase=49;
constexpr int next_radius=6, next_trials=1536;
constexpr double lower_beta=0.21642, upper_beta=0.22940, fixed_beta=0.221654626;
constexpr double guard=0x1p-43;
constexpr std::uint32_t all_up=0x01010101U, mobile_start=0x01010000U;

double probability(double field) { return 1/(1+std::exp(-2*field)); }

struct SiteTable {
    std::array<double,7> low{}, fixed{}, high{};
};
using Tables=std::vector<SiteTable>;

Tables make_tables(const Graph& g,const std::vector<double>& h) {
    Tables result(g.size());
    for (int i:g.mobile) for (int k=0;k<=g.degree[i];++k) {
        int neighbors=2*k-g.degree[i];
        double a=lower_beta*neighbors,b=upper_beta*neighbors;
        auto& t=result[i];
        t.low[k]=std::max(0.0,probability(h[i]+std::min(a,b))-guard);
        t.high[k]=std::min(1.0,probability(h[i]+std::max(a,b))+guard);
        t.fixed[k]=probability(h[i]+fixed_beta*neighbors);
    }
    return result;
}

// Each byte stores one bit. Adding up to six packed neighbors therefore gives
// four separate plus-spin counts without cross-byte carries. In increasing order
// the lanes are interval-low, fixed-low, fixed-high, interval-high.
struct Envelope {
    std::vector<std::uint32_t> spins;
    Rng count,site,choice;
    Envelope(const Graph& g,bool positive,U64 seed)
        :spins(g.size()+1,mobile_start),count(seed),site(seed+1),choice(seed+2) {
        spins.back()=0;
        for (int i=0;i<g.size();++i) if (g.wall[i]) spins[i]=positive?all_up:0;
    }
    void apply(const Graph& g,const Tables& t,int i,double u) {
        const auto& n=g.near[i];
        const std::uint32_t k=spins[n[0]]+spins[n[1]]+spins[n[2]]
                             +spins[n[3]]+spins[n[4]]+spins[n[5]];
        const SiteTable& p=t[i];
        if (u<p.low[k&255U]) {
            spins[i]=all_up;
        } else if (u>=p.high[k>>24]) {
            spins[i]=0;
        } else {
            const unsigned low=u<p.fixed[(k>>8)&255U], high=u<p.fixed[(k>>16)&255U];
            spins[i]=(1U<<24)|(high<<16)|(low<<8);
        }
    }
    void advance(const Graph& g,const Tables& t,double time) {
        const int attempts=std::poisson_distribution<int>(time*g.mobile.size())(count);
        for (int j=0;j<attempts;++j) {
            const int i=g.mobile[site.site(static_cast<unsigned>(g.mobile.size()))];
            apply(g,t,i,choice.unit());
        }
    }
    std::array<Spins,4> unpack(const Graph& g) const {
        std::array<Spins,4> states;
        for (auto& state:states) state.resize(spins.size());
        for (int i=0;i<g.size();++i) {
            for (int j=0;j<4;++j) states[j][i]=(spins[i]>>(8*j))&1U;
            for (int j=0;j<3;++j) {
                if (states[j][i]>states[j+1][i]) throw std::logic_error("spin envelope reversed");
            }
        }
        return states;
    }
};

const std::array<double,3> edge_p{
    -std::expm1(-4*lower_beta)-guard,-std::expm1(-4*fixed_beta),
    -std::expm1(-4*upper_beta)+guard
};

struct Readout {
    std::array<bool,4> no{};
    std::array<int,4> widths{};  // interval plus/minus, fixed plus/minus.
};

Readout read(const Graph& g,const Envelope& pos,const Envelope& neg,Rng& edge) {
    const auto plus=pos.unpack(g),minus=neg.unpack(g);
    // Draw a mark on every edge, independent of which endpoints can transmit.
    std::vector<unsigned char> marks(g.edges.size());
    for (auto& level:marks) {
        const double u=edge.unit();
        level=(u<edge_p[2])+(u<edge_p[1])+(u<edge_p[0]);
    }
    auto event=[&](int plus_lane,int minus_lane,int threshold){
        return no_cross(g,plus[plus_lane],minus[minus_lane],
                        [&](int e){return marks[e]>=threshold;});
    };
    Readout output;
    output.no={event(3,0,1),event(2,1,2),event(1,2,2),event(0,3,3)};
    for (int i:g.mobile) {
        output.widths[0]+=plus[3][i]-plus[0][i];
        output.widths[1]+=minus[3][i]-minus[0][i];
        output.widths[2]+=plus[2][i]-plus[1][i];
        output.widths[3]+=minus[2][i]-minus[1][i];
    }
    for (int j=0;j<3;++j) if (output.no[j]>output.no[j+1])
        throw std::logic_error("nested noncrossing events reversed");
    return output;
}

Graph simulation_shell(int r) {
    Graph g=lattice(r,true);
    auto cube=[](int length){return length*length*length;};
    if (g.size()!=cube(6*r+1)-cube(2*r-1) ||
        int(g.mobile.size())!=cube(6*r-1)-cube(2*r+1))
        throw std::logic_error("wrong shell geometry");
    return g;
}

Readout trial(const Graph& g,int r,int arm,int j) {
    const U64 k=key(phase,r,arm,j);
    Rng field(k),edge(k+7);
    Envelope pos(g,true,k+1),neg(g,false,k+4);
    std::normal_distribution<double> normal(0,std::sqrt(8.0/(r*r)));
    std::vector<double> h(g.size());
    for (int i:g.mobile) h[i]=normal(field);
    const auto tables=make_tables(g,h);
    const double time=8.0*r*r;
    pos.advance(g,tables,time);
    neg.advance(g,tables,time);
    return read(g,pos,neg,edge);
}

void blind_timing() {
    constexpr int r=6, count=12, timing_arm=17;
    const auto g=simulation_shell(r);
    const auto cpu=std::clock();
    const auto wall=std::chrono::steady_clock::now();
    for (int j=0;j<count;++j) (void)trial(g,r,timing_arm,j);
    std::cout<<"blind_trials,"<<count<<",cpu_seconds,"<<std::setprecision(9)
             <<double(std::clock()-cpu)/CLOCKS_PER_SEC<<",wall_seconds,"
             <<std::chrono::duration<double>(std::chrono::steady_clock::now()-wall).count()<<'\n';
}

void simulate(const std::string& destination,int r=radius,int count=trials) {
    const Graph g=simulation_shell(r);
    std::ifstream existing(destination);
    if (existing.good()) throw std::runtime_error("output file exists");
    std::ofstream out(destination);
    if (!out) throw std::runtime_error("cannot open output");
    out<<"trial,interval_lower,fixed_lower,fixed_upper,interval_upper,"
          "interval_width_plus,interval_width_minus,fixed_width_plus,fixed_width_minus\n";
    auto start=std::chrono::steady_clock::now();
    const auto cpu=std::clock();
    for (int j=0;j<count;++j) {
        const auto outcome=trial(g,r,1,j);
        out<<j;
        for (bool v:outcome.no) out<<','<<v;
        for (int v:outcome.widths) out<<','<<v;
        out<<'\n';
        if ((j+1)%64==0 || j+1==count) {
            out.flush();
            std::cerr<<"completed "<<j+1<<'/'<<count<<" trials in "
                     <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
                     <<" wall s, "<<double(std::clock()-cpu)/CLOCKS_PER_SEC<<" CPU s\n";
        }
    }
    if (!out) throw std::runtime_error("output write failed");
}

void audit() {
    // Exhaust all ordered neighbor counts, not just matching counts.
    for (int d=0;d<=6;++d) for (int low=0;low<=d;++low)
      for (int k=low;k<=d;++k) for (int high=k;high<=d;++high)
        for (double h:{-0.73,0.,0.48}) for (double b:{lower_beta,0.219,fixed_beta,0.226,upper_beta}) {
            double x=2*low-d,y=2*high-d;
            double pl=probability(h+std::min(lower_beta*x,upper_beta*x))-guard;
            double ph=probability(h+std::max(lower_beta*y,upper_beta*y))+guard;
            double p=probability(h+b*(2*k-d));
            if (!(pl<=p && p<=ph)) throw std::logic_error("local update not enclosed");
        }
    Graph g({1,0,0,2},{{0,1},{1,2},{2,3}});
    std::vector<double> field{0.,0.84,-0.41,0.};
    const auto t=make_tables(g,field);
    for (bool wall:{false,true}) for (int start=0;start<4;++start)
      for (double b:{lower_beta,0.219,fixed_beta,0.226,upper_beta}) {
        Envelope env(g,wall,key(phase,0,0,start));
        Spins actual(g.size()+1), fixed_lo(g.size()+1),fixed_hi(g.size()+1);
        for (int i=0;i<g.size();++i) {
            actual[i]=g.wall[i]?wall:((start>>(i-1))&1);
            fixed_lo[i]=g.wall[i]?wall:false;
            fixed_hi[i]=g.wall[i]?wall:true;
        }
        Rng uniform(key(phase,0,0,start)+19),sites(key(phase,0,0,start)+20);
        auto scalar=[&](Spins& s,int i,double v,double u) {
            int neighbor=0;
            for (int j:g.near[i]) if (j<g.size()) neighbor+=2*int(s[j])-1;
            s[i]=u<probability(field[i]+v*neighbor);
        };
        for (int j=0;j<5000;++j) {
            int i=g.mobile[sites.site(2)];double u=uniform.unit();
            env.apply(g,t,i,u);scalar(actual,i,b,u);
            scalar(fixed_lo,i,fixed_beta,u);scalar(fixed_hi,i,fixed_beta,u);
            auto array=env.unpack(g);
            if (!(array[0][i]<=actual[i] && actual[i]<=array[3][i]) ||
                array[1]!=fixed_lo || array[2]!=fixed_hi)
                throw std::logic_error("packed updates disagree with original spin heat bath");
        }
    }
    Graph one({1,0,2},{{0,1},{1,2}});
    const double field_h=0.37, time=0.8, retain=std::exp(-time);
    const auto p=make_tables(one,{0.,field_h,0.});
    const auto& row=p[1];
    auto lo=[&](double pp,double pm,double bond_p) {
        return 1-bond_p*bond_p*(pp+(1-pp)*retain)*(1-pm+pm*retain);
    };
    auto hi=[&](double pp,double pm,double bond_p) {
        return 1-bond_p*bond_p*pp*(1-pm)*(1-retain)*(1-retain);
    };
    const std::array<double,4> expected{
        lo(row.high[2],row.low[0],edge_p[2]),lo(row.fixed[2],row.fixed[0],edge_p[1]),
        hi(row.fixed[2],row.fixed[0],edge_p[1]),hi(row.low[2],row.high[0],edge_p[0])
    };
    for (double b:{lower_beta,0.219,fixed_beta,0.226,upper_beta}) {
        const double gate=-std::expm1(-4*b);
        const double stationary=1-gate*gate*probability(field_h+2*b)*
                                             (1-probability(field_h-2*b));
        const double ratio=std::pow(std::cosh(field_h),2)/
                               (std::cosh(field_h+2*b)*std::cosh(field_h-2*b));
        if (std::abs(stationary-ratio)>2e-13 || stationary<expected[0] || stationary>expected[3])
            throw std::logic_error("exact stationary shell ratio falls outside the envelope");
    }
    std::array<int,4> observed{};
    constexpr int check_trials=120000;
    for (int j=0;j<check_trials;++j) {
        U64 k=key(phase,0,2,j);
        Envelope a(one,true,k+1),b(one,false,k+4);
        Rng edge(k+7);
        a.advance(one,p,time);b.advance(one,p,time);
        const auto outcome=read(one,a,b,edge);
        for (int q=0;q<4;++q) observed[q]+=outcome.no[q];
    }
    for (int i=0;i<4;++i) {
        double sd=std::sqrt(expected[i]*(1-expected[i])/check_trials);
        if (std::abs(double(observed[i])/check_trials-expected[i])>6*sd)
            throw std::logic_error("independent Poisson clocks or edge marks failed");
        std::cout<<i<<",expected,"<<std::setprecision(12)<<expected[i]
                 <<",observed,"<<observed[i]<<'/'<<check_trials<<'\n';
    }
    std::cout<<"Ordered threshold, concrete intermediate temperatures, packed spin updates and "
               "two independent heat-bath clocks checked.\n";
}
}

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string(argv[1])=="check") { interval::audit();return 0; }
        if (argc==2 && std::string(argv[1])=="timing6") { interval::blind_timing();return 0; }
        if (argc==3 && std::string(argv[1])=="run") { interval::simulate(argv[2]);return 0; }
        if (argc==3 && std::string(argv[1])=="run6") {
            interval::simulate(argv[2],interval::next_radius,interval::next_trials);return 0;
        }
        std::cerr<<"usage: annular-interval check | timing6 | run NEW_CSV | run6 NEW_CSV\n"; return 2;
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n'; return 1;
    }
}
