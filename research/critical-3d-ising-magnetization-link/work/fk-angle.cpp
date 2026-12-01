#include "block-sample.hpp"

#include <iomanip>
#include <iostream>
#include <numeric>

namespace {
using MassInt = int64_t;
constexpr int draws=16;
constexpr std::array<int,3> prefixes{8,32,128};
const double pi=std::acos(-1.0), invRoot2=1/std::sqrt(2.0);

enum Metric {
    VarX,VarY,Cov,NormProduct,Correlation,AllGaussian,OneGaussian,Binary,Zero,
    SpinFlip,SpinZero,SpinXX,SpinYY,SpinXY,WeightedGaussian,WeightedBinary,
    Decisive,DecisiveGain,CommonMajority,MajorityColor,MajorityOne,CommonShare,
    OneBound,Bound8,Bound32,Bound128,Full8,Full32,Full128,Count
};
constexpr std::array<const char*,Count> names{
    "var_x","var_y","cov","norm_product","correlation","all_g","one_g","binary","zero",
    "spin_flip","spin_zero","spin_xx","spin_yy","spin_xy","weighted_g","weighted_binary",
    "decisive","decisive_gain","majority","majority_color","majority_one","common_share",
    "bound_one","bound_8","bound_32","bound_128","full_8","full_32","full_128"
};
using Stats=std::array<double,Count>;

struct Mass {
    int root;
    MassInt x=0,y=0;
    double order=0;
    bool selected=false;
};
struct Tap { int offset; MassInt x,y; };

struct Shape { double A=0,B=0,S=0,share=-1; MassInt ax=0,by=0; };
Shape rankMasses(std::vector<Mass>& masses) {
    Shape g;
    for (const auto& m:masses) {
        g.A+=double(m.x)*m.x; g.B+=double(m.y)*m.y; g.S+=double(m.x)*m.y;
    }
    if (g.A<=0 || g.B<=0) throw std::logic_error("empty magnetic probe");
    size_t chosen=0;
    for (size_t j=0;j<masses.size();++j) {
        auto& m=masses[j];
        double a=double(m.x)*m.x/g.A,b=double(m.y)*m.y/g.B;
        m.order=a+b; m.selected=false;
        if (std::min(a,b)>g.share) { g.share=std::min(a,b); chosen=j; }
    }
    g.ax=masses[chosen].x; g.by=masses[chosen].y;
    if (!g.ax || !g.by) throw std::logic_error("overlapping probes require a shared cluster");
    masses[chosen].selected=true;
    std::stable_sort(masses.begin(),masses.end(),[](const Mass& a,const Mass& b){return a.order>b.order;});
    return g;
}

bool opposite(MassInt x,MassInt y) { return (x<0 && y>0) || (x>0 && y<0); }
double triangle(MassInt x,MassInt y) {
    return opposite(x,y) ? 2.0*std::min(std::abs(x),std::abs(y)) : 0;
}
double angle(double r) {
    if (r < -1e-12 || r > 1+1e-12) throw std::logic_error("invalid normalized overlap");
    return std::acos(std::clamp(r,0.,1.))/pi;
}
double scalarGaussian(MassInt u,MassInt v,MassInt a,MassInt b) {
    return .5*std::abs(std::erf((double(u)/a)*invRoot2)-std::erf((double(v)/b)*invRoot2));
}

// For a symmetric Rademacher tail T, bound P(head+T>0). The l1 cutoff
// is exact, including ties. The other caps use symmetry, variance and the mgf.
double positiveUpper(MassInt head,MassInt l1,double variance) {
    if (head>0) return 1;
    if (-head>=l1) return 0;
    if (head==0) return .5;
    double ratio=double(head)*double(head)/variance;
    double cap=std::min(.5,.5/ratio);
    return ratio>2 ? std::min(cap,std::exp(-ratio/2)) : cap;
}
struct Tail { MassInt x=0,y=0; double xx=0,yy=0; };
void addTail(Tail& tail,const Mass& v) {
    tail.x+=v.x; tail.y+=v.y;
    tail.xx+=double(v.x)*v.x; tail.yy+=double(v.y)*v.y;
}
double headUpper(MassInt x,MassInt y,const Tail& t) {
    // Opposite half-spaces are increasing/decreasing in the same product colors.
    return std::min(1.,positiveUpper(x,t.x,t.xx)*positiveUpper(-y,t.y,t.yy)
                      +positiveUpper(-x,t.x,t.xx)*positiveUpper(y,t.y,t.yy));
}

class Probe {
public:
    Probe(const Lattice& g) : weight(g.weightSum),slot(g.neighbors.size(),-1) {
        int s=g.spacing,d=s/2;
        for (int z=-s;z<s;++z) for (int y=-s;y<s;++y) for (int x=-s;x<s+d;++x) {
            MassInt yz=MassInt(g.weights[1][y+s])*g.weights[2][z+s];
            MassInt a=(x<s ? yz*g.weights[0][x+s] : 0);
            MassInt b=(x>=d-s ? yz*g.weights[0][x-d+s] : 0);
            if (a || b) taps.push_back({x+g.side*(y+g.side*z),a,b});
        }
    }
    template<class Readout>
    auto observe(int center,std::vector<int>& forest,const Field& spins,Readout readout) {
        masses.clear();
        MassInt spinX=0,spinY=0;
        for (const auto& t:taps) {
            int site=center+t.offset;
            int root=Chain::clusterRoot(forest,site);
            if (slot[root]<0) {
                slot[root]=int(masses.size());
                masses.push_back({root});
            }
            auto& part=masses[slot[root]];
            part.x+=t.x; part.y+=t.y;
            const int sign=int(spins[site]);
            spinX+=sign*t.x; spinY+=sign*t.y;
        }
        for (const auto& v:masses) slot[v.root]=-1;
        return readout(masses,weight,spinX,spinY);
    }
    Stats measure(int center,std::vector<int>& forest,const Field& spins,Rng& rng) {
        return observe(center,forest,spins,[&](auto& m,double w,MassInt sx,MassInt sy) {
            Stats out=colorExperiment(m,w,rng);
            double x=sx/w,y=sy/w;
            out[SpinFlip]=opposite(sx,sy); out[SpinZero]=sx==0 || sy==0;
            out[SpinXX]=x*x; out[SpinYY]=y*y; out[SpinXY]=x*y;
            return out;
        });
    }

