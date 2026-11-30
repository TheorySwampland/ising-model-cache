// Field Swendsen--Wang updates and native odd-component measurements.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <string>

constexpr double inverse_temperature = 0.221654626;

struct Mark {
    int vertex, side;
    double weight, odd_probability;
    std::vector<double> endpoint_weight;
};

struct Cluster {
    std::vector<int> marks;
    std::array<double, 2> mass{};
};

struct Moment {
    double total_second = 0, left = 0, right = 0, cross = 0, endpoint = 0;
    double two = 0, multiple = 0, raw = 0, extra_capacity = 0;
    void accumulate(const Moment& m) {
        total_second += m.total_second;
        left += m.left;
        right += m.right;
        cross += m.cross;
        endpoint += m.endpoint;
        two += m.two;
        multiple += m.multiple;
        raw += m.raw;
        extra_capacity += m.extra_capacity;
    }
};

double log_cosh(double x) {
    return std::abs(x) + std::log1p(std::exp(-2 * std::abs(x))) - std::log(2.);
}

class Experiment {
    FKSampler fk;
    DSU odd;
    std::vector<Mark> marks;
    std::vector<Cluster> clusters;
    std::vector<int> roots, endpoints, sampled;
    std::vector<std::array<int, 2>> counts;
    std::vector<double> amplitudes;
    double field;

    void group_marks() {
        for (int root : roots) {
            clusters[root].marks.clear();
            clusters[root].mass = {};
        }
        roots.clear();
        for (int j = 0; j < static_cast<int>(marks.size()); ++j) {
            const auto& mark = marks[j];
            int root = fk.d.root(mark.vertex);
            auto& cluster = clusters[root];
            if (cluster.marks.empty()) roots.push_back(root);
            cluster.marks.push_back(j);
            cluster.mass[mark.side] += mark.weight;
        }
    }

    int parity_count() {
        if (endpoints.empty()) return 0;
        // Start from a uniform cycle-space sample. One fixed forest correction
        // maps it bijectively to subgraphs with the prescribed odd vertices.
        auto current = fk.parity(0, 0);
        std::fill(fk.target.begin(), fk.target.end(), 0);
        for (int j : endpoints) fk.target[marks[j].vertex] = 1;
        for (auto it = fk.order.rbegin(); it != fk.order.rend(); ++it) {
            int v = *it;
            if (!fk.target[v]) continue;
            int e = fk.parent[v];
            if (e < 0) throw std::logic_error("odd number of marks in physical FK cluster");
            current.odd[e] ^= 1;
            fk.target[fk.g.edge[e].a ^ fk.g.edge[e].b ^ v] ^= 1;
        }
        odd.clear();
        for (int e = 0; e < static_cast<int>(current.odd.size()); ++e)
            if (current.odd[e]) odd.join(fk.g.edge[e].a, fk.g.edge[e].b);
        for (int j : endpoints) counts[odd.root(marks[j].vertex)] = {};
        for (int j : endpoints) ++counts[odd.root(marks[j].vertex)][marks[j].side];
        int result = 0;
        for (int j : endpoints) {
            if (marks[j].side != 0) continue;
            const auto& c = counts[odd.root(marks[j].vertex)];
            if (c[0] == 1 && c[1] == 1) ++result;
        }
        return result;
    }

    void sample_cluster_marks(const Cluster& cluster, Moment& m) {
        if (cluster.mass[0] == 0 || cluster.mass[1] == 0) return;
        // Conditional on ordinary FK bonds, the odd vertices in each cluster
        // are independent Bernoulli trials conditioned to have even parity.
        std::array<double, 2> odds{};
        double log_product = 0;
        for (int j : cluster.marks) {
            const auto& mark = marks[j];
            odds[mark.side] += field * mark.endpoint_weight.front();
            log_product += log_cosh(field * mark.weight);
        }
        double total = cluster.mass[0] + cluster.mass[1];
        m.two += odds[0] * odds[1] * std::exp(log_product - log_cosh(field * total));
        int left = 0;
        do {
            sampled.clear();
            left = 0;
            for (int j : cluster.marks) {
                if (fk.rng.unit() < marks[j].odd_probability) {
                    sampled.push_back(j);
                    left += marks[j].side == 0;
                }
            }
        } while (sampled.size() % 2 != 0);
        if (left == 0 || left == static_cast<int>(sampled.size())) return;
        if (sampled.size() == 2) {
            ++m.raw;
        } else {
            m.extra_capacity += std::min(left, static_cast<int>(sampled.size())-left);
            endpoints.insert(endpoints.end(), sampled.begin(), sampled.end());
        }
    }

public:
    Experiment(const Lattice& graph, const Source& left, const Source& right,
               const std::vector<double>& k, bool use_field, uint64_t seed)
        : fk(graph, inverse_temperature, seed), odd(graph.point.size()),
          clusters(graph.point.size()), counts(graph.point.size()), amplitudes(k),
          field(use_field ? k.at(0) : 0) {
        std::vector<bool> occupied(graph.point.size());
        for (int side = 0; side < 2; ++side) {
            for (auto site : side == 0 ? left : right) {
                if (occupied[site.u]) throw std::logic_error("overlapping sources");
                occupied[site.u] = true;
                Mark mark{site.u, side, site.w, -std::expm1(-2*field*site.w)/2, {}};
                for (double z : amplitudes)
                    mark.endpoint_weight.push_back(z > 0 ? std::tanh(z*site.w)/z : site.w);
                marks.push_back(mark);
            }
        }
    }

