#pragma once
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"

// Nested independent boxes, restricted at the leaves to a slab away from both marks.
class SlabHole {
    const Lattice& grid;
    int radius, side=1, depth=0;
    bool time_slab;
    std::vector<double> retention,level={1};

    double conditional_leaf(int a,int b) const {
        Point p=grid.point[a],q=grid.point[b];
        int shift=side/2;
        int bits=((p.x+shift)^(q.x+shift)) | ((p.y+shift)^(q.y+shift)) | ((p.z+shift)^(q.z+shift));
        int j=0;
        for (;bits;bits>>=1) ++j;
        return level[j];
    }

    bool enters_slab(Point a, int n) const {
        int end=n-1;
        if (a.x>grid.half || a.y>grid.half || a.z>grid.half ||
            a.x+end < -grid.half || a.y+end < -grid.half || a.z+end < -grid.half) return false;
        int lo=time_slab ? a.z : a.y+a.z;
        int hi=lo+(time_slab ? end : 2*end);
        return 6*lo<=radius && 6*hi>=-radius;
    }

    void grow(Point a, int n, int j, RNG& rng, std::vector<int>& leaves) const {
        if (j==0) {
            leaves.push_back(grid.id(a.x,a.y,a.z));
            return;
        }
        int h=n/2;
        for (int i=0;i<8;++i) {
            Point child={a.x+((i>>2)&1)*h,a.y+((i>>1)&1)*h,a.z+(i&1)*h};
            if (enters_slab(child,h) && rng.unit()<retention[j]) grow(child,h,j-1,rng,leaves);
        }
    }
public:
    SlabHole(const Lattice& g,int r,double power,bool time=false) : grid(g),radius(r),time_slab(time) {
        while (side<radius) {side*=2; ++depth;}
        double previous=1;
        retention.push_back(1);
        for (int j=1;j<=depth;++j) {
            double s=1<<(j-1);
            double u=std::pow(1+s*s,-power/2);
            retention.push_back(u/previous);
            level.push_back(u);
            previous=u;
        }
    }

    void draw(RNG& rng, std::vector<int>& leaves) const {
        leaves.clear();
        grow({-side/2,-side/2,-side/2},side,depth,rng,leaves);
    }

    bool eligible(int v) const {
        Point p=grid.point[v];
        int lo=-side/2,hi=lo+side;
        return std::min({p.x,p.y,p.z})>=lo && std::max({p.x,p.y,p.z})<hi && enters_slab(p,1);
    }
    double bond_probability(Edge e) const {
        bool x=eligible(e.a),y=eligible(e.b);
        double factor=(x && y) ? 2-conditional_leaf(e.a,e.b) : double(x || y);
        return level.back()*factor;
    }
    double joint_bond_probability(Edge e,Edge f) const {
        // Inclusion-exclusion for (a or b) and (c or d). The next forced
        // leaf shares its open prefix with the closest preceding leaf.
        auto pair=[&](int x,int y) {
            return eligible(x) && eligible(y) ? conditional_leaf(x,y) : 0.;
        };
        double ab=pair(e.a,e.b),cd=pair(f.a,f.b);
        double ac=pair(e.a,f.a),ad=pair(e.a,f.b),bc=pair(e.b,f.a),bd=pair(e.b,f.b);
        double abc=ab*std::max(ac,bc),abd=ab*std::max(ad,bd);
        double acd=cd*std::max(ac,ad),bcd=cd*std::max(bc,bd);
        double all=abc*std::max({ad,bd,cd});
        return level.back()*(ac+ad+bc+bd-abc-abd-acd-bcd+all);
    }
    double bond_given_leaf(int root,Edge e) const {
        bool x=eligible(e.a),y=eligible(e.b);
        if (!x && !y) return 0;
        double a=x ? conditional_leaf(root,e.a) : 0, b=y ? conditional_leaf(root,e.b) : 0;
        if (!x || !y) return a+b;
        return a+b-a*std::max(b,conditional_leaf(e.a,e.b));
    }

