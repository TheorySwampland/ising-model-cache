// Periodic, zero-field Ising samples. The output is a spin bit field after every requested SW stride.
#define main archived_activity_main
#include "activity-bilayer-probe.cpp"
#undef main
#include <fstream>
#include <cstdint>
#include <string>

namespace ghost_window {
struct Torus {
    int length, size;
    std::vector<std::array<int,6>> neighbors;
    std::array<std::vector<int>,2> order;
    std::vector<Edge> edges;
    explicit Torus(int l):length(l),size(l*l*l),neighbors(size){
        if(l<4||l%2)throw std::invalid_argument("even torus side >=4");
        for(int x=0;x<l;++x)for(int y=0;y<l;++y)for(int z=0;z<l;++z){
            int i=(x*l+y)*l+z;order[(x+y+z)%2].push_back(i);
            auto id=[&](int a,int b,int c){return ((a+l)%l*l+(b+l)%l)*l+(c+l)%l;};
            neighbors[i]={id(x-1,y,z),id(x+1,y,z),id(x,y-1,z),id(x,y+1,z),id(x,y,z-1),id(x,y,z+1)};
            for(int d:{1,3,5})edges.push_back({i,neighbors[i][d]});
        }
    }
};
struct Chain {
    const Torus& g; DSU ds; Random rng; U64 bond;
    std::vector<unsigned char> spin,color;
    int depth=0,work_sweeps=0;
    Chain(const Torus& grid,int replicate,U64 campaign):g(grid),ds(g.size),rng(key(replicate,campaign,0xb1e2dd9b78cdf612ULL,g.length)),
        bond(threshold(-std::expm1(-2.L*beta))),spin(g.size),color(g.size){
        std::array<U64,7> rule{};
        for(int k=0;k<=6;++k)rule[k]=threshold(1/(1+std::exp(-2.L*beta*(2*k-6))));
        U64 seed=key(replicate,campaign,0x70219ed5cb8a634fULL,g.length);
        int span=std::max(8,g.length*g.length/16);
        for(int blocks=1;;blocks*=2){
            std::fill(spin.begin(),spin.end(),16);
            for(int b=-blocks;b<0;++b){
                Random u(mix(seed^mix(static_cast<U64>(static_cast<int64_t>(b)))));
                for(int t=0;t<span;++t)for(auto const& sites:g.order)for(int i:sites){
                    auto nb=g.neighbors[i];
                    int h=spin[nb[0]]+spin[nb[1]]+spin[nb[2]]+spin[nb[3]]+spin[nb[4]]+spin[nb[5]];
                    U64 draw=u.next();spin[i]=(draw<rule[h&7])+16*(draw<rule[h>>4]);
                }
            }
            work_sweeps+=blocks*span;
            bool same=std::none_of(spin.begin(),spin.end(),[](auto x){return (x&1)!=(x>>4);});
            if(same){depth=blocks*span;for(auto& s:spin)s&=1;break;}
            if(blocks>=32768)throw std::runtime_error("unusually long CFTP history");
        }
    }
    static U64 key(int rep,U64 seed,U64 domain,int l){
        return mix(seed^domain^mix(U64(l)+0x92b70b910ULL)^mix(U64(rep)+0xc4a099a70ULL));
    }
    void sweep(){
        ds.clear();
        for(auto [i,j]:g.edges)if(spin[i]==spin[j]&&rng.next()<bond)ds.join(i,j);
        for(int i=0;i<g.size;++i)if(ds.p[i]<0)color[i]=rng.next()>>63;
        for(int i=0;i<g.size;++i)spin[i]=color[ds.root(i)];
    }
};
}
int main(int argc,char**argv){try{
    if(argc!=7)throw std::invalid_argument("side replicate campaign draws stride output");
    int side=std::stoi(argv[1]),rep=std::stoi(argv[2]),draws=std::stoi(argv[4]),stride=std::stoi(argv[5]);
    U64 seed=std::stoull(argv[3]);double begin=double(std::clock())/CLOCKS_PER_SEC;
    ghost_window::Torus torus(side);ghost_window::Chain chain(torus,rep,seed);
    double prepare=double(std::clock())/CLOCKS_PER_SEC-begin;
    std::ofstream out(argv[6],std::ios::binary);
    std::vector<unsigned char> bits((torus.size+7)/8);
    for(int t=0;t<draws;++t){
        for(int it=0;it<stride;++it)chain.sweep();
        std::fill(bits.begin(),bits.end(),0);for(int i=0;i<torus.size;++i)bits[i>>3]|=chain.spin[i]<<(i&7);
        out.write(reinterpret_cast<const char*>(bits.data()),bits.size());
    }
    if(!out)throw std::runtime_error("spin record write failed");
    std::cout<<std::setprecision(12)<<chain.depth<<','<<chain.work_sweeps<<','<<prepare<<','<<(double(std::clock())/CLOCKS_PER_SEC-begin)<<'\n';
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