    std::vector<Moment> update(bool measure) {
        fk.sweep(field != 0 && measure);
        if (!measure && field == 0) return {};
        group_marks();
        Moment base;
        double conditional_variance = 0, conditional_cross = 0;
        std::vector<double> ceiling(amplitudes.size());
        endpoints.clear();
        for (int root : roots) {
            const auto& cluster = clusters[root];
            double l = cluster.mass[0], r = cluster.mass[1];
            double t = std::tanh(field * (l+r));
            if (field != 0) fk.color[root] = fk.rng.unit() < (1+t)/2;
            if (!measure) continue;
            base.left += l*t;
            base.right += r*t;
            conditional_variance += (l+r)*(l+r)*(1-t*t);
            conditional_cross += l*r*(1-t*t);
            if (field != 0) {
                sample_cluster_marks(cluster, base);
            } else if (l != 0 && r != 0) {
                for (size_t h = 0; h < amplitudes.size(); ++h) {
                    std::array<double, 2> pair{};
                    for (int j : cluster.marks) pair[marks[j].side] += marks[j].endpoint_weight[h];
                    ceiling[h] += pair[0] * pair[1];
                }
            }
        }
        if (field != 0)
            for (int i = 0; i < static_cast<int>(fk.spin.size()); ++i)
                fk.spin[i] = fk.color[fk.d.root(i)];
        if (!measure) return {};
        base.total_second = conditional_variance + (base.left+base.right)*(base.left+base.right);
        base.cross = conditional_cross + base.left*base.right;
        base.multiple = parity_count();
        base.raw += base.multiple;
        std::vector<Moment> result(amplitudes.size(), base);
        for (size_t h = 0; h < result.size(); ++h) result[h].endpoint = ceiling[h];
        return result;
    }
};

Lattice exact_square() {
    Lattice g(0, 0, 0);
    g.point = {{0,0,0}, {1,0,0}, {1,1,0}, {0,1,0}};
    g.edge = {{0,1}, {1,2}, {2,3}, {3,0}};
    g.adj.resize(4);
    for (auto& row : g.adj) row.fill(-1);
    for (int i = 0; i < 4; ++i) {
        g.adj[i][0] = i;
        g.adj[i][1] = (i+3) % 4;
    }
    return g;
}

int main(int argc, char** argv) {
    try {
        if (argc < 9) throw std::invalid_argument("mode R H seed burn blocks samples_per_block field...");
        std::string mode = argv[1];
        int R = std::stoi(argv[2]), half = std::stoi(argv[3]), burn = std::stoi(argv[5]);
        int blocks = std::stoi(argv[6]), draws = std::stoi(argv[7]);
        auto seed = std::stoull(argv[4]);
        std::vector<double> k;
        for (int i = 8; i < argc; ++i) k.push_back(std::stod(argv[i]));
        if ((mode != "zero" && mode != "field") || (R != 0 && R < 3) || half < R || half > 64 ||
            (R == 0 && half != 0) ||
            blocks <= 0 || draws <= 0 || burn < 0 ||
            (mode == "field" && (k.size() != 1 || k[0] <= 0)))
            throw std::invalid_argument("invalid experiment parameters");
        for (double z : k)
            if (!(z >= 0 && std::isfinite(z))) throw std::invalid_argument("invalid field");
        // R=0 exercises this same sampler on the calibration square.
        Lattice graph = R == 0 ? exact_square() : Lattice(half, 0, 0);
        auto left = R == 0 ? Source{{0,.65}, {1,.35}} : profile(graph, R, -.42, 0, .35);
        auto right = R == 0 ? Source{{2,.4}, {3,.6}} : profile(graph, R, .42, 0, .35);
        Experiment experiment(graph, left, right, k, mode == "field", seed);
        for (int i = 0; i < burn; ++i) experiment.update(false);
        std::cout << std::setprecision(17);
        for (int b = 0; b < blocks; ++b) {
            std::vector<Moment> total(k.size());
            for (int i = 0; i < draws; ++i) {
                auto obs = experiment.update(true);
                for (size_t h = 0; h < k.size(); ++h) total[h].accumulate(obs[h]);
            }
            for (size_t h = 0; h < k.size(); ++h) {
                const auto& m = total[h];
                std::cout << b << ',' << draws << ',' << k[h] << ',' << m.total_second/draws
                          << ',' << m.left/draws << ',' << m.right/draws << ',' << m.cross/draws
                          << ',' << m.endpoint/draws << ',' << m.two/draws << ',' << m.multiple/draws
                          << ',' << m.raw/draws << ',' << m.extra_capacity/draws << '\n';
            }
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
