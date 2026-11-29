// Magnetic source pairs in a single free cube, with exact conditioning of the FK update.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include "charge.hpp"
#include "magnetic_ball.hpp"
#include "tree_cut.hpp"
#include <optional>
#include <string>
#include <tuple>

class MagneticChain {
    FKSampler fk;
    const Source& start;
    const Source& other;
    double t, bias;
    std::vector<double> first_mass, other_mass;
    Current state, measured;
    bool cross_only, crossed = false;

    Current draw(bool cross, double weight) {
        const auto& finish = cross ? other : start;
        const auto& mass = cross ? other_mass : first_mass;
        double roll = fk.rng.unit() * weight;
        int a = -1;
        for (auto s : start) {
            double term = s.w * mass[fk.d.root(s.u)];
            if (term == 0) continue;
            a = s.u;
            if ((roll -= term) <= 0) break;
        }
        if (a < 0) throw std::logic_error("missing first mark");
        int root = fk.d.root(a);
        roll = fk.rng.unit() * mass[root];
        int b = -1;
        for (auto s : finish) if (fk.d.root(s.u) == root) {
            b = s.u;
            if ((roll -= s.w) <= 0) break;
        }
        if (b < 0) throw std::logic_error("missing connected second mark");
        return fk.parity(a,b);
    }

public:
    double q = 0, cross_weight = 0;
    MagneticChain(const Lattice& g, double beta, uint64_t seed, const Source& a,
                  const Source& b, double bias_in, bool fixed_sector)
        : fk(g,beta,seed), start(a), other(b), t(std::tanh(beta)), bias(bias_in),
          first_mass(g.point.size()), other_mass(g.point.size()),
          state{a.front().u, a.front().u, std::vector<unsigned char>(g.edge.size())}, cross_only(fixed_sector) {
        if (!cross_only) return;
        auto maximum = [](const Source& f) {
            return std::max_element(f.begin(), f.end(), [](Site x, Site y){return x.w < y.w;})->u;
        };
        state.a = maximum(a);
        state.b = maximum(b);
        Point target = g.point[state.b];
        int v = state.a;
        while (v != state.b) {
            Point p = g.point[v];
            int dir = p.x != target.x ? (p.x < target.x ? 0 : 1)
                    : p.y != target.y ? (p.y < target.y ? 2 : 3) : (p.z < target.z ? 4 : 5);
            int edge = g.adj[v][dir];
            state.odd.at(edge) = 1;
            v = g.edge[edge].a ^ g.edge[edge].b ^ v;
        }
    }

    void sweep() {
        fk.d.clear();
        fk.forest.clear();
        fk.chord.clear();
        for (int i = 0; i < static_cast<int>(fk.g.edge.size()); ++i) {
            if (!state.odd[i] && fk.rng.unit() >= t) continue;
            auto edge = fk.g.edge[i];
            (fk.d.join(edge.a,edge.b) ? fk.forest : fk.chord).push_back(i);
        }
        std::fill(first_mass.begin(),first_mass.end(),0);
        std::fill(other_mass.begin(),other_mass.end(),0);
        for (auto s : start) first_mass[fk.d.root(s.u)] += s.w;
        for (auto s : other) other_mass[fk.d.root(s.u)] += s.w;
        double self = 0;
        cross_weight = 0;
        for (auto s : start) {
            int root = fk.d.root(s.u);
            self += s.w * first_mass[root];
            cross_weight += s.w * other_mass[root];
        }
        q = cross_only ? 1 : bias * cross_weight / (self + bias * cross_weight);
        crossed = fk.rng.unit() < q;
        state = draw(crossed, crossed ? cross_weight : self);
    }

    const Current& cross_record() {
        if (crossed) return state;
        measured = draw(true,cross_weight);
        return measured;
    }
    const FKSampler& open_graph() const {return fk;}
};

class Contacts {
    const Lattice& g;
    std::vector<unsigned char> visited;
    std::vector<int> queue;
    template<class Open>
    void explore(int source, unsigned char bit, Open open) {
        queue.clear();
        queue.push_back(source);
        visited[source] |= bit;
        for (size_t i = 0; i < queue.size(); ++i) {
            int u = queue[i];
            for (int e : g.adj[u]) {
                if (e < 0) continue;
                int v = g.edge[e].a ^ g.edge[e].b ^ u;
                if ((visited[v] & bit) || !open(e)) continue;
                visited[v] |= bit;
                queue.push_back(v);
            }
        }
    }
public:
    std::vector<int> red_sites, blue_sites;
    explicit Contacts(const Lattice& grid) : g(grid), visited(grid.point.size()) {}
    std::pair<int,bool> count(const Current& red, const Current& blue, double even_open, RNG& rng,
                              bool keep_sites) {
        std::fill(visited.begin(),visited.end(),0);
        explore(red.a,1,[&](int e){return red.odd[e];});
        if (keep_sites) red_sites = queue;
        explore(blue.a,2,[&](int e){return blue.odd[e];});
        if (keep_sites) blue_sites = queue;
        if (!(visited[red.b]&1) || !(visited[blue.b]&2)) throw std::logic_error("broken source path");
        int common = 0;
        for (int v : queue) if (visited[v]&1) ++common;
        if (common) return {common,true};
        // Every edge joining a reached vertex to a new vertex is tried at most once.
        explore(red.a,4,[&](int e){return red.odd[e] || blue.odd[e] || rng.unit() < even_open;});
        return {0,(visited[blue.a]&4) != 0};
    }
};

