// Measure the true source-current gap and its completion in the same physical two-current support.
#include "current_contact.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"
#include <string>

struct PlaneGap {
    int closest,middle_closest,shifts,hit=0,middle_hit=0;
    std::int64_t mass=0,square=0,middle_mass=0,middle_square=0;
};
PlaneGap plane_gap(const Lattice& g,const Contacts& sites,int r,int common) {
    int side=r/8,span=2*side+1;
    PlaneGap result{2*g.half+1,2*g.half+1,span*span};
    std::vector<int> counts(span*span),middle(span*span);
    std::vector<std::vector<Point>> blue(g.n);
    for (int v : sites.blue_sites) {
        Point b=g.point[v];
        blue[b.z+g.half].push_back(b);
    }
    for (int v : sites.red_sites) {
        Point a=g.point[v];
        bool in_middle=6*std::abs(a.z)<=r;
        for (Point b : blue[a.z+g.half]) {
            int dx=a.x-b.x,dy=a.y-b.y,dist=std::max(std::abs(dx),std::abs(dy));
            result.closest=std::min(result.closest,dist);
            if (in_middle) result.middle_closest=std::min(result.middle_closest,dist);
            if (dist>side) continue;
            int i=(dx+side)*span+dy+side;
            ++counts[i]; middle[i]+=in_middle;
        }
    }
    if (counts[side*span+side]!=common) throw std::logic_error("zero shift lost an actual common vertex");
    for (int i=0;i<result.shifts;++i) {
        std::int64_t x=counts[i],m=middle[i];
        result.hit+=(x>0); result.middle_hit+=(m>0);
        result.mass+=x; result.square+=x*x;
        result.middle_mass+=m; result.middle_square+=m*m;
    }
    return result;
}

class GapQuery {
    const Lattice& g;
    RNG rng;
    double even_open;
    std::vector<unsigned char> label,edge_state;
    std::vector<int> queue;

    bool open(const Current& red,const Current& blue,int e) {
        if (!edge_state[e]) edge_state[e]=(red.odd[e] || blue.odd[e] || rng.unit()<even_open) ? 2 : 1;
        return edge_state[e]==2;
    }
    bool connected(const Current& red,const Current& blue,const std::vector<int>& roots) {
        queue=roots;
        for (int v : queue) label[v]|=32;
        for (size_t i=0;i<queue.size();++i) {
            int v=queue[i];
            for (int e : g.adj[v]) if (e>=0) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if ((label[u]&32) || !open(red,blue,e)) continue;
                if (label[u]&2) return true;
                label[u]|=32; queue.push_back(u);
            }
        }
        return false;
    }
    int depth(Point p) const {return g.half-std::max({std::abs(p.x),std::abs(p.y),std::abs(p.z)});}
    double attachment(int bonds) const {
        if (!bonds) return 0;
        return -std::expm1(bonds*std::log1p(-even_open));
    }
    struct Boundary {int components; bool forced; double completion,even_only;};
    Boundary boundary(const Current& red,const Current& blue,const std::vector<int>& roots,int direct) {
        int components=0;
        bool certain=false;
        double miss=1-attachment(direct),miss_even=miss;
        for (int root : roots) {
            if (label[root]&16) continue;
            std::array<int,2> bonds{},forced{};
            queue={root}; label[root]|=16;
            for (size_t i=0;i<queue.size();++i) {
                int v=queue[i];
                for (int e : g.adj[v]) if (e>=0) {
                    int u=g.edge[e].a^g.edge[e].b^v;
                    if (label[u]&3) {
                        int side=(label[u]&2) ? 1 : 0;
                        ++bonds[side];
                        if (red.odd[e] || blue.odd[e]) forced[side]=1;
                    } else if (!(label[u]&16) && open(red,blue,e)) {
                        label[u]|=16; queue.push_back(u);
                    }
                }
            }
            if (!bonds[1]) continue;
            ++components;
            certain|=forced[0] && forced[1];
            double a=attachment(bonds[0]),b=attachment(bonds[1]);
            miss_even*=1-a*b;
            miss*=1-(forced[0] ? 1 : a)*(forced[1] ? 1 : b);
        }
        return {components,certain,1-miss,1-miss_even};
    }

