// Magnetic source pairs in a single free cube, with exact conditioning of the FK update.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <string>
#include <tuple>

Source ball(const Lattice& g, int r, Point sign) {
    Source out;
    double total = 0;
    for (int i = 0; i < static_cast<int>(g.point.size()); ++i) {
        Point p = g.point[i];
        double x = double(p.x)/r - .25*sign.x, y = double(p.y)/r - .25*sign.y;
        double z = double(p.z)/r - .25*sign.z;
        double q = (x*x + y*y + z*z)/(.21*.21);
        if (q >= 1) continue;
        double w = std::exp(1 - 1/(1-q));
        if (w > 0) { out.push_back({i,w}); total += w; }
    }
    if (out.empty()) throw std::invalid_argument("empty magnetic source");
    for (auto& s : out) s.w /= total;
    return out;
}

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
    explicit Contacts(const Lattice& grid) : g(grid), visited(grid.point.size()) {}
    std::pair<int,bool> count(const Current& red, const Current& blue, double even_open, RNG& rng) {
        std::fill(visited.begin(),visited.end(),0);
        explore(red.a,1,[&](int e){return red.odd[e];});
        explore(blue.a,2,[&](int e){return blue.odd[e];});
        if (!(visited[red.b]&1) || !(visited[blue.b]&2)) throw std::logic_error("broken source path");
        int common = 0;
        for (int v : queue) if (visited[v]&1) ++common;
        if (common) return {common,true};
        // Every edge joining a reached vertex to a new vertex is tried at most once.
        explore(red.a,4,[&](int e){return red.odd[e] || blue.odd[e] || rng.unit() < even_open;});
        return {0,(visited[blue.a]&4) != 0};
    }
};

int main(int argc, char** argv) {
    if (argc != 9 && argc != 10) {
        std::cerr << "usage: tetrahedron R half beta bias burn samples gap seed [cross]\n";
        return 2;
    }
    int r=std::stoi(argv[1]), half=std::stoi(argv[2]), burn=std::stoi(argv[5]);
    int samples=std::stoi(argv[6]), gap=std::stoi(argv[7]);
    double beta=std::stod(argv[3]), bias=std::stod(argv[4]);
    uint64_t seed=std::stoull(argv[8]);
    bool fixed_sector = argc == 10;
    if (r<1 || half<1 || half>70 || !(beta>0) || !(bias>0) ||
        !std::isfinite(beta+bias) || samples<1 || burn<0 || gap<1 ||
        (fixed_sector && std::string(argv[9]) != "cross")) return 2;
    Lattice g(half,0,0);
    Source a=ball(g,r,{1,1,1}), b=ball(g,r,{1,-1,-1});
    Source c=ball(g,r,{-1,1,-1}), d=ball(g,r,{-1,-1,1});
    MagneticChain red(g,beta,seed,a,b,bias,fixed_sector);
    MagneticChain blue(g,beta,seed^0xa481d2372fc056b9ULL,c,d,bias,fixed_sector);
    Contacts contacts(g);
    RNG rng(seed^0x7b07f54a8195631dULL);
    double t=std::tanh(beta);
    for (int j=0;j<burn;++j) {red.sweep(); blue.sweep();}
    std::cout << std::setprecision(12)
              << "R half beta bias seed mark_sites sample qr qb qcc qss odd full common second\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<gap;++j) {red.sweep(); blue.sweep();}
        double w=red.q*blue.q;
        int n=0; bool joined=false;
        if (w>0) {
            const auto& first=red.cross_record();
            const auto& second=blue.cross_record();
            std::tie(n,joined)=contacts.count(first,second,t*t,rng);
        }
        std::cout << r << ' ' << half << ' ' << beta << ' ' << bias << ' ' << seed << ' '
                  << a.size() << ' ' << i << ' ' << red.q << ' ' << blue.q << ' ' << w << ' '
                  << (1-red.q)*(1-blue.q) << ' ' << w*(n>0) << ' ' << w*joined
                  << ' ' << w*n << ' ' << w*n*n << '\n';
    }
}
