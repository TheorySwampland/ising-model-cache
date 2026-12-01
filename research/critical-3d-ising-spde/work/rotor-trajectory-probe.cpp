// True continuous-time jumps of a half-mesh sharp-sign rotor, with exact stationary Ising starts.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include "rotor-trajectory-probe-static.hpp"
#include <chrono>
#include <ctime>
#include <map>
#include <numbers>
#include <string>
#include <sys/resource.h>

using U64=uint64_t;
constexpr double beta=.221654626,pi=std::numbers::pi,c0=1/(pi*pi*pi*pi);
U64 mix(U64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
struct Random {
    U64 key;explicit Random(U64 x):key(x){}
    U64 next(){U64 x=key;key+=0x9e3779b97f4a7c15ULL;return mix(x);}
    double u(){return (double(next()>>12)+.5)*0x1p-52;}
    int pick(unsigned n){auto v=static_cast<__uint128_t>(next())*n;
        if(U64(v)<n){U64 lim=(U64(0)-n)%n;while(U64(v)<lim)v=static_cast<__uint128_t>(next())*n;}
        return static_cast<int>(v>>64);}
};

struct Box {
    const int n;std::vector<std::array<int,6>> near;std::vector<int> degree,marked;
    std::vector<double> a;std::vector<bool> adjacent;std::vector<Edge> edge;
    double S=0;std::array<std::array<U64,7>,7> heat{};std::array<std::array<double,7>,7> speed{};
    Box(int r):n(r==-1?2:(2*r+1)*(2*r+1)*(2*r+1)),near(n),degree(n),a(n),adjacent(n){
        for(auto& p:near)p.fill(n);
        int orbits;double V;std::cin>>orbits>>V;std::map<std::array<int,3>,double> b;
        for(int j=0;j<orbits;++j){std::array<int,3> p{};double mass;std::cin>>p[0]>>p[1]>>p[2]>>mass;b[p]=mass;}
        Lattice graph(std::max(0,r),0,0);
        if(r==-1){graph.point={{0,0,0},{1,0,0}};graph.edge={{0,1}};}
        edge=graph.edge;
        for(auto [i,j]:edge){near[i][degree[i]++]=j;near[j][degree[j]++]=i;}
        for(int i=0;i<n;++i){auto p=graph.point[i];std::array<int,3> c={std::abs(p.x),std::max(std::abs(p.y),std::abs(p.z)),std::min(std::abs(p.y),std::abs(p.z))};
            auto z=b.find(c);if(z!=b.end()){a[i]=z->second/std::sqrt(V);S+=a[i]*a[i];marked.push_back(i);}}
        for(int i:marked){adjacent[i]=true;for(int k=0;k<degree[i];++k)adjacent[near[i][k]]=true;}
        if(!(S>0&&std::isfinite(S)))throw std::runtime_error("invalid source norm");
        double theta=std::tanh(beta);
        for(int d=0;d<=6;++d)for(int k=0;k<=d;++k){
            heat[d][k]=static_cast<U64>(std::ldexp(1.L/(1+std::exp(-2.L*beta*(2*k-d))),64));
            speed[d][k]=c0/(std::pow(1+theta,d-k)*std::pow(1-theta,k));}
    }
    std::vector<int> equilibrium(U64 seed,int r,int& steps)const{
        if(!r){steps=1;return {int(mix(seed)&1)*2-1};}
        if(r==-1){steps=1;Random u(seed);int x=(u.next()&1)?1:-1;return {x,u.u()<(1+std::tanh(beta))/2?x:-x};}
        const int events=n*std::max(8,r*r/2);std::vector<unsigned char> s(n+1);int blocks=1;steps=0;
        while(true){
            std::fill(s.begin(),s.end()-1,16);s[n]=0;
            for(int t=-blocks;t<0;++t){Random u(mix(seed^mix(U64(int64_t(t)))));
                for(int e=0;e<events;++e){int i=u.pick(n);auto& p=near[i];unsigned sum=s[p[0]]+s[p[1]]+s[p[2]]+s[p[3]]+s[p[4]]+s[p[5]];
                    U64 choice=u.next();s[i]=(choice<heat[degree[i]][sum&15])+16*(choice<heat[degree[i]][sum>>4]);}}
            bool all=true;for(int i=0;i<n;++i)all=all&&((s[i]&1)==(s[i]>>4));
            if(all){std::vector<int> q(n);for(int i=0;i<n;++i)q[i]=2*(s[i]&1)-1;steps=blocks*(events/n);return q;}
            if(blocks>32768)throw std::runtime_error("CFTP did not finish");blocks*=2;
        }
    }
    std::pair<double,double> fk_moments(const std::vector<int>& q,U64 seed)const{
        DSU ds(n);Random random(seed);double p=-std::expm1(-2*beta);
        for(auto [i,j]:edge)if(q[i]==q[j]&&random.u()<p)ds.join(i,j);
        std::vector<double> mass(n);for(int i:marked)mass[ds.root(i)]+=a[i];double q2=0,q4=0;
        for(double x:mass){q2+=x*x;q4+=x*x*x*x;}return {q2,3*q2*q2-2*q4};
    }
};

struct Mesh {
    int m;double alpha,lambda;std::vector<double> x;std::vector<std::array<double,3>> g;
    explicit Mesh(int width):m(width),alpha(m*std::sin(pi/m)/2),lambda(4*m*m*std::pow(std::sin(pi/m),2)),x(m),g(m){
        if(width<8 || width%2)throw std::invalid_argument("use an even angular grid with at least eight cells");
        for(int l=0;l<m/2;++l){x[l]=alpha*std::sin(2*pi*(l+.5)/m);x[l+m/2]=-x[l];}
        for(int l=0;l<m;++l){double b=x[(l+1)%m]-x[l],c=x[(l+m-1)%m]-x[l];
            g[l]={m*m*(b*b+c*c),m*m*(b*b*b+c*c*c),m*m*(b*b*b*b+c*c*c*c)};}
    }
};
struct Config {int m,paths,late;};
struct Class {int degree,k;double speed,mass;std::vector<int> ids;};

struct Chain {
    const Box& box;const Mesh& mesh;Random random;std::vector<int> phase,q,unsat,rank,slot;
    std::vector<double> speed;std::vector<Class> classes;std::array<std::array<int,7>,7> index{};
    std::vector<int> winding;std::vector<double> wind_int,wind_time;
    double sum_speed=0,Z=0,Y=0,Z0,Y0,F=0,G2=0,G3=0,G4=0,G0;
    double A=0,B2=0,B3=0,B4=0,Az2=0,Q2=0,Q32=0,Q33=0,L2=0,L4=0,J4=0,J6=0,mid4=0,Ito3=0,Jz2=0;
    double last=0,next=0;U64 events=0;bool micro=true;
    Chain(const Box& b,const Mesh& m,const std::vector<int>& spin,U64 init,U64 drive)
        :box(b),mesh(m),random(drive),phase(b.n),q(spin),unsat(b.n),rank(b.n),slot(b.n),speed(b.n),winding(b.n),wind_int(b.n),wind_time(b.n){
        std::array<int,7> degrees{};for(int d:b.degree)++degrees[d];
        for(int d=0;d<=6;++d)if(degrees[d])for(int k=0;k<=d;++k)classes.push_back({d,k,b.speed[d][k],0,{}});
        // Likely clusters first keeps rate lookup short. Each physical site has its own exact speed.
        auto score=[&](const Class& v){double bin=1.;for(int j=1;j<=v.k;++j)bin*=double(v.degree-j+1)/j;
            return degrees[v.degree]*bin*std::pow(.38,v.k)*std::pow(.62,v.degree-v.k)*v.speed;};
        std::sort(classes.begin(),classes.end(),[&](auto const& x,auto const& y){return score(x)>score(y);});
        for(size_t j=0;j<classes.size();++j)index[classes[j].degree][classes[j].k]=static_cast<int>(j);
        Random radial(init);
        for(int i=0;i<b.n;++i){phase[i]=static_cast<int>((static_cast<__uint128_t>(radial.next())*(m.m/2))>>64)+(q[i]<0?m.m/2:0);
            for(int k=0;k<b.degree[i];++k)unsat[i]+=q[i]!=q[b.near[i][k]];
            rank[i]=index[b.degree[i]][unsat[i]];auto& cl=classes[rank[i]];slot[i]=static_cast<int>(cl.ids.size());cl.ids.push_back(i);
            speed[i]=cl.speed;if(b.a[i]){update_obs(i,1);Z+=b.a[i]*m.x[phase[i]];Y+=b.a[i]*q[i];}}
        rebalance();Z0=Z;Y0=Y;G0=G2;next=wait();
    }
    void rebalance(){sum_speed=0;for(auto& cl:classes){cl.mass=cl.speed*cl.ids.size();sum_speed+=cl.mass;}}
    double wait(){return -std::log(random.u())/(2.*mesh.m*mesh.m*sum_speed);}
    void update_obs(int i,int sign){double a=box.a[i],weight=sign*speed[i],a2=a*a;const auto& g=mesh.g[phase[i]];
        F+=weight*mesh.lambda*a*mesh.x[phase[i]];G2+=weight*a2*g[0];G3+=weight*a2*a*g[1];G4+=weight*a2*a2*g[2];}
    void integrate(double t){double dt=t-last;A+=dt*F;B2+=dt*G2;B3+=dt*G3;B4+=dt*G4;Az2+=dt*Z*Z*F;last=t;}
    void change_speed(int i,int k,double t){
        if(micro){wind_int[i]+=(t-wind_time[i])*2*mesh.m*mesh.m*speed[i];wind_time[i]=t;}
        auto& old=classes[rank[i]];int end=old.ids.back();old.ids[slot[i]]=end;slot[end]=slot[i];old.ids.pop_back();old.mass=old.speed*old.ids.size();
        unsat[i]=k;rank[i]=index[box.degree[i]][k];auto& now=classes[rank[i]];slot[i]=static_cast<int>(now.ids.size());now.ids.push_back(i);now.mass=now.speed*now.ids.size();
        sum_speed+=now.speed-speed[i];speed[i]=now.speed;
    }
    void advance(double t){
        while(next<=t){
            double choice=random.u()*sum_speed;int cid=0;
            while(cid<int(classes.size())-1 && choice>=classes[cid].mass){choice-=classes[cid].mass;++cid;}
            if(classes[cid].ids.empty()){rebalance();for(cid=int(classes.size())-1;classes[cid].ids.empty();--cid){} }
            const auto& cl=classes[cid];int i=cl.ids[random.pick(static_cast<unsigned>(cl.ids.size()))],dir=(random.next()&1)?1:-1;
            int oldphase=phase[i],newphase=(oldphase+mesh.m+dir)%mesh.m,oldq=q[i];bool cross=(newphase<mesh.m/2)!=(oldphase<mesh.m/2);
            bool in=box.a[i]!=0,near=cross&&box.adjacent[i];
            if(in||near)integrate(next);
            if(in){update_obs(i,-1);double d=box.a[i]*(mesh.x[newphase]-mesh.x[oldphase]),d2=d*d;
                double z2=Z*Z,mid=Z+d/2,dy3=d*(3*z2+3*Z*d+d2);
                Q2+=d2;Q32+=d*dy3;Q33+=dy3*dy3;L2+=z2*d2;L4+=z2*z2*d2;J4+=d2*d2;J6+=d2*d2*d2;mid4+=mid*mid*d2*d2;
                Ito3+=3*Z*d2+d*d2;Jz2+=z2*d;Z+=d;}
            if(micro)winding[i]+=dir;
            phase[i]=newphase;
            if(cross){
                if(near)for(int j=0;j<box.degree[i];++j){int v=box.near[i][j];if(box.a[v])update_obs(v,-1);}
                change_speed(i,box.degree[i]-unsat[i],next);q[i]=-oldq;if(in)Y-=2*oldq*box.a[i];
                for(int j=0;j<box.degree[i];++j){int v=box.near[i][j];change_speed(v,unsat[v]+(q[v]==oldq?1:-1),next);
                    if(near&&box.a[v])update_obs(v,1);}}
            if(in)update_obs(i,1);
            if((++events&262143)==0)rebalance();next+=wait();
        }
        integrate(t);
    }
    std::array<double,5> early(double t){std::array<double,5> z{};
        for(int i=0;i<box.n;++i){double w=winding[i],w2=w*w,b=wind_int[i]+(t-wind_time[i])*2*mesh.m*mesh.m*speed[i];
            z[0]+=w2;z[1]+=w2*w2;z[2]+=b;z[3]+=b*b;z[4]+=w2*b;}
        for(double& x:z)x/=box.n;micro=false;return z;
    }
    void dump(int R,int id,double u,double t)const{
        std::cout<<"T,"<<R<<','<<mesh.m<<','<<id<<','<<u<<','<<t;
        for(double z:{Z0,Z,Y0,Y,A,B2,B3,B4,Q2,Q32,Q33,L2,L4,J4,J6,mid4,Az2,Ito3,Jz2,G0})std::cout<<','<<z;std::cout<<'\n';
    }
};

double seconds(){return double(std::clock())/CLOCKS_PER_SEC;}
int main(int argc,char**argv){try{
    if(argc!=8)throw std::invalid_argument("mode R start count static_count benchmark_max_u cpu_limit");
    std::string mode=argv[1];bool bench=mode=="bench";int R=std::stoi(argv[2]),start=std::stoi(argv[3]),count=std::stoi(argv[4]),ns=std::stoi(argv[5]);
    double bu=std::stod(argv[6]);rlim_t cap=std::stoul(argv[7]);rlimit lim{cap,cap};if(setrlimit(RLIMIT_CPU,&lim))throw std::runtime_error("CPU ceiling");
    Box box(R);int nmesh;std::cin>>nmesh;std::vector<Config> plan(nmesh);
    for(auto& q:plan)std::cin>>q.m>>q.paths>>q.late;
    if(!std::cin||(!bench&&mode!="run"))throw std::invalid_argument("missing plan");std::cout<<std::setprecision(16);
    std::vector<double> run_cost(nmesh),stat_cost(nmesh);std::vector<U64> events(nmesh);double init_cost=0;
    for(int h=0;h<count;++h){int id=start+h;U64 key=U64(R)*10000000+id;
        double tic=seconds();int depth;auto spin=box.equilibrium(mix(0xaae1473bb619c72dULL^key),R,depth);
        auto fk=box.fk_moments(spin,mix(0xaebb81064c5e510dULL^key));init_cost+=seconds()-tic;
        std::vector<double> speed(box.n);for(int i=0;i<box.n;++i){int k=0;for(int j=0;j<box.degree[i];++j)k+=spin[i]!=spin[box.near[i][j]];speed[i]=box.speed[box.degree[i]][k];}
        if(!bench)std::cout<<"I,"<<R<<','<<id<<','<<depth<<'\n';
        for(int z=0;z<nmesh;++z){const auto cfg=plan[z];Mesh mesh(cfg.m);
            if(bench||id<ns){tic=seconds();auto st=rotor_static::measure(box.a,spin,speed,mesh.m);double s6=0;for(int i:box.marked)s6+=speed[i]*std::pow(box.a[i],6);
                double jump6=40*mesh.m*mesh.m*std::pow(mesh.alpha*std::sin(pi/mesh.m),6)*s6;stat_cost[z]+=seconds()-tic;
                if(!bench){std::cout<<"S,"<<R<<','<<mesh.m<<','<<id<<','<<box.S;for(double v:st)std::cout<<','<<v;std::cout<<','<<fk.first<<','<<fk.second<<','<<jump6<<'\n';}}
            if(!bench&&id>=cfg.paths)continue;
            tic=seconds();Chain w(box,mesh,spin,mix(0xbe9113c74599a6efULL^key),mix(0x59144db79009adcfULL^key^(U64(mesh.m)<<46)));
            std::vector<std::pair<double,double>> times={{1/(2.*c0*mesh.m*mesh.m),-1.}};
            if(bench)times.emplace_back(bu/box.S,bu);
            else for(double u:{.0625,.25,1.,4.,8.,16.})if(u<=4||id<cfg.late)times.emplace_back(u/box.S,u);
            std::sort(times.begin(),times.end());
            for(auto [t,u]:times){w.advance(t);if(u<0){auto v=w.early(t);if(!bench){std::cout<<"W,"<<R<<','<<mesh.m<<','<<id<<','<<t;for(double x:v)std::cout<<','<<x;std::cout<<'\n';}}
                else if(!bench)w.dump(R,id,u,t);}
            run_cost[z]+=seconds()-tic;events[z]+=w.events;
        }
    }
    if(bench)for(int i=0;i<nmesh;++i)std::cout<<"B,"<<R<<','<<plan[i].m<<','<<count<<','<<bu<<','<<init_cost<<','<<stat_cost[i]<<','<<run_cost[i]<<','<<events[i]<<'\n';
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
