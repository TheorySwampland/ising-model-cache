// Two actual source currents with a joint, mobile pair of observation marks.
#include "magnetic_ball.hpp"
#include "tree_cut.hpp"
#include <string>

struct Candidate {int v,w; double weight;};

class SourceCurrent {
    const Lattice& g;
    const Source& source;
    double t;
public:
    FKSampler fk;
    Current state;
    std::vector<double> mass;
    SourceCurrent(const Lattice& grid,const Source& f,int target,double beta,uint64_t seed)
        : g(grid),source(f),t(std::tanh(beta)),fk(g,beta,seed),
          state{f.front().u,target,std::vector<unsigned char>(g.edge.size())},mass(g.point.size()) {
        Point end=g.point[target];
        for (int v=state.a;v!=target;) {
            Point p=g.point[v];
            int k=p.x!=end.x ? (p.x<end.x ? 0 : 1) : p.y!=end.y ? (p.y<end.y ? 2 : 3) : (p.z<end.z ? 4 : 5);
            int e=g.adj[v][k];
            state.odd[e]=1;
            v=g.edge[e].a^g.edge[e].b^v;
        }
    }
    void open_graph() {
        fk.d.clear(); fk.forest.clear(); fk.chord.clear();
        for (size_t i=0;i<g.edge.size();++i) {
            if (!state.odd[i] && fk.rng.unit()>=t) continue;
            auto e=g.edge[i];
            (fk.d.join(e.a,e.b) ? fk.forest : fk.chord).push_back(static_cast<int>(i));
        }
        std::fill(mass.begin(),mass.end(),0);
        for (auto x : source) mass[fk.d.root(x.u)]+=x.w;
    }
    double at(int v) {return mass[fk.d.root(v)];}
    void mark(int target) {
        int root=fk.d.root(target),a=-1;
        double choice=fk.rng.unit()*mass[root];
        for (auto x : source) if (fk.d.root(x.u)==root) {
            a=x.u;
            if ((choice-=x.w)<=0) break;
        }
        if (a<0) throw std::logic_error("magnetic endpoint missing");
        state=fk.parity(a,target);
    }
};

class PairChain {
    const Lattice& grid;
    const std::vector<Candidate>& pairs;
    std::vector<double> prefix;
    std::vector<int> parent,queue;
    double even_probability;
    RNG rng;
public:
    SourceCurrent red,blue;
    int center=-1,orientation=0;
    PairChain(const Lattice& g,const Source& a,const Source& b,const std::vector<Candidate>& sites,
              double beta,uint64_t seed) : grid(g),pairs(sites),prefix(sites.size()),parent(g.point.size(),-2),
        even_probability(std::pow(std::tanh(beta),2)),rng(seed^0x8075ecbd14538351ULL),
        red(g,a,sites.front().v,beta,seed),blue(g,b,sites.front().w,beta,seed^0x5769e1a6f1ce8833ULL) {}

    void step() {
        red.open_graph(); blue.open_graph();
        double total=0;
        for (size_t i=0;i<pairs.size();++i) {
            auto p=pairs[i];
            total+=p.weight*(red.at(p.v)*blue.at(p.w)+red.at(p.w)*blue.at(p.v));
            prefix[i]=total;
        }
        if (!(total>0)) throw std::logic_error("marked pair disappeared");
        double choice=std::min(rng.unit()*total,std::nextafter(total,0.));
        size_t i=std::upper_bound(prefix.begin(),prefix.end(),choice)-prefix.begin();
        auto p=pairs.at(i);
        double direct=red.at(p.v)*blue.at(p.w), reverse=red.at(p.w)*blue.at(p.v);
        double orientation_choice=std::min(rng.unit()*(direct+reverse),std::nextafter(direct+reverse,0.));
        orientation=orientation_choice<direct ? 0 : 1;
        center=p.v;
        red.mark(orientation ? p.w : p.v);
        blue.mark(orientation ? p.v : p.w);
    }

    void switch_pair() {
        if (!rng.bit()) return;
        for (int v : queue) parent[v]=-2;
        queue={center};
        parent[center]=-1;
        int end=(red.state.b==center) ? blue.state.b : red.state.b;
        for (size_t i=0;i<queue.size() && parent[end]==-2;++i) {
            int v=queue[i];
            for (int e : grid.adj[v]) if (e>=0) {
                int u=grid.edge[e].a^grid.edge[e].b^v;
                if (parent[u]!=-2) continue;
                if (!red.state.odd[e] && !blue.state.odd[e] && rng.unit()>=even_probability) continue;
                parent[u]=e;
                queue.push_back(u);
            }
        }
        if (parent[end]==-2) return;
        // The path depends only on the uncoloured support and the fixed first tip.
        for (int v=end;v!=center;) {
            int e=parent[v];
            red.state.odd[e]^=1; blue.state.odd[e]^=1;
            v=grid.edge[e].a^grid.edge[e].b^v;
        }
        std::swap(red.state.b,blue.state.b);
        orientation^=1;
    }
};

