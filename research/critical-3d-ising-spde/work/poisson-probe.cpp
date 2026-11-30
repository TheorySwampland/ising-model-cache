// A Poisson soup of independent zero-field, two-source native parity components.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <memory>
#include <string>

constexpr double beta = 0.221654626;
constexpr double oversampling = 2.;
constexpr int moment_replicas = 8;
using Pair = std::array<double, 2>;

uint64_t mix_seed(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

struct Mark {
    int vertex;
    double weight;
    Pair s;
};

struct Particle {
    std::vector<int> vertices;
    Pair keep;
};

struct Observation {
    double variance = 0, intensity = 0, pressure_factor = 0, second = 0, fourth = 0;
    double number = 0, pair_count = 0, collision = 0;
    void add(const Observation& o) {
        variance += o.variance;
        intensity += o.intensity;
        pressure_factor += o.pressure_factor;
        second += o.second;
        fourth += o.fourth;
        number += o.number;
        pair_count += o.pair_count;
        collision += o.collision;
    }
};

bool intersects(const std::vector<int>& a, const std::vector<int>& b) {
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] == b[j]) return true;
        if (a[i] < b[j]) ++i;
        else ++j;
    }
    return false;
}

// Integrate the independent thinning exactly on this finite overlap graph.
double collision_after_thinning(const std::vector<Particle>& particles,
                                const std::vector<std::vector<size_t>>& neighbors,
                                std::vector<bool>& retained, size_t i, int h) {
    while (i < particles.size() && neighbors[i].empty()) ++i;
    if (i == particles.size()) return 0;
    double keep = particles[i].keep[h];
    double on = 1.;
    if (std::none_of(neighbors[i].begin(), neighbors[i].end(),
                     [&](size_t j) { return j < i && retained[j]; })) {
        retained[i] = true;
        on = collision_after_thinning(particles, neighbors, retained, i+1, h);
        retained[i] = false;
    }
    return keep * on + (1-keep) * collision_after_thinning(particles, neighbors, retained, i+1, h);
}

class Probe {
    const Lattice& graph;
    int burn;
    uint64_t base_seed;
    RNG proposals, parity_bits;
    Pair k, diagonal{}, log_normalizer{};
    std::vector<Mark> marks;
    std::vector<double> cumulative, raw_mass;
    std::vector<Pair> s_mass;
    std::vector<int> roots, visited, stack;
    int traversal = 0;
    std::poisson_distribution<int> poisson;
    std::vector<std::unique_ptr<FKSampler>> replicas;
    std::vector<int> completed;
    int iteration = 0;

    FKSampler& replica(size_t i) {
        if (i == replicas.size()) {
            auto fk = std::make_unique<FKSampler>(graph, beta, mix_seed(base_seed + i + 1));
            for (int j = 0; j < burn; ++j) fk->sweep(false);
            replicas.push_back(std::move(fk));
            completed.push_back(0);
        }
        // At soup t every participating chain is observed at deterministic
        // MCMC time burn+t, including a replica first needed late in the run.
        for (int t = completed[i]+1; t < iteration; ++t) replicas[i]->sweep(false);
        completed[i] = iteration;
        return *replicas.at(i);
    }

    const Mark& endpoint() {
        double u = proposals.unit() * cumulative.back();
        auto it = std::upper_bound(cumulative.begin(), cumulative.end(), u);
        return marks.at(std::min(static_cast<size_t>(it-cumulative.begin()), marks.size()-1));
    }

    void moments(FKSampler& fk, std::array<Observation, 2>& out) {
        roots.clear();
        for (const auto& mark : marks) {
            int r = fk.d.root(mark.vertex);
            if (raw_mass[r] == 0) roots.push_back(r);
            raw_mass[r] += mark.weight;
            for (int h = 0; h < 2; ++h) s_mass[r][h] += mark.s[h];
        }
        double variance = 0;
        Pair second{}, fourth_power{}, log_product{};
        for (int r : roots) {
            variance += raw_mass[r]*raw_mass[r];
            for (int h = 0; h < 2; ++h) {
                double sq = s_mass[r][h]*s_mass[r][h];
                second[h] += sq;
                fourth_power[h] += sq*sq;
                log_product[h] += std::log(std::cosh(k[h]*raw_mass[r]));
            }
            raw_mass[r] = 0;
            s_mass[r] = {};
        }
        for (int h = 0; h < 2; ++h) {
            auto& obs = out[h];
            obs.variance += variance / moment_replicas;
            obs.intensity += (second[h]-diagonal[h]) / (2*moment_replicas);
            obs.pressure_factor += std::exp(log_product[h]-log_normalizer[h]) / moment_replicas;
            obs.second += second[h] / moment_replicas;
            obs.fourth += (3*second[h]*second[h] - 2*fourth_power[h]) / moment_replicas;
        }
    }

