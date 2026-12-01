// All one-root linear and cubic source moments, from full free-slice tensor transfer.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int nvar=3;
using State=std::array<double,20>;
using Profile=std::array<double,3>;
using Layer=std::vector<State>;
struct Indices {
    std::vector<std::array<int,3>> v;
    int id[4][4][4]{},sub[20][3][4]{};
    std::array<std::vector<std::pair<int,int>>,20> convolution;
    Indices(){
        for(int n=0;n<=3;++n)for(int a=n;a>=0;--a)for(int b=n-a;b>=0;--b){
            int c=n-a-b;id[a][b][c]=v.size();v.push_back({a,b,c});
        }
        for(int p=0;p<20;++p)for(int k=0;k<3;++k){
            auto d=v[p];for(int j=1;j<=v[p][k];++j){--d[k];sub[p][k][j]=id[d[0]][d[1]][d[2]];}
        }
        for(int p=0;p<20;++p)for(int j=0;j<20;++j){
            std::array<int,3> t;bool ok=true;for(int k=0;k<3;++k){t[k]=v[p][k]-v[j][k];ok&=t[k]>=0;}
            if(ok)convolution[p].emplace_back(j,id[t[0]][t[1]][t[2]]);
        }
    }
} ix;
struct Geometry{
    int x,y,z,area,size;double u;std::vector<Profile> a;std::vector<double> physical;std::vector<int> previous_bit;
    Geometry(int X,int Y,int Z,double U,const std::string& bc,const char* fname):x(X),y(Y),z(Z),area(X*Y),size(1<<area),u(U),a(area*z),physical(size),previous_bit(size){
        if(area>20||area<1)throw std::invalid_argument("only full slices of at most 20 sites");
        if(bc!="free"&&bc!="tube")throw std::invalid_argument("unknown transverse boundary");
        if(bc=="tube"&&std::min(x,y)<3)throw std::invalid_argument("degenerate periodic cross-section");
        std::ifstream in(fname);
        for(auto& s:a)if(!(in>>s[0]>>s[1]>>s[2]))throw std::runtime_error("incomplete input source");
        std::vector<std::pair<int,int>> edges;
        for(int j=0;j<y;++j)for(int i=0;i<x;++i){int p=j*x+i;
            if(i+1<x||bc=="tube")edges.emplace_back(p,j*x+(i+1)%x);
            if(j+1<y||bc=="tube")edges.emplace_back(p,((j+1)%y)*x+i);
        }
        std::vector<double> power(edges.size()+1,1.);
        for(size_t i=1;i<power.size();++i)power[i]=power[i-1]*u;
        for(int s=0;s<size;++s){
            int diff=0;for(auto [i,j]:edges)diff+=((s>>i)^(s>>j))&1;physical[s]=power[diff];
            if(s)previous_bit[s]=std::countr_zero(static_cast<unsigned>(s));
        }
    }
    std::vector<Profile> charges(int z0)const{
        // Three nonnegative marked charges sum over spins equal to + in this layer.
        std::vector<Profile> m(size);
        for(int s=1;s<size;++s){int pred=s&(s-1),j=previous_bit[s];
            for(int k=0;k<3;++k)m[s][k]=m[pred][k]+a[z0*area+j][k];}
        return m;
    }
    void vertical(Layer& f)const{
        for(int stride=1;stride<size;stride*=2)
            for(int base=0;base<size;base+=2*stride)for(int i=base;i<base+stride;++i){
                auto& lo=f[i];auto& hi=f[i+stride];
                for(int k=0;k<20;++k){double a=lo[k],b=hi[k];lo[k]=a+u*b;hi[k]=u*a+b;}
            }
    }
    void local(Layer& f,int z0)const{
        auto m=charges(z0);
        for(int s=0;s<size;++s){
            State& v=f[s];
            for(int k=0;k<3;++k){
                double h=m[s][k];if(h==0.)continue;
                double h2=h*h/2,h3=h2*h/3;
                for(int p=19;p>0;--p){
                    int power=ix.v[p][k];
                    if(power){v[p]+=h*v[ix.sub[p][k][1]];
                        if(power>=2)v[p]+=h2*v[ix.sub[p][k][2]];
                        if(power==3)v[p]+=h3*v[ix.sub[p][k][3]];}
                }
            }
            for(auto& t:v)t*=physical[s];
        }
    }
    void rescale(Layer& f)const{
        double peak=0.;for(const auto& a:f)peak=std::max(peak,a[0]);
        int power;std::frexp(peak,&power);double multiplier=std::ldexp(1.,-power);
        if(!(peak>0&&std::isfinite(multiplier)))throw std::runtime_error("invalid power-of-two scale");
        for(auto& row:f)for(double& x:row)x*=multiplier;
    }
};
double pair_sum(std::vector<double>& v,int n){
    while(n>1){for(int k=0;k<n/2;++k)v[k]=v[2*k]+v[2*k+1];n/=2;}return v[0];
}
void read_slice(const Geometry& g,const Layer& a,const Layer& b,int z){
    std::vector<double> joint(g.size),dif(g.size/2);std::vector<State> out(g.area);
    double mass=0;
    for(int k=0;k<20;++k){
        int degree=ix.v[k][0]+ix.v[k][1]+ix.v[k][2];if(degree==2)continue;
        auto& conv=ix.convolution[k];
        for(int s=0;s<g.size;++s){
            double v=0.;for(auto [left,right]:conv)v+=a[s][left]*b[s][right];
            joint[s]=v;
        }
        if(k==0){mass=pair_sum(joint,g.size);continue;}
        for(int n=g.size,j=0;n>1;n/=2,++j){
            for(int t=0;t<n/2;++t){double p=joint[2*t],q=joint[2*t+1];dif[t]=q-p;joint[t]=q+p;}
            out[j][k]=pair_sum(dif,n/2)/mass;
        }
    }
    for(int j=0;j<g.area;++j){
        std::cout<<j%g.x<<','<<j/g.x<<','<<z;
        for(int k=1;k<20;++k){int d=ix.v[k][0]+ix.v[k][1]+ix.v[k][2];if(d==2)continue;
            int factorial=1;for(int h:ix.v[k])factorial*=h==3?6:(h==2?2:1);
            std::cout<<','<<out[j][k]*factorial;
        }std::cout<<'\n';
    }
}
void run(const Geometry& g){
    // Store only the forward values at each slice. Backward marks exclude the current slice.
    std::vector<Layer> forward;forward.reserve(g.z);Layer initial(g.size);
    for(auto& s:initial)s[0]=1.;
    for(int z=0;z<g.z;++z){
        Layer layer=z?forward.back():initial;
        if(z)g.vertical(layer);g.local(layer,z);g.rescale(layer);forward.push_back(std::move(layer));
    }
    std::cout<<"x,y,z,pA,pB,pH,pAAA,pAAB,pAAH,pABB,pABH,pAHH,pBBB,pBBH,pBHH,pHHH\n"<<std::setprecision(17);
    Layer back=std::move(initial);
    for(int z=g.z-1;z>=0;--z){
        read_slice(g,forward.back(),back,z);forward.pop_back();
        if(z){g.local(back,z);g.vertical(back);g.rescale(back);}
    }
}
}
int main(int argc,char**argv){try{
    if(argc!=7)throw std::invalid_argument("Lx Ly Lz e^(-2 beta) free|tube input_profile");
    run(Geometry(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),std::stod(argv[4]),argv[5],argv[6]));
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
