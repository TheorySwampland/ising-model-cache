// Zero-field FK estimates of each sign-averaged four-point moment.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <map>
#include <string>

constexpr double beta = .221654626;
constexpr int bins = 6;
using Coord = std::array<int,3>;
struct Orbit { double b; int count; std::vector<double> weights; };
struct Vertex { int u, orbit, side; };
struct Triple { int i,j,k; };
struct Cell {
    std::vector<Triple> triples;
    std::vector<double> cumulative;
    double total = 0;
};
struct Draw { Triple t; int bin; double weight; };
struct Correlation { double moment=0; std::array<int,3> pairs{}; };

uint64_t mix(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

Lattice square() {
    Lattice g(0,0,0);
    g.point = {{0,0,0},{1,0,0},{1,1,0},{0,1,0}};
    g.edge = {{0,1},{1,2},{2,3},{3,0}};
    return g;
}

struct Probe {
    std::vector<Orbit> orbits;
    std::vector<Vertex> sites;
    std::vector<double> variances;
    Probe(const Lattice& g, int R) {
        int n, variants;
        if (!(std::cin >> n >> variants) || n < 1 || variants < 1) throw std::runtime_error("missing calibration");
        for (int j = 0; j < variants; ++j) {
            double V;
            if (!(std::cin >> V) || !(V > 0)) throw std::runtime_error("bad variance");
            variances.push_back(V);
        }
        std::map<Coord,int> indices;
        for (int i = 0; i < n; ++i) {
            Coord c;
            Orbit orbit{};
            if (!(std::cin >> c[0] >> c[1] >> c[2] >> orbit.count >> orbit.b) || orbit.count < 1 || !(orbit.b > 0))
                throw std::runtime_error("bad orbit");
            if (!indices.emplace(c,i).second) throw std::runtime_error("duplicate orbit");
            for (int j = 0; j < variants; ++j) {
                double w;
                if (!(std::cin >> w) || !(w > 0)) throw std::runtime_error("bad weight");
                orbit.weights.push_back(w);
            }
            orbits.push_back(std::move(orbit));
        }
        std::vector<int> matched(n);
        for (int u = 0; u < static_cast<int>(g.point.size()); ++u) {
            auto [x,y,z] = g.point[u];
            Coord c = {std::abs(x),std::max(std::abs(y),std::abs(z)),std::min(std::abs(y),std::abs(z))};
            if (R == 0) c={};
            auto it = indices.find(c);
            if (it == indices.end()) continue;
            sites.push_back({u,it->second,R > 0 && x > 0});
            ++matched[it->second];
        }
        for (int j = 0; j < n; ++j) if (matched[j] != orbits[j].count) throw std::runtime_error("orbit mismatch");
    }
};

int distance(Point a, Point b) {
    return std::max({std::abs(a.x-b.x),std::abs(a.y-b.y),std::abs(a.z-b.z)});
}

std::vector<Draw> quadrature(const Probe& p, const Lattice& g, int budget, RNG& rng) {
    int n = static_cast<int>(p.sites.size());
    std::vector<int> distances(n*n);
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j)
        distances[i*n+j] = distance(g.point[p.sites[i].u],g.point[p.sites[j].u]);
    std::array<Cell,bins> cells;
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j) for (int k = 0; k < j; ++k) {
        int d = std::min({distances[i*n+j],distances[i*n+k],distances[j*n+k]});
        bool mixed = p.sites[i].side != p.sites[j].side || p.sites[i].side != p.sites[k].side;
        auto& cell = cells[2*(std::min(3,d)-1)+mixed];
        auto weight = [&](int v){ return p.orbits[p.sites[v].orbit].weights[0]; };
        cell.total += weight(i)*weight(j)*weight(k);
        cell.cumulative.push_back(cell.total);
        cell.triples.push_back({i,j,k});
    }
    std::vector<Draw> sample;
    for (int b = 0; b < bins; ++b) {
        const auto& cell = cells[b];
        if (static_cast<int>(cell.triples.size()) <= budget) {
            for (size_t q = 0; q < cell.triples.size(); ++q) {
                auto [i,j,k] = cell.triples[q];
                double w = 1.;
                for (int v : {i,j,k}) w *= p.orbits[p.sites[v].orbit].weights[0];
                sample.push_back({cell.triples[q],b,w});
            }
        } else {
            // Each equal-mass interval receives an independent uniform draw.
            for (int q = 0; q < budget; ++q) {
                double t = (q+rng.unit())*(cell.total/budget);
                auto it = std::upper_bound(cell.cumulative.begin(),cell.cumulative.end(),t);
                size_t index = std::min(static_cast<size_t>(it-cell.cumulative.begin()),cell.triples.size()-1);
                sample.push_back({cell.triples[index],b,cell.total/budget});
            }
        }
    }
    return sample;
}

