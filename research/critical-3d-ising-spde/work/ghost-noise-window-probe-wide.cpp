// Signed single-source transfer with D4 and global-spin-flip compression for free 5x5 planes.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>
#include <stdexcept>
using Four=std::array<double,4>;
struct Orbit{
    uint32_t representative,population;
    std::array<int8_t,6> magnet{};
    double intra;bool self;
};
struct Square{
    int w,m,z,nclass=0;uint32_t size,full;
    std::vector<uint32_t> code;
    std::vector<int> site,group_size,group_root;
    std::vector<Orbit> orb;
    std::vector<std::array<double,6>> field;
    std::vector<Four> work;
    double u;
    Square(int W,int Z,double U,const char* file):w(W),m(w*w),z(Z),size(1u<<m),full(size-1),code(size,~0u),site(m,-1),u(U){
        if(w!=4&&w!=5)throw std::invalid_argument("square width 4 or 5");
        std::vector<std::vector<int>> pt(8,std::vector<int>(m));
        for(int j=0;j<m;++j){
            int x=j%w,y=j/w;
            for(int t=0;t<8;++t){int a=t&1?y:x,b=t&1?x:y;
                if(t&2)a=w-1-a;if(t&4)b=w-1-b;pt[t][j]=a+w*b;}
        }
        for(int j=0;j<m;++j)if(site[j]<0){
            group_root.push_back(j);for(auto& tr:pt)site[tr[j]]=nclass;
            group_size.push_back(std::count(site.begin(),site.end(),nclass));++nclass;
        }
        auto index=[&](int t,int r,int b){return (t*w+r)*(1<<w)+b;};
        std::vector<uint32_t> lut(8*w*(1<<w));
        for(int t=0;t<8;++t)for(int r=0;r<w;++r)for(int s=0;s<(1<<w);++s)
            for(int j=0;j<w;++j)if((s>>j)&1)lut[index(t,r,s)]|=1u<<pt[t][r*w+j];
        std::vector<double> power(2*m+1,1.);for(int i=1;i<=2*m;++i)power[i]=power[i-1]*u;
        uint32_t mx=0,my=0;
        for(int j=0;j<m;++j){if(j%w<w-1)mx|=1u<<j;if(j/w<w-1)my|=1u<<j;}
        orb.reserve(size/15+64);
        for(uint32_t s=0;s<size;++s)if(code[s]==~0u){
            uint32_t id=orb.size();Orbit o{};o.representative=s;
            for(int t=0;t<8;++t){uint32_t v=0;
                for(int r=0;r<w;++r)v|=lut[index(t,r,(s>>(r*w))&((1<<w)-1))];
                for(int flip=0;flip<=1;++flip){uint32_t k=flip?(v^full):v,nc=(id<<1)|uint32_t(flip);
                    if(code[k]==~0u){code[k]=nc;++o.population;}else if(code[k]!=nc)o.self=true;}
            }
            for(int j=0;j<m;++j)o.magnet[site[j]]+=int(2*((s>>j)&1))-1;
            o.intra=power[std::popcount((s^(s>>1))&mx)+std::popcount((s^(s>>w))&my)];
            orb.push_back(o);
        }
        std::ifstream f(file);field.resize(z);
        for(int k=0;k<z;++k){std::vector<double> a(m);for(auto& h:a)if(!(f>>h))throw std::runtime_error("incomplete source");
            for(int j=0;j<m;++j){field[k][site[j]]=a[group_root[site[j]]];if(a[j]!=field[k][site[j]])throw std::runtime_error("source lacks D4 symmetry");}}
        work.resize(size);
    }
    void vertical(std::vector<Four> const& src){
        for(uint32_t s=0;s<size;++s){uint32_t k=code[s];auto v=src[k>>1];if(k&1){v[1]=-v[1];v[3]=-v[3];}work[s]=v;}
        for(uint32_t stride=1;stride<size;stride<<=1)
            for(uint32_t base=0;base<size;base+=2*stride)for(uint32_t i=base;i<base+stride;++i){
                auto& a=work[i];auto& b=work[i+stride];for(int k=0;k<4;++k){double x=a[k],y=b[k];a[k]=x+u*y;b[k]=u*x+y;}}
    }
    std::vector<Four> extract()const{
        std::vector<Four> a(orb.size());for(size_t j=0;j<orb.size();++j){
            a[j]=work[orb[j].representative];if(orb[j].self)a[j][1]=a[j][3]=0.;}
        return a;
    }
    void local(std::vector<Four>& a,int layer)const{
        for(size_t k=0;k<orb.size();++k){const auto& o=orb[k];double h=0.;for(int j=0;j<nclass;++j)h+=o.magnet[j]*field[layer][j];
            double h2=h*h;auto& v=a[k];
            v[3]+=3*h*v[2]+3*h2*v[1]+h*h2*v[0];v[2]+=2*h*v[1]+h2*v[0];v[1]+=h*v[0];for(auto& t:v)t*=o.intra;
            if(o.self)v[1]=v[3]=0.;
        }
    }
    static void normalize(std::vector<Four>& a){
        double m=0;for(auto& v:a)m=std::max(m,v[0]);int e;std::frexp(m,&e);double r=std::ldexp(1.,-e);
        for(auto& v:a)for(double& k:v)k*=r;
    }
    void emit(const std::vector<Four>& a,const std::vector<Four>& b,int k)const{
        // Pairwise accumulation by binary carries, depth logarithmic in the orbit count.
        using Sums=std::array<double,13>;std::array<Sums,32> sums{};
        for(size_t j=0;j<orb.size();++j){Sums v{};double pop=orb[j].population;
            v[0]=pop*a[j][0]*b[j][0];
            double A=pop*(a[j][1]*b[j][0]+a[j][0]*b[j][1]);
            double B=pop*(a[j][3]*b[j][0]+3*a[j][2]*b[j][1]+3*a[j][1]*b[j][2]+a[j][0]*b[j][3]);
            for(int s=0;s<nclass;++s){v[1+s]=A*orb[j].magnet[s];v[7+s]=B*orb[j].magnet[s];}
            size_t n=j;int b=0;while(n&1){for(int t=0;t<13;++t)v[t]+=sums[b][t];n>>=1;++b;}sums[b]=v;
        }
        Sums total{};size_t n=orb.size();for(int j=0;n;n>>=1,++j)if(n&1)for(int k=0;k<13;++k)total[k]+=sums[j][k];
        for(int p=0;p<m;++p){int s=site[p];double den=total[0]*group_size[s];
            std::cout<<p%w<<','<<p/w<<','<<k<<','<<total[1+s]/den<<','<<total[7+s]/den<<'\n';}
    }
    void solve(){
        std::vector<std::vector<Four>> forward;forward.reserve(z);
        std::vector<Four> initial(orb.size(),Four{1,0,0,0});
        for(int k=0;k<z;++k){std::vector<Four> a;
            if(k){vertical(forward.back());a=extract();}else a=initial;
            local(a,k);normalize(a);forward.push_back(std::move(a));}
        std::cout<<"x,y,z,g,h\n"<<std::setprecision(17);
        auto back=std::move(initial);
        for(int k=z-1;k>=0;--k){emit(forward.back(),back,k);forward.pop_back();
            if(k){local(back,k);vertical(back);back=extract();normalize(back);}}
    }
};
int main(int argc,char**argv){try{
    if(argc!=5)throw std::invalid_argument("square_width length beta_mismatch_weight input_site_profile");
    Square model(std::stoi(argv[1]),std::stoi(argv[2]),std::stod(argv[3]),argv[4]);model.solve();
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
