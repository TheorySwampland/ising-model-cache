// Freeze two native magnetic components, then sample two ordinary Ising copies on the free complement.
#include "current_contact.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

struct Frontier {int vertex,red,blue; double a,b;};
class Puncture {
    const Lattice& g;
    double even_open;
    std::vector<unsigned char> native;
    std::vector<std::array<int,2>> count;
public:
    std::vector<int> allowed;
    std::vector<Frontier> frontier;
    double diagonal_a=0,diagonal_b=0;
    Puncture(const Lattice& grid,double t):g(grid),even_open(t*t),native(g.point.size()),count(g.point.size()) {}

    // 0 shared native vertex, 1 adjacent, 2 shared exterior neighbor, 3 farther apart.
    int set(const Contacts& s,int shared) {
        diagonal_a=diagonal_b=0; frontier.clear(); allowed.clear();
        if (shared) return 0;
        std::fill(native.begin(),native.end(),0);
        for (int v : s.red_sites) native[v]=1;
        for (int v : s.blue_sites) native[v]=2;
        std::fill(count.begin(),count.end(),std::array<int,2>{});
        for (int side=0;side<2;++side) {
            const auto& sites=side ? s.blue_sites : s.red_sites;
            for (int v : sites) for (int e : g.adj[v]) if (e>=0) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (!native[u]) ++count[u][side];
                else if (native[u]!=side+1) return 1;
            }
        }
        int state=3;
        double norm_a=0,norm_b=0;
        for (size_t i=0;i<count.size();++i) {
            int a=count[i][0],b=count[i][1];
            if (!a && !b) continue;
            frontier.push_back({static_cast<int>(i),a,b,double(a),double(b)});
            norm_a+=a*a; norm_b+=b*b;
            if (a && b) state=2;
        }
        if (!norm_a || !norm_b) throw std::logic_error("empty terminal boundary in a free cube");
        for (auto& f : frontier) {
            f.a/=std::sqrt(norm_a); f.b/=std::sqrt(norm_b);
            if (f.red) diagonal_a+=f.a*f.a*(1/(-std::expm1(f.red*std::log1p(-even_open)))-1);
            if (f.blue) diagonal_b+=f.b*f.b*(1/(-std::expm1(f.blue*std::log1p(-even_open)))-1);
        }
        for (size_t i=0;i<g.edge.size();++i) {
            Edge e=g.edge[i];
            if (!native[e.a] && !native[e.b]) allowed.push_back(static_cast<int>(i));
        }
        return state;
    }
};

void sweep(FKSampler& f,const std::vector<int>& allowed,bool keep) {
    f.d.clear(); f.forest.clear(); f.chord.clear();
    for (int i : allowed) {
        Edge e=f.g.edge[i];
        if (f.spin[e.a]!=f.spin[e.b] || f.rng.unit()>=f.p) continue;
        bool tree=f.d.join(e.a,e.b);
        if (keep) (tree ? f.forest : f.chord).push_back(i);
    }
    for (size_t i=0;i<f.spin.size();++i) if (f.d.p[i]<0) f.color[i]=f.rng.bit();
    for (size_t i=0;i<f.spin.size();++i) f.spin[i]=f.color[f.d.root(static_cast<int>(i))];
}

class ClusterRead {
    std::vector<std::array<double,2>> sums;
    std::vector<int> used;
    void collect(DSU& partition,const std::vector<Frontier>& frontier,bool integer) {
        for (int v : used) sums[v]={0,0};
        used.clear();
        for (auto f : frontier) {
            int v=partition.root(f.vertex);
            auto& mass=sums[v];
            if (mass[0]==0 && mass[1]==0) used.push_back(v);
            mass[0]+=integer ? f.red : f.a;
            mass[1]+=integer ? f.blue : f.b;
        }
    }
public:
    explicit ClusterRead(size_t n):sums(n) {}
    struct Magnetic {double xy=0,xx=0,yy=0;};
    Magnetic magnetic(DSU& partition,const std::vector<Frontier>& frontier) {
        collect(partition,frontier,false);
        Magnetic m;
        for (int v : used) {
            auto [a,b]=sums[v]; m.xy+=a*b; m.xx+=a*a; m.yy+=b*b;
        }
        return m;
    }
    std::array<double,2> vacuum(DSU& partition,const std::vector<Frontier>& frontier,double even_open) {
        collect(partition,frontier,true);
        double miss=1; bool crossing=false;
        for (int v : used) {
            auto [a,b]=sums[v]; if (!a || !b) continue;
            crossing=true;
            miss*=1-std::expm1(a*std::log1p(-even_open))*std::expm1(b*std::log1p(-even_open));
        }
        return {double(crossing),1-miss};
    }
};

