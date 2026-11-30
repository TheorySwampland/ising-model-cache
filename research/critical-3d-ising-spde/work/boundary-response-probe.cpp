// Free half-box Swendsen-Wang simulation. See output/boundary-response-probe.md.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using U64=std::uint64_t;
constexpr double beta=0.221654626;
constexpr U64 base_seed=0x9c32684a57b1de03ULL;

struct Random {
    U64 state;
    U64 next() {
        U64 x=(state+=0x9e3779b97f4a7c15ULL);
        x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
        x=(x^(x>>27))*0x94d049bb133111ebULL;
        return x^(x>>31);
    }
};

double bump(double x) {
    return std::abs(x)<1 ? std::exp(1-1/(1-x*x)) : 0;
}
int orbit(int y,int z) {
    int p=std::max(std::abs(y),std::abs(z)), q=std::min(std::abs(y),std::abs(z));
    return p*(p+1)/2+q;
}
int multiplicity(int p,int q) {return p==0 ? 1 : ((p==q || q==0) ? 4 : 8);}

struct Geometry {
    const int half,side,sites,orbits;
    std::vector<std::pair<int,int>> edges;
    std::vector<int> wall;
    Geometry(int h):half(h),side(2*h+1),sites(h*side*side),orbits((h+1)*(h+2)/2) {
        for(int d=1;d<=h;++d) for(int y=-h;y<=h;++y) for(int z=-h;z<=h;++z) {
            int v=vertex(d,y,z);
            if(z>-h) edges.emplace_back(v-1,v);
            if(y>-h) edges.emplace_back(v-side,v);
            if(d>1) edges.emplace_back(v-side*side,v);
            if(d==1) wall.push_back(orbit(y,z));
        }
    }
    int vertex(int d,int y,int z) const {return ((d-1)*side+y+half)*side+z+half;}
};

struct Probe {
    int radius;
    std::vector<std::pair<int,double>> marks;
    Probe(const Geometry& g,int r):radius(r) {
        for(int d=1;d<=g.half;++d) for(int y=-g.half;y<=g.half;++y)
            for(int z=-g.half;z<=g.half;++z) {
                double w=bump((8.*d/r-5)/3)*bump(8.*y/(5*r))*bump(8.*z/(5*r));
                if(w>0) marks.emplace_back(g.vertex(d,y,z),w);
            }
    }
};

class Chain {
    const Geometry& g;
    Random rng;
    const U64 bond_cut;
    std::vector<int> parent,roots;
    std::vector<unsigned char> spins,colors;
    std::vector<double> masses;
    int root(int i) {
        while(parent[i]>=0) {
            int p=parent[i];
            if(parent[p]>=0) parent[i]=parent[p];
            i=p;
        }
        return i;
    }
public:
    Chain(const Geometry& graph,int replica):g(graph),
        rng{base_seed^(0x5537864ca3f86187ULL*(1+graph.half))^
             (0x91e10da5c79e7b1dULL*(1+replica))},
        bond_cut(static_cast<U64>(std::ldexp(-std::expm1(-2*beta),64))),
        parent(g.sites),roots(g.sites),spins(g.sites),colors(g.sites),masses(g.sites) {
        for(auto& s:spins) s=(replica%2 ? (rng.next()>>63) : 1);
    }
    int sweep() {
        std::fill(parent.begin(),parent.end(),-1);
        int count=0;
        for(auto [i,j]:g.edges) if(spins[i]==spins[j] && rng.next()<bond_cut) {
            ++count;
            i=root(i); j=root(j);
            if(i!=j) {
                if(parent[i]>parent[j]) std::swap(i,j);
                parent[i]+=parent[j]; parent[j]=i;
            }
        }
        for(int i=0;i<g.sites;++i) if(parent[i]<0) colors[i]=rng.next()>>63;
        for(int i=0;i<g.sites;++i) {roots[i]=root(i); spins[i]=colors[roots[i]];}
        return count;
    }
    void measure(const Probe& p,std::vector<double>& sums) {
        for(auto [v,w]:p.marks) masses[roots[v]]+=w;
        for(int j=0;j<static_cast<int>(g.wall.size());++j) sums[g.wall[j]]+=masses[roots[j]];
        for(auto [v,w]:p.marks) masses[roots[v]]=0;
    }
};

int main(int argc,char** argv) {
    try {
        if(argc!=6 && argc!=7) throw std::invalid_argument("H radii_csv burn blocks sweeps_per_block [cpu_seconds]");
        const int h=std::stoi(argv[1]), burn=std::stoi(argv[3]);
        const int blocks=std::stoi(argv[4]), sweeps=std::stoi(argv[5]);
        const double budget=argc==7 ? std::stod(argv[6]) : 0;
        const std::clock_t start=std::clock();
        if(h<1 || burn<0 || blocks<1 || sweeps<1) throw std::invalid_argument("invalid schedule");
        Geometry g(h);
        std::vector<Probe> probes;
        std::istringstream input(argv[2]); std::string token;
        while(std::getline(input,token,',')) {
            int r=std::stoi(token);
            const bool exact_test=(h==1 && r==2);
            if(!exact_test && (r<3 || r>h)) throw std::invalid_argument("incomplete source support");
            probes.emplace_back(g,r);
        }
        if(probes.empty()) throw std::invalid_argument("missing probe");
        std::vector<Chain> chains;
        for(int c=0;c<4;++c) chains.emplace_back(g,c);
        for(auto& chain:chains) for(int i=0;i<burn;++i) chain.sweep();
        std::cout<<std::setprecision(10);
        for(int b=0;b<blocks;++b) {
            for(int c=0;c<4;++c) {
                std::vector<std::vector<double>> sums(probes.size(),std::vector<double>(g.orbits));
                double opened=0;
                for(int i=0;i<sweeps;++i) {
                    opened+=chains[c].sweep();
                    for(std::size_t j=0;j<probes.size();++j) chains[c].measure(probes[j],sums[j]);
                }
                for(std::size_t j=0;j<probes.size();++j) {
                    std::cout<<h<<','<<probes[j].radius<<','<<c<<','<<b<<','<<sweeps<<','
                             <<opened/(sweeps*double(g.edges.size()))<<',';
                    for(int a=0;a<=h;++a) for(int k=0;k<=a;++k) {
                        if(a) std::cout<<' ';
                        std::cout<<sums[j][orbit(a,k)]/(multiplicity(a,k)*sweeps);
                    }
                    std::cout<<'\n';
                }
            }
            std::cout.flush();
            const double elapsed=double(std::clock()-start)/CLOCKS_PER_SEC;
            if(b+1==blocks || (budget>0 && elapsed>=budget)) {
                std::cerr<<"H="<<h<<" burn="<<burn<<" blocks="<<(b+1)<<" sweeps="<<sweeps
                         <<" cpu_s="<<elapsed<<'\n';
                break;
            }
        }
    } catch(const std::exception& e) {std::cerr<<e.what()<<'\n';return 1;}
}
