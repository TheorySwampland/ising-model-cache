// Compare the two physical magnetic currents with independently augmented components.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include <deque>
#include <string>

class PairCut {
    const Lattice& g;
    std::vector<int> order,low,parent;
    std::vector<unsigned char> mark;
    struct Frame { int vertex, next; };
public:
    explicit PairCut(const Lattice& grid):g(grid),order(g.point.size()),low(order.size()),
        parent(order.size()),mark(order.size()) {}

    int count(const std::vector<unsigned char>& open,const Current& red,const Current& blue) {
        std::fill(order.begin(),order.end(),0);
        std::fill(mark.begin(),mark.end(),0);
        mark[red.a]=1; mark[red.b]=2; mark[blue.a]=4; mark[blue.b]=8;
        int time=1, total=0;
        parent[red.a]=-1; order[red.a]=low[red.a]=time;
        std::vector<Frame> stack={{red.a,0}};
        while (!stack.empty()) {
            auto& frame=stack.back();
            int v=frame.vertex;
            if (frame.next==6) {
                stack.pop_back();
                int e=parent[v];
                if (e<0) continue;
                int u=g.edge[e].a^g.edge[e].b^v;
                if (low[v]>order[u] && mark[v]==12) {
                    if (red.odd[e] || blue.odd[e]) throw std::logic_error("pair cut has an odd current");
                    ++total;
                }
                low[u]=std::min(low[u],low[v]);
                mark[u]|=mark[v];
                continue;
            }
            int e=g.adj[v][frame.next++];
            if (e<0 || e==parent[v] || !open[e]) continue;
            int u=g.edge[e].a^g.edge[e].b^v;
            if (order[u]) {
                low[v]=std::min(low[v],order[u]);
            } else {
                parent[u]=e; order[u]=low[u]=++time;
                stack.push_back({u,0});
            }
        }
        if (mark[red.a]!=15) throw std::logic_error("not all marks reached");
        return total;
    }
};

class Flux {
    const Lattice& g;
    DSU basic,full;
    std::vector<unsigned char> parity,basic_charge,full_charge;
public:
    Flux(const Lattice& grid):g(grid),basic(g.point.size()),full(g.point.size()),
        parity(g.point.size()),basic_charge(g.point.size()),full_charge(g.point.size()) {}

    // basic includes guaranteed double-even filling. full also includes independent Bernoulli(p_FK).
    std::array<int,2> failure(const Current& vacuum,const std::vector<unsigned char>& side,
                              double theta,double extra,RNG& rng) {
        basic.clear(); full.clear();
        std::fill(parity.begin(),parity.end(),0);
        for (size_t i=0;i<g.edge.size();++i) {
            auto [v,w]=g.edge[i];
            if (side[v]>side[w]) std::swap(v,w);
            if (side[w]) {
                if (!vacuum.odd[i]) continue;
                if (side[v]==1 && side[w]==2) return {1,1};
                if (!side[v] && side[w]==1) parity[v]^=1;
                continue;
            }
            if (vacuum.odd[i]) {
                basic.join(v,w); full.join(v,w);
            } else {
                double u=rng.unit();
                if (u<theta) basic.join(v,w);
                if (u<extra) full.join(v,w);
            }
        }
        std::fill(basic_charge.begin(),basic_charge.end(),0);
        std::fill(full_charge.begin(),full_charge.end(),0);
        for (size_t v=0;v<parity.size();++v) if (parity[v]) {
            basic_charge[basic.root(v)]^=1;
            full_charge[full.root(v)]^=1;
        }
        auto any=[](const std::vector<unsigned char>& charges) {
            return std::find(charges.begin(),charges.end(),1)!=charges.end();
        };
        int lower=any(full_charge), upper=any(basic_charge);
        if (lower>upper) throw std::logic_error("parity failure increased after joining components");
        return {lower,upper};
    }
};

struct ShortRelay {
    int distance=0;
    double two_steps=1;
};

