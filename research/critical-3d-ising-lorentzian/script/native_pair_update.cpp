// Physical paired currents provide a posterior sample of the single four-source parity.
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include "magnetic_substrate.hpp"

class NativePaths {
    const Lattice& g;
    std::vector<int> seen,parent,queue;
    int stamp=0;
public:
    explicit NativePaths(const Lattice& grid):g(grid),seen(g.point.size()),parent(g.point.size()) {}
    template<class Open>
    void explore(int a,int stop,Open open) {
        ++stamp; queue={a}; seen[a]=stamp; parent[a]=-1;
        for (size_t j=0;j<queue.size() && (stop<0 || seen[stop]!=stamp);++j) {
            int v=queue[j];
            for (int e:g.adj[v]) if (e>=0) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (seen[u]==stamp || !open(e)) continue;
                seen[u]=stamp; parent[u]=e; queue.push_back(u);
            }
        }
    }
    std::vector<unsigned char> four_source(const Current& x,const Current& y,const Substrate& graph) {
        explore(y.a,y.b,[&](int e){return graph.support()[e];});
        if (seen[y.b]!=stamp) throw std::logic_error("missing blue source path");
        auto result=x.odd;
        for (int v=y.b;v!=y.a;) {
            int e=parent[v]; result[e]^=1; v=g.edge[e].a^g.edge[e].b^v;
        }
        return result;
    }
    template<class Open>
    int pairing(const std::array<int,4>& marks,Open open) {
        explore(marks[0],-1,open);
        int count=0,label=-1;
        for (int j=1;j<4;++j) if (seen[marks[j]]==stamp) {++count; label=j;}
        if (count==3) return 0;
        if (count!=1) throw std::logic_error("wrong native four-source parity");
        return label;
    }
};

class FaceUpdate {
    std::vector<std::array<int,6>> which;
    std::vector<std::array<int,4>> faces;
    std::vector<int> visited;
    std::vector<unsigned char> flipped,balanced;
    std::array<double,5> rate;
    int stamp=0;
public:
    FaceUpdate(const Lattice& g,double t):which(g.edge.size()) {
        for (auto& row:which) row.fill(-1);
        for (int k=0;k<=4;++k) rate[k]=std::pow(t,4-k)/(std::pow(t,k)+std::pow(t,4-k));
        for (int v=0;v<static_cast<int>(g.point.size());++v) {
            auto p=g.point[v]; std::array<int,3> coord{p.x,p.y,p.z};
            int orientation=0;
            for (int d=0;d<3;++d) for (int f=d+1;f<3;++f,++orientation) {
                int first=g.adj[v][2*d],second=g.adj[v][2*f];
                if (first<0 || second<0) continue;
                int u=g.edge[first].a^g.edge[first].b^v,w=g.edge[second].a^g.edge[second].b^v;
                std::array<int,4> square{first,second,g.adj[u][2*f],g.adj[w][2*d]};
                int family=2*orientation+(coord[d]+coord[f]+2*g.half)%2;
                for (int e:square) {
                    if (e<0 || which[e][family]>=0) throw std::logic_error("plaquettes of one class overlap");
                    which[e][family]=static_cast<int>(faces.size());
                }
                faces.push_back(square);
            }
        }
        visited.resize(faces.size()); flipped.resize(faces.size()); balanced.resize(faces.size());
    }
    void start() {++stamp;}
    bool read(const std::vector<unsigned char>& base,int e,int family,bool only_balanced,RNG& rng) {
        int j=which[e][family];
        if (j<0) return base[e];
        if (visited[j]!=stamp) {
            int n=0; for (int f:faces[j]) n+=base[f];
            flipped[j]=rng.unit()<rate[n]; balanced[j]=n==2; visited[j]=stamp;
        }
        return bool(base[e])!=(flipped[j] && (!only_balanced || balanced[j]));
    }
};

int main(int argc,char** argv) {
    if (argc!=8) {std::cerr<<"usage: native_pair_update R half beta burn samples seed face_repeats\n"; return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta); int reps=std::stoi(argv[7]);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta)
            || burn<1 || samples<1 || reps<1) return 2;
    auto seed=std::stoull(argv[6]); RNG streams(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,streams.rng(),a,b,1,true),two(g,beta,streams.rng(),c,d,1,true);
    RNG fill(streams.rng()),update(streams.rng()),extra(streams.rng());
    FKSampler vacuum(g,beta,streams.rng());
    Substrate graph(g); NativePaths read(g); FaceUpdate face(g,t);
    for (int j=0;j<burn;++j) {one.sweep(); two.sweep(); vacuum.sweep(false);}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample repeats physical native_label "
             <<"vacuum_label odd_contact filled_contact full_escape full_swap balanced_escape balanced_swap\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {one.sweep(); two.sweep(); vacuum.sweep(j==3);}
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        bool physical=graph.sample_currents(x,y,t*t,fill);
        auto eta=read.four_source(x,y,graph);
        auto zeta=vacuum.parity(0,0);
        std::array<int,4> marks{x.a,x.b,y.a,y.b};
        int native=read.pairing(marks,[&](int e){return eta[e];});
        if (!physical && native!=1) throw std::logic_error("latent parity left the paired components");
        int changed=read.pairing(marks,[&](int e){return eta[e]!=zeta.odd[e];});
        bool odd=read.pairing(marks,[&](int e){return eta[e] || zeta.odd[e];})==0;
        bool filled=odd || read.pairing(marks,[&](int e){return eta[e] || zeta.odd[e] || extra.unit()<t*t;})==0;
        if ((native==0 || changed==0 || changed!=native) && !odd)
            throw std::logic_error("pair switching without odd-union contact");
        std::array<int,4> stats{};
        if (native) for (int rep=0;rep<reps;++rep) for (int family=0;family<6;++family) {
            face.start();
            int full=read.pairing(marks,[&](int e){return face.read(eta,e,family,false,update);});
            int thin=read.pairing(marks,[&](int e){return face.read(eta,e,family,true,update);});
            stats[0]+=native!=full; stats[1]+=full && native!=full;
            stats[2]+=native!=thin; stats[3]+=thin && native!=thin;
        }
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<reps<<' '<<physical<<' '
                 <<native<<' '<<changed<<' '<<odd<<' '<<filled;
        for (int value:stats) std::cout<<' '<<double(value)/(6*reps);
        std::cout<<'\n';
    }
}
