#include "window-link.hpp"

#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>

struct WindowCounts {
    int trials = 0, both = 0, link = 0, rankSum = 0, rankTwo = 0, zeros = 0;
    std::array<int,3> opportunities{}, linked{};
    void record(const WindowLink::Result& result, int ties) {
        ++trials;
        zeros += ties;
        if (!result.eligible()) return;
        ++both;
        int k = std::min(result.positive,result.negative);
        int bin = k < 8 ? 0 : (k < 32 ? 1 : 2);
        ++opportunities[bin];
        linked[bin] += result.rank > 0;
        link += result.rank > 0;
        rankTwo += result.rank >= 2;
        rankSum += result.rank;
    }
    void write() const {
        for (int value : {trials,both,link,rankSum,rankTwo,zeros}) std::cout << ',' << value;
        for (int bin = 0; bin < 3; ++bin) std::cout << ',' << opportunities[bin] << ',' << linked[bin];
    }
};

int classify(bool tunnels) {
    WindowLink window;
    WindowLink::Signs signs;
    std::string line;
    while (std::getline(std::cin,line)) {
        if (line.size() != signs.size()) throw std::invalid_argument("expected one nine-cube sign grid");
        for (size_t v = 0; v < signs.size(); ++v) {
            if (line[v] != '+' && line[v] != '-' && line[v] != '.') throw std::invalid_argument("unknown sign");
            signs[v] = line[v] == '+' ? 1 : (line[v] == '-' ? -1 : 0);
        }
        const auto a = window.measure(signs,tunnels);
        std::cout << a.positive << ',' << a.negative << ',' << a.rank;
        if (tunnels) std::cout << ',' << a.positiveTunnels << ',' << a.negativeTunnels;
        std::cout << '\n';
    }
    return 0;
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--classify") return classify(false);
    if (argc == 2 && std::string(argv[1]) == "--classify-tunnels") return classify(true);
    const bool tunnels = argc == 11 && std::string(argv[10]) == "tunnels";
    if (argc != 10 && !tunnels) throw std::invalid_argument("window-probe MODEL M S SEED COLD WARMUP RECORDS SKIP PLACEMENTS [tunnels]");
    const std::string model = argv[1];
    const int m = std::stoi(argv[2]), spacing = std::stoi(argv[3]), cold = std::stoi(argv[5]);
    const int warm = std::stoi(argv[6]), records = std::stoi(argv[7]), skip = std::stoi(argv[8]);
    const int placements = std::stoi(argv[9]);
    if ((model != "ising" && model != "gaussian") || m < WindowLink::side || spacing < 1 || spacing > 8 ||
        (cold != 0 && cold != 1) || records < 4 || records%4 || skip < 1 || warm < 0 || placements < 1)
        throw std::invalid_argument("invalid sampling settings");
    Rng seeds(std::stoull(argv[4]));
    Lattice grid(m,spacing);
    Chain first(grid,seeds(),cold,0.221654626), second(grid,seeds(),cold,0.221654626);
    Rng shifts(seeds());
    if (model == "ising") { first.update(warm); second.update(warm); }
    std::uniform_int_distribution<int> shift(0,m-1), rotate(0,2);
    WindowLink window;
    std::array<WindowLink::Signs,4> signs;
    std::map<std::pair<int,int>,std::array<int,2>> hist[2];
    if (tunnels) std::cout << "law,tmin,tmax,trials,link\n";
    else {
        std::cout << "quarter,m2_sum";
        for (const std::string law : {"raw","mix"})
            for (const char* metric : {"trials","both","link","rank_sum","rank_two","zeros","h0","j0","h1","j1","h2","j2"})
                std::cout << ',' << law << '_' << metric;
        std::cout << '\n' << std::setprecision(17);
    }
    for (int quarter = 0; quarter < 4; ++quarter) {
        WindowCounts counts[2];
        double moment = 0;
        for (int record = 0; record < records/4; ++record) {
            Field a = first.read(model,skip), b = second.read(model,skip);
            double sum = 0;
            for (size_t k = 0; k < a.size(); ++k) sum += a[k]*a[k]+b[k]*b[k];
            moment += sum/(2*a.size());
            for (int rep = 0; rep < placements; ++rep) {
                Point origin{shift(shifts),shift(shifts),shift(shifts)};
                const int rot = rotate(shifts);
                std::array<int,3> axis;
                for (int i = 0; i < 3; ++i) axis[i] = (i+rot)%3;
                int ties[4]{};
                for (int z=0; z<WindowLink::side; ++z) for (int y=0; y<WindowLink::side; ++y) for (int x=0; x<WindowLink::side; ++x) {
                    Point point = origin;
                    point[axis[0]] += x; point[axis[1]] += y; point[axis[2]] += z;
                    const int k = index(point,m), v = WindowLink::site({x,y,z});
                    const double values[4] = {a[k],b[k],a[k]+b[k],a[k]-b[k]};
                    for (int t = 0; t < 4; ++t) {
                        signs[t][v] = (values[t] > 0) - (values[t] < 0);
                        ties[t] += values[t] == 0;
                    }
                }
                for (int t = 0; t < 4; ++t) {
                    const auto readout = window.measure(signs[t],tunnels);
                    if (!tunnels) { counts[t/2].record(readout,ties[t]); continue; }
                    int a = readout.positiveTunnels, b = readout.negativeTunnels;
                    if (a > b) std::swap(a,b);
                    if (readout.eligible() && a < readout.rank) throw std::logic_error("pairing exceeds tunnel dimension");
                    auto& bin = hist[t/2][{a,b}];
                    ++bin[0]; bin[1] += readout.rank > 0;
                }
            }
        }
        if (!tunnels) {
            std::cout << quarter << ',' << moment;
            for (const auto& count : counts) count.write();
            std::cout << '\n';
        }
    }
    if (tunnels) for (int i = 0; i < 2; ++i) for (const auto& [key,n] : hist[i])
        std::cout << (i ? "mix" : "raw") << ',' << key.first << ',' << key.second << ',' << n[0] << ',' << n[1] << '\n';
}
