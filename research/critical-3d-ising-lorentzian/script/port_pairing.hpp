// Pairing changes between uniform four-source parities sharing their large-scale cycle data.
#pragma once
#include "magnetic_substrate.hpp"
#include "four_port_block.hpp"
#include <deque>

struct PairChange {
    int native=0,escape=0,swap=0,alternate_native=0,near_one=0,near_two=0;
};

class PortPairing {
    std::vector<Point> point;
    std::vector<std::pair<int,int>> edge;
    std::vector<std::array<int,6>> adj;
    std::array<int,4> port;
    std::vector<int> parent,order,cell;
    int side,half;
    DSU cluster;
    int other(int e,int v) const {return edge[e].first^edge[e].second^v;}

    // Add one uniform element of the cycle space internal to the given tiling.
    // A word holds one independent bit per draw. At width zero this is the whole graph.
    void add_forest(std::vector<uint64_t>& out,int width,int shift,bool charged,RNG& rng) {
        int n=static_cast<int>(point.size());
        if (width) for (int v=0;v<n;++v) {
            auto a=point[v];
            int x=(a.x+half+((shift&1) ? width/2 : 0))/width;
            int y=(a.y+half+((shift&2) ? width/2 : 0))/width;
            int z=(a.z+half+((shift&4) ? width/2 : 0))/width;
            cell[v]=(x*side+y)*side+z;
        }
        std::fill(parent.begin(),parent.end(),-2);
        order.clear();
        for (int start=0;start<n;++start) if (parent[start]==-2) {
            size_t first=order.size();
            order.push_back(start); parent[start]=-1;
            for (size_t j=first;j<order.size();++j) {
                int v=order[j];
                for (int e:adj[v]) if (e>=0) {
                    int u=other(e,v);
                    if (parent[u]!=-2 || (width && cell[u]!=cell[v])) continue;
                    parent[u]=e; order.push_back(u);
                }
            }
        }
        std::vector<uint64_t> boundary(n);
        if (charged) for (int v:port) boundary[v]^=~uint64_t(0);
        for (int i=0;i<static_cast<int>(edge.size());++i) {
            auto [v,u]=edge[i];
            if (parent[v]==i || parent[u]==i || (width && cell[v]!=cell[u])) continue;
            uint64_t bits=rng.rng();
            out[i]^=bits; boundary[v]^=bits; boundary[u]^=bits;
        }
        for (auto it=order.rbegin();it!=order.rend();++it) {
            int v=*it,e=parent[v];
            if (e<0) {
                if (boundary[v]) throw std::logic_error("infeasible four-port sector");
            } else {out[e]^=boundary[v]; boundary[other(e,v)]^=boundary[v];}
        }
    }
    void add_faces(std::vector<uint64_t>& out,RNG& rng) const {
        for (int v=0;v<static_cast<int>(point.size());++v) for (int d=0;d<3;++d) {
            int e=adj[v][2*d]; if (e<0) continue;
            for (int f=d+1;f<3;++f) {
                int a=adj[v][2*f]; if (a<0) continue;
                int b=adj[other(e,v)][2*f],c=adj[other(a,v)][2*d];
                if (b<0 || c<0) continue;
                auto bits=rng.rng();
                out[e]^=bits; out[a]^=bits; out[b]^=bits; out[c]^=bits;
            }
        }
    }
    int pairing(const std::vector<uint64_t>& x,uint64_t bit) {
        cluster.clear();
        for (size_t j=0;j<edge.size();++j) if (x[j]&bit) cluster.join(edge[j].first,edge[j].second);
        int root=cluster.root(port[0]),n=0,label=-1;
        for (int j=1;j<4;++j) if (cluster.root(port[j])==root) {++n; label=j;}
        if (n==3) return 0;
        if (n!=1) throw std::logic_error("four-source parity produced an odd group of marked ends");
        return label;
    }
    // Cost of going from one marked component to the other using only the union
    // of these two parity samples. Only distances up to two are needed here.
    int distance_two(const std::vector<uint64_t>& base,const std::vector<uint64_t>& alternate,
                     uint64_t bit,int original_label) const {
        int target=port[original_label==1 ? 2 : 1];
        std::vector<int> dist(point.size(),3);
        std::deque<int> queue{port[0]}; dist[port[0]]=0;
        while (!queue.empty()) {
            int v=queue.front(); queue.pop_front();
            if (v==target) break;
            for (int e:adj[v]) if (e>=0 && ((base[e]|alternate[e])&bit)) {
                int u=other(e,v),extra=!(base[e]&bit);
                int value=dist[v]+extra;
                if (value>=dist[u]) continue;
                dist[u]=value;
                if (extra) queue.push_back(u); else queue.push_front(u);
            }
        }
        return dist[target];
    }
public:
    PortPairing(const Block& b,const Substrate& graph,int radius)
        :adj(b.vertex.size()),parent(b.vertex.size()),cell(b.vertex.size()),side(2*radius+3),
         half(radius),cluster(static_cast<int>(b.vertex.size())) {
        std::vector<int> id(graph.size(),-1);
        for (int v:b.vertex) {id[v]=static_cast<int>(point.size()); point.push_back(graph.location(v));}
        for (int j=0;j<4;++j) port[j]=id[b.port[j]];
        for (auto& row:adj) row.fill(-1);
        for (auto [v,u]:b.edge) {
            v=id[v]; u=id[u];
            auto p=point[v],q=point[u];
            int dir=p.x!=q.x ? (p.x<q.x ? 0 : 1) : p.y!=q.y ? (p.y<q.y ? 2 : 3) : (p.z<q.z ? 4 : 5);
            int e=static_cast<int>(edge.size()); edge.emplace_back(v,u);
            adj[v][dir]=e; adj[u][dir^1]=e;
        }
    }
    std::vector<PairChange> sample(const std::vector<int>& widths,int draws,RNG& rng) {
        std::vector<uint64_t> base(edge.size());
        add_forest(base,0,0,true,rng);
        std::vector<int> initial;
        for (int k=0;k<draws;++k) initial.push_back(pairing(base,uint64_t(1)<<k));
        std::vector<PairChange> result;
        for (int width:widths) {
            auto second=base;
            if (width<0) add_forest(second,0,0,false,rng);
            else if (!width) add_faces(second,rng);
            else for (int shift=0;shift<8;++shift) add_forest(second,width,shift,false,rng);
            PairChange stats;
            for (int k=0;k<draws;++k) {
                auto bit=uint64_t(1)<<k;
                int a=initial[k],b=pairing(second,bit);
                stats.native+=a==0; stats.alternate_native+=b==0;
                stats.escape+=a && a!=b;
                if (a && b && a!=b) {
                    ++stats.swap;
                    int d=distance_two(base,second,bit,a);
                    stats.near_one+=d<=1; stats.near_two+=d<=2;
                }
            }
            result.push_back(stats);
        }
        return result;
    }
};
