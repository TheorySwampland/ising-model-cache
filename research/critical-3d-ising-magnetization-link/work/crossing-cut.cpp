#include "crossing.hpp"
#include <iomanip>
#include <iostream>

namespace {
struct Site { int x,y,i,j; double weight; bool leftFar=false,rightFar=false; };
struct Margins {
    double a=0,b=0,farA=0,farB=0;
    void left(double w,bool far) { a+=w; if (far) farA+=w; }
    void right(double w,bool far) { b+=w; if (far) farB+=w; }
};
struct Mode { double second=0,fourth=0; };
Mode uniformMode(const std::vector<int>& forest) {
    Mode mode;
    for (int rootSize:forest) if (rootSize<0) {
        double fraction=-double(rootSize)/forest.size(),square=fraction*fraction;
        mode.second+=square; mode.fourth+=square*square;
    }
    return mode;
}
struct Centered { double a,b,s,distinct; };
Centered removeMode(const std::vector<int>& forest,const crossing::Partition& clusters,
                    const crossing::Summary& raw,Mode mode) {
    double aMean=0,bMean=0,q=mode.fourth;
    for (const auto& cluster:clusters.masses) {
        double u=-double(forest[cluster.root])/forest.size();
        aMean+=cluster.a*u; bMean+=cluster.b*u;
        double c=(cluster.a-u)*(cluster.b-u),square=u*u;
        q+=c*c-square*square;
    }
    double s=raw.s-aMean-bMean+mode.second;
    return {raw.varA-2*aMean+mode.second,raw.varB-2*bMean+mode.second,s,s*s-q};
}
enum Metric { Product,Keep,KeepFar,Cut,CutFar,Variance,EvenCov,MeanAB,Cross,Distinct,
              CenterVar,CenterProd,CenterEven,CenterDistinct,CenterCross,Count };
using Stats=std::array<double,Count>;

class FrozenCut {
public:
    explicit FrozenCut(const Lattice& g) : grid(g),taps(g),first(g.neighbors.size()),second(g.neighbors.size()),
                                         label(g.neighbors.size(),-1) {}
    Stats read(std::vector<int>& f,std::vector<int>& h,const std::vector<uint8_t>& edges,int axis,Rng& rng,
               int u=0,int v=0,const Point* translation=nullptr,const std::array<Mode,2>* modes=nullptr) {
        first.masses.clear(); second.masses.clear(); sites.clear();
        taps.visit(axis,u,v,3*grid.spacing,[&](int x,int y,Weight raw) {
            if (translation) { x=translate(x,*translation); y=translate(y,*translation); }
            double w=raw/grid.weightSum;
            first.record(Chain::clusterRoot(f,x),w,true);
            first.record(Chain::clusterRoot(f,y),w,false);
            int i=second.record(Chain::clusterRoot(h,x),w,true);
            int j=second.record(Chain::clusterRoot(h,y),w,false);
            sites.push_back({x,y,i,j,w});
        });
        auto a=first.finish(), b=second.finish();
        Stats out{}; out[Product]=a.s*b.s;
        out[Variance]=(a.varA+a.varB+b.varA+b.varB)/4;
        out[EvenCov]=(a.varA-b.varA)*(a.varB-b.varB)/2;
        out[MeanAB]=(a.varA*a.varB+b.varA*b.varB)/2;
        out[Cross]=(a.s+b.s)/2;
        out[Distinct]=(a.distinct+b.distinct)/2;
        if (modes) {
            auto x=removeMode(f,first,a,(*modes)[0]), y=removeMode(h,second,b,(*modes)[1]);
            out[CenterVar]=(x.a+x.b+y.a+y.b)/4;
            out[CenterProd]=x.s*y.s; out[CenterEven]=(x.a-y.a)*(x.b-y.b)/2;
            out[CenterDistinct]=(x.distinct+y.distinct)/2; out[CenterCross]=(x.s+y.s)/2;
        }
        if (out[Product]==0) return out;
        double threshold=std::uniform_real_distribution<double>(0,a.s)(rng);
        int mark=-1;
        for (const auto& c:first.masses) {
            if (c.cross()==0) continue;
            mark=c.root;
            threshold-=c.cross();
            if (threshold<=0) break;
        }
        auto outside=[&](int x) { return Chain::clusterRoot(f,x)!=mark; };
        auto far=[&](int x) {
            for (int y:grid.neighbors[x]) if (!outside(y)) return false;
            return true;
        };
        kept.assign(second.masses.size(),{});
        for (auto& z:sites) {
            if (outside(z.x)) { z.leftFar=far(z.x); kept[z.i].left(z.weight,z.leftFar); }
            if (outside(z.y)) { z.rightFar=far(z.y); kept[z.j].right(z.weight,z.rightFar); }
        }
        for (const auto& k:kept) { out[Keep]+=a.s*k.a*k.b; out[KeepFar]+=a.s*k.farA*k.farB; }
        components.clear(); visited.clear();
        for (const auto& z:sites) {
            if (kept[z.i].b==0 || !outside(z.x)) continue;
            if (label[z.x]<0) {
                int index=int(components.size());
                size_t cursor=visited.size();
                components.push_back({}); visited.push_back(z.x); label[z.x]=index;
                while (cursor<visited.size()) {
                    int x=visited[cursor++]; uint8_t mask=edges[x];
                    for (int k=0;k<6;++k) {
                        if (!(mask&(1u<<k))) continue;
                        int y=grid.neighbors[x][k];
                        if (label[y]<0 && outside(y)) { label[y]=index; visited.push_back(y); }
                    }
                }
            }
            components[label[z.x]].left(z.weight,z.leftFar);
        }
        for (const auto& z:sites) if (label[z.y]>=0) components[label[z.y]].right(z.weight,z.rightFar);
        for (int x:visited) label[x]=-1;
        double surviving=0,survivingFar=0;
        for (const auto& k:components) {
            surviving+=a.s*k.a*k.b; survivingFar+=a.s*k.farA*k.farB;
        }
        out[Cut]=out[Keep]-surviving; out[CutFar]=out[KeepFar]-survivingFar;
        if (out[CutFar]<-1e-12 || out[CutFar]>out[Cut]+1e-12 || out[Cut]>out[Product]+1e-12)
            throw std::logic_error("frozen-cut nesting");
        return out;
    }
private:
    int translate(int vertex,const Point& shift) const {
        int n=grid.side;
        int x=vertex%n+shift[0], y=(vertex/n)%n+shift[1], z=vertex/(n*n)+shift[2];
        if (x>=n) x-=n;
        if (y>=n) y-=n;
        if (z>=n) z-=n;
        return x+n*(y+n*z);
    }
    const Lattice& grid;
    ReflectedTaps taps;
    crossing::Partition first,second;
    std::vector<Site> sites;
    std::vector<Margins> kept,components;
    std::vector<int> label,visited;
};

void check() {
    Lattice g(14,4,false); FrozenCut test(g); Rng rng(947);
    std::vector<int> one(g.neighbors.size(),0),marked(g.neighbors.size(),-1);
    one[0]=-int(one.size());
    // A separating plane with two thin extensions into the probes gives one possible marked cluster.
    int n=g.side,mid=n/2;
    int root=index({mid,mid,mid},n);
    for (int z=0;z<n;++z) for (int y=0;y<n;++y) marked[index({mid,y,z},n)]=root;
    for (int x=mid-8;x<=mid+8;++x) marked[index({x,mid,mid},n)]=root;
    marked[root]=-1;
    std::vector<uint8_t> edges(g.neighbors.size(),63);
    auto cut=test.read(marked,one,edges,0,rng);
    if (cut[Cut]<=0 || cut[CutFar]<=0 || std::abs(cut[Cut]-cut[Keep])+std::abs(cut[CutFar]-cut[KeepFar])>1e-12)
        throw std::logic_error("plane should disconnect surviving probes");
    int opening=index({mid,1,1},n); marked[opening]=-1;
    auto tunnel=test.read(marked,one,edges,0,rng);
    if (std::abs(tunnel[Cut])+std::abs(tunnel[CutFar])>1e-12 || tunnel[Keep]<=0)
        throw std::logic_error("surviving tunnel should connect probes");
    std::cout<<"frozen cut and single surviving tunnel checks passed\n";
}

void torusCheck() {
    Lattice g(14,4,true); FrozenCut test(g); Rng rng(947);
    int n=g.side,mid=n/2,root=index({mid,mid,mid},n);
    std::vector<int> one(g.neighbors.size(),0),wall(g.neighbors.size(),-1);
    one[0]=-int(one.size());
    for (int z=0;z<n;++z) for (int y=0;y<n;++y) wall[index({mid,y,z},n)]=root;
    for (int x=mid-8;x<=mid+8;++x) wall[index({x,mid,mid},n)]=root;
    wall[root]=-(n*n+16);
    std::vector<uint8_t> edges(g.neighbors.size(),63);
    auto bypass=test.read(wall,one,edges,0,rng);
    if (bypass[Keep]<=0 || std::abs(bypass[Cut])>1e-12)
        throw std::logic_error("one sheet on the torus leaves an open periodic bypass");
    Point wrapShift{n/2,n/2,n/2};
    for (int axis=0;axis<3;++axis) {
        auto all=test.read(one,one,edges,axis,rng,0,0,&wrapShift);
        if (std::abs(all[Product]-1)>1e-12 || all[Keep]!=0) throw std::logic_error("periodic source translation");
    }
    if (uniformMode(one).second!=1) throw std::logic_error("global magnetic mode");
    std::vector<int> partial{-3,0,0,-2,3,-3,5,5};
    crossing::Partition probe(8);
    probe.record(0,1,true); probe.record(3,1,false);
    auto raw=probe.finish();
    auto small=removeMode(partial,probe,raw,uniformMode(partial));
    double a=0,b=0,s=0,xyxy=0;
    for (int mask=0;mask<8;++mask) {
        auto sign=[&](int k) { return mask&(1<<k) ? 1.0 : -1.0; };
        double avg=(3*sign(0)+2*sign(1)+3*sign(2))/8;
        double x=sign(0)-avg,y=sign(1)-avg;
        a+=x*x/8; b+=y*y/8; s+=x*y/8; xyxy+=x*x*y*y/8;
    }
    if (std::abs(small.a-a)+std::abs(small.b-b)+std::abs(small.s-s)+
        std::abs(small.a*small.b+2*small.distinct-xyxy)>1e-13)
        throw std::logic_error("signed probe colors and unobserved global clusters");
    std::cout<<"torus wraparound bypass, translated probes and global mode checks passed\n";
}

void runTorus(int m,int s,uint64_t seed,uint64_t other,bool cold) {
    Lattice g(m,s,true); FrozenCut measure(g);
    crossing::GraphSampler a(g,Rng(seed),cold),b(g,Rng(other),!cold);
    a.warm(); b.warm();
    Rng marks(seed+78947201),translations(seed+43594137);
    std::uniform_int_distribution<int> coordinate(0,g.side-1);
    std::vector<int> f,h; std::vector<uint8_t> edges;
    std::cout<<"quarter,n,product,keep,keep_far,cut,cut_far,variance,even_cov,mean_ab,sxy,distinct,center_var,center_prod,center_even,center_distinct,center_cross,uniform\n"<<std::setprecision(17);
    for (int q=0;q<4;++q) {
        Stats sum{}; double mode=0;
        for (int r=0;r<64;++r) {
            a.draw(f); b.draw(h,&edges);
            std::array<Mode,2> modes{uniformMode(f),uniformMode(h)};
            mode+=3*(modes[0].second+modes[1].second);
            Point shift{coordinate(translations),coordinate(translations),coordinate(translations)};
            for (int location=0;location<2;++location) {
                for (int axis=0;axis<3;++axis) {
                    auto val=measure.read(f,h,edges,axis,marks,0,0,&shift,&modes);
                    for (size_t k=0;k<Count;++k) sum[k]+=val[k];
                }
                for (int& x:shift) x=(x+g.side/2)%g.side;
            }
        }
        std::cout<<q<<",384"; for (double value:sum) std::cout<<','<<value; std::cout<<','<<mode<<'\n';
    }
}
}

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--check") { check(); return 0; }
    if (argc==2 && std::string(argv[1])=="--check-torus") { torusCheck(); return 0; }
    bool panel=argc==7 && std::string(argv[6])=="panel";
    bool torus=argc==7 && std::string(argv[6])=="torus";
    if (argc!=6 && !panel && !torus) throw std::invalid_argument("crossing-cut BOX_RATIO SPACING SEED1 SEED2 COLD1 [panel|torus]");
    int m=std::stoi(argv[1]),s=std::stoi(argv[2]),cold=std::stoi(argv[5]);
    if ((m!=14 && m!=20 && !(torus && m==28 && s==4)) || (s!=4 && s!=8) || (cold!=0 && cold!=1))
        throw std::invalid_argument("setting");
    if (torus) { runTorus(m,s,std::stoull(argv[3]),std::stoull(argv[4]),cold); return 0; }
    Lattice g(m,s,false);
    auto seed=std::stoull(argv[3]); Rng marks(seed+78947201), offCenter(seed+23459471);
    crossing::GraphSampler a(g,Rng(seed),cold),b(g,Rng(std::stoull(argv[4])),!cold);
    a.warm(); b.warm();
    std::vector<int> f,h; std::vector<uint8_t> edges;
    FrozenCut measure(g);
    std::cout<<"quarter,n,product,keep,keep_far,cut,cut_far";
    if (panel) std::cout<<",u,v,variance,even_cov,mean_ab,sxy";
    std::cout<<'\n'<<std::setprecision(17);
    for (int q=0;q<4;++q) {
        std::array<Stats,9> sums{};
        for (int r=0;r<64;++r) {
            a.draw(f); b.draw(h,&edges);
            for (int axis=0;axis<3;++axis) {
                auto val=measure.read(f,h,edges,axis,marks);
                for (size_t k=0;k<Count;++k) sums[4][k]+=val[k];
                if (panel) {
                    int pos=(r+axis)%8; if (pos>=4) ++pos;
                    auto away=measure.read(f,h,edges,axis,offCenter,2*(pos/3-1),2*(pos%3-1));
                    for (size_t k=0;k<Count;++k) sums[pos][k]+=away[k];
                }
            }
        }
        for (int pos=0;pos<9;++pos) {
            if (!panel && pos!=4) continue;
            std::cout<<q<<','<<(pos==4 ? 192 : 24);
            for (int k=0;k<=CutFar;++k) std::cout<<','<<sums[pos][k];
            if (panel) {
                std::cout<<','<<2*(pos/3-1)<<','<<2*(pos%3-1);
                for (int k=Variance;k<=Cross;++k) std::cout<<','<<sums[pos][k];
            }
            std::cout<<'\n';
        }
    }
}
