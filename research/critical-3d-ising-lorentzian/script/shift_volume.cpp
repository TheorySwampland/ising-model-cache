// Distinct relative translations of two native current components in a free cube.
#include "../../critical-3d-ising-current-numerics/work/worm.hpp"
#include <string>

struct Trace {
    std::vector<Point> path, component;
};

Trace trace(const Lattice& grid, const std::vector<unsigned char>& odd,
            int source, int sink, bool rotate) {
    std::vector<int> parent(grid.point.size(), -1), queue{source};
    parent[source] = source;
    for (size_t i = 0; i < queue.size(); ++i) {
        int u = queue[i];
        for (int e : grid.adj[u]) {
            if (e < 0 || !odd[e]) continue;
            int v = grid.edge[e].a ^ grid.edge[e].b ^ u;
            if (parent[v] >= 0) continue;
            parent[v] = u;
            queue.push_back(v);
        }
    }
    if (parent[sink] < 0) throw std::logic_error("source path missing");
    auto point = [&](int u) {
        Point p = grid.point[u];
        return rotate ? Point{-p.y, p.x, p.z} : p;
    };
    Trace out;
    for (int u : queue) out.component.push_back(point(u));
    for (int u = sink; ; u = parent[u]) {
        out.path.push_back(point(u));
        if (u == source) break;
    }
    return out;
}

struct Volume {
    int all = 0, separated = 0, thick = 0, eligible = 0;
    double energy = 0, separated_energy = 0, separated_mass = 0;
};

class Differences {
    int r, width;
    std::vector<unsigned int> multiplicity;
    std::vector<int> touched, fiber;

    bool separated(int x, int y) const {
        // All four projected endpoint differences agree modulo r.
        return 8 * std::max(std::abs(x - r/2), std::abs(y - r/2)) > r;
    }
public:
    explicit Differences(int radius) : r(radius), width(4 * r + 1),
        multiplicity(width * width * width), fiber(r * r) {}

    Volume count(const std::vector<Point>& red, const std::vector<Point>& blue) {
        std::fill(fiber.begin(), fiber.end(), 0);
        touched.clear();
        for (Point a : red) for (Point b : blue) {
            int x = a.x - b.x + 2 * r, y = a.y - b.y + 2 * r;
            int index = (x * width + y) * width + a.z - b.z + 2 * r;
            if (multiplicity[index]++ != 0) continue;
            touched.push_back(index);
            ++fiber[(x % r) * r + y % r];
        }
        Volume out;
        out.all = static_cast<int>(touched.size());
        for (int x = 0; x < r; ++x) for (int y = 0; y < r; ++y) {
            int n = fiber[x * r + y];
            if (n == 0) throw std::logic_error("missing projected coset");
            if (!separated(x, y)) continue;
            ++out.eligible;
            out.separated += n;
            if (n >= r) ++out.thick;
        }
        double pairs = static_cast<double>(red.size()) * blue.size();
        for (int index : touched) {
            double mass = multiplicity[index] / pairs;
            double energy = (r * r * r) * mass * mass;
            out.energy += energy;
            int x = (index / width / width) % r, y = (index / width % width) % r;
            if (separated(x, y)) {
                out.separated_mass += mass;
                out.separated_energy += energy;
            }
            multiplicity[index] = 0;
        }
        if (out.separated_mass * out.separated_mass * (r * r * r) >
            out.separated * out.separated_energy * (1 + 1e-8)) throw std::logic_error("energy bound failed");
        return out;
    }
};

struct ConditionalCluster {
    FKSampler fk;
    int a, c;
    double t;
    std::vector<unsigned char> odd;

    ConditionalCluster(const Lattice& g, double beta, int source, int sink, uint64_t seed)
        : fk(g, beta, seed), a(source), c(sink), t(std::tanh(beta)),
          odd(WormSampler(g, beta, a, c, seed ^ 0x16d943e307c37a55ULL).odd) {}

