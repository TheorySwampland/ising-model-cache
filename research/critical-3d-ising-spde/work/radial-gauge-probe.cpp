// Gauge-orbit enumeration for the bounded Bayesian bond instrument, with real heat-bath lags.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>

using Int=__int128_t;
using Mask=uint32_t;
using Matrix=std::vector<double>;
constexpr std::array<double,5> times={.25,.5,1.,2.,4.};
constexpr int levels=80;

Int integer(const std::string& s){Int v=0;for(char c:s)v=10*v+(c-'0');return v;}
template<class T>void walsh(std::vector<T>& x){
    for(size_t w=1;w<x.size();w*=2)for(size_t r=0;r<x.size();r+=2*w)for(size_t j=r;j<r+w;++j){
        T a=x[j],b=x[j+w];x[j]=a+b;x[j+w]=a-b;
    }
}
template<int N>struct BinarySum {
    std::array<std::array<double,N>,22> pile{};unsigned count=0;
    void add(std::array<double,N> z){unsigned v=count++;int k=0;
        while(v&1){for(int j=0;j<N;++j)z[j]+=pile[k][j];v>>=1;++k;}pile[k]=z;}
    std::array<double,N> get()const{std::array<double,N> z{};
        for(int k=0;k<22;++k)if((count>>k)&1)for(int j=0;j<N;++j)z[j]+=pile[k][j];return z;}
};

struct Graph {
    int n,m,S,far_count=0;std::vector<std::pair<int,int>> edges;
    std::vector<Mask> incident,cut;std::vector<int> degree;
    std::vector<int8_t> spin;std::vector<Int> two,four;
    Graph(int N,int M):n(N),m(M),S(1<<n),incident(n),cut(S),degree(n),spin(S*n),two(S),four(S){
        for(int e=0;e<m;++e){int i,j;std::cin>>i>>j;edges.emplace_back(i,j);
            incident[i]|=Mask(1)<<e;incident[j]|=Mask(1)<<e;++degree[i];++degree[j];}
        for(int x=0;x<S;++x){
            if(x){int j=std::countr_zero(unsigned(x));cut[x]=cut[x^(1<<j)]^incident[j];}
            int y=n-2*std::popcount(unsigned(x));two[x]=y*y;four[x]=two[x]*two[x];
            for(int j=0;j<n;++j)spin[x*n+j]=1-2*((x>>j)&1);
        }
        walsh(two);walsh(four);for(int x=0;x<S;++x){two[x]/=S;four[x]/=S;}
        for(int i=0;i<n;++i)for(int j=0;j<n;++j)for(int k=0;k<n;++k)far_count+=far(i,j,k);
    }
    bool far(int i,int j,int k)const{return i!=j&&j!=k&&i!=k&&!(incident[i]&incident[j])&&!(incident[j]&incident[k])&&!(incident[i]&incident[k]);}
};

struct Law {
    const Graph& g;Mask neg;Int Z=0;double Zd;std::vector<Int> w,F;std::vector<double> prob,rates,stay;
    Matrix G;std::vector<std::array<double,8>> flip;
    Law(const Graph& graph,Mask q,const std::vector<Int>& powers,bool retain_rates)
        :g(graph),neg(q),w(g.S),prob(g.S),G(g.n*g.n),flip(8){
        for(int x=0;x<g.S;++x){w[x]=powers[std::popcount(g.cut[x]^q)];Z+=w[x];}
        Zd=static_cast<double>(Z);F=w;walsh(F);
        for(int i=0;i<g.n;++i)for(int j=0;j<g.n;++j)G[i*g.n+j]=static_cast<double>(F[(1<<i)^(1<<j)])/Zd;
        for(int x=0;x<g.S;++x)prob[x]=static_cast<double>(w[x])/Zd;
        for(int d=0;d<=*std::max_element(g.degree.begin(),g.degree.end());++d)for(int b=0;b<=d;++b){
            int net=d-2*b;double r=std::ldexp(static_cast<double>(powers[std::abs(net)]),-levels);
            flip[d][b]=net>=0?r/(1+r):1/(1+r);
        }
        if(retain_rates){rates.resize(g.S*g.n);stay.resize(g.S);
            for(int x=0;x<g.S;++x){double t=0;for(int i=0;i<g.n;++i){double v=fliprate(x,i)/g.n;rates[x*g.n+i]=v;t+=v;}stay[x]=1-t;}}
    }
    double fliprate(int x,int i)const{return flip[g.degree[i]][std::popcount((g.cut[x]^neg)&g.incident[i])];}
};

