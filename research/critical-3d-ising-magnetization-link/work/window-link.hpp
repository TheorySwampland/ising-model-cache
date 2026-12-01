#pragma once

#include "block-sample.hpp"

#include <algorithm>
#include <array>
#include <cstdint>
#include <vector>

// All cycles live in this open cube in R^3, including windows extracted across a torus seam.
class WindowLink {
public:
    static constexpr int side = 9;
    static constexpr int sites = side * side * side;
    static constexpr int edges = 3 * (side - 1) * side * side;
    static constexpr int minimumSpan = 7;
    using Signs = std::array<int8_t,sites>;

    struct Result {
        int positive, negative, rank;
        int positiveTunnels = -1, negativeTunnels = -1;
        bool eligible() const { return positive && negative; }
    };

    static int site(Point p) { return p[0] + side * (p[1] + side * p[2]); }

    WindowLink() {
        for (auto& row : neighbors) row.fill(-1);
        for (int z = 0; z < side; ++z) for (int y = 0; y < side; ++y) for (int x = 0; x < side; ++x) {
            Point p{x,y,z};
            coordinates[site(p)] = p;
            for (int axis = 0; axis < 3; ++axis) if (p[axis]+1 < side) {
                Point q = p;
                ++q[axis];
                const int e = edgeCount++;
                endpoints[e] = {site(p),site(q)};
                neighbors[site(p)][2*axis+1] = e;
                neighbors[site(q)][2*axis] = e;
            }
        }
        // Project to xy after moving the target by (+1/4,+1/4,+1/4).
        // Only a source overcrossing contributes to mod-two linking.
        for (int v = 0; v < sites; ++v) for (int axis = 0; axis < 2; ++axis) {
            int e = neighbors[v][2*axis+1];
            Point q = coordinates[v];
            if (e < 0 || q[1-axis] == 0) continue;
            --q[1-axis];
            for (int h = 0; h < coordinates[v][2]; ++h) {
                q[2] = h;
                const int target = neighbors[site(q)][2*(1-axis)+1];
                crossed[e].push_back(target);
            }
        }
        for (int v = 0; v < sites; ++v) for (int normal = 0; normal < 3; ++normal) {
            Point p = coordinates[v];
            const int a = (normal+1)%3, b = (normal+2)%3;
            if (p[a]+1 == side || p[b]+1 == side) continue;
            Point alongA = p, alongB = p, below = p;
            ++alongA[a]; ++alongB[b]; --below[normal];
            auto cell = [](Point q) { return q[0]+cellSide*(q[1]+cellSide*q[2]); };
            faces.push_back({{neighbors[v][2*a+1], neighbors[v][2*b+1],
                              neighbors[site(alongA)][2*b+1], neighbors[site(alongB)][2*a+1]},
                             p[normal] == 0 ? outside : cell(below),
                             p[normal] == side-1 ? outside : cell(p)});
        }
    }

    Result measure(const Signs& signs, bool countTunnels = false) {
        blocks(signs,countTunnels);
        Result out{int(chords[1].size()),int(chords[0].size()),0};
        if (out.eligible()) {
            const int smaller = out.positive < out.negative ? 1 : 0;
            out.rank = pairingRank(chords[smaller],chords[1-smaller]);
            if (countTunnels) fillFaces(out);
        }
        return out;
    }

    const std::array<int8_t,edges>& eligibleEdges(const Signs& signs) {
        blocks(signs,true);
        return keptEdge;
    }

    const std::array<int,2>& ends(int e) const { return endpoints[e]; }
    size_t faceCount() const { return faces.size(); }
    const std::array<int,4>& faceEdges(size_t i) const { return faces[i].boundary; }

private:
    void blocks(const Signs& signs, bool countTunnels) {
        keepFaces = countTunnels;
        if (keepFaces) keptEdge.fill(0);
        discovery.fill(-1);
        parentEdge.fill(-1);
        order.clear();
        stack.clear();
        for (auto& part : chords) part.clear();
        for (int v = 0; v < sites; ++v)
            if (signs[v] && discovery[v] < 0) visit(v, signs);
    }

    using Word = uint64_t;
    int edgeCount = 0;
    std::array<Point,sites> coordinates;
    std::array<std::array<int,6>,sites> neighbors;
    std::array<std::array<int,2>,edges> endpoints;
    std::array<std::vector<int>,edges> crossed;
    std::array<int,sites> discovery, low, parentEdge, parent;
    std::vector<int> order, stack;
    std::array<std::vector<int>,2> chords;
    std::array<Word,sites> marks, prefix;
    std::array<Word,edges> members, over;
    std::vector<Word> columns;
    std::vector<int> pivots;
    static constexpr int cellSide = side-1, outside = cellSide*cellSide*cellSide;
    struct Face { std::array<int,4> boundary; int before, after; };
    std::vector<Face> faces;
    bool keepFaces = false;
    std::array<int8_t,edges> keptEdge;

