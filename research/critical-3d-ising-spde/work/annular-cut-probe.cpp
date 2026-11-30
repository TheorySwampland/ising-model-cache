// Replays the original R=4 physical histories; all diagnostic midpoint streams are new.
#define main previous_annular_probe_main
#include "annular-probe.cpp"
#undef main
#include <deque>
#include <functional>
#include <map>
#include <sstream>

namespace cut_probe {
constexpr int radius=4, draw_groups=4;
constexpr double susceptibility=31.62, candidate_probability=.65;
const double physical_probability=1-(1-bond)*(1-bond);
const double extra_probability=(candidate_probability-physical_probability)/(1-physical_probability);

// One independent Bernoulli in each of 64 lanes. Each bit plane is an independent
// RNG word. Stop comparisons as soon as no lane still matches the threshold.
struct BernoulliLanes {
    U64 threshold;
    explicit BernoulliLanes(double p):threshold(U64(std::ceil(p*0x1p53))) {}
    U64 draw(Rng& rng) const {
        if (threshold==(U64(1)<<53)) return UINT64_MAX;
        if (!threshold) return 0;
        U64 undecided=UINT64_MAX,accepted=0;
        for (int k=52;k>=0 && undecided;--k) {
            U64 bits=rng();
            if ((threshold>>k)&1) {accepted|=undecided&~bits;undecided&=bits;}
            else undecided&=~bits;
        }
        return accepted;
    }
};

struct TaggedEdge {int u,v,gate;};
struct Arc {int to,gate,residual;};

// Vertices 0 and 1 represent the two boundary sets. Multiple physical edges
// remain separate. The gate index refers to the same physical edge in all bands.
struct Network {
    int n;
    std::vector<TaggedEdge> edges;
    std::vector<int> start;
    std::vector<Arc> arcs;
    Network(int count,std::vector<TaggedEdge> bonds):n(count),edges(std::move(bonds)),start(n+1) {
        for (auto e:edges) {++start[e.u+1];++start[e.v+1];}
        for (int i=0;i<n;++i) start[i+1]+=start[i];
        arcs.resize(2*edges.size());auto pos=start;
        for (int j=0;j<int(edges.size());++j) {
            auto e=edges[j];
            arcs[pos[e.u]++]={e.v,e.gate,2*j};arcs[pos[e.v]++]={e.u,e.gate,2*j+1};
        }
    }
    U64 no_path(const std::vector<U64>& gate) const {
        std::vector<U64> seen(n),pending(n);
        std::vector<unsigned char> queued(n);
        std::deque<int> next{0};seen[0]=pending[0]=UINT64_MAX;queued[0]=1;
        while (!next.empty() && seen[1]!=UINT64_MAX) {
            int i=next.front();next.pop_front();queued[i]=0;
            U64 active=pending[i]&~seen[1];pending[i]=0;
            if (!active) continue;
            for (int j=start[i];j<start[i+1];++j) {
                auto a=arcs[j];U64 fresh=active&gate[a.gate]&~seen[a.to];
                if (!fresh) continue;
                seen[a.to]|=fresh;
                if (a.to==1) continue;
                pending[a.to]|=fresh;
                if (!queued[a.to]) {queued[a.to]=1;next.push_back(a.to);}
            }
        }
        return ~seen[1];
    }
};

class UnitFlow {
    const Network& graph;
    std::vector<unsigned char> cap;
    std::vector<int> level,cursor,queue;
    bool levels() {
        std::fill(level.begin(),level.end(),-1);
        level[0]=0;queue[0]=0;int tail=1;
        for (int head=0;head<tail;++head) {
            int v=queue[head];
            for (int j=graph.start[v];j<graph.start[v+1];++j) {
                auto a=graph.arcs[j];
                if (cap[a.residual] && level[a.to]<0) {
                    level[a.to]=level[v]+1;queue[tail++]=a.to;
                }
            }
        }
        return level[1]>=0;
    }
    bool augment(int v) {
        if (v==1) return true;
        for (int& j=cursor[v];j<graph.start[v+1];++j) {
            auto a=graph.arcs[j];
            if (cap[a.residual] && level[a.to]==level[v]+1 && augment(a.to)) {
                --cap[a.residual];++cap[a.residual^1];return true;
            }
        }
        return false;
    }
public:
    UnitFlow(const Network& g,const std::vector<U64>& mask)
        :graph(g),cap(g.arcs.size()),level(g.n),cursor(g.n),queue(g.n) {
        for (int i=0;i<int(g.edges.size());++i) cap[2*i]=cap[2*i+1]=mask[g.edges[i].gate]&1;
    }
    int value() {
        int flow=0;
        while (levels()) {
            std::copy_n(graph.start.begin(),graph.n,cursor.begin());
            while (augment(0)) ++flow;
        }
        return flow;
    }
};

std::vector<int> radii(int r) {
    std::vector<int> result;int h=3*r;
    for (int z=-h;z<=h;++z) for (int y=-h;y<=h;++y) for (int x=-h;x<=h;++x) {
        int d=std::max({std::abs(x),std::abs(y),std::abs(z)});
        if (d>=r) result.push_back(d);
    }
    return result;
}

std::vector<Edge> eligible(const Graph& g,const Spins& plus,const Spins& minus) {
    std::vector<Edge> result;result.reserve(g.edges.size()/3);
    for (auto [u,v]:g.edges) {
        if (g.wall[u] && g.wall[u]==g.wall[v]) continue;
        if (plus[u]>minus[u] && plus[v]>minus[v]) result.push_back({u,v});
    }
    return result;
}

Network band(const std::vector<int>& dist,const std::vector<Edge>& e,int lo,int hi) {
    std::vector<int> id(dist.size(),-1);int count=2;
    auto index=[&](int u) {
        if (dist[u]==lo) return 0;
        if (dist[u]==hi) return 1;
        if (id[u]<0) id[u]=count++;
        return id[u];
    };
    std::vector<TaggedEdge> result;result.reserve(e.size());
    for (int j=0;j<int(e.size());++j) {
        auto [u,v]=e[j];
        if (dist[u]<lo || dist[u]>hi || dist[v]<lo || dist[v]>hi) continue;
        int a=index(u),b=index(v);
        if (a!=b) result.push_back({a,b,j});
    }
    return Network(count,std::move(result));
}

// Edge blocks of the undirected candidate graph, including singleton bridge
// blocks. A physical edge lies on a simple source-to-sink path precisely when
// its block lies on the unique path in the block/vertex incidence tree.
std::vector<U64> backbone(const Network& g,const std::vector<U64>& candidate) {
    std::vector<int> time(g.n,-1),low(g.n),stack,component(g.edges.size(),-1);
    int clock=0,nb=0;
    std::function<void(int,int)> dfs=[&](int u,int parent_edge) {
        time[u]=low[u]=clock++;
        for (int j=g.start[u];j<g.start[u+1];++j) {
            auto a=g.arcs[j];int id=a.residual/2;
            if (!(candidate[a.gate]&1) || id==parent_edge) continue;
            if (time[a.to]<0) {
                stack.push_back(id);dfs(a.to,id);low[u]=std::min(low[u],low[a.to]);
                if (low[a.to]>=time[u]) {
                    while (true) {
                        int f=stack.back();stack.pop_back();component[f]=nb;
                        if (id==f) break;
                    }
                    ++nb;
                }
            } else if (time[a.to]<time[u]) {
                stack.push_back(id);low[u]=std::min(low[u],time[a.to]);
            }
        }
    };
    dfs(0,-1);
    std::vector<U64> retained(candidate.size());
    if (time[1]<0) return retained;
    std::vector<std::vector<int>> tree(g.n+nb);
    for (int u=0;u<g.n;++u) {
        std::vector<int> blocks;
        for (int j=g.start[u];j<g.start[u+1];++j) {
            int b=component[g.arcs[j].residual/2];
            if (b>=0) blocks.push_back(b);
        }
        std::sort(blocks.begin(),blocks.end());
        blocks.erase(std::unique(blocks.begin(),blocks.end()),blocks.end());
        for (int b:blocks) {tree[u].push_back(g.n+b);tree[g.n+b].push_back(u);}
    }
    std::vector<int> prior(tree.size(),-1),q{0};prior[0]=0;
    for (std::size_t it=0;it<q.size() && prior[1]<0;++it)
        for (int v:tree[q[it]]) if (prior[v]<0) {prior[v]=q[it];q.push_back(v);}
    if (prior[1]<0) throw std::runtime_error("block tree disconnected");
    std::vector<char> used(nb);
    for (int v=1;v!=0;v=prior[v]) if (v>=g.n) used[v-g.n]=1;
    for (int j=0;j<int(g.edges.size());++j) if (component[j]>=0 && used[component[j]])
        retained[g.edges[j].gate]=1;
    return retained;
}

// Slow reference: union of every simple path, used on tiny test networks only.
std::vector<U64> brute_backbone(const Network& g,const std::vector<U64>& mask) {
    std::vector<U64> result(mask.size());std::vector<char> seen(g.n);std::vector<int> path;
    std::function<void(int)> visit=[&](int u) {
        if (u==1) {for (int e:path) result[e]=1;return;}
        seen[u]=1;
        for (int j=g.start[u];j<g.start[u+1];++j) {
            auto a=g.arcs[j];
            if (!seen[a.to] && (mask[a.gate]&1)) {
                path.push_back(a.gate);visit(a.to);path.pop_back();
            }
        }
        seen[u]=0;
    };
    visit(0);return result;
}

// Exhaustive independent vertex-subset min-cut reference for tiny graphs.
int brute_cut(const Network& g,const std::vector<U64>& mask) {
    int best=g.edges.size();
    for (unsigned bits=0;bits<(1U<<g.n);++bits) if ((bits&3)==1) {
        int cut=0;
        for (auto e:g.edges) if ((mask[e.gate]&1) && (((bits>>e.u)^(bits>>e.v))&1)) ++cut;
        best=std::min(best,cut);
    }
    return best;
}

void check_network(const Network& g) {
    int n=g.edges.size();double retention=physical_probability/candidate_probability,worst=0;
    for (int open=0;open<(1<<n);++open) {
        std::vector<U64> masks(n);
        for (int j=0;j<n;++j) masks[j]=(open>>j)&1;
        int k=UnitFlow(g,masks).value();
        if (k!=brute_cut(g,masks)) throw std::runtime_error("min-cut mismatch");
        if (backbone(g,masks)!=brute_backbone(g,masks)) throw std::runtime_error("backbone mismatch");
        int size=__builtin_popcount(static_cast<unsigned>(open));
        double fail=0;
        for (int sub=open;;sub=(sub-1)&open) {
            for (int j=0;j<n;++j) masks[j]=(sub>>j)&1;
            int kept=__builtin_popcount(static_cast<unsigned>(sub));
            if (g.no_path(masks)&1) fail+=std::pow(retention,kept)*std::pow(1-retention,size-kept);
            if (!sub) break;
        }
        worst=std::max(worst,std::pow(1-retention,k)-fail);
    }
    if (worst>1e-13) throw std::runtime_error("conditional cut bound violated");
    Rng rng(key(7,0,0,n));std::vector<U64> masks(n),lane(n);
    for (auto& m:masks) m=rng();
    U64 lost=g.no_path(masks);
    for (int bit=0;bit<64;++bit) {
        for (int j=0;j<n;++j) lane[j]=(masks[j]>>bit)&1;
        if (bool((lost>>bit)&1)!=(brute_cut(g,lane)==0)) throw std::runtime_error("lane mismatch");
    }
    std::cout<<"checked "<<(1<<n)<<" candidates, min-cuts, conditional failures and 64 lanes\n";
}

void check_serial_bands() {
    Network first(2,{{0,1,0}}),second(2,{{0,1,1}});
    double retain=physical_probability/candidate_probability,miss=1-retain,expected=0;
    for (int h=0;h<4;++h) {
        std::vector<U64> mask{U64(h&1),U64((h>>1)&1)};
        int k1=UnitFlow(first,mask).value(),k2=UnitFlow(second,mask).value();
        double a=std::pow(miss,k1),b=std::pow(miss,k2),certificate=a+b-a*b;
        double exact=k1&&k2?1-retain*retain:1;
        if (std::abs(certificate-exact)>1e-14) throw std::runtime_error("serial cut mismatch");
        int open=k1+k2;
        expected+=std::pow(candidate_probability,open)*std::pow(1-candidate_probability,2-open)*certificate;
    }
    if (std::abs(expected-(1-physical_probability*physical_probability))>1e-14)
        throw std::runtime_error("serial candidate marginal mismatch");
    std::cout<<"two single-edge bands: exact unconditional failure "<<std::setprecision(14)<<expected<<'\n';
}

int checkpoints(const std::string& mode,const std::string& output,int n) {
    const Graph g=lattice(radius,true);const auto dist=radii(radius);
    if (g.size()!=int(dist.size())) throw std::runtime_error("coordinate mismatch");
    auto zero=thresholds(g,std::vector<double>(g.size()));
    const double sd=std::sqrt(4/susceptibility);
    BernoulliLanes physical(bond), extra(extra_probability);
    std::ofstream out(output);
    if (!out) throw std::runtime_error("unable to write data");
    out<<"R,tau,trial,T_over_R2,draw_group,site_edges,site_no,physical_no_64,candidate_no_64,"
          "old_no,cut_whole,cut_inner,cut_outer\n";
    auto start=std::chrono::steady_clock::now();
    for (int arm:{0,1}) for (int sample=0;sample<n;++sample) {
        const int id=mode=="benchmark"?5000+sample:sample;
        U64 k=key(4,radius,arm,id),fresh=key(6,radius,arm,id);
        Rng gaussian(k);Table actual;
        if (arm) actual=field_table(g,sd,gaussian);
        const auto& p=arm?actual:zero;
        Chain first(g,true,k+1),second(g,false,k+4);
        for (int time=0;time<2;++time) {
            double dt=(time?6:2)*radius*radius;
            first.advance(g,p,dt);second.advance(g,p,dt);
            auto e=eligible(g,first.spin,second.spin);
            Network whole=band(dist,e,radius,3*radius);
            std::vector<U64> gates(e.size(),UINT64_MAX),cand(e.size());
            bool site_no=whole.no_path(gates)!=0;
            Rng mp(k+10+2*time),mm(k+11+2*time);
            auto old_gate=midpoint_gate(g,mp,mm);
            bool old=no_cross(g,first.spin,second.spin,[&](int eidx){return old_gate[eidx];});
            bool measure=(sample%4)==0;
            Network left=measure?band(dist,e,radius,2*radius):Network(2,{});
            Network right=measure?band(dist,e,2*radius,3*radius):Network(2,{});
            for (int group=0;group<draw_groups;++group) {
                U64 base=fresh+32*time+4*group;
                Rng ep(base),em(base+1),augment(base+2);
                for (int j=0;j<int(e.size());++j) {
                    U64 a=physical.draw(ep),b=physical.draw(em);
                    gates[j]=a|b;cand[j]=gates[j]|extra.draw(augment);
                }
                U64 physically_closed=whole.no_path(gates),candidate_closed=whole.no_path(cand);
                if ((candidate_closed&~physically_closed) || (site_no&&candidate_closed!=UINT64_MAX))
                    throw std::runtime_error("nested connectivity violated");
                int wholecut=-1,innercut=-1,outercut=-1;
                if (measure) {
                    wholecut=UnitFlow(whole,cand).value();
                    innercut=UnitFlow(left,cand).value();outercut=UnitFlow(right,cand).value();
                    if ((wholecut==0)!=bool(candidate_closed&1) || wholecut>std::min(innercut,outercut))
                        throw std::runtime_error("candidate band cut inconsistent");
                }
                out<<radius<<','<<4*arm<<','<<id<<','<<(time?8:2)<<','<<group<<','<<e.size()<<','<<int(site_no)
                   <<','<<__builtin_popcountll(physically_closed)<<','<<__builtin_popcountll(candidate_closed)
                   <<','<<int(old)<<','<<wholecut<<','<<innercut<<','<<outercut<<'\n';
            }
        }
        if ((sample+1)%128==0 || sample+1==n) {
            out.flush();
            std::cerr<<"tau="<<4*arm<<" completed="<<sample+1<<'/'<<n<<" total_seconds="
                     <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
        }
    }
    return 0;
}

int replay_backbones(const std::string& input,const std::string& output) {
    struct Wanted {int group,whole,inner,outer;};
    std::map<std::pair<int,int>,std::array<std::vector<Wanted>,2>> wanted;
    std::ifstream src(input);std::string line;
    if (!std::getline(src,line)) throw std::runtime_error("cannot read first pass");
    while (std::getline(src,line)) {
        std::replace(line.begin(),line.end(),',',' ');std::istringstream s(line);
        int rr,tau,id,t,gr,nedges,site,phys,cand,old,k,a,b;
        if (!(s>>rr>>tau>>id>>t>>gr>>nedges>>site>>phys>>cand>>old>>k>>a>>b))
            throw std::runtime_error("invalid first pass");
        if (k>0 && k<=6) wanted[{tau/4,id}][t==8].push_back({gr,k,a,b});
    }
    std::ofstream out(output);
    if (!out) throw std::runtime_error("cannot write backbone data");
    out<<"R,tau,trial,T_over_R2,draw_group,cut_whole,cut_inner,cut_outer,"
          "backbone_inner,backbone_outer,candidate_edges,backbone_edges\n";
    Graph g=lattice(radius,true);auto dist=radii(radius);
    auto zero=thresholds(g,std::vector<double>(g.size()));
    BernoulliLanes physical(bond),extra(extra_probability);
    int written=0;
    for (const auto& [item,groups]:wanted) {
        auto [arm,id]=item;
        U64 k=key(4,radius,arm,id),fresh=key(6,radius,arm,id);
        Rng noise(k);Table actual;
        if (arm) actual=field_table(g,std::sqrt(4/susceptibility),noise);
        const auto& p=arm?actual:zero;Chain first(g,true,k+1),second(g,false,k+4);
        for (int time=0;time<2;++time) {
            if (time && groups[time].empty()) break;
            int dt=(time?6:2)*radius*radius;
            first.advance(g,p,dt);second.advance(g,p,dt);
            if (groups[time].empty()) continue;
            auto e=eligible(g,first.spin,second.spin);
            auto full=band(dist,e,radius,3*radius);
            auto left=band(dist,e,radius,2*radius),right=band(dist,e,2*radius,3*radius);
            for (auto w:groups[time]) {
                U64 seed=fresh+32*time+4*w.group;
                Rng ep(seed),em(seed+1),aug(seed+2);
                std::vector<U64> masks(e.size());int open=0;
                for (auto& m:masks) {
                    U64 plus=physical.draw(ep),minus=physical.draw(em),add=extra.draw(aug);
                    m=(plus|minus|add)&1;open+=int(m);
                }
                if (UnitFlow(full,masks).value()!=w.whole || UnitFlow(left,masks).value()!=w.inner ||
                    UnitFlow(right,masks).value()!=w.outer) throw std::runtime_error("first-pass cut mismatch");
                auto on_path=backbone(full,masks);
                int a=UnitFlow(left,on_path).value(),b=UnitFlow(right,on_path).value();
                if (a>w.inner || b>w.outer || std::min(a,b)<w.whole || UnitFlow(full,on_path).value()!=w.whole)
                    throw std::runtime_error("backbone flow inconsistency");
                out<<radius<<','<<arm*4<<','<<id<<','<<(time?8:2)<<','<<w.group<<','<<w.whole<<','
                   <<w.inner<<','<<w.outer<<','<<a<<','<<b<<','<<open<<','
                   <<std::count(on_path.begin(),on_path.end(),U64(1))<<'\n';++written;
            }
        }
    }
    std::cerr<<"replayed "<<written<<" small-cut candidates from "<<wanted.size()<<" histories\n";
    return 0;
}
}

int main(int argc,char** argv) {
    using namespace cut_probe;
    try {
        if (argc==2 && std::string(argv[1])=="check") {
            check_network(Network(3,{{0,2,0},{2,1,1}}));
            check_network(Network(4,{{0,2,0},{2,1,1},{0,3,2},{3,1,3},{2,3,4}}));
            check_network(Network(5,{{0,2,0},{2,1,1},{2,3,2},{3,4,3},{4,2,4},{0,2,5}}));
            check_serial_bands();return 0;
        }
        if (argc==3 && std::string(argv[1])=="run") return checkpoints("run",argv[2],4096);
        if (argc==3 && std::string(argv[1])=="benchmark") return checkpoints("benchmark",argv[2],8);
        if (argc==4 && std::string(argv[1])=="backbone") return replay_backbones(argv[2],argv[3]);
        std::cerr<<"usage: annular-cut-probe check | benchmark OUTPUT_CSV | run OUTPUT_CSV | backbone RAW_CSV OUTPUT_CSV\n";return 2;
    } catch (const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
