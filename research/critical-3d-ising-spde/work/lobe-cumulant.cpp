// Fixed-field conditional color moments for the labelled legs (Y,Y,left,right).
#if defined(__GNUC__)
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#define main archived_lobe_screen_main
#include "screen-moment.cpp"
#undef main
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif

namespace lobe {
constexpr int max_variants=13, entries=11;
using Values=std::array<double,max_variants>;
using Moments=std::array<double,entries>;
enum Index {Y,L,R,YY,YL,YR,LR,YYL,YYR,YLR,YYLR};
constexpr std::array<int,entries> degree={1,1,1,2,2,2,2,3,3,3,4};
struct SiteField {int site,side; double b; Values h{};};
struct Component {int root; double left=0,right=0; Values h{};};
struct Sum {
    double w=0,w2=0;
    Moments raw{};
    void add(const Sum& s) {
        w+=s.w; w2+=s.w2;
        for (int j=0;j<entries;++j) raw[j]+=s.raw[j];
    }
};

struct Environment {
    int variants;
    std::vector<SiteField> sites;
    Values left{},right{};
    std::array<Moments,max_variants> scale{};
    Environment(const Probe& probe,bool four_cycle):variants(static_cast<int>(probe.variances.size())) {
        if (variants>max_variants) throw std::invalid_argument("too many calibration variants");
        for (int v=0;v<variants;++v) for (int j=0;j<entries;++j)
            scale[v][j]=std::pow(probe.variances[v],-.5*degree[j]);
        for (auto [vertex,orbit,side]:probe.sites) {
            double g;
            if (!(std::cin>>g) || !std::isfinite(g)) throw std::invalid_argument("missing field");
            const auto& o=probe.orbits[orbit];
            SiteField site{vertex,four_cycle ? static_cast<int>(vertex>=2) : side,o.b};
            double base=std::sqrt(o.weights[0]);
            site.h[0]=base*g;
            for (int v=0;v<variants;++v) {
                double w=std::sqrt(o.weights[v]);
                (site.side ? right[v] : left[v])+=o.b*scale[v][Y]*g/w;
                if (v) site.h[v]=(w-base)*g;
            }
            sites.push_back(site);
        }
    }
};

void cluster_cumulants(Moments& z,double l,double r,double p) {
    double y=l+r,s=2*p-1, c2=4*p*(1-p), c3=-2*s*c2, c4=(6*s*s-2)*c2;
    double yy=y*y,yl=y*l,yr=y*r,lr=l*r;
    z[Y]+=s*y; z[L]+=s*l; z[R]+=s*r;
    z[YY]+=c2*yy; z[YL]+=c2*yl; z[YR]+=c2*yr; z[LR]+=c2*lr;
    z[YYL]+=c3*yy*l; z[YYR]+=c3*yy*r; z[YLR]+=c3*y*lr;
    z[YYLR]+=c4*yy*lr;
}

Moments raw_moments(const Moments& z) {
    double y=z[Y],l=z[L],r=z[R],yy=y*y;
    return {y,l,r,yy+z[YY],y*l+z[YL],y*r+z[YR],l*r+z[LR],
            yy*l+z[YY]*l+2*z[YL]*y+z[YYL],yy*r+z[YY]*r+2*z[YR]*y+z[YYR],
            y*l*r+z[YL]*r+z[YR]*l+z[LR]*y+z[YLR],
            yy*l*r+z[YY]*l*r+2*z[YL]*y*r+2*z[YR]*y*l+z[LR]*yy
            +z[YY]*z[LR]+2*z[YL]*z[YR]+z[YYL]*r+z[YYR]*l+2*z[YLR]*y+z[YYLR]};
}

class Chain {
    FKSampler fk;
    const Environment& env;
    std::vector<int> lookup;
    std::vector<Component> marked;
public:
    Chain(const Lattice& g,const Environment& e,uint64_t seed,int initial)
        :fk(g,beta,seed),env(e),lookup(g.point.size(),-1) {
        marked.reserve(e.sites.size());
        std::fill(fk.spin.begin(),fk.spin.end(),initial);
    }
    void sweep(std::vector<Sum>* out=nullptr) {
        fk.d.clear();
        for (auto [i,j]:fk.g.edge)
            if (fk.spin[i]==fk.spin[j] && fk.rng.unit()<fk.p) fk.d.join(i,j);
        for (const auto& c:marked) lookup[c.root]=-1;
        marked.clear();
        int variants=out ? env.variants : 1;
        for (const auto& site:env.sites) {
            int root=fk.d.root(site.site),&pos=lookup[root];
            if (pos<0) {pos=static_cast<int>(marked.size()); marked.push_back({root});}
            auto& c=marked[pos];
            (site.side ? c.right : c.left)+=site.b;
            for (int v=0;v<variants;++v) c.h[v]+=site.h[v];
        }
        Values weight{}; weight.fill(1.);
        std::array<Moments,max_variants> cumul{};
        for (const auto& c:marked) {
            double plus=(1+std::tanh(c.h[0]))/2;
            fk.color[c.root]=fk.rng.unit()<plus;
            if (!out) continue;
            for (int v=0;v<variants;++v) {
                double p=plus;
                if (v) {
                    double w=std::expm1(2*c.h[v]),density=1+plus*w;
                    weight[v]*=density;
                    p=plus*(1+w)/density;
                }
                cluster_cumulants(cumul[v],c.left,c.right,p);
            }
        }
        for (int i=0;i<static_cast<int>(fk.spin.size());++i)
            if (fk.d.p[i]<0 && lookup[i]<0) fk.color[i]=fk.rng.bit();
        for (int i=0;i<static_cast<int>(fk.spin.size());++i) fk.spin[i]=fk.color[fk.d.root(i)];
        if (!out) return;
        for (int v=0;v<variants;++v) {
            auto raw=raw_moments(cumul[v]); auto& total=(*out)[v];
            double w=weight[v]; total.w+=w; total.w2+=w*w;
            for (int j=0;j<entries;++j) total.raw[j]+=w*raw[j]*env.scale[v][j];
        }
    }
};

void print(const Environment& e,const Sum& t,int c,int v,int b,int n) {
    if (!(std::isfinite(t.w) && t.w>0)) throw std::runtime_error("invalid calibration weight");
    std::cout<<c<<','<<v<<','<<b<<','<<e.left[v]<<','<<e.right[v]<<','<<t.w/n<<','<<t.w2/n;
    for (double x:t.raw) std::cout<<','<<x/n;
    std::cout<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        if (argc!=6) throw std::invalid_argument("R seed burn blocks draws");
        int R=std::stoi(argv[1]),burn=std::stoi(argv[3]),blocks=std::stoi(argv[4]),draws=std::stoi(argv[5]);
        if (R<0 || burn<0 || blocks<1 || draws<1) throw std::invalid_argument("invalid schedule");
        uint64_t seed=std::stoull(argv[2]);
        auto g=R==0 ? square() : Lattice(R,0,0);
        Probe p(g,R); lobe::Environment e(p,R==0);
        std::cout<<std::setprecision(17);
        for (int c=0;c<4;++c) {
            lobe::Chain chain(g,e,mix(seed+c),c%2==0);
            for (int n=0;n<burn;++n) chain.sweep();
            std::vector<lobe::Sum> all(e.variants);
            for (int b=0;b<blocks;++b) {
                std::vector<lobe::Sum> one(e.variants);
                for (int n=0;n<draws;++n) chain.sweep(&one);
                lobe::print(e,one[0],c,0,b,draws);
                for (int v=1;v<e.variants;++v) all[v].add(one[v]);
            }
            for (int v=1;v<e.variants;++v) lobe::print(e,all[v],c,v,-1,blocks*draws);
        }
    } catch (const std::exception& err) {std::cerr<<err.what()<<'\n';return 1;}
    return 0;
}
