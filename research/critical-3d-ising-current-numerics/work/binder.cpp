// Direct finite-box Binder measurement with exact FK sign integration.
#include "fk.hpp"

struct Probe {
    Source site;
    double independent_s2=0, independent_s4=0;
    Probe(const Lattice& l,int R){
        for(int u=0;u<(int)l.point.size();u++){
            auto p=l.point[u];
            double q=(double(p.x)*p.x+double(p.y)*p.y+double(p.z)*p.z)/(double(R)*R);
            if(q>=1) continue;
            double w=std::exp(1-1/(1-q)), w2=w*w;
            if(w==0) continue;
            site.push_back({u,w}); independent_s2+=w2; independent_s4+=w2*w2;
        }
    }
};
struct Moments {
    double s2,s2sq,s4,m2,m4;
};
struct IntegrateSign {
    const Probe& probe;
    std::vector<double> mass;
    std::vector<int> root;
    IntegrateSign(const Lattice& l,const Probe& p):probe(p),mass(l.point.size()){
        root.reserve(p.site.size());
    }
    Moments operator()(FKSampler& chain) {
        double s2=0,s4=0,m=0;
        root.clear();
        for(auto [v,w]:probe.site){
            int c=chain.d.root(v);
            if(mass[c]==0) root.push_back(c);
            mass[c]+=w;
            m+=chain.spin[v]?w:-w;
        }
        for(auto c:root){
            double w2=mass[c]*mass[c]; s2+=w2; s4+=w2*w2; mass[c]=0;
        }
        return {s2,s2*s2,s4,m*m,m*m*m*m};
    }
};
int main(int argc,char**argv){
    if(argc!=9){
        std::cerr<<"usage: binder R outer_half chains blocks block_length burn seed beta\n"; return 2;
    }
    try{
        int R=std::stoi(argv[1]),H=std::stoi(argv[2]),K=std::stoi(argv[3]),B=std::stoi(argv[4]),
            N=std::stoi(argv[5]),burn=std::stoi(argv[6]);
        uint64_t seed=std::stoull(argv[7]);
        double beta=std::stod(argv[8]);
        if(R<2 || H<R || H>150 || K<2 || B<2 || N<=0 || burn<0 || beta<0 || !std::isfinite(beta))
            throw std::runtime_error("invalid setting");
        Lattice l(H,0,0);
        Probe f(l,R);
        IntegrateSign integrate(l,f);
        std::cout<<std::setprecision(17);
        std::cout<<"R,box_half,beta,sites,chain,block,seed,burn,samples,sum_s2,sum_s2sq,sum_s4,sum_m2,sum_m4,independent_b\n";
        for(int i=0;i<K;i++){
            uint64_t s=seed+11400714819323198485ULL*i;
            FKSampler chain(l,beta,s);
            for(int k=0;k<burn;k++) chain.sweep(false);
            for(int b=0;b<B;b++){
                Moments acc{};
                for(int j=0;j<N;j++){
                    chain.sweep(false);
                    auto q=integrate(chain);
                    if(beta==0 && (std::abs(q.s2/f.independent_s2-1)>1e-12 ||
                                   std::abs(q.s4/f.independent_s4-1)>1e-12))
                        throw std::runtime_error("beta=0 independent-spin moment audit failed");
                    acc.s2+=q.s2; acc.s2sq+=q.s2sq; acc.s4+=q.s4; acc.m2+=q.m2; acc.m4+=q.m4;
                }
                std::cout<<R<<','<<H<<','<<beta<<','<<f.site.size()<<','<<i<<','<<b<<','<<s<<','<<burn<<','<<N
                    <<','<<acc.s2<<','<<acc.s2sq<<','<<acc.s4<<','<<acc.m2<<','<<acc.m4
                    <<','<<2*f.independent_s4/(f.independent_s2*f.independent_s2)<<std::endl;
            }
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
