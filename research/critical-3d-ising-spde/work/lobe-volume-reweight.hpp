// Measure a second set of physical field strengths on the very same FK bonds.
namespace retune {
using direct::lobe::Environment;
using direct::lobe::Moments;
using direct::lobe::Sum;
using direct::lobe::Values;
constexpr int variants=13;
struct Marked {
    int root;
    double l=0,r=0;
    Values active{},old_delta{};
};

class JointChain {
    FKSampler fk;
    const Environment &active,&old;
    const std::vector<Values>& difference;
    std::vector<int> index;
    std::vector<Marked> marked;

    static double tilted(double plus,double dh,double& weight) {
        double expm=std::expm1(2*dh),den=1+plus*expm;
        weight*=den;
        return plus*(1+expm)/den;
    }
    static Sum transformed(const Environment& env,int v,const Moments& cumul,double weight) {
        Sum s; s.w=weight; s.w2=weight*weight;
        const auto m=direct::lobe::raw_moments(cumul);
        for (int j=0;j<direct::lobe::entries;++j) s.raw[j]=weight*m[j]*env.scale[v][j];
        return s;
    }
public:
    JointChain(const Lattice& g,const Environment& a,const Environment& b,const std::vector<Values>& diff,
               uint64_t seed,int initial)
        :fk(g,direct::beta,seed),active(a),old(b),difference(diff),index(g.point.size(),-1) {
        marked.reserve(a.sites.size());
        std::fill(fk.spin.begin(),fk.spin.end(),initial);
    }
    void sweep(std::vector<Sum>* baseline=nullptr,std::vector<Sum>* target=nullptr,Sum* matched=nullptr) {
        fk.d.clear();
        for (auto [i,j]:fk.g.edge)
            if (fk.spin[i]==fk.spin[j] && fk.rng.unit()<fk.p) fk.d.join(i,j);
        for (const auto& c:marked) index[c.root]=-1;
        marked.clear();
        int count=baseline ? active.variants : 1;
        for (size_t i=0;i<active.sites.size();++i) {
            const auto& m=active.sites[i];
            int root=fk.d.root(m.site),&id=index[root];
            if (id<0) {id=static_cast<int>(marked.size());marked.push_back({root});}
            auto& c=marked[id];
            (m.side ? c.r : c.l)+=m.b;
            for (int v=0;v<count;++v) c.active[v]+=m.h[v];
            if (target) for (int v=0;v<old.variants;++v) c.old_delta[v]+=difference[i][v];
        }
        Values w{},old_w{}; w.fill(1.);old_w.fill(1.);
        std::array<Moments,variants> cumul{},old_cumul{};
        for (const auto& c:marked) {
            const double plus=(1+std::tanh(c.active[0]))/2;
            fk.color[c.root]=fk.rng.unit()<plus;
            if (!baseline) continue;
            for (int v=0;v<count;++v) {
                double p=v ? tilted(plus,c.active[v],w[v]) : plus;
                direct::lobe::cluster_cumulants(cumul[v],c.l,c.r,p);
            }
            if (target) for (int v=0;v<old.variants;++v) {
                double p=tilted(plus,c.old_delta[v],old_w[v]);
                direct::lobe::cluster_cumulants(old_cumul[v],c.l,c.r,p);
            }
        }
        for (int i=0;i<static_cast<int>(fk.spin.size());++i)
            if (fk.d.p[i]<0 && index[i]<0) fk.color[i]=fk.rng.bit();
        for (int i=0;i<static_cast<int>(fk.spin.size());++i) fk.spin[i]=fk.color[fk.d.root(i)];
        if (!baseline) return;
        for (int v=0;v<count;++v) {
            auto s=transformed(active,v,cumul[v],w[v]); (*baseline)[v].add(s);
            if (v==0 && matched) matched->add(s);
        }
        if (target) for (int v=0;v<old.variants;++v)
            (*target)[v].add(transformed(old,v,old_cumul[v],old_w[v]));
    }
};

void emit(const Environment& env,const Sum& s,int chain,int v,int block,int n,int tag) {
    if (!(s.w>0 && std::isfinite(s.w) && std::isfinite(s.w2))) throw std::runtime_error("invalid graph tilt");
    std::cout<<chain<<','<<tag<<','<<block<<','<<env.left[v]<<','<<env.right[v]<<','<<s.w/n<<','<<s.w2/n;
    for (double m:s.raw) std::cout<<','<<m/n;
    std::cout<<'\n';
}

void go(const Lattice& graph,const Environment& active,const Environment& old,uint64_t seed,
        int burn,int blocks,int draws,int thin) {
    if (active.sites.size()!=old.sites.size() || active.variants!=variants || old.variants!=variants ||
        thin<1 || draws%thin) throw std::invalid_argument("incompatible paired measurements");
    std::vector<Values> diff(active.sites.size());
    for (size_t i=0;i<diff.size();++i) {
        const auto& a=active.sites[i];const auto& b=old.sites[i];
        if (a.site!=b.site || a.side!=b.side || std::abs(a.b-b.b)>1e-14) throw std::runtime_error("source mismatch");
        double shift=b.h[0]-a.h[0];
        for (int v=0;v<variants;++v) diff[i][v]=shift+(v ? b.h[v] : 0.);
    }
    for (int c=0;c<4;++c) {
        JointChain chain(graph,active,old,diff,direct::mix(seed+c),c%2==0);
        for (int n=0;n<burn;++n) chain.sweep();
        std::vector<Sum> base_all(variants),old_all(variants);
        for (int b=0;b<blocks;++b) {
            std::vector<Sum> base(variants),fixed(variants); Sum match;
            for (int n=0;n<draws;++n) {
                if ((n+1)%thin==0) chain.sweep(&base,&fixed,&match);
                else chain.sweep(&base);
            }
            emit(active,base[0],c,0,b,draws,0);
            emit(active,match,c,0,b,draws/thin,2*variants);
            emit(old,fixed[0],c,0,b,draws/thin,variants);
            for (int v=1;v<variants;++v) {
                base_all[v].add(base[v]);old_all[v].add(fixed[v]);
            }
        }
        for (int v=1;v<variants;++v) {
            emit(active,base_all[v],c,v,-1,draws*blocks,v);
            emit(old,old_all[v],c,v,-1,draws*blocks/thin,variants+v);
        }
    }
}
}
