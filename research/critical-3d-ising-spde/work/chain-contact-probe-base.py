"""Every rooted component and common visit in the physical free 2 x 2 x 3 box."""
import argparse
import csv
import gzip
import io
import itertools
from decimal import Decimal, localcontext
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
PREFIX = "chain-contact-probe-base"
N = 12
FULL = (1 << N) - 1
MIDDLE = 0xF0
CASES = {"long": ((0, 8), (3, 11)), "short": ((0, 4), (7, 11))}
KINDS = ("odd", "integer", "integer_vacuum")
E = [(v, v + d) for v in range(N) for d in (1, 2, 4)
     if (d == 1 and v % 2 == 0) or (d == 2 and v % 4 < 2) or (d == 4 and v < 8)]
Z = Decimal(0)
O = Decimal(1)


def vmask(vertices):
    return sum(1 << x for x in vertices)


def path(u, v):
    def up(x):
        mask = 0
        while x:
            d = 1 if x % 2 else (2 if x % 4 else 4)
            mask ^= 1 << E.index((x-d, x))
            x -= d
        return mask
    return up(u) ^ up(v)


def cycles():
    basis = [path(u, v) ^ (1 << i) for i, (u, v) in enumerate(E) if path(u, v) != 1 << i]
    assert len(basis) == 9
    all_cycles = [0]
    for q in basis:
        all_cycles += [q ^ k for k in all_cycles]
    return all_cycles


def zeta(values, supersets=False):
    ans = values.copy()
    for k in range(N):
        flag = 1 << k
        for i in range(1 << N):
            if not i & flag:
                if supersets:
                    ans[i] += ans[i | flag]
                else:
                    ans[i | flag] += ans[i]
    return ans


def inverse_superset(values):
    ans = values.copy()
    for k in range(N):
        flag = 1 << k
        for i in range(1 << N):
            if not i & flag:
                ans[i] -= ans[i | flag]
    return ans


def subpolynomial(source, cycle_bank, u):
    bins = [Z] * (1 << N)
    vp = [vmask(e) for e in E]
    route = 0 if not source else path(*source)
    powers = [u**k for k in range(len(E)+1)]
    for cycle in cycle_bank:
        mask = cycle ^ route
        support = 0
        for k, p in enumerate(vp):
            if mask & (1 << k):
                support |= p
        bins[support] += powers[mask.bit_count()]
    return zeta(bins)


def component_law(part, anchors):
    """W(K) is the connected weight on K; the complement carries all its own restricted sources."""
    conn = [Z] * (1 << N)
    out = [Z] * (1 << N)
    for S in range(1 << N):
        if S & anchors != anchors or not part[S]:
            continue
        value = part[S]
        available = S ^ anchors
        other = available
        while other:
            K = S ^ other
            if conn[K] and part[other]:
                value -= conn[K] * part[other]
            other = (other-1) & available
        conn[S] = value
        out[S] = value * part[FULL ^ S] / part[FULL]
    return out


def physical_law(sectors, edges_in, cosh, kind, marked):
    # An extra independent vacuum is attached to *each* marked source when requested.
    layers = list(marked)
    if kind == "integer_vacuum":
        layers += [()] * len(marked)
    sources = [vmask(x) for x in layers]
    powers = [cosh**(k*len(layers)) for k in range(len(E)+1)]
    part = []
    for S, ne in enumerate(edges_in):
        w = O if kind == "odd" else powers[ne]
        for t in sources:
            local = t & S
            if local and local != t:
                w = Z
                break
            w *= sectors[local][S]
        part.append(w)
    return component_law(part, vmask(marked[0]))


def spin_correlations(phase, sources):
    """Direct all-spin sum with integer energy/character counts, independent of subgraph recursion."""
    products = {t: [0]*(len(E)+1) for t in sources}
    for a in range(1 << N):
        disagree = sum(((a>>x)^(a>>y)) & 1 for x,y in E)
        for t, counters in products.items():
            counters[disagree] += (-1)**((t & a).bit_count())
    boltzmann = [phase**(len(E)-2*k) for k in range(len(E)+1)]
    sums = {t: sum(n*w for n,w in zip(hist, boltzmann)) for t,hist in products.items()}
    return {t:x/sums[0] for t,x in sums.items()}


