// Monotone positive marked polynomials in both hardware rounding directions; final interval ratios are formed in Arb.
#pragma STDC FENV_ACCESS ON
#include <algorithm>
#include <array>
#include <bit>
#include <cfenv>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using V4=std::array<double,4>;
using Array=std::vector<V4>;
double enclose(double x,bool upper){
    if(x==0)return x;
    for(int j=0;j<32;++j)x=std::nextafter(x,upper?std::numeric_limits<double>::infinity():0.);
    return x;
}
double total(std::vector<double>& v,int n){
    while(n>1){for(int k=0;k<n/2;++k)v[k]=v[2*k]+v[2*k+1];n/=2;}return v[0];
}
struct Bound{
    int x,y,z,m,n;double u;bool up;std::vector<double> weights,intra;std::vector<int>bit;
    Bound(int X,int Y,int Z,double U,bool direction,const std::vector<double>& W,bool per):
        x(X),y(Y),z(Z),m(X*Y),n(1<<m),u(enclose(U,direction)),up(direction),weights(W),intra(n),bit(n){
        if(m>16||m*z>850)throw std::runtime_error("unscaled positive certificate range");
        if(std::fesetround(up?FE_UPWARD:FE_DOWNWARD))throw std::runtime_error("cannot set rounding mode");
        volatile double a=1.,b=0x1p-53;volatile double c=a+b;
        if((up&&c!=std::nextafter(1.,2.))||(!up&&c!=1.))throw std::runtime_error("hardware rounding check");
        for(double& w:weights)w=enclose(w,up);
        std::vector<std::pair<int,int>> edge;
        for(int j=0;j<m;++j){
            if(j%x+1<x||per)edge.emplace_back(j,j-j%x+(j%x+1)%x);
            if(j/x+1<y||per)edge.emplace_back(j,(j+x)%m);
        }
        std::vector<double> p(edge.size()+1,1.);for(size_t j=1;j<p.size();++j)p[j]=p[j-1]*u;
        for(int s=0;s<n;++s){int d=0;for(auto [i,j]:edge)d+=((s>>i)^(s>>j))&1;intra[s]=p[d];
            if(s)bit[s]=std::countr_zero(unsigned(s));}
    }
    void trans(Array& a)const{
        for(int j=1;j<n;j*=2)for(int k=0;k<n;k+=2*j)for(int i=k;i<k+j;++i)
            for(int p=0;p<4;++p){double b=a[i][p],c=a[i+j][p];a[i][p]=b+u*c;a[i+j][p]=u*b+c;}
    }
    void local(Array& a,int layer)const{
        std::vector<double> pos(n);
        for(int s=1;s<n;++s)pos[s]=pos[s&(s-1)]+weights[layer*m+bit[s]];
        for(int s=0;s<n;++s){double v=pos[s],v2=v*v;auto& b=a[s];
            b[3]+=3*v*b[2]+3*v2*b[1]+v2*v*b[0];b[2]+=2*v*b[1]+v2*b[0];b[1]+=v*b[0];
            for(double& k:b)k*=intra[s];}
    }
    void report(const Array& a,const Array& b,int k)const{
        std::vector<double> joint(n),pos(n/2),neg(n/2);
        std::vector<std::array<double,4>> record(m);double Z=0.;
        for(int d:{0,1,3}){
            for(int s=0;s<n;++s){auto p=a[s],q=b[s];joint[s]=d==0?p[0]*q[0]:(d==1?p[1]*q[0]+p[0]*q[1]:p[3]*q[0]+3*p[2]*q[1]+3*p[1]*q[2]+p[0]*q[3]);}
            if(d==0){Z=total(joint,n);if(!std::isfinite(Z)||!(Z>0))throw std::runtime_error("positive transfer range");continue;}
            for(int size=n,i=0;size>1;size/=2,++i){
                for(int j=0;j<size/2;++j){double m=joint[2*j],p=joint[2*j+1];neg[j]=m;pos[j]=p;joint[j]=m+p;}
                record[i][d==1?0:2]=total(pos,size/2);record[i][d==1?1:3]=total(neg,size/2);
            }
        }
        for(int s=0;s<m;++s){std::cout<<int(up)<<','<<s%x<<','<<s/x<<','<<k<<','<<std::hexfloat<<Z;
            for(double v:record[s]){if(!std::isfinite(v))throw std::runtime_error("positive marked overflow");std::cout<<','<<v;}
            std::cout<<std::defaultfloat<<'\n';}
    }
    void run()const{
        std::vector<Array> f;f.reserve(z);Array I(n,V4{1.,0.,0.,0.});
        for(int k=0;k<z;++k){Array a=k?f.back():I;if(k)trans(a);local(a,k);f.push_back(std::move(a));}
        Array b=std::move(I);
        for(int k=z-1;k>=0;--k){report(f.back(),b,k);f.pop_back();if(k){local(b,k);trans(b);}}
    }
};
int main(int argc,char**argv){try{
    if(argc!=7)throw std::invalid_argument("X Y Z u free|tube profile");
    int x=std::stoi(argv[1]),y=std::stoi(argv[2]),z=std::stoi(argv[3]);double u=std::stod(argv[4]);
    std::ifstream in(argv[6]);std::vector<double>w(x*y*z);for(auto& a:w)if(!(in>>a))throw std::runtime_error("missing source");
    std::cout<<"upper,x,y,z,Z,plusP,minusP,plusP3,minusP3\n";
    for(bool hi:{false,true}){Bound b(x,y,z,u,hi,w,std::string(argv[5])=="tube");b.run();std::fesetround(FE_TONEAREST);}
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}return 0;}
