// Marked contacts in two independently sampled pairs of identically sourced currents.
#include "doubled_magnetic_chain.hpp"
#include "magnetic_ball.hpp"

struct Visibility {
    int red=0,blue=0,common=0,direct=0,red_seen=0,blue_seen=0,diameter=0,cross=0;
    bool anywhere=false;
};

class ColorSupports {
    const Lattice& graph;
    std::vector<int> stamp,queue,touched,blue_component;
    std::vector<unsigned char> open,seen;
    std::array<const Current*,4> currents{};
    double even;
    RNG rng;
    int step=0;
    bool occupied(int e,int use) {
        if (stamp[e]!=step) {
            unsigned char mask=0;
            for (int j=0;j<4;++j) if (currents[j]->odd[e] || rng.unit()<even) mask|=1<<j;
            stamp[e]=step; open[e]=mask;
        }
        return open[e]&use;
    }
    bool visit(int root,int target,int colors,unsigned char flag,bool keep) {
        queue={root};
        if (!seen[root]) touched.push_back(root);
        seen[root]|=flag;
        for (size_t j=0;j<queue.size();++j) {
            int v=queue[j];
            if (!keep && v==target) return true;
            for (int e:graph.adj[v]) if (e>=0) {
                int u=graph.edge[e].a^graph.edge[e].b^v;
                if ((seen[u]&flag) || !occupied(e,colors)) continue;
                if (!seen[u]) touched.push_back(u);
                seen[u]|=flag; queue.push_back(u);
            }
        }
        return target>=0 && (seen[target]&flag);
    }
public:
    ColorSupports(const Lattice& g,double beta,uint64_t seed)
        :graph(g),stamp(g.edge.size()),open(g.edge.size()),seen(g.point.size()),
         even(1-1/std::cosh(beta)),rng(seed) {}
    Visibility sample(const DoubledMagneticChain& a,const DoubledMagneticChain& b,int r) {
        currents={&a.one(),&a.two(),&b.one(),&b.two()}; ++step;
        for (int v:touched) seen[v]=0;
        touched.clear();
        int x=a.one().a,y=b.one().a;
        visit(x,-1,3,1,true);
        Visibility s;
        auto inner=[&](int v){auto p=graph.point[v];return 4*std::abs(p.z)<=r && 2*std::max(std::abs(p.x),std::abs(p.y))<=r;};
        for (int v:queue) s.red+=inner(v);
        visit(y,-1,12,2,true); blue_component=queue;
        for (int i=0;i<4;++i) visit(i<2 ? x : y,-1,1<<i,4<<i,true);
        int lo[3]={graph.half,graph.half,graph.half},hi[3]={-graph.half,-graph.half,-graph.half};
        for (int v:blue_component) {
            bool both=seen[v]&1; s.anywhere|=both;
            if (!inner(v)) continue;
            ++s.blue;
            if (!both) continue;
            ++s.common;
            bool red=seen[v]&12,blue=seen[v]&48;
            s.red_seen+=red; s.blue_seen+=blue; s.direct+=red && blue;
            auto p=graph.point[v]; int pos[3]={p.x,p.y,p.z};
            for (int j=0;j<3;++j) {lo[j]=std::min(lo[j],pos[j]); hi[j]=std::max(hi[j],pos[j]);}
        }
        if (s.common) for (int j=0;j<3;++j) s.diameter=std::max(s.diameter,hi[j]-lo[j]);
        // Reuse one search bit for each cross pair. All occupied-edge decisions are shared.
        for (int i=0;i<2;++i) for (int j=2;j<4;++j) {
            s.cross+=visit(x,y,(1<<i)|(1<<j),64,false);
            for (int v:queue) seen[v]&=~64;
        }
        if (s.direct && !s.cross) throw std::logic_error("visible common site without physical cross contact");
        return s;
    }
};

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: doubled_arm_contact R half beta burn samples seed\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]); RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    DoubledMagneticChain red(g,beta,seeds.rng(),a,b),blue(g,beta,seeds.rng(),c,d);
    ColorSupports test(g,beta,seeds.rng());
    for (int j=0;j<burn;++j) {red.sweep();blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample red blue common direct red_seen blue_seen "
             <<"diameter anywhere cross a b c d\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red.sweep();blue.sweep();}
        auto s=test.sample(red,blue,r);
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<s.red<<' '<<s.blue<<' '
                 <<s.common<<' '<<s.direct<<' '<<s.red_seen<<' '<<s.blue_seen<<' '<<s.diameter<<' '
                 <<s.anywhere<<' '<<s.cross<<' '<<red.one().a<<' '<<red.one().b<<' '<<blue.one().a<<' '<<blue.one().b<<'\n';
    }
}