def intersections(a, b):
    av, bv = zeta(a, True), zeta(b, True)
    joint = [x*y for x,y in zip(av,bv)]
    return av,bv,joint,inverse_superset(joint)


def restricted(law,W):
    marg = {k: Z for k in range(1 << N) if k & W == k}
    for k,p in enumerate(law):
        marg[k&W] += p
    return marg


def statistic(dist):
    hit = 1-dist[0]
    mean = sum(k.bit_count()*p for k,p in dist.items())
    sq = sum(k.bit_count()**2*p for k,p in dist.items())
    return dict(hit=hit, first=mean, second=sq, paley=mean**2/sq,
                mean_on_hit=mean/hit, pair_count=(sq-mean)/2)


def decimal_text(x):
    if isinstance(x,Decimal):
        # Structurally impossible atoms can have a tiny signed cancellation remainder.
        return "0" if abs(x)<Decimal("1e-54") else format(x,".43g")
    return x


def save(tag,rows):
    compressed = tag.endswith(".gz")
    path = OUT / (PREFIX+"."+tag)
    s = io.StringIO()
    wr = csv.DictWriter(s,fieldnames=rows[0].keys(),lineterminator="\n")
    wr.writeheader()
    for row in rows:
        wr.writerow({k:decimal_text(v) for k,v in row.items()})
    if compressed:
        path.write_bytes(gzip.compress(s.getvalue().encode(),compresslevel=6,mtime=0))
    else:
        path.write_text(s.getvalue())


