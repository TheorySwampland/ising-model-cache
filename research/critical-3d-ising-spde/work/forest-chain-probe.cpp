// Fixed-variance physical comparison tree. C++20. See output/forest-chain-probe.md.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using Real=double;
using Mask=std::uint32_t;
constexpr int cap=27;
constexpr Real J0=.221654626, epsilon=1./64;
using Row=std::array<Real,cap>;
using Matrix=std::array<Row,cap>;
Real logplus(Real a,Real b) {
    return std::max(a,b)+std::log1p(std::exp(-std::abs(a-b)));
}
Real log_softplus(Real a) {
    if(a < -37.)return a;
    if(a > 37.)return std::log(a+std::log1p(std::exp(-a)));
    return std::log(std::log1p(std::exp(a)));
}
struct Bond {
    Real x=0,logx=-std::numeric_limits<Real>::infinity();
    Bond()=default;
    Bond(Real value):x(value),logx(value>0?std::log(value):-std::numeric_limits<Real>::infinity()){}
    static Bond log_value(Real a){Bond b;b.logx=a;b.x=std::exp(a);return b;}
    bool live()const{return std::isfinite(logx);}
    Real time()const {
        if(logx < -19)return -logx;
        return x<.5 ? -std::log(std::tanh(x)) : std::log1p(2/std::expm1(2*x));
    }
};
struct Acc {
    Real value=0,correction=0;
    void add(Real x){Real term=x-correction,total=value+term;correction=(total-value)-term;value=total;}
};
Bond operator+(const Bond& a,const Bond& b) {
    if(!a.live())return b;
    if(!b.live())return a;
    Bond answer;answer.x=a.x+b.x;answer.logx=logplus(a.logx,b.logx);return answer;
}
using Edges=std::array<std::array<Bond,cap>,cap>;
int pop(Mask x){return __builtin_popcount(x);}
int first(Mask x){return __builtin_ctz(x);}
struct Rng {
    std::uint64_t s,used=0;
    double uniform() {
        if(++used>=(1ULL<<30))throw std::runtime_error("reserved random counter range exhausted");
        auto x=(s+=0x9e3779b97f4a7c15ULL);
        x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
        x=(x^(x>>27))*0x94d049bb133111ebULL;
        x^=x>>31;return ((x>>11)+.5)*0x1p-53;
    }
};
Rng stream(int nx,int ny,int nz,int replicate,unsigned tag) {
    if(tag>=4 || replicate<0 || replicate>=65536)throw std::runtime_error("random stream index");
    std::uint64_t geometry=(nx-2)*64+(ny-2)*16+nz;
    std::uint64_t counter=(geometry<<48)|(std::uint64_t(replicate)<<32)|(std::uint64_t(tag)<<30);
    return {0xd0abf64a741ce1c9ULL+0x9e3779b97f4a7c15ULL*counter};
}
struct Geometry {
    int nx,ny,nz,n,original_edges=0; Row a{}; Edges init{}; std::array<int,cap> label{};
    std::array<std::vector<int>,cap> nb;
    std::array<std::vector<std::pair<Mask,Real>>,cap> queries;
    std::vector<Real> cdf;
    std::vector<std::vector<Real>> layer_cdf;
    Real var=0,d=0,cross=0,entropy=0;
    Geometry(int x,int y,int z,const std::string& probe):nx(x),ny(y),nz(z),n(x*y*z) {
        if(n>cap || n<4)throw std::invalid_argument("graph size");
        auto edge=[&](int i,int j){init[i][j]=init[j][i]=J0;nb[i].push_back(j);nb[j].push_back(i);++original_edges;};
        for(int l=0;l<n;++l) {
            auto u=xyz(l);
            if(u[0]>0)edge(l,l-1);
            if(u[1]>0)edge(l,l-x);
            if(u[2]>0)edge(l,l-x*y);
            int width=std::max(1,z/3);
            label[l]=u[2]<width ? -1 : (u[2]>=z-width ? 1 : 0);
            a[l]=1;
            if(probe=="lobes" && (l==0||l==n-1)) a[l]=4;
            if(probe!="flat"&&probe!="lobes")throw std::invalid_argument("probe");
        }
        if(n>24)transfer_initial();
        else {
          Acc sum,m2,m4,ab,mean_e;
          for(Mask s=0;s<(Mask(1)<<(n-1));++s) {
            Mask q=s<<1;int energy=0;Real mag=0,l=0,r=0;
            for(int i=0;i<n;++i) {
                int qi=(q>>i&1)?-1:1;mag+=a[i]*qi;
                if(label[i]<0)l+=a[i]*qi;
                if(label[i]>0)r+=a[i]*qi;
                for(int j:nb[i])if(j<i)energy+=qi*((q>>j&1)?-1:1);
            }
            Real w=std::exp(J0*energy);sum.add(w);m2.add(w*mag*mag);m4.add(w*std::pow(mag,4));
            ab.add(w*l*r);mean_e.add(w*energy);cdf.push_back(sum.value);
        }
          var=m2.value/sum.value;d=3-m4.value/(sum.value*var*var);cross=ab.value/(sum.value*var);
          entropy=(std::log(2*sum.value)-J0*mean_e.value/sum.value)/std::log(2.);
          for(auto& t:cdf)t/=sum.value;
        }
        for(int i=0;i<n;++i) {
            Real c=std::pow(std::cosh(J0),nb[i].size());
            for(Mask s=0;s<(1U<<nb[i].size());++s) {
                Mask sites=0;
                for(unsigned j=0;j<nb[i].size();++j) if(s>>j&1)sites^=(1U<<i)|(1U<<nb[i][j]);
                queries[i].push_back({sites,c*std::pow(std::tanh(J0),pop(s))});
            }
        }
    }
    std::array<int,3> xyz(int v)const{return {v%nx,(v/nx)%ny,v/(nx*ny)};}
    int distance(int i,int j) const {auto a=xyz(i),b=xyz(j);return std::abs(a[0]-b[0])+std::abs(a[1]-b[1])+std::abs(a[2]-b[2]);}
    void transfer_initial() {
        int width=nx*ny,ns=1<<width;
        if(width>9)throw std::runtime_error("full cube requires cross section at most nine");
        std::vector<int> intra(ns);std::vector<Real> base(ns),transfer(ns*ns);
        for(int s=0;s<ns;++s) {
            for(int i=0;i<width;++i)for(int j:nb[i])if(j<i)
                intra[s]+=1-2*((s>>i^s>>j)&1);
            base[s]=std::exp(J0*intra[s]);
            for(int t=0;t<ns;++t)transfer[t*ns+s]=std::exp(J0*(intra[s]+width-2*pop(t^s)));
        }
        std::vector<std::array<Real,9>> v(ns),sum(ns);
        for(int layer=0;layer<nz;++layer) {
            if(layer==0)for(int s=0;s<ns;++s){sum[s][0]=base[s];sum[s][8]=base[s]*intra[s];}
            else {
                std::fill(sum.begin(),sum.end(),std::array<Real,9>{});
                for(int prev=0;prev<ns;++prev)for(int s=0;s<ns;++s) {
                    Real w=transfer[prev*ns+s];
                    for(int k=0;k<9;++k)sum[s][k]+=w*v[prev][k];
                    sum[s][8]+=w*v[prev][0]*(intra[s]+width-2*pop(prev^s));
                }
            }
            for(int s=0;s<ns;++s) {
                Real m=0,l=0,r=0;
                for(int i=0;i<width;++i){int t=layer*width+i;Real x=a[t]*(1-2*((s>>i)&1));m+=x;
                    if(label[t]<0)l+=x;
                    if(label[t]>0)r+=x;
                }
                auto old=sum[s];Real m2=m*m;
                v[s]={old[0],old[1]+m*old[0],old[2]+2*m*old[1]+m2*old[0],
                    old[3]+3*m*old[2]+3*m2*old[1]+m2*m*old[0],
                    old[4]+4*m*old[3]+6*m2*old[2]+4*m2*m*old[1]+m2*m2*old[0],
                    old[5]+l*old[0],old[6]+r*old[0],old[7]+l*old[6]+r*old[5]+l*r*old[0],old[8]};
            }
        }
        std::array<Real,9> moments{};for(auto& row:v)for(int k=0;k<9;++k)moments[k]+=row[k];
        var=moments[2]/moments[0];d=3-moments[4]/(moments[0]*var*var);cross=moments[7]/(moments[0]*var);
        entropy=(std::log(moments[0])-J0*moments[8]/moments[0])/std::log(2.);
        layer_cdf.resize(nz);std::vector<Real> future(ns,1),next(ns);
        for(int layer=nz-1;layer>0;--layer) {
            auto& arr=layer_cdf[layer];arr.resize(ns*ns);
            for(int p=0;p<ns;++p){Acc acc;
                for(int s=0;s<ns;++s){acc.add(transfer[p*ns+s]*future[s]);arr[p*ns+s]=acc.value;}
                next[p]=acc.value;for(int s=0;s<ns;++s)arr[p*ns+s]/=acc.value;
            }
            future.swap(next);
        }
        Acc acc;
        for(int s=0;s<ns;++s){acc.add(base[s]*future[s]);cdf.push_back(acc.value);}
        for(auto& w:cdf)w/=acc.value;
    }
    Mask sample(Rng& rng)const {
        if(n<=24)return Mask(2*std::distance(cdf.begin(),std::lower_bound(cdf.begin(),cdf.end(),rng.uniform())));
        int width=nx*ny,ns=1<<width;
        int s=std::lower_bound(cdf.begin(),cdf.end(),rng.uniform())-cdf.begin();Mask spin=s;
        for(int l=1;l<nz;++l){auto begin=layer_cdf[l].begin()+s*ns;
            s=std::lower_bound(begin,begin+ns,rng.uniform())-begin;spin|=Mask(s)<<(l*width);}
        return spin;
    }
};
struct State {
    Edges j{};Row a{},heat{};std::array<int,cap> path{},reads{};
    Mask active=0;int head=0,used=0,side=-1,coins=0,fill=0;
    Real offset=0,logp=0;unsigned prefix=1;
};
struct Star {
    std::vector<int> id;std::vector<Bond> j;std::vector<Real> w,y;
};
struct Orient {
    Real v,t,one_minus_t,logt;Bond inc,link;Real c,cp,z=1;
    Real factor(bool neg_keep,bool neg_drop) const {
        // 1+t(c X-c' Z), with two nonnegative terms even in nearly pinned states.
        return one_minus_t+2*t*(c*(!neg_keep)+cp*neg_drop);
    }
};
struct Action {
    int u,v;Orient plus,minus;Real prior,prior_minus,prob,prob_minus,logprob,logprob_minus;
};
struct Stats {
    Real T,positive,negative;
};
Stats stats(const Star& s,int i) {
    Real p[2]{},y[2]{};
    for(unsigned k=0;k<s.w.size();++k) {unsigned bit=(k>>i)&1;p[bit]+=s.w[k];y[bit]+=s.y[k];}
    Real gap=y[0]/p[0]-y[1]/p[1],sum=p[0]+p[1];
    if(!(gap>0 && p[0]>0 && p[1]>0))throw std::runtime_error("conditional covariance lost precision");
    return {2*(p[0]/sum)*(p[1]/sum)*gap,p[0]/sum,p[1]/sum};
}
Orient orient(Real c,Real cp,Bond drop) {
    const Real lc=std::log(c),lp=std::log(cp),ln2=std::log(2.),ln4=2*ln2;
    Real lo=drop.logx < -620 ? ln4+drop.logx : std::log(-std::expm1(-4*drop.x));
    Real la=lc+lo,lb=ln2+lp-2*drop.x;
    Real lh=std::max(la,lb)+.5*std::log1p(std::exp(-2*std::abs(la-lb)));
    Real lv=std::min(0.,ln2+lp-4*drop.x-logplus(lh,la)),v=std::exp(lv);
    Real ldelta=v>.5?lo+logplus(lp,lc+lv)-lp-std::log1p(v):std::log1p(-v);
    Real lt=ldelta-std::log1p(v);
    auto inc=Bond::log_value(log_softplus(lc+lo-lp-lv)-ln4);
    auto link=Bond::log_value(log_softplus(lc+lp+2*ldelta-lv)-ln4);
    return {v,std::exp(lt),2*v/(1+v),lt,inc,link,c,cp,1};
}
Action action(const Star& s,int u,int v,const Stats& x,const Stats& y) {
    Real c=y.T/(x.T+y.T),cp=x.T/(x.T+y.T);
    auto plus=orient(c,cp,s.j[v]),minus=orient(cp,c,s.j[u]);
    plus.z=plus.one_minus_t+2*plus.t*(c*x.positive+cp*y.negative);
    minus.z=minus.one_minus_t+2*minus.t*(cp*y.positive+c*x.negative);
    Real ratio=std::exp(-std::abs(plus.logt-minus.logt));
    Real prior=(minus.logt>=plus.logt?1.:ratio)/(1+ratio);
    Real prior_minus=(minus.logt>=plus.logt?ratio:1.)/(1+ratio);
    Real lprior=std::min(0.,minus.logt-plus.logt)-std::log1p(ratio);
    Real lprior_minus=std::min(0.,plus.logt-minus.logt)-std::log1p(ratio);
    Real p1=prior*plus.z,p2=prior_minus*minus.z;
    if(!(std::abs(p1+p2-1)<2e-11 && p1>=0 && p2>=0))throw std::runtime_error("branch probabilities");
    return {u,v,plus,minus,prior,prior_minus,p1/(p1+p2),p2/(p1+p2),
            lprior+std::log(plus.z)-std::log(p1+p2),lprior_minus+std::log(minus.z)-std::log(p1+p2)};
}
Star after(const Star& s,int keep,int drop,const Orient& o) {
    Star out;
    for(int j=0;j<int(s.id.size());++j) if(j!=drop) {
        out.id.push_back(s.id[j]);out.j.push_back(j==keep?s.j[j]+o.inc:s.j[j]);
    }
    unsigned bit=1U<<drop,low=bit-1;
    out.w.assign(s.w.size()/2,0);out.y=out.w;
    for(unsigned k=0;k<s.w.size();++k) {
        unsigned b=(k&low)|((k>>(drop+1))<<drop);
        Real f=o.factor(k>>keep&1,k>>drop&1)/o.z;
        out.w[b]+=s.w[k]*f;out.y[b]+=s.y[k]*f;
    }
    return out;
}
enum class Policy {Lex,HeatHigh,HeatLow,RawHigh,RollHigh,RollLow,WindowHigh,WindowLow,SwitchHigh,SwitchLow,
                   ClockHigh,ClockLow,CaptureHigh,CaptureLow};
