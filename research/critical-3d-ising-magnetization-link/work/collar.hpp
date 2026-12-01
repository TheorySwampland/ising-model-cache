#pragma once

#include "window-link.hpp"

#include <stdexcept>

// Five nested coarse complexes per sign: erosion by one and half a spacing,
// the original, then dilation by half and one. Offsets use actual block probes.
class CollarWindow {
public:
    static constexpr int side = WindowLink::side, fineSide = 2*(side-1)+5;
    static constexpr int levels = 5, sites = WindowLink::sites, edges = WindowLink::edges;
    using Fine = std::array<int8_t,fineSide*fineSide*fineSide>;
    using Images = std::array<std::array<int,levels>,levels>;
    struct Result {
        std::array<Images,2> image{};
        std::array<int,2> relaxedHalf{}, relaxedInner{};
        int coreRank = 0;
        int roughHalf = 0, roughFull = 0;
    };
    static constexpr int fineIndex(int x,int y,int z) { return x+fineSide*(y+fineSide*z); }

    CollarWindow() {
        for (int z=-2; z<=2; ++z) for (int y=-2; y<=2; ++y) for (int x=-2; x<=2; ++x) {
            const int length=std::abs(x)+std::abs(y)+std::abs(z);
            if (length==1 || length==2) shell[length-1].push_back(fineIndex(x,y,z));
        }
    }

    Result measure(const Fine& fine, bool detail = false) {
        Result result;
        for (int z=0; z<side; ++z) for (int y=0; y<side; ++y) for (int x=0; x<side; ++x) {
            const int v=WindowLink::site({x,y,z}), k=fineIndex(2*x+2,2*y+2,2*z+2);
            int8_t low=fine[k], high=fine[k];
            layer[2][v]=low;
            for (int i=0; i<2; ++i) {
                for (int offset:shell[i]) {
                    low=std::min(low,fine[k+offset]);
                    high=std::max(high,fine[k+offset]);
                }
                layer[1-i][v]=low;
                layer[3+i][v]=high;
                if (low<0 && high>0) (i==0 ? result.roughHalf : result.roughFull)++;
            }
        }
        for (auto& birth:born) birth.fill(levels);
        for (int stage=0; stage<levels; ++stage) {
            const auto& labels=geometry.eligibleEdges(layer[stage]);
            for (int e=0; e<edges; ++e) {
                if (labels[e]>0) born[1][e]=std::min(born[1][e],stage);
                else if (labels[e]<0) born[0][e]=std::min(born[0][e],levels-1-stage);
            }
        }
        for (int color=0; color<2; ++color) result.image[color]=persistent(born[color]);
        if (detail) {
            WindowLink::Signs cores;
            for (int v=0; v<sites; ++v) cores[v]=layer[1][v]>0 ? 1 : (layer[3][v]<0 ? -1 : 0);
            result.coreRank=geometry.measure(cores).rank;
            for (int color=0; color<2; ++color) {
                auto inherited=born[color];
                const int sign=color ? 1 : -1;
                const auto& mask=layer[color ? 1 : 3];
                for (int e=0; e<edges; ++e) if (inherited[e]==2) {
                    const auto [u,v]=geometry.ends(e);
                    if (mask[u]==sign && mask[v]==sign) inherited[e]=1;
                }
                auto ranks=persistent(inherited);
                result.relaxedHalf[color]=ranks[1][3]; result.relaxedInner[color]=ranks[1][2];
                if (result.coreRank>result.image[color][1][3] || ranks[1][3]<result.image[color][1][3])
                    throw std::logic_error("inconsistent collar inclusion");
            }
        }
        return result;
    }

private:
    static constexpr int maxCycles=edges-sites+1, words=(maxCycles+63)/64;
    using Row=std::array<uint64_t,words>;
    WindowLink geometry;
    std::array<std::vector<int>,2> shell;
    std::array<WindowLink::Signs,levels> layer;
    std::array<std::array<int,edges>,2> born;
    std::array<Row,maxCycles> basis;
    std::array<bool,maxCycles> used;
    std::array<std::vector<int>,levels> faceStage;

    struct Forest {
        std::array<int,sites> parent;
        Forest() { parent.fill(-1); }
        int root(int v) {
            while (parent[v]>=0) {
                const int p=parent[v];
                if (parent[p]>=0) parent[v]=parent[p];
                v=parent[v];
            }
            return v;
        }
        bool join(int u,int v) {
            u=root(u); v=root(v);
            if (u==v) return false;
            if (parent[u]>parent[v]) std::swap(u,v);
            parent[u]+=parent[v]; parent[v]=u;
            return true;
        }
    };

    int reduce(Row& row,int lastWord) {
        for (int w=lastWord; w>=0; --w) while (row[w]) {
            const int pivot=64*w+63-__builtin_clzll(row[w]);
            if (!used[pivot]) {
                used[pivot]=true;
                std::copy_n(row.begin(),w+1,basis[pivot].begin());
                return pivot;
            }
            for (int i=0; i<=w; ++i) row[i]^=basis[pivot][i];
        }
        return -1;
    }

    Images persistent(const std::array<int,edges>& birth) {
        Forest forest;
        std::array<int,edges> chord;
        chord.fill(-1);
        std::array<int,levels> cycles{}, killed{};
        std::array<int,maxCycles> chordStage;
        int count=0;
        // Extending each earlier spanning forest makes its cycles the initial
        // coordinate subspace in the final list of chords.
        for (int stage=0; stage<levels; ++stage) {
            for (int e=0; e<edges; ++e) if (birth[e]==stage) {
                const auto [u,v]=geometry.ends(e);
                if (!forest.join(u,v)) {
                    chord[e]=count;
                    chordStage[count++]=stage;
                }
            }
            cycles[stage]=count;
            faceStage[stage].clear();
        }
        for (size_t f=0; f<geometry.faceCount(); ++f) {
            int grade=0;
            for (int e:geometry.faceEdges(f)) grade=std::max(grade,birth[e]);
            if (grade<levels) faceStage[grade].push_back(int(f));
        }
        std::fill_n(used.begin(),count,false);
        Images result{};
        for (int stage=0; stage<levels; ++stage) {
            for (int f:faceStage[stage]) {
                Row row{};
                int last=-1;
                for (int e:geometry.faceEdges(f)) if (chord[e]>=0) {
                    const int k=chord[e];
                    row[k/64]^=uint64_t{1}<<(k%64);
                    last=std::max(last,k/64);
                }
                int pivot=reduce(row,last);
                if (pivot>=0) ++killed[chordStage[pivot]];
            }
            int boundaries=0;
            for (int from=0; from<=stage; ++from) {
                boundaries+=killed[from];
                result[from][stage]=cycles[from]-boundaries;
            }
        }
        return result;
    }
};
