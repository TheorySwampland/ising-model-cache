"""Exact degree-bucket certificates and transfer for the free 3D Ising boxes."""
import argparse
import csv
import itertools
import math
import subprocess
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

D = 10**15
U = 641908664851163
SMALL = [(2, 2, 2), (2, 2, 3), (2, 2, 4), (2, 2, 5), (2, 2, 6),
         (2, 3, 3), (2, 3, 4), (3, 3, 3)]
BETA = Fraction(221654626, 10**9)


def prove_weight_interval():
    term = s = Fraction(1)
    for k in range(1, 33):
        term *= -2 * BETA / k
        s += term
    assert Fraction(U, D) < s + term * (-2 * BETA / 33) < s < Fraction(U + 1, D)


def write_table(path, rows):
    with path.open("w", newline="") as stream:
        out = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def outward(value, upward):
    if not value:
        return 0
    return math.nextafter(float(value), math.inf if upward else -math.inf)


def native_rows(executable, raw):
    lines = []
    for x, y, z in SMALL:
        sensors = ["all"] if z == 2 else ["all", "waist", "caps"]
        if (x, y, z) == (3, 3, 3):
            sensors += ["skin", "core"]
        for sensor in sensors:
            lines += subprocess.check_output(
                [str(executable), str(x), str(y), str(z), sensor], text=True).splitlines()
    raw.write_text("\n".join(lines) + "\n")


def small_results(raw, record="S"):
    rows = []
    for line in raw.read_text().splitlines():
        tag, box, obs, *fields = line.split(",")
        if tag != record:
            continue
        (edges, sites, nullity, states, bins, amb_bins, amb_states, max_count, mass,
         amb, amb_central, amb_m, m2, m4, low, high, c2, c4, low_c, high_c, a, b) = map(int, fields)
        weight = 1 << 74
        eps = Fraction(1)
        for q in range(1, edges + 1):
            weight = weight * U // D
            eps = max(eps, Fraction(1 << 74, weight) * Fraction(U + 1, D)**q)
        var = Fraction(m4, mass) - Fraction(m2, mass)**2
        var_c = Fraction(c4, mass) - Fraction(c2, mass)**2
        lower, upper = Fraction(low, mass) / eps, Fraction(high, mass) * eps
        rows.append(dict(box=box, observed=obs, sites=sites, parity_nullity=nullity,
            states=states, buckets=bins, ambiguous_buckets=amb_bins, ambiguous_states=amb_states,
            max_fiber=max_count, p_amb=float(Fraction(amb, mass)),
            p_waist_amb=float(Fraction(amb_central, mass)), p_M2_amb=float(Fraction(amb_m, mass)),
            M2_mmse_lo=outward(lower,False), M2_mmse_hi=outward(upper,True),
            normalized_M2_mmse=float((lower+upper)/(2*Fraction(m2,mass)**2)),
            M2_risk_fraction=float((lower + upper) / (2 * var)),
            waist_M2_risk_fraction=float(Fraction(low_c + high_c, 2 * mass) / var_c),
            weight_ratio_error=float(eps - 1), witness_a=a, witness_b=b))
    return rows