struct Pure {double V,M4;};
Pure pure_moments(const Law& h){Int two=0,four=0;for(int x=0;x<h.g.S;++x){int m=h.g.n-2*std::popcount(unsigned(x));
    two+=h.w[x]*(m*m);four+=h.w[x]*(m*m*m*m);}return {double(two)/h.Zd,double(four)/h.Zd};}

struct Triangle {double all=0,distinct=0,far=0,far_neg=0;};
Triangle triangle(const Graph& g,const Matrix& G,const Matrix& C,double a){
    Triangle z;for(int i=0;i<g.n;++i)for(int j=0;j<g.n;++j)for(int k=0;k<g.n;++k){
        double f=a*a*a*C[i*g.n+j]*C[j*g.n+k]*G[k*g.n+i];z.all+=f;
        if(i!=j&&j!=k&&i!=k)z.distinct+=f;
        if(g.far(i,j,k)){z.far+=f;z.far_neg+=std::max(0.,-f);}
    }return z;
}

Matrix inverse_gram(const Matrix& g,int n){
    Matrix lower(n*n),inv(n*n);std::vector<double> y(n),x(n);
    for(int i=0;i<n;++i)for(int j=0;j<=i;++j){double a=g[i*n+j];
        for(int k=0;k<j;++k)a-=lower[i*n+k]*lower[j*n+k];
        if(i==j && a<=0)throw std::runtime_error("singular spin correlation");
        lower[i*n+j]=i==j?std::sqrt(a):a/lower[j*n+j];}
    for(int col=0;col<n;++col){
        for(int i=0;i<n;++i){double a=(i==col);for(int j=0;j<i;++j)a-=lower[i*n+j]*y[j];y[i]=a/lower[i*n+i];}
        for(int i=n-1;i>=0;--i){double a=y[i];for(int j=i+1;j<n;++j)a-=lower[j*n+i]*x[j];x[i]=a/lower[i*n+i];inv[i*n+col]=x[i];}}
    return inv;
}
std::array<double,5> derivatives(const Law& h,double V,bool separate=false){
    const auto& g=h.g;std::vector<double>d(g.n),edge(g.m);std::array<double,20> c{};
    for(int x=0;x<g.S;++x){double p=h.prob[x];for(int i=0;i<g.n;++i){c[i]=h.fliprate(x,i);d[i]+=2*p*c[i];}
        for(int e=0;e<g.m;++e){auto[i,j]=g.edges[e];edge[e]+=4*p*c[i]*c[j]*(1-2*int((g.cut[x]>>e)&1));}}
    double slope=std::accumulate(d.begin(),d.end(),0.)/V;
    double curv=slope-std::inner_product(d.begin(),d.end(),d.begin(),0.)/V;
    for(int e=0;e<g.m;++e){auto[i,j]=g.edges[e];curv+=2*h.G[i*g.n+j]*edge[e]/V;}
    if(!separate)return {slope,curv,0,0,0};
    auto inv=inverse_gram(h.G,g.n);double lin=0,res=0;
    for(int i=0;i<g.n;++i){lin-=d[i]*d[i];double r=0;
        for(int j=0;j<g.n;++j){lin+=h.G[i*g.n+j]*d[i]*d[j]*inv[j*g.n+i];
            double e=(i==j?-1.:0.);for(int k=0;k<g.n;++k)e+=h.G[i*g.n+k]*inv[k*g.n+j];r+=std::abs(e);}
        res=std::max(res,r);}
    lin/=V;return {slope,curv,lin,curv-lin,res};
}

