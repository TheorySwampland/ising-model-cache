// Six jointly rotated windows on exact free-lattice foregrounds. All site roots are retained.
#define main activity_original_main
#include "activity-bilayer-probe.cpp"
#undef main
#include <array>
#include <fstream>
#include <limits>

namespace free_probe {
constexpr double eps=1./1024;
constexpr U64 initial_seed=12814759961865915237ULL;
struct Site{int i; double w;};
struct Obs{
    double V=0,M4=0,VA=0,MA4=0,AB=0,FA=0,FB=0,HA=0,HB=0,A3B=0,A2B2=0;
    std::array<double,11> array()const{return {V,M4,VA,MA4,AB,FA,FB,HA,HB,A3B,A2B2};}
};
struct Face{
    const Graph&g;int R,mid,O;double ratio;
    std::vector<std::vector<Site>> lobes;
    std::vector<std::array<int,3>> orbit;
    std::vector<int> multiplicity,flip,root,rs;
    std::vector<double> ma,mb;
    std::vector<std::array<double,8>> moment;
    std::vector<unsigned char> spin,color;DSU d;
    Face(const Graph& box,int scale,double strength):g(box),R(scale),mid(4*R),O((mid+1)*(mid+2)/2*g.L),ratio(strength),lobes(6),orbit(g.V),multiplicity(O),flip(O),root(g.V),
        ma(g.V),mb(g.V),moment(g.V),spin(g.V),color(g.V),d(g.V){
        auto bump=[&](int x){double u=double(x)/R;return abs(x)<R?std::exp(1-1/(1-u*u)):0.;};
        for(int x=0;x<g.L;++x)for(int y=0;y<g.L;++y)for(int z=0;z<g.L;++z){
            int id=g.id(x,y,z);int coord[3]={x,y,z};
            for(int a=0;a<3;++a){int X=coord[(a+1)%3]-mid,Y=coord[(a+2)%3]-mid,Z=coord[a];
                int hi=std::max(abs(X),abs(Y)),lo=std::min(abs(X),abs(Y));int o=(hi*(hi+1)/2+lo)*g.L+Z;
                orbit[id][a]=o;flip[o]=o-Z+(g.L-1-Z);if(a==2)++multiplicity[o];
                for(int s=0;s<2;++s){double w=bump(X)*bump(Y)*bump(Z-(s?6:2)*R);if(w)lobes[2*a+s].push_back({id,w});}
            }
        }
        rs.reserve(g.V);
    }
    void sweep(Random&r,std::vector<std::array<double,4>>& rooted,std::array<Obs,2>& total){
        d.clear();const U64 threshold0=threshold(-std::expm1(-2.L*beta));
        for(auto [i,j]:g.edge)if(spin[i]==spin[j]&&r.next()<threshold0)d.join(i,j);
        rs.clear();double n2=0,n4=0;
        for(int i=0;i<g.V;++i){if(d.p[i]<0){rs.push_back(i);double n=-d.p[i],v=n*n;n2+=v;n4+=v*v;color[i]=r.next()>>63;}}
        for(int i=0;i<g.V;++i){root[i]=d.root(i);spin[i]=color[root[i]];}
        for(int a=0;a<3;++a){
            for(auto i:rs){ma[i]=0;mb[i]=0;}
            for(auto [i,w]:lobes[2*a])ma[root[i]]+=w;
            for(auto [i,w]:lobes[2*a+1])mb[root[i]]+=w;
            // Ordering of per-cluster fields: zero bridge forward/reversed, finite bridge forward/reversed.
            double s2[4]={0,0,eps*eps*n2,eps*eps*n2};double s4[4]={0,0,std::pow(eps,4)*n4,std::pow(eps,4)*n4};
            double va=0,vb=0,aa=0,bb=0,ab=0,aaab=0,abbb=0,aabb=0;
            for(int i:rs){double A=ma[i],B=mb[i],h=eps*(-d.p[i]);double l=A+ratio*B,r=B+ratio*A;
                auto&m=moment[i];m[0]=l;m[1]=r;m[2]=l+h;m[3]=r+h;
                if(A==0&&B==0)continue;
                va+=A*A;vb+=B*B;aa+=A*A*A*A;bb+=B*B*B*B;ab+=A*B;aaab+=A*A*A*B;abbb+=A*B*B*B;aabb+=A*A*B*B;
                for(int k=0;k<4;++k){double n=m[k]*m[k],base=k<2?0.:h*h;s2[k]+=n-base;s4[k]+=n*n-base*base;}
            }
            for(int k=0;k<4;++k){
                auto&t=total[k/2];bool rev=k%2;t.V+=s2[k];t.M4+=3*s2[k]*s2[k]-2*s4[k];
                double v=rev?vb:va,w=rev?bb:aa;t.VA+=v;t.MA4+=3*v*v-2*w;t.AB+=ab;
                t.A3B+=3*v*ab-2*(rev?abbb:aaab);t.A2B2+=va*vb+2*ab*ab-2*aabb;
            }
            for(int i:rs){auto&m=moment[i];double A=ma[i],B=mb[i];
                for(int k=0;k<4;++k){double S=m[k],h=S*(3*s2[k]-2*S*S);m[4+k]=h;
                    if(A==0&&B==0)continue;
                    auto&t=total[k/2];double a=k%2?B:A,b=k%2?A:B;t.FA+=a*S;t.FB+=b*S;t.HA+=a*h;t.HB+=b*h;
                }
            }
            for(int i=0;i<g.V;++i){
                int o=orbit[i][a],f=flip[o];auto const&m=moment[root[i]];
                rooted[o][0]+=m[0];rooted[f][0]+=m[1];rooted[o][1]+=m[4];rooted[f][1]+=m[5];
                rooted[o][2]+=m[2];rooted[f][2]+=m[3];rooted[o][3]+=m[6];rooted[f][3]+=m[7];
            }
        }
    }
};
}
int main(int argc,char**argv){using namespace free_probe;try{
    if(argc==4 && std::string(argv[1])=="audit"){
        int R=std::stoi(argv[2]),n=std::stoi(argv[3]);Graph graph(4*R);Law law("base",0);Simulation prepare(graph,law,17);
        for(int i=0;i<n;++i){
            U64 master=mix(initial_seed^mix(i+0x318d61b2ULL)^mix(0x159d2f17ULL+graph.L));
            prepare.initialize(mix(master^0xf206a457712b8ea1ULL),"exact");
            std::vector<unsigned char> bits((graph.V+7)/8);
            for(int j=0;j<graph.V;++j)bits[j/8]|=prepare.s[j]<<(j%8);
            std::cout.write((char*)bits.data(),bits.size());
        }return 0;
    }
    if(argc!=6&&argc!=7)throw std::runtime_error("R groups independent_origins_per_group SW_draws output [second_amplitude]");
    int R=std::stoi(argv[1]),ng=std::stoi(argv[2]),nf=std::stoi(argv[3]),ns=std::stoi(argv[4]);
    Graph g(4*R);Law law("base",0);Simulation init(g,law,17);Face calc(g,R,argc==7?std::stod(argv[6]):.5);
    std::ofstream out(argv[5],std::ios::binary);if(!out)throw std::runtime_error("output");
    int header[6]={R,ng,nf,ns,calc.O,11};out.write((char*)header,sizeof(header));
    double start=cpu();
    for(int k=0;k<ng;++k){std::vector<std::array<double,4>> root(calc.O);std::array<Obs,2> bank{};
        for(int j=0;j<nf;++j){int rep=k*nf+j;
            U64 master=mix(initial_seed^mix(rep+0x318d61b2ULL)^mix(0x159d2f17ULL+g.L));
            init.initialize(mix(master^0xf206a457712b8ea1ULL),"exact");calc.spin=init.s;
            Random rng(mix(master^0x1d573a60fed4bf59ULL));
            for(int s=0;s<ns;++s)calc.sweep(rng,root,bank);
        }
        double den=6.*nf*ns;
        for(auto &q:bank){auto v=q.array();for(auto &n:v)n/=den;out.write((char*)v.data(),sizeof(v));}
        for(int o=0;o<calc.O;++o){for(double &m:root[o])m/=(den*calc.multiplicity[o]);out.write((char*)root[o].data(),sizeof(root[o]));}
    }
    if(!out)throw std::runtime_error("partial record");
    std::cout<<"R "<<R<<" origins "<<ng*nf<<" FK_sweeps "<<ng*nf*ns<<" CPU "<<cpu()-start<<'\n';
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
