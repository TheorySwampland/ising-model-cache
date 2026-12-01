// Integer disagreement-count coefficients for a free Ising cube, conditional on its boundary source spins.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using Count=std::uint64_t;

int main(int argc,char**argv){
    try{
        if(argc!=3)throw std::invalid_argument("side output.csv");int L=std::stoi(argv[1]);
        if(L!=3&&L!=4)throw std::invalid_argument("complete layer transfer is for side three or four");
        std::ofstream out(argv[2]);out<<"L,source_mask,disagreements,count\n";
        const int bits=L*L,states=1<<bits,plane=2*L*(L-1),edges=3*L*L*(L-1),width=edges+1;
        std::vector<int> layer(states),source;
        for(int z=0;z<L;++z)for(int y=0;y<L;++y){
            // Strict rational-grid support. All supported x lie in x=0 for these boxes.
            if(std::abs(5*(2*z+1-L))<2*L&&std::abs(5*(2*y+1-L))<2*L)source.push_back(z*L+y);
        }
        std::vector<Count> p(std::size_t(states)*width);
        for(int state=0;state<states;++state){
            int broken=0;
            for(int j=0;j<bits;++j){
                if(j%L)broken+=(state>>j^state>>(j-1))&1;
                if(j>=L)broken+=(state>>j^state>>(j-L))&1;
            }
            layer[state]=broken;p[std::size_t(state)*width+broken]=1;
        }
        int maxdeg=plane;
        for(int t=1;t<L;++t){
            for(int bit=0;bit<bits;++bit){
                int half=1<<bit;
                for(int block=0;block<states;block+=2*half)for(int off=0;off<half;++off){
                    auto a=p.data()+std::size_t(block+off)*width,b=a+std::size_t(half)*width;
                    // In descending degree f,g -> f+qg,g+qf. q weights one interplane disagreement.
                    for(int j=maxdeg+1;j>0;--j){a[j]+=b[j-1];b[j]+=a[j-1];}
                }
                ++maxdeg;
            }
            for(int state=0;state<states;++state){
                int shift=layer[state];if(!shift)continue;auto a=p.data()+std::size_t(state)*width;
                std::move_backward(a,a+maxdeg+1,a+maxdeg+1+shift);std::fill_n(a,shift,0);
            }
            maxdeg+=plane;
        }
        if(maxdeg!=edges)throw std::runtime_error("unaccounted bond");
        const int classes=1<<source.size();std::vector<std::vector<Count>> result(classes,std::vector<Count>(width));
        for(int state=0;state<states;++state){
            int mask=0;for(unsigned i=0;i<source.size();++i)mask|=((state>>source[i])&1)<<i;
            for(int j=0;j<=edges;++j)result[mask][j]+=p[std::size_t(state)*width+j];
        }
        for(int m=0;m<classes;++m){
            // With the source spins fixed there are exactly 2^(L^3-|support|) configurations.
            if(std::accumulate(result[m].begin(),result[m].end(),Count(0))!=(Count(1)<<(L*L*L-source.size())))throw std::runtime_error("integer normalization");
            for(int j=0;j<=edges;++j){
                if(result[m][j]!=result[classes-1-m][j])throw std::runtime_error("global spin flip");
                if(result[m][j])out<<L<<','<<m<<','<<j<<','<<result[m][j]<<'\n';
            }
        }
        if(!out)throw std::runtime_error("writing integer coefficients");
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
