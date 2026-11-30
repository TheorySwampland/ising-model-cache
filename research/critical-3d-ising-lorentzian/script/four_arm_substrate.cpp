// Condition the four-source parity on the FK graph and discard all forced one-versus-three arms.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

struct Block {
    std::vector<std::pair<int,int>> edge;
    std::vector<int> vertex,port,count;
};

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

std::vector<Block> active_blocks(int n,const std::vector<std::pair<int,int>>& edges,const std::array<int,4>& marks) {
    std::vector<std::vector<int>> adj(n);
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        adj[edges[i].first].push_back(i); adj[edges[i].second].push_back(i);
    }
    std::vector<int> stack{0},history,parent(n,-1),seen(n,-1),low(n),cursor(n),listed(n,-1);
    std::vector<Block> blocks;
    int clock=0; seen[0]=low[0]=clock++;
    while (!stack.empty()) {
        int v=stack.back();
        if (cursor[v]<static_cast<int>(adj[v].size())) {
            int e=adj[v][cursor[v]++]; if (e==parent[v]) continue;
            int u=edges[e].first^edges[e].second^v;
            if (seen[u]>=0) {
                if (seen[u]<seen[v]) {history.push_back(e); low[v]=std::min(low[v],seen[u]);}
                continue;
            }
            history.push_back(e); stack.push_back(u);
            parent[u]=e; seen[u]=low[u]=clock++;
            continue;
        }
        stack.pop_back();
        if (stack.empty()) continue;
        int p=stack.back();
        low[p]=std::min(low[p],low[v]);
        if (low[v]<seen[p]) continue;
        int id=static_cast<int>(blocks.size()); blocks.emplace_back();
        auto& b=blocks.back();
        int e;
        do {
            e=history.back(); history.pop_back();
            auto f=edges[e]; b.edge.push_back(f);
            for (int u:{f.first,f.second}) if (listed[u]!=id) {listed[u]=id; b.vertex.push_back(u);}
        } while (e!=parent[v]);
    }
    // The incidence tree includes all original vertices, not just articulation points.
    std::vector<std::vector<int>> tree(n+blocks.size());
    for (int i=0;i<static_cast<int>(blocks.size());++i) for (int v:blocks[i].vertex) {
        tree[v].push_back(n+i); tree[n+i].push_back(v);
    }
    std::vector<int> order{0},up(tree.size(),-2),below(tree.size());
    up[0]=-1;
    for (int m:marks) ++below[m];
    for (size_t j=0;j<order.size();++j) {
        int v=order[j];
        for (int u:tree[v]) if (up[u]==-2) {up[u]=v; order.push_back(u);}
    }
    if (order.size()!=tree.size()) throw std::logic_error("disconnected block-cut tree");
    for (auto i=order.rbegin();i!=order.rend();++i) if (up[*i]>=0) below[up[*i]]+=below[*i];
    std::vector<Block> active;
    for (int i=0;i<static_cast<int>(blocks.size());++i) {
        auto& b=blocks[i];
        for (int v:b.vertex) {
            int k=up[n+i]==v ? 4-below[n+i] : below[v];
            if (k>0) {b.port.push_back(v); b.count.push_back(k);}
        }
        if (b.port.size()<2 || (b.port.size()==2 && b.count[0]!=2)) continue;
        active.push_back(std::move(b));
    }
    return active;
}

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
    if (argc!=8) {std::cerr<<"usage: four_arm_substrate R half beta burn samples seed draws\n"; return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int draws=std::stoi(argv[7]); double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 || draws<1)
        return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,seeds.rng(),a,b,1,true),two(g,beta,seeds.rng(),c,d,1,true);
    Substrate f(g); RNG fill(seeds.rng()),color(seeds.rng()),resample(seeds.rng());
    for (int j=0;j<burn;++j) {one.sweep(); two.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample draws physical all forced bridges balanced "
             <<"fork four rank sites transmission\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {one.sweep(); two.sweep();}
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        Result z;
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
            }
        }
        if (z.physical>z.all || z.forced>z.physical || z.fork+2*z.four>2)
            throw std::logic_error("inconsistent physical substrate");
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<draws<<' '
                 <<z.physical<<' '<<z.all<<' '<<z.forced<<' '<<z.bridge<<' '<<z.balanced<<' '
                 <<z.fork<<' '<<z.four<<' '<<z.rank<<' '<<z.sites<<' '<<z.transmission<<'\n';
    }
}
