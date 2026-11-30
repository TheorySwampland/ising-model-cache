// Compare the direct first hit with its four-arm expansion under current switching.
#include "current_contact.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_chain.hpp"

class Component {
    const Lattice& g;
public:
    std::vector<unsigned char> open;
    std::vector<int> parent,sites;
    explicit Component(const Lattice& grid):g(grid),open(g.edge.size()),parent(g.point.size(),-2) {}
    void sample(const Current& first,const Current& second,int root,double theta,RNG& rng) {
        for (size_t e=0;e<g.edge.size();++e) open[e]=first.odd[e] || second.odd[e] || rng.unit()<theta;
        for (int v:sites) parent[v]=-2;
        sites={root}; parent[root]=-1;
        for (size_t j=0;j<sites.size();++j) {
            int v=sites[j];
            for (int e:g.adj[v]) if (e>=0 && open[e]) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (parent[u]!=-2) continue;
                parent[u]=e; sites.push_back(u);
            }
        }
    }
    bool contains(int v) const {return parent[v]!=-2;}
};

class FirstHit {
    const Lattice& g;
    std::vector<int> inspected,flipped,seen,queue,trail;
    int scan=0,switch_id=0,walk=0;
public:
    explicit FirstHit(const Lattice& grid):g(grid),inspected(g.edge.size()),flipped(g.edge.size()),
        seen(g.point.size()) {}
    void switch_to(int z,const Component& red) {
        ++switch_id;
        for (int e=red.parent[z];e>=0;e=red.parent[z]) {
            flipped[e]=switch_id;
            z=g.edge[e].a^g.edge[e].b^z;
        }
    }
    int backbone(const Current& red,int finish,const Component& blue,bool switched) {
        ++scan; trail={red.a};
        int first=-1;
        while (true) {
            int v=trail.back();
            if (first<0 && blue.contains(v)) first=v;
            if (v==finish) return first;
            int chosen=-1;
            for (int e:g.adj[v]) if (e>=0 && inspected[e]!=scan) {
                inspected[e]=scan;
                if (bool(red.odd[e])!=(switched && flipped[e]==switch_id)) {chosen=e; break;}
            }
            if (chosen<0) throw std::logic_error("odd backbone stopped before its second source");
            trail.push_back(g.edge[chosen].a^g.edge[chosen].b^v);
        }
    }
    bool avoids(int z,int b,const Component& blue) const {
        if (trail.back()!=z) throw std::logic_error("incorrectly stopped split backbone");
        return std::none_of(trail.begin(),trail.end()-1,[&](int v){return v==b || blue.contains(v);});
    }
    template<class Open>
    bool continuation(int z,int b,Open open) {
        ++walk; queue={z}; seen[z]=walk;
        for (size_t j=0;j<queue.size();++j) {
            int v=queue[j]; if (v==b) return true;
            for (int e:g.adj[v]) if (e>=0 && inspected[e]!=scan && open(e)) {
                int u=g.edge[e].a^g.edge[e].b^v;
                if (seen[u]!=walk) {seen[u]=walk; queue.push_back(u);}
            }
        }
        return false;
    }
    bool suffix_odd(const Current& vacuum,int e) const {
        return bool(vacuum.odd[e])!=(flipped[e]==switch_id);
    }
};

int main(int argc,char** argv) {
    if (argc!=7 && argc!=8) {
        std::cerr<<"usage: first_backbone R half beta burn samples seed [roots_per_region]\n";
        return 2;
    }
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    int draws=argc==8 ? std::stoi(argv[7]) : 6;
    double beta=std::stod(argv[3]),theta=std::pow(std::tanh(beta),2);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1 || draws<1)
        return 2;
    auto seed=std::stoull(argv[6]);
    RNG seeds(seed); Lattice g(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(g,r,-1,lo,1),b=time_disk_pair(g,r,1,hi,1);
    auto c=time_disk_pair(g,r,-1,lo,-1),d=time_disk_pair(g,r,1,hi,-1);
    MagneticChain one(g,beta,seeds.rng(),a,b,1,true),two(g,beta,seeds.rng(),c,d,1,true);
    FKSampler vac1(g,beta,seeds.rng()),vac2(g,beta,seeds.rng());
    RNG even1(seeds.rng()),even2(seeds.rng()),fill(seeds.rng()),root_draw(seeds.rng());
    Component red(g),blue(g); Contacts original(g); FirstHit query(g);
    auto sweep=[&](bool keep) {one.sweep(); two.sweep(); vac1.sweep(keep); vac2.sweep(keep);};
    auto inner=[&](int v) {
        auto s=g.point[v];
        return 4*std::abs(s.z)<=r && 2*std::max(std::abs(s.x),std::abs(s.y))<=r;
    };
    for (int j=0;j<burn;++j) sweep(false);
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample inner physical backbone native "
             <<"first common draws avoids resumes joint odd_joint\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) sweep(j==3);
        const auto& x=one.cross_record(); const auto& y=two.cross_record();
        auto neutral=vac1.parity(0,0),other=vac2.parity(0,0);
        red.sample(x,neutral,x.b,theta,even1); blue.sample(y,other,y.b,theta,even2);
        auto meeting=original.count(x,y,theta,fill,true);
        int first=query.backbone(x,x.b,blue,false);
        bool native=std::any_of(original.red_sites.begin(),original.red_sites.end(),[&](int v){return blue.contains(v);});
        if (first>=0 && !native) throw std::logic_error("backbone left the native marked component");
        std::array<std::vector<int>,2> common;
        for (int v:red.sites) if (blue.contains(v)) common[inner(v)].push_back(v);
        for (int region=0;region<2;++region) {
            auto& points=common[region];
            std::shuffle(points.begin(),points.end(),root_draw.rng);
            int count=std::min(draws,static_cast<int>(points.size()));
            std::array<int,4> total{};
            for (int k=0;k<count;++k) {
                int z=points[k];
                query.switch_to(z,red);
                query.backbone(x,z,blue,true);
                bool escape=query.avoids(z,x.b,blue);
                bool live=query.continuation(z,x.b,[&](int e){return red.open[e];});
                bool thin=escape && live && query.continuation(z,x.b,[&](int e){return query.suffix_odd(neutral,e);});
                total[0]+=escape; total[1]+=live; total[2]+=escape && live; total[3]+=thin;
            }
            std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<region<<' '
                     <<meeting.second<<' '<<(first>=0)<<' '<<native<<' '<<(first>=0 && inner(first)==region)
                     <<' '<<points.size()<<' '<<count;
            for (int value:total) std::cout<<' '<<(count ? double(points.size())*value/count : 0);
            std::cout<<'\n';
        }
    }
}