int main(int argc,char** argv) {
    if (argc!=9 && argc!=10) {
        std::cerr<<"usage: punctured_angle R half beta domains outer_burn inner_burn inner_samples seed [lag]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),domains=std::stoi(argv[4]),burn=std::stoi(argv[5]);
    int inner_burn=std::stoi(argv[6]),samples=std::stoi(argv[7]),lag=argc==10 ? std::stoi(argv[9]) : r;
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    std::uint64_t seed=std::stoull(argv[8]);
    if (r<4 || h<1 || h>70 || domains<1 || burn<1 || inner_burn<1 || samples<1 || lag<1 ||
        lag>2*h || !(beta>0) || !std::isfinite(beta)) return 2;
    Lattice g(h,0,0);
    int lo=-lag/2,hi=lo+lag;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    RNG seeds(seed);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    FKSampler first(g,beta,seeds.rng()),second(g,beta,seeds.rng());
    RNG even(seeds.rng());
    Puncture hole(g,t); ClusterRead read(g.point.size()); Contacts native(g);
    for (int i=0;i<burn;++i) {red.sweep(); blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta lag seed domain burn samples state red blue xy var_product "
             <<"thinned_product crossing thinned_crossing xy_start_difference\n";
    for (int i=0;i<domains;++i) {
        for (int j=0;j<18;++j) {red.sweep(); blue.sweep();}
        const auto& one=red.cross_record();
        const auto& two=blue.cross_record();
        int shared=native.native_count(one,two,true);
        int state=hole.set(native,shared);
        std::array<double,6> result{};
        if (state>=2) {
            std::fill(first.spin.begin(),first.spin.end(),1);
            for (auto& s : second.spin) s=second.rng.bit();
            for (int j=0;j<inner_burn;++j) {sweep(first,hole.allowed,false); sweep(second,hole.allowed,false);}
            for (int j=0;j<samples;++j) {
                for (int k=0;k<2;++k) {sweep(first,hole.allowed,k==1); sweep(second,hole.allowed,k==1);}
                auto l=read.magnetic(first.d,hole.frontier),m=read.magnetic(second.d,hole.frontier);
                result[0]+=(l.xy+m.xy)/2;
                result[1]+=(l.xx*m.yy+m.xx*l.yy)/2;
                result[2]+=((l.xx+hole.diagonal_a)*(m.yy+hole.diagonal_b)+
                            (m.xx+hole.diagonal_a)*(l.yy+hole.diagonal_b))/2;
                result[5]+=l.xy-m.xy;
                auto p=first.parity(0,0),q=second.parity(0,0);
                first.d.clear();
                for (int e : hole.allowed) if (p.odd[e] || q.odd[e] || even.unit()<t*t) {
                    Edge link=g.edge[e]; first.d.join(link.a,link.b);
                }
                auto v=read.vacuum(first.d,hole.frontier,t*t);
                if (state==2 && !v[0]) throw std::logic_error("shared boundary point lost");
                result[3]+=v[0]; result[4]+=v[1];
            }
        }
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<seed<<' '<<i<<' '<<inner_burn<<' '<<samples
                 <<' '<<state<<' '<<native.red_sites.size()<<' '<<native.blue_sites.size();
        for (double value : result) std::cout<<' '<<value/samples;
        std::cout<<'\n';
    }
}
