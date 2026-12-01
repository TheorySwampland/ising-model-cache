// Free 3x3x3 box, one representative of every global-spin-flip pair.
// Input per row: label, sign (0 is Walsh), dyadic numerator, and 55 integer amplitudes.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using U=std::uint32_t;
using I=std::int64_t;
using W=__uint128_t;
const unsigned count=1U<<26;
std::string decimal(W x) {
    std::string s;
    do{s.push_back(char('0'+x%10));x/=10;}while(x);
    std::reverse(s.begin(),s.end());
    return s;
}
struct Sum {
    // Exact square even when its sum exceeds 128 bits.
    W lo=0,middle=0,hi=0;
    void add(I value) {
        auto z=static_cast<std::uint64_t>(value<0?-value:value);
        auto upper=z>>32,lower=z&std::uint64_t(0xffffffff);
        lo+=lower*lower; middle+=2*W(upper)*lower; hi+=upper*upper;
    }
};
I times(I p,I x) {return static_cast<I>((__int128(p)*x)>>30);}
template<int sign> void pair(I &a,I &b,I p) {
    I x=a,y=b;
    if constexpr(sign==0) {a=x+y;b=x-y;}
    else {a=x+sign*times(p,y);b=y+sign*times(p,x);}
}
template<int sign> void run(std::vector<I>& v,I p) {
    for(U step=1;step<count;step*=2)
        for(U j=0;j<count;j+=2*step)
            for(U k=j;k<j+step;++k)
                pair<sign>(v[k],v[k+step],p);
    // The omitted corner is fixed to plus; flipping it is equivalent to flipping all others.
    if constexpr(sign!=0)
        for(U j=0;j<count/2;++j) pair<sign>(v[j],v[(count-1)^j],p);
}
int main() {
    U low[3]{};
    U checker=0;
    for(U z=0;z<3;z++) for(U y=0;y<3;y++) for(U x=0;x<3;x++) {
        U i=z*9+y*3+x;
        if(x<2)low[0]|=U(1)<<i;
        if(y<2)low[1]|=U(1)<<i;
        if(z<2)low[2]|=U(1)<<i;
        if((x+y+z)%2)checker|=U(1)<<i;
    }
    std::vector<unsigned char> edges(count);
    for(U s=0;s<count;++s)
        edges[s]=__builtin_popcount((s^(s>>1))&low[0])+__builtin_popcount((s^(s>>3))&low[1])
                 +__builtin_popcount((s^(s>>9))&low[2]);
    std::vector<I> v(count);
    int direction;
    std::string label;
    I p;
    while(std::cin>>label>>direction>>p) {
        std::array<I,55> levels{};
        for(auto& x:levels) if(!(std::cin>>x))return 1;
        for(U i=0;i<count;++i)v[i]=levels[edges[i]];
        if(direction==0)run<0>(v,p);
        else if(direction==1)run<1>(v,p);
        else if(direction==-1)run<-1>(v,p);
        else return 1;
        std::array<Sum,28> grouped{};
        I minimum=std::numeric_limits<I>::max(),other=minimum,maximum=0; U witness=0;
        for(U s=0;s<count;++s) {
            I value=v[s];
            if(value<minimum){minimum=value;witness=s;}
            if(s!=checker)other=std::min(other,value);
            maximum=std::max(maximum,std::max(value,-value));
            unsigned k=__builtin_popcount(s);
            unsigned group=(direction==0 ? k+(k&1) : std::abs(27-2*int(k)));
            grouped[group].add(value);
        }
        std::cout<<label<<','<<direction<<','<<p<<','<<minimum<<','<<witness<<','<<other<<','<<maximum;
        for(auto& g:grouped)std::cout<<','<<decimal(g.lo)<<':'<<decimal(g.middle)<<':'<<decimal(g.hi);
        std::cout<<'\n'<<std::flush;
    }
}