    static Stats colorExperiment(std::vector<Mass>& masses,double weight,Rng& rng) {
        Stats out{};
        const auto [A,B,S,share,ax,by]=rankMasses(masses);
        out[CommonShare]=share;
        out[CommonMajority]=share>.5;
        double scale=weight*weight;
        out[VarX]=A/scale; out[VarY]=B/scale; out[Cov]=S/scale;
        out[NormProduct]=std::sqrt(A*B)/scale;
        out[Correlation]=S/std::sqrt(A*B);
        out[AllGaussian]=angle(out[Correlation]);
        out[WeightedGaussian]=std::sqrt(2/pi)*(std::sqrt(A)+std::sqrt(B)-std::sqrt(A+B+2*S))/weight;
        std::array<Tail,3> tails{};
        Tail others;
        for (size_t j=0;j<masses.size();++j) {
            if (!masses[j].selected) addTail(others,masses[j]);
            for (int h=0;h<3;++h) if (int(j)>=prefixes[h]) addTail(tails[h],masses[j]);
        }
        out[OneBound]=std::min(.5,positiveUpper(-ax,others.x,others.xx)+positiveUpper(-by,others.y,others.yy));

        // Each bit supplies a fresh fair color for its own independent residual draw.
        std::array<MassInt,draws> x{},y{};
        uint64_t chosenBits=0;
        bool chosenSeen=false;
        for (size_t j=0;j<masses.size();++j) {
            const auto& m=masses[j];
            uint64_t bits=rng();
            if (m.selected) { chosenSeen=true; chosenBits=bits; }
            for (int k=0;k<draws;++k) {
                int sign=((bits>>k)&1) ? 1 : -1;
                x[k]+=sign*m.x; y[k]+=sign*m.y;
            }
            for (int h=0;h<3;++h) if (int(j)+1==std::min(prefixes[h],int(masses.size()))) {
                out[Full8+h]=int(masses.size())<=prefixes[h];
                for (int k=0;k<draws;++k) {
                    if (!chosenSeen) { out[Bound8+h]+=headUpper(x[k],y[k],tails[h])/draws; continue; }
                    int sign=((chosenBits>>k)&1) ? 1 : -1;
                    MassInt u=x[k]-sign*ax, v=y[k]-sign*by;
                    out[Bound8+h]+=.5*(headUpper(u+ax,v+by,tails[h])+headUpper(u-ax,v-by,tails[h]))/draws;
                }
            }
        }
        for (int k=0;k<draws;++k) {
            const int sign=((chosenBits>>k)&1) ? 1 : -1;
            const MassInt u=x[k]-sign*ax,v=y[k]-sign*by;
            const double binary=.5*(opposite(u+ax,v+by)+opposite(u-ax,v-by));
            const double gauss=scalarGaussian(u,v,ax,by);
            out[Binary]+=binary/draws; out[OneGaussian]+=gauss/draws;
            out[Zero]+=.5*((u+ax==0 || v+by==0)+(u-ax==0 || v-by==0))/draws;
            out[WeightedBinary]+=.5*(triangle(u+ax,v+by)+triangle(u-ax,v-by))/(weight*draws);
            if (std::abs(u)<ax && std::abs(v)<by) {
                out[Decisive]+=1./draws;
                out[DecisiveGain]+=gauss/draws;
            }
        }
        if (out[CommonMajority]) {
            out[MajorityColor]=out[AllGaussian]-out[Binary];
            out[MajorityOne]=out[OneGaussian]-out[Binary];
        }
        return out;
    }
private:
    double weight;
    std::vector<int> slot;
    std::vector<Tap> taps;
    std::vector<Mass> masses;
};

constexpr std::array<int,4> smoothHeads{1,8,32,128};
constexpr int smoothBase=7, smoothPerHead=5;
using SmoothStats=std::array<double,smoothBase+4*smoothPerHead>;
const std::array<const char*,smoothBase+4*smoothPerHead> smoothNames{
    "var_x","var_y","cov","hard_binary","soft_binary","soft_spin","tau",
    "hybrid_1","error_1","coarse_1","tail_1","full_1",
    "hybrid_8","error_8","coarse_8","tail_8","full_8",
    "hybrid_32","error_32","coarse_32","tail_32","full_32",
    "hybrid_128","error_128","coarse_128","tail_128","full_128"
};

double fourthConstant() {
    const double a=std::sqrt(3-std::sqrt(6.)), b=std::sqrt(3+std::sqrt(6.));
    return std::sqrt(6.)*(a*std::exp(-a*a/2)+b*std::exp(-b*b/2))/(6*std::sqrt(2*pi));
}
double noisyFlip(double x,double y,double inverseWidth) {
    return .5*(1-std::erf(x*inverseWidth)*std::erf(y*inverseWidth));
}

double finiteError(double ax,double by,double xx,double yy,double xy,double lastScore,double t2) {
    if (xx+yy==0) return 0;
    auto topEigen=[](double x,double y,double z) { return .5*(x+y+std::hypot(x-y,2*z)); };
    double score=std::min(lastScore,topEigen(xx/ax,yy/by,xy/std::sqrt(ax*by)));
    double leverage=std::min(score*std::max(ax,by),topEigen(xx,yy,xy))/t2;
    double determinant=std::max(0.,xx*yy-xy*xy);
    double traceDrop=(t2*(ax*xx+by*yy)+(ax+by)*determinant)/(t2*(t2*t2+t2*(xx+yy)+determinant));
    double sum=std::min(leverage*(xx+yy)/t2,score*(1+leverage)*traceDrop);
    return std::min(1.,fourthConstant()*sum);
}

SmoothStats smoothExperiment(std::vector<Mass>& masses,double weight,Rng& rng,double tau,MassInt spinX,MassInt spinY,
                             std::array<double,4>* finite=nullptr) {
    const Shape g=rankMasses(masses);
    const double t2=tau*tau, factor=1/weight, filter=invRoot2/tau, scale=weight*weight;
    static const double fourth=fourthConstant();
    SmoothStats out{};
    out[0]=g.A/scale; out[1]=g.B/scale; out[2]=g.S/scale;
    out[5]=noisyFlip(spinX*factor,spinY*factor,filter); out[6]=tau;
    struct GaussianTail { double xx=0,yy=0,xy=0; };
    std::array<GaussianTail,4> tails;
    GaussianTail tail{};
    double error=0,largest=0;
    // Integrate the smallest discarded colors first. Each Gaussian increment
    // enlarges the smoothing covariance available for the next replacement.
    for (int j=int(masses.size())-1;j>=0;--j) {
        for(int h=0;h<4;++h) if (j+1==std::min(smoothHeads[h],int(masses.size()))) {
            int o=smoothBase+h*smoothPerHead;
            tails[h]=tail;
            out[o+1]=std::min(1.,fourth*error);
            out[o+2]=std::min(1.,fourth*largest*(tail.xx+tail.yy)/(t2*t2));
            out[o+3]=(tail.xx+tail.yy)/(out[0]+out[1]);
            out[o+4]=int(masses.size())<=smoothHeads[h];
            if (finite) {
                (*finite)[h]=finiteError(out[0],out[1],tail.xx,tail.yy,tail.xy,masses[j].order,t2);
                if ((*finite)[h]+1e-11<out[o+1]) throw std::logic_error("inconsistent finite-summary bound");
            }
        }
        double x=masses[j].x*factor, y=masses[j].y*factor;
        double a=t2+tail.xx,b=t2+tail.yy,c=tail.xy;
        double v=y-c/a*x;
        double leverage=x*x/a+v*v/(b-c*c/a);
        error+=leverage*leverage;
        largest=std::max(largest,x*x+y*y);
        tail.xx+=x*x; tail.yy+=y*y; tail.xy+=x*y;
    }
    std::array<double,draws> normalX{},normalY{};
    std::normal_distribution<double> normal;
    for (int k=0;k<draws;++k) { normalX[k]=normal(rng); normalY[k]=normal(rng); }
    std::array<MassInt,draws> sumX{},sumY{};
    uint64_t chosenBits=0;
    bool chosenSeen=false;
    for(size_t j=0;j<masses.size();++j) {
        const auto& m=masses[j];
        uint64_t bits=rng();
        if (m.selected) {chosenSeen=true; chosenBits=bits;}
        for (int k=0;k<draws;++k) {
            int sign=((bits>>k)&1)?1:-1;
            sumX[k]+=sign*m.x; sumY[k]+=sign*m.y;
        }
        for(int h=0;h<4;++h) if(int(j)+1==std::min(smoothHeads[h],int(masses.size()))) {
            auto cov=tails[h];
            const double a=std::sqrt(cov.xx), c=a>0?cov.xy/a:0, b=std::sqrt(std::max(0.,cov.yy-c*c));
            const int o=smoothBase+h*smoothPerHead;
            for(int k=0;k<draws;++k) {
                double gx=a*normalX[k], gy=c*normalX[k]+b*normalY[k];
                auto antithetic=[&](MassInt x,MassInt y) {
                    return .5*(noisyFlip(x*factor+gx,y*factor+gy,filter)+noisyFlip(x*factor-gx,y*factor-gy,filter));
                };
                if (!chosenSeen) { out[o]+=antithetic(sumX[k],sumY[k])/draws; continue; }
                int sign=((chosenBits>>k)&1)?1:-1;
                MassInt u=sumX[k]-sign*g.ax, v=sumY[k]-sign*g.by;
                out[o]+=.5*(antithetic(u+g.ax,v+g.by)+antithetic(u-g.ax,v-g.by))/draws;
            }
        }
    }
    for (int k=0;k<draws;++k) {
        int sign=((chosenBits>>k)&1)?1:-1;
        MassInt u=sumX[k]-sign*g.ax, v=sumY[k]-sign*g.by;
        out[3]+=.5*(opposite(u+g.ax,v+g.by)+opposite(u-g.ax,v-g.by))/draws;
        out[4]+=.5*(noisyFlip((u+g.ax)*factor,(v+g.by)*factor,filter)
                    +noisyFlip((u-g.ax)*factor,(v-g.by)*factor,filter))/draws;
    }
    return out;
}

// Independent low-dimensional reference used only by --check. Integrate the
// derivative of the bivariate Gaussian CDF, after the substitution r=sin(theta).
double shiftedGaussianFlip(double x,double y,double a,double b,double s) {
    const double h=-x/std::sqrt(a),k=-y/std::sqrt(b);
    const double px=.5*std::erfc(-h*invRoot2),py=.5*std::erfc(-k*invRoot2);
    const double end=std::asin(s/std::sqrt(a*b));
    constexpr int steps=512;
    double sum=0;
    for (int i=0;i<=steps;++i) {
        double t=end*i/steps, sine=std::sin(t),cosine=std::cos(t);
        double integrand=std::exp(-(h*h-2*sine*h*k+k*k)/(2*cosine*cosine));
        sum+=(i==0 || i==steps ? 1 : (i%2 ? 4 : 2))*integrand;
    }
    return px+py-2*px*py-end*sum/(3*steps*pi);
}

void checkSmoothing(Rng& rng) {
    for (int fixture=0;fixture<6;++fixture) {
        std::vector<Mass> masses={{0,11,8},{1,5,9},{2,4,1}};
        for (int i=3;i<10;++i) masses.push_back({i,MassInt(rng()%5),MassInt(1+rng()%4)});
        const double w=40,tau=.12+.07*fixture;
        std::array<double,4> finite{};
        SmoothStats measured=smoothExperiment(masses,w,rng,tau,0,0,&finite);
        double raw=0;
        for (int mask=0;mask<(1<<10);++mask) {
            MassInt x=0,y=0;
            for (int i=0;i<10;++i) {
                int sign=(mask&(1<<i)) ? 1 : -1; x+=sign*masses[i].x; y+=sign*masses[i].y;
            }
            raw+=noisyFlip(x/w,y/w,invRoot2/tau)/(1<<10);
        }
        for(int h=0;h<2;++h) {
            int j=smoothHeads[h],o=smoothBase+h*smoothPerHead;
            double a=tau*tau,b=tau*tau,s=0,hybrid=0;
            for (int i=j;i<10;++i) {
                double x=masses[i].x/w,y=masses[i].y/w;
                a+=x*x; b+=y*y; s+=x*y;
            }
            for(int mask=0;mask<(1<<j);++mask) {
                MassInt x=0,y=0;
                for(int i=0;i<j;++i) {
                    int sign=(mask&(1<<i)) ? 1 : -1; x+=sign*masses[i].x; y+=sign*masses[i].y;
                }
                hybrid+=shiftedGaussianFlip(x/w,y/w,a,b,s)/(1<<j);
            }
            if (std::abs(hybrid-raw)>measured[o+1]+1e-11 || measured[o+1]>measured[o+2]+1e-12)
                throw std::logic_error("enumerated Hermite bound");
        }
        if (std::abs(measured[smoothBase+2*smoothPerHead]-measured[4])>1e-14 ||
            measured[smoothBase+2*smoothPerHead+1]!=0)
            throw std::logic_error("exhausted Gaussian tail");
    }
}

void selfCheck() {
    Rng rng(720301);
    std::vector<Mass> common={{0,2,2},{1,1,0},{2,0,1}}, separate={{0,2,1},{1,1,2}};
    auto a=Probe::colorExperiment(common,3,rng), b=Probe::colorExperiment(separate,3,rng);
    if(std::abs(a[Correlation]-.8)>1e-14 || std::abs(b[Correlation]-.8)>1e-14 ||
       a[Binary]!=0 || b[Binary]!=.5 || a[Decisive]!=1 || a[OneGaussian]!=a[DecisiveGain])
        throw std::logic_error("common vs separate dominant clusters");
    if(std::abs(scalarGaussian(1,-1,1,1)-std::erf(invRoot2))>1e-14 ||
       positiveUpper(0,0,0)!=0 || positiveUpper(0,1,1)!=.5 || positiveUpper(-2,2,4)!=0)
        throw std::logic_error("threshold or tie");
    // Exhaust the tail colors for integer heads, including zeros and saturation.
    const std::array<Mass,4> tail{{{0,2,1},{1,1,3},{2,0,2},{3,1,0}}};
    Tail t; for(const auto& v:tail) addTail(t,v);
    for(int x=-7;x<=7;++x) for(int y=-7;y<=7;++y) {
        int hit=0;
        for(int mask=0;mask<16;++mask) {
            int u=x,v=y;
            for(int i=0;i<4;++i) {
                int sign=(mask&(1<<i))?1:-1; u+=sign*tail[i].x; v+=sign*tail[i].y;
            }
            hit+=opposite(u,v);
        }
        if(hit/16.>headUpper(x,y,t)+1e-14) throw std::logic_error("invalid head bound");
    }
    for(int s:{2,4,6,8,10}) {
        Lattice grid(14,s,false);
        Probe probe(grid);
        Field spins(grid.neighbors.size());
        for(double& v:spins) v=(rng()&1)?1:-1;
        std::vector<int> forest(spins.size(),-1);
        Point p{7*s,7*s,7*s};
        auto first=probe.measure(index(p,grid.side),forest,spins,rng);
        auto dense=grid.smooth(spins,s/2);
        double x=dense[index({14,14,14},28)], y=dense[index({15,14,14},28)];
        if (std::abs(first[SpinXX]-x*x)>1e-13 || std::abs(first[SpinXY]-x*y)>1e-13 ||
            std::abs(first[SpinYY]-y*y)>1e-13 || std::abs(first[VarX]-first[VarY])>1e-12)
            throw std::logic_error("native half-spacing probe");
        std::fill(forest.begin(),forest.end(),0); forest[0]=-int(forest.size());
        std::fill(spins.begin(),spins.end(),1);
        auto joined=probe.measure(index(p,grid.side),forest,spins,rng);
        if (std::abs(joined[Cov]-1)>1e-12 || joined[Binary]!=0 || joined[OneGaussian]!=0 ||
            joined[Bound8]!=0 || joined[OneBound]!=0 || joined[Decisive]!=1)
            throw std::logic_error("fully connected aligned probes");
    }
    checkSmoothing(rng);
    std::cout<<"dominant colors, residual bounds, native probes and 12 enumerated smoothing bounds passed\n";
}
constexpr std::array<const char*,19> fourthNames{
    "var_x","var_y","cov","a_sq","ab","s_sq","x4_sum","xxyy_sum","x4_1","xxyy_1",
    "x4_8","xxyy_8","x4_32","xxyy_32","spin_x2","spin_y2","spin_xy","spin_x4","spin_xxyy"
};

std::array<double,fourthNames.size()> fourthExperiment(std::vector<Mass>& masses,double w,MassInt sx,MassInt sy) {
    const auto shape=rankMasses(masses);
    const double scale=w*w,a=shape.A/scale,b=shape.B/scale,s=shape.S/scale;
    std::array<double,fourthNames.size()> out{a,b,s,a*a,a*b,s*s};
    double x4=0,xxyy=0;
    constexpr std::array<int,3> heads{1,8,32};
    for (int i=0;i<int(masses.size());++i) {
        const double x=masses[i].x/w,y=masses[i].y/w;
        x4+=(x*x)*(x*x); xxyy+=(x*x)*(y*y);
        for (int j=0;j<3;++j) if (i+1==std::min(heads[j],int(masses.size()))) {
            out[8+2*j]=x4; out[9+2*j]=xxyy;
        }
    }
    out[6]=x4; out[7]=xxyy;
    const double x=sx/w,y=sy/w;
    out[14]=x*x; out[15]=y*y; out[16]=x*y; out[17]=(x*x)*(x*x); out[18]=(x*x)*(y*y);
    return out;
}

void checkFourth() {
    std::vector<Mass> m{{0,5,2},{1,2,5},{2,1,0},{3,0,1}};
    const auto r=fourthExperiment(m,8,0,0);
    double pure=0,mixed=0;
    for(int mask=0;mask<16;++mask) {
        double x=0,y=0;
        for(int i=0;i<4;++i) {
            int sign=(mask&(1<<i))?1:-1;
            x+=sign*m[i].x/8.; y+=sign*m[i].y/8.;
        }
        pure+=x*x*x*x/16; mixed+=x*x*y*y/16;
    }
    if(std::abs(pure-(3*r[3]-2*r[6]))>1e-13 || std::abs(mixed-(r[4]+2*r[5]-2*r[7]))>1e-13 ||
       r[8]>r[6] || r[9]>r[7] || r[10]!=r[6] || r[11]!=r[7])
        throw std::logic_error("conditional fourth moments or ranked head");
}

template<size_t N,class Readout>
void runPanel(const std::string& boundary,int s,int cold,uint64_t seed,int perQuarter,
              const std::array<const char*,N>& fields,Readout read) {
    Lattice grid(14,s,boundary=="torus");
    Rng seeds(seed);
    Chain chain(grid,seeds(),cold,0.221654626);
    Rng bonds(seeds()),colors(seeds());
    if (s==10) { chain.multicluster(160); chain.update(20000); }
    else if (s==8) { chain.multicluster(128); chain.update(16000); }
    else if (grid.side>42) { chain.multicluster(96); chain.update(12000); }
    else chain.update(16000);
    std::vector<int> forest; Probe probe(grid);
    struct Spot {Point offset; int index;};
    std::vector<Spot> spots;
    for(int z:{-2,0,2}) for(int y:{-2,0,2}) for(int x:{-2,0,2}) {
        Point p={grid.side/2+s*x,grid.side/2+s*y,grid.side/2+s*z};
        spots.push_back({{x,y,z},index(p,grid.side)});
    }
    std::cout<<"quarter,x,y,z,graphs,global2_sum";
    for(const char* name:fields) std::cout<<','<<name;
    std::cout<<'\n'<<std::setprecision(17);
    for(int quarter=0;quarter<4;++quarter) {
        std::vector<std::array<double,N>> sum(spots.size());
        double global=0;
        for(int record=0;record<perQuarter;++record) {
            chain.update(s==10?24:16);
            chain.sampleBonds(forest,bonds);
            double mean=std::accumulate(chain.spins.begin(),chain.spins.end(),0.)/chain.spins.size();
            global+=mean*mean;
            for(size_t j=0;j<spots.size();++j) {
                auto v=read(probe,spots[j].index,forest,chain.spins,colors);
                for(size_t h=0;h<N;++h) sum[j][h]+=v[h];
            }
        }
        for(size_t j=0;j<spots.size();++j) {
            auto p=spots[j].offset;
            std::cout<<quarter<<','<<p[0]<<','<<p[1]<<','<<p[2]<<','<<perQuarter<<','<<global;
            for(double v:sum[j]) std::cout<<','<<v;
            std::cout<<'\n';
        }
    }
}
} // namespace

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--check") { selfCheck(); checkFourth(); return 0; }
    const bool certificate=argc==6 && std::string(argv[5])=="certificate";
    const bool fourth=argc==6 && std::string(argv[5])=="fourth";
    const bool smooth=argc==6 && std::string(argv[5])=="smooth";
    if (argc!=5 && !smooth && !certificate && !fourth) throw std::invalid_argument("fk-angle free|torus SPACING SEED COLD [smooth|certificate|fourth]");
    std::string boundary=argv[1]; int s=std::stoi(argv[2]),cold=std::stoi(argv[4]);
    const bool allowed=(certificate || fourth) ? (boundary=="free" && (s==8 || s==10)) :
                       (smooth ? (boundary=="free" && (s==4 || s==6 || s==8)) : (s==2 || s==4 || s==6));
    if ((boundary!="free" && boundary!="torus") || !allowed || (cold!=0 && cold!=1)) throw std::invalid_argument("invalid setting");
    uint64_t seed=std::stoull(argv[3]);
    if (fourth) {
        runPanel(boundary,s,cold,seed,48,fourthNames,[](Probe& p,int site,auto& forest,const Field& spins,Rng&) {
            return p.observe(site,forest,spins,fourthExperiment);
        });
    } else if (certificate) {
        double tau=.16/std::sqrt(s);
        std::array<const char*,smoothNames.size()+4> labels{};
        std::copy(smoothNames.begin(),smoothNames.end(),labels.begin());
        const std::array<const char*,4> extra{"finite_1","finite_8","finite_32","finite_128"};
        std::copy(extra.begin(),extra.end(),labels.end()-4);
        runPanel(boundary,s,cold,seed,48,labels,[tau](Probe& p,int site,auto& forest,const Field& spins,Rng& rng) {
            return p.observe(site,forest,spins,[&](auto& m,double w,MassInt sx,MassInt sy) {
                std::array<double,4> finite{};
                auto base=smoothExperiment(m,w,rng,tau,sx,sy,&finite);
                std::array<double,smoothNames.size()+4> out{};
                std::copy(base.begin(),base.end(),out.begin());
                std::copy(finite.begin(),finite.end(),out.end()-4);
                return out;
            });
        });
    } else if (smooth) {
        double tau=.16/std::sqrt(s);
        runPanel(boundary,s,cold,seed,48,smoothNames,[tau](Probe& p,int site,auto& forest,const Field& spins,Rng& rng) {
            return p.observe(site,forest,spins,[&](auto& m,double w,MassInt sx,MassInt sy) {
                return smoothExperiment(m,w,rng,tau,sx,sy);
            });
        });
    } else runPanel(boundary,s,cold,seed,64,names,[](Probe& p,int site,auto& forest,const Field& spins,Rng& rng) {
        return p.measure(site,forest,spins,rng);
    });
    return 0;
}
