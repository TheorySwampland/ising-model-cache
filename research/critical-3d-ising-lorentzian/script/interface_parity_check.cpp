#include "interface_site_access.hpp"
#include <set>

using namespace magnetic_labels;
using EdgeList=ContactProjection::EdgeList;

static int as_int(const std::vector<unsigned char>& bits) {
    int mask=0;
    for (int j=0;j<static_cast<int>(bits.size());++j) if (bits[j]) mask|=1<<j;
    return mask;
}
static std::set<int> words(const LabelCode& code) {
    std::set<int> solutions{as_int(code.active)};
    for (const auto& row:code.modes) {
        int mask=0;for (int j=0;j<static_cast<int>(code.active.size());++j) if (bit(row,j)) mask|=1<<j;
        auto previous=solutions;for (int x:previous) solutions.insert(x^mask);
    }
    return solutions;
}
static std::vector<unsigned char> bits_of(int mask,int n) {
    std::vector<unsigned char> v(n);for (int j=0;j<n;++j) v[j]=(mask>>j)&1;return v;
}
static DSU components(int n,const EdgeList& edges,int mask) {
    DSU d(n);for (int e=0;e<static_cast<int>(edges.size());++e) if (mask>>e&1) d.join(edges[e].first,edges[e].second);
    return d;
}
static int boundary(const EdgeList& edges,int mask) {
    int answer=0;for (int e=0;e<static_cast<int>(edges.size());++e) if (mask>>e&1)
        answer^=(1<<edges[e].first)^(1<<edges[e].second);
    return answer;
}
static std::set<int> edge_labels(const ContactProjection& q,int odd) {
    auto available=components(q.vertices,q.edges,odd);int root=available.root(q.a);
    std::set<int> out;
    for (int chosen=odd;;chosen=(chosen-1)&odd) {
        bool ok=boundary(q.edges,chosen)==((1<<q.a)^(1<<q.b));int mask=0;
        for (int v=0;v<q.vertices && ok;++v) {
            int touching=0;
            for (int e=0;e<static_cast<int>(q.edges.size());++e)
                if ((odd>>e&1) && (q.edges[e].first==v || q.edges[e].second==v)) touching|=1<<e;
            if ((chosen&touching) && available.root(v)!=root) ok=false;
            if (q.solid[v] && (chosen&touching) && (chosen&touching)!=touching) ok=false;
            if ((v==q.a || v==q.b) && (chosen&touching)!=touching) ok=false;
            if (v<q.sites && (chosen&touching)) mask|=1<<v;
        }
        if (ok) out.insert(mask);
        if (!chosen) break;
    }
    return out;
}
static int test_graph(int n,const EdgeList& edges) {
    int m=static_cast<int>(edges.size());auto connected=components(n,edges,(1<<m)-1);
    if (-connected.p[connected.root(0)]!=n) return 0;
    std::vector<int> parities;
    for (int mask=0;mask<(1<<m);++mask) if (boundary(edges,mask)==3) parities.push_back(mask);
    int checks=0;
    for (int selected=0;selected<(1<<n);++selected) {
        int width=0;std::vector<int> index(n,-1);
        for (int v=0;v<n;++v) if (selected>>v&1) index[v]=width++;
        for (int collar:{-1,0,1,n}) for (bool blocks:{false,true}) {
            auto q=blocks ? block_projection(edges,index,width,0,1,collar) : ContactProjection(edges,index,width,0,1,collar);
            bool some_paid=false;
            std::vector<int> counts(1<<q.edges.size());
            for (int mask:parities) {
                auto projected=q.project(bits_of(mask,m));int id=as_int(projected);++counts[id];
                auto c=possible_labels(q,projected);auto valid=words(c);
                auto direct=components(n,edges,mask);int truth=0;
                for (int v=0;v<n;++v) if (index[v]>=0 && direct.root(v)==direct.root(0)) truth|=1<<index[v];
                if (!valid.count(truth & as_int(c.active)) || (collar==n && (valid.size()!=1 || !valid.count(truth)))) throw std::logic_error("lost physical source labels");
                if (width==1 && !valid.count(0)) some_paid=true;
                if (counts[id]==1 && valid!=edge_labels(q,id)) throw std::logic_error("incorrect unresolved port labels");
                ++checks;
            }
            if (width==1 && mixed_arms(q)!=some_paid) throw std::logic_error("invalid mixed-cut characterization");
            std::set<int> regenerated;
            for (int mask=0;mask<(1<<q.chords.size());++mask) {
                int j=0;auto projected=q.draw([&](){return (mask>>j++)&1;});regenerated.insert(as_int(projected));
            }
            for (int i=0;i<static_cast<int>(counts.size());++i) {
                bool accepts=boundary(q.edges,i)==((1<<q.a)^(1<<q.b));
                if ((counts[i]>0)!=accepts || bool(regenerated.count(i))!=accepts ||
                    (accepts && counts[i]*regenerated.size()!=parities.size()))
                    throw std::logic_error("nonuniform projection of magnetic parity");
            }
        }
    }
    return checks;
}
static LabelCode random_code(int n,RNG& rng) {
    LabelCode code;code.active.resize(n);
    for (auto& x:code.active) x=rng.unit()<.9;
    int k=static_cast<int>(rng.rng()%static_cast<unsigned>(n+1));
    for (int i=0;i<k;++i) {
        Bits row=blank(n);for (int j=0;j<n;++j) if (code.active[j] && rng.bit()) flip(row,j);
        code.modes.push_back(row);
    }
    return code;
}
int main() {
    EdgeList k4={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    int checks=0;
    for (int mask=0;mask<64;++mask) {
        EdgeList e;for (int j=0;j<6;++j) if (mask>>j&1) e.push_back(k4[j]);checks+=test_graph(4,e);
    }
    checks+=test_graph(6,{{0,2},{2,3},{3,4},{4,2},{3,5},{5,4},{4,1},{1,5}});
    checks+=test_graph(7,{{0,2},{0,3},{2,4},{3,4},{2,5},{4,5},{3,6},{5,6},{5,1},{6,1}});
    RNG rng(72219);int collective=0,only_nonlinear=0;
    for (int i=0;i<4000;++i) {
        int n=3+static_cast<int>(rng.rng()%5);auto red=random_code(n,rng),blue=random_code(n,rng);
        auto r=words(red),b=words(blue);std::set<int> products;
        for (int x:r) for (int y:b) products.insert(x&y);
        int all=(1<<n)-1;bool odd=false;
        for (int x:products) all&=x;
        for (int w=1;w<(1<<n) && !odd;++w) odd=std::all_of(products.begin(),products.end(),[&](int x){return __builtin_parity(w&x);});
        auto q=contact(red,blue);
        if (q.single!=bool(all) || q.odd!=odd || q.forced!=!products.count(0)) throw std::logic_error("incorrect joint label certificate");
        collective+=q.odd && !q.single;only_nonlinear+=q.forced && !q.odd;
    }
    LabelCode rows,cols;rows.active.assign(9,1);cols.active=rows.active;
    for (int j=0;j<2;++j) {
        Bits x=blank(9),y=blank(9);
        for (int k=0;k<3;++k) {flip(x,3*j+k);flip(x,6+k);flip(y,3*k+j);flip(y,3*k+2);}
        rows.modes.push_back(x);cols.modes.push_back(y);
    }
    auto grid=contact(rows,cols);
    if (grid.single || !grid.odd || !grid.forced) throw std::logic_error("missing odd grid crossing");
    // Two machine words are needed for the last interface point.
    LabelCode long_code;long_code.active.assign(75,1);
    for (int j=0;j<74;++j) {Bits mode=blank(75);flip(mode,j);long_code.modes.push_back(mode);}
    if (!contact(long_code,long_code).single) throw std::logic_error("lost high-order interface bit");
    std::cout<<checks<<" magnetic projection records, 4000 joint affine codes ("<<collective
             <<" collective odd-only and "<<only_nonlinear<<" non-linear obstructions), nine-site grid verified\n";
}
