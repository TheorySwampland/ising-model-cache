// Single-thread spin/FK bridge sampler. Build from the research unit with -O3 -std=c++17.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <string>

namespace {
using U64=uint64_t;
constexpr double beta=.221654626;
U64 mix(U64 x) {
    x+=0x9e3779b97f4a7c15ULL; x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
struct Random {
    U64 a,b;
    explicit Random(U64 seed):a(mix(seed)),b(mix(a)){}
    static U64 rot(U64 x,int k){return (x<<k)|(x>>(64-k));}
    U64 next(){U64 x=a,y=b,v=rot(x+y,17)+x;y^=x;a=rot(x,49)^y^(y<<21);b=rot(y,28);return v;}
};
struct Box {
    int L,N;
    std::vector<Edge> edge;
    explicit Box(int l):L(l),N(l*l*l){
        for(int x=0;x<L;++x)for(int y=0;y<L;++y)for(int z=0;z<L;++z){
            int i=(x*L+y)*L+z;
            if(x+1<L)edge.push_back({i,i+L*L});
            if(y+1<L)edge.push_back({i,i+L});
            if(z+1<L)edge.push_back({i,i+1});
        }
    }
};
// Native little-endian int32 energy,magnetization,open bonds, largest cluster; float64 sums c^2 and c^4.
struct Row {int32_t energy,magnetization,bonds,largest;double s2,s4;};
static_assert(sizeof(Row)==32);
struct Sampler {
    const Box& box;
    DSU ds;
    std::vector<unsigned char> spin,color;
    Random rng;
    U64 bond;
    Sampler(const Box& g,double j,U64 seed,bool ordered):box(g),ds(g.N),spin(g.N),color(g.N),rng(seed),
        bond(static_cast<U64>(std::ldexp(-std::expm1(-2.L*j),64))){
        for(auto& s:spin)s=ordered?1:rng.next()>>63;
    }
    Row sweep(bool keep){
        ds.clear();int equal=0,k=0;
        for(const auto [a,b]:box.edge)if(spin[a]==spin[b]){
            ++equal;
            if(rng.next()<bond){ds.join(a,b);++k;}
        }
        Row z{2*equal-int(box.edge.size()),0,k,0,0.,0.};
        if(keep){
            for(int i=0;i<box.N;++i){
                int c=-ds.p[i];
                if(c>0){color[i]=rng.next()>>63;double cc=double(c)*c;z.s2+=cc;z.s4+=cc*cc;z.largest=std::max(z.largest,c);}
                z.magnetization+=2*spin[i]-1;
            }
        }else for(int i=0;i<box.N;++i)if(ds.p[i]<0)color[i]=rng.next()>>63;
        for(int i=0;i<box.N;++i)spin[i]=color[ds.root(i)];
        return z;
    }
};
void dos3(){
    // Exact spin-energy/magnetization DOS, resolving all 2^27 configurations by 3-layer transfer.
    constexpr int L=3,S=512,N=27,B=54;
    std::array<int,S> in,m;
    std::array<std::array<int,S>,S> between;
    for(int a=0;a<S;++a){
        in[a]=0;m[a]=2*__builtin_popcount(unsigned(a))-9;
        for(int i=0;i<9;++i)for(int u:{i%3==2?-1:i+1,i>=6?-1:i+3})
            if(u>=0)in[a]+=1-2*int(((a>>i)^(a>>u))&1);
        for(int b=0;b<S;++b)between[a][b]=9-2*__builtin_popcount(unsigned(a^b));
    }
    std::array<std::array<U64,2*N+1>,2*B+1> count{};
    for(int a=0;a<S;++a)for(int b=0;b<S;++b){
        auto en=in[a]+in[b]+between[a][b],mag=m[a]+m[b];
        for(int c=0;c<S;++c)++count[B+en+between[b][c]+in[c]][N+mag+m[c]];
    }
    std::cout<<"energy,magnetization,count\n";
    for(int e=-B;e<=B;++e)for(int mag=-N;mag<=N;++mag)
        if(auto n=count[e+B][mag+N])std::cout<<e<<','<<mag<<','<<n<<'\n';
}
}
int main(int argc,char** argv){try{
    if(argc==2&&std::string(argv[1])=="dos3"){dos3();return 0;}
    if(argc!=9)throw std::invalid_argument("L beta seed ordered burn keep binary_path chain_id");
    int l=std::stoi(argv[1]),burn=std::stoi(argv[5]),keep=std::stoi(argv[6]);
    std::string path=argv[7];auto start=std::clock();Box box(l);
    Sampler chain(box,std::stod(argv[2]),std::stoull(argv[3]),std::stoi(argv[4]));
    for(int n=0;n<burn;++n)chain.sweep(false);
    std::vector<Row> rows;rows.reserve(keep);
    for(int n=0;n<keep;++n)rows.push_back(chain.sweep(true));
    if(path!="-"){
        std::ofstream f(path,std::ios::binary);
        f.write(reinterpret_cast<const char*>(rows.data()),std::streamsize(rows.size()*sizeof(Row)));
        if(!f)throw std::runtime_error("write failure");
    }
    std::cout<<std::setprecision(12)<<l<<','<<argv[2]<<','<<argv[8]<<','<<argv[3]<<','<<argv[4]<<','<<burn<<','<<keep<<','
             <<double(std::clock()-start)/CLOCKS_PER_SEC<<'\n';
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
