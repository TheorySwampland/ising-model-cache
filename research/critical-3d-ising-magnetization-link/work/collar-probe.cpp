#include "collar.hpp"

#include <iomanip>
#include <iostream>
#include <numeric>

struct Counts {
    long long trials=0, base=0, inner=0, outer=0, half=0, whole=0;
    long long hitHalf=0, hitWhole=0, sumHalf=0, sumWhole=0, roughHalf=0, roughWhole=0;
    long long relaxedHalf=0, relaxedInner=0, coreLink=0;
    void add(const CollarWindow::Result& r) {
        const auto& n=r.image[0]; const auto& p=r.image[1];
        auto small=[&](int a,int b) { return std::min(n[a][b],p[a][b]); };
        int b=small(2,2), i=small(1,2), o=small(2,3), h=small(1,3), w=small(0,4);
        if (w<0 || w>h || h>std::min(i,o) || std::max(i,o)>b) throw std::logic_error("invalid persistence ranks");
        ++trials; base+=b; inner+=i; outer+=o; half+=h; whole+=w;
        hitHalf+=h>0; hitWhole+=w>0;
        sumHalf+=n[1][3]+p[1][3]; sumWhole+=n[0][4]+p[0][4];
        roughHalf+=r.roughHalf; roughWhole+=r.roughFull;
        relaxedHalf+=std::min(r.relaxedHalf[0],r.relaxedHalf[1]);
        relaxedInner+=std::min(r.relaxedInner[0],r.relaxedInner[1]);
        coreLink+=r.coreRank>0;
    }
    void print() const {
        for (auto n:{trials,base,inner,outer,half,whole,hitHalf,hitWhole,sumHalf,sumWhole,roughHalf,roughWhole})
            std::cout<<','<<n;
    }
};

struct LocalPairs {
    long long n=0;
    std::array<long long,2> zeros{};
    std::array<std::array<long long,3>,2> flips{};
    double variance=0;
    std::array<double,3> product{};

    void add(const Field& a,const Field& b,int side) {
        n+=2*a.size();
        const int stride[3]={1,side,side*side};
        for (int z=0;z<side;++z) for (int y=0;y<side;++y) for (int x=0;x<side;++x) {
            const int k=x+side*(y+side*z);
            const Point p{x,y,z};
            const double left[]={a[k],b[k],a[k]+b[k],a[k]-b[k]};
            variance+=a[k]*a[k]+b[k]*b[k];
            for (int i=0;i<4;++i) zeros[i/2]+=left[i]==0;
            for (int axis=0;axis<3;++axis) {
                const int j=k+stride[axis]*(p[axis]+1==side ? 1-side : 1);
                product[axis]+=a[k]*a[j]+b[k]*b[j];
                const double right[]={a[j],b[j],a[j]+b[j],a[j]-b[j]};
                for (int i=0;i<4;++i) flips[i/2][axis]+=(left[i]>0 && right[i]<0) || (left[i]<0 && right[i]>0);
            }
        }
    }
    void print(int law) const {
        std::cout<<','<<n<<','<<zeros[law]<<','<<variance;
        for (auto v:product) std::cout<<','<<v;
        for (auto v:flips[law]) std::cout<<','<<v;
    }
};

int classify(bool detail) {
    CollarWindow collar; CollarWindow::Fine fine;
    std::string values;
    while (std::getline(std::cin,values)) {
        if (values.size()!=fine.size()) throw std::invalid_argument("expected 21-cube");
        for (size_t k=0;k<fine.size();++k) {
            char c=values[k];
            if(c!='+' && c!='-' && c!='.') throw std::invalid_argument("unknown sign");
            fine[k]=c=='+'?1:(c=='-'?-1:0);
        }
        auto r=collar.measure(fine,detail);
        for(const auto& mat:r.image) for(int b=0;b<5;++b) for(int a=0;a<=b;++a)
            std::cout<<mat[a][b]<<',';
        std::cout<<r.roughHalf<<','<<r.roughFull;
        if (detail) std::cout<<','<<r.relaxedHalf[0]<<','<<r.relaxedHalf[1]<<','<<r.relaxedInner[0]<<','<<r.relaxedInner[1]<<','<<r.coreRank;
        std::cout<<'\n';
    }
    return 0;
}

