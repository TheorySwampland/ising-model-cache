// Stationary original NN free Ising boxes. Read a complete record of each of the six oriented side sources.
#define main previous_activity_main
#include "activity-bilayer-probe.cpp"
#undef main
#include <array>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <numeric>

namespace tilted_spin {
using Path=std::filesystem::path;
constexpr U64 original_master=12814759961865915237ULL;
template<class T>void put(std::ofstream& file,const std::vector<T>& v){
    file.write(reinterpret_cast<const char*>(v.data()),static_cast<std::streamsize>(v.size()*sizeof(T)));
    if(!file)throw std::runtime_error("partial write");
}
struct Frame{
    const Graph& graph;
    std::array<std::vector<int>,6> full, active;
    std::vector<double> weight,mass;
    std::vector<int> head,next,root,touched,canonical;
    std::vector<unsigned char> bits;
    int ns,nb,tri;
    Frame(const Graph& box):graph(box),mass(box.V),head(box.V,-1){
        const int L=box.L;
        auto bump=[](int p,int q){if(std::abs(p)>=q)return 0.;double t=double(p)/q;return std::exp(1-1/(1-t*t));};
        for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){
            std::array<int,6> site={graph.id(x,y,z),graph.id(L-1-x,y,z),graph.id(y,x,z),
                graph.id(y,L-1-x,z),graph.id(y,z,x),graph.id(y,z,L-1-x)};
            double w=bump(4*(2*x+1)-L,L)*bump(5*(2*y+1-L),2*L)*bump(5*(2*z+1-L),2*L);
            for(int f=0;f<6;f++){full[f].push_back(site[f]);if(w>0)active[f].push_back(site[f]);}
            if(w>0){weight.push_back(w);canonical.push_back(site[0]);}
        }
        ns=weight.size();nb=(ns+7)/8;tri=ns*(ns+1)/2;bits.resize(6*nb);next.resize(ns);root.resize(ns);
    }
    void pack(const Simulation& s,std::ofstream& output){
        std::fill(bits.begin(),bits.end(),0);
        for(int f=0;f<6;f++)for(int i=0;i<ns;i++)
            bits[f*nb+i/8] |= s.s[active[f][i]]<<(i%8);
        put(output,bits);
    }
    void calibration(Simulation& s, bool whole, std::vector<double>& g, std::vector<double>& gfull,
                     std::vector<uint32_t>& pairs,std::array<double,2>& z){
        for(int f=0;f<6;f++){
            touched.clear();
            for(int i=0;i<ns;i++){
                const int c=s.ds.root(active[f][i]);root[i]=c;
                if(head[c]<0)touched.push_back(c);
                mass[c]+=weight[i];next[i]=head[c];head[c]=i;
            }
            double V=0,p4=0;
            for(int c:touched){double a=mass[c]*mass[c];V+=a;p4+=a*a;}
            z[0]+=V;z[1]+=3*V*V-2*p4;
            for(int i=0;i<ns;i++)g[i]+=mass[root[i]];
            if(whole){
                for(int i=0;i<graph.V;i++)gfull[i]+=mass[s.ds.root(full[f][i])];
                for(int c:touched)for(int i=head[c];i>=0;i=next[i]){
                    const int begin=i*(i+1)/2;
                    for(int j=i;j>=0;j=next[j])++pairs[begin+j];
                }
            }
            for(int c:touched){head[c]=-1;mass[c]=0;}
        }
    }
};
U64 master_for(int L,int rep){return mix(original_master^mix(rep+0x318d61b2ULL)^mix(0x159d2f17ULL+L));}
}
int main(int argc,char**argv){using namespace tilted_spin;try{
    if(argc!=10)throw std::runtime_error("L calibration_groups calibration_ticks calibration_stride FK_skip eval_groups eval_ticks eval_stride temp_directory");
    int L=std::stoi(argv[1]),cg=std::stoi(argv[2]),ct=std::stoi(argv[3]),cs=std::stoi(argv[4]),skip=std::stoi(argv[5]);
    int eg=std::stoi(argv[6]),et=std::stoi(argv[7]),es=std::stoi(argv[8]);
    if(ct%skip || eg>64)throw std::runtime_error("preassigned origin or tick range");
    const Path tmp(argv[9]);Graph box((L-1)/2);Law law("base",0);Simulation sim(box,law,1);Frame frame(box);
    std::ofstream calpack(tmp/"calpack",std::ios::binary),evalpack(tmp/"evalpack",std::ios::binary),stats(tmp/"stats",std::ios::binary);
    std::ofstream cow(tmp/"g",std::ios::binary),fg(tmp/"full",std::ios::binary),corr(tmp/"pairs",std::ios::binary),depth(tmp/"depth",std::ios::binary);
    double tic=cpu();
    for(int phase=0;phase<2;phase++){
        int groups=phase?eg:cg,ticks=phase?et:ct,stride=phase?es:cs;
        for(int k=0;k<groups;k++){
            int rep=phase?k:(64+k);
            U64 seed=master_for(L,rep);
            int old=sim.initialize(mix(seed^0xf206a457712b8ea1ULL),"exact");
            depth.write(reinterpret_cast<const char*>(&old),sizeof(old));
            sim.driving=Random(mix(seed^0xa975a218c63e50bdULL));
            std::vector<double> g(frame.ns),gfull(box.V);std::vector<uint32_t> gpair(frame.tri);std::array<double,2> z{};
            for(int t=0;t<ticks;t++){
                for(int it=0;it<stride;it++)sim.sweep(false);
                frame.pack(sim,phase?evalpack:calpack);
                if(!phase)frame.calibration(sim,(t+1)%skip==0,g,gfull,gpair,z);
            }
            if(!phase){
                for(double& x:g)x/=6.*ticks;
                for(double& x:gfull)x/=6.*ticks/skip;
                for(double& x:z)x/=6.*ticks;
                put(cow,g);put(fg,gfull);put(corr,gpair);stats.write(reinterpret_cast<const char*>(z.data()),sizeof(z));
            }
        }
        if(!phase){
            calpack.flush();stats.flush();cow.flush();fg.flush();corr.flush();depth.flush();
            if(!stats || !cow || !fg || !corr)throw std::runtime_error("partial calibration");
            std::ofstream(tmp/"cal.ready").put('1');
        }
    }
    std::cout<<std::setprecision(10)<<cpu()-tic<<'\n';
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
