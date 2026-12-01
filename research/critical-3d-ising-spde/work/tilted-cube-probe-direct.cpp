// Swendsen--Wang with exact Poisson thinning of the ferromagnetic added edges.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <ctime>
#include <fstream>
#include <string>

namespace {
using U64 = std::uint64_t;
constexpr double beta = .221654626;
U64 mix(U64 x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
template<class T> void read(std::ifstream& f, std::vector<T>& v) {
    f.read(reinterpret_cast<char*>(v.data()), v.size()*sizeof(T));
    if (!f) throw std::runtime_error("incomplete kernel data");
}
double probability(double h) { return .5 + .5 * std::tanh(h); }

struct Model {
    int L, n, m, padded;
    std::vector<int> at, slot, coordinates;
    std::vector<Edge> nn;
    std::vector<double> a, cdf, kernel;
    std::vector<std::array<double,13>> lower, upper;
    std::array<double,13> plain{};
    double sum_a = 0, envelope = 0;
    explicit Model(const char* filename) {
        std::ifstream f(filename, std::ios::binary);
        std::vector<int> header(2);
        read(f, header);
        L=header[0]; m=header[1]; n=L*L*L; padded=L+2;
        at.resize(m); a.resize(m); kernel.resize(std::size_t(m)*m);
        read(f,at); read(f,a); read(f,kernel);
        slot.assign(n,-1); coordinates.resize(n);
        for (int i=0;i<m;i++) {
            if (at[i]<0 || at[i]>=n || slot[at[i]]>=0 || !(a[i]>0)) throw std::runtime_error("invalid active support");
            slot[at[i]]=i; sum_a+=a[i]; cdf.push_back(sum_a);
        }
        lower.resize(m); upper.resize(m);
        for (int i=0;i<m;i++) {
            double radius=0;
            for (int j=0;j<m;j++) if (i!=j) {
                double b=kernel[std::size_t(i)*m+j];
                if (!(b>=0) || !std::isfinite(b)) throw std::runtime_error("negative or nonfinite induced edge");
                envelope=std::max(envelope,b); radius+=a[i]*a[j]*b;
            }
            for (int v=-6;v<=6;v++) {
                lower[i][v+6]=probability(beta*v-radius);
                upper[i][v+6]=probability(beta*v+radius);
                plain[v+6]=probability(beta*v);
            }
        }
        for (int x=0;x<L;x++) for(int y=0;y<L;y++) for(int z=0;z<L;z++) {
            int k=(x*L+y)*L+z; coordinates[k]=((x+1)*padded+y+1)*padded+z+1;
            if(x+1<L) nn.push_back({k,k+L*L});
            if(y+1<L) nn.push_back({k,k+L});
            if(z+1<L) nn.push_back({k,k+1});
        }
    }
    int endpoint(RNG& rng) const {
        auto it=std::upper_bound(cdf.begin(),cdf.end(),rng.unit()*sum_a);
        return std::min(m-1,int(it-cdf.begin()));
    }
    int updated(int site, int i, double uniform, const std::vector<std::int8_t>& conf) const {
        int p=coordinates[site], t=padded;
        int h=conf[p-1]+conf[p+1]+conf[p-t]+conf[p+t]+conf[p-t*t]+conf[p+t*t];
        if(i<0) return uniform<plain[h+6] ? 1 : -1;
        if(uniform<lower[i][h+6]) return 1;
        if(uniform>=upper[i][h+6]) return -1;
        double added=0;
        for(int j=0;j<m;j++) if(i!=j) added+=a[j]*kernel[std::size_t(i)*m+j]*conf[coordinates[at[j]]];
        return uniform<probability(beta*h+a[i]*added) ? 1 : -1;
    }
};

struct Chain {
    const Model& g;
    RNG rng;
    DSU ds;
    std::vector<std::uint8_t> spin,color;
    std::poisson_distribution<int> events;
    double bond=-std::expm1(-2*beta);
    U64 proposals=0, compatible=0;
    Chain(const Model& graph,U64 seed):g(graph),rng(seed),ds(g.n),spin(g.n),color(g.n),
      events(std::max(1e-20,graph.sum_a*graph.sum_a*graph.envelope)) {}
    int exact(U64 seed,int cap) {
        constexpr int block=8;
        const int p=g.padded;
        std::vector<std::int8_t> lo(p*p*p),hi(p*p*p);
        for(int blocks=1;block*blocks<=cap;blocks*=2) {
            for(int k:g.coordinates) {lo[k]=-1;hi[k]=1;}
            for(int b=-blocks;b<0;b++) {
                RNG noise(mix(seed^mix(static_cast<U64>(static_cast<std::int64_t>(b)))));
                for(int s=0;s<block;s++) for(int k=0;k<g.n;k++) {
                    double u=noise.unit();
                    int i=g.slot[k],v=g.coordinates[k];
                    lo[v]=g.updated(k,i,u,lo); hi[v]=g.updated(k,i,u,hi);
                    if(lo[v]>hi[v]) throw std::runtime_error("monotone update lost ordering");
                }
            }
            bool same=true;
            for(int k:g.coordinates) if(lo[k]!=hi[k]) {same=false;break;}
            if(same) {
                for(int k=0;k<g.n;k++) spin[k]=lo[g.coordinates[k]]>0;
                return block*blocks;
            }
        }
        return -1;
    }
    void sweep() {
        ds.clear();
        for(auto [i,j]:g.nn) if(spin[i]==spin[j] && rng.unit()<bond) ds.join(i,j);
        int count=g.envelope==0?0:events(rng.rng);
        proposals+=count;
        for(int k=0;k<count;k++) {
            int i=g.endpoint(rng),j=g.endpoint(rng);
            if(i!=j && spin[g.at[i]]==spin[g.at[j]] && rng.unit()*g.envelope<g.kernel[std::size_t(i)*g.m+j]) {
                ds.join(g.at[i],g.at[j]); compatible++;
            }
        }
        for(int i=0;i<g.n;i++) if(ds.p[i]<0) color[i]=rng.bit();
        for(int i=0;i<g.n;i++) spin[i]=color[ds.root(i)];
    }
    void save(std::ostream& out) const {
        std::vector<std::uint8_t> bits((g.m+7)/8);
        for(int i=0;i<g.m;i++) bits[i/8]|=spin[g.at[i]]<<(i%8);
        std::int32_t mag=2*std::accumulate(spin.begin(),spin.end(),0)-g.n;
        out.write(reinterpret_cast<const char*>(bits.data()),bits.size());
        out.write(reinterpret_cast<const char*>(&mag),sizeof(mag));
    }
};
}

int main(int argc,char** argv) {try {
    if(argc!=10) throw std::runtime_error("kernel outfile start cap reps burn draws stride seed");
    Model model(argv[1]); std::ofstream out(argv[2],std::ios::binary);
    std::string start=argv[3];
    int cap=std::stoi(argv[4]), reps=std::stoi(argv[5]), burn=std::stoi(argv[6]);
    int draws=std::stoi(argv[7]),stride=std::stoi(argv[8]); U64 campaign=std::stoull(argv[9]);
    if(start!="exact" && start!="mixed") throw std::runtime_error("unknown start");
    std::cout<<"chain,start,depth,prepare_cpu,run_cpu,proposals,compatible\n";
    for(int r=0;r<reps;r++) {
        U64 id=mix(campaign^mix(r));
        Chain chain(model,mix(id^0x55707374ULL));
        auto begin=std::clock();
        std::string mode=start=="exact"?"exact":r%2?"aligned":"fair";
        int depth=0;
        if(mode=="exact") depth=chain.exact(mix(id^0x43667470ULL),cap);
        else if(mode=="aligned") std::fill(chain.spin.begin(),chain.spin.end(),1);
        else for(auto& s:chain.spin) s=chain.rng.bit();
        double pre=double(std::clock()-begin)/CLOCKS_PER_SEC;
        if(depth<0) {
            std::cout<<r<<",capped,-1,"<<pre<<",0,0,0\n";
            return 3;
        }
        begin=std::clock();
        for(int s=0;s<burn;s++) chain.sweep();
        for(int t=0;t<draws;t++) {for(int s=0;s<stride;s++) chain.sweep(); chain.save(out);}
        std::cout<<r<<','<<mode<<','<<depth<<','<<std::setprecision(9)<<pre<<','
                 <<double(std::clock()-begin)/CLOCKS_PER_SEC<<','<<chain.proposals<<','<<chain.compatible<<'\n';
    }
    if(!out) throw std::runtime_error("spin write failure");
}catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 2;}}
