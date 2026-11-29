// Fixed-disorder magnetic two-point functions, averaged with the original mask law.
#include "magnetic_ball.hpp"
#include "tree_cut.hpp"
#include "spin_replica.hpp"
#include <string>

class CoupledSweep {
    const Lattice& grid;
    double probability;
    RNG rng;
    std::vector<unsigned char> coins,cut_bond;
public:
    SpinReplica intact,perforated;
    CoupledSweep(const Lattice& g,double beta,uint64_t seed) : grid(g),
        probability(-std::expm1(-2*beta)),rng(seed),coins(g.point.size()),cut_bond(g.edge.size()),
        intact(static_cast<int>(g.point.size())),perforated(static_cast<int>(g.point.size())) {}

    void start(const std::vector<int>& leaves) {
        std::fill(cut_bond.begin(),cut_bond.end(),0);
        for (int v : leaves) for (int e : grid.adj[v]) if (e>=0) cut_bond[e]=1;
        for (size_t i=0;i<coins.size();++i) intact.spin[i]=perforated.spin[i]=rng.bit();
    }
    void sweep() {
        intact.cluster.clear();
        perforated.cluster.clear();
        for (size_t i=0;i<grid.edge.size();++i) {
            auto e=grid.edge[i];
            bool full=intact.spin[e.a]==intact.spin[e.b];
            bool kept=!cut_bond[i] && perforated.spin[e.a]==perforated.spin[e.b];
            if ((!full && !kept) || rng.unit()>=probability) continue;
            if (full) intact.cluster.join(e.a,e.b);
            if (kept) perforated.cluster.join(e.a,e.b);
        }
        for (auto& c : coins) c=rng.bit();
        intact.recolor(coins);
        perforated.recolor(coins);
    }
};

int main(int argc,char** argv) {
    if (!(argc==9 || (argc==10 && std::string(argv[9])=="layer"))) {
        std::cerr<<"usage: slab_deletion R half beta power masks burn sweeps seed [layer]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),masks=std::stoi(argv[5]);
    int burn=std::stoi(argv[6]),sweeps=std::stoi(argv[7]);
    double beta=std::stod(argv[3]),power=std::stod(argv[4]);
    uint64_t seed=std::stoull(argv[8]);
    if (r<1 || r>256 || h<1 || h>70 || masks<1 || burn<0 || sweeps<1 ||
        !(beta>0 && power>0) || !std::isfinite(beta+power)) return 2;
    Lattice grid(h,0,0);
    bool layer=argc==10;
    int lower=-r/2;
    auto a=layer ? time_disk_pair(grid,r,-1,lower) : ball(grid,r,{1,1,1});
    auto b=layer ? time_disk_pair(grid,r,1,lower+r) : ball(grid,r,{1,-1,-1});
    SlabHole holes(grid,r,power,layer);
    RNG mask_rng(seed^0x56c1677284cc21b9ULL);
    CoupledSweep pair(grid,beta,seed);
    std::vector<int> leaves;
    std::cout<<std::setprecision(12)<<"R half beta power layer seed mask vertices burn sweeps intact deleted\n";
    for (int i=0;i<masks;++i) {
        holes.draw(mask_rng,leaves);
        pair.start(leaves);
        for (int j=0;j<burn;++j) pair.sweep();
        double full=0,deleted=0;
        for (int j=0;j<sweeps;++j) {
            pair.sweep();
            full+=pair.intact.leg(a,b);
            deleted+=pair.perforated.leg(a,b);
        }
        if (leaves.empty() && full!=deleted)
            throw std::logic_error("empty mask changed the coupled observable");
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<power<<' '<<layer<<' '<<seed<<' '<<i<<' '<<leaves.size()
                 <<' '<<burn<<' '<<sweeps<<' '<<full/sweeps<<' '<<deleted/sweeps<<'\n';
    }
}
