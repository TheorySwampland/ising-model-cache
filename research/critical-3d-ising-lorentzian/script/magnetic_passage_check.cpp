// Exhaust all interface colorings. Include obstructions requiring four sites, and one requiring ternary cuts.
#include "magnetic_passage.hpp"
#include <numeric>

using Topology=std::vector<std::pair<int,int>>;

static bool reachable(int n,const Topology& edges,int a,int b,int blocked) {
    if ((blocked>>a&1) || (blocked>>b&1)) return false;
    DSU d(n);
    for (auto [u,v]:edges) if (!(blocked>>u&1) && !(blocked>>v&1)) d.join(u,v);
    return d.root(a)==d.root(b);
}

static PassageResult verify(int n,const Topology& red,const Topology& blue,int selected,int a,int b,int c,int d) {
    std::vector<int> label(n,-1);int count=0;
    for (int v=0;v<n;++v) if (selected>>v&1) label[v]=count++;
    PassageGraph r(red,label,count,a,b),h(blue,label,count,c,d);
    auto result=DisjointPassage(r,h,count).solve();
    bool forced=true,binary=true,singleton=false;
    int red_units=0,blue_units=0;
    std::vector<int> rc,bc;
    for (int e=selected;e;e=(e-1)&selected) if (__builtin_popcount(static_cast<unsigned>(e))<=2) {
        if (!reachable(n,red,a,b,e)) {rc.push_back(e);if ((e&(e-1))==0) red_units|=e;}
        if (!reachable(n,blue,c,d,e)) {bc.push_back(e);if ((e&(e-1))==0) blue_units|=e;}
    }
    singleton=red_units&blue_units;
    for (int share=selected;;share=(share-1)&selected) {
        int other=selected^share;
        if (reachable(n,red,a,b,other) && reachable(n,blue,c,d,share)) forced=false;
        bool possible=true;
        for (int cut:rc) possible&=(cut&share)!=0;
        for (int cut:bc) possible&=(cut&other)!=0;
        if (possible) binary=false;
        if (!share) break;
    }
    if (result.forced!=forced || result.binary!=binary || result.singleton!=singleton)
        throw std::logic_error("linkage differs from exhaustive interface partitions");
    return result;
}

int main() {
    Topology complete={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    int trials=0;
    for (int i=0;i<64;++i) for (int j=0;j<64;++j) {
        Topology red,blue;
        for (int e=0;e<6;++e) {
            if (i>>e&1) red.push_back(complete[e]);
            if (j>>e&1) blue.push_back(complete[e]);
        }
        if (!reachable(4,red,0,1,0) || !reachable(4,blue,2,3,0)) continue;
        for (int selected=0;selected<16;++selected) {verify(4,red,blue,selected,0,1,2,3);++trials;}
    }
    // Horizontal source paths versus vertical ones in a grid with uncoupled layers.
    for (int side:{2,3}) {
        Topology red,blue;int sites=side*side;
        for (int row=0;row<side;++row) {
            red.emplace_back(sites,row*side);red.emplace_back(row*side+side-1,sites+1);
            blue.emplace_back(sites+2,row);blue.emplace_back((side-1)*side+row,sites+3);
            for (int col=1;col<side;++col) {
                red.emplace_back(row*side+col-1,row*side+col);
                blue.emplace_back((col-1)*side+row,col*side+row);
            }
        }
        auto q=verify(sites+4,red,blue,(1<<sites)-1,sites,sites+1,sites+2,sites+3);
        if (!q.forced || q.singleton || q.binary!=(side==2)) throw std::logic_error("incorrect row-column obstruction");
    }
    std::cout<<trials<<" exact interface partitions tested on graph pairs, with two- and three-lane obstructions\n";
}
