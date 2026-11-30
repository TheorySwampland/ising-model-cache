// Start two independent magnetic legs at the same bulk site and test source switching.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include <deque>

int shared_distance(const Lattice& g,const Current& first,const Current& second,int source,int target) {
    std::vector<int> distance(g.point.size(),std::numeric_limits<int>::max());
    std::deque<std::pair<int,int>> todo;
    todo.push_back({source,0}); distance[source]=0;
    while (!todo.empty()) {
        auto [v,cost]=todo.front(); todo.pop_front();
        if (cost!=distance[v]) continue;
        if (v==target) return cost;
        for (int e:g.adj[v]) if (e>=0 && (first.odd[e] || second.odd[e])) {
            int u=g.edge[e].a^g.edge[e].b^v;
            bool both=first.odd[e] && second.odd[e];
            if (cost+both>=distance[u]) continue;
            distance[u]=cost+both;
            if (both) todo.push_back({u,cost+1});
            else todo.push_front({u,cost});
        }
    }
    throw std::logic_error("lost one of the split source legs");
}

int main(int argc,char** argv) {
    if (argc!=8) {
        std::cerr<<"usage: split_arm R half beta anchor_x burn samples seed\n"; return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),anchor_x=std::stoi(argv[4]);
    int burn=std::stoi(argv[5]),samples=std::stoi(argv[6]);
    auto seed=std::stoull(argv[7]); double beta=std::stod(argv[3]);
    if (r<4 || h<1 || h>70 || r>2*h || std::abs(anchor_x)>h || !(beta>0) || !std::isfinite(beta) ||
        burn<1 || samples<1) return 2;
    Lattice g(h,0,0);
    int u=g.id(anchor_x,0,0),lo=-r/2;
    Source center={{u,1}};
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,lo+r,1);
    RNG seeds(seed);
    MagneticChain left(g,beta,seeds.rng(),a,center,1,true),right(g,beta,seeds.rng(),center,b,1,true);
    RNG coin(seeds.rng()); DSU d(g.point.size());
    const double theta=std::pow(std::tanh(beta),2);
    std::array<std::vector<int>,4> extra;
    for (int i=0;i<burn;++i) {left.sweep(); right.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta anchor burn seed sample shared_steps zero quarter half_fill three_quarters full\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {left.sweep(); right.sweep();}
        const auto& x=left.cross_record(); const auto& y=right.cross_record();
        d.clear(); for (auto& bucket:extra) bucket.clear();
        for (size_t e=0;e<g.edge.size();++e) {
            auto [v,w]=g.edge[e];
            if (x.odd[e]!=y.odd[e]) d.join(v,w);
            else {
                double level=coin.unit()/(x.odd[e] ? 1 : theta);
                if (level<1) extra[static_cast<int>(4*level)].push_back(e);
            }
        }
        if (d.root(x.a)!=d.root(y.b)) throw std::logic_error("asymmetric parity lost its two sources");
        std::array<bool,5> visit{};
        visit[0]=d.root(u)==d.root(x.a);
        int cost=visit[0] ? 0 : shared_distance(g,x,y,u,x.a);
        if (!cost && !visit[0]) throw std::logic_error("inconsistent zero-cost path");
        for (int k=0;k<4;++k) {
            for (int e:extra[k]) {auto [v,w]=g.edge[e]; d.join(v,w);}
            visit[k+1]=d.root(u)==d.root(x.a);
        }
        if (!visit.back()) throw std::logic_error("full switched split arm did not connect");
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<anchor_x<<' '<<burn<<' '<<seed<<' '<<i<<' '<<cost;
        for (bool hit:visit) std::cout<<' '<<hit;
        std::cout<<'\n';
    }
}
