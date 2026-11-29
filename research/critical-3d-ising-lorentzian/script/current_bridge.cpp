// Axial thermal pulse and independent tree hits of actual double-current pivotal bonds.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include "tree_cut.hpp"
#include <sstream>
#include <string>

class CurrentBridge {
    const Lattice& g;
    double even_probability;
    RNG rng;
    std::vector<unsigned char> state;
    std::vector<int> tested,touched,first,low,parent,queue,points,pivotal,red_sites;
    struct Frame {int v,next;};
public:
    struct Reading {int total,median; double marked,hit,native;};
    CurrentBridge(const Lattice& grid,double t,uint64_t seed) : g(grid),even_probability(t*t),
        rng(seed),state(g.edge.size()),first(g.point.size()),low(g.point.size()),parent(g.point.size()) {}

    void sample(const Current& red,const Current& vacuum) {
        for (int e : tested) state[e]=0;
        tested.clear();
        for (int v : touched) first[v]=0;
        touched.clear();
        // Every source-current pivotal is contained in this native odd component.
        queue={red.a}; first[red.a]=1;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int e : g.adj[v]) if (e>=0 && red.odd[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (!first[u]) {first[u]=1; queue.push_back(u);}
            }
        }
        red_sites=queue;
        for (int v : red_sites) first[v]=0;
        first[red.a]=low[red.a]=1; parent[red.a]=-1; touched.push_back(red.a);
        std::vector<Frame> stack={{red.a,0}};
        while (!stack.empty()) {
            Frame& top=stack.back();
            int v=top.v;
            if (top.next==6) {
                stack.pop_back();
                if (parent[v]>=0) {
                    int u=g.edge[parent[v]].a^g.edge[parent[v]].b^v;
                    low[u]=std::min(low[u],low[v]);
                }
                continue;
            }
            int e=g.adj[v][top.next++];
            if (e<0 || e==parent[v]) continue;
            if (!state[e]) {
                tested.push_back(e);
                state[e]=(red.odd[e] || vacuum.odd[e] || rng.unit()<even_probability) ? 2 : 1;
            }
            if (state[e]==1) continue;
            int u=g.edge[e].a^g.edge[e].b^v;
            if (!first[u]) {
                touched.push_back(u); first[u]=low[u]=static_cast<int>(touched.size());
                parent[u]=e; stack.push_back({u,0});
            } else low[v]=std::min(low[v],first[u]);
        }
        if (!first[red.b]) throw std::logic_error("double current lost its magnetic connection");
        points.clear(); pivotal.clear();
        for (int v=red.b;v!=red.a;) {
            int e=parent[v],u=g.edge[e].a^g.edge[e].b^v;
            if (low[v]>first[u]) {
                if (!red.odd[e] || vacuum.odd[e]) throw std::logic_error("bridge has incorrect current parity");
                pivotal.push_back(e);
                points.push_back(u); points.push_back(v);
            }
            v=u;
        }
    }
    Reading read(const SlabHole& hole) const {
        int median=0; double marked=0;
        for (int e : pivotal) {
            double p=hole.bond_probability(g.edge[e]);
            if (p>0) {++median; marked+=p;}
        }
        double hit=hole.hit(points),native=hole.hit(red_sites);
        if (hit>native+1.e-10 || hit>marked+1.e-10) throw std::logic_error("invalid bridge hit probability");
        return {static_cast<int>(pivotal.size()),median,marked,hit,native};
    }

    struct Band {long long pairs=0; double joint=0, independent=0;};
    std::vector<Band> pair_spectrum(const SlabHole& hole,const Reading& reading) const {
        std::vector<Edge> edges;
        std::vector<double> weight;
        for (int e : pivotal) {
            double p=hole.bond_probability(g.edge[e]);
            if (p>0) {edges.push_back(g.edge[e]); weight.push_back(p);}
        }
        std::vector<int> bin(2*g.half+1);
        for (size_t t=1;t<bin.size();++t) bin[t]=1+bin[t/2];
        std::vector<Band> bands(bin.back()+1);
        auto distance=[&](int x,int y) {
            Point a=g.point[x],b=g.point[y];
            return std::max({std::abs(a.x-b.x),std::abs(a.y-b.y),std::abs(a.z-b.z)});
        };
        double second=reading.marked;
        for (size_t i=0;i<edges.size();++i) for (size_t j=0;j<i;++j) {
            auto e=edges[i],f=edges[j];
            int d=std::min({distance(e.a,f.a),distance(e.a,f.b),distance(e.b,f.a),distance(e.b,f.b)});
            double p=hole.joint_bond_probability(e,f), separate=weight[i]*weight[j];
            if (p+1.e-10<separate || p>std::min(weight[i],weight[j])+1.e-10)
                throw std::logic_error("inconsistent double bridge marking probability");
            if (g.half<=2 && std::abs(p-weight[i]-weight[j]+hole.hit({e.a,e.b,f.a,f.b}))>1.e-10)
                throw std::logic_error("four-leaf recursion disagrees with inclusion-exclusion");
            auto& b=bands[bin[d]];
            b.pairs+=2; b.joint+=2*p; b.independent+=2*separate;
            second+=2*p;
        }
        if (reading.marked*reading.marked>reading.hit*second+1.e-9)
            throw std::logic_error("conditional second moment exceeds actual hit bound");
        return bands;
    }
};

