// Mixed-domain switching for one original magnetic current and a punctured vacuum.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include "tree_cut.hpp"

class VacuumPair {
    const Lattice& g;
    const std::vector<unsigned char>& removed;
    double p;
    RNG rng;
    std::vector<unsigned char> coins;
public:
    FKSampler full,cut;
    VacuumPair(const Lattice& grid,const std::vector<unsigned char>& mask,double beta,uint64_t seed)
        : g(grid),removed(mask),p(-std::expm1(-2*beta)),rng(seed),coins(g.point.size()),
          full(g,beta,seed^0x28fa949bd79e8a5dULL),cut(g,beta,seed^0x731e5998cf577941ULL) {}
    void start() {
        for (size_t i=0;i<coins.size();++i) full.spin[i]=cut.spin[i]=rng.bit();
    }
    void step(bool keep) {
        for (auto f : {&full,&cut}) {f->d.clear(); f->forest.clear(); f->chord.clear();}
        for (size_t i=0;i<g.edge.size();++i) {
            auto e=g.edge[i];
            bool x=full.spin[e.a]==full.spin[e.b], y=!removed[i] && cut.spin[e.a]==cut.spin[e.b];
            if ((!x && !y) || rng.unit()>=p) continue;
            if (x) {
                bool tree=full.d.join(e.a,e.b);
                if (keep) (tree ? full.forest : full.chord).push_back(static_cast<int>(i));
            }
            if (y) {
                bool tree=cut.d.join(e.a,e.b);
                if (keep) (tree ? cut.forest : cut.chord).push_back(static_cast<int>(i));
            }
        }
        for (auto& c : coins) c=rng.bit();
        for (auto f : {&full,&cut}) {
            for (int i=static_cast<int>(coins.size())-1;i>=0;--i) f->color[f->d.root(i)]=coins[i];
            for (size_t i=0;i<coins.size();++i) f->spin[i]=f->color[f->d.root(static_cast<int>(i))];
        }
    }
};

class RetainedPath {
    const Lattice& g;
    const std::vector<unsigned char>& removed;
    double positive_even;
    RNG rng;
    std::vector<unsigned char> red_coin,vac_coin,seen;
    std::vector<int> red_drawn,vac_drawn,queue;
    bool even(int e,std::vector<unsigned char>& coin,std::vector<int>& drawn) {
        if (!coin[e]) {coin[e]=rng.unit()<positive_even ? 2 : 1; drawn.push_back(e);}
        return coin[e]==2;
    }
    bool survives(const Current& red,const Current* vac,bool red_even) {
        for (int v : queue) seen[v]=0;
        queue={red.a}; seen[red.a]=1;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int e : g.adj[v]) if (e>=0 && !removed[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (seen[u]) continue;
                bool open=red.odd[e] || (red_even && even(e,red_coin,red_drawn));
                if (!open && vac) open=vac->odd[e] || even(e,vac_coin,vac_drawn);
                if (!open) continue;
                if (u==red.b) return true;
                queue.push_back(u); seen[u]=1;
            }
        }
        return false;
    }
public:
    RetainedPath(const Lattice& grid,const std::vector<unsigned char>& mask,double beta,uint64_t seed)
        : g(grid),removed(mask),positive_even(1-1/std::cosh(beta)),rng(seed),
          red_coin(g.edge.size()),vac_coin(g.edge.size()),seen(g.point.size()) {}
    std::array<int,4> read(const Current& red,const Current& full,const Current& cut) {
        for (int e : red_drawn) red_coin[e]=0;
        for (int e : vac_drawn) vac_coin[e]=0;
        red_drawn.clear(); vac_drawn.clear();
        if (survives(red,nullptr,false)) return {0,0,0,0};
        if (survives(red,nullptr,true)) return {1,0,0,0};
        return {1,1,!survives(red,&full,true),!survives(red,&cut,true)};
    }
};

int main(int argc,char** argv) {
    if (argc!=9 && argc!=10) {
        std::cerr<<"usage: retained_current R half beta power masks burn samples seed [lag]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),masks=std::stoi(argv[5]);
    int burn=std::stoi(argv[6]),samples=std::stoi(argv[7]),lag=argc==10 ? std::stoi(argv[9]) : r;
    double beta=std::stod(argv[3]),power=std::stod(argv[4]);
    uint64_t seed=std::stoull(argv[8]);
    if (r<4 || h<1 || h>70 || lag<1 || lag>2*h || 6*std::min(lag/2,lag-lag/2)<=r ||
        masks<1 || burn<1 || samples<1 || !(beta>0 && power>0) || !std::isfinite(beta+power)) return 2;
    Lattice g(h,0,0);
    auto a=time_disk_pair(g,r,-1,-lag/2),b=time_disk_pair(g,r,1,-lag/2+lag);
    MagneticChain magnetic(g,beta,seed,a,b,1,true);
    SlabHole rule(g,r,power,true);
    std::vector<unsigned char> removed(g.edge.size());
    std::vector<int> leaves;
    RNG env(seed^0x58be351764a2a8d7ULL);
    VacuumPair vac(g,removed,beta,seed^0x44d9742c713e2e1fULL);
    RetainedPath paths(g,removed,beta,seed^0xfe5d11c28c8f9957ULL);
    std::cout<<std::setprecision(12)<<"R half beta lag power seed mask vertices burn samples "
                                    "odd_cut source_cut original_vacuum_cut magnetic_loss\n";
    for (int i=0;i<masks;++i) {
        rule.draw(env,leaves);
        std::fill(removed.begin(),removed.end(),0);
        for (int v : leaves) for (int e : g.adj[v]) if (e>=0) removed[e]=1;
        vac.start();
        for (int j=0;j<burn;++j) {magnetic.sweep(); vac.step(false);}
        std::array<int,4> count{};
        for (int j=0;j<samples;++j) {
            for (int k=0;k<2;++k) {magnetic.sweep(); vac.step(k==1);}
            auto full=vac.full.parity(0,0),cut=vac.cut.parity(0,0);
            auto values=paths.read(magnetic.cross_record(),full,cut);
            for (size_t k=0;k<count.size();++k) count[k]+=values[k];
        }
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<power<<' '<<seed<<' '<<i<<' '<<leaves.size()
                 <<' '<<burn<<' '<<samples;
        for (int x : count) std::cout<<' '<<double(x)/samples;
        std::cout<<'\n';
    }
}
