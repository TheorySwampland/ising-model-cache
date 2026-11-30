// Single-layer FK sampling in a fixed, mixed-sign Gaussian environment.
#if defined(__GNUC__)
#pragma GCC diagnostic push
// Renaming the archived entry point removes main's implicit return from its declaration.
#pragma GCC diagnostic ignored "-Wreturn-type"
#endif
#define main archived_screen_moment_main
#include "screen-moment.cpp"
#undef main
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif

namespace quenched {
constexpr int max_variants = 13;
constexpr int chains = 4;
using Values = std::array<double,max_variants>;

struct FieldSite { int vertex; double mass; Values h{}; };
struct Cluster { int root; double mass=0; Values h{}; };
struct Total {
    double weight=0, weight2=0, weighted_mean=0, weighted_second=0, mean2=0, second2=0;
    void add(const Total& s) {
        weight += s.weight;
        weight2 += s.weight2;
        weighted_mean += s.weighted_mean;
        weighted_second += s.weighted_second;
        mean2 += s.mean2;
        second2 += s.second2;
    }
};

struct Field {
    int variants;
    std::vector<FieldSite> sites;
    Values projection{}, scale{};
    explicit Field(const Probe& p) : variants(static_cast<int>(p.variances.size())) {
        if (variants > max_variants) throw std::invalid_argument("too many calibration variants");
        for (int v=0; v<variants; ++v) scale[v]=1/std::sqrt(p.variances[v]);
        for (auto [vertex,orbit,side] : p.sites) {
            const auto& o=p.orbits[orbit];
            double g;
            if (!(std::cin>>g) || !std::isfinite(g)) throw std::runtime_error("missing normal field");
            FieldSite site{vertex,o.b};
            site.h[0]=std::sqrt(o.weights[0])*g;
            for (int v=0; v<variants; ++v) {
                double root_w=std::sqrt(o.weights[v]);
                projection[v] += o.b*scale[v]*g/root_w;
                if (v) site.h[v] = (root_w-std::sqrt(o.weights[0]))*g;
            }
            sites.push_back(site);
        }
    }
};

class FieldSampler {
    FKSampler fk;
    const Field& field;
    std::vector<int> lookup;
    std::vector<Cluster> marked;
public:
    FieldSampler(const Lattice& box, const Field& f, uint64_t seed, int initial_spin)
        : fk(box,beta,seed), field(f), lookup(box.point.size(),-1) {
        marked.reserve(f.sites.size());
        if (initial_spin>=0) std::fill(fk.spin.begin(),fk.spin.end(),initial_spin);
    }
    void sweep(std::vector<Total>* totals=nullptr) {
        fk.d.clear();
        for (auto [i,j] : fk.g.edge)
            if (fk.spin[i]==fk.spin[j] && fk.rng.unit()<fk.p) fk.d.join(i,j);
        for (const auto& cluster : marked) lookup[cluster.root]=-1;
        marked.clear();
        int n=totals ? field.variants : 1;
        for (const auto& site : field.sites) {
            int root=fk.d.root(site.vertex);
            if (lookup[root]<0) {
                lookup[root]=static_cast<int>(marked.size());
                marked.push_back({root});
            }
            Cluster& c=marked[lookup[root]];
            c.mass += site.mass;
            for (int v=0; v<n; ++v) c.h[v] += site.h[v];
        }
        Values weight{}, mean{}, conditional_variance{};
        weight.fill(1.);
        for (const Cluster& c : marked) {
            const double plus=(1+std::tanh(c.h[0]))/2;
            fk.color[c.root]=(fk.rng.unit()<plus);
            if (!totals) continue;
            for (int v=0; v<n; ++v) {
                double p=plus;
                if (v) {
                    // The omitted exp(-sum_i delta_h_i) is constant within a field.
                    double change=std::expm1(2*c.h[v]);
                    double density=1+plus*change;
                    weight[v] *= density;
                    p=plus*(1+change)/density;
                }
                mean[v] += c.mass*(2*p-1);
                conditional_variance[v] += 4*c.mass*c.mass*p*(1-p);
            }
        }
        for (int i=0; i<static_cast<int>(fk.spin.size()); ++i)
            if (fk.d.p[i]<0 && lookup[i]<0) fk.color[i]=fk.rng.bit();
        for (int i=0; i<static_cast<int>(fk.spin.size()); ++i) fk.spin[i]=fk.color[fk.d.root(i)];
        if (!totals) return;
        for (int v=0; v<n; ++v) {
            double m=mean[v]*field.scale[v];
            double q=m*m+conditional_variance[v]*field.scale[v]*field.scale[v];
            double r=weight[v];
            if (!(r>0 && std::isfinite(r) && std::isfinite(q))) throw std::runtime_error("bad weight or moment");
            (*totals)[v].add({r,r*r,r*m,r*q,v ? 0. : m*m,v ? 0. : q*q});
        }
    }
};

void print(const Field& f, const Total& s, int chain, int block, int variant, int draws) {
    std::cout << chain << ',' << block << ',' << variant << ',' << f.projection[variant] << ','
              << s.weight/draws << ',' << s.weight2/draws << ',' << s.weighted_mean/draws << ','
              << s.weighted_second/draws << ',' << s.mean2/draws << ',' << s.second2/draws << '\n';
}
}

int main(int argc, char** argv) {
    using namespace quenched;
    try {
        if (argc!=7 && argc!=8) throw std::invalid_argument("R H chain_seed burn blocks draws [starts]");
        int R=std::stoi(argv[1]), H=std::stoi(argv[2]);
        if (R<0 || H<R || (R==0 && H!=0)) throw std::invalid_argument("bad geometry");
        uint64_t seed=std::stoull(argv[3]);
        int burn=std::stoi(argv[4]), blocks=std::stoi(argv[5]), draws=std::stoi(argv[6]);
        if (burn<0 || blocks<1 || draws<1) throw std::invalid_argument("bad sample length");
        std::string starts=argc==8 ? argv[7] : "ordered-random";
        if (starts!="ordered-random" && starts!="opposed") throw std::invalid_argument("unknown initial states");
        Lattice graph=R==0 ? square() : Lattice(H,0,0);
        Probe p(graph,R);
        Field field(p);
        std::cout << std::setprecision(17);
        for (int c=0; c<chains; ++c) {
            int initial_spin=(c%2==0) ? 1 : (starts=="opposed" ? 0 : -1);
            FieldSampler fk(graph,field,mix(seed+c),initial_spin);
            for (int s=0; s<burn; ++s) fk.sweep();
            std::vector<Total> all(field.variants);
            for (int b=0; b<blocks; ++b) {
                std::vector<Total> part(field.variants);
                for (int s=0; s<draws; ++s) fk.sweep(&part);
                print(field,part[0],c,b,0,draws);
                for (int v=1; v<field.variants; ++v) all[v].add(part[v]);
            }
            for (int v=1; v<field.variants; ++v) print(field,all[v],c,-1,v,draws*blocks);
        }
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
    return 0;
}
