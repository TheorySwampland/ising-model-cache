// Exhaustive integer degree buckets for free rectangular Ising graphs (N <= 27).
// Build: c++ -std=c++17 -O3 rotor-degree-probe.cpp -o probe
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint32_t;
using Wide=__uint128_t;
constexpr Wide scale=Wide(1)<<74;
constexpr uint64_t denominator=1000000000000000ULL;
constexpr uint64_t numerator=641908664851163ULL;
int pop(U s) {return __builtin_popcount(s);}
std::string digits(Wide x) {
    if(!x) return "0";
    std::string out;
    do { out.push_back(char('0'+x%10)); x/=10; } while(x);
    std::reverse(out.begin(),out.end());
    return out;
}

struct Box {
    int nx,ny,nz,n,edges=0;
    U all,waist=0,caps=0,skin=0;
    std::array<int,3> shift;
    std::array<U,3> lower{};
    std::vector<U> neighbors;
    std::vector<Wide> weight;
    Box(int x,int y,int z):nx(x),ny(y),nz(z),n(x*y*z),shift{1,x,x*y},neighbors(n) {
        if(n>27 || x<2 || y<2 || z<2) throw std::invalid_argument("supported 3D box has N <= 27");
        all=(U(1)<<n)-1;
        for(int k=0;k<z;++k) for(int j=0;j<y;++j) for(int i=0;i<x;++i) {
            int v=(k*y+j)*x+i;
            for(int a=0;a<3;++a) if((a==0 && i+1<x)||(a==1 && j+1<y)||(a==2 && k+1<z)) {
                int w=v+shift[a];
                neighbors[v]|=U(1)<<w; neighbors[w]|=U(1)<<v;
                lower[a]|=U(1)<<v; ++edges;
            }
            U bit=U(1)<<v;
            if(k>=(z-1)/2 && k<=z/2) waist|=bit;
            if(k==0 || k+1==z) caps|=bit;
            if(i==0 || j==0 || k==0 || i+1==x || j+1==y || k+1==z) skin|=bit;
        }
        weight={scale};
        for(int i=0;i<edges;++i) weight.push_back(weight.back()*numerator/denominator);
    }
    U sensor(const std::string& name) const {
        if(name=="all") return all;
        if(name=="waist") return waist;
        if(name=="caps") return caps;
        if(name=="skin") return skin;
        if(name=="core") return all^skin;
        throw std::invalid_argument("unknown sensor");
    }
    struct Counts {U one=0,two=0,four=0; int q=0;};
    Counts count(U spin) const {
        Counts c;
        for(int a=0;a<3;++a) {
            U d=(spin^(spin>>shift[a])) & lower[a];
            c.q+=pop(d);
            for(U b : {d,U(d<<shift[a])}) {
                U carry=c.one&b;
                c.one^=b; c.four^=c.two&carry; c.two^=carry;
            }
        }
        return c;
    }
};

struct Basis {
    U pivots=0;
    std::vector<U> vectors;
    Basis(const Box& g,U obs) {
        std::vector<U> rows;
        for(int i=0;i<g.n;++i) if(obs>>i&1U) {
            U row=g.neighbors[i];
            if(pop(row)%2) row^=U(1)<<i;
            rows.push_back(row&~U(1)); // first spin fixed positive
        }
        std::vector<int> piv;
        for(int j=1;j<g.n;++j) {
            size_t p=piv.size(),k=p;
            while(k<rows.size() && !(rows[k]>>j&1U)) ++k;
            if(k==rows.size()) continue;
            std::swap(rows[k],rows[p]);
            for(k=0;k<rows.size();++k) if(k!=p && (rows[k]>>j&1U)) rows[k]^=rows[p];
            piv.push_back(j); pivots|=U(1)<<j;
        }
        for(int j=1;j<g.n;++j) if(!(pivots>>j&1U)) {
            U w=U(1)<<j;
            for(size_t i=0;i<piv.size();++i) if(rows[i]>>j&1U) w|=U(1)<<piv[i];
            vectors.push_back(w);
        }
    }
};