Policy policy(const std::string& p) {
    if(p=="lex")return Policy::Lex;
    if(p=="heat-high")return Policy::HeatHigh;
    if(p=="heat-low")return Policy::HeatLow;
    if(p=="raw-high")return Policy::RawHigh;
    if(p=="roll-high")return Policy::RollHigh;
    if(p=="roll-low")return Policy::RollLow;
    if(p=="window-high")return Policy::WindowHigh;
    if(p=="window-low")return Policy::WindowLow;
    if(p=="switch-high")return Policy::SwitchHigh;
    if(p=="switch-low")return Policy::SwitchLow;
    if(p=="clock-high")return Policy::ClockHigh;
    if(p=="clock-low")return Policy::ClockLow;
    if(p=="capture-high")return Policy::CaptureHigh;
    if(p=="capture-low")return Policy::CaptureLow;
    throw std::invalid_argument("policy");
}
struct Choice {Action a;Real value;};
Real utility(int vertex,Bond j,int side,const Geometry& g,Policy p) {
    Real height=Real(g.xyz(vertex)[2])/(g.nz-1);
    return (side<0?height:1-height)*(p==Policy::RawHigh?1:std::tanh(j.x));
}
Choice select(const Star& s,int side,const Geometry& g,Policy p) {
    int d=s.id.size(); std::vector<Stats> tx;
    for(int i=0;i<d;++i)tx.push_back(stats(s,i));
    auto initial=action(s,0,1,tx[0],tx[1]);
    if(p==Policy::Lex)return {initial,0};
    Choice best{initial,p==Policy::HeatLow?1e99:-1e99};
    for(int i=0;i<d;++i)for(int j=i+1;j<d;++j) {
        auto a=action(s,i,j,tx[i],tx[j]);
        auto value=[&](int keep,int drop,const Orient& o) {
            if(d==2)return utility(s.id[keep],s.j[keep]+o.inc,side,g,p);
            if(d<=4)return select(after(s,keep,drop,o),side,g,p).value;
            Real total=0,weighted=0,maxlog=-std::numeric_limits<Real>::infinity();
            for(int k=0;k<d;++k)if(k!=drop) {
                Bond j=k==keep?s.j[k]+o.inc:s.j[k];
                maxlog=std::max(maxlog,-j.time());
            }
            for(int k=0;k<d;++k)if(k!=drop) {
                Bond coupling=k==keep?s.j[k]+o.inc:s.j[k];
                Real w=std::exp(-coupling.time()-maxlog);
                total+=w;weighted+=w*utility(s.id[k],coupling,side,g,p);
            }
            return weighted/total;
        };
        Real v=a.prob*value(i,j,a.plus)+a.prob_minus*value(j,i,a.minus);
        // Lexicographic tie rule on expected reward rounded at a fixed, physical scale.
        auto score=std::llround(v*1e10);
        if((i==0&&j==1)||(p==Policy::HeatLow?score<std::llround(best.value*1e10):score>std::llround(best.value*1e10)))
            best={a,v};
    }
    return best;
}
const char* fields[]={"var_ratio","binder","thermal_sq","thermal_four","max_window","sliding_four",
    "cross_cov","switches","heated_switches","alt_four","two_two_four","raw_alt","reports","new_edges",
    "long_edges","max_edge","thermal_length","record_bits","chain_entropy","gate_fresh","gate_cache",
    "sites_read","first_cross_heat","D_window","nonlocal_reports","max_report_span",
    "window_ge_04","window_ge_06","window_ge_08","compact_revisit"};
