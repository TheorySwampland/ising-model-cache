// Physical FK color variance and actual spin increments in a persistent Gaussian field.
#if defined(__GNUC__)
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#define main archived_color_probe_main
#include "screen-moment.cpp"
#undef main
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif
#include <sys/resource.h>

namespace clock_probe {
constexpr int variants=13, max_lag=64, thin=8;
constexpr std::array<int,7> lags={1,2,4,8,16,32,64};
using Field=std::array<double,variants>;
struct Site {int vertex; double a; Field h;};
struct Mark {int root; double a=0; Field h{};};
struct Moment {double w=0,m=0,q=0,d=0,uncolored=0;};
struct Draw {double spin=0; std::array<Moment,variants> moment{};};

struct Sampler {
    FKSampler fk;
    const std::vector<Site>& sites;
    const Field& scale;
    std::vector<Mark> marks;
    std::vector<int> position;
    Sampler(const Lattice& g,const std::vector<Site>& source,const Field& magnification,uint64_t seed,int initial)
        :fk(g,beta,seed),sites(source),scale(magnification),position(g.point.size(),-1) {
        std::fill(fk.spin.begin(),fk.spin.end(),initial);
        marks.reserve(source.size());
    }
    Draw step(int nv) {
        fk.d.clear();
        for (auto [i,j]:fk.g.edge)
            if (fk.spin[i]==fk.spin[j] && fk.rng.unit()<fk.p) fk.d.join(i,j);
        for (const auto& mark:marks) position[mark.root]=-1;
        marks.clear();
        for (const auto& site:sites) {
            int root=fk.d.root(site.vertex),&id=position[root];
            if (id<0) {id=static_cast<int>(marks.size()); marks.push_back({root});}
            auto& mark=marks[id];
            mark.a+=site.a;
            for (int v=0;v<nv;++v) mark.h[v]+=site.h[v];
        }
        Draw out;
        for (int v=0;v<nv;++v) out.moment[v].w=1;
        for (const auto& mark:marks) {
            double p=(1+std::tanh(mark.h[0]))/2;
            fk.color[mark.root]=fk.rng.unit()<p;
            out.spin+=mark.a*(fk.color[mark.root] ? 1 : -1);
            for (int v=0;v<nv;++v) {
                auto& z=out.moment[v];
                double pv=p;
                if (v) {
                    // Ratio of coshes, with mark.h[v] the change in the cluster field.
                    double diff=mark.h[v],plus=std::exp(diff),minus=std::exp(-diff);
                    double rel=p*plus+(1-p)*minus;
                    z.w*=rel;
                    pv=p*plus/rel;
                }
                double a=mark.a*scale[v];
                z.m+=a*(2*pv-1);
                z.d+=4*a*a*pv*(1-pv);
                z.uncolored+=a*a;
            }
        }
        for (int i=0;i<static_cast<int>(fk.spin.size());++i)
            if (fk.d.p[i]<0 && position[i]<0) fk.color[i]=fk.rng.bit();
        for (int i=0;i<static_cast<int>(fk.spin.size());++i) fk.spin[i]=fk.color[fk.d.root(i)];
        for (int v=0;v<nv;++v) out.moment[v].q=out.moment[v].m*out.moment[v].m+out.moment[v].d;
        return out;
    }
};

void add(Moment& z,const Moment& x) {
    z.w+=x.w; z.m+=x.w*x.m; z.q+=x.w*x.q; z.d+=x.w*x.d; z.uncolored+=x.w*x.uncolored;
}

void print(int c,int block,int variant,int n,const Moment& z,const std::array<double,7>& inc) {
    if (!(std::isfinite(z.w) && z.w>0)) throw std::runtime_error("invalid thermal weight");
    std::cout<<c<<','<<block<<','<<variant<<','<<n<<','<<z.w/n<<','<<z.m/n<<','<<z.q/n<<','<<z.d/n<<','<<z.uncolored/n;
    for (double q:inc) {std::cout<<','; if (!variant) std::cout<<q/n;}
    std::cout<<'\n';
}
}

int main(int argc,char** argv) {
    using namespace clock_probe;
    try {
        if (argc!=8) throw std::invalid_argument("R t seed burn blocks draws cpu_limit");
        const int R=std::stoi(argv[1]),burn=std::stoi(argv[4]),blocks=std::stoi(argv[5]),draws=std::stoi(argv[6]);
        const double t=std::stod(argv[2]);
        const uint64_t seed=std::stoull(argv[3]);
        rlim_t limit=std::stoul(argv[7]);
        rlimit cap{limit,limit};
        if (setrlimit(RLIMIT_CPU,&cap)!=0) throw std::runtime_error("cannot enforce CPU budget");
        if (R<0 || t<0 || burn<0 || blocks<1 || draws<=0 || draws%thin) throw std::invalid_argument("bad schedule");
        auto graph=R ? Lattice(R,0,0) : square();
        Probe probe(graph,R);
        const int nv=static_cast<int>(probe.variances.size());
        if (nv>variants) throw std::invalid_argument("too many calibrations");
        Field scale{};
        for (int v=0;v<nv;++v) scale[v]=std::sqrt(probe.variances[0]/probe.variances[v]);
        std::vector<clock_probe::Site> sites;
        for (auto vertex:probe.sites) {
            double g;
            if (!(std::cin>>g) || !std::isfinite(g)) throw std::runtime_error("missing field");
            const auto& orbit=probe.orbits[vertex.orbit];
            clock_probe::Site s{vertex.u,orbit.b/std::sqrt(probe.variances[0]),{}};
            s.h[0]=std::sqrt(t*orbit.weights[0])*g;
            for (int v=1;v<nv;++v) s.h[v]=std::sqrt(t*orbit.weights[v])*g-s.h[0];
            sites.push_back(s);
        }
        std::cout<<std::setprecision(17);
        for (int c=0;c<4;++c) {
            Sampler chain(graph,sites,scale,mix(seed+c),c%2==0);
            for (int s=0;s<burn;++s) chain.step(1);
            std::array<double,max_lag> history{};
            for (auto& y:history) y=chain.step(1).spin;
            int step=0;
            std::array<Moment,variants> alt{};
            for (int b=0;b<blocks;++b) {
                Moment sum;
                std::array<double,7> inc{};
                for (int j=0;j<draws;++j,++step) {
                    bool sparse=(step%thin==0);
                    auto out=chain.step(sparse ? nv : 1);
                    add(sum,out.moment[0]);
                    if (sparse) for (int v=1;v<nv;++v) add(alt[v],out.moment[v]);
                    for (size_t k=0;k<lags.size();++k) {
                        double change=out.spin-history[(step+max_lag-lags[k])%max_lag];
                        inc[k]+=.5*change*change;
                    }
                    history[step%max_lag]=out.spin;
                }
                print(c,b,0,draws,sum,inc);
            }
            for (int v=1;v<nv;++v) print(c,-1,v,blocks*draws/thin,alt[v],{});
        }
    } catch (const std::exception& err) {std::cerr<<err.what()<<'\n'; return 1;}
    return 0;
}