int main(int argc,char** argv) {
    bool shell=argc>1 && std::string(argv[argc-1])=="shell";
    int positional=argc-int(shell);
    if (positional!=8 && positional!=9) {
        std::cerr<<"usage: current_bridge R half beta power[,power...] burn samples seed [lag] [shell]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[5]),n=std::stoi(argv[6]);
    double beta=std::stod(argv[3]);
    std::vector<double> powers;
    std::istringstream list(argv[4]);
    for (std::string item;std::getline(list,item,',');) {
        double power=std::stod(item);
        if (!(power>0) || !std::isfinite(power) || std::find(powers.begin(),powers.end(),power)!=powers.end()) return 2;
        powers.push_back(power);
    }
    uint64_t seed=std::stoull(argv[7]);
    int lag=positional==9 ? std::stoi(argv[8]) : r;
    if (r<4 || h<1 || h>70 || lag<1 || lag>2*h || burn<0 || n<1 ||
        powers.empty() || !(beta>0) || !std::isfinite(beta)) return 2;
    Lattice g(h,0,0);
    auto a=time_disk_pair(g,r,-1,-lag/2),b=time_disk_pair(g,r,1,-lag/2+lag);
    MagneticChain magnetic(g,beta,seed,a,b,1,true);
    FKSampler vacuum(g,beta,seed^0xd74477ee32267285ULL);
    std::vector<SlabHole> holes;
    for (double power : powers) holes.emplace_back(g,r,power,true);
    CurrentBridge query(g,std::tanh(beta),seed^0x60e2928ebf65d677ULL);
    for (int i=0;i<burn;++i) {magnetic.sweep(); vacuum.sweep(false);}
    std::cout<<std::setprecision(12)<<"R half beta lag power seed sample total median marked hit native";
    if (shell) {
        for (int stride=0;stride<=2*h;stride=stride ? 2*stride : 1)
            std::cout<<" pairs_"<<stride<<" joint_"<<stride<<" independent_"<<stride;
    }
    std::cout<<'\n';
    for (int i=0;i<n;++i) {
        for (int j=0;j<4;++j) {magnetic.sweep(); vacuum.sweep(j==3);}
        auto even=vacuum.parity(0,0);
        query.sample(magnetic.cross_record(),even);
        for (size_t k=0;k<powers.size();++k) {
            auto result=query.read(holes[k]);
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<powers[k]<<' '<<seed<<' '<<i<<' '
                     <<result.total<<' '<<result.median<<' '<<result.marked<<' '<<result.hit<<' '<<result.native;
            if (shell) for (auto band : query.pair_spectrum(holes[k],result))
                std::cout<<' '<<band.pairs<<' '<<band.joint<<' '<<band.independent;
            std::cout<<'\n';
        }
    }
}