public:
    struct Reading {int distance,interior,direct,exterior,physical,components; double completion,even_only;};
    GapQuery(const Lattice& grid,double t,std::uint64_t seed):g(grid),rng(seed),even_open(t*t),
        label(g.point.size()),edge_state(g.edge.size()) {}
    Reading measure(const Current& red,const Current& blue,const Contacts& sites,int common) {
        if (common) return {0,0,0,-1,1,0,1.,1.};
        std::fill(label.begin(),label.end(),0);
        std::fill(edge_state.begin(),edge_state.end(),0);
        for (int v : sites.red_sites) label[v]=1;
        for (int v : sites.blue_sites) label[v]=2;
        std::vector<int> roots;
        int direct=0;
        for (int v : sites.red_sites) for (int e : g.adj[v]) if (e>=0) {
            int u=g.edge[e].a^g.edge[e].b^v;
            if (label[u]&2) ++direct;
            else if (!(label[u]&(1|4))) {label[u]|=4; roots.push_back(u);}
        }
        int missing=6*g.half+1,dist=missing,interior=missing;
        std::vector<int> sorted=sites.blue_sites;
        std::sort(sorted.begin(),sorted.end(),[&](int i,int j){return g.point[i].x<g.point[j].x;});
        for (int v : sites.red_sites) {
            Point a=g.point[v];
            // The best interior pair is also an upper bound for the unconstrained minimum.
            auto it=std::lower_bound(sorted.begin(),sorted.end(),a.x-interior,
                                     [&](int u,int xmin){return g.point[u].x<xmin;});
            for (;it!=sorted.end();++it) {
                Point b=g.point[*it];
                if (b.x>a.x+interior) break;
                int gap=std::abs(a.x-b.x)+std::abs(a.y-b.y)+std::abs(a.z-b.z);
                dist=std::min(dist,gap);
                if (gap<=std::max(depth(a),depth(b))) interior=std::min(interior,gap);
            }
            if (interior==1) break;
        }
        if ((dist==1)!=(direct>0)) throw std::logic_error("inconsistent native gap");
        auto borders=boundary(red,blue,roots,direct);
        int exterior=direct ? -1 : int(borders.components>0);
        int physical=int(connected(red,blue,sites.red_sites));
        if (exterior==0 && physical) throw std::logic_error("source current bypassed its exterior boundaries");
        if (borders.even_only>borders.completion+1e-12 || (borders.forced && !physical))
            throw std::logic_error("inconsistent boundary completion");
        return {dist,interior==missing ? -1 : interior,direct,exterior,physical,borders.components,
                borders.completion,borders.even_only};
    }
};

int main(int argc,char** argv) {
    bool plane=argc>1 && std::string(argv[argc-1])=="plane";
    int positional=argc-int(plane);
    if (positional!=7 && positional!=8) {
        std::cerr<<"usage: native_gap R half beta burn samples seed [lag] [plane]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int lag=positional==8 ? std::stoi(argv[7]) : r;
    double beta=std::stod(argv[3]);
    std::uint64_t seed=std::stoull(argv[6]);
    if (r<4 || h<1 || h>70 || !(beta>0) || !std::isfinite(beta) || burn<0 || samples<1 || lag<1 || lag>2*h)
        return 2;
    Lattice g(h,0,0);
    int lower=-lag/2,upper=lower+lag;
    auto a=time_disk_pair(g,r,-1,lower,1),b=time_disk_pair(g,r,1,upper,1);
    auto c=time_disk_pair(g,r,-1,lower,-1),d=time_disk_pair(g,r,1,upper,-1);
    RNG seeds(seed);
    MagneticChain red(g,beta,seeds.rng(),a,b,1,true),blue(g,beta,seeds.rng(),c,d,1,true);
    GapQuery gap(g,std::tanh(beta),seeds.rng());
    Contacts sites(g);
    for (int i=0;i<burn;++i) {red.sweep(); blue.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta lag seed sample native_sites";
    if (plane) std::cout<<" planar middle_planar shifts hit middle_hit mass square middle_mass middle_square\n";
    else std::cout<<" distance interior direct exterior physical components completion even_only\n";
    for (int i=0;i<samples;++i) {
        for (int step=0;step<4;++step) {red.sweep(); blue.sweep();}
        const auto& one=red.cross_record();
        const auto& two=blue.cross_record();
        int common=sites.native_count(one,two,true);
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<lag<<' '<<seed<<' '<<i<<' '<<common<<' ';
        if (plane) {
            auto v=plane_gap(g,sites,r,common);
            std::cout<<v.closest<<' '<<v.middle_closest<<' '<<v.shifts<<' '<<v.hit<<' '<<v.middle_hit
                     <<' '<<v.mass<<' '<<v.square<<' '<<v.middle_mass<<' '<<v.middle_square<<'\n';
        } else {
            auto v=gap.measure(one,two,sites,common);
            std::cout<<v.distance<<' '<<v.interior<<' '<<v.direct<<' '<<v.exterior<<' '<<v.physical
                     <<' '<<v.components<<' '<<v.completion<<' '<<v.even_only<<'\n';
        }
    }
}
