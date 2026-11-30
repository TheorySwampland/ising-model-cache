#include "magnetic_ball.hpp"
#include "magnetic_passage.hpp"
#include "magnetic_tree_cover.hpp"
#include "four_port_block.hpp"

// In the augmented graph a simple source path closes to a cycle through the added edge.
static std::vector<int> path_vertices(int n,const std::vector<std::pair<int,int>>& edges,int a,int b) {
    auto augmented=edges;augmented.emplace_back(a,b);
    for (auto& block:vertex_blocks(n,augmented,a)) {
        bool first=false,last=false;
        for (int v:block.vertex) {first|=v==a;last|=v==b;}
        if (first && last) return std::move(block.vertex);
    }
    throw std::logic_error("source edge outside a block");
}

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: vacuum_disjoint_passage R half beta burn samples seed\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]);RNG seeds(seed);Lattice lattice(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(lattice,r,-1,lo,1),b=time_disk_pair(lattice,r,1,hi,1);
    auto c=time_disk_pair(lattice,r,-1,lo,-1),d=time_disk_pair(lattice,r,1,hi,-1);
    DoubledMagneticChain rc(lattice,beta,seeds.rng(),a,b),bc(lattice,beta,seeds.rng(),c,d);
    MarkedColor red(lattice),blue(lattice);RNG fill(seeds.rng()),trees(seeds.rng());
    auto inner=[&](Point p){return 4*std::abs(p.z)<=r && 2*std::max(std::abs(p.x),std::abs(p.y))<=r;};
    for (int j=0;j<burn;++j) {rc.sweep();bc.sweep();}
    std::cout<<"R half beta burn seed sample trees inner shared_routes singleton binary forced searches actual\n";
    for (int sample=0;sample<samples;++sample) {
        for (int j=0;j<4;++j) {rc.sweep();bc.sweep();}
        red.draw(rc,t*t,fill);blue.draw(bc,t*t,fill);
        MagneticSeparatorGraph rfull(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        MagneticSeparatorGraph bfull(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        auto rodd=rfull.marked_odd_component(red.odd),bodd=bfull.marked_odd_component(blue.odd);
        std::array<bool,2> actual{};
        for (int v=0;v<red.support.size();++v) if (rodd[v]) {
            int u=blue.support.local_site(red.support.lattice_site(v));
            if (u>=0 && bodd[u]) {actual[0]=true;actual[1]|=inner(red.support.location(v));}
        }
        TreeCover red_cover(red,true),blue_cover(blue,true);int completed=0;
        for (int q:{0,1,2,4,-1}) {
            while (completed<q) {red_cover.thin(trees);blue_cover.thin(trees);++completed;}
            auto re=red_cover.topology(q<0),be=blue_cover.topology(q<0);
            auto rv=path_vertices(red.support.size(),re,red.marks[0],red.marks[1]);
            auto bv=path_vertices(blue.support.size(),be,blue.marks[0],blue.marks[1]);
            std::vector<unsigned char> bactive(blue.support.size());for (int u:bv) bactive[u]=1;
            for (int inside=0;inside<2;++inside) {
                int count=0;std::vector<int> rt(red.support.size(),-1),bt(blue.support.size(),-1);
                for (int v:rv) {
                    if (inside && !inner(red.support.location(v))) continue;
                    int u=blue.support.local_site(red.support.lattice_site(v));
                    if (u>=0 && bactive[u]) {rt[v]=bt[u]=count;++count;}
                }
                PassageGraph rp(re,rt,count,red.marks[0],red.marks[1]);
                PassageGraph bp(be,bt,count,blue.marks[0],blue.marks[1]);
                auto p=DisjointPassage(rp,bp,count).solve();
                if (p.forced && !actual[inside]) throw std::logic_error("unpaid unavoidable passage");
                std::cout<<r<<' '<<h<<' '<<std::setprecision(12)<<beta<<' '<<burn<<' '<<seed<<' '<<sample<<' '
                         <<q<<' '<<inside<<' '<<count<<' '<<p.singleton<<' '<<p.binary<<' '<<p.forced<<' '
                         <<p.searches<<' '<<actual[inside]<<'\n';
            }
        }
    }
}
