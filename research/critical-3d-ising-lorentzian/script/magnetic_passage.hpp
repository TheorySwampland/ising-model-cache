// Disjoint magnetic paths with conflicts only at a designated set of common sites.
#pragma once
#include "magnetic_separator.hpp"

class PassageGraph {
    std::vector<std::vector<int>> neighbors;
    std::vector<std::pair<int,int>> edges;
    int shared,start,end;
public:
    // selected[v] identifies a shared site in both graphs, or is -1 for an uncharged vertex.
    PassageGraph(const std::vector<std::pair<int,int>>& topology,const std::vector<int>& selected,
                 int count,int a,int b):shared(count) {
        DSU free(static_cast<int>(selected.size()));
        for (auto [u,v]:topology) if (selected[u]<0 && selected[v]<0) free.join(u,v);
        int vertices=count;
        std::vector<int> hub(selected.size(),-1);
        auto label=[&](int v) {
            if (selected[v]>=0) return selected[v];
            int root=free.root(v);
            if (hub[root]<0) hub[root]=vertices++;
            return hub[root];
        };
        start=label(a);end=label(b);
        for (auto [u,v]:topology) if (selected[u]>=0 || selected[v]>=0) {
            int x=label(u),y=label(v);
            if (x!=y) edges.emplace_back(std::min(x,y),std::max(x,y));
        }
        std::sort(edges.begin(),edges.end());edges.erase(std::unique(edges.begin(),edges.end()),edges.end());
        neighbors.resize(vertices);
        for (auto [x,y]:edges) {neighbors[x].push_back(y);neighbors[y].push_back(x);}
    }
    bool free_path() const {return start==end && start>=shared;}
    bool path(const std::vector<int>& owner,int color,std::vector<int>& sites) const {
        sites.clear();
        auto allowed=[&](int v){return v>=shared || owner[v]<0 || owner[v]==color;};
        if (!allowed(start) || !allowed(end)) return false;
        std::vector<int> parent(neighbors.size(),-1),queue{start};parent[start]=start;
        for (size_t j=0;j<queue.size() && parent[end]<0;++j) {
            int v=queue[j];
            for (int u:neighbors[v]) if (parent[u]<0 && allowed(u)) {parent[u]=v;queue.push_back(u);}
        }
        if (parent[end]<0) return false;
        for (int v=end;;v=parent[v]) {
            if (v<shared) sites.push_back(v);
            if (v==start) break;
        }
        return true;
    }
    struct Clauses {std::vector<int> required;std::vector<std::pair<int,int>> pairs;};
    Clauses clauses() const {
        Clauses result;
        if (free_path()) return result;
        MagneticSeparatorGraph graph(static_cast<int>(neighbors.size()),edges,start,end);
        std::vector<unsigned char> required(shared);
        for (int v:graph.required_sites()) if (v<shared) {required[v]=1;result.required.push_back(v);}
        for (int u=0;u<shared;++u) if (!required[u])
            for (int v:graph.required_without(u)) if (v<shared && u<v && !required[v])
                result.pairs.emplace_back(u,v);
        return result;
    }
};

struct PassageResult {bool singleton=false,binary=false,forced=false; uint64_t searches=0;};

class DisjointPassage {
    const PassageGraph& red;
    const PassageGraph& blue;
    int shared;
    std::vector<std::vector<int>> implies,reverse;
    std::vector<int> owner,trail,units;
    uint64_t searches=0;
    void imply(int from,int to) {implies[from].push_back(to);reverse[to].push_back(from);}
    void add(const PassageGraph::Clauses& clauses,int color) {
        for (int v:clauses.required) {
            int literal=2*v+color;
            imply(literal^1,literal);units.push_back(literal);
        }
        for (auto [i,j]:clauses.pairs) {
            int x=2*i+color,y=2*j+color;
            imply(x^1,y);imply(y^1,x);
        }
    }
    // Kosaraju components give both a contradiction test and a first assignment to try.
    bool binary_assignment(std::vector<int>& proposal) const {
        int n=2*shared;
        std::vector<unsigned char> seen(n);
        std::vector<int> order,next(n),stack,component(n,-1);
        for (int root=0;root<n;++root) if (!seen[root]) {
            stack={root};seen[root]=1;
            while (!stack.empty()) {
                int x=stack.back();
                if (next[x]==static_cast<int>(implies[x].size())) {order.push_back(x);stack.pop_back();continue;}
                int y=implies[x][next[x]++];
                if (!seen[y]) {seen[y]=1;stack.push_back(y);}
            }
        }
        int id=0;
        for (auto it=order.rbegin();it!=order.rend();++it) if (component[*it]<0) {
            stack={*it};component[*it]=id;
            while (!stack.empty()) {
                int x=stack.back();stack.pop_back();
                for (int y:reverse[x]) if (component[y]<0) {component[y]=id;stack.push_back(y);}
            }
            ++id;
        }
        proposal.resize(shared);
        for (int i=0;i<shared;++i) {
            if (component[2*i]==component[2*i+1]) return false;
            proposal[i]=component[2*i+1]>component[2*i];
        }
        return true;
    }
    bool take(int literal) {
        std::vector<int> stack{literal};
        while (!stack.empty()) {
            int l=stack.back();stack.pop_back();int v=l/2,c=l%2;
            if (owner[v]>=0) {if (owner[v]!=c) return false;continue;}
            owner[v]=c;trail.push_back(v);
            for (int y:implies[l]) stack.push_back(y);
        }
        return true;
    }
    bool feasible() {
        ++searches;
        std::vector<int> rp,bp,other;
        if (!red.path(owner,1,rp) || !blue.path(owner,0,bp)) return false;
        auto choice=owner;
        for (int v:rp) choice[v]=1;
        if (blue.path(choice,0,other)) return true;
        choice=owner;
        for (int v:bp) choice[v]=0;
        if (red.path(choice,1,other)) return true;
        for (int v:rp) if (choice[v]==0) {
            if (owner[v]>=0) throw std::logic_error("conflict at a fixed passage site");
            for (int color:{0,1}) {
                size_t checkpoint=trail.size();
                if (take(2*v+color) && feasible()) return true;
                while (trail.size()>checkpoint) {owner[trail.back()]=-1;trail.pop_back();}
            }
            return false;
        }
        throw std::logic_error("no conflict on two proposed routes");
    }
public:
    DisjointPassage(const PassageGraph& r,const PassageGraph& b,int count):red(r),blue(b),shared(count),
        implies(2*count),reverse(2*count),owner(count,-1) {}
    PassageResult solve() {
        PassageResult result;
        if (!shared || red.free_path() || blue.free_path()) return result;
        auto r=red.clauses(),b=blue.clauses();
        std::vector<unsigned char> required(shared);
        for (int v:r.required) required[v]=1;
        for (int v:b.required) if (required[v]) {result.singleton=result.binary=result.forced=true;return result;}
        add(r,1);add(b,0);
        std::vector<int> proposal,path;
        if (!binary_assignment(proposal)) {result.binary=result.forced=true;return result;}
        if (red.path(proposal,1,path) && blue.path(proposal,0,path)) return result;
        for (int l:units) if (!take(l)) throw std::logic_error("inconsistent unit implications");
        result.forced=!feasible();result.searches=searches;
        return result;
    }
};
