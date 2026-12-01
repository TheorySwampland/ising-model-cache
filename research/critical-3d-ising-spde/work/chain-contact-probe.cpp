// The exact variance-preserving action and active-graph moments are shared with the original report tree.
#define main original_forest_chain_entry
#include "forest-chain-probe.cpp"
#undef main
#include <bit>
#include <chrono>

namespace contact {
using Bits=std::uint32_t;
constexpr int sites=12;
using Adjacency=std::array<Bits,sites>;
using Pair=std::array<int,2>;
constexpr std::array<std::array<Pair,2>,3> pairs{{
    {{{0,8},{3,11}}}, {{{0,4},{7,11}}}, {{{0,3},{8,11}}}
}};

Rng separate(int experiment,int side,int sample,int tag) {
    if(experiment>3 || side>1 || sample>=(1<<25) || tag>7)throw std::runtime_error("counter range");
    auto index=(std::uint64_t(32+2*experiment+side)<<52)
              |(std::uint64_t(sample)<<17)|(std::uint64_t(tag)<<14);
    return {0xafc462e10b7c513dULL+0x9e3779b97f4a7c15ULL*index};
}
struct Law {
    std::vector<Bits> mask;
    std::vector<double> cdf;
    double z=0;
    Bits draw(Rng& r)const {
        auto i=std::lower_bound(cdf.begin(),cdf.end(),r.uniform());
        return mask.at(i-cdf.begin());
    }
};
struct Original {
    std::vector<Pair> edges;
    std::array<std::array<int,sites>,sites> slot{};
    std::array<Law,7> laws;
    std::array<std::array<int,sites>,16> to,back;
    std::array<std::array<int,20>,16> edge_to,edge_back;
    Original(const Geometry& g) {
        for(int i=0;i<sites;++i)for(int j:g.nb[i])if(i<j) {
            slot[i][j]=slot[j][i]=int(edges.size());
            edges.push_back({i,j});
        }
        for(int s=0;s<16;++s) {
            for(int i=0;i<sites;++i) {
                auto [x,y,z]=g.xyz(i);
                if(s&1)std::swap(x,y);
                if(s&2)x=1-x;
                if(s&4)y=1-y;
                if(s&8)z=2-z;
                int j=x+2*y+4*z;to[s][i]=j;back[s][j]=i;
            }
            for(unsigned i=0;i<edges.size();++i){
                auto [a,b]=edges[i];int j=slot[to[s][a]][to[s][b]];
                edge_to[s][i]=j;edge_back[s][j]=i;
            }
        }
        std::array<Bits,7> boundary{};
        int k=1;
        for(auto p:pairs)for(auto [x,y]:p)boundary[k++]=(1U<<x)^(1U<<y);
        const unsigned count=1U<<edges.size();
        const double u=std::tanh(J0);
        std::vector<Bits> endpoints(count);
        for(Bits m=0;m<count;++m) {
            if(m) {
                auto [x,y]=edges[first(m)];
                endpoints[m]=endpoints[m&(m-1)]^(1U<<x)^(1U<<y);
            }
            for(unsigned t=0;t<boundary.size();++t)if(boundary[t]==endpoints[m]) {
                auto& law=laws[t];
                law.mask.push_back(m);law.z+=std::pow(u,pop(m));law.cdf.push_back(law.z);
            }
        }
        for(auto& law:laws) {
            if(law.mask.size()!=512)throw std::runtime_error("affine cycle-space size");
            for(auto& value:law.cdf)value/=law.z;
        }
    }
    Adjacency adjacency(Bits edgeset)const {
        Adjacency a{};
        for(;edgeset;edgeset&=edgeset-1){auto [i,j]=edges[first(edgeset)];a[i]|=1U<<j;a[j]|=1U<<i;}
        return a;
    }
    Bits bits(const Adjacency& a)const {
        Bits mask=0;
        for(unsigned k=0;k<edges.size();++k)if((a[edges[k][0]]>>edges[k][1])&1)mask|=1U<<k;
        for(int i=0;i<sites;++i)for(int j=i+1;j<sites;++j)
            if(((a[i]>>j)&1)&&edges[slot[i][j]]!=Pair{i,j})throw std::runtime_error("unrouted effective edge");
        return mask;
    }
    Bits root(Bits edgeset,int x)const {
        auto a=adjacency(edgeset);return component(a,x);
    }
    static Bits component(const Adjacency& a,int x,Bits forbidden=0) {
        Bits seen=1U<<x,todo=seen;
        while(todo) {
            int i=first(todo);todo&=todo-1;
            Bits fresh=a[i]&~(seen|forbidden);seen|=fresh;todo|=fresh;
        }
        return seen;
    }
    Bits supplement(Bits odd,Rng& rng)const {
        Bits mask=odd;
        const double p=1-1/std::cosh(J0);
        for(unsigned e=0;e<edges.size();++e)if(!(odd>>e&1)&&rng.uniform()<p)mask|=1U<<e;
        return mask;
    }
};
template <std::size_t N>
Bits permute(Bits mask,const std::array<int,N>& p) {
    Bits out=0;
    for(;mask;mask&=mask-1)out|=1U<<p[first(mask)];
    return out;
}
void set(Adjacency& a,int i,int j,bool b) {
    if(b){a[i]|=1U<<j;a[j]|=1U<<i;}
    else {a[i]&=~(1U<<j);a[j]&=~(1U<<i);}
}
bool has(const Adjacency& a,int i,int j){return (a[i]>>j)&1U;}
struct Move {
    int h,k,d;
    Bond kept,fill;
    bool merged;
    double alpha,p_new;
};
struct Kernel {
    bool ready=false;
    std::array<Move,2> move;
    std::array<double,4> plus;
};
double log2sinh(Bond b) {
    if(b.logx < -18.)return std::log(4.)+b.logx;
    return 2*b.x+std::log(-std::expm1(-4*b.x));
}
double fraction(double a,double b) {
    return a>b ? 1/(1+std::exp(b-a)) : std::exp(a-b)/(1+std::exp(a-b));
}
struct Record {
    std::array<int,sites> order{};
    std::array<double,sites> edge_time{};
    std::vector<Move> moves;
    Bits interval=0,route=0,source=0;
    double length=0;
};
struct Sampler {
    const Geometry& g;
    const Original& original;
    Runner base;
    static constexpr int cache_depth=16;
    std::vector<Kernel> cache;
    double max_norm=0;
    Sampler(const Geometry& g,const Original& original):g(g),original(original),
        base(g,Policy::Lex,false,1),cache(1U<<(cache_depth+1)){}
    Kernel kernel(const State& st) {
        Star s=base.make_star(st);
        const Action a=select(s,st.side,g,Policy::Lex).a;
        const int h=st.head,u=s.id[a.u],v=s.id[a.v];
        const Bond ju=st.j[h][u],jv=st.j[h][v],parallel=st.j[u][v];
        Kernel out;out.ready=true;
        for(int branch=0;branch<2;++branch) {
            bool plus=branch==0;const auto& o=plus?a.plus:a.minus;
            auto& m=out.move[branch];m.h=h;m.k=plus?u:v;m.d=plus?v:u;
            m.kept=st.j[h][m.k]+o.inc;m.fill=o.link;
            m.merged=parallel.live();m.alpha=0;m.p_new=1;
            if(m.merged) {
                double prod=std::exp(-parallel.time()-o.link.time());
                m.alpha=prod/(1+prod);
                m.p_new=fraction(log2sinh(o.link),log2sinh(parallel));
            }
        }
        // On old bits (0,0), (1) reads only tanh J. For other bits take the
        // ratio of positive local tree weights to avoid subtracting nearly identical terms.
        double c=a.plus.c,cp=a.plus.cp;
        double diff=c*std::tanh(ju.x)-cp*std::tanh(jv.x);
        double lp=std::log(a.prior)+std::log1p(a.plus.t*diff);
        double lm=std::log(a.prior_minus)+std::log1p(-a.minus.t*diff);
        for(int k=0;k<4;++k) {
            int x=k&1,y=k>>1;
            auto& p=out.move[0];auto& m=out.move[1];
            double p_log=lp-(x^y)*p.kept.time()-y*p.fill.time();
            double m_log=lm-(x^y)*m.kept.time()-x*m.fill.time();
            double residual=logplus(p_log,m_log)+x*ju.time()+y*jv.time();
            max_norm=std::max(max_norm,std::abs(residual));
            if(!std::isfinite(residual)||std::abs(residual)>2.e-9)
                throw std::runtime_error("sourced report kernel normalization");
            out.plus[k]=fraction(p_log,m_log);
        }
        return out;
    }
    Record sample(Pair source,Bits original_odd,Rng& report_rng,Rng& inverse_rng) {
        State st;st.j=g.init;st.a=g.a;st.active=(1U<<sites)-1;
        Record rec;rec.moves.reserve(40);
        Adjacency forward=original.adjacency(original_odd);
        unsigned prefix=1;int depth=0;
        while(true) {
            int h=st.head,neighbor=-1,neighbors=0;
            for(int j=0;j<sites;++j)if((st.active>>j&1)&&st.j[h][j].live()){++neighbors;neighbor=j;}
            if(neighbors<2) {
                rec.order[st.used]=h;
                if(neighbors==0){if(st.used!=sites-1)throw std::runtime_error("incomplete chain");break;}
                double tau=st.j[h][neighbor].time(),w=st.a[h];
                rec.edge_time[st.used++]=tau;st.offset+=w*w*(-std::expm1(-2*tau));
                st.a[neighbor]+=w*std::exp(-tau);st.active^=1U<<h;st.head=neighbor;continue;
            }
            Kernel scratch;Kernel* k=&scratch;
            if(depth<cache_depth)k=&cache[prefix];
            if(!k->ready)*k=kernel(st);
            auto& p=k->move[0];
            unsigned index=has(forward,h,p.k)+2*has(forward,h,p.d);
            bool plus=report_rng.uniform()<k->plus[index];
            const auto& m=k->move[plus?0:1];rec.moves.push_back(m);
            int j=m.k,l=m.d;bool keep=has(forward,h,j),drop=has(forward,h,l),old=has(forward,j,l);
            set(forward,h,j,keep^drop);set(forward,j,l,old^drop);set(forward,h,l,false);
            st.j[h][l]=st.j[l][h]=0;st.j[h][j]=st.j[j][h]=m.kept;
            st.j[j][l]=st.j[l][j]=st.j[j][l]+m.fill;
            if(depth<cache_depth)prefix=2*prefix+plus;
            ++depth;
        }
        auto pos=[&](int x){return int(std::find(rec.order.begin(),rec.order.end(),x)-rec.order.begin());};
        int a=pos(source[0]),b=pos(source[1]);if(a>b)std::swap(a,b);
        Adjacency routed{},sourced{};
        for(int i=0;i<sites;++i) {
            if(i>=a && i<=b)rec.interval|=1U<<rec.order[i];
            if(i==sites-1)break;
            bool odd=i>=a&&i<b;
            if(odd)rec.length+=rec.edge_time[i];
            if(odd!=has(forward,rec.order[i],rec.order[i+1]))throw std::runtime_error("forward endpoint mismatch");
            set(routed,rec.order[i],rec.order[i+1],odd);
        }
        sourced=routed;
        for(auto it=rec.moves.rbegin();it!=rec.moves.rend();++it) {
            const auto& m=*it;bool via=true,loop=false;
            if(m.merged){via=inverse_rng.uniform()<m.p_new;loop=inverse_rng.uniform()<m.alpha;}
            auto unroute=[&](Adjacency& e,bool coin) {
                bool kept=has(e,m.h,m.k),parallel=has(e,m.k,m.d);
                bool fill=(parallel&&via)^coin;
                set(e,m.h,m.k,kept^fill);set(e,m.h,m.d,fill);set(e,m.k,m.d,(parallel&&!via)^coin);
            };
            unroute(routed,false);unroute(sourced,loop);
        }
        rec.route=original.bits(routed);rec.source=original.bits(sourced);
        return rec;
    }
};
struct Geometric {
    Bits attainable,forced,one,two,three,four;
};
Geometric bridge_limits(const Original& g,Bits U,Pair p) {
    auto a=g.adjacency(U);Bits root=Original::component(a,p[0]);
    std::array<unsigned,sites> gates{};Bits forced=(1U<<p[0])|(1U<<p[1]);
    for(Bits sub=U;sub;sub&=sub-1) {
        auto [i,j]=g.edges[first(sub)];set(a,i,j,false);
        Bits piece=Original::component(a,p[0]);set(a,i,j,true);
        if(piece&(1U<<p[1]))for(Bits off=root&~piece;off;off&=off-1)++gates[first(off)];
    }
    Geometric z{root,forced,0,0,0,0};
    for(Bits sub=root&~forced;sub;sub&=sub-1) {
        int v=first(sub);Bits bit=1U<<v;
        if(!(Original::component(a,p[0],bit)&(1U<<p[1])))z.forced|=bit;
        unsigned n=gates[v];
        if(n){z.attainable^=bit;z.one|=bit;}
        if(n>=2)z.two|=bit;
        if(n>=3)z.three|=bit;
        if(n>=4)z.four|=bit;
    }
    return z;
}
void run(int n,int scenario,bool binary) {
    Geometry geometry(2,2,3,"flat");Original g(geometry);Sampler generate(geometry,g);
    if(binary) {
        std::uint32_t layout[]{std::uint32_t(n),std::uint32_t(scenario)};
        std::cout.write("CTRP1201",8);std::cout.write(reinterpret_cast<char*>(layout),sizeof(layout));
    } else std::cout<<"scenario,side,rep,sym,length,interval,forward,route,odd,integer,with_vacodd,with_vacuum,attainable,forced,side1,side2,side3,side4\n";
    std::cout<<std::setprecision(15);
    for(int side=0;side<2;++side) {
        Pair p=pairs[scenario][side];const auto& law=g.laws[1+2*scenario+side];
        for(int i=0;i<n;++i) {
            auto r=separate(scenario,side,i,0),inv=separate(scenario,side,i,1);
            auto e=separate(scenario,side,i,2),vac=separate(scenario,side,i,3),ve=separate(scenario,side,i,4);
            auto rule=separate(scenario,side,i,5);
            int sym=int(rule.uniform()*16);
            Bits odd=law.draw(r);
            auto rec=generate.sample({g.to[sym][p[0]],g.to[sym][p[1]]},permute(odd,g.edge_to[sym]),r,inv);
            rec.interval=permute(rec.interval,g.back[sym]);
            rec.route=permute(rec.route,g.edge_back[sym]);
            rec.source=permute(rec.source,g.edge_back[sym]);
            Bits integer=g.supplement(rec.source,e),vacodd=g.laws[0].draw(vac),vacint=g.supplement(vacodd,ve);
            Bits U=integer|vacint,oddroot=g.root(rec.source,p[0]),unionroot=g.root(U,p[0]);
            Geometric gates=bridge_limits(g,U,p);
            if((gates.forced&~oddroot)||(oddroot&~gates.attainable)||(gates.attainable&~unionroot))
                throw std::runtime_error("uncoloured bridge feasibility");
            std::array<Bits,13> observed{rec.interval,g.root(odd,p[0]),g.root(rec.route,p[0]),oddroot,
                g.root(integer,p[0]),g.root(integer|vacodd,p[0]),unionroot,gates.attainable,gates.forced,
                gates.one,gates.two,gates.three,gates.four};
            if(binary){
                std::array<std::uint16_t,14> packed{};packed[0]=sym;
                std::copy(observed.begin(),observed.end(),packed.begin()+1);
                std::cout.write(reinterpret_cast<const char*>(&rec.length),sizeof(double));
                std::cout.write(reinterpret_cast<const char*>(packed.data()),sizeof(packed));
            }else{
                std::cout<<scenario<<','<<side<<','<<i<<','<<sym<<','<<rec.length;
                for(auto bits:observed)std::cout<<','<<bits;
                std::cout<<'\n';
            }
            if(std::max({r.used,inv.used,e.used,vac.used,ve.used})>=(1<<14))throw std::runtime_error("random substream range");
        }
    }
    std::cerr<<std::setprecision(12)<<"scenario "<<scenario<<" reports "<<2*n<<" V0 "<<geometry.var
        <<" max_variance_error "<<generate.base.max_var_error<<" max_logkernel_error "<<generate.max_norm<<'\n';
}
}
int main(int argc,char** argv) {
    try {
        if(argc!=3&&argc!=4)throw std::runtime_error("samples_per_side scenario [binary]");
        int n=std::stoi(argv[1]),scenario=std::stoi(argv[2]);
        if(n<=0||scenario<0||scenario>=int(contact::pairs.size()))throw std::runtime_error("invalid design");
        if(argc==4&&std::string(argv[3])!="binary")throw std::runtime_error("unknown layout");
        contact::run(n,scenario,argc==4);return 0;
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
