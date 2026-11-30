// Reuse the two archived physical-clock implementations without changing their CLI or snapshots.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

namespace archived {
#include "annular-interval.cpp"
}

namespace {
constexpr int shell_radius=8, pilot_trials=8, production_trials=288;
void timing() {
    const auto g=archived::interval::simulation_shell(shell_radius);
    const auto cpu=std::clock();
    const auto wall=std::chrono::steady_clock::now();
    // The dependent outcome is discarded. This arm is disjoint from the
    // production arm even if both start at trial index zero.
    for (int i=0;i<pilot_trials;++i)
        (void)archived::interval::trial(g,shell_radius,18,i);
    std::cout<<"blind_trials,"<<pilot_trials<<",cpu_seconds,"<<std::setprecision(9)
             <<double(std::clock()-cpu)/CLOCKS_PER_SEC<<",wall_seconds,"
             <<std::chrono::duration<double>(std::chrono::steady_clock::now()-wall).count()<<'\n';
}
}

int main(int argc,char** argv) {
    try {
        if (argc==2 && std::string(argv[1])=="timing") { timing();return 0; }
        if (argc==2 && std::string(argv[1])=="check") { archived::interval::audit();return 0; }
        if (argc==3 && std::string(argv[1])=="run") {
            archived::interval::simulate(argv[2],shell_radius,production_trials);return 0;
        }
        std::cerr<<"usage: annular-eight timing | check | run NEW_CSV\n";return 2;
    } catch(const std::exception& error) {
        std::cerr<<error.what()<<'\n';return 1;
    }
}
