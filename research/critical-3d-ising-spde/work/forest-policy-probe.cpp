// Single-threaded approximate-response experiments on the complete hard Ising configurations.
#define main activity_reference_entry
#include "activity-bilayer-probe.cpp"
#undef main
#include <fstream>
#include <memory>
#include <queue>
#include <tuple>

namespace forest_policy {
std::ostream* trace=nullptr;
using std::vector;
constexpr double ln2=.693147180559945309417;
struct Weight {
    double j,lj,rho;
    static Weight from(double x){return {x,std::log(x),std::tanh(x)};}
    static Weight from_log(double l){if(!std::isfinite(l))throw std::runtime_error("lost positive log coupling");double x=std::exp(l);return {x,l,std::tanh(x)};}
};
double lsum(double a,double b){return std::max(a,b)+std::log1p(std::exp(-std::abs(a-b)));}
Weight add(Weight a,Weight b){
    if(a.j+b.j>1.e-290)return Weight::from(a.j+b.j);
    return Weight::from_log(lsum(a.lj,b.lj));
}
double heat(Weight w){return w.j<1.e-9?-w.lj:(w.j<16?-std::log(w.rho):std::log1p(2/std::expm1(2*w.j)));}
struct Report {
    Weight increment,fill; double t,logt,log_one_minus_t;
};
Report orientation(Weight drop,double odds){
    Weight delta;
    if(odds==1.)delta=drop;
    else if(drop.j<1.e-9)delta=Weight::from_log(drop.lj+std::log(odds));
    else if(drop.j<16.)delta=Weight::from(.5*std::asinh(odds*std::sinh(2*drop.j)));
    else delta=Weight::from(drop.j+.5*std::log(odds));
    double pr=drop.rho*delta.rho;Weight fill;
    if(pr<1.e-280){
        double a=drop.j<1.e-9?drop.lj:std::log(drop.rho);
        double b=delta.j<1.e-9?delta.lj:std::log(delta.rho);
        fill=Weight::from_log(a+b);
    }else if(pr<.875)fill=Weight::from(std::atanh(pr));
    else{
        double x=drop.j,y=delta.j;
        fill=Weight::from(std::min(x,y)+.5*(std::log1p(std::exp(-2*(x+y)))-std::log1p(std::exp(-2*std::abs(x-y)))));
    }
    double sum=drop.j+delta.j,t=std::tanh(sum);
    double lt=sum<1.e-280?lsum(drop.lj,delta.lj):std::log(t);
    double lom=t<.9?std::log1p(-t):ln2-2*sum-std::log1p(std::exp(-2*sum));
    return {delta,fill,t,lt,lom};
}
double logfactor(const Report& o,double agree){
    if(agree==0.)return o.log_one_minus_t;
    return std::log((1-o.t)+2*o.t*agree);
}
bool draw_log(Random& rng,double log_p){
    // The small branch uses further words after an all-zero word, preserving sub-word rare events.
    if(log_p>=0)return true;
    if(log_p>-32.)return rng.next()<threshold(std::exp((long double)log_p));
    U64 x=rng.next();double leading=0.;
    while(!x){leading-=64*ln2;x=rng.next();}
    return leading+std::log((double(x)+.5)*0x1p-64)<log_p;
}
struct Mutable {
    struct Slot {int u,v,pu,pv;Weight w;};
    int n;vector<int> index,unused;vector<Slot> slots;vector<vector<int>> nb;vector<double> degree;
    explicit Mutable(int n):n(n),index(size_t(n)*n,-1),nb(n),degree(n){slots.reserve(3*n);unused.reserve(3*n);}
    size_t key(int i,int j)const{return size_t(i)*n+j;}
    bool live(int i,int j)const{return index[key(i,j)]>=0;}
    Weight get(int i,int j)const{return slots[index[key(i,j)]].w;}
    double rho(int i,int j)const{int e=index[key(i,j)];return e<0?0.:slots[e].w.rho;}
    void put(int i,int j,Weight val){
        int e=index[key(i,j)];double dr=val.rho;
        if(e<0){
            if(unused.empty()){e=slots.size();slots.push_back({});}else{e=unused.back();unused.pop_back();}
            slots[e]={i,j,int(nb[i].size()),int(nb[j].size()),val};
            index[key(i,j)]=index[key(j,i)]=e;nb[i].push_back(j);nb[j].push_back(i);
        }else{dr-=slots[e].w.rho;slots[e].w=val;}
        degree[i]+=dr;degree[j]+=dr;
    }
    void remove_neighbor(int i,int at){
        int tail=nb[i].back();auto& moved=slots[index[key(i,tail)]];
        if(moved.u==i)moved.pu=at;else moved.pv=at;
        nb[i][at]=tail;nb[i].pop_back();
    }
    void remove(int i,int j){
        int k=index[key(i,j)];auto e=slots[k];
        remove_neighbor(e.u,e.pu);remove_neighbor(e.v,e.pv);
        degree[i]-=e.w.rho;degree[j]-=e.w.rho;
        index[key(i,j)]=index[key(j,i)]=-1;unused.push_back(k);
    }
};
enum Policy {Equal,One,Two,Four};
const char* names[]={"equal","cavity1","cavity2","cavity4"};
struct Cube {
    const Graph& g;int n,L;vector<double> left,right;vector<int>z;
    explicit Cube(const Graph& graph):g(graph),n(g.V),L(g.L),left(n),right(n),z(n){
        for(int i=0;i<n;++i){z[i]=i%L;left[i]=std::clamp(L/4.-z[i],0.,1.);right[i]=std::clamp(L/4.-(L-1-z[i]),0.,1.);}
    }
    int l1(int i,int j)const{return std::abs(i%L-j%L)+std::abs((i/L)%L-(j/L)%L)+std::abs(i/(L*L)-j/(L*L));}
};
struct Leaf {
    double v=0,q4=0,d=0,cross=0,shortcross=0,sliding=0,ktr=0,raw_switch=0,near_switch=0,loggate=0;
    std::array<double,4> span{};double smooth_switch=0,smooth_ktr=0,kernel_check=0,va=0,vb=0,d22=0,alt22=0;
    double comparisons=0,fills=0,max_degree=0,min_log=0,underflow=0,zero_repr=0,max_coupling=0,long_edges=0,spatial_length=0,clip=0,pair_error=0,log_floor=0;
};
struct Runner {
    const Cube& g;Mutable active;vector<int>path;vector<Weight> links;
    explicit Runner(const Cube& c):g(c),active(c.n){path.reserve(c.n);links.reserve(c.n);}
    double edge_score(int i,int j,double folded,Policy policy)const{
        auto const& a=active;Weight w=a.get(i,j);double Fi=folded+a.degree[i]-w.rho,Fj=1+a.degree[j]-w.rho;
        if(policy==Two){
            Fi=folded;Fj=1.;
            for(int k:a.nb[i])if(k!=j)Fi+=a.rho(i,k)*(1.+a.degree[k]-a.rho(i,k)-a.rho(k,j));
            for(int k:a.nb[j])if(k!=i)Fj+=a.rho(j,k)*(1.+a.degree[k]-a.rho(j,k)-a.rho(k,i));
        }
        // log(1-tanh^2 J) is well behaved even after tanh has rounded to one.
        double ls=-2*(w.j+std::log1p(std::exp(-2*w.j))-ln2);
        return ls+std::log(std::max(Fi,1.e-300))+std::log(std::max(Fj,1.e-300));
    }
    double saw_sum(int here,int forbidden,std::array<int,5>& used,int depth,double path_weight)const{
        double sum=path_weight;
        if(depth==4)return sum;
        for(int next:active.nb[here]){
            if(next==forbidden)continue;
            double w=path_weight*active.rho(here,next);
            if(w<.002)continue;
            bool seen=false;for(int k=0;k<=depth;++k)seen|=used[k]==next;
            if(seen)continue;
            used[depth+1]=next;sum+=saw_sum(next,forbidden,used,depth+1,w);
        }
        return sum;
    }
    Leaf run(const vector<unsigned char>&spin,Policy policy,U64 seed,bool detail=false){
        Random rng(seed);Leaf out;path.clear();links.clear();
        for(int i=0;i<g.n;++i){if(!active.nb[i].empty())throw std::runtime_error("unreleased edge");active.degree[i]=0;}
        Weight initial=Weight::from(beta);
        for(auto [i,j]:g.g.edge)active.put(i,j,initial);
        int head=0;double folded=1.;
        using Entry=std::pair<double,int>;
        vector<Entry> heap;auto comp=std::greater<Entry>();vector<double> reach(policy==Four?g.n:0);
        std::array<int,5> used{};
        for(int stage=0;stage<g.n;++stage){
            path.push_back(head);heap.clear();
            double headfield=folded;
            for(int j:active.nb[head]){
                heap.push_back({active.get(head,j).lj,j});
                if(policy==Four&&active.nb[head].size()>1){
                    used[0]=j;reach[j]=std::min(double(g.n-stage-1),saw_sum(j,head,used,0,1.));
                    headfield+=active.rho(head,j)*reach[j];
                }
            }
            std::make_heap(heap.begin(),heap.end(),comp);out.max_degree=std::max(out.max_degree,double(heap.size()));
            while(heap.size()>1){
                auto take=[&](){std::pop_heap(heap.begin(),heap.end(),comp);int x=heap.back().second;heap.pop_back();return x;};
                int u=take(),v=take();Weight a=active.get(head,u),b=active.get(head,v);
                double logr=0.;
                if(policy!=Equal){
                    auto score=[&](int j,Weight angle){
                        if(policy!=Four)return edge_score(head,j,folded,policy);
                        double ls=-2*(angle.j+std::log1p(std::exp(-2*angle.j))-ln2);
                        return ls+std::log(std::max(folded,headfield-angle.rho*reach[j]))+std::log(reach[j]);
                    };
                    double diff=score(v,b)-score(u,a);
                    logr=std::clamp(diff,-std::log(31.),std::log(31.));out.clip+=diff!=logr;
                }
                double ratio=std::exp(logr),c=ratio/(1+ratio),cp=1/(1+ratio);
                auto pos=orientation(b,ratio),neg=orientation(a,1/ratio);
                double diff=pos.logt-neg.logt,scale=std::log1p(std::exp(-std::abs(diff)));
                double lp=-std::max(0.,diff)-scale,lm=std::min(0.,diff)-scale;
                bool A=spin[head]==spin[u],B=spin[head]==spin[v];
                double p=lp+logfactor(pos,c*A+cp*(!B)),m=lm+logfactor(neg,cp*B+c*(!A));
                double norm=lsum(p,m);out.pair_error=std::max(out.pair_error,std::abs(norm));
                bool plus=p<m?draw_log(rng,p-norm):!draw_log(rng,m-norm);
                const Report&o=plus?pos:neg;int keep=plus?u:v,drop=plus?v:u;
                if(trace)*trace<<"R,"<<head<<','<<u<<','<<v<<','<<c<<','<<pos.logt<<','<<neg.logt<<','<<plus<<','<<o.increment.lj<<','<<o.fill.lj<<'\n';
                out.loggate-=plus?p-norm:m-norm;out.comparisons++;
                Weight survivor=active.get(head,keep),discarded=active.get(head,drop);
                active.remove(head,drop);Weight kept=add(survivor,o.increment);
                active.put(head,keep,kept);bool old=active.live(keep,drop);
                double old_transfer=active.rho(keep,drop);
                Weight connected=old?add(active.get(keep,drop),o.fill):o.fill;
                active.put(keep,drop,connected);out.fills+=!old;
                if(policy==Four){
                    headfield-=survivor.rho*reach[keep]+discarded.rho*reach[drop];
                    reach[keep]=std::min(double(g.n-stage-1),reach[keep]+(connected.rho-old_transfer)*reach[drop]);
                    headfield+=kept.rho*reach[keep];
                }
                out.min_log=std::min(out.min_log,o.fill.lj);out.underflow+=o.fill.j==0.;
                out.max_coupling=std::max(out.max_coupling,kept.j);
                heap.push_back({kept.lj,keep});std::push_heap(heap.begin(),heap.end(),comp);
            }
            if(heap.empty()){if(stage+1!=g.n)throw std::runtime_error("structural disconnection");break;}
            int next=heap[0].second;
            Weight edge=active.get(head,next);links.push_back(edge);folded=1+edge.rho*folded;
            out.zero_repr+=edge.rho==0.;active.remove(head,next);head=next;
        }
        if(path.size()!=size_t(g.n)||links.size()+1!=path.size())throw std::runtime_error("incomplete chain");
        if(trace){*trace<<"P";for(int i:path)*trace<<','<<i;*trace<<'\n'<<"H";for(auto e:links)*trace<<','<<e.lj;*trace<<'\n';}
        realize(out);if(detail)geometry_moments(out);return out;
    }
    void geometry_moments(Leaf&o)const{
        constexpr std::array<double,4> cut{.5,1.,2.,4.};
        double h1=0,h2=0,h3=0,all=0.;
        std::array<std::array<double,4>,4> mix_m{};
        double alt[2][3]{};
        for(int l=0;l<g.n;++l){
            double r=l?links[l-1].rho:0.;h1*=r;h2*=r*r;h3*=r;
            double a=g.left[path[l]],b=g.right[path[l]],w[4]={a,b,a+b,a-b};
            for(int k=0;k<4;++k){
                auto& q=mix_m[k];double z=w[k],z2=z*z,one=q[0],two=q[1],three=q[2];
                q[3]+=z2*z2+4*z2*z*r*one+6*z2*two+4*z*r*three;
                q[2]=z2*z+3*z2*r*one+3*z*two+r*three;q[1]+=z2+2*z*r*one;q[0]=z+r*one;
            }
            for(int k=0;k<2;++k){
                auto& q=alt[k];double left=k?b:a,right=k?a:b;
                q[0]*=r;q[1]*=r*r;q[2]*=r;
                o.alt22+=8*right*q[2];q[2]+=left*q[1];q[1]+=right*q[0];q[0]+=left;
            }
            all+=h3+h2/2+h1/6+1./24;
            h3+=h2+h1/2+1./6;h2+=h1+.5;h1+=1.;
            for(double& q:o.span)q+=2.;
            double one=1.,two=.5,three=1./6,distance=0.;
            for(int i=l-1;i>=0;--i){
                distance+=heat(links[i]);if(distance>cut.back())break;
                r=links[i].rho;one*=r;two*=r*r;three*=r;
                double added=48*(three+two/2+one/6);
                for(size_t t=0;t<cut.size();++t)if(distance<=cut[t])o.span[t]+=added;
                three+=two+one/2;two+=one;
            }
        }
        double n2=double(g.n)*g.n;
        for(double& q:o.span)q/=n2;
        auto d4=[&](int k){auto q=mix_m[k];return 3*q[1]*q[1]-q[3];};
        o.va=mix_m[0][1]/g.n;o.vb=mix_m[1][1]/g.n;
        o.d22=(d4(2)+d4(3)-2*d4(0)-2*d4(1))/(12*n2);o.alt22/=n2;
        if(o.alt22 < -1.e-12 || o.alt22>o.d22+1.e-10)throw std::runtime_error("invalid alternating mixed kernel");
        o.kernel_check=std::abs(48*all/n2-o.d)/std::max(o.d,1.);
        if(o.kernel_check>2.e-9)throw std::runtime_error("unrestricted fourth kernel disagrees with chain moments");
        int lower=g.L/4;double frac=g.L/4.-lower;
        for(int a=0;a<2;++a)for(int b=0;b<2;++b){
            int prev=0;double bridge=0.,K=0.,tr=0.;
            for(int i=0;i<g.n;++i){
                if(i)bridge*=links[i-1].rho;
                int z=g.z[path[i]],label=z<lower+a?-1:(z>=g.L-lower-b?1:0);
                if(label){if(prev&&label!=prev){++K;tr+=bridge*bridge;}prev=label;bridge=1.;}
            }
            double w=(a?frac:1-frac)*(b?frac:1-frac);o.smooth_switch+=w*K;o.smooth_ktr+=w*tr;
        }
    }
    void realize(Leaf&o){
        double r1=0,v=0,r3=0,q4=0,fa=0,fb=0,cross=0,shortcross=0;
        int previous=0;double last_bridge=0.;
        vector<double> times(g.n);int first=0;double time=0.;
        for(int j=0;j<g.n;++j){
            int i=path[j];double tr=j?links[j-1].rho:0.,gap=j?heat(links[j-1]):0.;
            if(j){int d=g.l1(i,path[j-1]);o.long_edges+=d>1;o.spatial_length+=d;}
            double old1=r1,old2=v,old3=r3;
            q4+=1.+4*tr*old1+6*old2+4*tr*old3;r3=1+3*tr*old1+3*old2+tr*old3;
            v+=1+2*tr*old1;r1=1+tr*old1;
            fa*=tr;fb*=tr;double l=g.left[i],r=g.right[i];cross+=l*fb+r*fa;fa+=l;fb+=r;
            if(j)last_bridge*=tr;
            int color=l>0?-1:(r>0?1:0);
            if(color){
                if(previous && color!=previous){o.raw_switch++;o.ktr+=last_bridge*last_bridge;o.near_switch+=last_bridge>=std::exp(-1.);}
                previous=color;last_bridge=1.;
            }
            if(gap>1.){first=j;time=0.;}else time+=gap;
            times[j]=time;
            while(first<j&&time-times[first]>1.)++first;
            o.sliding=std::max(o.sliding,double(j-first+1));
            if(l>0||r>0)for(int k=first;k<j;++k){
                int b=path[k];if(l*g.right[b]+r*g.left[b]>0.)shortcross+=(l*g.right[b]+r*g.left[b])*std::exp(times[k]-time);
            }
        }
        o.v=v/g.n;o.q4=q4/(double(g.n)*g.n);o.d=(3*v*v-q4)/(double(g.n)*g.n);o.cross=cross/g.n;o.shortcross=shortcross/g.n;
    }
};
struct Reference {
    const Cube& c;DSU ds;vector<unsigned char>s,color;vector<double>ma,mb;
    explicit Reference(const Cube& geom):c(geom),ds(c.n),s(c.n),color(c.n),ma(c.n),mb(c.n){}
    std::array<double,4> spatial(const vector<unsigned char>& q,Random& rng){
        ds.clear();const U64 gate=threshold(-std::expm1(-2.L*beta));
        for(auto [u,v]:c.g.edge)if(q[u]==q[v]&&rng.next()<gate)ds.join(u,v);
        std::fill(ma.begin(),ma.end(),0.);std::fill(mb.begin(),mb.end(),0.);
        for(int i=0;i<c.n;++i){int root=ds.root(i);ma[root]+=c.left[i];mb[root]+=c.right[i];}
        double va=0,vb=0,cov=0,same=0;
        for(int i=0;i<c.n;++i)if(ds.p[i]<0){double a=ma[i],b=mb[i];va+=a*a;vb+=b*b;cov+=a*b;same+=a*a*b*b;}
        return {va/c.n,vb/c.n,cov/c.n,(va*vb+2*cov*cov-2*same)/(double(c.n)*c.n)};
    }
    std::array<double,3> step(Random& rng){
        ds.clear();const U64 gate=threshold(-std::expm1(-2.L*beta));
        for(auto [u,v]:c.g.edge)if(s[u]==s[v]&&rng.next()<gate)ds.join(u,v);
        std::fill(ma.begin(),ma.end(),0.);std::fill(mb.begin(),mb.end(),0.);
        for(int i=0;i<c.n;++i){int p=ds.root(i);ma[p]+=c.left[i];mb[p]+=c.right[i];}
        double two=0,four=0,corr=0;
        for(int i=0;i<c.n;++i)if(ds.p[i]<0){double sz=ds.p[i],sq=sz*sz;two+=sq;four+=sq*sq;corr+=ma[i]*mb[i];color[i]=rng.next()>>63;}
        for(int i=0;i<c.n;++i)s[i]=color[ds.root(i)];
        return {two/c.n,(3*two*two-2*four)/(double(c.n)*c.n),corr/c.n};
    }
};
const char* header="L,rep,policy,depth,q_m2,q_m4,v,q4,d,cross,shortcross,sliding,ktr,switches,near_switch,report_entropy,comparisons,fills,max_degree,min_logJ,fill_underflow,chain_zero_repr,maxJ,long_edges,length,clamped,normalization_error,cpu";
}
int main(int argc,char**argv){using namespace forest_policy;try{
    if(argc==3&&std::string(argv[1])=="fixed"){
        std::ifstream input(argv[2]);int L;std::cout<<std::setprecision(17)<<"v,d,cross,dspan05,dspan1,dspan2,dspan4,va,vb,d22,alt22,smooth_switch,smooth_ktr\n";
        while(input>>L){
            Graph g((L-1)/2);Cube c(g);Runner r(c);r.path.resize(c.n);
            for(auto& j:r.path)input>>j;
            for(int i=0;i<c.n-1;++i){double v;input>>v;r.links.push_back(Weight::from_log(v));}
            if(!input)throw std::runtime_error("incomplete saved chain");
            Leaf z;r.realize(z);r.geometry_moments(z);std::cout<<z.v<<','<<z.d<<','<<z.cross;
            for(double x:z.span)std::cout<<','<<x;
            std::cout<<','<<z.va<<','<<z.vb<<','<<z.d22<<','<<z.alt22<<','<<z.smooth_switch<<','<<z.smooth_ktr<<'\n';
        }return 0;
    }
    if(argc==2&&std::string(argv[1])=="kernels"){
        std::cout<<std::setprecision(17)<<"logJ,odds,log_delta,log_fill,log_t,log_one_minus_t\n";
        for(double j:{-10000.,-850.,-400.,-30.,-4.,-1.,1.,4.,7.})for(double odds:{1./31,1.,31.}){
            auto o=orientation(Weight::from_log(j),odds);
            std::cout<<j<<','<<odds<<','<<o.increment.lj<<','<<o.fill.lj<<','<<o.logt<<','<<o.log_one_minus_t<<'\n';
        }return 0;
    }
    if(argc!=7)throw std::invalid_argument("mode R first count seed_prefix draws_or_policies");
    std::string mode=argv[1];int R=std::stoi(argv[2]),first=std::stoi(argv[3]),count=std::stoi(argv[4]);
    U64 seed=std::stoull(argv[5]);std::string spec=argv[6];
    std::ofstream archived_paths;
    if(auto name=std::getenv("FOREST_POLICY_PATHS")){
        archived_paths.open(name,std::ios::binary);archived_paths.write("FPATH01\n",8);
        if(!archived_paths)throw std::runtime_error("cannot open full path archive");
    }
    std::ofstream monitor;if(auto p=std::getenv("FOREST_POLICY_TRACE")){monitor.open(p);monitor<<std::setprecision(17);trace=&monitor;}
    if(mode!="ref"&&mode!="spin"&&mode!="leaf"&&mode!="detail")throw std::invalid_argument("unknown experiment mode");
    Graph graph(R);Cube cube(graph);Law law("base",0);Simulation prepare(graph,law,seed);
    std::unique_ptr<Runner> forest;if(mode=="leaf"||mode=="detail")forest=std::make_unique<Runner>(cube);
    Reference reference(cube);
    std::cout<<std::setprecision(16);
    if(mode=="spin")std::cout<<"L,rep,depth,site_bits\n";else if(mode=="ref")std::cout<<"L,rep,depth,steps,chi,q4,cross,cpu\n";else std::cout<<header<<(mode=="detail"?",dspan05,dspan1,dspan2,dspan4,smooth_switch,smooth_ktr,kernel_check,va,vb,d22,alt22,fk_va,fk_vb,fk_c,fk_m22":"")<<'\n';
    for(int rep=first;rep<first+count;++rep){
        double tic=cpu();U64 master=mix(seed^mix(rep+0x318d61b2ULL)^mix(0x159d2f17ULL+graph.L));
        int depth=prepare.initialize(mix(master^0xf206a457712b8ea1ULL),"exact");
        if(mode=="spin"){
            std::cout<<graph.L<<','<<rep<<','<<depth<<',';for(auto bit:prepare.s)std::cout<<int(bit);std::cout<<'\n';continue;
        }
        if(mode=="ref"){
            reference.s=prepare.s;Random rng(mix(master^0x3172d9f0178ced69ULL));int steps=std::stoi(spec);std::array<double,3> sum{};
            for(int k=0;k<steps;++k){auto row=reference.step(rng);for(int j=0;j<3;++j)sum[j]+=row[j];}
            std::cout<<graph.L<<','<<rep<<','<<depth<<','<<steps;for(double a:sum)std::cout<<','<<a/steps;std::cout<<','<<cpu()-tic<<'\n';continue;
        }
        double mag=0;for(auto q:prepare.s)mag+=2*q-1;
        double m2=mag*mag/graph.V;std::array<double,4> mixed_ref{};
        if(mode=="detail"){
            Random colored(mix(master^0x4b983fc523d1ea07ULL));
            for(int b=0;b<4;++b){auto mom=reference.spatial(prepare.s,colored);for(int k=0;k<4;++k)mixed_ref[k]+=mom[k]/4;}
        }
        for(unsigned p=0;p<4;++p)if(spec.find(char('0'+p))!=std::string::npos){
            if(trace){*trace<<"S,"<<graph.L<<','<<rep<<','<<names[p]<<',';for(auto q:prepare.s)*trace<<int(q);*trace<<'\n';}
            double use=cpu();Leaf z=forest->run(prepare.s,Policy(p),mix(master^0x81f9021ad33e575bULL),mode=="detail");
            if(archived_paths.is_open()&&rep<32){
                std::array<int32_t,4> dims{graph.L,rep,int(p),graph.V};
                archived_paths.write(reinterpret_cast<const char*>(dims.data()),sizeof(dims));
                vector<unsigned char> bits((graph.V+7)/8);for(int i=0;i<graph.V;++i)bits[i/8]|=prepare.s[i]<<(i%8);
                archived_paths.write(reinterpret_cast<const char*>(bits.data()),bits.size());
                static_assert(sizeof(int)==4);
                archived_paths.write(reinterpret_cast<const char*>(forest->path.data()),4*forest->path.size());
                for(auto link:forest->links)archived_paths.write(reinterpret_cast<const char*>(&link.lj),sizeof(double));
                if(!archived_paths)throw std::runtime_error("full chain write failure");
            }
            std::cout<<graph.L<<','<<rep<<','<<names[p]<<','<<depth<<','<<m2<<','<<m2*m2;
            for(double v:{z.v,z.q4,z.d,z.cross,z.shortcross,z.sliding,z.ktr,z.raw_switch,z.near_switch,z.loggate,z.comparisons,z.fills,z.max_degree,z.min_log,z.underflow,z.zero_repr,z.max_coupling,z.long_edges,z.spatial_length,z.clip,z.pair_error})std::cout<<','<<v;
            std::cout<<','<<(cpu()-use+(p==0?use-tic:0.));
            if(mode=="detail"){for(double v:z.span)std::cout<<','<<v;std::cout<<','<<z.smooth_switch<<','<<z.smooth_ktr<<','<<z.kernel_check<<','<<z.va<<','<<z.vb<<','<<z.d22<<','<<z.alt22;for(double val:mixed_ref)std::cout<<','<<val;}
            std::cout<<'\n';
        }
    }
}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}}
