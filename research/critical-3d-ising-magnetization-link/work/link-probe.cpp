#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

using Point = std::array<int, 3>;
using Rng = std::mt19937_64;
using Field = std::vector<double>;

int wrap(int x, int n) { return (x % n + n) % n; }
int index(Point p, int n) {
    return wrap(p[0], n) + n * (wrap(p[1], n) + n * wrap(p[2], n));
}

struct Tube {
    std::vector<Point> nodes;
    struct Edge { int end, crosses; };
    std::vector<std::vector<Edge>> edges;

    Tube() {
        std::map<Point,int> labels;
        for (int z = -1; z <= 1; ++z)
            for (int y = -4; y <= 4; ++y)
                for (int x = -4; x <= 4; ++x) {
                    if (std::max(std::abs(x), std::abs(y)) < 2) continue;
                    labels[{x,y,z}] = int(nodes.size());
                    nodes.push_back({x,y,z});
                }
        edges.resize(nodes.size());
        for (size_t k = 0; k < nodes.size(); ++k) {
            const auto p = nodes[k];
            for (int axis = 0; axis < 3; ++axis) for (int sign : {-1,1}) {
                Point q = p;
                q[axis] += sign;
                auto dest = labels.find(q);
                if (dest == labels.end()) continue;
                const bool crosses = axis == 1 && p[0] > 0 && std::min(p[1],q[1]) == -1;
                edges[k].push_back({dest->second,crosses});
            }
        }
    }

    // In a monochromatic component, an inconsistent parity labels an odd cycle.
    int winding(const std::vector<int>& signs) const {
        std::array<int,216> parity, queue;
        parity.fill(-1);
        int mask = 0;
        for (int i = 0; i < int(nodes.size()) && mask != 3; ++i) {
            int sign = signs[i];
            if (!sign || parity[i] != -1 || (mask & sign)) continue;
            int tail = 1;
            queue[0] = i;
            parity[i] = 0;
            for (int j = 0; j < tail && !(mask & sign); ++j) {
                int v = queue[j];
                for (const auto& e : edges[v]) {
                    if (signs[e.end] != sign) continue;
                    int bit = parity[v] ^ e.crosses;
                    if (parity[e.end] == -1) {
                        parity[e.end] = bit;
                        queue[tail++] = e.end;
                    } else if (parity[e.end] != bit) {
                        mask |= sign;
                        break;
                    }
                }
            }
        }
        return mask;
    }
};

Point tubePoint(Point p, int which) {
    if (which == 1) return {p[2], p[0]+3, p[1]};
    if (which == 2) return {p[0], p[1], p[2]+3};
    return p;
}
bool opposite(int a, int b) { return ((a&1) && (b&2)) || ((a&2) && (b&1)); }

struct Lattice {
    int side, coarse, spacing;
    std::vector<std::array<int,6>> neighbors;
    std::array<std::vector<int>,3> weights;
    double weightSum = 1;

    Lattice(int m, int s) : side(m*s), coarse(m), spacing(s), neighbors(side*side*side) {
        for (int z=0; z<side; ++z) for (int y=0; y<side; ++y) for (int x=0; x<side; ++x) {
            Point p{x,y,z}; auto& row = neighbors[index(p,side)];
            for (int axis=0; axis<3; ++axis) for (int sign : {-1,1}) {
                Point q=p; q[axis]+=sign;
                row[2*axis+(sign==1)] = index(q,side);
            }
        }
        const double skew[3]={0.17,0.31,-0.43};
        for (int a=0; a<3; ++a) {
            int sum=0;
            for (int k=-s; k<s; ++k) {
                double u=(k+0.5)/s;
                int w=int(std::lround(1000*s*std::exp(1-1/(1-u*u))*(1+skew[a]*u)));
                weights[a].push_back(w); sum+=w;
            }
            weightSum*=sum;
        }
    }