struct Trial {bool separate; double load;};
class UnionQuery {
    const Lattice& g;
    const SlabHole& tree;
    RNG rng;
    double beta,t;
    std::vector<unsigned char> edge_state,seen;
    std::vector<int> inspected,touched,queue;
public:
    UnionQuery(const Lattice& grid,const SlabHole& marks,double k,uint64_t seed) : g(grid),tree(marks),
        rng(seed),beta(k),t(std::tanh(k)),edge_state(g.edge.size()),seen(g.point.size()) {}

    Trial measure(const Current& red,const Current& blue,int center,bool weigh) {
        for (int e : inspected) edge_state[e]=0;
        for (int v : touched) seen[v]=0;
        inspected.clear(); touched.clear();
        double load=0;
        for (int start : {red.a,blue.a}) {
            if (seen[start]) return {false,0};
            seen[start]=1; touched.push_back(start); queue={start};
            for (size_t i=0;i<queue.size();++i) {
                int v=queue[i];
                for (int e : g.adj[v]) if (e>=0) {
                    if (!edge_state[e]) {
                        bool a=red.odd[e], b=blue.odd[e];
                        bool open=a || b || rng.unit()<t*t;
                        edge_state[e]=open ? 2 : 1;
                        inspected.push_back(e);
                        if (open && weigh) {
                            double units=(a==b) ? 2*beta/t : beta*(1/t+t);
                            load+=units*tree.bond_given_leaf(center,g.edge[e]);
                        }
                    }
                    if (edge_state[e]==1) continue;
                    int u=g.edge[e].a^g.edge[e].b^v;
                    if (seen[u]) continue;
                    if (start==red.a && u==blue.a) return {false,0};
                    seen[u]=1; touched.push_back(u); queue.push_back(u);
                }
            }
            if (!weigh) break;
        }
        return {true,load};
    }
};

int main(int argc,char** argv) {
    if (argc<8 || argc>10) {
        std::cerr<<"usage: thermal_pair R half beta spacing|packet burn samples seed [lag] [switch]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[5]),samples=std::stoi(argv[6]);
    double beta=std::stod(argv[3]);
    bool packet=std::string(argv[4])=="packet";
    int spacing=packet ? 0 : std::stoi(argv[4]);
    uint64_t seed=std::stoull(argv[7]);
    bool exchange=std::string(argv[argc-1])=="switch";
    int positional=argc-int(exchange);
    if (positional<8 || positional>9) return 2;
    int lag=positional==9 ? std::stoi(argv[8]) : r;
    if (r<4 || h<1 || h>70 || (!packet && (spacing<1 || spacing>r/4)) ||
        lag<1 || lag>2*h || !(beta>0) || !std::isfinite(beta) || burn<0 || samples<1) return 2;
    Lattice g(h,0,0);
    int lo=-lag/2;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,lo+lag,1);
    SlabHole tree(g,r,1.5,true);
    std::vector<Candidate> pairs;
    if (packet) {
        auto first=time_disk_pair(g,r,-1,lo,-1),second=time_disk_pair(g,r,1,lo+lag,-1);
        for (auto u : first) for (auto v : second) pairs.push_back({u.u,v.u,u.w*v.w});
    } else {
        for (int v=0;v<static_cast<int>(g.point.size());++v) if (tree.eligible(v)) {
            for (auto d : {Point{spacing,0,0},Point{-spacing,0,0},Point{0,spacing,0},Point{0,-spacing,0},
                           Point{0,0,spacing},Point{0,0,-spacing}}) {
                auto p=g.point[v];
                int x=p.x+d.x,y=p.y+d.y,z=p.z+d.z;
                if (std::max({std::abs(x),std::abs(y),std::abs(z)})<=h) pairs.push_back({v,g.id(x,y,z),1});
            }
        }
    }
    if (pairs.empty()) return 2;
    PairChain chain(g,a,b,pairs,beta,seed);
    UnionQuery query(g,tree,beta,seed^0x73eeb19c5392dcb3ULL);
    auto sweep=[&](){chain.step(); if (exchange) chain.switch_pair();};
    for (int i=0;i<burn;++i) sweep();
    std::cout<<std::setprecision(12)<<"R half beta lag spacing exchange seed sample separate orientation load\n";
    for (int i=0;i<samples;++i) {
        for (int gap=0;gap<4;++gap) sweep();
        auto result=query.measure(chain.red.state,chain.blue.state,chain.center,spacing==1);
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<spacing<<' '<<exchange<<' '<<seed<<' '<<i<<' '
                 <<result.separate<<' '<<chain.orientation<<' '<<result.load<<'\n';
    }
}
