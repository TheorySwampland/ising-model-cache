// Compare the bypass certificate with every two-source parity on every connected five-site graph.
#include "bypass_rank.hpp"

static bool reachable(int n,const std::vector<std::pair<int,int>>& edges,int mask,int blocked) {
    if (blocked&3) return false;
    DSU components(n);
    for (int i=0;i<static_cast<int>(edges.size());++i) {
        auto [u,v]=edges[i];
        if ((mask&(1<<i)) && !(blocked&((1<<u)|(1<<v)))) components.join(u,v);
    }
    return components.root(0)==components.root(1);
}

int main() {
    constexpr int n=5;
    std::vector<std::pair<int,int>> complete;
    for (int u=0;u<n;++u) for (int v=0;v<u;++v) complete.emplace_back(u,v);
    int graphs=0,environments=0,trials=0;
    for (int graph=0;graph<(1<<complete.size());++graph) {
        DSU components(n);
        std::vector<std::pair<int,int>> edges;
        for (int e=0;e<static_cast<int>(complete.size());++e) if (graph&(1<<e)) {
            auto [u,v]=complete[e]; edges.emplace_back(u,v);components.join(u,v);
        }
        if (-components.p[components.root(0)]!=n) continue;
        ++graphs;
        int all=(1<<edges.size())-1;
        std::vector<int> parities;
        for (int mask=0;mask<=all;++mask) {
            int boundary=0;
            for (int e=0;e<static_cast<int>(edges.size());++e) if (mask&(1<<e)) {
                auto [u,v]=edges[e];boundary^=(1<<u)|(1<<v);
            }
            if (boundary==3) parities.push_back(mask);
        }
        for (int forbidden=0;forbidden<(1<<n);++forbidden) {
            ++environments;
            std::vector<unsigned char> blocked(n),odd(edges.size());
            for (int i=0;i<n;++i) blocked[i]=(forbidden>>i)&1;
            bool forced=!reachable(n,edges,all,forbidden);
            int gates=0,realized=0,rank=-1,miss=0;
            if (!forced) for (int e=0;e<static_cast<int>(edges.size());++e)
                if (!reachable(n,edges,all^(1<<e),forbidden)) gates|=1<<e;
            for (int mask:parities) {
                ++trials;
                for (int e=0;e<static_cast<int>(edges.size());++e) odd[e]=(mask>>e)&1;
                auto q=bypass_rank(n,edges,blocked,odd,0,1);
                bool cut=!reachable(n,edges,mask,forbidden);
                if (q.forced!=forced || q.actual_cut!=cut || q.realized!=(forced || (gates&~mask))
                    || (!forced && q.gates!=__builtin_popcount(static_cast<unsigned>(gates)))
                    || (rank>=0 && rank!=q.rank))
                    throw std::logic_error("mismatch against deletion enumeration");
                rank=q.rank;realized+=q.realized;miss+=!cut;
            }
            int total=static_cast<int>(parities.size());
            if (forced!=(miss==0) || realized!=(forced ? total : total-(total>>rank)))
                throw std::logic_error("mismatch against the uniform parity law");
        }
    }
    std::cout<<graphs<<" connected graphs, "<<environments<<" deletion sets, "
             <<trials<<" uniform parity tests\n";
}