    Particle native(FKSampler& fk, const Mark& a, const Mark& b) {
        // Projecting a component consumes fresh bits independently of the
        // physical trajectories, even when projections are scheduled sparsely.
        std::swap(fk.rng, parity_bits);
        auto current = fk.parity(a.vertex, b.vertex);
        std::swap(fk.rng, parity_bits);
        ++traversal;
        stack.clear();
        stack.push_back(a.vertex);
        visited[a.vertex] = traversal;
        Particle out;
        while (!stack.empty()) {
            int v = stack.back();
            stack.pop_back();
            out.vertices.push_back(v);
            for (int e : graph.adj[v]) {
                if (e < 0 || !current.odd[e]) continue;
                int w = graph.edge[e].a ^ graph.edge[e].b ^ v;
                if (visited[w] == traversal) continue;
                visited[w] = traversal;
                stack.push_back(w);
            }
        }
        if (visited[b.vertex] != traversal) throw std::logic_error("missing second odd endpoint");
        std::sort(out.vertices.begin(), out.vertices.end());
        for (int h = 0; h < 2; ++h)
            out.keep[h] = (a.s[h]/a.s[1]) * (b.s[h]/b.s[1]) / oversampling;
        return out;
    }

public:
    Probe(const Lattice& g, const Source& source, Pair field, uint64_t seed, int warmup)
        : graph(g), burn(warmup), base_seed(seed), proposals(mix_seed(seed)), parity_bits(mix_seed(~seed)), k(field),
          raw_mass(g.point.size()), s_mass(g.point.size()), visited(g.point.size()) {
        double sum = 0;
        for (auto site : source) {
            Mark m{site.u, site.w, {}};
            for (int h = 0; h < 2; ++h) {
                m.s[h] = std::tanh(k[h]*site.w);
                diagonal[h] += m.s[h]*m.s[h];
                log_normalizer[h] += std::log(std::cosh(k[h]*site.w));
            }
            sum += m.s[1];
            cumulative.push_back(sum);
            marks.push_back(m);
        }
        poisson = std::poisson_distribution<int>(oversampling*sum*sum/2);
    }

    std::array<Observation, 2> sample() {
        std::array<Observation, 2> out{};
        ++iteration;
        int candidates = poisson(proposals.rng);
        std::vector<Particle> particles;
        for (int i = 0; i < std::max(candidates, moment_replicas); ++i) {
            auto& fk = replica(i);
            fk.sweep(i < candidates);
            if (i < moment_replicas) moments(fk, out);
            if (i >= candidates) continue;
            const auto& a = endpoint();
            const auto& b = endpoint();
            if (a.vertex != b.vertex && fk.d.root(a.vertex) == fk.d.root(b.vertex))
                particles.push_back(native(fk, a, b));
        }
        std::vector<std::vector<size_t>> neighbors(particles.size());
        for (size_t i = 0; i < particles.size(); ++i) {
            for (int h = 0; h < 2; ++h) out[h].number += particles[i].keep[h];
            for (size_t j = 0; j < i; ++j) {
                if (!intersects(particles[i].vertices, particles[j].vertices)) continue;
                neighbors[i].push_back(j);
                neighbors[j].push_back(i);
                for (int h = 0; h < 2; ++h)
                    out[h].pair_count += particles[i].keep[h]*particles[j].keep[h];
            }
        }
        std::vector<bool> retained(particles.size());
        for (int h = 0; h < 2; ++h)
            out[h].collision = collision_after_thinning(particles, neighbors, retained, 0, h);
        return out;
    }
};

Lattice complete_four() {
    Lattice g(0,0,0);
    g.point.resize(4);
    g.adj.resize(4);
    for (auto& row : g.adj) row.fill(-1);
    std::array<int,4> degree{};
    for (int u = 0; u < 4; ++u) for (int v = u+1; v < 4; ++v) {
        int e = static_cast<int>(g.edge.size());
        g.edge.push_back({u,v});
        g.adj[u][degree[u]++] = g.adj[v][degree[v]++] = e;
    }
    return g;
}

int main(int argc, char** argv) {
    try {
        if (argc != 9) throw std::invalid_argument("R H seed burn blocks soups_per_block k_low k_high");
        int R = std::stoi(argv[1]), H = std::stoi(argv[2]), burn = std::stoi(argv[4]);
        int blocks = std::stoi(argv[5]), draws = std::stoi(argv[6]);
        auto seed = std::stoull(argv[3]);
        Pair k{std::stod(argv[7]), std::stod(argv[8])};
        if ((R == 0 && H != 0) || (R != 0 && R < 3) || H < R || H > 64 || burn < 0 ||
            blocks < 1 || draws < 1 || !(0 < k[0] && k[0] <= k[1] && std::isfinite(k[1])))
            throw std::invalid_argument("invalid experiment parameters");
        Lattice g = R == 0 ? complete_four() : Lattice(H,0,0);
        Source source;
        if (R == 0) {
            source = {{0,.65},{1,.35},{2,.4},{3,.6}};
        } else {
            source = profile(g,R,-.42,0,.35);
            auto right = profile(g,R,.42,0,.35);
            source.insert(source.end(), right.begin(), right.end());
        }
        Probe probe(g, source, k, seed, burn);
        std::cout << std::setprecision(17);
        for (int b = 0; b < blocks; ++b) {
            std::array<Observation,2> sums{};
            for (int n = 0; n < draws; ++n) {
                auto sample = probe.sample();
                for (int h = 0; h < 2; ++h) sums[h].add(sample[h]);
            }
            for (int h = 0; h < 2; ++h) {
                const auto& o = sums[h];
                std::cout << b << ',' << draws << ',' << k[h] << ',' << o.variance/draws
                          << ',' << o.intensity/draws << ',' << o.pressure_factor/draws
                          << ',' << o.second/draws << ',' << o.fourth/draws << ',' << o.number/draws
                          << ',' << o.pair_count/draws << ',' << o.collision/draws << '\n';
            }
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