class DisplacementEnergy {
    const Lattice& grid;
    int width, offset;
    std::vector<unsigned int> counts;
    std::vector<int> touched, band;
    std::vector<double> kernel;
    int index(Point p) const {
        return ((p.x+offset)*width+p.y+offset)*width+p.z+offset;
    }
public:
    std::vector<double> shells;
    double riesz = 0, aligned = 0, aligned_second = 0;
    DisplacementEnergy(const Lattice& g, int r, bool enabled)
        : grid(g), width(4*g.half+1), offset(2*g.half), counts(enabled ? width*width*width : 0),
          band(offset+1), kernel(offset+1) {
        for (int d=0; d<=offset; ++d) {
            if (d) band[d] = band[d/2] + 1;
            kernel[d] = std::pow(double(r)/(1+d),1.5);
        }
        shells.resize(band.back()+1);
    }

    void measure(const std::vector<int>& red, const std::vector<int>& blue, int n, double r3) {
        std::fill(shells.begin(),shells.end(),0);
        double size1=red.size(), size2=blue.size(), red_kernel=size1*kernel[0], blue_kernel=size2*kernel[0];
        touched.clear();
        for (size_t i=0; i<red.size(); ++i) {
            Point p=grid.point[red[i]];
            for (size_t j=0; j<i; ++j) {
                Point q=grid.point[red[j]];
                Point h{p.x-q.x,p.y-q.y,p.z-q.z};
                int positive=index(h), negative=index({-h.x,-h.y,-h.z});
                if (counts[positive]++ == 0) touched.push_back(positive);
                if (counts[negative]++ == 0) touched.push_back(negative);
                int d=std::max({std::abs(h.x),std::abs(h.y),std::abs(h.z)});
                red_kernel += 2*kernel[d];
            }
        }
        shells[0] = size1*size2;
        for (size_t i=0; i<blue.size(); ++i) {
            Point p=grid.point[blue[i]];
            for (size_t j=0; j<i; ++j) {
                Point q=grid.point[blue[j]];
                Point h{p.x-q.x,p.y-q.y,p.z-q.z};
                int d=std::max({std::abs(h.x),std::abs(h.y),std::abs(h.z)});
                shells[band[d]] += 2.0*counts[index(h)];
                blue_kernel += 2*kernel[d];
            }
        }
        for (int k : touched) counts[k]=0;
        double pairs=size1*size2;
        for (double& v : shells) v *= r3/(pairs*pairs);
        riesz = (red_kernel/(size1*size1)+blue_kernel/(size2*size2))/2;
        aligned = r3*n/pairs;
        aligned_second = aligned*aligned;
        if (grid.half <= 2) {
            for (int i : red) for (int j : blue) {
                Point p=grid.point[i], q=grid.point[j];
                ++counts[index({p.x-q.x,p.y-q.y,p.z-q.z})];
            }
            double direct=0;
            for (auto& v : counts) {
                direct += double(v)*v;
                v=0;
            }
            double by_band=std::accumulate(shells.begin(),shells.end(),0.0);
            if (std::abs(direct*r3/(pairs*pairs)-by_band)>1e-10*by_band)
                throw std::logic_error("two ways to sum displacement energy disagree");
        }
    }
};

