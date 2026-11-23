// Free-box FK sampling of the two independent parity currents.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>

struct DSU {
    std::vector<int> p;
    explicit DSU(int n) : p(n, -1) {}
    void clear() { std::fill(p.begin(),p.end(),-1); }
    int root(int x) {
        while (p[x]>=0) { if (p[p[x]]>=0) p[x]=p[p[x]]; x=p[x]; }
        return x;
    }
    bool join(int a,int b) {
        a=root(a); b=root(b);
        if (a==b) return false;
        if (p[a]>p[b]) std::swap(a,b);
        p[a]+=p[b]; p[b]=a; return true;
    }
};
struct RNG {
    std::mt19937_64 rng;
    explicit RNG(uint64_t seed):rng(seed){}
    double unit(){return (rng()>>11)*0x1.0p-53;}
    bool bit(){return (rng()>>63)!=0;}
};
struct Point { int x,y,z; };
struct Edge { int a,b; };
struct Lattice {
    int half,n;
    std::vector<Point> point;
    std::vector<Edge> edge;
    std::vector<std::array<int,6>> adj;
    std::vector<bool> window;
    std::vector<int> plane;
    int id(int x,int y,int z) const {return ((x+half)*n+y+half)*n+z+half;}
    Lattice(int h,int normal,int transverse):half(h),n(2*h+1) {
        const int N=n*n*n;
        adj.resize(N); window.resize(N);
        for(auto& a:adj) a.fill(-1);
        for(int x=-h;x<=h;x++) for(int y=-h;y<=h;y++) for(int z=-h;z<=h;z++) {
            const int u=id(x,y,z); point.push_back({x,y,z});
            window[u]=std::abs(x)<=normal && std::max(std::abs(y),std::abs(z))<=transverse;
            if(x==0 && window[u]) plane.push_back(u);
            for(int k=0;k<3;k++) {
                int dx=k==0,dy=k==1,dz=k==2;
                if(x+dx>h || y+dy>h || z+dz>h) continue;
                int v=id(x+dx,y+dy,z+dz), e=(int)edge.size();
                edge.push_back({u,v}); adj[u][2*k]=adj[v][2*k+1]=e;
            }
        }
        std::sort(plane.begin(),plane.end(),[&](int a,int b){
            auto A=point[a],B=point[b];
            return std::max(std::abs(A.y),std::abs(A.z))<std::max(std::abs(B.y),std::abs(B.z))
                || (std::max(std::abs(A.y),std::abs(A.z))==std::max(std::abs(B.y),std::abs(B.z)) && a<b);
        });
    }
};
struct Site { int u; double w; };
using Source=std::vector<Site>;
Source profile(const Lattice& g,int R,double x,double z,double radius) {
    Source s; double sum=0;
    for(int u=0;u<(int)g.point.size();u++) {
        const auto p=g.point[u];
        double dx=double(p.x)/R-x, dy=double(p.y)/R, dz=double(p.z)/R-z;
        double d2=(dx*dx+dy*dy+dz*dz)/(radius*radius);
        if(d2<1) { double w=std::exp(1-1/(1-d2)); if(w>0){s.push_back({u,w});sum+=w;} }
    }
    if(s.empty()) throw std::runtime_error("empty lattice source; choose a compatible R/profile");
    for(auto& p:s) p.w/=sum;
    return s;
}
struct Current { int a,b; std::vector<unsigned char> odd; };
struct FKSampler {
    const Lattice& g;
    double p;
    DSU d;
    std::vector<unsigned char> spin,color,tree,target;
    std::vector<int> forest,chord,parent,stack,order;
    RNG rng;
    long long proposal=0;
    FKSampler(const Lattice& grid,double beta,uint64_t seed):g(grid),p(-std::expm1(-2*beta)),d((int)g.point.size()),
        spin(g.point.size()),color(g.point.size()),tree(g.edge.size()),target(g.point.size()),parent(g.point.size()),rng(seed) {
        forest.reserve(g.point.size()); chord.reserve(g.edge.size()/4);
        for(auto& s:spin) s=rng.bit();
    }
    void sweep(){
        d.clear(); forest.clear(); chord.clear();
        for(int i=0;i<(int)g.edge.size();i++){
            auto e=g.edge[i];
            if(spin[e.a]==spin[e.b] && rng.unit()<p){
                if(d.join(e.a,e.b)) forest.push_back(i); else chord.push_back(i);
            }
        }
        for(int i=0;i<(int)g.point.size();i++) if(d.p[i]<0) color[i]=rng.bit();
        for(int i=0;i<(int)g.point.size();i++) spin[i]=color[d.root(i)];
    }
    Current parity(int a,int b) {
        Current s{a,b,std::vector<unsigned char>(g.edge.size())};
        std::fill(target.begin(),target.end(),0);
        std::fill(tree.begin(),tree.end(),0);
        std::fill(parent.begin(),parent.end(),-2);
        for(int e:forest) tree[e]=1;
        for(int e:chord) if(rng.bit()) {s.odd[e]=1; target[g.edge[e].a]^=1; target[g.edge[e].b]^=1;}
        target[a]^=1; target[b]^=1;
        order.clear(); stack.clear();
        for(int u=0;u<(int)g.point.size();u++) {
            if(parent[u]!=-2) continue;
            stack.push_back(u); parent[u]=-1;
            while(!stack.empty()){
                int v=stack.back();stack.pop_back();order.push_back(v);
                for(int e:g.adj[v]) if(e>=0 && tree[e]){
                    int w=g.edge[e].a^g.edge[e].b^v;
                    if(parent[w]==-2) {parent[w]=e;stack.push_back(w);}
                }
            }
        }
        for(auto it=order.rbegin();it!=order.rend();++it){
            int v=*it,e=parent[v];
            if(target[v]) {
                if(e<0) throw std::runtime_error("bad parity at forest root");
                s.odd[e]=1;target[g.edge[e].a^g.edge[e].b^v]^=1;
            }
        }
        return s;
    }
    Current draw(const Source& a,const Source& b,int thin){
        for(int tries=0;tries<100000;tries++){
            ++proposal;
            for(int j=0;j<thin;j++) sweep();
            double u=rng.unit();
            for(auto x:a) for(auto y:b) if(d.root(x.u)==d.root(y.u)){
                u-=x.w*y.w; if(u<0) return parity(x.u,y.u);
            }
        }
        throw std::runtime_error("no accepted source pair in 100000 proposals");
    }
};
constexpr int nmetric=9;
struct Measure {
    const Lattice& g;
    DSU c1,c2,joined,local;
    int k1,k2;
    Measure(const Lattice& x):g(x),c1((int)x.point.size()),c2((int)x.point.size()),
        joined((int)x.point.size()),local((int)x.point.size()+2),k1((int)x.point.size()),k2(k1+1) {}
    std::array<int,nmetric> operator()(const Current& a,const Current& b,double p,RNG& rng) {
        c1.clear();c2.clear();joined.clear();local.clear();
        for(int i=0;i<(int)g.edge.size();i++){
            auto e=g.edge[i];
            if(a.odd[i]) c1.join(e.a,e.b);
            if(b.odd[i]) c2.join(e.a,e.b);
        }
        int x=-1,y=-1,overlap=0,near_count=0;
        bool odd_full=false;
        int r1=c1.root(a.a),r2=c2.root(b.a);
        for(int i:g.plane){
            if(x<0 && c1.root(i)==r1) x=i;
            if(y<0 && c2.root(i)==r2) y=i;
            if(x>=0 && y>=0) break;
        }
        for(int i=0;i<(int)g.point.size();i++){
            bool m1=c1.root(i)==r1,m2=c2.root(i)==r2;
            odd_full=odd_full||(m1&&m2);
            if(g.window[i]){
                if(m1) local.join(i,k1);
                if(m2) local.join(i,k2);
                if(m1&&m2) ++overlap;
                if(m1) for(int e:g.adj[i]) if(e>=0){
                    int j=g.edge[e].a^g.edge[e].b^i;
                    if(g.window[j] && c2.root(j)==r2) ++near_count;
                }
            }
        }
        for(int i=0;i<(int)g.edge.size();i++) {
            auto e=g.edge[i];
            bool open=a.odd[i]||b.odd[i]||rng.unit()<p;
            if(open){
                joined.join(e.a,e.b);
                if(g.window[e.a]&&g.window[e.b]) local.join(e.a,e.b);
            }
        }
        bool picked=x>=0&&x==y, completed_window=local.root(k1)==local.root(k2),
             completed_full=joined.root(a.a)==joined.root(b.a);
        if((picked&&overlap==0) || (overlap>0&&!completed_window) || (odd_full&&!completed_full) ||
           (completed_window&&!completed_full)) throw std::runtime_error("nested event invariant failed");
        return {x>=0&&y>=0,picked,overlap>0,odd_full,completed_window,completed_full,
            overlap,near_count,completed_full&&!completed_window};
    }
};
int main(int argc,char**argv){
    if(argc!=10){
        std::cerr<<"usage: current R outer_half samples replicates burn thin seed (wide|narrow) beta\n";
        return 2;
    }
    try{
        const int R=std::stoi(argv[1]),h=std::stoi(argv[2]),N=std::stoi(argv[3]),rep=std::stoi(argv[4]),
            burn=std::stoi(argv[5]),thin=std::stoi(argv[6]);
        const uint64_t seed=std::stoull(argv[7]);
        const std::string geometry=argv[8];
        const double beta=std::stod(argv[9]);
        if(R<4 || h<R/2+1 || h>150 || N<=0 || rep<=0 || burn<0 || thin<=0 || (geometry!="wide"&&geometry!="narrow")
            || !(beta>0&&std::isfinite(beta))) throw std::runtime_error("invalid run parameter");
        double rho=geometry=="narrow" ? 1.0/11 : 1.0/3,
            eta=geometry=="narrow" ? .004 : .070;
        int half_window=int(rho*R/(geometry=="narrow"?8:4)), transverse=int(.66*R);
        Lattice g(h,half_window,transverse);
        auto a=profile(g,R,-rho/2,-.5,eta), c=profile(g,R,rho/2,.5,eta),
             b=profile(g,R,rho/2,-.5,eta), e=profile(g,R,-rho/2,.5,eta);
        for (const auto* src : {&a,&b,&c,&e}) for (auto site : *src)
            if (g.window[site.u]) throw std::runtime_error("window contains a source");
        if (transverse>h) throw std::runtime_error("window extends outside free box");
        double t=std::tanh(beta);
        Measure m(g);
        std::cout<<"geometry,beta,R,box_half,window_half,window_transverse,source_sites,samples,replica,burn,thin,seed_A,seed_B,seed_completion,proposals_A,proposals_B,double_entry,selected_match,odd_window,odd_full,complete_window,complete_full,overlap_vertices,neighbor_contacts,completion_exterior\n";
        for(int n=0;n<rep;n++){
            uint64_t salt=seed+982451653ULL*n;
            const uint64_t sA=salt,sB=salt+3141592653ULL,sC=salt+2718281828ULL;
            FKSampler A(g,beta,sA), B(g,beta,sB);
            RNG completion(sC);
            for(int j=0;j<burn;j++){A.sweep();B.sweep();}
            std::array<long long,nmetric> v{};
            for(int j=0;j<N;j++){
                auto n1=A.draw(a,c,thin),n2=B.draw(b,e,thin);
                auto out=m(n1,n2,t*t,completion);
                for(int k=0;k<nmetric;k++) v[k]+=out[k];
            }
            std::cout<<geometry<<','<<std::setprecision(12)<<beta<<','<<R<<','<<h<<','<<half_window<<','<<transverse
                <<','<<a.size()<<','<<N<<','<<n<<','<<burn<<','<<thin<<','<<sA<<','<<sB<<','<<sC<<','<<A.proposal<<','<<B.proposal;
            for(auto z:v) std::cout<<','<<z;
            std::cout<<std::endl;
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