void stat(const Law& h,const Pure& pure,int code,int multiplicity,int frustrated){
    const auto& g=h.g;std::vector<Int> a(g.S),b(g.S);
    for(int x=0;x<g.S;++x){a[x]=h.F[x]*g.two[x];b[x]=h.F[x]*g.four[x];}walsh(a);walsh(b);
    BinarySum<8> sum;
    for(int x=0;x<g.S;++x){double q2=double(a[x])/(h.Zd*pure.V),q4=double(b[x])/(h.Zd*pure.V*pure.V),w=h.prob[x];
        double negative_k4=3*q2*q2-q4;
        sum.add({w*q2,w*q4,w*q2*q2,w*negative_k4,w*std::max(0.,-negative_k4),w*(negative_k4 < -1.e-8),
                 w*(negative_k4 <= 1.e-8),w*std::max(0.,negative_k4)});}
    auto z=sum.get();auto tri=triangle(g,h.G,h.G,1/std::sqrt(pure.V));auto local=derivatives(h,pure.V);
    std::cout<<"S,"<<code<<','<<multiplicity<<','<<frustrated<<','<<std::ldexp(h.Zd,-levels);
    for(double x:z)std::cout<<','<<x;
    std::cout<<','<<tri.all<<','<<tri.distinct<<','<<tri.far<<','<<tri.far_neg<<','<<local[0]<<','<<local[1]<<'\n';
}

void apply(const Law& h,const Matrix& u,Matrix& v){
    int n=h.g.n;
    for(int x=0;x<h.g.S;++x){double* out=v.data()+x*n;const double* own=u.data()+x*n;
        for(int j=0;j<n;++j)out[j]=h.stay[x]*own[j];
        for(int i=0;i<n;++i){double w=h.rates[x*n+i];const double* other=u.data()+(x^(1<<i))*n;
            for(int j=0;j<n;++j)out[j]+=w*other[j];}
    }
}

Matrix correlation(const Law& h,const Matrix& f){
    Matrix c(h.g.n*h.g.n);std::vector<double> z(h.g.S);
    for(int j=0;j<h.g.n;++j){for(int x=0;x<h.g.S;++x)z[x]=h.prob[x]*f[x*h.g.n+j];walsh(z);
        for(int i=0;i<h.g.n;++i)c[i*h.g.n+j]=z[1<<i];}
    return c;
}

void distance_lag(const Law& h,const Pure& pure,int code){
    const auto& g=h.g;int n=g.n;Matrix f(g.n*g.S),p(f.size());
    for(int x=0;x<g.S;++x)for(int j=0;j<n;++j)f[x*n+j]=-2*h.fliprate(x,j)*g.spin[x*n+j];
    auto c1=correlation(h,f);apply(h,f,p);for(size_t z=0;z<f.size();++z)f[z]=n*(p[z]-f[z]);
    auto c2=correlation(h,f);apply(h,f,p);for(size_t z=0;z<f.size();++z)f[z]=n*(p[z]-f[z]);
    auto c3=correlation(h,f);double residual=0,far=0;
    for(int i=0;i<n;++i)for(int j=0;j<n;++j){
        if(i==j)continue;residual=std::max(residual,std::abs(c1[i*n+j]));
        if(g.incident[i]&g.incident[j])continue;residual=std::max(residual,std::abs(c2[i*n+j]));
        bool common=false;for(int k=0;k<n;++k)common=common||((g.incident[i]&g.incident[k])&&(g.incident[k]&g.incident[j]));
        if(!common)residual=std::max(residual,std::abs(c3[i*n+j]));
        for(int k=0;k<n;++k)if(g.far(i,j,k))far+=(c3[i*n+j]*h.G[j*n+k]+h.G[i*n+j]*c3[j*n+k])*h.G[k*n+i];
    }
    std::cout<<"D,"<<code<<','<<far/(6*pure.V*std::sqrt(pure.V))<<','<<residual<<'\n';
}