    struct Complement {
        std::array<int,outside+1> parent;
        int components = outside+1;
        Complement() { parent.fill(-1); }
        int root(int v) {
            while (parent[v] >= 0) {
                int p = parent[v];
                if (parent[p] >= 0) parent[v] = parent[p];
                v = parent[v];
            }
            return v;
        }
        void join(int u, int v) {
            u = root(u); v = root(v);
            if (u == v) return;
            if (parent[u] > parent[v]) std::swap(u,v);
            parent[u] += parent[v]; parent[v] = u; --components;
        }
    };

    void fillFaces(Result& result) const {
        Complement complement[2];
        int filled[2]{};
        for (const auto& face : faces) {
            int label = keptEdge[face.boundary[0]];
            if (label) for (int e : face.boundary) if (keptEdge[e] != label) { label = 0; break; }
            for (int i = 0; i < 2; ++i) {
                if (label == (i ? 1 : -1)) ++filled[i];
                else complement[i].join(face.before,face.after);
            }
        }
        // A 2-cycle bounds a union of enclosed voxels. The dimension of the
        // face-boundary image is F minus the number of bounded complement components.
        result.positiveTunnels = result.positive-filled[1]+complement[1].components-1;
        result.negativeTunnels = result.negative-filled[0]+complement[0].components-1;
    }

    int other(int e, int v) const { return endpoints[e][0] ^ endpoints[e][1] ^ v; }

    void visit(int v, const Signs& signs) {
        discovery[v] = low[v] = int(order.size());
        order.push_back(v);
        for (int e : neighbors[v]) {
            if (e < 0 || e == parentEdge[v]) continue;
            const int w = other(e,v);
            if (signs[w] != signs[v]) continue;
            if (discovery[w] == -1) {
                stack.push_back(e);
                parent[w] = v;
                parentEdge[w] = e;
                visit(w,signs);
                low[v] = std::min(low[v],low[w]);
                if (low[w] >= discovery[v]) finishBlock(e,signs[v]);
            } else if (discovery[w] < discovery[v]) {
                stack.push_back(e);
                low[v] = std::min(low[v],discovery[w]);
            }
        }
    }

    void finishBlock(int first, int sign) {
        auto& kept = chords[sign > 0];
        if (stack.back() == first) { // A bridge cannot carry a cycle.
            stack.pop_back();
            return;
        }
        const auto previous = kept.size();
        Point lo{side,side,side}, hi{-1,-1,-1};
        size_t begin = stack.size();
        int e;
        do {
            e = stack[--begin];
            auto [u,v] = endpoints[e];
            for (int axis = 0; axis < 3; ++axis) {
                lo[axis] = std::min(lo[axis],coordinates[u][axis]);
                hi[axis] = std::max(hi[axis],coordinates[v][axis]);
            }
            if (parentEdge[u] != e && parentEdge[v] != e) kept.push_back(e);
        } while (e != first);
        if (std::max({hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]}) < minimumSpan)
            kept.resize(previous);
        else if (keepFaces)
            for (size_t i = begin; i < stack.size(); ++i) keptEdge[stack[i]] = int8_t(sign);
        stack.resize(begin);
    }

    int pairingRank(const std::vector<int>& source, const std::vector<int>& target) {
        const int size = int(source.size());
        const int words = (size+63)/64;
        columns.resize(target.size()*words);
        for (int group = 0; group < words; ++group) {
            marks.fill(0);
            members.fill(0);
            over.fill(0);
            // A chord plus its tree path is one fundamental cycle. Propagate all
            // chord endpoints up the DFS tree, 64 independent parities at a time.
            for (int i = 64*group; i < std::min(size,64*(group+1)); ++i) {
                const Word bit = Word{1} << (i%64);
                const int e = source[i];
                members[e] = bit;
                for (int v : endpoints[e]) marks[v] ^= bit;
            }
            for (auto it = order.rbegin(); it != order.rend(); ++it) {
                int v = *it;
                if (parentEdge[v] < 0) continue;
                members[parentEdge[v]] = marks[v];
                marks[parent[v]] ^= marks[v];
            }
            for (int e = 0; e < edges; ++e) if (members[e])
                for (int f : crossed[e]) over[f] ^= members[e];
            for (int v : order)
                prefix[v] = parentEdge[v] < 0 ? 0 : prefix[parent[v]] ^ over[parentEdge[v]];
            for (size_t j = 0; j < target.size(); ++j) {
                int e = target[j];
                auto [u,v] = endpoints[e];
                columns[j*words+group] = prefix[u] ^ prefix[v] ^ over[e];
            }
        }
        pivots.assign(size,-1);
        int rank = 0;
        for (int j = 0; j < int(target.size()); ++j) {
            Word* col = columns.data()+j*words;
            for (int w = 0; w < words; ++w) {
                while (col[w]) {
                    const int pivot = 64*w + __builtin_ctzll(col[w]);
                    const int k = pivots[pivot];
                    if (k < 0) { pivots[pivot] = j; ++rank; break; }
                    const Word* basis = columns.data()+k*words;
                    for (int i = w; i < words; ++i) col[i] ^= basis[i];
                }
                if (col[w]) break; // Stored this column at its new pivot.
            }
            if (rank == size) break;
        }
        return rank;
    }
};
