// Independent one-layer calibration and the two-layer zero-field FK sampler.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <map>
#include <string>

constexpr double beta = .221654626;
using Coord = std::array<int,3>;
struct Mark { int u, group; };
struct Orbit { Coord representative; int multiplicity = 0; double mass = 0; };

Lattice square() {
    Lattice graph(0,0,0);
    graph.point = {{0,0,0},{1,0,0},{1,1,0},{0,1,0}};
    graph.edge = {{0,1},{1,2},{2,3},{3,0}};
    return graph; // Only vertices and ordinary edges enter the FK updates.
}

struct Probe {
    std::vector<Mark> marks;
    std::vector<Orbit> orbits;
    Probe(const Lattice& graph, int R) {
        Source source;
        if (R == 0) {
            source = {{0,.25},{1,.25},{2,.25},{3,.25}};
        } else {
            source = profile(graph,R,-.42,0,.35);
            auto right = profile(graph,R,.42,0,.35);
            source.insert(source.end(), right.begin(), right.end());
        }
        std::map<Coord,int> indices;
        for (auto [u,b] : source) {
            auto [x,y,z] = graph.point[u];
            Coord c = {std::abs(x), std::max(std::abs(y),std::abs(z)), std::min(std::abs(y),std::abs(z))};
            if (R == 0) c = {};
            auto [it, added] = indices.emplace(c, static_cast<int>(orbits.size()));
            if (added) orbits.push_back({c});
            auto& orbit = orbits[it->second];
            ++orbit.multiplicity;
            orbit.mass += b;
            marks.push_back({u,it->second});
        }
        for (auto& orbit : orbits) orbit.mass /= orbit.multiplicity;
    }
};

void calibrate(const Lattice& g, const Probe& probe, uint64_t seed, int burn, int blocks, int draws) {
    FKSampler fk(g,beta,seed);
    for (int i = 0; i < burn; ++i) fk.sweep(false);
    std::vector<double> mass(g.point.size());
    for (int block = 0; block < blocks; ++block) {
        std::vector<double> sums(probe.orbits.size());
        for (int step = 0; step < draws; ++step) {
            fk.sweep(false);
            for (auto [v,j] : probe.marks) mass[fk.d.root(v)] += probe.orbits[j].mass;
            for (auto [v,j] : probe.marks) sums[j] += mass[fk.d.root(v)];
            for (auto [v,j] : probe.marks) mass[fk.d.root(v)] = 0;
        }
        for (size_t j = 0; j < sums.size(); ++j) {
            const auto& orbit = probe.orbits[j];
            auto [x,y,z] = orbit.representative;
            std::cout << block << ',' << j << ',' << x << ',' << y << ',' << z << ','
                      << orbit.multiplicity << ',' << orbit.mass << ',' << sums[j]/(draws*orbit.multiplicity) << '\n';
        }
    }
}

struct Vertical {
    std::vector<double> w, log_open_odds;
    double log_closed = 0.;
};

struct Moment {
    double density=0, density2=0, layer=0, cross=0, difference=0, overlap=0, tangent=0, fourth=0;
};

class Bilayer {
    const Lattice& graph;
    const Probe& probe;
    const int count;
    double gamma, horizontal = -std::expm1(-2*beta);
    DSU bonds;
    RNG random;
    std::vector<unsigned char> spin, color;
    std::vector<Vertical> vertical;
    std::vector<double> opening, tangent;
    std::vector<int> opened, connected, roots;
    std::vector<std::array<double,2>> mass;
public:
    Bilayer(const Lattice& g, const Probe& source, double strength, uint64_t seed)
        : graph(g), probe(source), count(static_cast<int>(g.point.size())), gamma(strength),
          bonds(2*count), random(seed), spin(2*count), color(2*count),
          opening(source.orbits.size()), tangent(source.orbits.size()), opened(source.orbits.size()),
          connected(source.orbits.size()), mass(2*count) {
        for (auto& s : spin) s = random.bit();
        int variants, orbits;
        if (!(std::cin >> variants >> orbits) || variants < 1 || orbits != static_cast<int>(probe.orbits.size()))
            throw std::invalid_argument("missing matching weight table");
        for (int v = 0; v < variants; ++v) {
            Vertical table;
            for (int j = 0; j < orbits; ++j) {
                double w;
                if (!(std::cin >> w) || !(w > 0 && w <= 1.000000001))
                    throw std::invalid_argument("invalid vertical weight");
                table.w.push_back(w);
                if (v == 0) opening[j] = -std::expm1(-2*gamma*w);
                double base = v == 0 ? w : vertical.front().w[j];
                table.log_closed -= 2*gamma*(w-base)*probe.orbits[j].multiplicity;
                table.log_open_odds.push_back(gamma > 0 ? std::log(std::expm1(2*gamma*w)/std::expm1(2*gamma*base)) : 0);
            }
            vertical.push_back(std::move(table));
        }
    }