def compute(precision):
    q = Decimal("0.221654626")
    exp = q.exp()
    cosh = (exp+1/exp)/2
    u = (exp-1/exp)/(exp+1/exp)
    cb = cycles()
    edges_in = [sum(S & vmask(e) == vmask(e) for e in E) for S in range(1 << N)]
    sources = [(),*(t for pair in CASES.values() for t in pair)]
    sectors = {vmask(t):subpolynomial(t,cb,u) for t in sources}
    spin_sources = set(sectors)
    spin_sources.update((1<<x)^(1<<y) for x in range(N) for y in range(N))
    spin_sources.update(vmask(a+b) for a,b in CASES.values())
    G = spin_correlations(exp, spin_sources)
    aggregate=[]; visits=[]; windows=[]; roots=[]; checks=[]; strict=[]
    for label,(a,b) in CASES.items():
        aa,bb=vmask(a),vmask(b)
        g4=G[aa^bb]
        gram=G[aa]*G[bb]
        crossed=sum(G[(1<<a[0])^(1<<b[k])]*G[(1<<a[1])^(1<<b[1-k])] for k in (0,1))
        switching=(gram+crossed-g4)/(2*gram)
        for kind in KINDS:
            A,B=(physical_law(sectors,edges_in,cosh,kind,[t]) for t in (a,b))
            full=physical_law(sectors,edges_in,cosh,kind,[a,b])
            union_connection=sum(x for k,x in enumerate(full) if (k & bb) == bb)
            av,bv,prod,common=intersections(A,B)
            W=restricted(common,MIDDLE);all_masks=dict(enumerate(common))
            window=statistic(W);everywhere=statistic(all_masks)
            mA,mB=restricted(A,MIDDLE),restricted(B,MIDDLE)
            aggregates=dict(case=label,kind=kind,G_A=G[aa],G_B=G[bb],G_four=g4,
                window_a_hit=1-mA[0],window_b_hit=1-mB[0],**{"window_"+k:v for k,v in window.items()},
                **{"box_"+k:v for k,v in everywhere.items()},combined_support_connect=union_connection,
                combined_surplus=union_connection-everywhere["hit"])
            aggregate.append(aggregates)
            core=MIDDLE & ~(aa|bb)
            trim=statistic(restricted(common,core))
            strict.append(dict(case=label,kind=kind,vertex_mask=core,
                vertices=",".join(str(i) for i in range(N) if core & (1<<i)),
                a_hit=1-restricted(A,core)[0],b_hit=1-restricted(B,core)[0],**trim))
            for size in (1,2):
                for S in itertools.combinations(range(N),size):
                    bits=vmask(S);i=S[0];j=S[-1]
                    visits.append(dict(case=label,kind=kind,order=size,i=i,j=j,in_middle=int(bits&MIDDLE==bits),
                              a=av[bits],b=bv[bits],both=prod[bits]))
            for k in W:
                windows.append(dict(case=label,kind=kind,mask_middle=k>>4,N=k.bit_count(),
                                    a_mask=mA[k],b_mask=mB[k],common_mask=W[k],both_visit_all=prod[k]))
            for k in range(1 << N):
                roots.append(dict(case=label,kind=kind,vertices=k,a=A[k],b=B[k],common_exact=common[k],
                                  both_visit_all=prod[k],combined_root=full[k]))
            errors=dict(
                spin_HT_abs=max(abs(G[t]-sectors[t][FULL]/sectors[0][FULL]) for t in (aa,bb)),
                mass_abs=max(abs(sum(d)-1) for d in (A,B,full,common)),
                minimal_atom=min(min(d) for d in (A,B,full,common)),
                expected_common_abs=abs(window["first"]-sum(prod[1<<i] for i in (4,5,6,7))),
                second_common_abs=abs(window["second"]-sum(prod[(1<<i)|(1<<j)] for i in (4,5,6,7) for j in (4,5,6,7))))
            if kind=="integer":
                errors["switching_abs"]=abs(union_connection-switching)
            if kind=="integer_vacuum":
                errors["one_visit_switch_abs"]=max(abs(v[1<<i]-G[(1<<s[0])^(1<<i)]*G[(1<<s[1])^(1<<i)]/G[vmask(s)])
                                                   for s,v in ((a,av),(b,bv)) for i in range(N))
            for test,val in errors.items():
                assert (abs(val) if test!="minimal_atom" else -val)<Decimal(10)**(-precision+8),(label,kind,test,val)
                checks.append(dict(case=label,kind=kind,test=test,absolute_error=str(val)))
    return dict(summary=aggregate,strict=strict,visits=visits,window=windows,roots=roots,checks=checks)


def main():
    assert len(E)==20
    p=argparse.ArgumentParser()
    p.add_argument("--precision",type=int,default=76)
    p.add_argument("--rounding-check",action="store_true",
                   help="compare with the printed 43-significant-digit tables instead of replacing them")
    args=p.parse_args()
    with localcontext() as ctx:
        ctx.prec=args.precision
        data=compute(ctx.prec)
        if args.rounding_check:
            errors=[]
            for name in ("summary","strict","visits","window","roots"):
                path=OUT/(PREFIX+"."+name+".csv"+(".gz" if name=="roots" else ""))
                with (gzip.open(path,"rt") if name=="roots" else path.open()) as stream:
                    old=list(csv.DictReader(stream))
                assert len(old)==len(data[name])
                err=max(abs(Decimal(b[k])-x) for b,row in zip(old,data[name]) for k,x in row.items() if isinstance(x,Decimal))
                assert err<Decimal("1e-40"),(name,err)
                errors.append(dict(table=name,decimal_working_precision=ctx.prec,max_abs_error_vs_printed=str(err)))
            save("rounding.csv",errors)
            return
        for name,rows in data.items():
            save(name+".csv"+(".gz" if name=="roots" else ""),rows)
        for r in data["summary"]:
            print(r["case"],r["kind"],*(format(r[k],".11f") for k in ("window_hit","window_first","window_second","box_hit","combined_support_connect")))
if __name__=="__main__":
    main()
