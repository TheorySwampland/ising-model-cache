// Free-box FK sampling of two independent parity currents.
#include "fk.hpp"

constexpr int nmetric=9;
struct Measure {
    const Lattice& g;
    DSU c1,c2,joined,local;
    int k1,k2;
    Measure(const Lattice& x):g(x),c1((int)x.point.size()),c2((int)x.point.size()),
        joined((int)x.point.size()),local((int)x.point.size()+2),k1((int)x.point.size()),k2(k1+1) {}
    std::array<int,nmetric> operator()(const Current& a,const Current& b,double p,RNG& rng) {
        c1.clear();c2.clear();joined.clear();local.clear();
        for(int i=0;i<(int)g.edge.size();i++){
            auto e=g.edge[i];
            if(a.odd[i]) c1.join(e.a,e.b);
            if(b.odd[i]) c2.join(e.a,e.b);
        }
        int x=-1,y=-1,overlap=0,near_count=0;
        bool odd_full=false;
        int r1=c1.root(a.a),r2=c2.root(b.a);
        for(int i:g.plane){
            if(x<0 && c1.root(i)==r1) x=i;
            if(y<0 && c2.root(i)==r2) y=i;
            if(x>=0 && y>=0) break;
        }
        for(int i=0;i<(int)g.point.size();i++){
            bool m1=c1.root(i)==r1,m2=c2.root(i)==r2;
            odd_full=odd_full||(m1&&m2);
            if(g.window[i]){
                if(m1) local.join(i,k1);
                if(m2) local.join(i,k2);
                if(m1&&m2) ++overlap;
                if(m1) for(int e:g.adj[i]) if(e>=0){
                    int j=g.edge[e].a^g.edge[e].b^i;
                    if(g.window[j] && c2.root(j)==r2) ++near_count;
                }
            }
        }
        for(int i=0;i<(int)g.edge.size();i++) {
            auto e=g.edge[i];
            bool open=a.odd[i]||b.odd[i]||rng.unit()<p;
            if(open){
                joined.join(e.a,e.b);
                if(g.window[e.a]&&g.window[e.b]) local.join(e.a,e.b);
            }
        }
        bool picked=x>=0&&x==y, completed_window=local.root(k1)==local.root(k2),
             completed_full=joined.root(a.a)==joined.root(b.a);
        if((picked&&overlap==0) || (overlap>0&&!completed_window) || (odd_full&&!completed_full) ||
           (completed_window&&!completed_full)) throw std::runtime_error("nested event invariant failed");
        return {x>=0&&y>=0,picked,overlap>0,odd_full,completed_window,completed_full,
            overlap,near_count,completed_full&&!completed_window};
    }
};
int main(int argc,char**argv){
    if(argc!=10){
        std::cerr<<"usage: current R outer_half samples replicates burn thin seed (wide|narrow) beta\n";
        return 2;
    }
    try{
        const int R=std::stoi(argv[1]),h=std::stoi(argv[2]),N=std::stoi(argv[3]),rep=std::stoi(argv[4]),
            burn=std::stoi(argv[5]),thin=std::stoi(argv[6]);
        const uint64_t seed=std::stoull(argv[7]);
        const std::string geometry=argv[8];
        const double beta=std::stod(argv[9]);
        if(R<4 || h<R/2+1 || h>150 || N<=0 || rep<=0 || burn<0 || thin<=0 || (geometry!="wide"&&geometry!="narrow")
            || !(beta>0&&std::isfinite(beta))) throw std::runtime_error("invalid run parameter");
        double rho=geometry=="narrow" ? 1.0/11 : 1.0/3,
            eta=geometry=="narrow" ? .004 : .070;
        int half_window=int(rho*R/(geometry=="narrow"?8:4)), transverse=int(.66*R);
        Lattice g(h,half_window,transverse);
        auto a=profile(g,R,-rho/2,-.5,eta), c=profile(g,R,rho/2,.5,eta),
             b=profile(g,R,rho/2,-.5,eta), e=profile(g,R,-rho/2,.5,eta);
        for (const auto* src : {&a,&b,&c,&e}) for (auto site : *src)
            if (g.window[site.u]) throw std::runtime_error("window contains a source");
        if (transverse>h) throw std::runtime_error("window extends outside free box");
        double t=std::tanh(beta);
        Measure m(g);
        std::cout<<"geometry,beta,R,box_half,window_half,window_transverse,source_sites,samples,replica,burn,thin,seed_A,seed_B,seed_completion,proposals_A,proposals_B,double_entry,selected_match,odd_window,odd_full,complete_window,complete_full,overlap_vertices,neighbor_contacts,completion_exterior\n";
        for(int n=0;n<rep;n++){
            uint64_t salt=seed+982451653ULL*n;
            const uint64_t sA=salt,sB=salt+3141592653ULL,sC=salt+2718281828ULL;
            FKSampler A(g,beta,sA), B(g,beta,sB);
            RNG completion(sC);
            for(int j=0;j<burn;j++){A.sweep();B.sweep();}
            std::array<long long,nmetric> v{};
            for(int j=0;j<N;j++){
                auto n1=A.draw(a,c,thin),n2=B.draw(b,e,thin);
                auto out=m(n1,n2,t*t,completion);
                for(int k=0;k<nmetric;k++) v[k]+=out[k];
            }
            std::cout<<geometry<<','<<std::setprecision(12)<<beta<<','<<R<<','<<h<<','<<half_window<<','<<transverse
                <<','<<a.size()<<','<<N<<','<<n<<','<<burn<<','<<thin<<','<<sA<<','<<sB<<','<<sC<<','<<A.proposal<<','<<B.proposal;
            for(auto z:v) std::cout<<','<<z;
            std::cout<<std::endl;
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
