// Possible source-component labels under unknown internal pairings of even boundary ports.
#pragma once
#include "contact_projection.hpp"

namespace magnetic_labels {
using Bits=std::vector<uint64_t>;
inline Bits blank(int n) {return Bits((n+63)/64);}
inline void flip(Bits& a,int j) {a[j/64]^=uint64_t(1)<<(j%64);}
inline bool bit(const Bits& a,int j) {return (a[j/64]>>(j%64))&1;}
inline void add(Bits& a,const Bits& b) {for (size_t j=0;j<a.size();++j) a[j]^=b[j];}
inline bool dot(const Bits& a,const Bits& b) {
    uint64_t parity=0;for (size_t j=0;j<a.size();++j) parity^=a[j]&b[j];
    return __builtin_parityll(parity);
}
inline int leading(const Bits& a) {
    for (size_t j=0;j<a.size();++j) if (a[j]) return static_cast<int>(64*j)+__builtin_ctzll(a[j]);
    return -1;
}

class Equations {
    int width;
    std::vector<Bits> rows;
    std::vector<unsigned char> rhs;
    std::vector<int> pivots;
public:
    explicit Equations(int n):width(n),rows(n),rhs(n) {}
    // Add one binary equation. A contradiction leaves the existing system unchanged.
    bool insert(Bits row,bool value=false) {
        while (true) {
            int j=leading(row);if (j<0) return !value;
            if (rows[j].empty()) {rows[j]=std::move(row);rhs[j]=value;pivots.push_back(j);return true;}
            add(row,rows[j]);value^=rhs[j];
        }
    }
    size_t checkpoint() const {return pivots.size();}
    void restore(size_t k) {
        while (pivots.size()>k) {int j=pivots.back();pivots.pop_back();rows[j].clear();rhs[j]=0;}
    }
    Bits solution(int free=-1) const {
        Bits v=blank(width);if (free>=0) flip(v,free);
        for (int j=width-1;j>=0;--j) if (!rows[j].empty() && dot(rows[j],v)!=bool(rhs[j])) flip(v,j);
        return v;
    }
    std::vector<Bits> kernel() const {
        std::vector<Bits> out;
        for (int j=0;j<width;++j) if (rows[j].empty()) out.push_back(solution(j));
        return out;
    }
    std::vector<Bits> basis() const {
        std::vector<Bits> out;for (int j:pivots) out.push_back(rows[j]);return out;
    }
    Bits residue(Bits v) const {
        for (int j=0;j<width;++j) if (!rows[j].empty() && bit(v,j)) add(v,rows[j]);
        return v;
    }
    bool spans(Bits v) const {
        for (int j=leading(v);j>=0;j=leading(v)) {
            if (rows[j].empty()) return false;
            add(v,rows[j]);
        }
        return true;
    }
};

struct LabelCode {std::vector<unsigned char> active;std::vector<Bits> modes;};

inline LabelCode possible_labels(const ContactProjection& g,const std::vector<unsigned char>& odd) {
    int m=static_cast<int>(g.edges.size());DSU whole(g.vertices),wires(m);
    std::vector<std::vector<int>> incident(g.vertices);
    for (int e=0;e<m;++e) if (odd[e]) {
        auto [u,v]=g.edges[e];whole.join(u,v);incident[u].push_back(e);incident[v].push_back(e);
    }
    int root=whole.root(g.a);
    if (root!=whole.root(g.b)) throw std::logic_error("source parity in separate components");
    for (int v=0;v<g.vertices;++v) if (whole.root(v)==root && (g.solid[v] || incident[v].size()==2)) {
        for (size_t j=1;j<incident[v].size();++j) wires.join(incident[v][0],incident[v][j]);
    }
    std::vector<int> id(m,-1);int groups=0;
    for (int e=0;e<m;++e) if (odd[e] && whole.root(g.edges[e].first)==root) {
        int p=wires.root(e);if (id[p]<0) id[p]=groups++;id[e]=id[p];
    }
    Equations eq(groups);
    for (int v=0;v<g.vertices;++v) if (whole.root(v)==root) {
        if (v==g.a || v==g.b) {Bits row=blank(groups);flip(row,id[incident[v].at(0)]);eq.insert(std::move(row));}
        if (!g.solid[v] && incident[v].size()>=4) {
            Bits row=blank(groups);for (int e:incident[v]) flip(row,id[e]);eq.insert(std::move(row));
        }
    }
    LabelCode code;code.active.resize(g.sites);Equations image(g.sites);
    for (int v=0;v<g.sites;++v) code.active[v]=whole.root(v)==root;
    for (const auto& direction:eq.kernel()) {
        Bits row=blank(g.sites);
        for (int v=0;v<g.sites;++v) if (code.active[v] && bit(direction,id[incident[v][0]])) flip(row,v);
        image.insert(std::move(row));
    }
    code.modes=image.basis();return code;
}

inline std::vector<Bits> restricted_basis(const LabelCode& code,const std::vector<int>& sites) {
    Equations eq(static_cast<int>(sites.size()));
    for (const auto& mode:code.modes) {
        Bits row=blank(static_cast<int>(sites.size()));
        for (int j=0;j<static_cast<int>(sites.size());++j) if (bit(mode,sites[j])) flip(row,j);
        eq.insert(std::move(row));
    }
    return eq.basis();
}

class Paint {
    std::vector<Bits> columns;
public:
    Equations eq;
    Paint(const std::vector<Bits>& modes,int sites):columns(sites,blank(static_cast<int>(modes.size()))),
        eq(static_cast<int>(modes.size())) {
        for (int j=0;j<static_cast<int>(modes.size());++j) for (int v=0;v<sites;++v)
            if (bit(modes[j],v)) flip(columns[v],j);
    }
    bool leave_empty(int v) {return eq.insert(columns[v],true);}
    bool required(int v) const {return leading(columns[v])<0;}
    // A feasible marked set, with a maximal set of unmarked sites chosen by a deterministic order.
    std::vector<int> small_marked_set() {
        size_t before=eq.checkpoint();
        std::vector<int> marked;
        for (int v=0;v<static_cast<int>(columns.size());++v) if (!leave_empty(v)) marked.push_back(v);
        eq.restore(before);return marked;
    }
    bool can_avoid(const std::vector<int>& marked) {
        size_t before=eq.checkpoint();bool ok=true;
        for (int v:marked) if (!leave_empty(v)) {ok=false;break;}
        eq.restore(before);return ok;
    }
};

inline bool disjoint_paint(Paint& red,Paint& blue,uint64_t& calls) {
    ++calls;auto r=red.small_marked_set();if (blue.can_avoid(r)) return true;
    auto b=blue.small_marked_set();if (red.can_avoid(b)) return true;
    for (int v:r) if (std::binary_search(b.begin(),b.end(),v)) {
        for (Paint* color:{&red,&blue}) {
            size_t before=color->eq.checkpoint();
            bool possible=color->leave_empty(v) && disjoint_paint(red,blue,calls);
            color->eq.restore(before);if (possible) return true;
        }
        return false;
    }
    throw std::logic_error("two disjoint candidate interface labels were rejected");
}

struct Test {int sites=0,red_rank=0,blue_rank=0;bool single=false,odd=false,forced=false;uint64_t searches=0;};
inline Test contact(const LabelCode& r,const LabelCode& b) {
    Test result;std::vector<int> sites;
    for (int j=0;j<static_cast<int>(r.active.size());++j) if (r.active[j] && b.active[j]) sites.push_back(j);
    int n=result.sites=static_cast<int>(sites.size());if (!n) return result;
    auto red=restricted_basis(r,sites),blue=restricted_basis(b,sites);
    result.red_rank=static_cast<int>(red.size());result.blue_rank=static_cast<int>(blue.size());
    Paint rp(red,n),bp(blue,n);Bits ones=blank(n);
    for (int v=0;v<n;++v) {
        flip(ones,v);
        if (rp.required(v) && bp.required(v)) {result.single=result.odd=result.forced=true;return result;}
    }
    Equations products(n);
    for (const auto& row:red) products.insert(row);
    for (const auto& row:blue) products.insert(row);
    for (const auto& x:red) for (const auto& y:blue) {
        Bits row=x;for (size_t j=0;j<row.size();++j) row[j]&=y[j];products.insert(std::move(row));
    }
    result.odd=!products.spans(ones);
    result.forced=result.odd || !disjoint_paint(rp,bp,result.searches);
    return result;
}
} // namespace magnetic_labels