def parity_results(raw, integer_rows):
    info={}
    for line in raw.read_text().splitlines():
        tag,box,obs,*f=line.split(',')
        if tag=='I':
            mass,map_i,map_p=map(int,f[:3])
            info[box,obs]=(float(Fraction(mass-map_i,mass)),float(Fraction(mass-map_p,mass)),
                           float(f[3]),float(f[4]))
    parity_rows=small_results(raw,"P")
    assert len(parity_rows)==len(integer_rows)==len(info)
    rows=[]
    for base,one in zip(integer_rows,parity_rows,strict=True):
        assert (base['box'],base['observed'],base['states'])==(one['box'],one['observed'],one['states'])
        d=one['parity_nullity']
        assert one['max_fiber']==1<<d and one['buckets']*(1<<d)==one['states']
        assert one['M2_mmse_hi']+1e-12>=base['M2_mmse_lo']
        map_i,map_p,h_i,h_p=info[base['box'],base['observed']]
        assert h_i<=h_p+1e-10 and h_p<=d+1e-10 and map_i<=map_p+1e-12
        n=math.prod(map(int,base['box'].split('x')))
        rows.append(dict(box=base['box'],observed=base['observed'],sites=base['sites'],
            parity_rank=n-1-d,parity_fiber_size=1<<d,integer_p_amb=base['p_amb'],
            parity_p_amb=one['p_amb'],integer_p_M2_amb=base['p_M2_amb'],
            parity_p_M2_amb=one['p_M2_amb'],integer_M2_mmse=0.5*(base['M2_mmse_lo']+base['M2_mmse_hi']),
            parity_M2_mmse_lo=one['M2_mmse_lo'],parity_M2_mmse_hi=one['M2_mmse_hi'],
            integer_normalized_M2_mmse=base['normalized_M2_mmse'],parity_normalized_M2_mmse=one['normalized_M2_mmse'],
            parity_M2_risk_fraction=one['M2_risk_fraction'],integer_waist_p_amb=base['p_waist_amb'],
            parity_waist_p_amb=one['p_waist_amb'],integer_waist_M2_risk_fraction=base['waist_M2_risk_fraction'],
            parity_waist_M2_risk_fraction=one['waist_M2_risk_fraction'],integer_MAP_error=map_i,parity_MAP_error=map_p,
            integer_conditional_bits=h_i,parity_conditional_bits=h_p,additional_bits_lost=h_p-h_i))
    return rows


def row_basis(rows, n):
    """Affine GF(2) system, right side in bit n. Return None or a unique coset."""
    rows = list(rows)
    pivots = []
    for j in range(n):
        p = len(pivots)
        k = next((k for k in range(p, len(rows)) if rows[k] >> j & 1), None)
        if k is None:
            continue
        rows[p], rows[k] = rows[k], rows[p]
        for k in range(len(rows)):
            if k != p and rows[k] >> j & 1:
                rows[k] ^= rows[p]
        pivots.append(j)
    if 1 << n in rows:
        return None
    def column(j):
        return sum(1 << v for i, v in enumerate(pivots) if rows[i] >> j & 1)
    return column(n), [(1 << j) | column(j) for j in range(n) if j not in pivots]


def affine_points(particular, basis):
    x = particular
    yield x
    for i in range(1, 1 << len(basis)):
        x ^= basis[(i & -i).bit_length() - 1]
        yield x


def geometry(a, b, length):
    coords = list(itertools.product(range(length), range(b), range(a)))
    nb = []
    lower = [0, 0, 0]
    for i, p in enumerate(coords):
        adj = [k for k, z in enumerate(coords) if sum(abs(x-y) for x,y in zip(p,z)) == 1]
        nb.append(sum(1 << k for k in adj))
        for j, delta in enumerate([1, a, a*b]):
            if i+delta in adj:
                lower[j] |= 1 << i
    return coords, nb, lower


