// Complete odd-source contacts under independent pairs of free-box chains.
#include "worm.hpp"

struct Trace { std::vector<int> plane,slab; };
struct Reader {
    const Lattice& g;
    std::vector<int> visit,queue;
    int token=0;
    explicit Reader(const Lattice& lattice):g(lattice),visit(g.point.size()){}
    Trace operator()(int src,const std::vector<unsigned char>& odd){
        ++token; queue.clear(); queue.push_back(src); visit[src]=token; Trace s;
        for(size_t j=0;j<queue.size();j++){
            int u=queue[j];
            if(g.window[u]){
                s.slab.push_back(u);
                if(g.point[u].x==0) s.plane.push_back(u);
            }
            for(int e:g.adj[u]) if(e>=0 && odd[e]){
                int v=g.edge[e].a^g.edge[e].b^u;
                if(visit[v]!=token){visit[v]=token;queue.push_back(v);}
            }
        }
        std::sort(s.slab.begin(),s.slab.end());
        std::sort(s.plane.begin(),s.plane.end());
        return s;
    }
};
int intersection(const std::vector<int>& a,const std::vector<int>& b){
    size_t i=0,j=0;
    int n=0;
    while(i<a.size() && j<b.size()){
        if(a[i]<b[j]){++i;continue;}
        if(a[i]>b[j]){++j;continue;}
        ++n;++i;++j;
    }
    return n;
}
struct Contact {
    long long nonzero=0,sum=0,squares=0;
    void add(int n){nonzero+=(n>0);sum+=n;squares+=1LL*n*n;}
};

int main(int argc,char**argv){
    if(argc!=10 && argc!=11){
        std::cerr<<"usage: contact R H chains pool burn thin seed wide|narrow beta [fk|worm]\n";return 2;
    }
    try{
        int R=std::stoi(argv[1]),H=std::stoi(argv[2]),K=std::stoi(argv[3]),P=std::stoi(argv[4]),
            burn=std::stoi(argv[5]),thin=std::stoi(argv[6]);
        auto seed=std::stoull(argv[7]);
        const std::string geometry=argv[8];
        double beta=std::stod(argv[9]);
        const std::string method=argc==11?argv[10]:"fk";
        if(R<4 || H<R/2+1 || H>120 || K<1 || P<1 || burn<0 || thin<1
           || (method!="fk"&&method!="worm") || (geometry!="wide"&&geometry!="narrow") || !(beta>0&&std::isfinite(beta)))
            throw std::runtime_error("invalid setting");
        auto rho=geometry=="narrow"?1./11:1./3, eta=geometry=="narrow"?.004:.07;
        int normal=int(rho*R/(geometry=="narrow"?3:4)), transverse=2*R/3;
        if(transverse>H) throw std::runtime_error("window exceeds free box");
        Lattice g(H,normal,transverse);
        auto a=profile(g,R,-rho/2,-.5,eta),c=profile(g,R,rho/2,.5,eta),
             b=profile(g,R,rho/2,-.5,eta),d=profile(g,R,-rho/2,.5,eta);
        for(const auto* f:{&a,&b,&c,&d}) for(auto s:*f)
            if(g.window[s.u]) throw std::runtime_error("window touches source");
        if(method=="worm" && (a.size()!=1||b.size()!=1||c.size()!=1||d.size()!=1))
            throw std::runtime_error("worm mode requires singleton discretized sources");
        Reader trace(g);
        std::cout<<"geometry,beta,R,H,method,slab_half,transverse_half,source_sites,chain,pool,burn,thin,seed1,seed2,proposals1,proposals2,plane_pairs,plane_nonzero,plane_sum,plane_sum_sq,slab_pairs,slab_nonzero,slab_sum,slab_sum_sq\n";
        for(int j=0;j<K;j++){
            uint64_t seed1=seed+2ULL*j*11400714819323198485ULL, seed2=seed1+11400714819323198485ULL;
            std::vector<Trace> u,v;
            long long proposals1,proposals2;
            if(method=="fk"){
                FKSampler one(g,beta,seed1),two(g,beta,seed2);
                for(int k=0;k<burn;k++){one.sweep(false);two.sweep(false);}
                for(int i=0;i<P;i++){
                    auto q=one.draw(a,c,thin);
                    u.push_back(trace(q.a,q.odd));
                }
                for(int i=0;i<P;i++){
                    auto q=two.draw(b,d,thin);
                    v.push_back(trace(q.a,q.odd));
                }
                proposals1=one.proposal; proposals2=two.proposal;
            }else{
                WormSampler one(g,beta,a.front().u,c.front().u,seed1),
                            two(g,beta,b.front().u,d.front().u,seed2);
                one.warm(burn); two.warm(burn);
                for(int i=0;i<P;i++){
                    one.next_trace(thin);u.push_back(trace(one.a,one.odd));
                }
                for(int i=0;i<P;i++){
                    two.next_trace(thin);v.push_back(trace(two.a,two.odd));
                }
                proposals1=one.ticks; proposals2=two.ticks;
            }
            Contact p,s;
            for(auto& x:u) for(auto& y:v){
                auto pn=intersection(x.plane,y.plane), sn=intersection(x.slab,y.slab);
                if(pn>sn || (normal==0&&pn!=sn)) throw std::runtime_error("nested counts fail");
                p.add(pn);s.add(sn);
            }
            auto pairs=1LL*P*P;
            std::cout<<geometry<<','<<std::setprecision(12)<<beta<<','<<R<<','<<H<<','<<method<<','<<normal<<','<<transverse
                <<','<<a.size()<<','<<j<<','<<P<<','<<burn<<','<<thin<<','<<seed1<<','<<seed2<<','<<proposals1<<','<<proposals2
                <<','<<pairs<<','<<p.nonzero<<','<<p.sum<<','<<p.squares
                <<','<<pairs<<','<<s.nonzero<<','<<s.sum<<','<<s.squares<<std::endl;
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
