// Condition the four-source parity on the FK graph and discard all forced one-versus-three arms.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include "terminal_network.hpp"
#include <string>

struct Result {
    int physical=0,all=0,forced=0,bridge=0,balanced=0,fork=0,four=0,rank=0,sites=0;
    double transmission=0;
};

class Substrate {
    const Lattice& g;
    std::vector<unsigned char> open;
    std::vector<int> sign,index,sites;
    DSU components;
public:
    explicit Substrate(const Lattice& grid):g(grid),open(g.edge.size()),sign(g.point.size()),
        index(g.point.size(),-1),components(static_cast<int>(g.point.size())) {}
    bool lift(const Current& x,const Current& y,double theta,double add,RNG& fill,RNG& color) {
        components.clear();
        for (size_t e=0;e<g.edge.size();++e) {
            open[e]=x.odd[e] || y.odd[e] || fill.unit()<theta;
            if (open[e]) components.join(g.edge[e].a,g.edge[e].b);
        }
        bool physical=components.root(x.a)==components.root(y.a);
        for (int i=0;i<static_cast<int>(sign.size());++i) if (components.p[i]<0) sign[i]=color.bit();
        for (int i=0;i<static_cast<int>(sign.size());++i) sign[i]=sign[components.root(i)];
        for (size_t e=0;e<g.edge.size();++e) if (!open[e]) {
            const auto& f=g.edge[e];
            open[e]=sign[f.a]==sign[f.b] && color.unit()<add;
        }
        return physical;
    }
    bool marked(const std::array<int,4>& original,std::vector<std::pair<int,int>>& edges,
                std::array<int,4>& marks) {
        for (int v:sites) index[v]=-1;
        sites={original[0]}; index[sites.front()]=0;
        for (size_t i=0;i<sites.size();++i) {
            int v=sites[i];
            for (int e:g.adj[v]) if (e>=0 && open[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (index[u]<0) {index[u]=static_cast<int>(sites.size()); sites.push_back(u);}
                if (v<u) edges.emplace_back(index[v],index[u]);
            }
        }
        for (int j=0;j<4;++j) marks[j]=index[original[j]];
        return *std::min_element(marks.begin(),marks.end())>=0;
    }
    int size() const {return static_cast<int>(sites.size());}
};

// In a two-terminal odd sector the ports meet surely. Only balanced and branching blocks reach here.
double evaluate(const Block& b,int graph_size,double t,int draws,RNG& rng) {
    if (b.edge.size()==1) return t;
    int n=static_cast<int>(b.vertex.size());
    std::vector<int> id(graph_size);
    for (int i=0;i<n;++i) id[b.vertex[i]]=i;
    std::vector<std::pair<int,int>> chords;
    std::vector<std::vector<int>> tree(n);
    DSU forest(n);
    for (auto [v,u]:b.edge) {
        v=id[v]; u=id[u];
        if (forest.join(v,u)) {tree[v].push_back(u); tree[u].push_back(v);}
        else chords.emplace_back(v,u);
    }
    std::vector<int> order{0},parent(n,-2),charge(n);
    parent[0]=-1;
    for (size_t j=0;j<order.size();++j) for (int u:tree[order[j]]) if (parent[u]==-2) {
        parent[u]=order[j]; order.push_back(u);
    }
    for (size_t k=0;k<b.port.size();++k) charge[id[b.port[k]]]=b.count[k]%2;
    int hits=0;
    for (int j=0;j<draws;++j) {
        auto parity=charge;
        forest.clear();
        for (auto [v,u]:chords) {
            bool odd=rng.bit();
            if (odd) {parity[v]^=1; parity[u]^=1;}
            if (odd || rng.unit()<t) forest.join(v,u);
        }
        for (auto i=order.rbegin();i!=order.rend();++i) {
            int v=*i,p=parent[v]; if (p<0) continue;
            parity[p]^=parity[v];
            if (parity[v] || rng.unit()<t) forest.join(v,p);
        }
        if (parity[0]) throw std::logic_error("inconsistent local source boundary");
        int root=forest.root(id[b.port[0]]);
        hits+=std::all_of(b.port.begin()+1,b.port.end(),[&](int v){return forest.root(id[v])==root;});
    }
    return double(hits)/draws;
}

int main(int argc,char** argv) {
    if (argc!=8 && argc!=9) {std::cerr<<"usage: four_arm_substrate R half beta burn samples seed draws [reduce]\n"; return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int draws=std::stoi(argv[7]); double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 || draws<1)
        return 2;
    bool reduce=argc==9 && std::string(argv[8])=="reduce";
    if (argc==9 && !reduce) return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,seeds.rng(),a,b,1,true),two(g,beta,seeds.rng(),c,d,1,true);
    Substrate f(g); RNG fill(seeds.rng()),color(seeds.rng()),resample(seeds.rng());
    RNG reduction(seeds.rng());
    for (int j=0;j<burn;++j) {one.sweep(); two.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample draws physical all forced bridges balanced "
             <<"fork four rank sites transmission";
    if (reduce) std::cout<<" lower upper reduced_rank reduced_vertices resolved merged";
    std::cout<<'\n';
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {one.sweep(); two.sweep();}
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        Result z;
        double lower=0,upper=0,reduced_rank=0,reduced_vertices=0,resolved=0,merged=0;
        z.physical=f.lift(x,y,t*t,-std::expm1(-2*beta),fill,color);
        std::vector<std::pair<int,int>> edges; std::array<int,4> marks{};
        z.all=f.marked({x.a,x.b,y.a,y.b},edges,marks);
        if (z.all) {
            auto active=active_blocks(f.size(),edges,marks);
            z.forced=active.empty(); z.transmission=1;
            for (const auto& b:active) {
                z.bridge+=b.edge.size()==1; z.balanced+=b.port.size()==2;
                z.fork+=b.port.size()==3; z.four+=b.port.size()==4;
                z.rank+=static_cast<int>(b.edge.size()+1-b.vertex.size());
                z.sites+=static_cast<int>(b.vertex.size());
                z.transmission*=evaluate(b,f.size(),t,draws,resample);
                if (reduce && b.port.size()==4) {
                    std::vector<int> key(f.size());
                    for (size_t j=0;j<b.vertex.size();++j) key[b.vertex[j]]=static_cast<int>(j);
                    std::vector<std::pair<int,int>> local;
                    for (auto [v,u]:b.edge) local.emplace_back(key[v],key[u]);
                    std::array<int,4> ends{};
                    for (int j=0;j<4;++j) ends[j]=key[b.port[j]];
                    for (int j=0;j<draws;++j) {
                        TerminalNetwork network(static_cast<int>(b.vertex.size()),local,ends,t);
                        auto core=network.reduce(reduction);
                        lower+=core.lower/draws;
                        upper+=core.upper/draws;
                        resolved+=double(core.resolved)/draws;
                        merged+=double(core.groups<4)/draws;
                        reduced_rank+=double(core.rank)/draws;
                        reduced_vertices+=double(core.vertices)/draws;
                    }
                }
            }
        }
        if (z.physical>z.all || z.forced>z.physical || z.fork+2*z.four>2)
            throw std::logic_error("inconsistent physical substrate");
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<draws<<' '
                 <<z.physical<<' '<<z.all<<' '<<z.forced<<' '<<z.bridge<<' '<<z.balanced<<' '
                 <<z.fork<<' '<<z.four<<' '<<z.rank<<' '<<z.sites<<' '<<z.transmission;
        if (reduce) std::cout<<' '<<lower<<' '<<upper<<' '<<reduced_rank<<' '<<reduced_vertices<<' '<<resolved<<' '<<merged;
        std::cout<<'\n';
    }
}