struct Moment {
    Wide first=0,second=0;
    int initial=-1;
    bool varying=false;
    void add(int t,Wide w) {
        if(initial<0) initial=t;
        varying|=t!=initial;
        first+=w*t; second+=w*(t*t);
    }
    std::array<Wide,2> loss(Wide mass) const {
        if(!varying) return {0,0};
        Wide a=first/mass,r=first%mass;
        Wide d=second+a*a*mass-2*a*first;
        constexpr Wide den=Wide(1)<<24;
        Wide h=(r*den)/mass;
        Wide ceil_part=(r*(h+1)+den-1)/den;
        return {d>ceil_part?d-ceil_part:0,d-(r*h)/den};
    }
};
struct Bucket {
    U size=0,first_spin=0,second_spin=0,spin_other_m=0,first_inner=0;
    Wide mass=0,max_weight=0,q_mass=0;
    int min_q=100;
    bool uncertain_inner=false;
    Moment global,inner;
    void add(const Box& g,U s,int q) {
        U folded=std::min(s&g.waist,(s^g.all)&g.waist);
        int m=g.n-2*pop(s),z=pop(g.waist)-2*pop(s&g.waist);
        if(!size) {first_spin=s; first_inner=folded;}
        if(size==1) second_spin=s;
        if(size && m*m!=global.initial) spin_other_m=s;
        uncertain_inner|=folded!=first_inner;
        ++size; mass+=g.weight[q]; q_mass+=q*g.weight[q];
        if(q<min_q) {min_q=q; max_weight=g.weight[q];}
        global.add(m*m,g.weight[q]); inner.add(z*z,g.weight[q]);
    }
};
struct Totals {
    uint64_t states=0,buckets=0,ambiguous_buckets=0,ambiguous_states=0;
    U max_size=0;
    Wide mass=0,amb=0,amb_inner=0,uncertain_m=0,map_weight=0;
    double weighted_entropy=0,entropy_correction=0;
    std::array<Wide,2> first{},second{},loss_lo{},loss_hi{};
    std::map<U,uint64_t> classes;
    std::map<U,std::pair<uint64_t,Wide>> masks;
    int witness_priority=0;
    U witness_a=0,witness_b=0;
    void collect(const Bucket& b) {
        if(!b.size) return;
        ++buckets; states+=b.size; mass+=b.mass; map_weight+=b.max_weight;
        ++classes[b.size]; max_size=std::max(max_size,b.size);
        if(b.size>1) {
            ++ambiguous_buckets; ambiguous_states+=b.size; amb+=b.mass;
            // Center energies at the MAP state to keep both terms nonnegative.
            double log_ratio=std::log1p(double(b.mass-b.max_weight)/double(b.max_weight));
            double delta=double(b.mass)*log_ratio+2*0.221654626*double(b.q_mass-b.min_q*b.mass);
            double term=delta/std::log(2.)-entropy_correction;
            double updated=weighted_entropy+term;
            entropy_correction=(updated-weighted_entropy)-term; weighted_entropy=updated;
            int p=b.global.varying ? 2 : 1;
            if(p>witness_priority) {
                witness_priority=p; witness_a=b.first_spin;
                witness_b=b.global.varying ? b.spin_other_m : b.second_spin;
            }
        }
        if(b.uncertain_inner) amb_inner+=b.mass;
        if(b.global.varying) uncertain_m+=b.mass;
        int a=0;
        for(const Moment* m:{&b.global,&b.inner}) {
            first[a]+=m->first; second[a]+=m->second;
            auto interval=m->loss(b.mass); loss_lo[a]+=interval[0]; loss_hi[a]+=interval[1];
            ++a;
        }
    }
};