    void sweep() {
        fk.d.clear();
        fk.forest.clear();
        fk.chord.clear();
        for (int j = 0; j < static_cast<int>(odd.size()); ++j) {
            if (!odd[j] && fk.rng.unit() >= t) continue;
            auto e = fk.g.edge[j];
            (fk.d.join(e.a, e.b) ? fk.forest : fk.chord).push_back(j);
        }
        odd = fk.parity(a, c).odd;
    }
};

int main(int argc, char** argv) {
    if (argc != 8) {
        std::cerr << "usage: shift_volume R beta samples seed worm|fk|conditional warm gap\n";
        return 2;
    }
    const int r = std::stoi(argv[1]), samples = std::stoi(argv[3]);
    const double beta = std::stod(argv[2]);
    const uint64_t seed = std::stoull(argv[4]);
    const std::string method = argv[5];
    const int warm = std::stoi(argv[6]), gap = std::stoi(argv[7]);
    if (r < 2 || r > 60 || r % 2 || !(beta > 0) || samples < 1 || warm < 0 ||
        gap < 1 || (method != "worm" && method != "fk" && method != "conditional")) return 2;
    Lattice grid(r, r, r);
    const int a = grid.id(-r/2, 0, -r/2), c = grid.id(r/2, 0, r/2);
    const uint64_t second = seed ^ 0xb951afdbc4892067ULL;
    Differences difference(r);
    std::cout << std::setprecision(10) << "R beta seed sample path_a path_b component_a component_b "
                 "path_all path_separated path_thick component_all component_separated "
                 "component_thick eligible path_energy path_separated_mass path_separated_energy "
                 "component_energy component_separated_mass component_separated_energy\n";
    auto record = [&](int i, const auto& first, const auto& other) {
        auto red = trace(grid, first, a, c, false);
        auto blue = trace(grid, other, a, c, true);
        auto p = difference.count(red.path, blue.path);
        auto s = difference.count(red.component, blue.component);
        if (p.separated > s.separated || p.thick > s.thick) throw std::logic_error("inclusion failed");
        std::cout << r << ' ' << beta << ' ' << seed << ' ' << i << ' '
                  << red.path.size() << ' ' << blue.path.size() << ' '
                  << red.component.size() << ' ' << blue.component.size() << ' '
                  << p.all << ' ' << p.separated << ' ' << p.thick << ' '
                  << s.all << ' ' << s.separated << ' ' << s.thick << ' ' << p.eligible << ' '
                  << p.energy << ' ' << p.separated_mass << ' ' << p.separated_energy
                  << ' ' << s.energy << ' ' << s.separated_mass << ' ' << s.separated_energy << '\n';
    };
    if (method == "worm") {
        WormSampler red(grid, beta, a, c, seed), blue(grid, beta, a, c, second);
        red.warm(warm);
        blue.warm(warm);
        for (int i = 0; i < samples; ++i) {
            red.next_trace(gap);
            blue.next_trace(gap);
            record(i, red.odd, blue.odd);
        }
    } else if (method == "fk") {
        FKSampler red(grid, beta, seed), blue(grid, beta, second);
        Source start{{a,1}}, finish{{c,1}};
        for (int j = 0; j < warm; ++j) { red.sweep(false); blue.sweep(false); }
        for (int i = 0; i < samples; ++i) {
            Current one = red.draw(start, finish, gap), two = blue.draw(start, finish, gap);
            record(i, one.odd, two.odd);
        }
    } else {
        ConditionalCluster red(grid, beta, a, c, seed), blue(grid, beta, a, c, second);
        for (int j = 0; j < warm; ++j) { red.sweep(); blue.sweep(); }
        for (int i = 0; i < samples; ++i) {
            for (int j = 0; j < gap; ++j) { red.sweep(); blue.sweep(); }
            record(i, red.odd, blue.odd);
        }
    }
}