int main(int argc, char** argv) {
    if (argc < 9 || argc > 13) {
        std::cerr << "usage: tetrahedron R half beta bias burn samples gap seed [cross] [energy] [charge] [cut]\n";
        return 2;
    }
    int r=std::stoi(argv[1]), half=std::stoi(argv[2]), burn=std::stoi(argv[5]);
    int samples=std::stoi(argv[6]), gap=std::stoi(argv[7]);
    double beta=std::stod(argv[3]), bias=std::stod(argv[4]);
    uint64_t seed=std::stoull(argv[8]);
    bool fixed_sector = false, compute_energy = false, optimize_charge = false, measure_cut = false;
    for (int i=9; i<argc; ++i) {
        std::string option=argv[i];
        if (option=="cross" && !fixed_sector) fixed_sector=true;
        else if (option=="energy" && !compute_energy) compute_energy=true;
        else if (option=="charge" && !optimize_charge) optimize_charge=true;
        else if (option=="cut" && !measure_cut) measure_cut=true;
        else return 2;
    }
    if (r<1 || half<1 || half>70 || !(beta>0) || !(bias>0) ||
        !std::isfinite(beta+bias) || samples<1 || burn<0 || gap<1) return 2;
    Lattice g(half,0,0);
    Source a=ball(g,r,{1,1,1}), b=ball(g,r,{1,-1,-1});
    Source c=ball(g,r,{-1,1,-1}), d=ball(g,r,{-1,-1,1});
    MagneticChain red(g,beta,seed,a,b,bias,fixed_sector);
    MagneticChain blue(g,beta,seed^0xa481d2372fc056b9ULL,c,d,bias,fixed_sector);
    Contacts contacts(g);
    DisplacementEnergy energy(g,r,compute_energy);
    std::optional<NativeCharge> coulomb, riesz;
    std::optional<SourceCut> cut;
    constexpr int mask_trials=16;
    if (measure_cut) cut.emplace(g,r,seed^0xfd1b593725ce861fULL);
    int charge_half=half-half/4;
    if (optimize_charge) {
        coulomb.emplace(g,r,1);
        riesz.emplace(g,r,1.5);
        for (const Source* profile : {&a,&b}) for (auto site : *profile) {
            Point p=g.point[site.u];
            charge_half=std::max({charge_half,std::abs(p.x),std::abs(p.y),std::abs(p.z)});
        }
    }
    RNG rng(seed^0x7b07f54a8195631dULL);
    double t=std::tanh(beta);
    for (int j=0;j<burn;++j) {red.sweep(); blue.sweep();}
    std::cout << std::setprecision(12)
              << "R half beta bias seed mark_sites sample qr qb qcc qss odd full common second";
    if (compute_energy) {
        std::cout << " riesz aligned aligned_second";
        for (size_t k=0; k<energy.shells.size(); ++k) std::cout << " shell_" << k;
    }
    if (optimize_charge) {
        std::cout << " charge_half";
        for (auto power : {"p1","p15"}) {
            for (auto name : {"uniform","tree","upper","lower","diagonal","support"})
                std::cout << ' ' << power << '_' << name;
        }
    }
    if (measure_cut) {
        std::cout << " mask_trials";
        for (auto power : {"p1","p15"}) for (auto name : {"hit","pivotal","cut"})
            std::cout << ' ' << power << '_' << name;
    }
    std::cout << '\n';
    for (int i=0;i<samples;++i) {
        for (int j=0;j<gap;++j) {red.sweep(); blue.sweep();}
        double w=red.q*blue.q;
        int n=0; bool joined=false;
        std::array<ChargeReading,2> readings{};
        std::array<CutReading,2> cuts{};
        if (w>0) {
            const auto& first=red.cross_record();
            const auto& second=blue.cross_record();
            std::tie(n,joined)=contacts.count(first,second,t*t,rng,compute_energy || optimize_charge || measure_cut);
            if (compute_energy) energy.measure(contacts.red_sites,contacts.blue_sites,n,double(r)*r*r);
            if (optimize_charge) {
                std::vector<int> interior;
                for (int v : contacts.red_sites) {
                    Point p=g.point[v];
                    if (std::max({std::abs(p.x),std::abs(p.y),std::abs(p.z)})<=charge_half)
                        interior.push_back(v);
                }
                readings={coulomb->measure(interior),riesz->measure(interior)};
            }
            if (measure_cut) cuts=cut->measure(red.open_graph(),contacts.red_sites,first.a,first.b,mask_trials);
        }
        std::cout << r << ' ' << half << ' ' << beta << ' ' << bias << ' ' << seed << ' '
                  << a.size() << ' ' << i << ' ' << red.q << ' ' << blue.q << ' ' << w << ' '
                  << (1-red.q)*(1-blue.q) << ' ' << w*(n>0) << ' ' << w*joined
                  << ' ' << w*n << ' ' << w*n*n;
        if (compute_energy) {
            std::cout << ' ' << w*energy.riesz << ' ' << w*energy.aligned << ' ' << w*energy.aligned_second;
            for (double v : energy.shells) std::cout << ' ' << w*v;
        }
        if (optimize_charge) {
            std::cout << ' ' << charge_half;
            for (auto v : readings) {
                for (double x : {v.uniform,v.tree,v.upper,v.lower,v.diagonal,v.support})
                    std::cout << ' ' << w*x;
            }
        }
        if (measure_cut) {
            std::cout << ' ' << mask_trials;
            for (auto v : cuts) std::cout << ' ' << w*v.native_hit << ' ' << w*v.pivotal_hit << ' ' << w*v.cut;
        }
        std::cout << '\n';
    }
}
