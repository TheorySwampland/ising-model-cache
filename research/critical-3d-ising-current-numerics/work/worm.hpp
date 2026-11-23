#pragma once
#include "fk.hpp"

// Rooted auxiliary worm at a fixed pair of Ising sources.
// At a closed tick the physical parity is exactly the desired one.
struct WormSampler {
    const Lattice& g;
    const int a,c;
    double t;
    RNG rng;
    std::uniform_int_distribution<int> vertex, direction{0,5};
    std::vector<unsigned char> odd;
    int tail=0,head=0;
    long long ticks=0;
    WormSampler(const Lattice& lattice,double beta,int aa,int cc,uint64_t seed)
        :g(lattice),a(aa),c(cc),t(std::tanh(beta)),rng(seed),
         vertex(0,(int)g.point.size()-1),odd(g.edge.size()){
        // Warm vacuum geometry plus a parity-correct path; not a stationary initialization.
        FKSampler background(g,beta,seed^0xD8E61C7FBCB15831ULL);
        for(int i=0;i<64;i++) background.sweep();
        odd=background.parity(a,a).odd;
        int q=a;
        auto move=[&](int d) {
            int e=g.adj[q][d];
            if(e<0) throw std::runtime_error("initial path exits box");
            odd[e]^=1;q=g.edge[e].a^g.edge[e].b^q;
        };
        auto x=g.point[a],z=g.point[c];
        // Initialize independent chains with transverse detours of opposite signs.
        int y_detour=(rng.bit()?1:-1)*std::max(1,std::abs(z.z-x.z)/4);
        while(g.point[q].y!=y_detour) move(g.point[q].y<y_detour?2:3);
        while(g.point[q].z!=z.z) move(g.point[q].z<z.z?4:5);
        while(g.point[q].x!=z.x) move(g.point[q].x<z.x?0:1);
        while(g.point[q].y!=z.y) move(g.point[q].y<z.y?2:3);
        if(q!=c) throw std::runtime_error("initial parity path missed endpoint");
        tail=head=vertex(rng.rng);
    }
    void step(){
        ++ticks;
        if(rng.bit()){
            if(tail==head) tail=head=vertex(rng.rng);
            return;
        }
        int e=g.adj[head][direction(rng.rng)];
        if(e>=0&&(odd[e]||rng.unit()<t)){
            odd[e]^=1;
            head=g.edge[e].a^g.edge[e].b^head;
        }
    }
    void warm(int volume_ticks){
        const long long n=1LL*volume_ticks*(long long)g.point.size();
        for(long long i=0;i<n;i++) step();
    }
    // Count every time tick at which the worm is closed, not distinct arrivals.
    void next_trace(int gap){
        for(int closed=0;closed<gap;){
            step(); if(head==tail) ++closed;
        }
    }
};