constexpr int nmetric=sizeof(fields)/sizeof(fields[0]);
using Metrics=std::array<Real,nmetric>;
struct Runner {
    const Geometry& g;Policy rule;bool exhaustive;int block_size;bool only_alt=false;int tail=0;
    Real alt_value=0,window_value=0,switch_value=0,clock_value=0,capture_value=0,tail_reports=0,tail_mass=0;
    std::array<Real,16> tail_batch{};
    bool interface_report=false;std::array<Real,10> interface_batch{};
    std::uint64_t leaves=0;Real mass=0,max_var_error=0,min_ratio=1,min_t=0,min_v=1,max_j=0;
    Real read_wait=0,cache_wait=0,block_wait=0,block_cache=0;
    Metrics totals{},batch{};Mask hidden=0,seen=0;Rng branch_rng{},gate_rng{};
    std::map<unsigned,Star> prefix_stars;
    std::ostream* trace=nullptr;
    std::ostream* audit=nullptr;int audit_index=-1,rep_index=-1;
    Runner(const Geometry& g,Policy p,bool exact,int batch):g(g),rule(p),exhaustive(exact),block_size(batch){}
    Star make_star(const State& st) {
        Star s;std::vector<int> ids{st.head};std::vector<int> local;
        for(int i=0;i<g.n;++i)if(i!=st.head&&(st.active>>i&1)) {
            if(st.j[st.head][i].live()) {local.push_back(ids.size()-1);s.id.push_back(i);s.j.push_back(st.j[st.head][i]);}
            ids.push_back(i);
        }
        int m=ids.size(),count=1<<(m-1);unsigned d=s.id.size();
        s.w.assign(1U<<d,0);s.y=s.w;
        int table_size=g.n>24?1:count;
        std::vector<Real> energy(table_size),mag(table_size);
        std::vector<unsigned> key(table_size);
        std::vector<std::vector<std::pair<int,Real>>> neighbors(m);
        std::vector<unsigned> keybit(m);
        for(unsigned k=0;k<d;++k)keybit[local[k]+1]=1U<<k;
        for(int i=0;i<m;++i) {
            mag[0]+=st.a[ids[i]];
            for(int j=0;j<m;++j)if(st.j[ids[i]][ids[j]].live())neighbors[i].push_back({j,st.j[ids[i]][ids[j]].x});
        }
        Real total=0,total_y=0;
        if(g.n>24) {
            // Stream Gray states; refresh the exact graph energy regularly to bound drift.
            unsigned state=0,pattern=0;Real e=0,source=mag[0];
            for(unsigned it=0;it<unsigned(count);++it) {
                if(it) {
                    unsigned u=first(it)+1,bit=1U<<u;
                    int sign=(state&bit)?-1:1;Real field=0;
                    for(auto [j,edge]:neighbors[u])field+=(state>>j&1)?-edge:edge;
                    e-=2*sign*field;source-=2*sign*st.a[ids[u]];state^=bit;pattern^=keybit[u];
                    if(!(it&1023U)) {
                        e=source=0;
                        for(int j=0;j<m;++j){
                            source+=(state>>j&1)?-st.a[ids[j]]:st.a[ids[j]];
                            for(auto [k,edge]:neighbors[j])if(k<j&&((state>>j^state>>k)&1))e-=2*edge;
                        }
                    }
                }
                Real w=std::exp(e),wy=w*source*source;s.w[pattern]+=w;s.y[pattern]+=wy;total+=w;total_y+=wy;
            }
        } else for(unsigned a=0;a<unsigned(count);++a) {
            if(a) {
                unsigned u=first(a)+1,previous=a&(a-1);
                Real local_sum=0;
                for(auto [v,j]:neighbors[u]) local_sum+=((previous<<1)>>v&1)?-j:j;
                energy[a]=energy[previous]-2*local_sum;
                mag[a]=mag[previous]-2*st.a[ids[u]];
                key[a]=key[previous]|keybit[u];
            }
            Real w=std::exp(energy[a]),wy=w*mag[a]*mag[a];
            s.w[key[a]]+=w;s.y[key[a]]+=wy;total+=w;total_y+=wy;
        }
        max_var_error=std::max(max_var_error,std::abs((total_y/total+st.offset)/g.var-1));
        for(unsigned k=0;k<s.w.size();++k){s.w[k]/=total;s.y[k]/=total;}
        return s;
    }
    void measure(const State& st,Real w,int nonlocal,int span) {
        const int n=g.n;
        if(only_alt) {
            Real one[2]{},two[2]{},three[2]{},alt=0,clock=0,bin=0,window=0,last=0;
            Real previous_visit=0,heated_jumps=0;int prior=0,jumps=0;
            for(int k=0;k<n;++k) {
                Real heat=k?std::exp(-st.heat[k-1]):1;int i=st.path[k];Real x=g.a[i];
                if(k)clock+=st.heat[k-1];
                if(g.label[i]) {
                    if(prior&&g.label[i]!=prior){++jumps;heated_jumps+=std::exp(previous_visit-clock);}
                    prior=g.label[i];previous_visit=clock;
                }
                if(std::floor(clock)!=last){window+=std::pow(bin,4);bin=0;last=std::floor(clock);}
                bin+=x;
                for(int type=0;type<2;++type) {
                    int sign=type?1:-1;
                    one[type]*=heat;two[type]*=heat*heat;three[type]*=heat;
                    if(g.label[i]==sign){three[type]+=x*two[type];one[type]+=x;}
                    if(g.label[i]==-sign){alt+=x*three[type];two[type]+=x*one[type];}
                }
            }
            window+=std::pow(bin,4);
            alt_value+=48*w*alt/(g.var*g.var);window_value+=w*window/(g.var*g.var);
            switch_value+=w*jumps;
            clock_value+=w*heated_jumps;capture_value+=w*(heated_jumps<=1);
            tail_reports+=w*st.coins;tail_mass+=w;++leaves;
            return;
        }
        std::array<Real,cap> time{},a{};
        std::array<int,cap> position{};
        std::map<Real,Real> bins;
        std::array<Real,5> moments{1,0,0,0,0};
        Real chain_entropy=1;int long_edges=0,max_edge=0;
        Matrix cov{};
        for(int i=0;i<n;++i) {
            int site=st.path[i];position[site]=i;a[i]=g.a[site];
            Real h=i?std::exp(-st.heat[i-1]):1;
            if(i) {
                time[i]=time[i-1]+st.heat[i-1];
                int length=g.distance(st.path[i-1],site);
                long_edges+=length>1;max_edge=std::max(max_edge,length);
                Real q=-std::expm1(-st.heat[i-1])/2;
                if(q>0)chain_entropy-=q*std::log2(q)+(1-q)*std::log2(1-q);
            }
            auto old=moments;Real x=a[i],x2=x*x;
            moments[1]=x+h*old[1];moments[2]=x2+2*x*h*old[1]+old[2];
            moments[3]=x*x2+3*x2*h*old[1]+3*x*old[2]+h*old[3];
            moments[4]=x2*x2+4*x*x2*h*old[1]+6*x2*old[2]+4*x*h*old[3]+old[4];
            if(time[i]>1e10)throw std::runtime_error("unit-window origin needs extra precision");
            bins[std::floor(time[i])]+=x;
            for(int j=0;j<=i;++j)cov[j][i]=std::exp(time[j]-time[i]);
        }
        Real V=moments[2],V0=g.var,D=(3*V*V-moments[4])/(V0*V0);
        max_var_error=std::max(max_var_error,std::abs(V/V0-1));
        Real window2=0,window4=0,maxmass=0,slide=0,cross=0,heat_switch=0,first_cross=0,alt=0,two=0,dwin=0;
        int switches=0,rawalt=0,prev=-1;bool compact=false;
        for(auto [k,x]:bins){window2+=x*x;window4+=std::pow(x,4);maxmass=std::max(maxmass,x);}
        for(int i=0;i<n;++i) {
            int li=g.label[st.path[i]];
            if(li) {
                if(prev>=0&&li!=g.label[st.path[prev]]) {
                    ++switches;heat_switch+=cov[prev][i];if(switches==1)first_cross=cov[prev][i];
                }
                prev=i;
            }
            Real sum=0;
            for(int j=i;j<n;++j) {
                int lj=g.label[st.path[j]];sum+=a[j];Real dt=time[j]-time[i];
                if(li*lj==-1)cross+=a[i]*a[j]*cov[i][j];
                if(dt<1) {
                    Real q=i==j?std::pow(a[i],4):std::pow(sum,4)-std::pow(sum-a[i],4)
                              -std::pow(sum-a[j],4)+std::pow(sum-a[i]-a[j],4);
                    slide+=q*(1-dt);
                    if(li && li==lj)for(int k=i+1;k<j;++k)if(g.label[st.path[k]]==-li)compact=true;
                }
                for(int k=j;k<n;++k)for(int l=k;l<n;++l) {
                    Real core=cov[i][k]*cov[j][l]*a[i]*a[j]*a[k]*a[l];
                    bool distinct=i<j&&j<k&&k<l;
                    if(distinct) {
                        int lk=g.label[st.path[k]],ll=g.label[st.path[l]];
                        if(li&&lj&&lk&&ll&&li+lj+lk+ll==0) {
                            two+=48*core;
                            if(li==-lj&&li==lk){alt+=48*core;++rawalt;}
                        }
                    }
                    if(time[l]-time[i]<1) {
                        int mult=24;
                        if(i==l)mult=1;
                        else if(i==k||j==l)mult=4;
                        else if(i==j&&k==l)mult=6;
                        else if(i==j||j==k||k==l)mult=12;
                        dwin+=2*mult*core;
                    }
                }
            }
        }
        Real fresh=0,cached=0;int sites=0;
        for(int i=0;i<n;++i)if(st.reads[i]) {
            ++sites; Real value=0;
            for(auto [original,coeff]:g.queries[i]) {
                Mask mask=original;std::array<int,8> pos{};int k=0;
                while(mask){int v=first(mask);mask&=mask-1;pos[k++]=position[v];}
                std::sort(pos.begin(),pos.begin()+k);Real prod=1;
                for(int j=0;j<k;j+=2)prod*=cov[pos[j]][pos[j+1]];
                value+=coeff*prod;
            }
            fresh+=st.reads[i]*value/epsilon;cached+=value/epsilon;
        }
        Metrics z{V/V0,D,window2/V0,window4/(V0*V0),maxmass/std::sqrt(V0),slide/(V0*V0),
            cross/V0,Real(switches),heat_switch,alt/(V0*V0),two/(V0*V0),Real(rawalt),
            Real(st.coins),Real(st.fill),Real(long_edges),Real(max_edge),time[n-1],-st.logp/std::log(2.),
            chain_entropy,fresh,cached,Real(sites),first_cross,dwin/(V0*V0),Real(nonlocal),Real(span),
            Real(maxmass>=.4*std::sqrt(V0)),Real(maxmass>=.6*std::sqrt(V0)),
            Real(maxmass>=.8*std::sqrt(V0)),Real(compact)};
        if(z[1]+1e-10<4/std::exp(1.)*z[5] || st.coins!=g.original_edges-(g.n-1)+st.fill)
            throw std::runtime_error("leaf identity");
        if(interface_report) {
            int run=-1,previous=0;Row mass{},logs{};
            logs.fill(-std::numeric_limits<Real>::infinity());
            Real total=0,square=0;
            for(int i=0;i<n;++i) {
                int label=g.label[st.path[i]];
                if(!label)continue;
                if(label!=previous){++run;previous=label;}
                for(int j=i+1;j<n;++j)if(g.label[st.path[j]]==-label) {
                    mass[run]+=a[i]*a[j]*cov[i][j]/V0;
                    Real t=std::log(a[i]*a[j]/V0)+(time[i]-time[j]);
                    logs[run]=std::isfinite(logs[run])?logplus(logs[run],t):t;
                }
            }
            for(auto c:mass){total+=c;square+=c*c;}
            Real bound=12*square;
            if(std::abs(total-z[6])>1e-11||bound>D+1e-11||bound*switches+1e-11<12*total*total)
                throw std::runtime_error("run four-point inequality");
            Real peak=*std::max_element(logs.begin(),logs.end()),s1=0,s2=0;
            for(Real l:logs)if(std::isfinite(l)){Real v=std::exp(l-peak);s1+=v;s2+=v*v;}
            std::array<Real,10> stats{total,bound,D,Real(switches),heat_switch,s1*s1/s2,z[3],z[4],
                                     Real(heat_switch<=1),Real(std::abs(heat_switch-1)<1e-8)};
            for(unsigned k=0;k<stats.size();++k)interface_batch[k]+=stats[k];
        }
        if(audit&&rep_index==audit_index)
            *audit<<"L,"<<V<<','<<D<<','<<st.logp<<','<<z[9]<<','<<z[3]<<'\n';
        ++leaves;mass+=w;for(int k=0;k<nmetric;++k){totals[k]+=w*z[k];batch[k]+=z[k];}
        if(!exhaustive){block_wait+=read_wait;block_cache+=cache_wait;}
    }
    void physical_read(int i) {
        int x=(hidden>>i&1)?-1:1,sum=0;
        for(int j:g.nb[i])sum+=(hidden>>j&1)?-1:1;
        Real q=epsilon*std::exp(-J0*x*sum);
        Real waits=std::floor(std::log(gate_rng.uniform())/std::log1p(-q))+1;
        read_wait+=waits;
        if(!(seen>>i&1)){cache_wait+=waits;seen|=1U<<i;}
    }
    void walk(State st,Real weight,int nonlocal,int maxspan) {
        if(g.label[st.head])st.side=g.label[st.head];
        if(tail && pop(st.active)<=tail) {
            Real vals[5]{},reports[5]{},windows[5]{};
            int k=0;
            for(Policy rule:{Policy::Lex,Policy::RollHigh,Policy::RollLow,Policy::WindowHigh,Policy::WindowLow}) {
                Runner leaf(g,rule,true,1);leaf.only_alt=true;
                leaf.walk(st,1,nonlocal,maxspan);
                if(std::abs(leaf.tail_mass-1)>1e-10)throw std::runtime_error("tail mass");
                vals[k]=leaf.alt_value;reports[k]=leaf.tail_reports;windows[k]=leaf.window_value;++k;
            }
            if(vals[1]+1e-11<vals[0] || vals[2]>vals[0]+1e-11)throw std::runtime_error("policy improvement");
            if(windows[3]+1e-11<windows[0]||windows[4]>windows[0]+1e-11)throw std::runtime_error("thermal policy improvement");
            Real feed[16]{vals[0],vals[1],vals[2],vals[1]-vals[0],vals[0]-vals[2],
                    Real(vals[1]-vals[2]>1e-12),reports[0],reports[1],reports[2],windows[1],windows[2],
                    windows[0],windows[3],windows[4],windows[3]-windows[0],windows[0]-windows[4]};
            for(k=0;k<16;++k)tail_batch[k]+=feed[k];
            return;
        }
        std::vector<int> adj;
        for(int i=0;i<g.n;++i)if((st.active>>i&1)&&st.j[st.head][i].live())adj.push_back(i);
        if(adj.empty()) {
            st.path[st.used]=st.head;
            if(st.used+1!=g.n)throw std::runtime_error("disconnected active graph");
            measure(st,weight,nonlocal,maxspan);return;
        }
        if(adj.size()==1) {
            int h=st.head,j=adj[0];Real b=st.a[h],tau=st.j[h][j].time();
            st.path[st.used]=h;st.heat[st.used++]=tau;
            st.a[j]+=b*std::exp(-tau);st.offset+=b*b*(-std::expm1(-2*tau));
            st.active^=1U<<h;st.head=j;
            walk(st,weight,nonlocal,maxspan);return;
        }
        if(!exhaustive && st.prefix) {
            auto it=prefix_stars.find(st.prefix);
            if(it==prefix_stars.end())it=prefix_stars.emplace(st.prefix,make_star(st)).first;
            pivot(std::move(st),it->second,weight,nonlocal,maxspan);
        } else {
            auto s=make_star(st);
            pivot(std::move(st),s,weight,nonlocal,maxspan);
        }
    }
    void rewire(State& c,const Star& s,int keep,int drop,const Orient& o) {
        int h=c.head,j=s.id[keep],k=s.id[drop];
        c.j[h][k]=c.j[k][h]=0;
        c.j[h][j]=c.j[j][h]=c.j[h][j]+o.inc;
        c.j[j][k]=c.j[k][j]=c.j[j][k]+o.link;
        if(!(c.j[h][j].live()&&c.j[j][k].live()))throw std::runtime_error("positive edge underflow");
        max_j=std::max({max_j,c.j[h][j].x,c.j[j][k].x});
    }
    Action rollout(const State& st,const Star& s) {
        int d=s.id.size();std::vector<Stats> tx;
        for(int i=0;i<d;++i)tx.push_back(stats(s,i));
        Action best=action(s,0,1,tx[0],tx[1]);if(d==2)return best;
        Real value=0;
        for(int i=0;i<d;++i)for(int j=i+1;j<d;++j) {
            auto a=action(s,i,j,tx[i],tx[j]);Runner leaf(g,Policy::Lex,true,1);leaf.only_alt=true;
            for(bool pos:{true,false}) {
                int keep=pos?i:j,drop=pos?j:i;const auto& o=pos?a.plus:a.minus;
                State child=st;leaf.rewire(child,s,keep,drop,o);
                leaf.pivot(std::move(child),after(s,keep,drop,o),pos?a.prob:a.prob_minus,0,0);
            }
            Real outcome=(rule==Policy::WindowHigh||rule==Policy::WindowLow)?leaf.window_value:leaf.alt_value;
            if(rule==Policy::SwitchHigh||rule==Policy::SwitchLow)outcome=leaf.switch_value;
            if(rule==Policy::ClockHigh||rule==Policy::ClockLow)outcome=leaf.clock_value;
            if(rule==Policy::CaptureHigh||rule==Policy::CaptureLow)outcome=leaf.capture_value;
            bool maximize=rule==Policy::RollHigh||rule==Policy::WindowHigh||rule==Policy::SwitchHigh
                       ||rule==Policy::ClockHigh||rule==Policy::CaptureHigh;
            if((i==0&&j==1)||(maximize?outcome>value+1e-13:outcome<value-1e-13)) {
                value=outcome;best=a;
            }
        }
        return best;
    }
    void pivot(State st,const Star& s,Real weight,int nonlocal,int maxspan) {
        if(s.id.size()<2){walk(st,weight,nonlocal,maxspan);return;}
        bool planning=(rule==Policy::RollHigh||rule==Policy::RollLow||rule==Policy::WindowHigh||
                       rule==Policy::WindowLow||rule==Policy::SwitchHigh||rule==Policy::SwitchLow||
                       rule==Policy::ClockHigh||rule==Policy::ClockLow||rule==Policy::CaptureHigh||rule==Policy::CaptureLow);
        Action a=planning?rollout(st,s):select(s,st.side,g,rule).a;
        int h=st.head,u=s.id[a.u],v=s.id[a.v];
        if(trace)trace->put(char((u<<4)|v));
        Real gapcheck=std::numeric_limits<Real>::max();
        for(int k:{a.u,a.v}) {
            Stats z=stats(s,k);
            gapcheck=std::min(gapcheck,z.T/(8*z.positive*z.negative*st.a[h]*st.a[s.id[k]]));
            min_ratio=std::min(min_ratio,std::min(z.positive,z.negative));
        }
        if(gapcheck<1-2e-8)throw std::runtime_error("GKS conditional gap");
        min_t=std::min({min_t,a.plus.logt,a.minus.logt});min_v=std::min({min_v,a.plus.v,a.minus.v});
        ++st.coins;++st.reads[h];++st.reads[u];++st.reads[v];
        st.fill+=!st.j[u][v].live();
        int reach=std::max(g.distance(h,u),g.distance(h,v));
        nonlocal+=reach>1;maxspan=std::max(maxspan,reach);
        bool physical_plus=false;
        if(!exhaustive) {
            physical_read(h);physical_read(u);physical_read(v);
            bool e=(hidden>>h^hidden>>u)&1, f=(hidden>>h^hidden>>v)&1;
            Real p1=a.prior*a.plus.factor(e,f),p2=a.prior_minus*a.minus.factor(f,e);
            Real draw=branch_rng.uniform();
            physical_plus=p1<p2 ? draw<p1/(p1+p2) : draw>=p2/(p1+p2);
        }
        for(bool pos:{true,false}) {
            if(!exhaustive && pos!=physical_plus)continue;
            State c=st;const Orient& o=pos?a.plus:a.minus;
            int keep=pos?a.u:a.v,drop=pos?a.v:a.u;
            if(audit&&rep_index==audit_index)
                *audit<<"P,"<<h<<','<<u<<','<<v<<','<<pos<<','<<a.plus.logt<<','<<a.minus.logt
                      <<','<<a.logprob<<','<<a.logprob_minus<<','<<o.inc.logx<<','<<o.link.logx<<'\n';
            Real lp=pos?a.logprob:a.logprob_minus;
            // A six-vertex suffix has at most 2^10 leaves. The normalized alternating
            // objective is bounded by 2; the window objective is bounded by exp(2).
            // No positive graph coupling is discarded.
            if(only_alt && (weight==0 || std::log(weight)+lp < -600))continue;
            rewire(c,s,keep,drop,o);
            Real probability=pos?a.prob:a.prob_minus;
            if(!(probability>0))throw std::runtime_error("visited a sub-resolution branch");
            c.logp+=lp;
            c.prefix=(c.prefix && c.coins<=12)?2*c.prefix+pos:0;
            pivot(std::move(c),after(s,keep,drop,o),exhaustive?weight*probability:1,nonlocal,maxspan);
        }
    }
    void start() {
        State st;st.j=g.init;st.a=g.a;st.active=(1U<<g.n)-1;
        walk(st,1,0,0);
    }
    void simulation(int samples) {
        for(int rep=0;rep<samples;++rep) {
            rep_index=rep;
            branch_rng=stream(g.nx,g.ny,g.nz,rep,0);gate_rng=stream(g.nx,g.ny,g.nz,rep,1);
            hidden=g.sample(branch_rng);
            if(audit&&rep_index==audit_index)*audit<<"H,"<<hidden<<'\n';
            if(hidden>=1U<<g.n)throw std::runtime_error("sample boundary");
            read_wait=cache_wait=0;seen=0;start();
            if((rep+1)%block_size==0) {
                if(interface_report) {
                    std::cout<<"I,"<<(rep+1)/block_size-1;
                    for(auto v:interface_batch)std::cout<<','<<v/block_size;
                    std::cout<<'\n';interface_batch={};continue;
                }
                if(tail) {
                    std::cout<<"T,"<<(rep+1)/block_size-1;
                    for(auto v:tail_batch)std::cout<<','<<v/block_size;
                    std::cout<<'\n';tail_batch={};continue;
                }
                std::cout<<"B,"<<(rep+1)/block_size-1;
                for(auto x:batch)std::cout<<','<<x/block_size;
                std::cout<<','<<block_wait/block_size<<','<<block_cache/block_size<<'\n';
                batch={};block_wait=block_cache=0;
            }
        }
    }
};
void physical_cover(const Geometry& g,int samples,int batch) {
    const Real k=std::acosh(std::exp(J0)),bias=.25*std::tanh(k);
    std::array<Real,13> rate{};
    for(int i=-6;i<=6;++i)rate[i+6]=std::exp(-k*i);
    Real total=0,sites=0;
    for(int r=0;r<samples;++r) {
        Rng rng=stream(g.nx,g.ny,g.nz,r,2);
        Mask spin=g.sample(rng),remaining=(1U<<g.n)-1;std::array<int,cap> sign{};
        for(int i=0;i<g.n;++i)sign[i]=(spin>>i&1)?-1:1;
        int time=0,sum=0;
        while(remaining){
            ++time;std::array<int,cap> first{},second{};
            for(int i=0;i<g.n;++i)for(int j:g.nb[i])if(i<j && (remaining&((1U<<i)|(1U<<j)))) {
                Real p=.5+bias*(sign[i]+sign[j]);
                int a=rng.uniform()<p?1:-1,b=rng.uniform()<p?1:-1;
                first[i]+=a;first[j]+=a;second[i]+=b;second[j]+=b;
            }
            Mask pending=remaining;
            while(pending){int i=::first(pending);pending&=pending-1;
                Real p=epsilon*(rate[6+first[i]*sign[i]]+rate[6+second[i]*sign[i]])/2;
                if(rng.uniform()<p){remaining^=1U<<i;sum+=time;}
            }
        }
        total+=time;sites+=sum;
        if((r+1)%batch==0){
            std::cout<<"C,"<<(r+1)/batch-1<<','<<total/batch<<','<<sites/batch<<'\n';total=sites=0;
        }
    }
}
int main(int argc,char** argv) {
    try {
        if(argc!=8&&argc!=9&&argc!=10)throw std::invalid_argument("x y z probe policy samples batch [cube_trace | audit_file replicate]");
        int nx=std::stoi(argv[1]),ny=std::stoi(argv[2]),nz=std::stoi(argv[3]);
        if(nx<2||ny<2||nz<2||nx>cap||ny>cap||nz>cap)throw std::invalid_argument("free box side length");
        int n=std::stoi(argv[6]),batch=std::stoi(argv[7]);
        if(n<0||n>65536||batch<=0||(n&&n%batch))throw std::invalid_argument("invalid sample or batch size");
        Geometry g(nx,ny,nz,argv[4]);
        if(std::string(argv[5])=="cover") {
            if(!n||argc!=8)throw std::invalid_argument("invalid cover schedule");
            std::cout<<std::setprecision(17);physical_cover(g,n,batch);return 0;
        }
        int tail=std::string(argv[5])=="tail"?5:(std::string(argv[5])=="tail6"?6:0);
        bool iface=std::string(argv[5])=="interface";
        if((tail||iface)&&(!n||argc!=8))throw std::invalid_argument("special report needs sampled physical prefixes");
        Runner runner(g,(tail||iface)?Policy::Lex:policy(argv[5]),n==0,batch);runner.tail=tail;runner.interface_report=iface;
        std::ofstream trace;
        if(argc==9) {
            if(n||g.n>16)throw std::invalid_argument("trace is for small exhaustive trees");
            trace.open(argv[8],std::ios::binary);if(!trace)throw std::runtime_error("trace output");runner.trace=&trace;
        }
        if(argc==10) {
            if(!n)throw std::invalid_argument("audit needs a physical path");
            int replicate=std::stoi(argv[9]);
            if(replicate<0||replicate>=n)throw std::invalid_argument("audit path index");
            trace.open(argv[8]);if(!trace)throw std::runtime_error("audit output");
            trace<<std::setprecision(17);runner.audit=&trace;runner.audit_index=replicate;
        }
        std::cout<<std::setprecision(17);
        if(n)runner.simulation(n);
        else runner.start();
        if(tail||iface)return 0;
        std::cout<<"S,"<<runner.leaves<<','<<runner.mass<<','<<runner.max_var_error<<','<<runner.min_t<<','
                 <<runner.min_v<<','<<runner.min_ratio<<','<<runner.max_j<<','<<g.var<<','<<g.d<<','<<g.cross<<','<<g.entropy;
        for(auto x:runner.totals)std::cout<<','<<x/runner.mass;
        std::cout<<'\n';
    } catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