def population(a, b, length):
    """Unreduced exact Z, sum M^2 and sum M^4 for rational U/D; all configurations."""
    n = a*b
    h = [sum(((s >> i) ^ (s >> j)) & 1 for i in range(n) for j in range(i)
             if abs(i//a-j//a)+abs(i%a-j%a) == 1) for s in range(1 << n)]
    e = 2*n-a-b
    intr = [U**k * D**(e-k) for k in h]
    m = [n-2*s.bit_count() for s in range(1 << n)]
    v = [[intr[s]*m[s]**p for s in range(1 << n)] for p in range(5)]
    for _ in range(1, length):
        for layer in v:
            for i in range(n):
                bit = 1 << i
                for s in range(1 << n):
                    if not s & bit:
                        w = s | bit
                        layer[s], layer[w] = D*layer[s]+U*layer[w], U*layer[s]+D*layer[w]
        v = [[intr[s]*sum(math.comb(p,k)*m[s]**(p-k)*v[k][s] for k in range(p+1))
              for s in range(1 << n)] for p in range(5)]
    return tuple(sum(v[k]) for k in (0,2,4))


def slab_pair_moment(mask,cut):
    """Unnormalized partition and A^2 B^2 moment of the nine-site slice transfer."""
    edges=[(i,j) for i in range(9) for j in range(i)
           if abs(i//3-j//3)+abs(i%3-j%3)==1]
    exponents=list(itertools.product(range(3),repeat=2))
    weight_h=[U**h*D**(12-h) for h in range(13)]
    v=None
    for layer in range(4):
        b=mask>>(9*layer)&511
        retained=[(i,j) for i,j in edges if not cut or ((b>>i)^(b>>j))&1==0]
        intr=[weight_h[sum(((s>>i)^(s>>j))&1 for i,j in retained)] for s in range(512)]
        ma=[(511^b).bit_count()-2*(s&(511^b)).bit_count() for s in range(512)]
        mb=[b.bit_count()-2*(s&b).bit_count() for s in range(512)]
        if v is None:
            v=[[intr[s]*ma[s]**i*mb[s]**j for s in range(512)] for i,j in exponents]
            continue
        previous=mask>>(9*(layer-1))&511
        for moment in v:
            for i in range(9):
                bit=1<<i
                opposite=D if cut and (previous^b)&bit else U
                for s in range(512):
                    if not s&bit:
                        t=s|bit
                        moment[s],moment[t]=D*moment[s]+opposite*moment[t],opposite*moment[s]+D*moment[t]
        v=[[intr[s]*sum(math.comb(i,k)*math.comb(j,l)*ma[s]**(i-k)*mb[s]**(j-l)*v[3*k+l][s]
              for k in range(i+1) for l in range(j+1)) for s in range(512)] for i,j in exponents]
    return sum(v[0]),sum(v[8])


def slab_parity_bounds(integer_slab):
    coords,nb,_=geometry(3,3,4)
    n=len(coords); all_mask=(1<<n)-1
    core=sum(1<<i for i,adj in enumerate(nb) if adj.bit_count()==6)
    zz,m2,m4=population(3,3,4)
    var=Fraction(m4,zz)-Fraction(m2,zz)**2
    u=Fraction(U,D)
    ratio=Fraction(U+1,U)**75
    transform=[]
    for rev,flip_y,flip_x,swap in itertools.product(range(2),repeat=4):
        perm=[]
        for z,y,x in coords:
            if swap: x,y=y,x
            if flip_x: x=2-x
            if flip_y: y=2-y
            if rev: z=3-z
            perm.append((z*3+y)*3+x)
        transform.append(perm)
    cache={}
    rows=[]
    for item in integer_slab:
        obs=[i for i,v in enumerate(nb) if item['observed']=='all' or v.bit_count()<6]
        _,basis=row_basis([1]+[nb[i]^((nb[i].bit_count()%2)<<i) for i in obs],n)
        assert len(basis)==item['parity_nullity']
        lower=Fraction(0); upper=Fraction(0); map_floor=Fraction(0)
        for mask in affine_points(0,basis):
            if not mask: continue
            images=[sum(1<<p for i,p in enumerate(perm) if mask>>i&1) for perm in transform]
            rep=min(min(s,all_mask^s) for s in images)
            if rep not in cache:
                m=sum((nb[i]&~rep).bit_count() for i in range(n) if rep>>i&1)
                z0,f0=slab_pair_moment(rep,True)
                z1,f1=slab_pair_moment(rep,False)
                assert z1==zz and f0>0 and f1>0
                # Drop half a power of u in the upper bound when the cut size is odd.
                cache[rep]=(4*u**m*Fraction(f0*f0,z1*f1),
                            4*u**(m//2)*Fraction(f0,z1),
                            u**m*Fraction(z0*z0,4*z1*z1))
            lo,hi,map_lo=cache[rep]
            lower=max(lower,lo); upper+=hi; map_floor=max(map_floor,map_lo)
        upper=min(upper,var)
        rows.append(dict(box=item['box'],observed=item['observed'],parity_fiber_size=1<<len(basis),
            parity_p_amb=1,parity_p_two_core_amb=int(any((mask&core) not in (0,core) for mask in basis)),
            parity_MAP_error_lower=outward(map_floor/ratio,False),
            parity_M2_mmse_lower=outward(lower/ratio,False),parity_M2_mmse_upper=outward(upper*ratio,True),
            parity_normalized_M2_mmse_lower=outward(lower/(Fraction(m2,zz)**2*ratio**3),False),
            parity_normalized_M2_mmse_upper=outward(upper*ratio**3/Fraction(m2,zz)**2,True)))
    return rows


def larger_box(obs_name):
    """Enumerate every compatible nonconstant parity mask on 3x3x4; sort exact readings."""
    a,b,length = 3,3,4
    coords, nb, lower = geometry(a,b,length)
    n = len(coords)
    sites = [i for i,v in enumerate(nb) if obs_name == "all" or v.bit_count()<6]
    observed = sum(1 << i for i in sites)
    waist = sum(1 << i for i,p in enumerate(coords) if p[0] in (1,2))
    core = sum(1 << i for i,v in enumerate(nb) if v.bit_count()==6)
    parity_eq = [1] + [nb[i] ^ ((nb[i].bit_count() % 2) << i) for i in sites]
    initial, parity = row_basis(parity_eq,n)
    candidates = set()
    cut_solutions = 0
    for delta in affine_points(initial,parity):
        if not delta:
            continue
        eq, other = [1], []
        for i in sites:
            cut = nb[i] & (~delta if (delta >> i) & 1 else delta)
            size = cut.bit_count()
            assert size % 2 == 0
            if size==2:
                eq.append(cut | (1 << n))
            elif size:
                other.append((cut,size//2))
        affine = row_basis(eq,n)
        if affine is not None:
            cut_solutions += 1 << len(affine[1])
            for s in affine_points(*affine):
                if all((s & c).bit_count()==h for c,h in other):
                    candidates.add(s)
    bins = defaultdict(list)
    for s in candidates:
        one = two = four = q = 0
        for delta,mask in zip((1,a,a*b),lower):
            d = (s ^ (s >> delta)) & mask
            q += d.bit_count()
            for z in (d,d << delta):
                carry = one & z
                one ^= z
                four ^= two & carry
                two ^= carry
        key = (one & observed,two & observed,four & observed)
        bins[key].append((s,q))
    e = sum(v.bit_count() for v in nb)//2
    weights = [U**i * D**(e-i) for i in range(e+1)]
    mass, m2, m4 = (v//2 for v in population(a,b,length))
    var = Fraction(m4,mass)-Fraction(m2,mass)**2
    counters = Counter()
    buckets = Counter()
    for members in bins.values():
        assert len(members)>1
        sig = tuple(sorted((q,(n-2*s.bit_count())**2,
                            (core.bit_count()-2*(s&core).bit_count())**2) for s,q in members))
        buckets[(sig,len({min(s&waist,(~s)&waist) for s,_ in members})>1,
                 len({min(s&core,(~s)&core) for s,_ in members})>1)] += 1
    for (sig,waist_amb,core_amb),number in buckets.items():
        w = sum(weights[t[0]] for t in sig)
        counters['amb'] += w*number
        counters['waist'] += w*number*waist_amb
        counters['core'] += w*number*core_amb
        for i,key in [(1,'mag'),(2,'pair')]:
            if len({t[i] for t in sig})>1:
                counters[key] += w*number
                first=sum(weights[t[0]]*t[i] for t in sig)
                second=sum(weights[t[0]]*t[i]**2 for t in sig)
                # Round the squared-loss numerator outward within one per bucket.
                counters[key+'_lo'] += number*(second-(first**2+w-1)//w)
                counters[key+'_hi'] += number*(second-first**2//w)
    ratio=Fraction(U+1,U)**e
    lo=Fraction(counters['mag_lo'],mass)/ratio
    hi=Fraction(counters['mag_hi'],mass)*ratio
    return dict(box="3x3x4",observed=obs_name,sites=len(sites),parity_nullity=len(parity),
        affine_candidates=cut_solutions,states=1<<(n-1),ambiguous_states=len(candidates),
        ambiguous_buckets=len(bins),buckets=(1<<(n-1))-len(candidates)+len(bins),
        max_fiber=max(map(len,bins.values())),p_amb=float(Fraction(counters['amb'],mass)),
        p_waist_amb=float(Fraction(counters['waist'],mass)),p_core_amb=float(Fraction(counters['core'],mass)),
        core_M2_mmse_lo=outward(Fraction(counters['pair_lo'],mass)/ratio,False),
        core_M2_mmse_hi=outward(Fraction(counters['pair_hi'],mass)*ratio,True),
        p_M2_amb=float(Fraction(counters['mag'],mass)),M2_mmse_lo=outward(lo,False),M2_mmse_hi=outward(hi,True),
        normalized_M2_mmse=float((lo+hi)/(2*Fraction(m2,mass)**2)),
        M2_risk_fraction=float((lo+hi)/(2*var)),weight_ratio_error=float(ratio-1))


def strip_transfer(u):
    h = [sum(((s>>x)^(s>>y))&1 for x,y in ((0,1),(1,3),(3,2),(2,0))) for s in range(16)]
    d = [[(s^t).bit_count() for t in range(16)] for s in range(16)]
    anti = [all(((s>>x)^(s>>(x^3)))&1 for x in range(4)) for s in range(16)]
    def across(s,t,axis):
        return all(((s>>x)^(t>>(x^axis)))&1 for x in range(4))
    def weight(total,degree):
        return u**total*D**(degree-total)
    single=[[weight(d[p][s]+h[s],8) for s in range(16)] for p in range(16)]
    systems={}
    for choose in range(1,8):
        pairs=[(a,b) for a in range(16) for b in range(16)
               if (not choose&1 or anti[a] and anti[b]) and
                  (not choose&2 or across(a,b,1)) and (not choose&4 or across(a,b,2))]
        init=[0]*16
        mat=[[0]*16 for _ in range(16)]
        for a,b in pairs:
            q=h[a]+h[b]+d[a][b]
            init[b]+=weight(q,12)
            for p in range(16):
                mat[p][b]+=weight(q+d[p][a],16)
        systems[choose]=(init,mat)
    return [weight(i,4) for i in h],single,systems


def step(v,mat):
    return [sum(x*row[j] for x,row in zip(v,mat)) for j in range(len(v))]


def spectral_bracket(mat,power):
    # For the positive full and X-dimer matrices only. Collatz-Wielandt on M^T.
    v=[1]*len(mat)
    for _ in range(22):
        v=step(v,mat)
    w=step(v,mat)
    ratios=[Fraction(y,x*D**power) for x,y in zip(v,w)]
    return min(ratios),max(ratios)


def parity_period(a,b,period):
    # First transverse layer completely specifies a mod-two Laplacian solution.
    n=a*b
    adj=[[j for j in range(n) if abs(i//a-j//a)+abs(i%a-j%a)==1] for i in range(n)]
    columns=[sum(1<<j for j in js)^((len(js)%2)<<i) for i,js in enumerate(adj)]
    def apply(v):
        result=0
        for i,row in enumerate(columns):
            if (v>>i)&1: result^=row
        return result
    identity=tuple(1<<i for i in range(n))
    previous=current=identity
    result=[]
    for _ in range(period):
        after=tuple(apply(s)^t for s,t in zip(current,previous))
        end=[a^b for a,b in zip(current,after)]
        result.append(len(row_basis(end,n)[1])-1)
        previous,current=current,after
    assert previous==current==identity
    return result


def odd_strip_posterior(max_length):
    """Integer transfer of vertical weight times A^i B^j indexed by transverse disagreements."""
    exponents=list(itertools.product(range(3),repeat=2))
    h=[sum(((s>>i)^(s>>j))&1 for i,j in ((0,1),(0,2),(1,3),(2,3)))//2 for s in range(16)]
    a=[2-2*(s&9).bit_count() for s in range(16)]
    b=[2-2*(s&6).bit_count() for s in range(16)]
    values=[[[a[s]**i*b[s]**j if q==h[s] else 0 for q in range(3)]
              for s in range(16)] for i,j in exponents]
    recipes=[[[ (3*k+m, math.comb(i,k)*math.comb(j,m)*a[s]**(i-k)*b[s]**(j-m))
                for k in range(i+1) for m in range(j+1)
                if a[s]**(i-k)*b[s]**(j-m)!=0 ] for s in range(16)] for i,j in exponents]
    rows={}
    for length in range(1,max_length+1):
        if length%2 and length>=3:
            sum_mom={k:list(map(sum,zip(*values[k]))) for k in [0,2,4,6,8]}
            u=[U**(2*q)*D**(4*length-2*q) for q in range(2*length+1)]
            z=map_num=loss=m2=0
            for q,(w,v) in enumerate(zip(u,reversed(u))):
                z+=sum_mom[0][q]*w
                map_num+=sum_mom[0][q]*min(w,v)
                m2+=(sum_mom[6][q]+2*sum_mom[4][q]+sum_mom[2][q])*w
                loss+=8*sum_mom[8][q]*w*v//(w+v)
            # Every discarded remainder in the numerator of the M^2 risk is below one.
            ratio=Fraction(U+1,U)**(8*length-4)
            risk=Fraction(loss,z)
            rows[length]=dict(parity_MAP_error=float(Fraction(map_num,2*z)),
                parity_M2_mmse_lo=outward(risk/ratio,False),
                parity_M2_mmse_hi=outward(Fraction(loss+len(u),z)*ratio,True),
                parity_normalized_M2_mmse=float(risk/Fraction(m2,z)**2))
        if length==max_length:
            break
        # Vertical weights factor into four two-by-two matrix multiplications.
        for moment in values:
            for bit in (1,2,4,8):
                for s in range(16):
                    if not s&bit:
                        old,new=moment[s],moment[s|bit]
                        moment[s]=[D*x+U*y for x,y in zip(old,new)]
                        moment[s|bit]=[U*x+D*y for x,y in zip(old,new)]
        after=[]
        for recipe in recipes:
            next_moment=[]
            for s,terms in enumerate(recipe):
                layers=[values[k][s] for k,_ in terms]
                coeff=[c for _,c in terms]
                row=[sum(c*x for c,x in zip(coeff,channel)) for channel in zip(*layers)]
                next_moment.append([0]*h[s]+row+[0]*(2-h[s]))
            after.append(next_moment)
        values=after
    return rows


def cut_strip_rate(mask,u):
    # Four consecutive retained-bond matrices, in the same u parameter as the full strip.
    edges=[(0,1),(0,2),(1,3),(2,3)]
    av=sum((sum((mask>>j)&1 for i,j in edges+[(b,a) for a,b in edges] if i==k)%2)<<k
           for k in range(4))
    slices=[mask,mask^av,mask^av,mask]
    result=[[int(i==j) for j in range(16)] for i in range(16)]
    weights=[u**q*D**(8-q) for q in range(9)]
    cut=0
    for before,now in zip(slices,slices[1:]+slices[:1]):
        keep_v=15^(before^now)
        keep_h=[(i,j) for i,j in edges if ((now>>i)^(now>>j))&1==0]
        cut+=8-keep_v.bit_count()-len(keep_h)
        h=[sum(((s>>i)^(s>>j))&1 for i,j in keep_h) for s in range(16)]
        mat=[[weights[((s^t)&keep_v).bit_count()+h[t]] for t in range(16)] for s in range(16)]
        result=[step(v,mat) for v in result]
    assert cut%2==0
    lo,hi=spectral_bracket(result,32)
    return lo*Fraction(u,D)**(cut//2),hi*Fraction(u,D)**(cut//2)


def strips():
    v,mat,systems=strip_transfer(U)
    _,hi_mat,hi_systems=strip_transfer(U+1)
    full_lo=spectral_bracket(mat,8)[0]; full_hi=spectral_bracket(hi_mat,8)[1]
    x_lo=spectral_bracket(systems[2][1],16)[0]; x_hi=spectral_bracket(hi_systems[2][1],16)[1]
    low_u,high_u=Fraction(U,D),Fraction(U+1,D)
    z=lambda u:u**2*(1+u**2)**2
    rates=(float(z(low_u)/full_hi),float(z(high_u)/full_lo),
           math.sqrt(float(x_lo/full_hi**2)),math.sqrt(float(x_hi/full_lo**2)))
    rows=[]
    odd_posterior=odd_strip_posterior(31)
    parity=parity_period(2,3,12)
    assert all((d==0)==(math.gcd(k,6)==1) for k,d in enumerate(parity,1))
    odd=0
    for length in range(1,65):
        if length>1: v=step(v,mat)
        if length%2:
            # Each restricted slice has two transverse disagreements;
            # vertical steps have multiplicities 1,2,1 for 0,2,4 disagreements.
            if length==1: odd=4*U**2*D**2
            else: odd*= (U**2*(D**2+U**2)**2*D**2)**2
            num=odd
        else:
            if length>2: systems={k:(step(s,m),m) for k,(s,m) in systems.items()}
            num=sum((1 if k.bit_count()%2 else -1)*sum(s) for k,(s,_) in systems.items())
        den=sum(v)
        bound=Fraction(U+1,U)**(8*length-4)
        p=Fraction(num,den)
        if length>=2:
            posterior=odd_posterior.get(length,dict(parity_MAP_error='',parity_M2_mmse_lo='',
                                       parity_M2_mmse_hi='',parity_normalized_M2_mmse=''))
            rows.append(dict(length=length,p_amb=float(p),p_amb_lo=outward(p/bound,False),
                             p_amb_hi=outward(p*bound,True),M2_mmse=0,
                             nullity_2x3=(parity[(length-1)%12]),**posterior))
    parity_rates=[]
    # Checkerboard, adjacent pair, singleton (up to symmetry and global complement).
    for mask in (6,3,1):
        lo=cut_strip_rate(mask,U)[0]; hi=cut_strip_rate(mask,U+1)[1]
        parity_rates.append((float(lo/full_hi**4)**0.25,float(hi/full_lo**4)**0.25))
    return rows,rates,parity_rates


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path,help="output directory")
    parser.add_argument("--native",type=Path,help="regenerate small-box certificate with executable")
    args=parser.parse_args()
    prove_weight_interval()
    raw=args.output/'rotor-degree-probe.certificate.csv'
    if args.native: native_rows(args.native.resolve(),raw)
    main_rows=small_results(raw)
    write_table(args.output/'rotor-degree-probe.summary.csv',main_rows)
    parity=parity_results(raw,main_rows)
    write_table(args.output/'rotor-degree-probe.parity.csv',parity)
    slab=[larger_box(name) for name in ("all","skin")]
    for row,bounds in zip(slab,slab_parity_bounds(slab),strict=True):
        row.update(bounds)
    write_table(args.output/'rotor-degree-probe.slab.csv',slab)
    strip,rates,parity_rates=strips()
    write_table(args.output/'rotor-degree-probe.strip.csv',strip)
    for d in main_rows:
        l=int(d['box'].split('x')[-1])
        if d['box'].startswith('2x2x') and d['observed']=='all':
            assert abs(d['p_amb']-strip[l-2]['p_amb'])<1e-12
    for d in parity:
        l=int(d['box'].split('x')[-1])
        if d['box'].startswith('2x2x') and d['observed']=='all' and l%2:
            row=strip[l-2]
            assert abs(d['parity_MAP_error']-row['parity_MAP_error'])<1e-11
            assert d['parity_M2_mmse_lo']<=row['parity_M2_mmse_hi']
            assert row['parity_M2_mmse_lo']<=d['parity_M2_mmse_hi']
    print("odd-layer and X-dimer per-layer spectral ratios",rates)
    print("parity MAP and square-loss exponential factors",parity_rates)
    print("complete finite slab",slab)


if __name__=="__main__":
    main()