struct Record {
    uint64_t key;
    U spin;
    int q;
    bool operator<(const Record& b) const {return key<b.key;}
};
Totals enumerate(const Box& g,U obs,const Basis& k,Totals& parity) {
    Totals total;
    if(pop(obs)<=3) {
        std::vector<Bucket> bins(1U<<(3*pop(obs)));
        std::vector<Bucket> parity_bins(1U<<pop(obs));
        for(U s=0;s<=g.all;s+=2) {
            auto c=g.count(s);
            U key=0,parity_key=0;
            for(U v=obs;v;v&=v-1) {
                U b=v&-v;
                key=8*key+bool(c.one&b)+2*bool(c.two&b)+4*bool(c.four&b);
                parity_key=2*parity_key+bool(c.one&b);
            }
            bins[key].add(g,s,c.q);
            parity_bins[parity_key].add(g,s,c.q);
        }
        for(auto& b:bins) total.collect(b);
        for(auto& b:parity_bins) parity.collect(b);
        return total;
    }
    std::vector<U> kernel{0};
    for(U v:k.vectors) {
        size_t n=kernel.size();
        kernel.resize(2*n);
        for(size_t i=0;i<n;++i) kernel[n+i]=kernel[i]^v;
    }
    std::vector<Record> records(kernel.size());
    U rep=0;
    do {
        Bucket whole;
        for(size_t i=0;i<kernel.size();++i) {
            U s=rep^kernel[i]; auto c=g.count(s);
            records[i]={(uint64_t(c.two&obs)<<32)|(c.four&obs),s,c.q};
            whole.add(g,s,c.q);
        }
        parity.collect(whole);
        std::sort(records.begin(),records.end());
        for(size_t start=0;start<records.size();) {
            size_t end=start+1;
            while(end<records.size() && records[end].key==records[start].key) ++end;
            Bucket b;
            for(size_t i=start;i<end;++i) {
                auto& r=records[i]; b.add(g,r.spin,r.q);
                if(obs==g.all) for(size_t j=start;j<i;++j) {
                    auto& t=records[j];
                    auto& entry=total.masks[r.spin^t.spin];
                    entry.first+=2; entry.second+=g.weight[r.q]+g.weight[t.q];
                }
            }
            total.collect(b); start=end;
        }
        rep=(rep-k.pivots)&k.pivots;
    } while(rep);
    return total;
}
void summary(const char* tag,const std::string& id,const Box& g,U obs,const Basis& k,const Totals& t) {
    std::cout<<tag<<','<<id<<','<<g.edges<<','<<pop(obs)<<','<<k.vectors.size()<<','<<t.states<<','
        <<t.buckets<<','<<t.ambiguous_buckets<<','<<t.ambiguous_states<<','<<t.max_size<<','
        <<digits(t.mass)<<','<<digits(t.amb)<<','<<digits(t.amb_inner)<<','<<digits(t.uncertain_m);
    for(int i=0;i<2;++i) std::cout<<','<<digits(t.first[i])<<','<<digits(t.second[i])<<','
        <<digits(t.loss_lo[i])<<','<<digits(t.loss_hi[i]);
    std::cout<<','<<t.witness_a<<','<<t.witness_b<<'\n';
}
int main(int argc,char** argv) {
    if(argc!=5) return 1;
    Box g(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]));
    std::string name=argv[4]; U obs=g.sensor(name); Basis k(g,obs);
    Totals parity;
    Totals t=enumerate(g,obs,k,parity); assert(t.states==(uint64_t(1)<<(g.n-1)));
    assert(parity.states==t.states && parity.mass==t.mass && parity.first==t.first);
    assert(parity.classes.size()==1 && parity.max_size==(uint64_t(1)<<k.vectors.size()));
    std::string id=std::to_string(g.nx)+"x"+std::to_string(g.ny)+"x"+std::to_string(g.nz)+","+name;
    summary("S",id,g,obs,k,t); summary("P",id,g,obs,k,parity);
    std::cout<<"I,"<<id<<','<<digits(t.mass)<<','<<digits(t.map_weight)<<','<<digits(parity.map_weight)
             <<','<<std::setprecision(17)<<t.weighted_entropy/double(t.mass)<<','
             <<parity.weighted_entropy/double(parity.mass)<<'\n';
    for(auto [size,count]:t.classes) std::cout<<"H,"<<id<<','<<size<<','<<count<<'\n';
    for(const auto& [mask,count]:t.masks) std::cout<<"D,"<<id<<','<<mask<<','<<count.first
                                                   <<','<<digits(count.second)<<'\n';
}