    double hit(const std::vector<int>& sites) const {
        std::vector<std::pair<uint64_t,double>> cells;
        for (int v : sites) {
            Point p=grid.point[v];
            int x=p.x+side/2,y=p.y+side/2,z=p.z+side/2;
            if (std::min({x,y,z})<0 || std::max({x,y,z})>=side || !enters_slab(p,1)) continue;
            uint64_t key=0;
            for (int j=depth-1;j>=0;--j)
                key=(key<<3)|(((x>>j)&1)<<2)|(((y>>j)&1)<<1)|((z>>j)&1);
            cells.emplace_back(key,1);
        }
        std::sort(cells.begin(),cells.end());
        cells.erase(std::unique(cells.begin(),cells.end()),cells.end());
        for (int j=1;j<=depth;++j) {
            std::vector<std::pair<uint64_t,double>> parents;
            for (size_t i=0;i<cells.size();) {
                uint64_t parent=cells[i].first>>3;
                double miss=1;
                do {miss*=1-retention[j]*cells[i++].second;}
                while (i<cells.size() && cells[i].first>>3==parent);
                parents.emplace_back(parent,1-miss);
            }
            cells.swap(parents);
        }
        return cells.empty() ? 0 : cells.front().second;
    }
};

struct CutReading {double native_hit=0, pivotal_hit=0, cut=0;};

class SourceCut {
    const Lattice& grid;
    std::vector<unsigned char> open, removed, seen;
    std::vector<int> first, low, parent, touched, pivotal, leaves, queue;
    RNG rng;
    SlabHole coulomb, riesz;
    struct Frame {int vertex, next;};

    void find_pivotal(int a,int b) {
        for (int v : touched) first[v]=0;
        touched={a};
        first[a]=low[a]=1;
        parent[a]=-1;
        std::vector<Frame> stack={{a,0}};
        while (!stack.empty()) {
            Frame& top=stack.back();
            int v=top.vertex;
            if (top.next==6) {
                stack.pop_back();
                if (parent[v]>=0) low[parent[v]]=std::min(low[parent[v]],low[v]);
                continue;
            }
            int e=grid.adj[v][top.next++];
            if (e<0 || !open[e]) continue;
            int u=grid.edge[e].a^grid.edge[e].b^v;
            if (!first[u]) {
                touched.push_back(u);
                first[u]=low[u]=static_cast<int>(touched.size());
                parent[u]=v;
                stack.push_back({u,0});
            } else if (u!=parent[v]) low[v]=std::min(low[v],first[u]);
        }
        if (!first[b]) throw std::logic_error("FK marks are disconnected before deletion");
        pivotal.clear();
        for (int v=b;parent[v]!=a;v=parent[v])
            if (low[v]>=first[parent[v]]) pivotal.push_back(parent[v]);
    }

    bool disconnects(int a,int b) {
        if (removed[a] || removed[b]) throw std::logic_error("median slab contains a magnetic mark");
        queue={a};
        seen[a]=1;
        bool reached=false;
        for (size_t i=0;i<queue.size() && !reached;++i) {
            int v=queue[i];
            for (int e : grid.adj[v]) {
                if (e<0 || !open[e]) continue;
                int u=grid.edge[e].a^grid.edge[e].b^v;
                if (seen[u] || removed[u]) continue;
                if (u==b) {reached=true; break;}
                queue.push_back(u);
                seen[u]=1;
            }
        }
        for (int v : queue) seen[v]=0;
        return !reached;
    }

    CutReading read(const SlabHole& rule,const std::vector<int>& native,int a,int b,int trials) {
        CutReading result{rule.hit(native),rule.hit(pivotal),0};
        if (result.pivotal_hit>result.native_hit+1.e-11)
            throw std::logic_error("pivotal set outside the native connection");
        for (int i=0;i<trials;++i) {
            rule.draw(rng,leaves);
            if (leaves.empty()) continue;
            for (int v : leaves) removed[v]=1;
            result.cut+=disconnects(a,b);
            for (int v : leaves) removed[v]=0;
        }
        result.cut/=trials;
        return result;
    }
public:
    SourceCut(const Lattice& g,int r,uint64_t seed) : grid(g),open(g.edge.size()),
        removed(g.point.size()),seen(g.point.size()),first(g.point.size()),low(g.point.size()),
        parent(g.point.size()),rng(seed),coulomb(g,r,1.),riesz(g,r,1.5) {}

    std::array<CutReading,2> measure(const FKSampler& fk,const std::vector<int>& native,
                                     int a,int b,int trials) {
        for (int e : fk.forest) open[e]=1;
        for (int e : fk.chord) open[e]=1;
        find_pivotal(a,b);
        std::array<CutReading,2> result={read(coulomb,native,a,b,trials),read(riesz,native,a,b,trials)};
        for (int e : fk.forest) open[e]=0;
        for (int e : fk.chord) open[e]=0;
        return result;
    }
};
