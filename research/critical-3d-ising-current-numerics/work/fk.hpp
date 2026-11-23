#pragma once
// Shared free-box graph, SW FK chain, and optional parity recovery.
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
    void sweep(bool keep_forest=true){
        d.clear(); forest.clear(); chord.clear();
        for(int i=0;i<(int)g.edge.size();i++){
            auto e=g.edge[i];
            if(spin[e.a]==spin[e.b] && rng.unit()<p){
                bool in_tree=d.join(e.a,e.b);
                if(keep_forest) (in_tree?forest:chord).push_back(i);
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
