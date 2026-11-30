// Free-core, hard-outer-wall, independent rate-one heat baths. The shared source
// supplies the already tested RNG and unbiased uniform site selection.
#define main annular_probe_older_main
#include "annular-probe.cpp"
#undef main
#include <ctime>
#include <functional>

namespace core {
constexpr double beta_lo=.2164, beta_hi=.2294;
constexpr int random_weight=3;
enum Class { no_contact, one_only, two_arms };

struct Grid {
    int inner,outer,side,n;
    std::vector<int> mobile;
    std::vector<unsigned char> wall,core;
    std::vector<Edge> edges;
    Grid(int radius,int outside):inner(radius),outer(outside),side(2*outer+1),
        n(side*side*side),wall(n),core(n) {
        for(int z=0;z<side;++z) for(int y=0;y<side;++y) for(int x=0;x<side;++x) {
            int i=(z*side+y)*side+x;
            int norm=std::max({std::abs(x-outer),std::abs(y-outer),std::abs(z-outer)});
            wall[i]=norm==outer; core[i]=norm<=inner;
            if(!wall[i]) mobile.push_back(i);
            auto add=[&](int j){if(!wall[i] || !wall[j]) edges.push_back({j,i});};
            if(x) add(i-1);
            if(y) add(i-side);
            if(z) add(i-side*side);
        }
        int free_side=side-2,core_side=2*inner+1;
        if(int(mobile.size())!=free_side*free_side*free_side ||
           std::count(core.begin(),core.end(),1)!=core_side*core_side*core_side ||
           std::count(wall.begin(),wall.end(),1)!=n-int(mobile.size()))
            throw std::runtime_error("cube geometry");
    }
};

class Detector {
    struct Arc {int to,next;};
    std::vector<int> head,discovery,low,parent,parent_arc,cursor,stack,order;
    std::vector<unsigned char> good;
    std::vector<Arc> arcs;
    const std::vector<unsigned char>& core;
    const int root;
public:
    Detector(const std::vector<unsigned char>& inn,int reserve_edges)
        : head(inn.size()+1,-1),discovery(head.size()),low(head.size()),
          parent(head.size()),parent_arc(head.size()),cursor(head.size()),good(head.size()),
          core(inn),root(int(inn.size())) {arcs.reserve(2*reserve_edges);}
    void clear(){std::fill(head.begin(),head.end(),-1);arcs.clear();}
    void edge(int a,int b) {
        arcs.push_back({b,head[a]});head[a]=int(arcs.size())-1;
        arcs.push_back({a,head[b]});head[b]=int(arcs.size())-1;
    }
    int classify(const std::vector<unsigned char>& wall) {
        // The extra vertex is linked to distinct physical wall vertices. Original
        // wall-to-wall bonds can be discarded by stopping both arms at their first wall.
        for(int i=0;i<root;++i) if(wall[i] && head[i]>=0) edge(root,i);
        std::fill(discovery.begin(),discovery.end(),0);stack.clear();order.clear();
        cursor[root]=head[root];parent_arc[root]=-1;parent[root]=-1;
        discovery[root]=low[root]=1;int timer=1;stack.push_back(root);
        while(!stack.empty()) {
            int i=stack.back(),a=cursor[i];
            if(a<0) {
                if(i!=root) low[parent[i]]=std::min(low[parent[i]],low[i]);
                stack.pop_back();continue;
            }
            cursor[i]=arcs[a].next;
            if(a==parent_arc[i]) continue;
            int j=arcs[a].to;
            if(discovery[j]) {low[i]=std::min(low[i],discovery[j]);continue;}
            parent[j]=i;parent_arc[j]=a^1;cursor[j]=head[j];
            discovery[j]=low[j]=++timer;order.push_back(j);stack.push_back(j);
        }
        bool hit=false;
        for(int v:order) {
            int u=parent[v];
            good[v]=u==root || (good[u] && low[v]<discovery[u]);
            if(core[v]) {hit=true;if(good[v]) return two_arms;}
        }
        return hit?one_only:no_contact;
    }
};

double heat(double x) {return 1/(1+std::exp(-2*x));}
struct Thresholds {std::array<double,7> ordinary,upper,lower;};
using Rates=std::vector<Thresholds>;
void prepare(const Grid& g,Rates& rates,double sd,Rng& source) {
    std::normal_distribution<double> normal(0,1);
    for(int i:g.mobile) {
        double h=sd?sd*normal(source):0;
        for(int k=0;k<7;++k){int s=2*k-6;
            rates[i].ordinary[k]=heat(h+beta*s);
            rates[i].upper[k]=heat(h+(s<0?beta_lo:beta_hi)*s);
            rates[i].lower[k]=heat(h+(s<0?beta_hi:beta_lo)*s);
        }
    }
}

struct PairState {
    Spins ordinary,envelope;
    PairState(int n,bool plus):ordinary(n,plus),envelope(n,plus){}
};

int neighbours(const Spins& s,int i,int d,int d2) {
    return s[i-1]+s[i+1]+s[i-d]+s[i+d]+s[i-d2]+s[i+d2];
}
template<bool plus> int evolve(const Grid& g,const Rates& p,double age,PairState& spin,U64 k) {
    Rng clock(k),sites(k+1),choice(k+2);
    int n=std::poisson_distribution<int>(age*g.mobile.size())(clock);
    const int side=g.side,plane=side*side;
    for(int k=0;k<n;++k) {
        int i=g.mobile[sites.site(unsigned(g.mobile.size()))];
        double u=choice.unit();int a=neighbours(spin.ordinary,i,side,plane);
        int b=neighbours(spin.envelope,i,side,plane);
        spin.ordinary[i]=u<p[i].ordinary[a];
        spin.envelope[i]=u<(plus?p[i].upper[b]:p[i].lower[b]);
    }
    return n;
}

struct Trial {int reference,envelope,first_events,second_events;};
Trial sample(const Grid& g,Rates& rates,int arm,int index,int phase,Detector& first_graph,
             Detector& bound_graph,double sd,double age) {
    U64 k=key(phase,g.inner,arm,index);
    Rng field(k);if(arm) prepare(g,rates,sd,field);
    PairState first(g.n,true),second(g.n,false);
    int n1=evolve<true>(g,rates,age,first,k+1);
    int n2=evolve<false>(g,rates,age,second,k+4);
    Rng mid1(k+7),mid2(k+8);
    const double mid_hi=-std::expm1(-2*beta_hi);
    first_graph.clear();bound_graph.clear();
    for(auto [i,j]:g.edges) {
        // The wider field envelopes use the same componentwise uniforms.
        if(!first.envelope[i] || second.envelope[i] ||
           !first.envelope[j] || second.envelope[j]) continue;
        double a=mid1.unit(),b=mid2.unit();
        if(a>=mid_hi && b>=mid_hi) continue;
        bound_graph.edge(i,j);
        if((a<bond || b<bond) && first.ordinary[i] && !second.ordinary[i] &&
           first.ordinary[j] && !second.ordinary[j]) first_graph.edge(i,j);
    }
    int ref=first_graph.classify(g.wall),env=bound_graph.classify(g.wall);
    if(env<ref) throw std::runtime_error("temperature envelope inclusion");
    return {ref,env,n1,n2};
}

// Independent exhaustive definition, only used on small graphs.
int brute(const std::vector<Edge>& graph,const std::vector<unsigned char>& walls,
          const std::vector<unsigned char>& center) {
    int n=int(walls.size()),best=0;
    std::vector<std::vector<int>> adj(n);
    for(auto [a,b]:graph) if(!walls[a] || !walls[b]) {
        adj[a].push_back(b);adj[b].push_back(a);
    }
    for(int w=0;w<n;++w) if(walls[w]) {
        std::function<void(int,unsigned,bool)> walk=[&](int v,unsigned used,bool hit) {
            if(best==two_arms) return;
            hit=hit||center[v];if(hit) best=std::max(best,int(one_only));
            if(v!=w && walls[v]) {if(hit) best=two_arms;return;}
            for(int j:adj[v]) if(!(used&(1u<<j))) walk(j,used|(1u<<j),hit);
        };
        walk(w,1u<<w,false);
    }
    return best;
}

void check() {
    const int n=5;
    std::vector<Edge> all;for(int i=0;i<n;++i)for(int j=0;j<i;++j)all.push_back({i,j});
    std::array<long,3> counts{};
    for(int roles=0;roles<243;++roles) {
        int x=roles;std::vector<unsigned char> w(n),c(n);
        for(int i=0;i<n;++i){w[i]=x%3==1;c[i]=x%3==2;x/=3;}
        if(!std::count(w.begin(),w.end(),1) || !std::count(c.begin(),c.end(),1)) continue;
        Detector detector(c,20);
        for(int mask=0;mask<(1<<all.size());++mask) {
            std::vector<Edge> edges;detector.clear();
            for(int j=0;j<int(all.size());++j) if(mask&(1<<j)) {
                auto [a,b]=all[j];edges.push_back({a,b});if(!w[a]||!w[b])detector.edge(a,b);
            }
            int a=detector.classify(w),b=brute(edges,w,c);
            if(a!=b) throw std::runtime_error("exhaustive simple path mismatch");
            ++counts[a];
        }
    }
    Grid cube(0,1);
    std::array<double,3> enumerated{};const double h=.37,age=.8;
    double pplus=heat(h+6*beta),pminus=1-heat(h-6*beta);
    double active=(pplus+(1-pplus)*std::exp(-age))*(pminus+(1-pminus)*std::exp(-age));
    double p=-std::expm1(-4*beta);
    Detector det(cube.core,100);
    for(int spin=0;spin<2;++spin)for(int mask=0;mask<64;++mask) {
        det.clear();int k=0;
        for(int j=0;j<6;++j) if(mask&(1<<j)){
            ++k;if(spin)det.edge(cube.edges[j][0],cube.edges[j][1]);
        }
        int cl=det.classify(cube.wall);
        enumerated[cl]+=(spin?active:1-active)*std::pow(p,k)*std::pow(1-p,6-k);
    }
    std::array<double,3> exact{1-active*(1-std::pow(1-p,6)),active*6*p*std::pow(1-p,5),0};
    exact[2]=1-exact[0]-exact[1];
    for(int j=0;j<3;++j)if(std::abs(exact[j]-enumerated[j])>1e-13)
        throw std::runtime_error("one-free-site exact law");
    std::cout<<"K5_exhaustive_no_single_double="<<counts[0]<<','<<counts[1]<<','<<counts[2]<<'\n';
    std::cout<<std::setprecision(15)<<"one_free_site_exact="<<exact[0]<<','<<exact[1]<<','<<exact[2]<<'\n';
    // The actual production CTMC on this tiny cube has closed-form finite-age
    // probabilities since the six fixed neighbours never change.
    Rates tiny_rates(cube.n);
    for(int j=0;j<7;++j) {
        int s=2*j-6;
        auto& row=tiny_rates[cube.mobile.front()];
        row.ordinary[j]=heat(h+beta*s);
        row.upper[j]=heat(h+(s<0?beta_lo:beta_hi)*s);
        row.lower[j]=heat(h+(s<0?beta_hi:beta_lo)*s);
    }
    std::array<int,3> measured{},measured_envelope{};
    Detector wide(cube.core,100);
    constexpr int tiny_trials=100000;
    for(int j=0;j<tiny_trials;++j) {
        auto trial=sample(cube,tiny_rates,0,j,14,det,wide,0,age);
        ++measured[trial.reference];++measured_envelope[trial.envelope];
    }
    double xp=heat(h+6*beta_hi),xm=1-heat(h-6*beta_hi);
    double xactive=(xp+(1-xp)*std::exp(-age))*(xm+(1-xm)*std::exp(-age));
    double xbond=-std::expm1(-4*beta_hi);
    std::array<double,3> xexact{1-xactive*(1-std::pow(1-xbond,6)),
                                xactive*6*xbond*std::pow(1-xbond,5),0};
    xexact[2]=1-xexact[0]-xexact[1];
    for(int j=0;j<3;++j) {
        for(auto item:{std::pair<int,double>{measured[j],exact[j]},
                       std::pair<int,double>{measured_envelope[j],xexact[j]}}) {
            double expected=tiny_trials*item.second;
            if(std::abs(item.first-expected)>8*std::sqrt(expected*(1-item.second)))
                throw std::runtime_error("one-free-site production CTMC check");
        }
    }
    std::cout<<"one_free_site_mc="<<measured[0]<<','<<measured[1]<<','<<measured[2]<<'\n';
    std::cout<<"one_free_site_envelope_exact="<<xexact[0]<<','<<xexact[1]<<','<<xexact[2]<<'\n';
    std::cout<<"one_free_site_envelope_mc="<<measured_envelope[0]<<','<<measured_envelope[1]<<','<<measured_envelope[2]<<'\n';
    // Count allowed two-step block skeletons with one normal coordinate ±3.
    std::vector<std::array<int,3>> steps;
    for(int x=-3;x<=3;++x)for(int y=-3;y<=3;++y)for(int z=-3;z<=3;++z){
        if((std::abs(x)==3)+(std::abs(y)==3)+(std::abs(z)==3)==1)steps.push_back({x,y,z});
    }
    if(steps.size()!=150)throw std::runtime_error("first block step count");
    std::vector<int> rows;
    for(int a=0;a<=2;++a)for(int b=a;b<=2;++b){
        int allowed=0;
        for(auto d:steps)if(std::max({std::abs(3+d[0]),std::abs(a+d[1]),std::abs(b+d[2])})>=3)++allowed;
        rows.push_back(allowed);
    }
    if(rows!=std::vector<int>{125,120,125,118,124,129})throw std::runtime_error("block transition count");
    std::cout<<"block_skeleton_first="<<steps.size()<<" subsequent_rows=";
    for(int j=0;j<int(rows.size());++j)std::cout<<(j?",":"")<<rows[j];
    std::cout<<'\n';
    for(int L:{4,6}) {Grid g(L,3*L);std::cout<<"geometry="<<L<<','<<g.n<<','<<g.mobile.size()
        <<','<<std::count(g.core.begin(),g.core.end(),1)<<','<<g.edges.size()<<'\n';}
}

void run_cell(int L,int arm,int count,bool timing,std::ostream& file) {
    Grid g(L,3*L);Rates rates(g.n);Rng zero(key(12,L,arm,0));prepare(g,rates,0,zero);
    double sd=arm?std::sqrt(8.)/L:0,age=8.*L*L;
    Detector det(g.core,int(g.edges.size())+g.n),upper(g.core,int(g.edges.size())+g.n);
    double begin=double(std::clock())/CLOCKS_PER_SEC;
    for(int i=0;i<count;++i) {
        Trial z=sample(g,rates,arm,i,timing?12:13,det,upper,sd,age);
        if(!timing) {
            file<<L<<','<<arm<<','<<i<<','<<z.reference<<','<<z.envelope<<','
                <<z.first_events<<','<<z.second_events<<'\n';
            if((i+1)%32==0) file.flush();
        }
    }
    double seconds=double(std::clock())/CLOCKS_PER_SEC-begin;
    std::cerr<<(timing?"blind":"completed")<<" L="<<L<<" field="<<arm<<" n="<<count
             <<" cpu="<<std::fixed<<std::setprecision(4)<<seconds<<'\n';
}

int main_core(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="check"){check();return 0;}
    if(argc==2 && std::string(argv[1])=="time"){
        for(int L:{4,6})for(int a:{1,0})run_cell(L,a,L==4?16:6,true,std::cout);
        return 0;
    }
    if(argc==5 && std::string(argv[1])=="run"){
        int n4=std::stoi(argv[2]),n6=std::stoi(argv[3]);
        if(n4<=0 || n6<=0)throw std::runtime_error("positive cell sizes required");
        std::ofstream file(argv[4]);if(!file)throw std::runtime_error("cannot open result file");
        file<<"L,field,sample,class_numeric,class_envelope,attempts_first,attempts_second\n";
        for(int L:{4,6})for(int a:{1,0})run_cell(L,a,(L==4?n4:n6)*(a?random_weight:1),false,file);
        return 0;
    }
    throw std::runtime_error("core-arm-probe check | time | run zero_n4 zero_n6 csv");
}
}
int main(int argc,char** argv){try{return core::main_core(argc,argv);}
    catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