    Field smooth(const Field& raw) const {
        // Separately convolve and decimate each coordinate of the periodic field.
        Field src=raw;
        Point shape{side,side,side};
        for (int a=0; a<3; ++a) {
            Point next=shape; next[a]=coarse;
            Field dst(next[0]*next[1]*next[2]);
            for (int z=0; z<next[2]; ++z) for (int y=0; y<next[1]; ++y) for (int x=0; x<next[0]; ++x) {
                Point q{x,y,z};
                int base=q[a]*spacing; double value=0;
                for (int k=-spacing; k<spacing; ++k) {
                    q[a]=wrap(base+k,side);
                    value+=weights[a][k+spacing]*src[q[0]+shape[0]*(q[1]+shape[1]*q[2])];
                }
                dst[x+next[0]*(y+next[1]*z)]=value;
            }
            src=std::move(dst);
            shape=next;
        }
        for (auto& value:src) value/=weightSum;
        return src;
    }
};

struct Chain {
    const Lattice& grid;
    Rng rng;
    Field spins;
    std::vector<int> queue;
    double open;
    Chain(const Lattice& g, uint64_t seed, bool cold, double beta)
        : grid(g),rng(seed),spins(g.neighbors.size(),1),queue(spins.size()),open(-std::expm1(-2*beta)) {
        if(!cold) for(auto& v:spins) v=(rng()&1)?1:-1;
    }
    void update(int count) {
        std::uniform_int_distribution<int> point(0,int(spins.size())-1);
        std::uniform_real_distribution<double> coin;
        for (int step=0; step<count; ++step) {
            int start=point(rng),sign=int(spins[start]),tail=1;
            queue[0]=start; spins[start]=-sign;
            for(int i=0;i<tail;++i) for(int v:grid.neighbors[queue[i]]) {
                if(spins[v]==sign && coin(rng)<open) {
                    spins[v]=-sign; queue[tail++]=v;
                }
            }
        }
    }
    Field read(const std::string& model,int skips) {
        if(model=="ising") { update(skips); return grid.smooth(spins); }
        if(model=="iid") {
            for(auto& x:spins)x=(rng()&1)?1:-1;
        } else {
            // A correlated Gaussian geometry control. The common mode is centered.
            std::normal_distribution<double> normal;
            const double bulk=normal(rng);
            double norm=1;
            for(const auto& weights:grid.weights){
                double sum=0,ss=0;
                for(int w:weights){sum+=w;ss+=double(w)*w;}
                norm*=std::sqrt(ss)/sum;
            }
            for(auto& x:spins)x=normal(rng)+0.6*norm*bulk;
        }
        return grid.smooth(spins);
    }
};

struct Readout {
    std::array<double,4> links{},parallel{},marginal{},ties{};
    double moments[4]{};  // E[X²], E[X⁴], E[Z²], E[Z⁴] for the local block magnetization.
    void record(const Tube& tube,const Field& a,const Field& b,int m,int placements,Rng& rng){
        const double invRoot2=1/std::sqrt(2.0);
        for(size_t k=0;k<a.size();++k){
            const double values[]={a[k],b[k],(a[k]+b[k])*invRoot2,(a[k]-b[k])*invRoot2};
            for(int j=0;j<4;++j){
                double sq=values[j]*values[j];
                int offset=j<2?0:2;
                moments[offset]+=sq/(2*a.size());
                moments[offset+1]+=sq*sq/(2*a.size());
                if(values[j]==0)ties[j]+=1.0/a.size();
            }
        }
        std::uniform_int_distribution<int> shift(0,m-1), rotate(0,2);
        std::array<std::vector<int>,4> signs;
        for(auto& s:signs)s.resize(tube.nodes.size());
        for(int rep=0;rep<placements;++rep){
            Point origin{shift(rng),shift(rng),shift(rng)};const int rot=rotate(rng);
            int mask[3][4]{};
            for(int t=0;t<3;++t){
                for(size_t j=0;j<tube.nodes.size();++j){
                    Point q=tubePoint(tube.nodes[j],t),p=origin;
                    for(int i=0;i<3;++i)p[(i+rot)%3]+=q[i];
                    int k=index(p,m);
                    const double x[]={a[k],b[k],a[k]+b[k],a[k]-b[k]};
                    for(int h=0;h<4;++h)signs[h][j]=x[h]>0?1:(x[h]<0?2:0);
                }
                for(int h=0;h<4;++h)mask[t][h]=tube.winding(signs[h]);
            }
            for(int h=0;h<4;++h){
                links[h]+=opposite(mask[0][h],mask[1][h])/double(placements);
                parallel[h]+=opposite(mask[0][h],mask[2][h])/double(placements);
                marginal[h]+=bool(mask[0][h]&1)/double(placements);
            }
        }
    }
};

