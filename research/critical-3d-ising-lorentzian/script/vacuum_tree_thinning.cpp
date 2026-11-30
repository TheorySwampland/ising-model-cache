// Expose non-tree parities without losing a physical magnetic path.
#include "magnetic_ball.hpp"
#include "magnetic_separator.hpp"
#include "marked_vacuum_color.hpp"
#include <numeric>

class TreeCover {
    const MarkedColor& color;
    std::vector<unsigned char> retained;
    std::vector<int> order;
    std::vector<std::vector<int>> adjacent;
    void uniform_tree(RNG& random) {
        int n=color.support.size();
        std::vector<unsigned char> in_tree(n),tree_edge(color.edges.size());
        std::vector<int> last(n);in_tree[0]=1;
        for (int start=1;start<n;++start) {
            int v=start;
            while (!in_tree[v]) {
                std::uniform_int_distribution<int> step(0,static_cast<int>(adjacent[v].size())-1);
                int e=adjacent[v][step(random.rng)];last[v]=e;
                v^=color.edges[e].first^color.edges[e].second;
            }
            v=start;
            while (!in_tree[v]) {
                in_tree[v]=1;int e=last[v];tree_edge[e]=1;
                v^=color.edges[e].first^color.edges[e].second;
            }
        }
        for (int e:order) retained[e]&=tree_edge[e];
    }
public:
    TreeCover(const MarkedColor& current,bool uniform):color(current),retained(current.edges.size(),1),
        order(current.edges.size()) {
        std::iota(order.begin(),order.end(),0);
        if (uniform) {
            adjacent.resize(color.support.size());
            for (int e:order) {
                auto [u,v]=color.edges[e];adjacent[u].push_back(e);adjacent[v].push_back(e);
            }
        }
    }
    void thin(RNG& random) {
        if (!adjacent.empty()) {uniform_tree(random);return;}
        std::shuffle(order.begin(),order.end(),random.rng);
        DSU forest(color.support.size());
        for (int e:order) {
            auto [u,v]=color.edges[e];
            if (!forest.join(u,v)) retained[e]=0;
        }
    }
    std::vector<int> mandatory(bool final) const {
        std::vector<std::pair<int,int>> cover;
        for (int e=0;e<static_cast<int>(color.edges.size());++e)
            if (color.odd[e] || (!final && retained[e])) cover.push_back(color.edges[e]);
        MagneticSeparatorGraph graph(color.support.size(),cover,color.marks[0],color.marks[1]);
        return graph.required_sites();
    }
};

int main(int argc,char** argv) {
    if (argc!=7 && argc!=8) {std::cerr<<"usage: vacuum_tree_thinning R half beta burn samples seed [kruskal|wilson]\n";return 2;}
    std::string law=argc==8 ? argv[7] : "kruskal";
    if (law!="kruskal" && law!="wilson") return 2;
    bool uniform=law=="wilson";
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]);RNG seeds(seed);Lattice graph(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(graph,r,-1,lo,1),b=time_disk_pair(graph,r,1,hi,1);
    auto c=time_disk_pair(graph,r,-1,lo,-1),d=time_disk_pair(graph,r,1,hi,-1);
    DoubledMagneticChain red_chain(graph,beta,seeds.rng(),a,b),blue_chain(graph,beta,seeds.rng(),c,d);
    MarkedColor red(graph),blue(graph);RNG fill(seeds.rng()),trees(seeds.rng());
    for (int j=0;j<burn;++j) {red_chain.sweep();blue_chain.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample trees red_sites blue_sites common inner "
             <<"red_bound blue_bound direct ust\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red_chain.sweep();blue_chain.sweep();}
        red.draw(red_chain,t*t,fill);blue.draw(blue_chain,t*t,fill);
        MagneticSeparatorGraph rg(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        MagneticSeparatorGraph bg(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        auto x=rg.marked_odd_component(red.odd),y=bg.marked_odd_component(blue.odd);
        bool direct=false;
        for (int v=0;v<red.support.size() && !direct;++v) if (x[v]) {
            int u=blue.support.local_site(red.support.lattice_site(v));direct=u>=0 && y[u];
        }
        TreeCover red_cover(red,uniform),blue_cover(blue,uniform);int completed=0;
        for (int count:{0,1,2,4,-1}) {
            while (completed<count) {red_cover.thin(trees);blue_cover.thin(trees);++completed;}
            auto red_sites=red_cover.mandatory(count<0),blue_sites=blue_cover.mandatory(count<0);
            std::vector<unsigned char> red_mark(red.support.size());
            for (int v:red_sites) {red_mark[v]=1;if (!x[v]) throw std::logic_error("unpaid red gate");}
            int common=0,inner=0;
            for (int u:blue_sites) {
                if (!y[u]) throw std::logic_error("unpaid blue gate");
                int v=red.support.local_site(blue.support.lattice_site(u));if (v<0 || !red_mark[v]) continue;
                ++common;auto p=red.support.location(v);
                inner+=4*std::abs(p.z)<=r && 2*std::max(std::abs(p.x),std::abs(p.y))<=r;
            }
            if (common && !direct) throw std::logic_error("missing required contact");
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<count<<' '
                     <<red_sites.size()<<' '<<blue_sites.size()<<' '<<common<<' '<<inner<<' '
                     <<red.bypass(blue,blue_sites)<<' '<<blue.bypass(red,red_sites)<<' '<<direct<<' '<<uniform<<'\n';
        }
    }
}
