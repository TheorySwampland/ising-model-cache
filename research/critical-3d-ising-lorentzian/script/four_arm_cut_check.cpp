// Compare every root and contraction against the exhaustive cuts on small Eulerian graphs.
#include "four_arm_cut.hpp"
#include <cstdint>
#include <iostream>

using Links=std::vector<std::pair<int,int>>;

int capacity(const Links& edges,int shore) {
    int out=0;
    for (auto [v,w]:edges) out+=((shore>>v)^(shore>>w))&1;
    return out;
}

int verify(int n,const Links& edges,bool contract) {
    std::vector<int> sides;
    for (int s=2;s<(1<<n);s+=2) {
        int cut=capacity(edges,s);
        if (!cut) return 0;
        if (cut==2) sides.push_back(s);
    }
    auto labels=four_arm_cut(n,edges);
    for (int i=1;i<n;++i) {
        bool in_shore=false;
        for (int s:sides) in_shore|=(s&(1<<i))!=0;
        if (in_shore!=(labels[i]!=0)) throw std::logic_error("root misclassified");
        for (int j=1;j<n;++j) {
            bool same=false;
            for (int s:sides) same|=(s&(1<<i)) && (s&(1<<j));
            if (same!=(labels[i]!=0 && labels[i]==labels[j])) throw std::logic_error("wrong maximal shore");
        }
    }
    int checks=1;
    if (contract) for (int b=2;b<(1<<n);b+=2) {
        if ((b&(b-1))==0) continue;
        int k=2;
        std::vector<int> index(n);
        for (int i=1;i<n;++i) index[i]=b&(1<<i) ? 1 : k++;
        Links joined;
        for (auto [v,w]:edges) joined.push_back({index[v],index[w]});
        auto after=four_arm_cut(k,joined);
        bool access=true;
        for (int s:sides) if ((b&s)==b) access=false;
        if (access!=(after[1]==0)) throw std::logic_error("four-arm box access misclassified");
        for (int i=1;i<n;++i) if (!labels[i] && after[index[i]]) throw std::logic_error("contraction lost root");
        checks+=verify(k,joined,false);
    }
    return checks;
}

int main() {
    constexpr int n=6;
    Links complete;
    for (int i=0;i<n;++i) for (int j=i+1;j<n;++j) complete.push_back({i,j});
    int graphs=0,checks=0;
    for (unsigned mask=0;mask<(1u<<complete.size());++mask) {
        int odd=0,degree=0;
        Links edges;
        for (unsigned i=0;i<complete.size();++i) if (mask&(1u<<i)) {
            auto [v,w]=complete[i];
            odd^=(1<<v)|(1<<w); degree+=v==0;
            edges.push_back(complete[i]);
        }
        if (odd || degree!=4) continue;
        int done=verify(n,edges,true);
        graphs+=done>0; checks+=done;
    }
    if (!graphs) return 1;
    std::cout<<graphs<<" connected six-vertex Eulerian graphs, "<<checks<<" graph and contraction checks\n";
}
