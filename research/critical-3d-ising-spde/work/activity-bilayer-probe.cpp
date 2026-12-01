// Zero-field FK moments of the activity tilt. A column heat-bath CFTP supplies the stationary start.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <chrono>
#include <ctime>
#include <string>
#include <sys/resource.h>

namespace {
using U64=uint64_t;
constexpr double beta=.221654626;
U64 mix(U64 x) { x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31); }
struct Random {
    U64 a,b;
    explicit Random(U64 seed):a(mix(seed)),b(mix(a)){}
    static U64 rot(U64 u,int k){return (u<<k)|(u>>(64-k));}
    U64 next(){U64 x=a,y=b,result=rot(x+y,17)+x;y^=x;a=rot(x,49)^y^(y<<21);b=rot(y,28);return result;}
};
U64 threshold(long double p){return static_cast<U64>(std::ldexp(p,64));}
struct Vertex {int u,degree;};
struct Window {int r;std::vector<int> anchors;};
struct Graph {
    int R,L,V,P,P2,volume;std::vector<Edge> edge;std::array<std::vector<Vertex>,2> parity;
    std::vector<int> flat,wall;std::vector<Window> windows;
    int id(int x,int y,int z)const{return (x*L+y)*L+z;}
    explicit Graph(int r):R(r),L(r==0?2:2*r+1),V(L*L*L),P(L+2),P2(P*P),volume(P*P*P),flat(V){
        for(int x=0;x<L;++x)for(int y=0;y<L;++y)for(int z=0;z<L;++z){
            int i=id(x,y,z),u=((x+1)*P+y+1)*P+z+1;
            const int deg=(x>0)+(y>0)+(z>0)+(x+1<L)+(y+1<L)+(z+1<L);
            flat[i]=u;parity[(x+y+z)&1].push_back({u,deg});
            if(deg<6)wall.push_back(i);
            if(x+1<L)edge.push_back({i,i+L*L});
            if(y+1<L)edge.push_back({i,i+L});
            if(z+1<L)edge.push_back({i,i+1});
        }
        for(int off:{4,8,12,16,24,32})if(r>=off){
            Window w{off,{}};int d=(r-off)/2;
            if(!d)w.anchors={id(r,r,r)};
            else for(int x:{r-d,r,r+d})for(int y:{r-d,r,r+d})for(int z:{r-d,r,r+d})w.anchors.push_back(id(x,y,z));
            windows.push_back(std::move(w));
        }
    }
};
struct Column {U64 a,b[2];};
struct Law {
    const bool bilayer,wired;double x,gamma,J;U64 bond,vertical;
    std::array<U64,13> single{};std::array<std::array<Column,13>,13> pair{};
    Law(std::string mode,double value):bilayer(mode=="bilayer"),wired(mode=="wired"),x(value),gamma(bilayer?std::tanh(x):0),J(mode=="cool"?beta-x:beta),
        bond(threshold(-std::expm1(bilayer?-J:-2*J))),vertical(bilayer?threshold(1.L-gamma):0){
        if((mode!="base"&&mode!="cool"&&!wired&&!bilayer)||!(J>0)||x<0||(bilayer&&!(gamma>0&&gamma<1)))throw std::invalid_argument("invalid physical parameter");
        for(int n=-6;n<=6;++n){
            single[n+6]=threshold(1/(1+std::exp(-2.L*J*n)));
            if(!bilayer)continue;
            for(int k=-6;k<=6;++k){
                const long double e1=std::exp((long double)J*n),e2=std::exp((long double)J*k);
                // Marginal of the first endpoint and conditional of the second, with mismatch weight gamma.
                const long double odds=e1*(e2+gamma)/(1+gamma*e2);
                pair[n+6][k+6]={threshold(odds/(1+odds)),{threshold(gamma*e2/(1+gamma*e2)),threshold(e2/(e2+gamma))}};
            }
        }
    }
};
struct Simulation {
    const Graph& g;const Law& law;std::vector<unsigned char> s,color;DSU ds;
    std::vector<int> n0,n1,root0;Random driving;int center;
    std::vector<int> products;std::vector<double> local_rates;
    Simulation(const Graph& graph,const Law& model,U64 seed):g(graph),law(model),s(g.V*(1+law.bilayer)),color(s.size()),ds(s.size()),
        n0(s.size()),n1(s.size()),root0(g.V),driving(seed),center(g.id(g.L/2,g.L/2,g.L/2)){}
    int initialize(U64 seed,std::string init){
        if(init!="exact"){Random u(seed);for(auto& a:s)a=init=="hot"?(u.next()>>63):1;
            if(law.wired)for(int i:g.wall)s[i]=1;return 0;}
        std::vector<uint16_t> cfg(g.volume);
        int block=std::max(2,g.L*g.L/32),nb=1;
        for(;;){
            for(auto u:g.flat)cfg[u]=law.bilayer?0x1010:0x10;
            if(law.wired)for(int i:g.wall)cfg[g.flat[i]]=0x11;
            for(int b=-nb;b<0;++b){
                Random rand(mix(seed^mix(static_cast<U64>(int64_t(b)))));
                for(int it=0;it<block;++it)for(const auto& sites:g.parity)for(auto [u,deg]:sites){
                    if(law.wired&&deg<6)continue;
                    unsigned h=cfg[u-1]+cfg[u+1]+cfg[u-g.P]+cfg[u+g.P]+cfg[u-g.P2]+cfg[u+g.P2];const int shift=6-deg;
                    int lo=2*(h&7)+shift,hi=2*((h>>4)&7)+shift;U64 a=rand.next();
                    if(!law.bilayer){cfg[u]=(a<law.single[lo])+16*(a<law.single[hi]);continue;}
                    int k=2*((h>>8)&7)+shift,khi=2*((h>>12)&7)+shift;
                    auto& low=law.pair[lo][k];auto& upp=law.pair[hi][khi];U64 b2=rand.next();
                    int x=a<low.a,y=a<upp.a;cfg[u]=x+16*y+256*(b2<low.b[x])+4096*(b2<upp.b[y]);
                }
            }
            bool coalesced=true;for(int i=0;i<g.V;++i){auto v=cfg[g.flat[i]];if(((v^(v>>4))&0x101)!=0){coalesced=false;break;}}
            if(coalesced){for(int i=0;i<g.V;++i){auto v=cfg[g.flat[i]];s[i]=v&1;if(law.bilayer)s[i+g.V]=(v>>8)&1;}return block*nb;}
            if(nb>65536)throw std::runtime_error("column CFTP did not coalesce");nb*=2;
        }
    }
    struct Moment {
        double cross=0,aut=0,diff=0,four=0,spin=0,align=0,central=0,spin4=0,vertical_connection=0,spin_diff=0;
        std::array<double,33> inner{};
        void add(const Moment& y){cross+=y.cross;aut+=y.aut;diff+=y.diff;four+=y.four;spin+=y.spin;align+=y.align;central+=y.central;spin4+=y.spin4;
            vertical_connection+=y.vertical_connection;spin_diff+=y.spin_diff;for(int r:{4,8,12,16,24,32})inner[r]+=y.inner[r];}
    };
    Moment sweep(bool keep){
        int n=g.V;ds.clear();
        if(law.wired)for(int i:g.wall)ds.join(g.wall.front(),i);
        // Drawing the vertical FK bonds first permits flips common to the two layers even for arbitrarily small t.
        if(law.bilayer)for(int i=0;i<n;++i)if(s[i]==s[i+n]&&driving.next()<law.vertical)ds.join(i,i+n);
        for(auto [a,b]:g.edge){
            if(s[a]==s[b]&&driving.next()<law.bond)ds.join(a,b);
            if(law.bilayer&&s[a+n]==s[b+n]&&driving.next()<law.bond)ds.join(a+n,b+n);
        }
        for(size_t i=0;i<s.size();++i)if(ds.p[i]<0)color[i]=driving.next()>>63;
        if(law.wired)color[ds.root(g.wall.front())]=1;
        int m0=0,m1=0,aligned=0,joined=0;
        if(keep&&law.bilayer){std::fill(n0.begin(),n0.end(),0);std::fill(n1.begin(),n1.end(),0);}
        for(int i=0;i<n;++i){int a=ds.root(i);s[i]=color[a];if(keep){root0[i]=a;m0+=2*s[i]-1;}
            if(law.bilayer){int b=ds.root(i+n);s[i+n]=color[b];if(keep){++n0[a];++n1[b];m1+=2*s[i+n]-1;aligned+=s[i]==s[i+n];joined+=a==b;}}}
        Moment z;if(!keep)return z;double c0=0,c1=0,f0=0,f1=0;
        if(law.bilayer){
            for(size_t r=0;r<ds.p.size();++r)if(ds.p[r]<0){double x=n0[r],y=n1[r],xx=x*x,yy=y*y;
                z.cross+=x*y;z.diff+=(x-y)*(x-y)/2;c0+=xx;c1+=yy;f0+=xx*xx;f1+=yy*yy;}
            int a=root0[center],b=ds.root(center+n);z.central=(n1[a]+n0[b])/2.;
            z.cross/=n;z.diff/=n;z.aut=(c0+c1)/(2*n);z.four=(3*(c0*c0+c1*c1)-2*(f0+f1))/(2.*n*n);
            z.spin=double(m0)*m1/n;z.align=2.*aligned/n-1.;z.spin4=(std::pow(double(m0),4)+std::pow(double(m1),4))/(2.*n*n);
            z.vertical_connection=double(joined)/n;z.spin_diff=double(m0-m1)*(m0-m1)/(2*n);
        }else{
            for(int p:ds.p)if(p<0){double xx=double(p)*p;c0+=xx;f0+=xx*xx;}
            z.cross=z.aut=c0/n;z.four=(3*c0*c0-2*f0)/(double(n)*n);
            z.spin=double(m0)*m0/n;z.align=z.vertical_connection=1;z.central=-ds.p[root0[center]];z.spin4=z.spin*z.spin;
            if(law.x==0)for(size_t k=0;k<g.windows.size();++k){const auto& w=g.windows[k];int r=w.r;
                if(r==g.R){z.inner[r]=z.central;continue;}
                double count=0;for(int anchor:w.anchors){const auto ar=root0[anchor];
                    for(int x=-r;x<=r;++x)for(int y=-r;y<=r;++y){
                        int i=anchor+x*g.L*g.L+y*g.L-r;
                        for(int a=0;a<2*r+1;++a)count+=root0[i+a]==ar;
                    }}
                z.inner[r]=count/w.anchors.size();}
        }
        return z;
    }
    std::array<double,2> local_rate_terms(){
        // Read the original J flip factors on each observed marginal, without advancing its RNG.
        products.resize(g.V);local_rates.resize(g.V);
        std::array<double,13> table{};for(int k=-6;k<=6;++k)table[k+6]=std::exp(-beta*k);
        const std::array<double,2> restore={std::exp(-2*beta),std::exp(2*beta)};
        double b=0,pairs=0;
        for(int l=0;l<=int(law.bilayer);++l){const auto* q=s.data()+l*g.V;std::fill(products.begin(),products.end(),0);
            for(auto [i,j]:g.edge){int p=q[i]==q[j]?1:-1;products[i]+=p;products[j]+=p;}
            for(int i=0;i<g.V;++i){local_rates[i]=table[products[i]+6];b+=local_rates[i];}
            for(auto [i,j]:g.edge)pairs+=local_rates[i]*local_rates[j]*restore[q[i]==q[j]];
        }
        double n=g.V*(1+int(law.bilayer));return {b/n,2*std::tanh(beta)*pairs/n};
    }
};
double cpu(){return double(std::clock())/CLOCKS_PER_SEC;}
}
int main(int argc,char** argv){try{
    if(argc!=12)throw std::invalid_argument("R model x rep seed init burn blocks draws cpu_seconds phase");
    int R=std::stoi(argv[1]),rep=std::stoi(argv[4]),burn=std::stoi(argv[7]),blocks=std::stoi(argv[8]),draws=std::stoi(argv[9]);
    std::string model=argv[2],start=argv[6];double x=std::stod(argv[3]);U64 seed=std::stoull(argv[5]);
    rlim_t cap=std::stoul(argv[10]);rlimit lim{cap,cap};if(setrlimit(RLIMIT_CPU,&lim))throw std::runtime_error("cannot set CPU limit");
    Graph g(R);Law law(model,x);Simulation chain(g,law,mix(seed^0xf44d82b21dad151bULL));
    auto begin=cpu();int depth=chain.initialize(mix(seed^0x16037f32a9312451ULL),start);double init_time=cpu()-begin;
    bool rate_replay=std::string(argv[11])=="rate-replay";
    for(int s=0;s<burn;++s)chain.sweep(false);
    std::cout<<std::setprecision(16);
    for(int j=0;j<blocks;++j){auto tic=cpu();Simulation::Moment z;double r1=0,r2=0;
        for(int s=0;s<draws;++s){z.add(chain.sweep(true));if(rate_replay){auto r=chain.local_rate_terms();r1+=r[0];r2+=r[1];}}
        std::cout<<R<<','<<model<<','<<x<<','<<rep<<','<<j<<','<<draws;
        for(double v:{z.cross,z.aut,z.diff,z.four,z.spin,z.align,z.central})std::cout<<','<<v/draws;
        std::cout<<','<<cpu()-tic<<','<<start<<','<<depth<<','<<init_time<<','<<z.spin4/draws;
        for(int r:{4,8,16,32,12,24}){std::cout<<',';if((model=="base"||model=="wired")&&R>=r)std::cout<<z.inner[r]/draws;}
        std::cout<<','<<z.vertical_connection/draws<<','<<z.spin_diff/draws;
        if(rate_replay)std::cout<<','<<r1/draws<<','<<r2/draws;
        std::cout<<'\n';
    }
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
