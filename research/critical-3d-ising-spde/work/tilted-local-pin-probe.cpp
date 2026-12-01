// All spin-flip orbits of a free box. Both Hamiltonian components are accumulated as integers.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using i64=std::int64_t;
using u64=std::uint64_t;
using u128=__uint128_t;
constexpr int edge_bits=36, read_bits=28, bin_bits=15;
struct Box {
    int nx,ny,nz,n,edges=0;
    std::array<unsigned,3> from{};
    std::array<int,3> step;
    Box(int x,int y,int z):nx(x),ny(y),nz(z),n(x*y*z),step{1,x,x*y}{
        if(x<2||y<2||z<2||n>27)throw std::invalid_argument("free box has 3 positive side lengths, supported volume 8 to 27");
        for(int i=0;i<n;++i){
            int pos[3]{i%x,i/x%y,i/(x*y)},side[3]{x,y,z};
            for(int k=0;k<3;++k)if(pos[k]+1<side[k]){from[k]|=1u<<i;++edges;}
        }
    }
    int cut(unsigned spin)const{
        int value=0;
        for(int k=0;k<3;++k)value+=std::popcount((spin^(spin>>step[k]))&from[k]);
        return value;
    }
};
void density(const Box& g,bool ramp){
    int total=0;std::vector<unsigned> layers(g.nz);
    for(int j=0;j<g.n;++j){int z=j/(g.nx*g.ny);layers[z]|=1u<<j;total+=ramp?g.nz-1+z:1;}
    std::vector<u64> counts((g.edges+1)*(total+1));
    for(unsigned s=0;s<(1u<<g.n);s+=2){
        int m=total;
        if(ramp){for(int z=0;z<g.nz;++z)m-=2*(g.nz-1+z)*std::popcount(s&layers[z]);}
        else m-=2*std::popcount(s);
        ++counts[g.cut(s)*(total+1)+std::abs(m)];
    }
    for(int e=0;e<=g.edges;++e)for(int m=0;m<=total;++m)
        if(auto num=counts[e*(total+1)+m])std::cout<<e<<','<<m<<','<<num<<'\n';
}
std::string decimal(u128 x){
    if(!x)return "0";std::string s;
    while(x){s.push_back(char('0'+x%10));x/=10;}std::reverse(s.begin(),s.end());return s;
}
struct Bin {u64 count=0,rem=0;u128 square=0,square_rem=0;};
double input_weight(){
    u64 bits;if(!(std::cin>>bits))throw std::invalid_argument("binary64 edge weight");
    double u=std::bit_cast<double>(bits);
    if(!(u>.6&&u<.7))throw std::invalid_argument("edge weight outside supported interval");
    return u;
}
void augmented(const Box& g){
    int n=g.n;std::vector<i64> t(n);std::vector<std::vector<i64>> j(n,std::vector<i64>(n));
    for(i64& v:t){if(!(std::cin>>v)||v<0)throw std::invalid_argument("readout load");}
    i64 max_cut=0;
    for(int i=0;i<n;++i)for(int k=i+1;k<n;++k){
        i64 v;if(!(std::cin>>v)||v<0)throw std::invalid_argument("negative coupling");
        j[i][k]=j[k][i]=v;max_cut+=v;
    }
    if(std::accumulate(t.begin(),t.end(),i64(0))>(1ll<<(read_bits+2))||max_cut>(1ll<<edge_bits))
        throw std::invalid_argument("integer range");
    constexpr int shift=edge_bits-bin_bits;
    int width=int(max_cut>>shift)+1;
    std::vector<Bin> hist((g.edges+1)*width);
    int nl=(n+1)/2,nr=n-nl,tail=1<<nr;std::vector<i64> inner(tail),load(tail),cross(tail);
    for(int s=0;s<tail;++s){
        for(int i=0;i<nr;++i){int sign=s>>i&1;load[s]+=sign?-t[nl+i]:t[nl+i];
            for(int k=0;k<i;++k)if(sign!=(s>>k&1))inner[s]+=j[nl+i][nl+k];}
    }
    std::vector<i64> delta(nr);
    for(unsigned left=0;left<(1u<<nl);left+=2){
        i64 source=0,base=0;std::fill(delta.begin(),delta.end(),0);
        for(int i=0;i<nl;++i){bool neg=left>>i&1;source+=neg?-t[i]:t[i];
            for(int k=0;k<i;++k)if(neg!=bool(left>>k&1))base+=j[i][k];
            for(int k=0;k<nr;++k){i64 v=j[i][nl+k];if(neg)base+=v;delta[k]+=neg?-v:v;}
        }
        cross[0]=base;
        for(int s=0;s<tail;++s){
            if(s)cross[s]=cross[s&(s-1)]+delta[std::countr_zero(unsigned(s))];
            i64 energy=cross[s]+inner[s],v=source+load[s];u64 square=u64(v*v);
            u64 rem=energy&((1ll<<shift)-1);
            Bin& b=hist[g.cut(left|(unsigned(s)<<nl))*width+int(energy>>shift)];
            ++b.count;b.rem+=rem;b.square+=square;b.square_rem+=u128(square)*rem;
        }
    }
    for(int e=0;e<=g.edges;++e)for(int b=0;b<width;++b){
        const auto& row=hist[e*width+b];if(row.count)
            std::cout<<e<<','<<b<<','<<row.count<<','<<row.rem<<','<<decimal(row.square)<<','<<decimal(row.square_rem)<<'\n';
    }
}
void transfer(int x,int y,int z,bool ramp){
    int w=x*y;int total=0;
    if(w>16 || z>24 || x*y*z>96)throw std::invalid_argument("transfer size");
    for(int k=0;k<z;++k)total+=w*(ramp?z-1+k:1);
    int ns=1<<w,cols=total+1;
    double u=input_weight();
    std::vector<double> powers(2*w+1,1),local(ns),v(std::size_t(ns)*cols);
    for(int i=1;i<=2*w;++i)powers[i]=powers[i-1]*u;
    for(int s=0;s<ns;++s){
        int disagree=0;for(int i=0;i<w;++i){if(i%x+1<x)disagree+=(s>>i^s>>(i+1))&1;
            if(i+x<w)disagree+=(s>>i^s>>(i+x))&1;}
        local[s]=powers[disagree];v[std::size_t(s)*cols]=1;
    }
    int degree=0;
    for(int layer=0;layer<z;++layer){
        if(layer)for(int k=0;k<w;++k)for(int first=0,bit=1<<k;first<ns;first+=2*bit)
            for(int s=first;s<first+bit;++s){
                double* l=&v[std::size_t(s)*cols];double* r=l+std::size_t(bit)*cols;
                for(int m=0;m<=degree;++m){double a=l[m],b=r[m];l[m]=a+u*b;r[m]=b+u*a;}
            }
        int scale=ramp?z-1+layer:1;
        for(int s=0;s<ns;++s){double* a=&v[std::size_t(s)*cols];int offset=scale*std::popcount(unsigned(s));
            for(int m=degree;m>=0;--m)a[m+offset]=local[s]*a[m];
            std::fill(a,a+offset,0.);
        }
        degree+=scale*w;
    }
    for(int step=1;step<ns;step*=2)for(int s=0;s<ns;s+=2*step){
        double* a=&v[std::size_t(s)*cols];double* b=a+std::size_t(step)*cols;
        for(int k=0;k<cols;++k)a[k]+=b[k];
    }
    std::cout<<std::setprecision(17);
    for(int k=0;k<cols;++k)std::cout<<k<<','<<v[k]<<'\n';
}
void legs(int x,int y,int z,bool ramp){
    int w=x*y,ns=1<<w,n=w*z;
    if(w>16||z>24||n>96)throw std::invalid_argument("leg transfer size");
    double u=input_weight();
    std::vector<double> local(ns),pow(2*w+1,1);
    for(int k=1;k<=2*w;++k)pow[k]=pow[k-1]*u;
    for(int s=0;s<ns;++s){int diff=0;
        for(int i=0;i<w;++i){if(i%x+1<x)diff+=(s>>i^s>>(i+1))&1;if(i+x<w)diff+=(s>>i^s>>(i+x))&1;}
        local[s]=pow[diff];}
    struct Two {std::vector<double> z,m;};
    auto pass=[&](bool reverse){
        std::vector<Two> out(z);
        Two v{std::vector<double>(ns,1),std::vector<double>(ns)};
        for(int t=0;t<z;++t){
            int l=reverse?z-1-t:t;
            if(t)for(int k=0;k<w;++k)for(int first=0,b=1<<k;first<ns;first+=2*b)
                for(int s=first;s<first+b;++s){
                    double a=v.z[s],c=v.z[s+b],d=v.m[s],e=v.m[s+b];
                    v.z[s]=a+u*c;v.z[s+b]=c+u*a;v.m[s]=d+u*e;v.m[s+b]=e+u*d;}
            int scale=ramp?z-1+l:1;
            for(int s=0;s<ns;++s){int m=scale*(w-2*std::popcount(unsigned(s)));
                v.m[s]=local[s]*(v.m[s]+m*v.z[s]);v.z[s]*=local[s];}
            out[l]=v;
        }
        return out;
    };
    auto left=pass(false),right=pass(true);
    std::cout<<std::setprecision(17);
    for(int l=0;l<z;++l){
        auto& a=left[l];auto& b=right[l];int scale=ramp?z-1+l:1;
        std::vector<double> prob(ns),v(ns);
        for(int s=0;s<ns;++s){int m=scale*(w-2*std::popcount(unsigned(s)));
            prob[s]=a.z[s]*b.z[s]/local[s];
            v[s]=(a.m[s]*b.z[s]+a.z[s]*b.m[s]-m*a.z[s]*b.z[s])/local[s];}
        for(int k=0;k<w;++k)for(int c=0,h=1<<k;c<ns;c+=2*h)for(int s=c;s<c+h;++s){
            double x0=v[s],x1=v[s+h];v[s]=x0+x1;v[s+h]=x0-x1;prob[s]+=prob[s+h];}
        int whole=w*(ramp?(z*(z-1)+z*(z-1)/2):z);
        for(int j=0;j<w;++j)std::cout<<l*w+j<<','<<v[1<<j]/(whole*prob[0])<<'\n';
    }
}
int main(int argc,char** argv){
    try{
        if(argc<5||argc>6)throw std::invalid_argument("density|augment x y z [flat|ramp]");
        int x=std::stoi(argv[2]),y=std::stoi(argv[3]),z=std::stoi(argv[4]);
        if(x<2||y<2||z<2||x>27||y>27||z>27)throw std::invalid_argument("side");
        std::string mode=argv[1];
        if((mode=="transfer"||mode=="legs")&&argc==6){
            std::string p=argv[5];if(p!="flat"&&p!="ramp")throw std::invalid_argument("probe");
            if(mode=="transfer")transfer(x,y,z,p=="ramp");else legs(x,y,z,p=="ramp");return 0;
        }
        Box g(x,y,z);
        if(mode=="density"&&argc==6){std::string p=argv[5];if(p!="flat"&&p!="ramp")throw std::invalid_argument("probe");density(g,p=="ramp");}
        else if(mode=="augment"&&argc==5)augmented(g);
        else throw std::invalid_argument("mode");return 0;
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
