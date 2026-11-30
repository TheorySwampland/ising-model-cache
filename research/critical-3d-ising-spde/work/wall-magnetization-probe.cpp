// Common-clock, continuous-time heat baths with truly fixed exterior spins.
#if defined(__GNUC__)
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#define main archived_wall_source_main
#include "screen-moment.cpp"
#undef main
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif
#include <sys/resource.h>

namespace wall {
using U64=uint64_t;
constexpr U64 ones=0x0101010101010101ULL, low_four=0x01010101ULL;
constexpr U64 extreme=0x0100010001000100ULL, exterior=0x0000010100000101ULL;
constexpr int blocks=8, samples=8;

class Stream {
    U64 state;
public:
    using result_type=U64;
    static constexpr U64 min(){return 0;}
    static constexpr U64 max(){return UINT64_MAX;}
    explicit Stream(U64 s):state(s){}
    U64 operator()(){U64 x=(state+=0x9e3779b97f4a7c15ULL);x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
        x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
    double open(){return (double((*this)()>>12)+.5)*0x1p-52;}
    unsigned site(unsigned n){
        auto p=static_cast<__uint128_t>((*this)())*n;
        if (U64(p)<n) {U64 cutoff=(U64(0)-n)%n;while(U64(p)<cutoff)p=static_cast<__uint128_t>((*this)())*n;}
        return static_cast<unsigned>(p>>64);
    }
};

using Cut=std::array<U64,7>;
Cut cut(double h){
    Cut c{};
    for(int k=0;k<7;++k){long double p=1/(1+std::exp(-2.L*(h+beta*(2*k-6))));
        c[k]=p>=1 ? UINT64_MAX : static_cast<U64>(std::ldexp(p,64));}
    return c;
}
int needed(const Cut& c,U64 u){int p=u>=c[3]?4:0;p+=(u>=c[p+1])*2;return p+(u>=c[p]);}
double sign(U64 s,int lane){return 2.*((s>>(8*lane))&1)-1;}

struct Geometry {
    int n;std::vector<std::array<int,6>> near;
    explicit Geometry(const Lattice& g):n(static_cast<int>(g.point.size())),near(n){
        for(auto& ns:near)ns.fill(n);
        for(auto [a,b]:g.edge){auto& x=near[a];auto& y=near[b];
            *std::find(x.begin(),x.end(),n)=b;*std::find(y.begin(),y.end(),n)=a;}
    }
};

struct Source {int site,orbit;double a,g;};
struct Data {
    int nv;Cut zero=cut(0.);std::vector<Cut> cuts;
    std::vector<int> active;
    std::vector<Source> source,field;
    std::vector<std::vector<double>> change;
    std::vector<double> scale;
    Data(const Lattice& g,const Probe& p,U64 key,bool uniform,double chi,double chi_se)
        :nv(static_cast<int>(p.variances.size())+(uniform?2:0)),cuts(1,zero),active(g.point.size()),
         change(nv,std::vector<double>(p.orbits.size()+1)),scale(nv,1.) {
        std::vector<int> orbit(g.point.size(),-1);
        for(auto v:p.sites)orbit[v.u]=v.orbit;
        for(int v=0;v<int(p.variances.size());++v){
            scale[v]=std::sqrt(p.variances[0]/p.variances[v]);
            if(!uniform)for(int j=0;j<int(p.orbits.size());++j)
                change[v][j]=std::sqrt(p.orbits[j].weights[v])-std::sqrt(p.orbits[j].weights[0]);
        }
        int extra=static_cast<int>(p.orbits.size());
        if(uniform){change[nv-2][extra]=1/std::sqrt(chi-chi_se)-1/std::sqrt(chi);
            change[nv-1][extra]=1/std::sqrt(chi+chi_se)-1/std::sqrt(chi);}
        Stream rng(key);double spare=0;
        for(int i=0;i<int(orbit.size());++i){
            double z;
            if(i%2)z=spare;
            else {double r=std::sqrt(-2*std::log(rng.open())),angle=6.2831853071795864769*rng.open();
                z=r*std::cos(angle);spare=r*std::sin(angle);}
            int j=orbit[i];
            if(j>=0)source.push_back({i,j,p.orbits[j].b/std::sqrt(p.variances[0]),z});
            if(j<0 && !uniform)continue;
            double h=(uniform ? 1/std::sqrt(chi) : std::sqrt(p.orbits[j].weights[0]))*z;
            active[i]=static_cast<int>(cuts.size());cuts.push_back(cut(h));
            field.push_back({i,uniform ? extra : j,0,z});
        }
    }
};

struct Chain {
    const Geometry& g;const Data& d;std::vector<U64> state;U64 seed;
    Chain(const Geometry& graph,const Data& input,U64 s):g(graph),d(input),state(graph.n+1),seed(s){reset();}
    void reset(){std::fill(state.begin(),state.end()-1,extreme);state.back()=exterior;}
    void step(int segment,int sub,double dt){
        // Negative segment numbers are deliberately reproducible when the CFTP horizon doubles.
        U64 id=U64(int64_t(segment))*16+unsigned(sub);
        Stream rng(mix(seed^mix(id)));
        int total=std::poisson_distribution<int>(dt*g.n)(rng);
        for(int j=0;j<total;++j){
            int i=rng.site(g.n);U64 u=rng();const auto& ns=g.near[i];
            U64 count=state[ns[0]]+state[ns[1]]+state[ns[2]]+state[ns[3]]+state[ns[4]]+state[ns[5]];
            int a=needed(d.zero,u),k=d.active[i],b=k?needed(d.cuts[k],u):a;
            U64 offsets=U64(128-a)*low_four+((U64(128-b)*low_four)<<32);
            state[i]=((count+offsets)>>7)&ones;
        }
    }
    bool coupled()const{
        for(int i=0;i<g.n;++i)if((state[i]^(state[i]>>8))&0x0001000100010001ULL)return false;
        return true;
    }
    std::array<double,8> y()const{
        std::array<double,8> m{};
        for(auto x:d.source)for(int l=0;l<8;++l)m[l]+=x.a*sign(state[x.site],l);
        return m;
    }
};

struct Row {double zero=0,base=0,width0=0,width1=0,rp=0,rm=0,wp=0,wm=0,wp2=0,wm2=0;};
void observe(const Chain& c,std::vector<Row>& sums){
    auto a=c.y();const auto& d=c.d;
    auto avg=[&](int i){return (a[i]+a[i+1])/2;};
    double zero=(avg(0)-avg(2))/2,base=(avg(4)-avg(6))/2;
    double width0=(a[1]-a[0]+a[3]-a[2])/2,width1=(a[5]-a[4]+a[7]-a[6])/2;
    std::vector<double> qp(d.change[0].size()),qm(qp.size());
    for(auto x:d.field){qp[x.orbit]+=x.g*sign(c.state[x.site],5);qm[x.orbit]+=x.g*sign(c.state[x.site],7);}
    for(int v=0;v<d.nv;++v){
        double hp=std::inner_product(qp.begin(),qp.end(),d.change[v].begin(),0.);
        double hm=std::inner_product(qm.begin(),qm.end(),d.change[v].begin(),0.);
        double wp=std::exp(hp),wm=std::exp(hm),s=d.scale[v];auto& z=sums[v];
        z.zero+=zero*s;z.base+=base*s;z.width0+=width0*s;z.width1+=width1*s;
        z.rp+=wp*a[5]*s;z.rm+=wm*a[7]*s;z.wp+=wp;z.wm+=wm;z.wp2+=wp*wp;z.wm2+=wm*wm;
    }
}
void flat_observe(const Chain& c,double chi,double chi_se,std::array<Row,3>& sums){
    // A supplementary readout of exactly the same spin paths, in full-wall-gain units.
    std::array<double,8> counts{};double gp=0,gm=0;
    for(const auto& x:c.d.field){U64 state=c.state[x.site];
        for(int l=0;l<8;++l)counts[l]+=sign(state,l);
        gp+=x.g*sign(state,5);gm+=x.g*sign(state,7);
    }
    for(int v=0;v<3;++v){
        double K=chi+(v==1 ? -chi_se : (v==2 ? chi_se : 0.));
        double normal=1/std::sqrt(c.g.n*K),delta=1/std::sqrt(K)-1/std::sqrt(chi);
        double wp=std::exp(delta*gp),wm=std::exp(delta*gm);auto& z=sums[v];
        z.zero+=(counts[0]+counts[1]-counts[2]-counts[3])*normal/2;
        z.base+=(counts[4]+counts[5]-counts[6]-counts[7])*normal/2;
        z.width0+=(counts[1]-counts[0]+counts[3]-counts[2])*normal;
        z.width1+=(counts[5]-counts[4]+counts[7]-counts[6])*normal;
        z.rp+=wp*counts[5]*normal;z.rm+=wm*counts[7]*normal;
        z.wp+=wp;z.wm+=wm;z.wp2+=wp*wp;z.wm2+=wm*wm;
    }
}
void flat_snapshot(const Chain& c,int orbits){
    constexpr std::array<int,4> lanes={1,3,5,7};std::array<int,4> total{};
    std::vector<std::array<int,4>> marks(orbits);
    for(int i=0;i<c.g.n;++i)for(int l=0;l<4;++l)total[l]+=int(sign(c.state[i],lanes[l]));
    for(const auto& s:c.d.source)for(int l=0;l<4;++l)marks[s.orbit][l]+=int(sign(c.state[s.site],lanes[l]));
    std::cout<<"spin-count,"<<orbits;
    for(int val:total)std::cout<<','<<val;
    for(const auto& orbit:marks)for(int val:orbit)std::cout<<','<<val;
    std::cout<<'\n';
}
void print(const Row& z,int b,int v,int horizon,bool full){
    std::cout<<b<<','<<v<<','<<horizon<<','<<full;
    for(double q:{z.zero,z.base,z.width0,z.width1,z.rp,z.rm,z.wp,z.wm,z.wp2,z.wm2})std::cout<<','<<q/samples;
    std::cout<<'\n';
}
}

int main(int argc,char** argv){
    using namespace wall;
    try{
        if(argc!=10)throw std::invalid_argument("R shape field_seed heat_seed chi chi_se base_horizon max_horizon cpu");
        int R=std::stoi(argv[1]),base=std::stoi(argv[7]),cap=std::stoi(argv[8]);
        std::string shape=argv[2];bool flat=shape=="uniform-flat",uniform=flat || shape=="uniform";
        if(!uniform && shape!="taper")throw std::invalid_argument("unknown field profile");
        U64 field=std::stoull(argv[3]),heat=std::stoull(argv[4]);
        rlim_t seconds=std::stoul(argv[9]);rlimit limit{seconds,seconds};
        if(setrlimit(RLIMIT_CPU,&limit)!=0)throw std::runtime_error("CPU ceiling failed");
        auto graph=R ? Lattice(R,0,0) : square();Geometry geo(graph);Probe p(graph,R);
        const double chi=std::stod(argv[5]),chi_se=std::stod(argv[6]);
        Data data(graph,p,field,uniform,chi,chi_se);
        Chain chain(geo,data,heat);
        double unit=R ? R*R/8. : .5;int horizon=base;bool full=false;
        std::cout<<std::setprecision(17);
        for(;;){
            chain.reset();
            for(int j=-horizon;j<0;++j){
                chain.step(j,0,unit);
                if(horizon==base){int elapsed=j+horizon+1;
                    if(elapsed==1 || elapsed==2 || elapsed==4 || elapsed==8){
                        auto a=chain.y();std::cout<<"time,"<<elapsed;
                        for(double y:a)std::cout<<','<<y;std::cout<<'\n';}}
            }
            full=chain.coupled();if(full || (!flat && horizon>=cap))break;
            if(horizon>std::numeric_limits<int>::max()/2)throw std::runtime_error("CFTP history too long");
            horizon=flat ? 2*horizon : std::min(2*horizon,cap);
        }
        if(flat){if(!full)throw std::runtime_error("flat snapshot needs a coalesced original history");
            flat_snapshot(chain,static_cast<int>(p.orbits.size()));}
        for(int b=0;b<blocks;++b){std::vector<Row> sums(data.nv);std::array<Row,3> extra{};
            for(int s=0;s<samples;++s){chain.step(b,s,unit/samples);observe(chain,sums);if(flat)flat_observe(chain,chi,chi_se,extra);}
            for(int v=0;v<data.nv;++v)print(sums[v],b,v,horizon,full);
            if(flat)for(int v=0;v<3;++v){std::cout<<"flat,";print(extra[v],b,v,horizon,full);}
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
    return 0;
}