ShortRelay relay(const Lattice& g,const std::vector<unsigned char>& open,
                 const std::vector<unsigned char>& side,DSU& component,int start,int target,int adjacent,
                 double remaining) {
    std::vector<int> cost(g.point.size(),std::numeric_limits<int>::max());
    std::deque<std::pair<int,int>> todo;
    todo.push_back({start,0}); cost[start]=0;
    while (!todo.empty()) {
        auto [v,level]=todo.front(); todo.pop_front();
        if (cost[v]!=level) continue;
        if (side[v]==2) {cost[target]=level; break;}
        for (int e:g.adj[v]) if (e>=0) {
            int w=g.edge[e].a^g.edge[e].b^v, next=level+!open[e];
            if (next>=cost[w]) continue;
            cost[w]=next;
            if (open[e]) todo.push_front({w,next});
            else todo.push_back({w,next});
        }
    }
    std::vector<std::array<int,2>> count(g.point.size());
    std::vector<int> used;
    for (auto [v,w]:g.edge) {
        if (side[v]>side[w]) std::swap(v,w);
        if (side[v] || !side[w]) continue;
        auto root=component.root(v);
        auto& contacts=count[root];
        if (!contacts[0] && !contacts[1]) used.push_back(root);
        ++contacts[side[w]-1];
    }
    double closed=std::log1p(-remaining), log_miss=adjacent*closed;
    bool middle=false;
    for (int root:used) {
        auto [s,t]=count[root];
        if (!s || !t) continue;
        middle=true;
        double hit=std::expm1(s*closed)*std::expm1(t*closed);
        log_miss+=std::log1p(-hit);
    }
    if ((cost[target]==1)!=(adjacent>0) || (cost[target]<=2)!=(adjacent>0 || middle))
        throw std::logic_error("contracted relay distance disagrees with component adjacency");
    return {cost[target],-std::expm1(log_miss)};
}

int main(int argc,char** argv) {
    bool distance=argc>1 && std::string(argv[argc-1])=="distance";
    int positional=argc-distance;
    if (positional!=7 && positional!=8) {
        std::cerr<<"usage: augmentation_gap R half beta burn samples seed [even_fill_fraction] [distance]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),theta=std::pow(std::tanh(beta),2),fk=-std::expm1(-2*beta);
    double fraction=positional==8 ? std::stod(argv[7]) : 1, fill=fraction*theta;
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 ||
        !(fraction>=0 && fraction<=1)) return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed);
    Lattice g(h,0,0);
    int lo=-r/2, hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    FKSampler vac1(g,beta,seeds.rng()),vac2(g,beta,seeds.rng());
    RNG bonds(seeds.rng()),one(seeds.rng()),two(seeds.rng()),flux1(seeds.rng()),flux2(seeds.rng());
    DSU physical(g.point.size()),red_aug(g.point.size()),blue_aug(g.point.size());
    PairCut cut(g); Flux flux(g);
    std::vector<unsigned char> open(g.edge.size()),side(g.point.size());
    auto sweep=[&](bool keep) {red.sweep(); blue.sweep(); vac1.sweep(keep); vac2.sweep(keep);};
    for (int j=0;j<burn;++j) sweep(false);
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample physical augmented shared cuts adjacent "
             <<"direct loop_lower loop_upper fill_fraction";
    if (distance) std::cout<<" closed_steps two_step_completion";
    std::cout<<'\n';
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) sweep(j==3);
        const auto& x=red.cross_record(); const auto& y=blue.cross_record();
        auto p=vac1.parity(0,0),q=vac2.parity(0,0);
        physical.clear(); red_aug.clear(); blue_aug.clear();
        for (size_t j=0;j<g.edge.size();++j) {
            auto [v,w]=g.edge[j];
            open[j]=x.odd[j] || y.odd[j] || bonds.unit()<fill;
            if (open[j]) physical.join(v,w);
            if (x.odd[j] || p.odd[j] || one.unit()<fill) red_aug.join(v,w);
            if (y.odd[j] || q.odd[j] || two.unit()<fill) blue_aug.join(v,w);
        }
        int s=physical.root(x.a),t=physical.root(y.a),rs=red_aug.root(x.a),bs=blue_aug.root(y.a);
        int shared=0,adjacent=0,cuts=0;
        for (size_t v=0;v<side.size();++v) {
            if (red_aug.root(v)==rs && blue_aug.root(v)==bs) ++shared;
            if (s!=t) {
                int u=physical.root(v);
                side[v]=(u==s) ? 1 : (u==t ? 2 : 0);
            }
        }
        double direct=0,lower=0,upper=0;
        ShortRelay short_path;
        if (s==t) {
            cuts=cut.count(open,x,y);
        } else {
            for (auto [v,w] : g.edge) adjacent+=side[v]+side[w]==3;
            double miss=std::exp(adjacent*std::log1p(-fill));
            direct=-std::expm1(adjacent*std::log1p(-fill));
            auto l=flux.failure(p,side,theta,theta+(1-theta)*fk,flux1);
            auto m=flux.failure(q,side,theta,theta+(1-theta)*fk,flux2);
            lower=miss*(l[0] || m[0]); upper=miss*(l[1] || m[1]);
            if (distance) short_path=relay(g,open,side,physical,x.a,y.a,adjacent,(theta-fill)/(1-fill));
        }
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<(s==t)<<' '
                 <<(shared>0)<<' '<<shared<<' '<<cuts<<' '<<adjacent<<' '<<direct<<' '<<lower<<' '<<upper
                 <<' '<<fraction;
        if (distance) std::cout<<' '<<short_path.distance<<' '<<short_path.two_steps;
        std::cout<<'\n';
    }
}