void checkGeometry(const Tube& tube){
    if(tube.nodes.size()!=216)throw std::runtime_error("tube size");
    std::vector<int> s(216,1);
    if(tube.winding(s)!=1)throw std::runtime_error("solid tube winding");
    for(size_t k=0;k<s.size();++k){
        auto p=tube.nodes[k];
        if(p[1]==0 && p[0]>0)s[k]=0;
    }
    if(tube.winding(s)!=0)throw std::runtime_error("cut tube");
    for(size_t k=0;k<s.size();++k){
        const auto p=tube.nodes[k];
        s[k]=(p[2]==0 && p[0]>=2 && p[0]<=3 && p[1]>=-1 && p[1]<=0)?2:0;
    }
    if(tube.winding(s)!=0)throw std::runtime_error("contractible square across the cut");
    for(size_t k=0;k<s.size();++k){
        const auto p=tube.nodes[k];
        s[k]=(p[2]==0 && std::max(std::abs(p[0]),std::abs(p[1]))==3)?1:0;
    }
    if(tube.winding(s)!=1)throw std::runtime_error("center cycle");
    for(size_t k=0;k<s.size();++k)s[k]=tube.nodes[k][2]==0?1:2;
    if(tube.winding(s)!=3)throw std::runtime_error("two signs can wind");
    std::map<int,int> visited;
    for(const auto& p:tube.nodes)visited[index(tubePoint(p,0),14)]=1;
    for(int t : {1,2})for(const auto& p:tube.nodes)
        if(visited.count(index(tubePoint(p,t),14)))throw std::runtime_error("overlapping tubes");
}

int main(int argc,char** argv){
    const Tube tube;
    checkGeometry(tube);
    bool projection=argc==11 && std::string(argv[10])=="center";
    if(argc!=10 && !projection){std::cerr<<"usage: link-probe MODEL M S SEED COLD WARMUP RECORDS SKIP PLACEMENTS [center]\n";return 2;}
    const std::string model=argv[1];
    const int m=std::stoi(argv[2]),s=std::stoi(argv[3]),cold=std::stoi(argv[5]),warm=std::stoi(argv[6]);
    const int records=std::stoi(argv[7]),skip=std::stoi(argv[8]),placements=std::stoi(argv[9]);
    if((model!="ising"&&model!="gaussian"&&model!="iid") || m<14 || s<1 || s>8 || records<1 || placements<1 || skip<1 || warm<0)
        throw std::invalid_argument("invalid simulation parameter");
    Rng seeds(std::stoull(argv[4]));Lattice grid(m,s);Chain a(grid,seeds(),cold,0.221654626),b(grid,seeds(),cold,0.221654626);
    Rng shifts(seeds());if(model=="ising"){a.update(warm);b.update(warm);}
    std::cout<<"record,raw_link,mix_link,raw_parallel,mix_parallel,raw_marginal,mix_marginal,raw_tie,mix_tie,raw_m2,raw_m4,mix_m2,mix_m4";
    if(projection) std::cout<<",center_raw_link,center_mix_link,center_raw_parallel,center_mix_parallel";
    std::cout<<'\n'<<std::setprecision(14);
    for(int k=0;k<records;++k){
        auto first=a.read(model,skip),second=b.read(model,skip);Readout result;
        Rng samePlacements=shifts;
        result.record(tube,first,second,m,placements,shifts);
        std::cout<<k;
        for(const auto& f:{result.links,result.parallel,result.marginal,result.ties})
            std::cout<<','<<(f[0]+f[1])/2<<','<<(f[2]+f[3])/2;
        for(double f:result.moments)std::cout<<','<<f;
        if(projection){
            for(Field* field:{&first,&second}){
                double mean=std::accumulate(field->begin(),field->end(),0.0)/field->size();
                for(double& v:*field)v-=mean;
            }
            Readout centered;
            centered.record(tube,first,second,m,placements,samePlacements);
            for(const auto& f:{centered.links,centered.parallel})
                std::cout<<','<<(f[0]+f[1])/2<<','<<(f[2]+f[3])/2;
        }
        std::cout<<'\n';
    }
    return 0;
}
