// Find the unique bridgeless center in the component of all four odd marks.
#include "four_arm_cut.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

struct Center {
    int vertices=0,rank=0,diameter=0,arms=0,roots=0,inner=0,touches=0;
};

class ParityCenter {
    const Lattice& g;
    std::vector<int> index,sites;
public:
    explicit ParityCenter(const Lattice& lattice):g(lattice),index(g.point.size(),-1) {}
    Center read(const Current& x,const Current& y,int r) {
        for (int v:sites) index[v]=-1;
        sites={x.a}; index[x.a]=0;
        std::vector<std::pair<int,int>> edges;
        for (size_t i=0;i<sites.size();++i) {
            int v=sites[i];
            for (int e:g.adj[v]) if (e>=0 && x.odd[e]!=y.odd[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (index[u]<0) {index[u]=static_cast<int>(sites.size()); sites.push_back(u);}
                if (v<u) edges.emplace_back(index[v],index[u]);
            }
        }
        std::array<int,4> marks{index[x.a],index[x.b],index[y.a],index[y.b]};
        if (*std::min_element(marks.begin(),marks.end())<0) return {};
        int n=static_cast<int>(sites.size());
        std::vector<std::vector<int>> adj(n);
        for (int i=0;i<static_cast<int>(edges.size());++i) {
            adj[edges[i].first].push_back(i); adj[edges[i].second].push_back(i);
        }
        std::vector<int> order{0},stack{0},parent(n,-1),arrival(n,-1),low(n),cursor(n),below(n);
        std::vector<bool> cut(edges.size());
        for (int v:marks) ++below[v];
        arrival[0]=low[0]=0;
        while (!stack.empty()) {
            int v=stack.back();
            if (cursor[v]<static_cast<int>(adj[v].size())) {
                int e=adj[v][cursor[v]++];
                if (e==parent[v]) continue;
                int u=edges[e].first^edges[e].second^v;
                if (arrival[u]>=0) {low[v]=std::min(low[v],arrival[u]); continue;}
                parent[u]=e; arrival[u]=low[u]=static_cast<int>(order.size());
                order.push_back(u); stack.push_back(u);
            } else {
                stack.pop_back();
                if (parent[v]<0) continue;
                int p=stack.back();
                low[p]=std::min(low[p],low[v]); below[p]+=below[v];
                cut[parent[v]]=low[v]>arrival[p];
            }
        }
        std::vector<int> block(n),out(1),external(1);
        for (int v:order) if (parent[v]>=0) {
            int e=parent[v],p=edges[e].first^edges[e].second^v;
            if (!cut[e]) {block[v]=block[p]; continue;}
            if (below[v]!=1 && below[v]!=3) throw std::logic_error("incorrect odd bridge cut");
            block[v]=static_cast<int>(out.size()); out.push_back(0); external.push_back(0);
            ++out[below[v]==3 ? block[p] : block[v]];
            ++external[block[p]]; ++external[block[v]];
        }
        if (std::count(out.begin(),out.end(),0)!=1 || *std::max_element(out.begin(),out.end())>1)
            throw std::logic_error("missing unique center of four marks");
        int center=static_cast<int>(std::find(out.begin(),out.end(),0)-out.begin());
        Center result;
        result.arms=external[center];
        if (result.arms!=std::count_if(marks.begin(),marks.end(),[&](int v){return block[v]!=center;}))
            throw std::logic_error("outside marks do not lie on distinct arms");
        int low_x=g.half,low_y=g.half,low_z=g.half,hi_x=-g.half,hi_y=-g.half,hi_z=-g.half;
        int inner=0;
        for (int v:order) if (block[v]==center) {
            auto q=g.point[sites[v]];
            ++result.vertices;
            low_x=std::min(low_x,q.x); low_y=std::min(low_y,q.y); low_z=std::min(low_z,q.z);
            hi_x=std::max(hi_x,q.x); hi_y=std::max(hi_y,q.y); hi_z=std::max(hi_z,q.z);
            inner+=4*std::abs(q.z)<=r && 2*std::max(std::abs(q.x),std::abs(q.y))<=r;
        }
        result.inner=inner==result.vertices;
        result.touches=inner>0;
        result.diameter=std::max({hi_x-low_x,hi_y-low_y,hi_z-low_z});
        result.rank=1-result.vertices+static_cast<int>(std::count_if(edges.begin(),edges.end(),
            [&](auto e){return block[e.first]==center && block[e.second]==center;}));
        // Independent four-edge fan criterion in the graph with the four spokes to vertex 0.
        for (auto& e:edges) {++e.first; ++e.second;}
        for (int v:marks) edges.emplace_back(0,v+1);
        auto labels=four_arm_cut(n+1,edges);
        for (int v:order) if (!labels[v+1]) {
            ++result.roots;
            if (block[v]!=center) throw std::logic_error("four-arm root outside the center");
        }
        if (!result.roots) throw std::logic_error("connected marks have no four-arm root");
        return result;
    }
};

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: parity_center R half beta burn samples seed\n"; return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,seeds.rng(),a,b,1,true),two(g,beta,seeds.rng(),c,d,1,true);
    ParityCenter probe(g);
    for (int j=0;j<burn;++j) {one.sweep(); two.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample vertices rank diameter arms roots inner touches\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {one.sweep(); two.sweep();}
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        auto t=probe.read(x,y,r);
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<t.vertices<<' '<<t.rank
                 <<' '<<t.diameter<<' '<<t.arms<<' '<<t.roots<<' '<<t.inner<<' '<<t.touches<<'\n';
    }
}
