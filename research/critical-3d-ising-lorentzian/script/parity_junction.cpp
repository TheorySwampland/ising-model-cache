// Four-arm roots, exterior access, and the cost of selecting a box after observing two magnetic legs.
#include "four_arm_cut.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

class BoxGrid {
    const Lattice& g;
    int width,side,radius;
public:
    BoxGrid(const Lattice& graph,int s,int r):g(graph),width(s),side(g.n/s),radius(r) {}
    int cell(int vertex) const {
        Point p=g.point[vertex];
        int x=(p.x+g.half)/width,y=(p.y+g.half)/width,z=(p.z+g.half)/width;
        if (x>=side || y>=side || z>=side) return -1;
        return (x*side+y)*side+z;
    }
    Point lower(int j) const {
        return {(j/side/side)*width-g.half, (j/side%side)*width-g.half, (j%side)*width-g.half};
    }
    bool middle(int j) const {
        auto p=lower(j);
        return 4*p.z>=-radius && 4*(p.z+width-1)<=radius;
    }
    std::vector<int> vertices(int j) const {
        auto p=lower(j);
        std::vector<int> out;
        for (int x=0;x<width;++x) for (int y=0;y<width;++y) for (int z=0;z<width;++z)
            out.push_back(g.id(p.x+x,p.y+y,p.z+z));
        return out;
    }
};

struct Junction {
    int roots=0,middle_roots=0;
    std::vector<int> available,good;
};

class MarkedGraph {
    const Lattice& g;
    std::vector<int> index,queue,site;
    std::vector<std::pair<int,int>> edges;
    std::vector<int> label;
public:
    explicit MarkedGraph(const Lattice& grid):g(grid),index(g.point.size(),-1) {}
    void build(const Current& x,const Current& y,const std::vector<int>& wired={}) {
        for (int v:queue) index[v]=-1;
        queue.clear(); edges.clear(); site={-1};
        if (!wired.empty()) {
            site.push_back(wired.front());
            for (int v:wired) {index[v]=1; queue.push_back(v);}
        }
        auto add=[&](int v) {
            if (index[v]<0) {
                index[v]=static_cast<int>(site.size());
                site.push_back(v); queue.push_back(v);
            }
            return index[v];
        };
        for (int mark:{x.a,x.b,y.a,y.b}) edges.push_back({0,add(mark)});
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int e:g.adj[v]) if (e>=0 && x.odd[e]!=y.odd[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                int k=add(u);
                if (v<u && index[v]!=k) edges.push_back({index[v],k});
            }
        }
        label=four_arm_cut(static_cast<int>(site.size()),edges);
    }
    Junction read(const BoxGrid& grid,int radius) const {
        Junction out;
        struct Cell {int first=-1; bool root=false,access=false;};
        std::map<int,Cell> cells;
        for (size_t i=1;i<site.size();++i) {
            if (!label[i]) {
                ++out.roots;
                out.middle_roots+=4*std::abs(g.point[site[i]].z)<=radius;
            }
            int j=grid.cell(site[i]);
            if (j<0) continue;
            auto& c=cells[j];
            if (c.first<0) c.first=label[i];
            c.access|=label[i]==0 || label[i]!=c.first;
            c.root|=label[i]==0;
        }
        for (const auto& item:cells) {
            if (item.second.access) out.available.push_back(item.first);
            if (item.second.root) out.good.push_back(item.first);
        }
        return out;
    }
};

int main(int argc,char** argv) {
    if (argc!=7 && argc!=8) {
        std::cerr<<"usage: parity_junction R half beta burn samples seed [box_draws]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int draws=argc==8 ? std::stoi(argv[7]) : 2;
    double beta=std::stod(argv[3]);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 || draws<1)
        return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    RNG mark(seeds.rng()); MarkedGraph actual(g),contracted(g);
    for (int i=0;i<burn;++i) {red.sweep(); blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample width draws roots middle_roots "
             <<"access root_boxes middle_access middle_boxes inverse middle_inverse\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red.sweep(); blue.sweep();}
        const auto& x=red.cross_record(); const auto& y=blue.cross_record();
        actual.build(x,y);
        for (int s:{3,6,12}) {
            if (s>g.n) continue;
            BoxGrid grid(g,s,r);
            Junction seen=actual.read(grid,r);
            auto middle=[&](int j) {return grid.middle(j);};
            auto middle_n=std::count_if(seen.available.begin(),seen.available.end(),middle);
            auto middle_m=std::count_if(seen.good.begin(),seen.good.end(),middle);
            // Uniformly sample eligible cells without replacement to sum inverse multiplicities.
            std::shuffle(seen.available.begin(),seen.available.end(),mark.rng);
            int n=static_cast<int>(seen.available.size()),trials=std::min(draws,n);
            double inverse=0,middle_inverse=0;
            for (int k=0;k<trials;++k) {
                int j=seen.available[k];
                contracted.build(x,y,grid.vertices(j));
                Junction wired=contracted.read(grid,r);
                if (!std::binary_search(wired.good.begin(),wired.good.end(),j) || wired.good.size()<seen.good.size())
                    throw std::logic_error("four-arm root lost after contracting an exterior access cell");
                inverse+=double(n)/(trials*wired.good.size());
                if (middle(j)) {
                    auto count=std::count_if(wired.good.begin(),wired.good.end(),middle);
                    if (!count || count<middle_m) throw std::logic_error("middle roots lost under contraction");
                    middle_inverse+=double(n)/(trials*count);
                }
            }
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<s<<' '<<trials<<' '
                     <<seen.roots<<' '<<seen.middle_roots<<' '<<n<<' '<<seen.good.size()<<' '<<middle_n<<' '
                     <<middle_m<<' '<<inverse<<' '<<middle_inverse<<'\n';
        }
    }
}
