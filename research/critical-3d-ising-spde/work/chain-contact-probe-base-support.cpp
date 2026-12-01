// Independent all-edge support sweep; also conditions the original odd root on the uncoloured union.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using Num=long double;
using Mask=std::uint32_t;
using Finger=std::array<unsigned short,16>;
constexpr int n=12,m=20,vertex_size=1<<n,edge_size=1<<m;
constexpr Num beta=.221654626L;
constexpr int center=0xf0;

struct Sum{
    Num sum=0,correction=0;
    void add(Num x){Num y=x-correction,z=sum+y;correction=(z-sum)-y;sum=z;}
};
struct Graph{
    std::array<std::array<int,2>,m> edges;
    std::vector<unsigned short> boundary;
    std::vector<unsigned char> rank;
    std::vector<std::array<unsigned short,3>> roots;
    Graph():boundary(edge_size),rank(edge_size),roots(edge_size){
        int ne=0;
        for(int i=0;i<n;++i){
            if(!(i%2))edges[ne++]={i,i+1};
            if(i%4<2)edges[ne++]={i,i+2};
            if(i<8)edges[ne++]={i,i+4};
        }
        if(ne!=m)throw std::runtime_error("size");
        for(Mask mask=0;mask<edge_size;++mask){
            if(mask){
                auto [u,v]=edges[std::countr_zero(mask)];
                boundary[mask]=boundary[mask&(mask-1)]^(1<<u)^(1<<v);
            }
            std::array<int,n> components;
            for(int i=0;i<n;++i)components[i]=1<<i;
            int r=0;
            for(Mask tmp=mask;tmp;tmp&=tmp-1){
                auto [i,j]=edges[std::countr_zero(tmp)];
                int a=components[i],b=components[j];
                if(a==b)continue;
                ++r;
                for(int t=a|b;t;t&=t-1)components[std::countr_zero((Mask)t)]=a|b;
            }
            rank[mask]=r;
            roots[mask]={(unsigned short)components[0],(unsigned short)components[3],(unsigned short)components[7]};
        }
    }
};
void add_positive_even_support(std::vector<Num>& w, Num even){
    for(int stride=1;stride<edge_size;stride*=2)
        for(int start=0;start<edge_size;start+=2*stride)
            for(int j=0;j<stride;++j)w[start+j+stride]+=even*w[start+j];
}
struct Class{
    Num weight;
    Finger count{},at{};std::array<unsigned short,16> hit{};
    int possible=0,sure=0;
};
using Classes=std::vector<Class>;
Classes arm(const Graph& g, int case_id,int arm_id,int endpoint_mask,int root_id,int window){
    std::vector<std::uint32_t> allowed;
    std::array<Num,m+1> upower{},opower{},tpower{};
    for(int k=0;k<=m;++k){
        upower[k]=std::pow(std::tanh(beta),k);
        opower[k]=std::pow(std::sinh(beta),k);
        tpower[k]=std::pow(std::sinh(2*beta),k);
    }
    std::vector<Num> single(edge_size),joined(edge_size);
    std::array<std::array<Sum,vertex_size>,3> laws{};
    std::vector<Finger> hist(edge_size);
    for(Mask e=0;e<edge_size;++e)if(g.boundary[e]==endpoint_mask){
        allowed.push_back(e);int k=std::popcount(e);
        single[e]=opower[k];joined[e]=tpower[k];
        laws[0][g.roots[e][root_id]].add(upower[k]);
        const int inc=(g.roots[e][root_id]&window)>>4;
        const Mask options=(edge_size-1)^e;
        for(Mask extra=options;;extra=(extra-1)&options){
            ++hist[e|extra][inc];
            if(!extra)break;
        }
    }
    if(allowed.size()!=512)throw std::runtime_error("cycle sector");
    add_positive_even_support(single,std::cosh(beta)-1);
    add_positive_even_support(joined,std::cosh(2*beta)-1);
    std::map<Finger,Sum> classes;
    for(Mask U=0;U<edge_size;++U){
        if(!joined[U])continue;
        int vertex=g.roots[U][root_id];
        Num mass=std::ldexp(joined[U],-g.rank[U]);
        laws[1][vertex].add(single[U]);laws[2][vertex].add(mass);
        const int ways=1<<(std::popcount(U)-g.rank[U]);
        Finger f{};int sum=0;
        for(int k=0;k<16;++k){sum+=hist[U][k];f[k]=hist[U][k]*(512/ways);}
        if(sum!=ways)throw std::runtime_error("conditional support multiplicity");
        classes[f].add(mass);
    }
    std::array<Num,3> normal{};
    for(int kind=0;kind<3;++kind){
        Sum z;for(const auto& x:laws[kind])z.add(x.sum);normal[kind]=z.sum;
        for(int v=0;v<vertex_size;++v)if(laws[kind][v].sum)
            std::cout<<"root"<<','<<case_id<<','<<arm_id<<','<<kind<<','<<v<<','<<laws[kind][v].sum/z.sum<<'\n';
    }
    Classes out;
    for(auto& [f,scale]:classes){
        Class c;c.count=f;c.weight=scale.sum/normal[2];
        for(int k=0;k<16;++k)if(f[k]){
            for(int mask=0;mask<16;++mask){
                if((mask&k)==mask)c.at[mask]+=f[k];
                if(mask&k)c.hit[mask]+=f[k];
            }
        }
        for(int i=0;i<4;++i){
            if(c.at[1<<i])c.possible|=1<<i;
            if(c.at[1<<i]==512)c.sure|=1<<i;
        }
        out.push_back(c);
    }
    return out;
}
void posterior(int t,const Classes& a,const Classes& b){
    std::array<Sum,9> sum{};
    for(const Class& x:a)for(const Class& y:b){
        Num w=x.weight*y.weight;
        if(!(x.possible & y.possible))continue;
        Num mean=0,two=0,actual=0,best=0;std::array<Num,16> event{};
        for(int i=0;i<4;++i){
            int I=1<<i;Num shared=Num(x.at[I])*y.at[I]/262144;
            mean+=shared;best=std::max(best,shared);
            event[I]=shared;
            for(int j=0;j<i;++j){int J=I|(1<<j);event[J]=Num(x.at[J])*y.at[J]/262144;two+=event[J];}
        }
        for(int k=0;k<16;++k)actual+=Num(x.count[k])*y.hit[k]/262144;
        sum[0].add(w);
        if(x.sure&y.sure)sum[1].add(w);
        sum[2].add(w*best);sum[3].add(w*mean*mean/(mean+2*two));sum[4].add(w*actual);
        sum[5].add(w*mean);sum[6].add(w*(mean+2*two));
        Num bonf=0;std::array<Num,16> bound{};
        for(unsigned mask=1;mask<16;++mask){
            const unsigned site=mask&(-mask),rest=mask^site;
            bound[mask]=bound[rest]+event[site];
            for(unsigned j=rest;j;j&=j-1)bound[mask]-=event[site|(j&(-j))];
            bonf=std::max(bonf,bound[mask]);
        }
        sum[7].add(w*bonf);sum[8].add(w*std::max(bonf,mean*mean/(mean+2*two)));
    }
    std::cout<<"posterior,"<<t<<','<<a.size()<<','<<b.size();
    for(const auto& u:sum)std::cout<<','<<u.sum;
    std::cout<<'\n';
}
int main(){
    std::cout<<std::setprecision(20);
    Graph graph;
    for(int t=0;t<2;++t){
        int a=t?17:257,b=t?2176:2056,win=t?0x60:center;
        auto first=arm(graph,t,0,a,0,win);
        auto second=arm(graph,t,1,b,t?2:1,win);
        posterior(t,first,second);
    }
}
