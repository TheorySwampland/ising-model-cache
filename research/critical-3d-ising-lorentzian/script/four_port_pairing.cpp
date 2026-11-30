#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include "port_pairing.hpp"

int main(int argc,char** argv) {
    if (argc!=8) {std::cerr<<"usage: four_port_pairing R half beta burn samples seed draws\n"; return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta); int draws=std::stoi(argv[7]);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta)
            || burn<1 || samples<1 || draws<1 || draws>64) return 2;
    auto seed=std::stoull(argv[6]);
    RNG streams(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,streams.rng(),a,b,1,true),two(g,beta,streams.rng(),c,d,1,true);
    Substrate graph(g); RNG fill(streams.rng()),color(streams.rng()),parity(streams.rng());
    std::vector<int> widths{0,2,4,8,16,32,-1}; // 0 for square boundaries, -1 for the full cycle space
    for (int j=0;j<burn;++j) {one.sweep(); two.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample draws physical four width native alternate "
             <<"escape swap near_one near_two\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {one.sweep(); two.sweep();}
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        bool physical=graph.lift(x,y,t*t,-std::expm1(-2*beta),fill,color),four=false;
        std::array<int,4> marks{}; std::vector<std::pair<int,int>> edges;
        std::vector<PairChange> results(widths.size());
        if (graph.marked({x.a,x.b,y.a,y.b},edges,marks)) {
            for (const auto& block:active_blocks(graph.size(),edges,marks)) if (block.port.size()==4) {
                if (four) throw std::logic_error("two four-port centers in one marked tree");
                four=true;
                PortPairing probe(block,graph,h);
                results=probe.sample(widths,draws,parity);
            }
        }
        for (size_t j=0;j<widths.size();++j) {
            auto z=results[j];
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<draws<<' '
                     <<physical<<' '<<four<<' '<<widths[j]<<' '<<z.native<<' '<<z.alternate_native<<' '
                     <<z.escape<<' '<<z.swap<<' '<<z.near_one<<' '<<z.near_two<<'\n';
        }
    }
}