std::vector<Correlation> sample_replica(const Probe& p, const Lattice& g, const std::vector<Draw>& draws,
                                       uint64_t seed, int warmup, int steps, std::vector<double>& cross_contact) {
    FKSampler fk(g,beta,seed);
    std::vector<Correlation> out(draws.size());
    std::vector<int> roots(p.sites.size());
    std::vector<std::array<double,2>> mass(g.point.size());
    std::vector<double> cluster_mass(p.sites.size());
    for (int i = 0; i < warmup; ++i) fk.sweep(false);
    for (int t = 0; t < steps; ++t) {
        fk.sweep(false);
        for (size_t i = 0; i < p.sites.size(); ++i) {
            auto site = p.sites[i];
            roots[i] = fk.d.root(site.u);
            mass[roots[i]][site.side] += p.orbits[site.orbit].b;
        }
        for (size_t i = 0; i < p.sites.size(); ++i) {
            auto site = p.sites[i];
            const auto& m = mass[roots[i]];
            cluster_mass[i] = m[0]+m[1];
            cross_contact[site.orbit] += p.orbits[site.orbit].b*m[1-site.side];
        }
        for (int root : roots) mass[root] = {};
        for (size_t q = 0; q < draws.size(); ++q) {
            auto [i,j,k] = draws[q].t;
            bool jk = roots[j] == roots[k], ik = roots[i] == roots[k], ij = roots[i] == roots[j];
            auto& m = out[q];
            m.pairs[0] += jk;
            m.pairs[1] += ik;
            m.pairs[2] += ij;
            // Even incidence in every FK cluster after inserting one magnetic root.
            if (jk) m.moment += cluster_mass[i];
            else if (ik) m.moment += cluster_mass[j];
            else if (ij) m.moment += cluster_mass[k];
        }
    }
    for (auto& v : out) v.moment /= steps;
    return out;
}

void measure(const Lattice& graph, const Probe& p, uint64_t seed, int warmup, int steps,
             int replicas, int budget) {
    RNG rng(mix(seed));
    auto draws = quadrature(p, graph, budget, rng);
    std::vector<std::vector<Correlation>> records;
    std::vector<double> contact(p.orbits.size());
    for (int r = 0; r < replicas; ++r)
        records.push_back(sample_replica(p,graph,draws,mix(seed+r+1),warmup,steps,contact));
    std::array<int,bins> counts{};
    for (const auto& draw : draws) ++counts[draw.bin];
    for (size_t v = 0; v < p.variances.size(); ++v) {
        std::array<double,bins> values{};
        for (size_t q = 0; q < draws.size(); ++q) {
            const auto& draw = draws[q];
            const auto [i,j,k] = draw.t;
            std::array<int,3> idx{i,j,k};
            std::array<double,3> raw_field{};
            double quad = draw.weight / p.variances[v];
            for (int h = 0; h < 3; ++h) {
                const auto& orbit = p.orbits[p.sites[idx[h]].orbit];
                raw_field[h] = orbit.b/orbit.weights[v];
                quad *= orbit.weights[v]/orbit.weights[0];
            }
            double total_H = 0;
            for (const auto& r : records) total_H += r[q].moment;
            double contribution = 0;
            for (const auto& r : records) {
                double wick = std::inner_product(raw_field.begin(),raw_field.end(),r[q].pairs.begin(),0.)/steps;
                contribution += (wick-r[q].moment)*(total_H-r[q].moment);
            }
            values[draw.bin] += quad*contribution/(replicas*(replicas-1));
        }
        double mixed = 0;
        for (size_t j = 0; j < contact.size(); ++j)
            mixed += p.orbits[j].weights[v]*contact[j]/(steps*replicas*p.variances[v]);
        for (int bin = 0; bin < bins; ++bin)
            std::cout << v << ',' << bin << ',' << counts[bin] << ',' << values[bin] << '\n';
        std::cout << v << ",6,0," << mixed << '\n';
    }
}

int main(int argc, char** argv) {
    try {
        if (argc != 8) throw std::invalid_argument("R H seed warmup sweeps replicas quadrature");
        int R = std::stoi(argv[1]), H = std::stoi(argv[2]), burn = std::stoi(argv[4]), steps = std::stoi(argv[5]);
        int replicas = std::stoi(argv[6]), budget = std::stoi(argv[7]);
        if ((R == 0 && H != 0) || (R != 0 && R < 3) || H < R || H > 64 || burn < 0 ||
            steps < 1 || replicas < 2 || budget < 1) throw std::invalid_argument("invalid parameters");
        Lattice graph = R == 0 ? square() : Lattice(H,0,0);
        Probe p(graph,R);
        std::cout << std::setprecision(17);
        measure(graph,p,std::stoull(argv[3]),burn,steps,replicas,budget);
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}
