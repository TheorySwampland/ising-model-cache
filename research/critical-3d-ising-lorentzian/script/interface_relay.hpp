// Common odd boundary subsets carried by a source in each of two independent projected currents.
#pragma once
#include "interface_parity.hpp"
#include <set>

namespace magnetic_labels {
struct Export {
    std::vector<int> wire_site;
    int wire_source=-1,groups=0;
    std::vector<Bits> site;
    Bits source;
};

inline Export export_to_sites(const ContactProjection& g,const std::vector<unsigned char>& odd) {
    int m=static_cast<int>(g.edges.size()),n=g.vertices;
    DSU wires(n+m);std::vector<std::vector<int>> ports(n);
    for (int e=0;e<m;++e) if (odd[e]) {
        auto [u,v]=g.edges[e];
        for (int x:{u,v}) {
            if (g.solid[x]) wires.join(x,n+e); else ports[x].push_back(n+e);
        }
    }
    for (const auto& p:ports) if (p.size()==2) wires.join(p[0],p[1]);
    Export out;std::vector<int> id(n+m,-1);
    auto compact=[&](int v) {
        int root=wires.root(v);if (id[root]<0) id[root]=out.groups++;return id[root];
    };
    for (int v=0;v<g.sites;++v) out.wire_site.push_back(compact(v));
    out.wire_source=compact(g.a);int b=compact(g.b);
    std::vector<std::vector<int>> rows;
    for (const auto& p:ports) if (p.size()>2) {
        if (p.size()%2) throw std::logic_error("unmarked hub with odd total charge");
        rows.emplace_back();for (int e:p) rows.back().push_back(compact(e));
    }
    Equations equations(out.groups);
    for (const auto& r:rows) {Bits row=blank(out.groups);for (int e:r) flip(row,e);equations.insert(std::move(row));}
    auto signature=[&](int v) {Bits row=blank(out.groups);flip(row,v);return equations.residue(std::move(row));};
    for (int v:out.wire_site) out.site.push_back(signature(v));
    out.source=signature(out.wire_source);
    if (out.source!=signature(b) || leading(out.source)<0) throw std::logic_error("lost magnetic endpoints in the parity quotient");
    return out;
}

struct Relay {bool single=false,triple=false,forced=false,wired=false;int rank=0;};
inline Relay relay(const Export& red,const Export& blue) {
    int count=static_cast<int>(red.site.size());
    if (static_cast<int>(blue.site.size())!=count) throw std::logic_error("misaligned shared sites");
    Relay q;DSU wires(red.groups+blue.groups);
    auto join=[](const Bits& r,const Bits& b){Bits row=r;row.insert(row.end(),b.begin(),b.end());return row;};
    Bits target=join(red.source,blue.source);Equations basis(static_cast<int>(64*target.size()));
    std::set<Bits> signatures;
    for (int j=0;j<count;++j) {
        wires.join(red.wire_site[j],red.groups+blue.wire_site[j]);
        auto s=join(red.site[j],blue.site[j]);q.single|=s==target;
        if (signatures.insert(s).second) basis.insert(std::move(s));
    }
    q.rank=static_cast<int>(basis.checkpoint());q.wired=wires.root(red.wire_source)==wires.root(red.groups+blue.wire_source);
    q.forced=basis.spans(target);q.triple=q.single;
    if (q.forced && !q.single) {
        for (auto x=signatures.begin();x!=signatures.end() && !q.triple;++x) {
            Bits needed=target;add(needed,*x);
            for (auto y=std::next(x);y!=signatures.end();++y) {
                Bits test=needed;add(test,*y);if (signatures.count(test)) {q.triple=true;break;}
            }
        }
    }
    if ((q.triple || q.wired) && !q.forced) throw std::logic_error("missing a source transfer");
    return q;
}
} // namespace magnetic_labels
