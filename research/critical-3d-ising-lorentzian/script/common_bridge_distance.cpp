// Cross every red trace of one chain with every independent blue trace of another.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Count=std::int64_t;
struct Trace {
    int r,half,lag;
    double beta;
    std::uint64_t seed;
    std::vector<std::vector<int>> red,blue;
};

struct Bond {
    std::array<int,3> start;
    int axis;
    Bond(int key,int n):start{key/3/n/n,key/3/n%n,key/3%n},axis(key%3) {}

    int rotated_key(int n) const {
        int x=n-1-start[0]-(axis==0),y=n-1-start[1]-(axis==1);
        return 3*((x*n+y)*n+start[2])+axis;
    }
    int distance(const Bond& other) const {
        int d=0;
        for (int k=0;k<3;++k)
            d=std::max({d,start[k]-other.start[k]-(other.axis==k),
                         other.start[k]-start[k]-(axis==k)});
        return d;
    }
};

Trace read_trace(const char* path,int cap) {
    std::ifstream in(path);
    std::string tag,line;
    int records;
    Trace t;
    if (!(in>>tag>>t.r>>t.half>>t.beta>>t.lag>>t.seed>>records) || tag!="bridge_trace_v1" ||
        t.half<1 || t.half>70 || records<1)
        throw std::runtime_error(std::string("invalid trace header in ")+path);
    std::getline(in,line);
    int n=2*t.half+1;
    for (int i=0;i<records;++i) for (int side=0;side<2;++side) {
        if (!std::getline(in,line)) throw std::runtime_error("incomplete trace");
        std::istringstream row(line);
        int size;
        if (!(row>>size) || size<0 || size>=n*n*n) throw std::runtime_error("invalid bridge count");
        std::vector<int> keys;
        for (int j=0;j<size;++j) {
            int signed_id;
            if (!(row>>signed_id) || !signed_id || signed_id>3*n*n*n || signed_id< -3*n*n*n)
                throw std::runtime_error("invalid bridge id");
            int key=std::abs(signed_id)-1;
            Bond bond(key,n);
            if (bond.start[bond.axis]+1>=n) throw std::runtime_error("bridge leaves graph");
            keys.push_back(key);
        }
        if (row>>tag) throw std::runtime_error("unexpected trace column");
        if (i<cap) (side ? t.blue : t.red).push_back(std::move(keys));
    }
    if (in>>tag) throw std::runtime_error("unexpected trace record");
    return t;
}

struct Counts {
    Count sum=0,square=0,hit=0,runs=0,run_square=0,multiple_runs=0;
    Count middle=0,middle_square=0,middle_hit=0,diagonal_sum=0,diagonal_hit=0;
    std::vector<Count> pairs,within;
    explicit Counts(int bands):pairs(bands),within(bands) {}

    void add(const std::vector<int>& shared,const std::vector<Bond>& red,
             const std::vector<int>& bin,int r,int half,bool diagonal) {
        Count x=shared.size();
        if (!x) return;
        ++hit; sum+=x; square+=x*x;
        if (diagonal) {++diagonal_hit; diagonal_sum+=x;}
        Count y=0,m=0,adjacent=0;
        std::vector<int> component;
        for (size_t i=0;i<shared.size();++i) {
            const auto& e=red[shared[i]];
            // Shared edges are in order on a simple red source path.
            if (i==0 || e.distance(red[shared[i-1]])>0) ++y;
            component.push_back(static_cast<int>(y));
            int twice_z=2*(e.start[2]-half)+(e.axis==2);
            if (3*std::abs(twice_z)<=r) ++m;
            for (size_t j=0;j<i;++j) {
                int d=e.distance(red[shared[j]]);
                pairs[bin[d]]+=2;
                if (component[i]==component[j]) within[bin[d]]+=2;
                if (d==0) ++adjacent;
            }
        }
        if (x-adjacent!=y) throw std::logic_error("shared edges violate the simple-path order");
        runs+=y; run_square+=y*y; multiple_runs+=(y>=2);
        middle+=m; middle_square+=m*m; middle_hit+=(m>0);
    }
};

Counts cross(const Trace& first,const Trace& second,const std::vector<int>& bin,bool same) {
    int n=2*first.half+1;
    std::unordered_map<int,std::vector<int>> blue;
    for (size_t j=0;j<second.blue.size();++j) for (int key : second.blue[j]) {
        if (same) key=Bond(key,n).rotated_key(n);
        blue[key].push_back(static_cast<int>(j));
    }
    Counts total(bin.back()+1);
    std::vector<std::vector<int>> matched(second.blue.size());
    for (size_t i=0;i<first.red.size();++i) {
        std::vector<Bond> red;
        for (int key : first.red[i]) {
            int k=static_cast<int>(red.size());
            red.emplace_back(key,n);
            auto it=blue.find(key);
            if (it!=blue.end()) for (int j : it->second) matched[j].push_back(k);
        }
        for (size_t j=0;j<matched.size();++j) {
            total.add(matched[j],red,bin,first.r,first.half,i==j && first.seed==second.seed);
            matched[j].clear();
        }
    }
    Count extra=0;
    for (Count b : total.pairs) extra+=b;
    if (total.sum+extra!=total.square) throw std::logic_error("missing common bridge pair");
    return total;
}

int main(int argc,char** argv) {
    if (argc!=3 && argc!=4) {
        std::cerr<<"usage: common_bridge_distance red_trace blue_trace [record_limit]\n";
        return 2;
    }
    int cap=argc==4 ? std::stoi(argv[3]) : std::numeric_limits<int>::max();
    if (cap<1) return 2;
    auto a=read_trace(argv[1],cap), b=read_trace(argv[2],cap);
    if (a.r!=b.r || a.half!=b.half || a.beta!=b.beta || a.lag!=b.lag)
        throw std::runtime_error("source geometries differ");
    std::vector<int> bin(2*a.half+1);
    for (size_t i=1;i<bin.size();++i) bin[i]=1+bin[i/2];
    std::cout<<std::setprecision(12)<<"R half beta lag red_seed blue_seed nr nb same sum square hit runs run_square "
             <<"multiple_runs middle middle_square middle_hit diagonal_sum diagonal_hit";
    for (int t=0;t<=2*a.half;t=t ? 2*t : 1) std::cout<<" pairs_"<<t<<" within_"<<t;
    std::cout<<'\n';
    for (bool same : {false,true}) {
        auto s=cross(a,b,bin,same);
        std::cout<<a.r<<' '<<a.half<<' '<<a.beta<<' '<<a.lag<<' '<<a.seed<<' '<<b.seed<<' '
                 <<a.red.size()<<' '<<b.blue.size()<<' '<<same<<' '<<s.sum<<' '<<s.square<<' '<<s.hit<<' '
                 <<s.runs<<' '<<s.run_square<<' '<<s.multiple_runs<<' '<<s.middle<<' '<<s.middle_square<<' '
                 <<s.middle_hit<<' '<<s.diagonal_sum<<' '<<s.diagonal_hit;
        for (size_t i=0;i<s.pairs.size();++i) std::cout<<' '<<s.pairs[i]<<' '<<s.within[i];
        std::cout<<'\n';
    }
}
