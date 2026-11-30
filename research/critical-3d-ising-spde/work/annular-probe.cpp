// One-thread, finite-time hard-wall disagreement experiment. See output/annular-probe.md.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using U64 = std::uint64_t;
using Spins = std::vector<unsigned char>;
using Edge = std::array<int,2>;
constexpr double beta = 0.221654626;
const double bond = -std::expm1(-2*beta);
constexpr U64 master = 0x4c41434941331129ULL;

U64 mix(U64 x) {
    x = (x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x = (x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}

// xoshiro256**, SplitMix64 seeding. Phase/radius/arm/sample/lane use distinct keys.
class Rng {
    std::array<U64,4> s{};
    static U64 rotl(U64 x,int k) { return (x<<k)|(x>>(64-k)); }
public:
    using result_type=U64;
    static constexpr U64 min() { return 0; }
    static constexpr U64 max() { return UINT64_MAX; }
    explicit Rng(U64 key) {
        U64 seed=mix(key^master);
        for (auto& x:s) { seed+=0x9e3779b97f4a7c15ULL; x=mix(seed); }
    }
    U64 operator()() {
        U64 r=rotl(s[1]*5,7)*9, t=s[1]<<17;
        s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3];
        s[2]^=t; s[3]=rotl(s[3],45);
        return r;
    }
    double unit() { return double((*this)()>>11)*0x1p-53; }
    int site(unsigned n) {
        U64 x=(*this)();
        auto product=static_cast<__uint128_t>(x)*n;
        if (U64(product)<n) {
            const U64 limit=(U64(0)-n)%n;
            while (U64(product)<limit) product=static_cast<__uint128_t>((*this)())*n;
        }
        return static_cast<int>(product>>64);
    }
};

U64 key(int phase,int radius,int arm,int sample) {
    return (U64(phase)<<56)|(U64(radius)<<48)|(U64(arm)<<40)|(U64(sample)<<8);
}

struct Graph {
    // wall types: 0 mobile, 1 inner, 2 outer.
    std::vector<int> wall,degree,mobile,inside;
    std::vector<Edge> edges;
    std::vector<std::array<int,6>> near;
    int origin=-1;
    Graph(std::vector<int> labels,std::vector<Edge> bonds,int center=-1)
        : wall(std::move(labels)),degree(wall.size()),edges(std::move(bonds)),
          near(wall.size()),origin(center) {
        for (int i=0;i<size();++i) {
            near[i].fill(size()); // zero-spin sentinel, omitted in the degree.
            if (wall[i]==0) mobile.push_back(i);
            if (wall[i]==1) inside.push_back(i);
        }
        for (auto [i,j]:edges) {
            near.at(i).at(degree[i]++)=j;
            near.at(j).at(degree[j]++)=i;
        }
    }
    int size() const { return static_cast<int>(wall.size()); }
};

Graph lattice(int radius,bool shell) {
    const int outer=shell?3*radius:radius, side=2*outer+1;
    std::vector<int> id(side*side*side,-1),wall;
    std::vector<Edge> edges;
    auto address=[&](int x,int y,int z){return ((z+outer)*side+y+outer)*side+x+outer;};
    for (int z=-outer;z<=outer;++z) for (int y=-outer;y<=outer;++y)
        for (int x=-outer;x<=outer;++x) {
            int norm=std::max({std::abs(x),std::abs(y),std::abs(z)});
            if (shell && norm<radius) continue;
            int loc=address(x,y,z), i=static_cast<int>(wall.size());
            id[loc]=i;
            wall.push_back(!shell?0:(norm==radius?1:(norm==outer?2:0)));
            if (x> -outer && id[loc-1]>=0) edges.push_back({id[loc-1],i});
            if (y> -outer && id[loc-side]>=0) edges.push_back({id[loc-side],i});
            if (z> -outer && id[loc-side*side]>=0) edges.push_back({id[loc-side*side],i});
        }
    return Graph(std::move(wall),std::move(edges),id[address(0,0,0)]);
}

using Table = std::vector<std::array<double,7>>;
Table thresholds(const Graph& g,const std::vector<double>& h) {
    Table p(g.size());
    for (int i:g.mobile) for (int k=0;k<=g.degree[i];++k)
        p[i][k]=1/(1+std::exp(-2*(h[i]+beta*(2*k-g.degree[i]))));
    return p;
}

void update(const Graph& g,const Table& p,Spins& spin,int i,double u) {
    const auto& n=g.near[i];
    int k=spin[n[0]]+spin[n[1]]+spin[n[2]]+spin[n[3]]+spin[n[4]]+spin[n[5]];
    spin[i]=u<p[i][k];
}

struct Chain {
    Rng count,sites,choices;
    Spins spin;
    Chain(const Graph& g,bool plus,U64 k)
        :count(k),sites(k+1),choices(k+2),spin(g.size()+1,plus) { spin.back()=0; }
    void advance(const Graph& g,const Table& p,double dt) {
        // Independent unit Poisson clocks: total Poisson count with independent uniform marks.
        int events=std::poisson_distribution<int>(dt*g.mobile.size())(count);
        for (int j=0;j<events;++j) {
            int i=g.mobile[sites.site(static_cast<unsigned>(g.mobile.size()))];
            update(g,p,spin,i,choices.unit());
        }
    }
};

class Components {
    std::vector<int> parent;
public:
    explicit Components(int n):parent(n,-1) {}
    int root(int i) {
        int j=i;
        while (parent[j]>=0) j=parent[j];
        while (i!=j) { int next=parent[i]; parent[i]=j; i=next; }
        return j;
    }
    void join(int i,int j) {
        i=root(i);j=root(j);
        if (i==j) return;
        if (parent[i]>parent[j]) std::swap(i,j);
        parent[i]+=parent[j];parent[j]=i;
    }
};

template <class Open>
bool no_cross(const Graph& g,const Spins& plus,const Spins& minus,Open&& open) {
    int inner=g.size(),outer=inner+1;
    Components blocks(outer+1);
    for (int i=0;i<g.size();++i) if (g.wall[i]) blocks.join(i,g.wall[i]==1?inner:outer);
    for (int e=0;e<static_cast<int>(g.edges.size());++e) {
        auto [i,j]=g.edges[e];
        if (!plus[i] || minus[i] || !plus[j] || minus[j]) continue;
        if (g.wall[i] && g.wall[i]==g.wall[j]) continue;
        if (open(e)) blocks.join(i,j);
    }
    return blocks.root(inner)!=blocks.root(outer);
}

bool draw_no_cross(const Graph& g,const Spins& plus,const Spins& minus,Rng& midp,Rng& midm) {
    return no_cross(g,plus,minus,[&](int){
        const bool open_plus=midp.unit()<bond,open_minus=midm.unit()<bond;
        return open_plus || open_minus;
    });
}

struct SpinBounds {
    Spins low,high;
    int unequal;
    SpinBounds(const Graph& g,bool fixed):low(g.size()+1),high(g.size()+1,1),
                                           unequal(static_cast<int>(g.mobile.size())) {
        high.back()=0;
        for (int i=0;i<g.size();++i) if (g.wall[i]) low[i]=high[i]=fixed;
    }
    void apply(const Graph& g,const Table& p,int i,double u) {
        if (unequal) {
            int previous=high[i]-low[i];
            update(g,p,low,i,u);update(g,p,high,i,u);
            unequal+=int(high[i])-int(low[i])-previous;
        } else update(g,p,high,i,u);
    }
    const Spins& lower() const { return unequal?low:high; }
};

struct BoundedChain {
    SpinBounds states;
    Rng count,sites,choices;
    BoundedChain(const Graph& g,bool fixed,U64 k):states(g,fixed),count(k),sites(k+1),choices(k+2){}
    void advance(const Graph& g,const Table& p,double dt) {
        int n=std::poisson_distribution<int>(dt*g.mobile.size())(count);
        for (int j=0;j<n;++j) {
            int i=g.mobile[sites.site(static_cast<unsigned>(g.mobile.size()))];
            states.apply(g,p,i,choices.unit());
        }
    }
};

std::vector<char> midpoint_gate(const Graph& g,Rng& first,Rng& second) {
    // When both endpoints have positive disagreement, at least one of these two
    // independent satisfied-edge midpoint choices must open. Reuse the same
    // uniforms across bounding states within each boundary condition.
    std::vector<char> gate(g.edges.size());
    for (auto& x:gate) {
        bool a=first.unit()<bond,b=second.unit()<bond;x=a||b;
    }
    return gate;
}

std::array<bool,2> bound_event(const Graph& g,const SpinBounds& first,
                              const SpinBounds& second,const std::vector<char>& gate) {
    auto open=[&](int e){return gate[e];};
    bool low=no_cross(g,first.high,second.lower(),open);
    if (low || (!first.unequal && !second.unequal)) return {low,low};
    bool high=no_cross(g,first.lower(),second.high,open);
    return {low,high};
}

Table field_table(const Graph& g,double sd,Rng& source) {
    std::vector<double> h(g.size());
    if (sd>0) {
        std::normal_distribution<double> norm(0,sd);
        for (int i:g.mobile) h[i]=norm(source);
    }
    return thresholds(g,h);
}

void bracket_production(int r,int arm,int n,double chi,std::ostream& file) {
    const auto g=lattice(r,true);
    const double sd=arm?std::sqrt(4/chi):0;
    const auto zero=thresholds(g,std::vector<double>(g.size()));
    const auto start=std::chrono::steady_clock::now();
    constexpr int batch=128;
    for (int begin=0;begin<n;begin+=batch) {
        std::array<int,2> lo{},hi{},full{};int joint=0;
        for (int sample=begin;sample<std::min(n,begin+batch);++sample) {
            U64 k=key(4,r,arm,sample);
            Rng gaussian(k);Table actual;
            if (arm) actual=field_table(g,sd,gaussian);
            const auto& p=arm?actual:zero;
            BoundedChain first(g,true,k+1),second(g,false,k+4);
            bool early=false;
            for (int j=0;j<2;++j) {
                double dt=(j?6:2)*r*r;
                first.advance(g,p,dt);second.advance(g,p,dt);
                Rng mp(k+10+2*j),mm(k+11+2*j);
                auto z=bound_event(g,first.states,second.states,midpoint_gate(g,mp,mm));
                lo[j]+=z[0];hi[j]+=z[1];
                full[j]+=!first.states.unequal&&!second.states.unequal;
                if (!j) early=z[0]; else joint+=early&&z[0];
            }
        }
        file<<r<<','<<arm*4<<','<<std::setprecision(12)<<chi<<','<<sd<<','<<begin<<','
            <<std::min(n-begin,batch)<<','<<lo[0]<<','<<lo[1]<<','<<joint<<','
            <<hi[0]<<','<<hi[1]<<','<<full[0]<<','<<full[1]<<'\n';file.flush();
        if ((begin/batch+1)%4==0 || begin+batch>=n)
            std::cerr<<"bracket R="<<r<<" tau="<<arm*4<<" trials="<<std::min(n,begin+batch)
                <<'/'<<n<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
    }
}

void event_cftp(int arm,int n,double chi,std::ostream& file) {
    constexpr int r=1;
    const auto g=lattice(r,true);
    const double sd=arm?std::sqrt(4/chi):0;
    const auto zero=thresholds(g,std::vector<double>(g.size()));
    struct Event { int site;double u; };
    constexpr int batch=256;
    for (int begin=0;begin<n;begin+=batch) {
        int success=0,before_full=0;std::size_t total=0,longest=0;
        for (int sample=begin;sample<std::min(n,begin+batch);++sample) {
            auto k=key(5,r,arm,sample);
            Rng gaussian(k),ps(k+1),pu(k+2),ms(k+3),mu(k+4),mp(k+5),mm(k+6);
            Table actual;if (arm) actual=field_table(g,sd,gaussian);
            const auto& p=arm?actual:zero;
            auto gate=midpoint_gate(g,mp,mm);
            std::vector<Event> pos,neg;
            for (std::size_t horizon=g.mobile.size();;horizon*=2) {
                while (pos.size()<horizon) {
                    auto nf=static_cast<unsigned>(g.mobile.size());
                    pos.push_back({g.mobile[ps.site(nf)],pu.unit()});
                    neg.push_back({g.mobile[ms.site(nf)],mu.unit()});
                }
                SpinBounds first(g,true),second(g,false);
                for (std::size_t j=horizon;j>0;--j) {
                    first.apply(g,p,pos[j-1].site,pos[j-1].u);
                    second.apply(g,p,neg[j-1].site,neg[j-1].u);
                }
                auto z=bound_event(g,first,second,gate);
                if (z[0]!=z[1]) continue;
                success+=z[0];before_full+=first.unequal||second.unequal;
                total+=horizon;longest=std::max(longest,horizon);break;
            }
        }
        file<<r<<','<<arm*4<<','<<std::setprecision(12)<<chi<<','<<sd<<','<<begin<<','
            <<std::min(n-begin,batch)<<','<<success<<','<<before_full<<','<<total<<','<<longest<<'\n';file.flush();
    }
}

// Independent perfect zero-field Gibbs samples. Backward clock order is retained when doubling.
int calibration_sample(const Graph& g,const Table& p,U64 k) {
    Rng sites(k), choices(k+1), fk(k+2);
    struct Event { int i; double u; };
    std::vector<Event> past;
    Spins low(g.size()+1),high(g.size()+1);
    for (std::size_t horizon=g.size();;horizon*=2) {
        while (past.size()<horizon) past.push_back({sites.site(g.size()),choices.unit()});
        std::fill(low.begin(),low.end(),0);std::fill(high.begin(),high.end()-1,1);
        for (auto it=past.rbegin();it!=past.rend();++it) {
            update(g,p,low,it->i,it->u);update(g,p,high,it->i,it->u);
        }
        if (low==high) break;
    }
    std::vector<int> queue{g.origin};
    std::vector<char> seen(g.size());seen[g.origin]=1;
    for (std::size_t q=0;q<queue.size();++q) {
        int i=queue[q];
        for (int j:g.near[i]) if (j<g.size() && !seen[j] && low[i]==low[j] && fk.unit()<bond) {
            seen[j]=1;queue.push_back(j);
        }
    }
    return static_cast<int>(queue.size());
}

std::pair<double,double> calibration(int r,int n) {
    Graph g=lattice(r,false);
    Table p=thresholds(g,std::vector<double>(g.size()));
    double sum=0,squared=0;
    for (int j=0;j<n;++j) {
        double x=calibration_sample(g,p,key(1,r,0,j));
        sum+=x;squared+=x*x;
    }
    double mean=sum/n;
    return {mean,std::sqrt((squared/n-mean*mean)/(n-1))};
}

struct CheckState { Spins spin; double weight; };
std::vector<CheckState> configurations(const Graph& g,const std::vector<double>& h,
                                       bool inner,bool outer) {
    std::vector<CheckState> v;
    for (int mask=0;mask<(1<<g.mobile.size());++mask) {
        Spins s(g.size()+1);
        for (int i=0;i<g.size();++i) s[i]=g.wall[i]==1?inner:outer;
        for (unsigned j=0;j<g.mobile.size();++j) s[g.mobile[j]]=(mask>>j)&1;
        auto sign=[&](int i){return 2*int(s[i])-1;};
        double logw=0;
        for (auto [i,j]:g.edges) logw+=beta*sign(i)*sign(j);
        for (int i=0;i<g.size();++i) logw+=h[i]*sign(i);
        v.push_back({std::move(s),std::exp(logw)});
    }
    return v;
}

double total_weight(const std::vector<CheckState>& v) {
    double sum=0;for (const auto& x:v) sum+=x.weight;return sum;
}

// Independent reference BFS directly on the subdivided graph, including all midpoints.
bool explicit_no_cross(const Graph& g,const Spins& s,const Spins& t,int a,int b) {
    std::vector<std::vector<int>> adj(g.size()+g.edges.size());
    std::vector<char> allowed(adj.size()),seen(adj.size());
    for (int i=0;i<g.size();++i) allowed[i]=s[i]>t[i];
    for (int e=0;e<static_cast<int>(g.edges.size());++e) {
        auto [i,j]=g.edges[e];int mid=g.size()+e;
        int ka=(a&(1<<e))?2*int(s[i])-1:0,kb=(b&(1<<e))?2*int(t[i])-1:0;
        allowed[mid]=ka>kb;adj[i].push_back(mid);adj[j].push_back(mid);adj[mid]={i,j};
    }
    std::vector<int> q=g.inside;
    for (int i:q) seen[i]=1;
    for (std::size_t it=0;it<q.size();++it) for (int j:adj[q[it]]) {
        if (!allowed[j] || seen[j]) continue;
        if (j<g.size() && g.wall[j]==2) return false;
        seen[j]=1;q.push_back(j);
    }
    return true;
}

double midpoint_weight(const Graph& g,const Spins& s,int mask) {
    double p=1;
    for (int e=0;e<static_cast<int>(g.edges.size());++e) {
        auto [i,j]=g.edges[e];bool opened=mask&(1<<e);
        if (s[i]!=s[j]) {if (opened) return 0;}
        else p*=opened?bond:1-bond;
    }
    return p;
}

void exact_check(const Graph& g,const std::vector<double>& h,const char* label,bool separate) {
    auto plus=configurations(g,h,true,true),minus=configurations(g,h,false,false);
    double zpp=total_weight(plus),zmm=total_weight(minus);
    double ratio=total_weight(configurations(g,h,false,true))*total_weight(configurations(g,h,true,false))/(zpp*zmm);
    double no=0;
    for (const auto& a:plus) for (const auto& b:minus) {
        double prob=0;
        if (separate) {
            int end=1<<g.edges.size();
            for (int x=0;x<end;++x) for (int y=0;y<end;++y) {
                double weight=midpoint_weight(g,a.spin,x)*midpoint_weight(g,b.spin,y);
                if (!weight) continue;
                bool raw=explicit_no_cross(g,a.spin,b.spin,x,y);
                bool mapped=no_cross(g,a.spin,b.spin,[&](int e){return ((x|y)>>e)&1;});
                if (raw!=mapped) throw std::runtime_error("subdivided-graph connectivity mismatch");
                if (raw) prob+=weight;
            }
        } else {
            std::vector<int> active(g.edges.size(),-1);int n=0;
            for (int e=0;e<static_cast<int>(g.edges.size());++e) {
                auto [i,j]=g.edges[e];
                if (a.spin[i]>b.spin[i] && a.spin[j]>b.spin[j]) active[e]=n++;
            }
            const double pe=1-(1-bond)*(1-bond);
            for (int mask=0;mask<(1<<n);++mask) {
                if (!no_cross(g,a.spin,b.spin,[&](int e){return (mask>>active[e])&1;})) continue;
                int yes=__builtin_popcount(static_cast<unsigned>(mask));
                prob+=std::pow(pe,yes)*std::pow(1-pe,n-yes);
            }
        }
        no+=a.weight*b.weight*prob/(zpp*zmm);
    }
    if (std::abs(no-ratio)>2e-12) throw std::runtime_error("partition ratio mismatch");
    std::cout<<label<<",exact,"<<std::setprecision(15)<<ratio<<','<<no<<'\n';
}

void check() {
    exact_check(Graph({1,0,0,2},{{0,1},{0,2},{1,3},{2,3}}),{0,.31,-.47,0},"square",true);
    std::vector<int> wall(8);wall[0]=1;wall[7]=2;
    std::vector<Edge> edges;
    for (int i=0;i<8;++i) for (int d:{1,2,4}) if (!(i&d)) edges.push_back({i,i|d});
    exact_check(Graph(wall,edges),{0,.13,-.23,.28,-.41,.34,-.17,0},"cube",false);
    Graph g({1,0,2},{{0,1},{1,2}});
    const double h=.37,t=.8;
    auto p=thresholds(g,{0,h,0});
    double u=p[1][2]+(1-p[1][2])*std::exp(-t);
    double v=1-p[1][0]+p[1][0]*std::exp(-t);
    double expect=1-std::pow(1-(1-bond)*(1-bond),2)*u*v;
    double upper_expect=1-std::pow(1-(1-bond)*(1-bond),2)*p[1][2]*(1-p[1][0])*std::pow(-std::expm1(-t),2);
    int count=0,upper_count=0,n=100000;
    for (int i=0;i<n;++i) {
        U64 k=key(3,0,0,i);Chain first(g,true,k),second(g,false,k+3);
        first.advance(g,p,t);second.advance(g,p,t);
        Rng mp(k+6),mm(k+7);
        bool direct=draw_no_cross(g,first.spin,second.spin,mp,mm);
        count+=direct;
        BoundedChain first_pair(g,true,k),second_pair(g,false,k+3);
        first_pair.advance(g,p,t);second_pair.advance(g,p,t);
        Rng same_mp(k+6),same_mm(k+7);
        auto bounds=bound_event(g,first_pair.states,second_pair.states,midpoint_gate(g,same_mp,same_mm));
        if (bounds[0]!=direct) throw std::runtime_error("lower clock coupling mismatch");
        upper_count+=bounds[1];
    }
    double se=std::sqrt(expect*(1-expect)/n);
    if (std::abs(double(count)/n-expect)>6*se) throw std::runtime_error("finite-time clock check failed");
    std::cout<<"chain,clock,"<<expect<<','<<count<<'/'<<n<<'\n';
    if (std::abs(double(upper_count)/n-upper_expect)>6*std::sqrt(upper_expect*(1-upper_expect)/n))
        throw std::runtime_error("upper clock coupling check failed");
    std::cout<<"chain,upper_clock,"<<upper_expect<<','<<upper_count<<'/'<<n<<'\n';
    for (int r:{1,2,3,4,6}) {
        auto shell=lattice(r,true);
        auto cube=[](int k){return k*k*k;};
        if (shell.size()!=cube(6*r+1)-cube(2*r-1) ||
            int(shell.mobile.size())!=cube(6*r-1)-cube(2*r+1))
            throw std::runtime_error("shell geometry mismatch");
        for (int i:shell.mobile) if (shell.degree[i]!=6) throw std::runtime_error("incomplete free star");
        std::cout<<"geometry,"<<r<<','<<shell.size()<<','<<shell.mobile.size()<<','<<shell.edges.size()<<'\n';
    }
}

void produce(int r,int arm,int n,double chi,std::ostream& file) {
    auto g=lattice(r,true);
    const std::array<int,2> time={2*r*r,8*r*r};
    std::vector<double> h(g.size());
    Table zero=thresholds(g,h);
    const double sd=arm?std::sqrt(4/chi):0;
    auto start=std::chrono::steady_clock::now();
    constexpr int batch=256;
    for (int begin=0;begin<n;begin+=batch) {
        std::array<int,2> success{};int joint=0;
        for (int sample=begin;sample<std::min(n,begin+batch);++sample) {
            U64 k=key(2,r,arm,sample);
            Rng gaussian(k);
            Table per_field;
            if (arm) {
                std::normal_distribution<double> norm(0,sd);
                for (int i:g.mobile) h[i]=norm(gaussian);
                per_field=thresholds(g,h);
            }
            const Table& p=arm?per_field:zero;
            Chain first(g,true,k+1),second(g,false,k+4);
            bool early=false;
            for (int j=0;j<2;++j) {
                int dt=time[j]-(j?time[0]:0);
                first.advance(g,p,dt);second.advance(g,p,dt);
                Rng mp(k+10+2*j),mm(k+11+2*j);
                bool event=draw_no_cross(g,first.spin,second.spin,mp,mm);
                success[j]+=event;
                if (!j) early=event; else joint+=early&&event;
            }
        }
        file<<r<<','<<arm*4<<','<<std::setprecision(12)<<chi<<','<<sd<<','<<begin<<','
            <<std::min(n-begin,batch)<<','<<success[0]<<','<<success[1]<<','<<joint<<'\n';
        file.flush();
        if ((begin/batch+1)%4==0 || begin+batch>=n)
            std::cerr<<"R="<<r<<" tau="<<arm*4<<" trials="<<std::min(n,begin+batch)<<'/'<<n
                <<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';
    }
}

int main(int argc,char**argv) {
    try {
        if (argc==2 && std::string(argv[1])=="check") { check();return 0; }
        if (argc==4 && std::string(argv[1])=="run") {
            check();
            std::ofstream cal(argv[2]),prod(argv[3]);
            if (!cal||!prod) throw std::runtime_error("unable to open output");
            cal<<"R,n_cal,chi_est,se,chi_used\n";
            prod<<"R,tau,chi_used,field_sd,first_trial,n,no_at_2R2,no_at_8R2,no_at_both\n";
            for (int r:{1,2,3}) {
                int ncal=(r==3?2048:4096);
                auto [chi,se]=calibration(r,ncal);
                double used=std::round(chi*100)/100;
                cal<<r<<','<<ncal<<','<<std::setprecision(12)<<chi<<','<<se<<','<<used<<'\n';cal.flush();
                for (int arm:{0,1}) produce(r,arm,32768/(1<<r),used,prod);
            }
            return 0;
        }
        if (argc==4 && std::string(argv[1])=="extended") {
            std::ofstream cal(argv[2]),prod(argv[3]);
            if (!cal||!prod) throw std::runtime_error("unable to open output");
            cal<<"R,n_cal,chi_est,se,chi_used\n";
            prod<<"R,tau,chi_used,field_sd,first_trial,n,no_at_2R2,no_at_8R2,no_at_both,"
                  "upper_at_2R2,upper_at_8R2,coalesced_at_2R2,coalesced_at_8R2\n";
            for (int r:{4,6}) {
                int ncal=r==4?2048:1024;
                auto [chi,se]=calibration(r,ncal);
                double used=std::round(chi*100)/100;
                cal<<r<<','<<ncal<<','<<std::setprecision(12)<<chi<<','<<se<<','<<used<<'\n';cal.flush();
                for (int arm:{0,1}) bracket_production(r,arm,r==4?4096:512,used,prod);
            }
            return 0;
        }
        if (argc==4 && std::string(argv[1])=="equilibrium") {
            double chi=std::stod(argv[2]);
            if (!(chi>0)) throw std::invalid_argument("chi must be positive");
            std::ofstream out(argv[3]);if (!out) throw std::runtime_error("unable to open output");
            out<<"R,tau,chi_used,field_sd,first_trial,n,no_cross,decided_before_full,"
                  "sum_horizon_attempts_per_copy,max_horizon_attempts_per_copy\n";
            for (int arm:{0,1}) event_cftp(arm,8192,chi,out);
            return 0;
        }
        std::cerr<<"usage: annular-probe check | run CAL_CSV BATCH_CSV | extended CAL_CSV BOUND_CSV | equilibrium R1_CHI EXACT_CSV\n";
        return 2;
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';return 1;
    }
}
