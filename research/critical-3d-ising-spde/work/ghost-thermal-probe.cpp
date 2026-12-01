// Single-core finite-volume spin enumeration and periodic Swendsen-Wang measurements.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using I=std::int64_t;
using U=std::uint32_t;
using P=std::array<int,3>;
constexpr double beta=.221654626;
struct Graph {
    P d;bool per;int n;
    std::vector<P> pos;std::vector<std::array<int,2>> edges;
    std::map<P,std::vector<int>> shifts;
    std::vector<int> direction[3];
    Graph(P dim,bool periodic,bool all_shifts=true):d(dim),per(periodic),n(d[0]*d[1]*d[2]){
        for(int k=0;k<n;++k)pos.push_back({k%d[0],k/d[0]%d[1],k/(d[0]*d[1])});
        for(int i=0;i<n;++i)for(int a=0;a<3;++a){
            auto c=pos[i];++c[a];if(!per&&c[a]==d[a])continue;
            c[a]%=d[a];int j=site(c);edges.push_back({i,j});direction[a].push_back(i);
        }
        if(per)for(int k=0;k<=d[2]/2;++k)for(int j=0;j<=k;++j)for(int i=0;i<=j;++i){
            P delta{i,j,k};if(!all_shifts && delta!=P{0,0,1})continue;
            auto& s=shifts[delta];
            for(auto c:pos){for(int a=0;a<3;++a)c[a]=(c[a]+delta[a])%d[a];s.push_back(site(c));}
        }
    }
    int site(P c)const{return c[0]+d[0]*(c[1]+d[1]*c[2]);}
};
struct Rel {int u,v;};
std::vector<Rel> make_reps(const Graph& g,std::vector<std::vector<int>>& ids,bool axial_source=false) {
    int n=g.n;ids.assign(n,std::vector<int>(n,-1));std::vector<Rel> reps;
    if(g.per){
        for(const auto& entry:g.shifts){
            if(entry.first==P{0,0,0})continue;
            auto v=g.site(entry.first);int id=reps.size();reps.push_back({0,v});
            for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
                P key;for(int a=0;a<3;++a){int d=std::abs(g.pos[i][a]-g.pos[j][a]);key[a]=std::min(d,g.d[a]-d);}
                std::sort(key.begin(),key.end());if(key==entry.first)ids[i][j]=ids[j][i]=id;
            }
        }
    }else{
        std::vector<std::vector<int>> sym;P p{0,1,2};
        do{
            if(g.d[p[0]]!=g.d[0]||g.d[p[1]]!=g.d[1]||g.d[p[2]]!=g.d[2]||(axial_source&&p[2]!=2))continue;
            for(int mask=0;mask<8;++mask){
                std::vector<int> s;
                for(auto c:g.pos){P t;for(int a=0;a<3;++a)t[a]=mask>>a&1?g.d[a]-1-c[p[a]]:c[p[a]];s.push_back(g.site(t));}
                sym.push_back(s);
            }
        }while(std::next_permutation(p.begin(),p.end()));
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(ids[i][j]<0){
            int k=reps.size();reps.push_back({i,j});
            for(auto& s:sym)ids[s[i]][s[j]]=ids[s[j]][s[i]]=k;
        }
    }
    return reps;
}
void exact(const Graph& g) {
    if(g.n>27)throw std::invalid_argument("enumeration cap");
    std::vector<std::vector<int>> ids;
    auto reps=make_reps(g,ids);int m=g.edges.size(),nr=reps.size(),n=g.n;
    std::vector<I> table((m+1)*(3+2*nr));std::vector<U> masks;
    for(auto [u,v]:reps)masks.push_back((1U<<u)|(1U<<v));
    struct Shift{U bits;int step;};std::vector<Shift> mask;
    for(int a=0,step=1;a<3;step*=g.d[a],++a){
        U straight=0,wrap=0;for(int i:g.direction[a]){
            if(g.pos[i][a]+1<g.d[a])straight|=1U<<i;else wrap|=1U<<i;}
        mask.push_back({straight,step});if(wrap)mask.push_back({wrap,-step*(g.d[a]-1)});
    }
    for(U s=0;s<(1U<<n);s+=2){
        int cut=0;for(auto [bits,h]:mask)cut+=std::popcount((s^(h>0?s>>h:s<<-h))&bits);
        I mag=n-2*std::popcount(s),m2=mag*mag;auto* t=table.data()+cut*(3+2*nr);
        ++t[0];t[1]+=m2;t[2]+=m2*m2;
        for(int k=0;k<nr;++k)if(std::has_single_bit(s&masks[k])){++t[3+2*k];t[4+2*k]+=m2;}
    }
    std::cout<<"G,"<<g.d[0]<<','<<g.d[1]<<','<<g.d[2]<<','<<g.per<<','<<m<<'\n';
    for(int k=0;k<nr;++k)std::cout<<"R,"<<k<<','<<reps[k].u<<','<<reps[k].v<<'\n';
    for(int i=0;i<n;++i){std::cout<<"P,"<<i;for(auto j:ids[i])std::cout<<','<<j;std::cout<<'\n';}
    for(int k=0;k<=m;++k){auto* t=table.data()+k*(3+2*nr);if(!t[0])continue;
        std::cout<<"E,"<<k;for(int j=0;j<3+2*nr;++j)std::cout<<','<<t[j];std::cout<<'\n';}
}
void transfer(const Graph& g,int end_width){
    int w=g.d[0]*g.d[1],count=1<<w;
    if(w>16||g.per)throw std::invalid_argument("free slice cap");
    std::vector<std::vector<int>> ids;auto rep=make_reps(g,ids,end_width>0);
    std::vector<double> weights(2*w+1,1),local(count);std::vector<int> mag(count);
    double u=std::exp(-2*beta);for(int k=1;k<=2*w;++k)weights[k]=weights[k-1]*u;
    for(int s=0;s<count;++s){
        int diff=0;for(auto [i,j]:g.edges)if(i<w&&j<w)diff+=((s>>i)^(s>>j))&1;
        local[s]=weights[diff];mag[s]=w-2*std::popcount(unsigned(s));
    }
    std::cout<<"G,"<<g.d[0]<<','<<g.d[1]<<','<<g.d[2]<<",0,"<<u<<'\n';
    for(int k=0;k<int(rep.size());++k)std::cout<<"R,"<<k<<','<<rep[k].u<<','<<rep[k].v<<'\n';
    for(int i=0;i<g.n;++i){std::cout<<"P,"<<i;for(auto t:ids[i])std::cout<<','<<t;std::cout<<'\n';}
    auto compute=[&](int u1,int v1,int degree){
        std::vector<std::vector<double>> a(degree+1,std::vector<double>(count));
        std::fill(a[0].begin(),a[0].end(),1);
        for(int h=0;h<g.d[2];++h){
            if(h)for(auto& v:a)for(int k=0;k<w;++k){
                int b=1<<k;
                for(int i=0;i<count;i+=2*b)for(int j=i;j<i+b;++j){
                    double l=v[j],r=v[j+b];v[j]=l+u*r;v[j+b]=r+u*l;
                }
            }
            unsigned mask=0;
            for(int site:{u1,v1})if(site>=0&&site/w==h)mask^=1U<<(site%w);
            for(int s=0;s<count;++s){
                double m=(!end_width||h<end_width||h>=g.d[2]-end_width)?mag[s]:0;
                double m2=m*m,fac=(std::popcount(mask&unsigned(s))%2?-local[s]:local[s]);
                double a0=a[0][s],a1=a[1][s],a2=a[2][s];
                if(degree==4){
                    double a3=a[3][s];
                    a[4][s]=fac*(a[4][s]+4*m*a3+6*m2*a2+4*m2*m*a1+m2*m2*a0);
                    a[3][s]=fac*(a3+3*m*a2+3*m2*a1+m2*m*a0);
                }
                a[2][s]=fac*(a2+2*m*a1+m2*a0);
                a[1][s]=fac*(a1+m*a0);a[0][s]=fac*a0;
            }
        }
        std::cout<<"M,"<<u1<<','<<v1;
        for(auto& v:a){
            for(int stride=1;stride<count;stride*=2)
                for(int i=0;i<count;i+=2*stride)v[i]+=v[i+stride];
            std::cout<<','<<v[0];
        }
        std::cout<<'\n';
    };
    compute(-1,-1,4);for(auto [i,j]:rep)compute(i,j,2);
}
struct FK {
    const Graph& g;std::mt19937_64 rng;std::vector<int> parent,sizes,root;
    std::vector<unsigned char> spins,cluster_sign;std::uint64_t threshold;
    FK(const Graph& graph,unsigned chain):g(graph),rng(0xe68d7129ULL+g.n*123477ULL+chain*39818237ULL),
        parent(g.n),sizes(g.n),root(g.n),spins(g.n),cluster_sign(g.n){
        threshold=std::ldexp(-std::expm1(-2*beta),64);
        for(auto& q:spins)q=chain%2?rng()>>63:0;
    }
    int find(int i){while(i!=parent[i]){parent[i]=parent[parent[i]];i=parent[i];}return i;}
    void sweep(){
        std::iota(parent.begin(),parent.end(),0);std::fill(sizes.begin(),sizes.end(),1);
        for(auto [i,j]:g.edges)if(spins[i]==spins[j]&&rng()<threshold){
            int a=find(i),b=find(j);if(a==b)continue;if(sizes[a]<sizes[b])std::swap(a,b);
            parent[b]=a;sizes[a]+=sizes[b];
        }
        for(int i=0;i<g.n;++i)if(parent[i]==i)cluster_sign[i]=rng()>>63;
        for(int i=0;i<g.n;++i){root[i]=find(i);spins[i]=cluster_sign[root[i]];}
    }
};
void measure(const Graph& g,int chain,int burn,int blocks,int count,int stride,bool full){
    FK model(g,chain);for(int i=0;i<burn;++i)model.sweep();
    std::vector<P> deltas;for(auto& entry:g.shifts)if(entry.first!=P{0,0,0}&& (full||entry.first==P{0,0,1}))deltas.push_back(entry.first);
    std::vector<unsigned char> pairclass;std::vector<double> pairs(deltas.size());
    if(full){
        if(deltas.size()>=255)throw std::invalid_argument("full orbit table exceeds byte index");
        std::map<P,int> ids;for(int k=0;k<int(deltas.size());++k)ids[deltas[k]]=k;
        for(int i=0;i<g.n;++i)for(int j=i+1;j<g.n;++j){
            P d;for(int a=0;a<3;++a){int t=std::abs(g.pos[i][a]-g.pos[j][a]);d[a]=std::min(t,g.d[a]-t);}
            std::sort(d.begin(),d.end());int k=ids.at(d);pairclass.push_back(k);++pairs[k];
        }
    }
    std::cout<<"F,"<<g.d[0]<<','<<chain<<','<<burn<<','<<blocks<<','<<count<<','<<stride<<'\n';
    for(P t:deltas)std::cout<<"D,"<<t[0]<<','<<t[1]<<','<<t[2]<<'\n';
    for(int b=0;b<blocks;++b){
        std::vector<double> accum(3+3*deltas.size());
        for(int it=0;it<count;++it){
            for(int j=0;j<stride;++j)model.sweep();
            double s2=0,s4=0;for(int i=0;i<g.n;++i)if(model.parent[i]==i){
                double v=double(model.sizes[i])/g.n,w=v*v;s2+=w;s4+=w*w;
            }
            accum[0]+=s2;accum[1]+=3*s2*s2-2*s4;
            std::vector<double> connected(deltas.size()),products(deltas.size());
            if(full){
                std::size_t index=0;
                for(int i=0;i<g.n;++i){int u=model.root[i],su=model.sizes[u];
                    for(int j=i+1;j<g.n;++j){unsigned k=pairclass[index++];int v=model.root[j];
                        if(u==v)++connected[k];else products[k]+=double(su)*model.sizes[v];}}
            }else{
                pairs[0]=g.edges.size();
                for(auto [i,j]:g.edges){int u=model.root[i],v=model.root[j];if(u==v)++connected[0];else products[0]+=double(model.sizes[u])*model.sizes[v];}
            }
            accum[2]+=connected[0]/pairs[0];
            for(int l=0;l<int(deltas.size());++l){
                double e=connected[l]/pairs[l],p=products[l]/pairs[l];
                accum[3+3*l]+=e;accum[4+3*l]+=s2*e;accum[5+3*l]+=2*p/(double(g.n)*g.n);
            }
        }
        std::cout<<"B,"<<b;for(auto v:accum)std::cout<<','<<v/count;std::cout<<'\n';
    }
}
int main(int argc,char** argv){
    try{
        std::cout<<std::setprecision(17);
        if((argc==5||argc==6)&&std::string(argv[1])=="transfer"){
            P d{std::stoi(argv[2]),std::stoi(argv[3]),std::stoi(argv[4])};
            if(*std::min_element(d.begin(),d.end())<2||*std::max_element(d.begin(),d.end())>8||d[0]*d[1]>16)
                throw std::invalid_argument("transfer shape");
            int width=argc==6?std::stoi(argv[5]):0;
            if(width<0||2*width>d[2])throw std::invalid_argument("source slab width");
            transfer(Graph(d,false),width);return 0;
        }
        if(argc==6&&std::string(argv[1])=="exact"){
            P d{std::stoi(argv[2]),std::stoi(argv[3]),std::stoi(argv[4])};
            if(*std::min_element(d.begin(),d.end())<2||*std::max_element(d.begin(),d.end())>7)throw std::invalid_argument("shape");
            exact(Graph(d,std::stoi(argv[5])!=0));return 0;
        }
        if(argc==9&&std::string(argv[1])=="fk"){
            int l=std::stoi(argv[2]);if(l<3||l>80)throw std::invalid_argument("torus side");
            bool full=std::stoi(argv[8])!=0;
            measure(Graph({l,l,l},true,full),std::stoi(argv[3]),std::stoi(argv[4]),std::stoi(argv[5]),std::stoi(argv[6]),std::stoi(argv[7]),full);return 0;
        }
        if(argc==7&&std::string(argv[1])=="snap"){
            int l=std::stoi(argv[2]),chain=std::stoi(argv[3]),burn=std::stoi(argv[4]),num=std::stoi(argv[5]),stride=std::stoi(argv[6]);
            if(l<3||l>40||num<1||stride<1||burn<0)throw std::invalid_argument("snapshot schedule");
            Graph g({l,l,l},true,false);FK model(g,chain+100);std::vector<std::uint16_t> row(g.n);
            for(int i=0;i<burn;++i)model.sweep();
            for(int i=0;i<num;++i){for(int k=0;k<stride;++k)model.sweep();
                for(int j=0;j<g.n;++j)row[j]=model.root[j];
                std::cout.write(reinterpret_cast<const char*>(row.data()),row.size()*sizeof(row[0]));}
            return 0;
        }
        throw std::invalid_argument("exact X Y Z periodic | fk L chain burn blocks samples stride full");
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