    void sweep() {
        bonds.clear();
        std::fill(opened.begin(),opened.end(),0);
        for (int offset : {0,count}) for (auto [u,v] : graph.edge) {
            int a = offset+u, b = offset+v;
            if (spin[a] == spin[b] && random.unit() < horizontal) bonds.join(a,b);
        }
        if (gamma > 0) for (auto [v,j] : probe.marks) {
            if (spin[v] == spin[v+count] && random.unit() < opening[j]) {
                ++opened[j];
                bonds.join(v,v+count);
            }
        }
        for (int i = 0; i < 2*count; ++i) if (bonds.p[i] < 0) color[i] = random.bit();
        for (int i = 0; i < 2*count; ++i) spin[i] = color[bonds.root(i)];
    }

    void measure(std::vector<Moment>& totals) {
        roots.clear();
        std::fill(connected.begin(),connected.end(),0);
        std::fill(tangent.begin(),tangent.end(),0);
        for (auto [v,j] : probe.marks) {
            int r1 = bonds.root(v), r2 = bonds.root(v+count);
            if (r1 == r2) ++connected[j];
            for (int side = 0; side < 2; ++side) {
                int r = side == 0 ? r1 : r2;
                if (mass[r][0] == 0 && mass[r][1] == 0) roots.push_back(r);
                mass[r][side] += probe.orbits[j].mass;
            }
        }
        if (gamma == 0) for (auto [v,j] : probe.marks)
            tangent[j] += mass[bonds.root(v)][0]*mass[bonds.root(v+count)][1];
        std::array<double,2> second{}, power4{};
        double cross = 0, difference = 0;
        for (int r : roots) {
            for (int side = 0; side < 2; ++side) {
                double sq = mass[r][side]*mass[r][side];
                second[side] += sq;
                power4[side] += sq*sq;
            }
            cross += mass[r][0]*mass[r][1];
            double delta = mass[r][0]-mass[r][1];
            difference += delta*delta;
            mass[r] = {};
        }
        double layer = (second[0]+second[1])/2;
        double fourth = 1.5*(second[0]*second[0]+second[1]*second[1])-(power4[0]+power4[1]);
        for (size_t v = 0; v < vertical.size(); ++v) {
            const auto& table = vertical[v];
            double log_ratio = table.log_closed, overlap = 0, slope = 0;
            for (size_t j = 0; j < probe.orbits.size(); ++j) {
                log_ratio += opened[j]*table.log_open_odds[j];
                overlap += connected[j]*table.w[j];
                slope += tangent[j]*table.w[j];
            }
            double ratio = std::exp(log_ratio);
            auto& total = totals[v];
            total.density += ratio;
            total.density2 += ratio*ratio;
            total.layer += ratio*layer;
            total.cross += ratio*cross;
            total.difference += ratio*difference;
            total.overlap += ratio*overlap;
            total.tangent += ratio*slope;
            total.fourth += ratio*fourth;
        }
    }
    size_t variants() const { return vertical.size(); }
};

int main(int argc, char** argv) {
    try {
        if (argc != 9) throw std::invalid_argument("mode R H seed burn blocks sweeps gamma");
        std::string mode = argv[1];
        int R = std::stoi(argv[2]), H = std::stoi(argv[3]), burn = std::stoi(argv[5]);
        int blocks = std::stoi(argv[6]), draws = std::stoi(argv[7]);
        double gamma = std::stod(argv[8]);
        auto seed = std::stoull(argv[4]);
        if ((mode != "cal" && mode != "sample") || (R == 0 && H != 0) || (R != 0 && R < 3) ||
            H < R || H > 64 || burn < 0 || blocks < 1 || draws < 1 || !(gamma >= 0 && std::isfinite(gamma)))
            throw std::invalid_argument("invalid parameters");
        Lattice graph = R == 0 ? square() : Lattice(H,0,0);
        Probe probe(graph,R);
        std::cout << std::setprecision(17);
        if (mode == "cal") {
            calibrate(graph,probe,seed,burn,blocks,draws);
        } else {
            Bilayer chain(graph,probe,gamma,seed);
            for (int b = 0; b < burn; ++b) chain.sweep();
            for (int b = 0; b < blocks; ++b) {
                std::vector<Moment> totals(chain.variants());
                for (int j = 0; j < draws; ++j) { chain.sweep(); chain.measure(totals); }
                for (size_t v = 0; v < totals.size(); ++v) {
                    const auto& o = totals[v];
                    std::cout << b << ',' << v << ',' << o.density/draws << ',' << o.density2/draws
                              << ',' << o.layer/draws << ',' << o.cross/draws << ',' << o.difference/draws
                              << ',' << o.overlap/draws << ',' << o.tangent/draws << ',' << o.fourth/draws << '\n';
                }
            }
        }
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}
