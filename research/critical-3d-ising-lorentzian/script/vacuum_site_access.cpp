// Conditional access to a common site of two marked, otherwise sourceless double currents.
#include "magnetic_separator.hpp"
#include "bypass_rank.hpp"
#include "doubled_magnetic_chain.hpp"
#include "magnetic_ball.hpp"
#include "magnetic_substrate.hpp"

struct MarkedColor {
    Substrate support;
    std::vector<std::pair<int,int>> edges;
    std::vector<unsigned char> odd;
    std::array<int,4> marks{};
    explicit MarkedColor(const Lattice& graph):support(graph) {}
    void draw(const DoubledMagneticChain& chain,double theta,RNG& fill) {
        const auto& x=chain.one(); const auto& y=chain.two();
        support.sample_currents(x,y,theta,fill);edges.clear();
        if (!support.marked({x.a,x.b,x.a,x.b},edges,marks)) throw std::logic_error("missing endpoints");
        odd=support.marked_parity(edges,x);
    }
    double bypass(const MarkedColor& other,const std::vector<int>& required) const {
        std::vector<unsigned char> blocked(support.size());
        bool touches=false;
        for (int j:required) {
            int v=support.local_site(other.support.lattice_site(j));
            if (v>=0) {blocked[v]=1;touches=true;}
        }
        if (!touches) return 0;
        auto p=bypass_rank(support.size(),edges,blocked,odd,marks[0],marks[1]);
        return p.forced ? 1 : 1-std::ldexp(1.,-p.rank);
    }
};

int main(int argc,char** argv) {
    if (argc!=7) {std::cerr<<"usage: vacuum_site_access R half beta burn samples seed\n";return 2;}
    int r=std::stoi(argv[1]),h=std::stoi(argv[2]),burn=std::stoi(argv[4]),samples=std::stoi(argv[5]);
    double beta=std::stod(argv[3]),t=std::tanh(beta);
    if (r<4 || h<1 || h>70 || r>2*h || !(beta>0) || !std::isfinite(beta) || burn<1 || samples<1) return 2;
    auto seed=std::stoull(argv[6]); RNG seeds(seed); Lattice graph(h,0,0);
    int lo=-r/2,hi=lo+r;
    auto a=time_disk_pair(graph,r,-1,lo,1),b=time_disk_pair(graph,r,1,hi,1);
    auto c=time_disk_pair(graph,r,-1,lo,-1),d=time_disk_pair(graph,r,1,hi,-1);
    DoubledMagneticChain red_chain(graph,beta,seeds.rng(),a,b),blue_chain(graph,beta,seeds.rng(),c,d);
    MarkedColor red(graph),blue(graph); RNG fill(seeds.rng());
    for (int j=0;j<burn;++j) {red_chain.sweep();blue_chain.sweep();}
    std::cout<<std::setprecision(12)<<"R half beta burn seed sample common narrow paid actual_inner actual_any "
             <<"bridge_best site_best mandatory_union combined red_mandatory blue_mandatory\n";
    for (int i=0;i<samples;++i) {
        for (int j=0;j<4;++j) {red_chain.sweep();blue_chain.sweep();}
        red.draw(red_chain,t*t,fill); blue.draw(blue_chain,t*t,fill);
        MagneticSeparatorGraph red_graph(red.support.size(),red.edges,red.marks[0],red.marks[1]);
        MagneticSeparatorGraph blue_graph(blue.support.size(),blue.edges,blue.marks[0],blue.marks[1]);
        auto red_odd=red_graph.marked_odd_component(red.odd),blue_odd=blue_graph.marked_odd_component(blue.odd);
        double red_gate=red.bypass(blue,blue_graph.required_sites());
        double blue_gate=blue.bypass(red,red_graph.required_sites());
        double mandatory_union=1-(1-red_gate)*(1-blue_gate),best=0,bridge_best=0;
        int common=0,narrow=0,paid=0,actual=0;bool anywhere=false;
        for (int v=0;v<red.support.size();++v) {
            int u=blue.support.local_site(red.support.lattice_site(v)); if (u<0) continue;
            bool direct=red_odd[v] && blue_odd[u]; anywhere|=direct;
            Point p=red.support.location(v);
            if (4*std::abs(p.z)>r || 2*std::max(std::abs(p.x),std::abs(p.y))>r) continue;
            ++common; actual+=direct;
            auto x=red_graph.access(v,red.odd),y=blue_graph.access(u,blue.odd);
            narrow+=x.bound>0 && y.bound>0;
            paid+=x.paid && y.paid;
            best=std::max(best,x.bound*y.bound);
            bridge_best=std::max(bridge_best,x.bridge_bound*y.bridge_bound);
            if ((x.paid && !red_odd[v]) || (y.paid && !blue_odd[u]))
                throw std::logic_error("site certificate outside marked odd component");
        }
        std::cout<<r<<' '<<h<<' '<<beta<<' '<<burn<<' '<<seed<<' '<<i<<' '<<common<<' '<<narrow<<' '
                 <<paid<<' '<<actual<<' '<<anywhere<<' '<<bridge_best<<' '<<best<<' '<<mandatory_union<<' '
                 <<std::max(best,mandatory_union)<<' '<<red_graph.required_sites().size()<<' '
                 <<blue_graph.required_sites().size()<<'\n';
    }
}
