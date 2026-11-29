#pragma once
// Positive unit charges on the actual vertex set. The angular kernel is Euclidean.
#include "../../critical-3d-ising-current-numerics/work/fk.hpp"
#include <array>

struct ChargeReading {
    double uniform, tree, upper, lower, diagonal, support;
};

class NativeCharge {
    struct Node {
        std::array<int,8> child;
        int level, site = -1;
        double cost = 0, flow = 0, conductance = 0;
        explicit Node(int depth) : level(depth) { child.fill(-1); }
    };
    const Lattice& grid;
    int depth = 0;
    std::vector<double> radial, increment;

    double kernel(Point a, Point b) const {
        int x=a.x-b.x, y=a.y-b.y, z=a.z-b.z;
        return radial[x*x+y*y+z*z];
    }

    std::vector<double> tree_charge(const std::vector<Point>& points) const {
        std::vector<Node> nodes;
        nodes.emplace_back(depth);
        for (int i=0; i<static_cast<int>(points.size()); ++i) {
            Point p=points[i];
            int x=p.x+grid.half, y=p.y+grid.half, z=p.z+grid.half;
            int node=0;
            for (int j=depth-1; j>=0; --j) {
                int octant=4*((x>>j)&1)+2*((y>>j)&1)+((z>>j)&1);
                int next=nodes[node].child[octant];
                if (next < 0) {
                    next=static_cast<int>(nodes.size());
                    nodes[node].child[octant]=next;
                    nodes.emplace_back(j);
                }
                node=next;
            }
            nodes[node].site=i;
        }
        for (int i=static_cast<int>(nodes.size())-1; i>=0; --i) {
            Node& n=nodes[i];
            for (int c : n.child) if (c>=0) n.conductance+=1/nodes[c].cost;
            n.cost=increment[n.level]+(n.conductance>0 ? 1/n.conductance : 0);
        }
        std::vector<double> mu(points.size());
        nodes.front().flow=1;
        double objective=0;
        for (auto& n : nodes) {
            objective+=increment[n.level]*n.flow*n.flow;
            if (n.site>=0) mu[n.site]=n.flow;
            for (int c : n.child) if (c>=0) nodes[c].flow=n.flow/(nodes[c].cost*n.conductance);
        }
        if (std::abs(objective-nodes.front().cost)>1e-9*objective ||
            std::abs(std::accumulate(mu.begin(),mu.end(),0.0)-1)>1e-10)
            throw std::logic_error("inconsistent dyadic flow");
        return mu;
    }
public:
    NativeCharge(const Lattice& g, int radius, double exponent) : grid(g) {
        while ((1<<depth)<grid.n) ++depth;
        auto weight=[=](double r2){return std::pow(radius/std::sqrt(1+r2),exponent);};
        int diameter=2*grid.half;
        radial.resize(3*diameter*diameter+1);
        for (size_t i=0;i<radial.size();++i) radial[i]=weight(i);
        increment.push_back(weight(0)-weight(1));
        for (int j=1;j<=depth;++j) {
            double side=1<<j;
            increment.push_back(weight(side*side/4)-weight(side*side));
        }
        double root_side=1<<depth;
        increment.back()+=weight(root_side*root_side);
    }

    ChargeReading measure(const std::vector<int>& sites) const {
        std::vector<Point> points;
        for (int v : sites) points.push_back(grid.point[v]);
        int n=static_cast<int>(points.size());
        auto mu=tree_charge(points);
        std::vector<double> potential(n);
        double uniform=n*radial[0];
        for (int i=0;i<n;++i) {
            potential[i]+=radial[0]*mu[i];
            for (int j=0;j<i;++j) {
                double k=kernel(points[i],points[j]);
                uniform+=2*k;
                potential[i]+=k*mu[j];
                potential[j]+=k*mu[i];
            }
        }
        uniform/=double(n)*n;
        auto energy=[&](){return std::inner_product(mu.begin(),mu.end(),potential.begin(),0.0);};
        double tree=energy(), current=tree;
        for (int iter=0;iter<12*n;++iter) {
            int low=0, high=-1;
            for (int i=0;i<n;++i) {
                if (potential[i]<potential[low]) low=i;
                if (mu[i]>0 && (high<0 || potential[i]>potential[high])) high=i;
            }
            if (potential[low]>=.9975*current || low==high) break;
            double delta=potential[high]-potential[low];
            double norm=2*(radial[0]-kernel(points[low],points[high]));
            double step=std::min(mu[high],delta/norm);
            mu[high]-=step;
            mu[low]+=step;
            for (int i=0;i<n;++i)
                potential[i]+=step*(kernel(points[i],points[low])-kernel(points[i],points[high]));
            current+=step*(step*norm-2*delta);
        }
        // Recompute both sides of the certificate from the final weights.
        for (int i=0;i<n;++i) {
            potential[i]=0;
            for (int j=0;j<n;++j) potential[i]+=kernel(points[i],points[j])*mu[j];
        }
        current=energy();
        double minimum=*std::min_element(potential.begin(),potential.end());
        double lower=minimum*minimum/current;
        double diagonal=radial[0]*std::inner_product(mu.begin(),mu.end(),mu.begin(),0.0);
        int support=static_cast<int>(std::count_if(mu.begin(),mu.end(),[](double x){return x>0;}));
        if (lower>std::min(uniform,current)*(1+1e-9) || current>tree*(1+1e-9))
            throw std::logic_error("inconsistent spatial energy certificate");
        return {uniform,tree,current,lower,diagonal,double(support)/n};
    }
};