void dynamic(const Law& h,const Pure& pure,int code){
    const auto& g=h.g;int n=g.n;
    // Normalize the truncated Poisson series. Its omitted mass is below 1e-18
    // at all times used here, including n=16 and t=4.
    constexpr int last=160;
    std::array<std::array<double,last+1>,times.size()> coeff{};
    for(size_t t=0;t<times.size();++t){auto& w=coeff[t];w[0]=1.;
        for(int k=1;k<=last;++k)w[k]=w[k-1]*(times[t]*n)/k;
        double sum=std::accumulate(w.begin(),w.end(),0.);for(double& a:w)a/=sum;}
    Matrix u(g.spin.begin(),g.spin.end()),v(u.size());std::array<Matrix,times.size()> propag;
    for(auto& a:propag)a.resize(u.size());
    for(int k=0;k<=last;++k){
        for(size_t t=0;t<times.size();++t){auto w=coeff[t][k];if(w<1e-22)continue;
            auto& a=propag[t];for(size_t z=0;z<u.size();++z)a[z]+=w*u[z];}
        if(k<last){apply(h,u,v);u.swap(v);}
    }
    for(size_t t=0;t<times.size();++t){auto c=correlation(h,propag[t]);
        double single=std::inner_product(h.G.begin(),h.G.end(),c.begin(),0.)/pure.V;
        double overlap=std::inner_product(c.begin(),c.end(),c.begin(),0.)/pure.V;
        double original=std::accumulate(c.begin(),c.end(),0.)/pure.V;
        auto tri=triangle(g,h.G,c,1/std::sqrt(pure.V));
        std::cout<<"T,"<<code<<','<<times[t]<<','<<single<<','<<overlap<<','<<original<<','<<tri.all<<','<<tri.distinct<<','<<tri.far<<'\n';
    }
}

int main(int argc,char** argv){
    try{
        if(argc!=3)throw std::invalid_argument("mode cpu_seconds");std::string mode=argv[1];
        bool static_run=mode=="static"||mode=="both",lags=mode=="dynamic"||mode=="both"||mode=="benchmark";
        bool leakage=mode=="leakage",distance=mode=="distance";
        if(!static_run&&!lags&&!leakage&&!distance)throw std::invalid_argument("unknown mode");
        rlim_t limit=std::stoul(argv[2]);rlimit cap{limit,limit};if(setrlimit(RLIMIT_CPU,&cap))throw std::runtime_error("CPU limit");
        int n,m,classes;std::cin>>n>>m>>classes;if(n<2||n>16||m>30)throw std::invalid_argument("graph too large");Graph g(n,m);
        std::vector<Int> prior(m+1),measured(m+1);std::string s;
        for(auto* v:{&prior,&measured})for(auto& z:*v){std::cin>>s;z=integer(s);}
        bool baseline=mode!="benchmark"&&!leakage&&!distance;Law zero(g,0,prior,lags&&baseline);auto pure=pure_moments(zero);
        std::cout<<std::setprecision(17);
        if(baseline){auto local=derivatives(zero,pure.V);
            std::cout<<"P,"<<pure.V<<','<<pure.M4/(pure.V*pure.V)<<','<<local[0]<<','<<g.far_count<<'\n';
            if(lags)dynamic(zero,pure,-1);}
        for(int j=0;j<classes;++j){int code,mult,f;Mask mask;std::cin>>code>>mask>>mult>>f;
            if(!std::cin)throw std::runtime_error("incomplete class table");Law h(g,mask,measured,lags||distance);
            if(static_run)stat(h,pure,code,mult,f);if(lags)dynamic(h,pure,code);
            if(leakage){auto z=derivatives(h,pure.V,true);std::cout<<"L,"<<code;for(double v:z)std::cout<<','<<v;std::cout<<'\n';}
            if(distance)distance_lag(h,pure,code);}
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;
}
