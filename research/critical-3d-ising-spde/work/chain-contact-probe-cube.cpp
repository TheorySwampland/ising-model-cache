// Full Lex comparison tree crossed with every original vacuum and two-source parity on the simple cube.
#define main forest_probe_main
#include "forest-chain-probe.cpp"
#undef main
namespace cube {
constexpr int n=8,m=12,ncase=32*29;
using Bits=std::uint16_t;
using Linear=std::array<std::array<Bits,n>,n>;
using Weight=std::array<double,ncase>;
constexpr std::array<double,4> level{1.,1.5,2.,4.};
struct Item {int mask,pair,root;double prior;};
struct Cube {
    Geometry g{2,2,2,"flat"};
    Runner rule{g,Policy::Lex,true,1};
    std::vector<std::pair<int,int>> pairs,edges;
    std::array<std::array<int,n>,n> pair_id{};
    std::vector<Item> items;
    std::array<double,29> Z{};
    std::array<Acc,ncase> recovery{};
    std::array<std::map<int,Acc>,28> spectrum;
    std::array<Acc,29> total{};
    std::array<double,28> margin{},minimum{};
    std::array<double,4> closest{};
    std::uint64_t leaves=0,pivots=0;
    double kernel_error=0,leaf_abs=0,leaf_rel=0,leaf_rel_large=0,parity_mass=0,variance_error=0,vac_mass=0;
    std::vector<unsigned char> trace;
    Cube(){
        closest.fill(1e9);minimum.fill(1e9);
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
            pair_id[i][j]=pairs.size();pairs.push_back({i,j});
            if(g.distance(i,j)==1)edges.push_back({i,j});
        }
        int number[29]{};
        for(int mask=0;mask<(1<<m);++mask){
            int bd=0;std::array<int,n> nbr{};
            for(int k=0;k<m;++k)if(mask>>k&1){
                auto [i,j]=edges[k];bd^=(1<<i)|(1<<j);nbr[i]|=1<<j;nbr[j]|=1<<i;
            }
            int pair=28,root=0;
            if(bd) {
                if(pop(bd)!=2)continue;
                int x=first(bd),y=first(bd&(bd-1));pair=pair_id[x][y];root=1<<x;
                int prev=0;
                while(prev!=root){prev=root;for(int i=0;i<n;++i)if(root>>i&1)root|=nbr[i];}
                if(!(root>>y&1))throw std::runtime_error("source component");
            }
            auto w=std::pow(std::tanh(J0),pop(mask));Z[pair]+=w;items.push_back({mask,pair,root,w});++number[pair];
        }
        for(const auto count:number)if(count!=32)throw std::runtime_error("cube cycle rank");
        for(auto& a:items)a.prior/=Z[a.pair];
    }
    void leaf(const State& st,const Linear& exp,const Weight& w,double p0){
        ++leaves;vac_mass+=p0;
        int position[n]{};
        for(int k=0;k<n;++k)position[st.path[k]]=k;
        int im[28]{},cls[28]{};double dt[28]{},v=n;
        for(int j=0;j<28;++j){
            auto [x,y]=pairs[j];int a=position[x],b=position[y];if(a>b)std::swap(a,b);
            double elapsed=0;for(int i=a;i<b;++i)elapsed+=st.heat[i];
            dt[j]=elapsed;v+=2*std::exp(-elapsed);minimum[j]=std::min(minimum[j],elapsed);
            for(int i=a+1;i<b;++i)im[j]|=1<<st.path[i];
            cls[j]=std::lower_bound(level.begin(),level.end(),elapsed)-level.begin();
            for(unsigned k=0;k<level.size();++k)closest[k]=std::min(closest[k],std::abs(level[k]-elapsed));
        }
        variance_error=std::max(variance_error,std::abs(v/g.var-1));
        std::array<Acc,29> sums{};
        for(unsigned k=0;k<items.size();++k){
            const auto a=items[k];sums[a.pair].add(w[k]);recovery[k].add(w[k]);
            if(a.pair!=28) {
                int j=a.pair,key=(cls[j]<<16)|(im[j]<<8)|a.root;
                spectrum[j][key].add(w[k]);
            }
            // Final linear parity must coincide with the unique chain path for *every* original parity.
            for(int l=0;l<n-1;++l){
                int v1=st.path[l],v2=st.path[l+1];
                int on=__builtin_parity(a.mask&exp[v1][v2]);
                int expected=0;
                if(a.pair!=28){auto [x,y]=pairs[a.pair];expected=(position[x]<=l)!=(position[y]<=l);}
                if(on!=expected)throw std::runtime_error("leaf linear push parity");
            }
        }
        for(int k=0;k<29;++k){
            double pred=k<28?p0*std::exp(-dt[k])*Z[28]/Z[k]:p0;
            auto obs=sums[k].value;total[k].add(obs);leaf_abs=std::max(leaf_abs,std::abs(obs-pred));
            if(pred>0)leaf_rel=std::max(leaf_rel,std::abs(obs/pred-1));
            if(pred>1e-25)leaf_rel_large=std::max(leaf_rel_large,std::abs(obs/pred-1));
            if(k<28)margin[k]=std::max(margin[k],std::abs(obs-pred));
        }
    }
    static std::array<double,4> kernel(const State& st,int u,int v,const Orient& o,double prior){
        const int h=st.head;auto old_keep=st.j[h][u],old_drop=st.j[h][v];
        auto new_keep=old_keep+o.inc;
        double u0=std::tanh(old_keep.x),v0=std::tanh(old_drop.x);
        // Absolute positive local Walsh coefficient at parity 00. Others follow by ratios on the two trees.
        double zero=prior*(o.one_minus_t+o.t*(o.c*(1+u0)+o.cp*(1-v0)));
        std::array<double,4> result{};
        for(int a=0;a<2;++a)for(int b=0;b<2;++b){
            double logratio=-(a^b)*new_keep.time()-b*o.link.time()+a*old_keep.time()+b*old_drop.time();
            result[a+2*b]=zero*std::exp(logratio);
        }
        return result;
    }
    void walk(State st,Linear exp,const Weight& w,double p0){
        std::vector<int> nbr;
        for(int i=0;i<n;++i)if((st.active>>i&1)&&st.j[st.head][i].live())nbr.push_back(i);
        if(nbr.empty()){st.path[st.used]=st.head;if(st.used!=n-1)throw std::runtime_error("tree length");leaf(st,exp,w,p0);return;}
        if(nbr.size()==1){
            int h=st.head,j=nbr[0];double a=st.a[h],t=st.j[h][j].time();
            st.path[st.used]=h;st.heat[st.used++]=t;st.a[j]+=a*std::exp(-t);st.offset+=a*a*(-std::expm1(-2*t));
            st.active^=1U<<h;st.head=j;walk(st,exp,w,p0);return;
        }
        pivot(st,rule.make_star(st),exp,w,p0);
    }
    void pivot(State st,const Star& s,const Linear& orig,const Weight& weight,double p0){
        if(s.id.size()<2){walk(st,orig,weight,p0);return;}
        ++pivots;
        auto a=select(s,st.side,g,Policy::Lex).a;
        int h=st.head,i=s.id[a.u],j=s.id[a.v];
        trace.push_back((i<<4)|j);
        auto k1=kernel(st,i,j,a.plus,a.prior),k2=kernel(st,j,i,a.minus,a.prior_minus);
        for(int e=0;e<2;++e)for(int f=0;f<2;++f){
            kernel_error=std::max(kernel_error,std::abs(k1[e+2*f]+k2[f+2*e]-1));
            if(!(k1[e+2*f]>=0&&k2[f+2*e]>=0))throw std::runtime_error("nonpositive kernel");
        }
        for(bool pos:{true,false}){
            int keep=pos?a.u:a.v,drop=pos?a.v:a.u;int u=s.id[keep],v=s.id[drop];
            auto const& o=pos?a.plus:a.minus;auto const& k=pos?k1:k2;
            auto X=orig[h][u],Y=orig[h][v];Linear exp=orig;
            exp[h][u]=exp[u][h]=X^Y;exp[u][v]=exp[v][u]=orig[u][v]^Y;exp[h][v]=exp[v][h]=0;
            Weight w;for(unsigned l=0;l<items.size();++l){
                int e=__builtin_parity(X&items[l].mask),f=__builtin_parity(Y&items[l].mask);
                w[l]=weight[l]*k[e+2*f];
            }
            State child=st;rule.rewire(child,s,keep,drop,o);
            pivot(child,after(s,keep,drop,o),exp,w,p0*(pos?a.prob:a.prob_minus));
        }
    }
    void run(const std::string& prefix){
        State st;st.active=255;st.j=g.init;st.a=g.a;Linear exp{};
        for(int k=0;k<m;++k){auto [i,j]=edges[k];exp[i][j]=exp[j][i]=1<<k;}
        Weight w;for(unsigned k=0;k<items.size();++k)w[k]=items[k].prior;
        walk(st,exp,w,1);
        for(unsigned k=0;k<items.size();++k)parity_mass=std::max(parity_mass,std::abs(recovery[k].value/items[k].prior-1));
        std::ofstream in(prefix+"-spectrum.csv"),audit(prefix+"-audit.csv"),meta(prefix+"-pair.csv"),tr(prefix+"-actions.bin",std::ios::binary);
        tr.write(reinterpret_cast<const char*>(trace.data()),trace.size());
        in<<std::setprecision(17)<<"x,y,heat_bin,interval_interior,odd_root,mass\n";
        meta<<std::setprecision(17)<<"x,y,distance,G,conditional_mass,min_heat_distance,leaf_max_identity_error\n";
        for(int k=0;k<28;++k){
            auto [x,y]=pairs[k];
            for(auto const& [key,val]:spectrum[k])in<<x<<','<<y<<','<<(key>>16)<<','<<((key>>8)&255)<<','<<(key&255)<<','<<val.value<<'\n';
            meta<<x<<','<<y<<','<<g.distance(x,y)<<','<<Z[k]/Z[28]<<','<<total[k].value<<','<<minimum[k]<<','<<margin[k]<<'\n';
        }
        audit<<std::setprecision(17)<<"leaves,internal_nodes,original_sourced_parities,vacuum_parities,vac_record_mass,spin_v,spin_d,variance_rel_error,kernel_sum_error,per_parity_mass_error,leaf_source_identity_abs,leaf_source_identity_rel,leaf_source_rel_mass_above_1e_25,minimum_cut_distance_1,minimum_cut_distance_1p5,minimum_cut_distance_2,minimum_cut_distance_4\n"
              <<leaves<<','<<pivots<<','<<items.size()-32<<",32,"<<vac_mass<<','<<g.var<<','<<g.d<<','<<variance_error<<','<<kernel_error<<','<<parity_mass<<','<<leaf_abs<<','<<leaf_rel<<','<<leaf_rel_large;
        for(double c:closest)audit<<','<<c;audit<<'\n';
        if(leaves!=2867 || kernel_error>2e-11 || parity_mass>3e-11 || leaf_abs>2e-12 || variance_error>4e-12)throw std::runtime_error("gold cube discrepancy");
        std::cerr<<"Leaves "<<leaves<<" parity relative error "<<parity_mass<<" leaf absolute error "<<leaf_abs<<'\n';
    }
};
}
int main(int argc,char**argv){try{if(argc!=2)throw std::invalid_argument("output stem");cube::Cube c;c.run(argv[1]);return 0;}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
