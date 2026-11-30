// Enumerate vacuum and marked parities independently to test the two disk-mass and site bounds.
#include "bypass_rank.hpp"
#include "magnetic_separator.hpp"

using EdgeList=std::vector<std::pair<int,int>>;
constexpr int n=5;

static DSU parts(const EdgeList& edges,int mask,int banned) {
    DSU d(n);
    for (int e=0;e<static_cast<int>(edges.size());++e) if (mask&(1<<e)) {
        auto [u,v]=edges[e]; if (!(banned&((1<<u)|(1<<v)))) d.join(u,v);
    }
    return d;
}
static bool connected(DSU& d,int a,int b,int banned) {
    return !(banned&((1<<a)|(1<<b))) && d.root(a)==d.root(b);
}
static int bridges(const EdgeList& edges,int mask,int banned) {
    int result=0;
    for (int e=0;e<static_cast<int>(edges.size());++e) if (mask&(1<<e)) {
        auto [u,v]=edges[e]; if (banned&((1<<u)|(1<<v))) continue;
        auto d=parts(edges,mask^(1<<e),banned);
        if (!connected(d,u,v,banned)) result|=1<<e;
    }
    return result;
}
static int mass(const EdgeList& edges,int mask,int banned) {
    int total=0;auto d=parts(edges,mask,banned);
    for (int a=0;a<2;++a) for (int b=2;b<n;++b)
        if (connected(d,a,b,banned)) total+=(2+a)*(b-1);
    return total;
}
static std::vector<unsigned char> bits(int mask,int width) {
    std::vector<unsigned char> out(width);
    for (int i=0;i<width;++i) out[i]=(mask>>i)&1;
    return out;
}

int main() {
    EdgeList complete;for (int v=0;v<n;++v) for (int u=0;u<v;++u) complete.emplace_back(u,v);
    int graphs=0,environments=0,accesses=0;
    for (int graph=0;graph<(1<<complete.size());++graph) {
        EdgeList edges;
        for (int e=0;e<static_cast<int>(complete.size());++e) if (graph&(1<<e)) edges.push_back(complete[e]);
        int m=static_cast<int>(edges.size()),all=(1<<m)-1;
        auto full=parts(edges,all,0);if (-full.p[full.root(0)]!=n) continue;
        ++graphs;
        std::array<std::vector<int>,1<<n> by_boundary;
        for (int mask=0;mask<=all;++mask) {
            int boundary=0;
            for (int e=0;e<m;++e) if (mask&(1<<e)) {
                auto [u,v]=edges[e];boundary^=(1<<u)|(1<<v);
            }
            by_boundary[boundary].push_back(mask);
        }
        MagneticSeparatorGraph marked(n,edges,0,1);
        const auto& odd=by_boundary[3];
        for (int z=0;z<n;++z) {
            double bound=0;int paid=0;
            for (int mask:odd) {
                auto q=marked.access(z,bits(mask,m));auto d=parts(edges,mask,0);
                if (q.paid && !connected(d,0,z,0)) throw std::logic_error("unpaid site visit");
                if (marked.marked_odd_component(bits(mask,m))[z]!=connected(d,0,z,0))
                    throw std::logic_error("source component mismatch");
                bound=q.bound;paid+=q.paid;++accesses;
            }
            auto after=parts(edges,all,1<<z);
            double oracle=1;
            if (connected(after,0,1,1<<z)) {
                int avoid_gates=0;
                for (int mask:odd) {
                    bool all_open=true;
                    for (int e=0;e<m;++e) if (!(mask&(1<<e))) {
                        auto without=parts(edges,all^(1<<e),1<<z);
                        all_open&=connected(without,0,1,1<<z);
                    }
                    avoid_gates+=all_open;
                }
                oracle=1.-double(avoid_gates)/odd.size();
                for (int v=2;v<n;++v) if (v!=z) {
                    auto one=parts(edges,all,1<<v),two=parts(edges,all,(1<<v)|(1<<z));
                    if (!connected(one,0,1,1<<v) || connected(two,0,1,(1<<v)|(1<<z))) continue;
                    int incident=0;
                    for (int e=0;e<m;++e) if (edges[e].first==v || edges[e].second==v) incident|=1<<e;
                    int empty=std::count_if(odd.begin(),odd.end(),[&](int mask){return !(mask&incident);});
                    oracle=std::max(oracle,double(empty)/odd.size());
                }
            }
            if (oracle!=bound || paid<bound*odd.size()) throw std::logic_error("site-access law mismatch");
        }
        int old=bridges(edges,all,0);
        for (int banned=0;banned<(1<<n);++banned) {
            ++environments;
            int bridge=bridges(edges,all,banned),before=mass(edges,all,0);
            double loss=0,original_mass=0;
            for (int a=0;a<2;++a) for (int b=2;b<n;++b) {
                const auto& masks=by_boundary[(1<<a)|(1<<b)];
                auto q=bypass_rank(n,edges,bits(banned,n),bits(masks.front(),m),a,b);
                loss+=(a+2)*(b-1)*(q.forced ? 1 : 1-std::ldexp(1.,-q.rank));
            }
            for (int vacuum:by_boundary[0]) original_mass+=mass(edges,all^(vacuum&bridge),banned);
            double deterministic=(2*before-mass(edges,all,banned)-mass(edges,all^(bridge&~old),banned))/2.;
            if (loss!=before-original_mass/by_boundary[0].size() || loss<deterministic)
                throw std::logic_error("punctured all-endpoint mass mismatch");
        }
    }
    std::cout<<graphs<<" connected graphs, "<<environments<<" disk-mass laws, "
             <<accesses<<" one-site parity checks\n";
}
