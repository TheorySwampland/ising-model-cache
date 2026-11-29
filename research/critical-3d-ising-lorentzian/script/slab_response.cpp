// Positive local energy response from two independent Ising replicas at the same couplings.
#include "magnetic_ball.hpp"
#include "spin_replica.hpp"
#include "tree_cut.hpp"
#include <string>

class OverlapResponse {
    const Lattice& g;
    const Source& a;
    const Source& b;
    double beta;
    SpinReplica one,two;
    DSU overlap;
    RNG first_rng,second_rng,bond_rng;
    std::vector<unsigned char> marked,label;
    std::vector<int> edges;
    std::vector<double> mass_a,mass_b;
    std::array<double,2> ordinary,duplicate;

    void sweep(SpinReplica& rep,RNG& rng) {
        rep.cluster.clear();
        for (size_t i=0;i<g.edge.size();++i) {
            auto e=g.edge[i];
            if (rep.spin[e.a]==rep.spin[e.b] && rng.unit()<ordinary[marked[i]]) rep.cluster.join(e.a,e.b);
        }
        for (size_t i=0;i<rep.spin.size();++i) if (rep.cluster.p[i]<0) rep.color[i]=rng.bit();
        for (size_t i=0;i<rep.spin.size();++i) rep.spin[i]=rep.color[rep.cluster.root(static_cast<int>(i))];
    }
public:
    struct Reading {double leg,overlap_leg,response;};
    OverlapResponse(const Lattice& grid,const Source& start,const Source& finish,double k,uint64_t seed)
        : g(grid),a(start),b(finish),beta(k),one(static_cast<int>(g.point.size())),
          two(static_cast<int>(g.point.size())),overlap(static_cast<int>(g.point.size())),
          first_rng(seed),second_rng(seed^0x960ffa7f5293c91dULL),bond_rng(seed^0xd1660a440782ad6bULL),
          marked(g.edge.size()),label(g.point.size()),mass_a(g.point.size()),mass_b(g.point.size()) {}

    void start(const std::vector<int>& leaves,double stage) {
        for (int e : edges) marked[e]=0;
        edges.clear();
        for (int v : leaves) for (int e : g.adj[v]) if (e>=0 && !marked[e]) {
            marked[e]=1;
            edges.push_back(e);
        }
        ordinary={-std::expm1(-2*beta),-std::expm1(-2*beta*(1-stage))};
        duplicate={-std::expm1(-4*beta),-std::expm1(-4*beta*(1-stage))};
        for (auto& s : one.spin) s=first_rng.bit();
        for (auto& s : two.spin) s=second_rng.bit();
    }

    void step() {
        sweep(one,first_rng);
        sweep(two,second_rng);
    }

    Reading read() {
        double leg=(one.leg(a,b)+two.leg(a,b))/2;
        for (size_t i=0;i<label.size();++i) label[i]=2*one.spin[i]+two.spin[i];
        overlap.clear();
        for (size_t i=0;i<g.edge.size();++i) {
            auto e=g.edge[i];
            if (label[e.a]==label[e.b] && bond_rng.unit()<duplicate[marked[i]]) overlap.join(e.a,e.b);
        }
        for (auto x : a) mass_a[overlap.root(x.u)]+=x.w;
        for (auto x : b) mass_b[overlap.root(x.u)]+=x.w;
        double overlap_leg=0, response=0;
        for (auto x : a) overlap_leg+=x.w*mass_b[overlap.root(x.u)];
        for (int i : edges) {
            auto e=g.edge[i];
            // An XOR of 1 or 2 means the product of the two spins changes sign across this bond.
            int difference=label[e.a]^label[e.b];
            if (difference!=1 && difference!=2) continue;
            int x=overlap.root(e.a), y=overlap.root(e.b);
            response+=2*(mass_a[x]*mass_b[y]+mass_a[y]*mass_b[x]);
        }
        for (auto x : a) mass_a[overlap.root(x.u)]=0;
        for (auto x : b) mass_b[overlap.root(x.u)]=0;
        return {leg,overlap_leg,beta*response};
    }
};

int main(int argc,char** argv) {
    if (!(argc==9 || (argc==10 && std::string(argv[9])=="layer"))) {
        std::cerr<<"usage: slab_response R half beta power blocks burn sweeps seed [layer]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),blocks=std::stoi(argv[5]);
    int burn=std::stoi(argv[6]),sweeps=std::stoi(argv[7]);
    double beta=std::stod(argv[3]),power=std::stod(argv[4]);
    uint64_t seed=std::stoull(argv[8]);
    if (r<1 || r>256 || h<1 || h>70 || blocks<1 || burn<0 || sweeps<1 ||
        !(beta>0 && power>0) || !std::isfinite(beta+power)) return 2;
    bool layer=argc==10;
    Lattice g(h,0,0);
    int lower=-r/2;
    auto a=layer ? time_disk_pair(g,r,-1,lower) : ball(g,r,{1,1,1});
    auto b=layer ? time_disk_pair(g,r,1,lower+r) : ball(g,r,{1,-1,-1});
    SlabHole holes(g,r,power,layer);
    RNG env(seed^0x9a057658177341a9ULL);
    OverlapResponse chain(g,a,b,beta,seed);
    std::vector<int> leaves;
    std::cout<<std::setprecision(12)<<"R half beta power layer seed block bin stage vertices burn sweeps "
                                    "leg overlap_leg rate hit\n";
    for (int block=0;block<blocks;++block) for (int bin=0;bin<6;++bin) {
        double stage=bin==0 ? 0. : (bin==5 ? 1. : (bin-1+env.unit())/4.);
        holes.draw(env,leaves);
        chain.start(leaves,stage);
        for (int i=0;i<burn;++i) chain.step();
        double leg=0,overlap_leg=0,rate=0;
        int hit=0;
        for (int i=0;i<sweeps;++i) {
            chain.step();
            auto v=chain.read();
            leg+=v.leg; overlap_leg+=v.overlap_leg; rate+=v.response;
            hit+=v.response>0;
        }
        if ((leaves.empty() || bin==5) && rate!=0)
            throw std::logic_error("a missing source contact acquired positive weight");
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<power<<' '<<layer<<' '<<seed<<' '<<block<<' '
                 <<bin<<' '<<stage<<' '<<leaves.size()<<' '<<burn<<' '<<sweeps<<' '<<leg/sweeps<<' '
                 <<overlap_leg/sweeps<<' '<<rate/sweeps<<' '<<double(hit)/sweeps<<'\n';
    }
}
