#include "bypass_rank.hpp"
#include "doubled_magnetic_chain.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_substrate.hpp"

class BlueComponent {
    const Lattice& g;
    std::vector<int> stamp,reached,queue;
    std::vector<unsigned char> base;
    int sample_id=0,visit_id=0;
    double single,shared;
    RNG rng;
    const Current *red=nullptr,*other=nullptr,*blue=nullptr;
    const Substrate* substrate=nullptr;
    unsigned flags(int e) {
        if (stamp[e]!=sample_id) {
            bool hit=blue->odd[e] || rng.unit()<single;
            double rate=red->odd[e]!=other->odd[e] ? single : shared;
            bool coin=substrate->support()[e] && rng.unit()<rate;
            stamp[e]=sample_id; base[e]=unsigned(hit)+2*unsigned(coin);
        }
        return base[e];
    }
    void explore(int start,int stop,int kind) {
        ++visit_id; queue={start}; reached[start]=visit_id;
        for (size_t j=0;j<queue.size() && (stop<0 || reached[stop]!=visit_id);++j) {
            int v=queue[j];
            for (int e:g.adj[v]) if (e>=0) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (reached[u]==visit_id) continue;
                bool open=kind==2 && red->odd[e];
                if (!open) open=flags(e)&(kind==0 ? 1u : 3u);
                if (open) {reached[u]=visit_id;queue.push_back(u);}
            }
        }
    }
public:
    BlueComponent(const Lattice& grid,double beta,uint64_t seed):g(grid),stamp(g.edge.size()),
        reached(g.point.size()),base(g.edge.size()),single(1-1/std::cosh(beta)),
        shared(1/(1+1/std::cosh(beta))),rng(seed) {}
    void start(const DoubledMagneticChain& r,const Current& b,const Substrate& f) {
        red=&r.one(); other=&r.two(); blue=&b; substrate=&f; ++sample_id;
    }
    std::vector<unsigned char> forbidden(bool coins) {
        explore(blue->a,-1,coins ? 1 : 0);
        std::vector<unsigned char> block(substrate->size());
        for (int i=0;i<substrate->size();++i) block[i]=reached[substrate->lattice_site(i)]==visit_id;
        return block;
    }
    bool physical() {explore(blue->a,red->a,2);return reached[red->a]==visit_id;}
};

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: magnetic_bypass R half beta burn samples seed\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]); RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    DoubledMagneticChain red(g,beta,seeds.rng(),a,b);
    MagneticChain blue(g,beta,seeds.rng(),c,d,1,true);
    Substrate support(g); RNG fill(seeds.rng()); BlueComponent probe(g,beta,seeds.rng());
    for (int j=0;j<burn;++j) {red.sweep();blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample coins physical meets forbidden "
             <<"forced gates rank realized actual_cut bound\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red.sweep();blue.sweep();}
        const auto& x=red.one(); const auto& other=red.two(); const auto& y=blue.cross_record();
        support.sample_currents(x,other,t*t,fill);
        std::vector<std::pair<int,int>> edges; std::array<int,4> marks{};
        if (!support.marked({x.a,x.b,x.a,x.b},edges,marks)) throw std::logic_error("missing red ends");
        std::vector<unsigned char> odd;
        for (auto [j,k]:edges) {
            int u=support.lattice_site(j),v=support.lattice_site(k);
            int delta=std::abs(v-u);
            int axis=delta==1 ? 2 : delta==g.n ? 1 : 0;
            int e=g.adj[u][2*axis+(u>v)];
            if (e<0 || (g.edge[e].a^g.edge[e].b^u)!=v) throw std::logic_error("lost lattice edge");
            odd.push_back(x.odd[e]);
        }
        probe.start(red,y,support);
        bool physical=probe.physical();
        for (int coins=0;coins<2;++coins) {
            auto block=probe.forbidden(coins);
            int num=static_cast<int>(std::count(block.begin(),block.end(),1));
            auto p=num ? bypass_rank(support.size(),edges,block,odd,marks[0],marks[1]) : Bypass{};
            double lower=p.forced ? 1 : 1-std::ldexp(1.,-p.rank);
            if (p.actual_cut && !physical) throw std::logic_error("forced physical contact missing");
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<coins<<' '
                     <<physical<<' '<<(num>0)<<' '<<num<<' '<<p.forced<<' '<<p.gates<<' '<<p.rank
                     <<' '<<p.realized<<' '<<p.actual_cut<<' '<<lower<<'\n';
        }
    }
}
