#include "interface_relay.hpp"
#include <functional>

using namespace magnetic_labels;
using Partition=std::vector<int>;
using EdgeList=ContactProjection::EdgeList;

static ContactProjection fans(int sites,int solid_mask) {
    int a=sites,b=a+1,left=b+1,right=left+1;
    EdgeList edges{{a,left},{b,right}};
    for (int v=0;v<sites;++v) {edges.emplace_back(v,left);edges.emplace_back(v,right);}
    std::vector<unsigned char> solid(right+1,1);
    solid[left]=solid_mask&1;solid[right]=(solid_mask>>1)&1;
    std::vector<std::vector<int>> original;
    for (int e=0;e<static_cast<int>(edges.size());++e) original.push_back({e});
    return ContactProjection(edges,original,solid,sites,sites+2,a,b);
}

// Each perfect pairing is an independent possible hidden continuation. Keep only its terminal partition.
static std::vector<Partition> pairings(const ContactProjection& g,const std::vector<unsigned char>& eta) {
    int n=g.vertices;DSU fixed(n+static_cast<int>(eta.size()));
    std::vector<std::vector<int>> hubs(n);
    for (int e=0;e<static_cast<int>(eta.size());++e) if (eta[e]) {
        auto [x,y]=g.edges[e];
        for (int v:{x,y}) {
            if (g.solid[v]) fixed.join(v,n+e);else hubs[v].push_back(n+e);
        }
    }
    std::vector<Partition> states;
    std::function<void(int,DSU)> visit=[&](int v,DSU d) {
        while (v<n && hubs[v].empty()) ++v;
        if (v==n) {
            if (d.root(g.a)!=d.root(g.b)) throw std::logic_error("unpaired source in independent oracle");
            Partition p;for (int j=0;j<g.sites;++j) p.push_back(d.root(j));p.push_back(d.root(g.a));
            states.push_back(std::move(p));return;
        }
        auto& h=hubs[v];int first=h.back();h.pop_back();
        for (size_t j=0;j<h.size();++j) {
            int other=h[j];std::swap(h[j],h.back());h.pop_back();
            auto child=d;child.join(first,other);visit(v,std::move(child));h.push_back(other);std::swap(h[j],h.back());
        }
        h.push_back(first);
    };
    visit(0,fixed);return states;
}

static bool connect(const Partition& r,const Partition& b) {
    int n=static_cast<int>(r.size()),sites=n-1;DSU d(2*n);
    for (int i=0;i<n;++i) {
        for (int j=0;j<i;++j) {
            if (r[i]==r[j]) d.join(i,j);
            if (b[i]==b[j]) d.join(n+i,n+j);
        }
        if (i<sites) d.join(i,n+i);
    }
    return d.root(sites)==d.root(n+sites);
}

// Independently partition occupied edges into a+W and b+W boundaries, keeping each hidden hub whole.
static std::set<int> export_by_edges(const ContactProjection& g,const std::vector<unsigned char>& eta) {
    int occupied=0,n=static_cast<int>(eta.size());std::vector<int> incident(g.vertices);
    for (int e=0;e<n;++e) if (eta[e]) {
        occupied|=1<<e;auto [x,y]=g.edges[e];incident[x]|=1<<e;incident[y]|=1<<e;
    }
    std::set<int> result;
    for (int part=occupied;;part=(part-1)&occupied) {
        int delta=1<<g.a;bool ok=true;
        for (int v=0;v<g.vertices;++v) {
            int selected=incident[v]&part;
            if (!g.solid[v] && selected && selected!=incident[v]) {ok=false;break;}
            if (__builtin_parity(static_cast<unsigned>(selected))) delta^=1<<v;
        }
        if (ok && (delta>>g.sites)==0) result.insert(delta);
        if (!part) break;
    }
    return result;
}

static std::set<int> export_by_signature(const Export& s) {
    std::set<int> result;int n=static_cast<int>(s.site.size());
    for (int mask=0;mask<(1<<n);++mask) {
        auto sum=s.source;for (int j=0;j<n;++j) if (mask>>j&1) add(sum,s.site[j]);
        if (leading(sum)<0) result.insert(mask);
    }
    return result;
}

static uint64_t check(const ContactProjection& r,const ContactProjection& b,const std::vector<unsigned char>& x,
                      const std::vector<unsigned char>& y,int expected_order=-1) {
    auto er=export_to_sites(r,x),eb=export_to_sites(b,y);
    auto wr=export_by_edges(r,x),wb=export_by_edges(b,y);
    if (wr!=export_by_signature(er) || wb!=export_by_signature(eb)) throw std::logic_error("boundary partition mismatch");
    int order=r.sites+2;
    for (int w:wr) if (wb.count(w)) order=std::min(order,__builtin_popcount(static_cast<unsigned>(w)));
    auto p=relay(er,eb);auto rs=pairings(r,x),bs=pairings(b,y);bool forced=true;
    for (const auto& i:rs) for (const auto& j:bs) if (!connect(i,j)) forced=false;
    if (p.single!=(order==1) || p.triple!=(order<=3 && order<=r.sites) || p.forced!=(order<=r.sites)
        || p.forced!=forced || (expected_order>=0 && (order!=expected_order || p.wired)))
        throw std::logic_error("odd witness does not match independent terminal pairings");
    return rs.size()*bs.size();
}

int main() {
    RNG rng(520193);int cases=0;uint64_t resolutions=0;
    for (int k:{1,2,3,4,5}) for (int trial=0;trial<120;++trial) {
        auto r=fans(k,trial%4),b=fans(k,(trial/4)%4);
        auto x=r.draw([&](){return rng.bit();}),y=b.draw([&](){return rng.bit();});
        resolutions+=check(r,b,x,y);++cases;
    }
    for (int k:{3,5}) {
        auto g=fans(k,0);std::vector<unsigned char> ones(g.edges.size(),1);
        resolutions+=check(g,g,ones,ones,k);++cases;
    }
    std::cout<<cases<<" projected pairs, "<<resolutions<<" full resolutions; odd witnesses of order three and five verified\n";
}