int main(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="--classify") return classify(false);
    if(argc==2 && std::string(argv[1])=="--classify-detail") return classify(true);
    const bool detail=argc==12 && std::string(argv[11])=="detail";
    if(argc!=11 && !detail) throw std::invalid_argument("collar-probe MODEL M S SEED COLD SW WOLFF RECORDS SKIP PLACEMENTS [detail]");
    const std::string model=argv[1];
    const int m=std::stoi(argv[2]),s=std::stoi(argv[3]),cold=std::stoi(argv[5]);
    const int sweeps=std::stoi(argv[6]),warm=std::stoi(argv[7]),records=std::stoi(argv[8]),skip=std::stoi(argv[9]),places=std::stoi(argv[10]);
    if ((model!="ising" && model!="gaussian") || m<12 || s<2 || s>8 || s%2 || (cold!=0 && cold!=1) ||
        sweeps<0 || warm<0 || records<4 || records%4 || skip<1 || places<1) throw std::invalid_argument("invalid parameters");
    Rng rng(std::stoull(argv[4]));
    Lattice grid(m,s);
    Chain first(grid,rng(),cold,0.221654626),second(grid,rng(),cold,0.221654626);
    Rng shifts(rng());
    if(model=="ising") {
        for(auto* chain:{&first,&second}) { chain->multicluster(sweeps); chain->update(warm); }
    }
    std::uniform_int_distribution<int> shift(0,m-1),rotate(0,2);
    CollarWindow collar;
    std::array<CollarWindow::Fine,4> fine;
    std::cout<<"quarter,law,m2_sum,global2_sum,trials,base,inner,outer,half,whole,hit_half,hit_whole,sum_half,sum_whole,rough_half,rough_whole";
    if (detail) std::cout<<",relaxed_half,relaxed_inner,core_link,local_n,local_zero,local_var,cov_x,cov_y,cov_z,flip_x,flip_y,flip_z";
    std::cout<<'\n'<<std::setprecision(16);
    for(int quarter=0;quarter<4;++quarter) {
        Counts counts[2];
        LocalPairs local;
        double moment=0,global2=0;
        for(int t=0;t<records/4;++t) {
            Field a=first.read(model,skip,s/2), b=second.read(model,skip,s/2);
            if (detail) local.add(a,b,2*m);
            double squares=0;
            for(size_t k=0;k<a.size();++k) squares+=a[k]*a[k]+b[k]*b[k];
            moment+=squares/(2*a.size());
            for (auto* chain:{&first,&second}) {
                double mag=std::accumulate(chain->spins.begin(),chain->spins.end(),0.0)/chain->spins.size();
                global2+=mag*mag/2;
            }
            for(int placement=0;placement<places;++placement) {
                Point origin{2*shift(shifts),2*shift(shifts),2*shift(shifts)};
                int rot=rotate(shifts);
                for(int z=0;z<collar.fineSide;++z) for(int y=0;y<collar.fineSide;++y) for(int x=0;x<collar.fineSide;++x) {
                    Point p=origin;
                    p[rot]+=x-2; p[(rot+1)%3]+=y-2; p[(rot+2)%3]+=z-2;
                    const int j=collar.fineIndex(x,y,z), k=index(p,2*m);
                    const double values[]={a[k],b[k],a[k]+b[k],a[k]-b[k]};
                    for(int h=0;h<4;++h) fine[h][j]=(values[h]>0)-(values[h]<0);
                }
                for(int h=0;h<4;++h) counts[h/2].add(collar.measure(fine[h],detail));
            }
        }
        for(int law=0;law<2;++law) {
            std::cout<<quarter<<','<<(law?"mix":"raw")<<','<<moment<<','<<global2;
            counts[law].print();
            if (detail) {
                auto& c=counts[law];
                std::cout<<','<<c.relaxedHalf<<','<<c.relaxedInner<<','<<c.coreLink;
                local.print(law);
            }
            std::cout<<'\n';
        }
    }
    return 0;
}
