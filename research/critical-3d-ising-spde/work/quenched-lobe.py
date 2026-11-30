"""Separate the two source lobes in the late fixed-field measurement."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import io
import math
import os
from pathlib import Path
from statistics import fmean, stdev, variance
import tempfile


RAW_COLUMNS = ("R","H","field","normal_seed","chain_seed_base","variant","chain",
               "U_left","U_right","m","q","ess")
KEYS = ("mean","variance","joint","difference","global_joint",
        "cubic_mean","cubic_variance","cubic_joint","cubic_difference","higher_joint","aligned_minus_opposed")


def basis(data,R):
    w,V,meta,xyz = data
    orbit = {tuple(c):j for j,c in xyz.items()}
    indices, first_right = [], None
    for x in range(-R,R+1):
        for y in range(-R,R+1):
            for z in range(-R,R+1):
                j = orbit.get((abs(x),max(abs(y),abs(z)),min(abs(y),abs(z))))
                if j is None:
                    continue
                if x==0:
                    raise ValueError("expected two disjoint source lobes")
                if x>0 and first_right is None:
                    first_right = len(indices)
                indices.append(j)
    if first_right is None or len(indices)!=2*first_right:
        raise ValueError("source lobes have different cardinalities")
    result = []
    for row,v in zip(w,V,strict=True):
        coefs = [meta[j][1]/math.sqrt(v*row[j]) for j in indices]
        if any(abs(sum(x*x for x in part)-.5)>1e-10 for part in (coefs[:first_right],coefs[first_right:])):
            raise ValueError("source lobes have different Gaussian masses")
        result.append(coefs)
    return first_right,result


def simulate(scale,binary,design,idx,payload,vec):
    R = design.radius
    split,coefs = vec
    field_seed,chain_seed,g = scale["field_input"](R,idx,len(coefs[0]))
    sim = scale["sample"](binary,R,R,chain_seed,payload,g,design.late_burn,8,design.draws,design.starts)
    records = []
    for v,chains in sim.items():
        products = [a*z for a,z in zip(coefs[v],g,strict=True)]
        L,T = math.fsum(products[:split]),math.fsum(products[split:])
        if abs(L+T-chains[0][0][0])>1e-10:
            raise ArithmeticError("left and right fields disagree with the sampler projection")
        for c in range(4):
            records.append((R,R,idx,field_seed,chain_seed,v,c,L,T,*scale["chain_mean"](chains[c])))
    return scale["field_summary"](sim,8,design.draws,design.starts),records


def write_raw(path,records):
    with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as tmp:
        with gzip.GzipFile(filename="",mode="wb",fileobj=tmp,mtime=0) as packed:
            with io.TextIOWrapper(packed,encoding="utf8",newline="") as out:
                writer = csv.writer(out,lineterminator="\n")
                writer.writerow(RAW_COLUMNS)
                writer.writerows(records)
        name = tmp.name
    os.chmod(name,0o644)
    os.replace(name,path)


def run(scale,design,data,late,raw,fields,jobs):
    size = scale["GROUP"]
    if fields<size or fields%size or not 1<=jobs<=4:
        raise ValueError("use whole field groups and at most four workers")
    vec = basis(data,design.radius)
    check(scale)
    payload = scale["SCREEN"]["table"](data)
    rows,records = [],[]
    with tempfile.TemporaryDirectory(prefix="ising-lobe-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = scale["compile_probe"](tmp)
        for start in range(0,fields,size):
            jobs_done = [pool.submit(simulate,scale,binary,design,i,payload,vec) for i in range(start,start+size)]
            batch = []
            for job in jobs_done:
                summary,raw_field = job.result()
                batch.append(summary)
                records.extend(raw_field)
            for v in range(len(data[1])):
                rows.append(scale["group_row"](design.radius,design.radius,start//size,v,batch,design.late_burn,8,design.draws))
            if (start+size)%(4*size)==0 or start+size==fields:
                print(f"two-lobe late window {start+size}/{fields} fields",flush=True)
    scale["SCREEN"]["BILAYER"]["write_csv"](late,(*scale["COLUMNS"],"start_m2","start_q2"),rows)
    write_raw(raw,records)


def norm(scale):
    hermite = scale["WITNESS_HERMITE"]
    return math.sqrt(1-sum(c*2.**(1-n) for n,c in hermite)/sum(c for n,c in hermite))


def cubic_overlap(scale):
    coefficient = -6*math.exp(-2)/(math.sqrt(6)*scale["WITNESS_NORM"])
    return math.sqrt(3)*coefficient/(2*norm(scale))


def frequency_kernels(scale,U):
    panels = max(1,math.ceil(abs(U)/4))
    vals = [0.,0.,0.]
    for panel in range(panels):
        for node,weight in scale["LEGENDRE"]:
            for sign in (-1,1):
                s = (panel+(1+sign*node)/2)/panels
                for j,a in enumerate((.5,1.,2.)):
                    vals[j] += weight*a*math.exp(-a*a*(1-s*s)/2)*math.cos(a*s*U)
    return [v/(2*panels) for v in vals]


def functions(scale,U,D):
    rho,N = scale["RHO"],scale["WITNESS_NORM"]
    c1 = -rho-2*math.exp(-1)*math.cos(D)
    half = 2*rho*math.exp(-.25)*math.cos(D/2)
    total_norm = N*norm(scale)
    psi = (math.sin(2*U)+c1*math.sin(U)+half*math.sin(U/2))/total_norm
    khalf,k1,k2 = frequency_kernels(scale,U)
    kernel = (k2+c1*k1+half*khalf)/total_norm
    return psi,kernel,(k2-rho*k1)/N


def check(scale):
    vals = ((0.,0.),(.2,1.7),(-1.3,-.25),(2.5,2.),(6.,-3.))
    for U,D in vals:
        f,k,_ = functions(scale,U,D)
        h = 1e-5
        diff = (functions(scale,U+h,D)[1]-functions(scale,U-h,D)[1])/(2*h)
        if abs(U*k-diff-f)>3e-8:
            raise ArithmeticError("two-lobe Stein identity failed")
    for left in (-1.,.17,1.3):
        mu = 0.
        for panel in range(-9,9):
            for z,weight in scale["LEGENDRE"]:
                for sign in (-1,1):
                    x = panel+(1+sign*z)/2
                    right = x/math.sqrt(2)
                    f = functions(scale,left+right,left-right)[0]
                    mu += weight*math.exp(-x*x/2)*f/(2*math.sqrt(2*math.pi))
        if abs(mu)>1e-10:
            raise ArithmeticError("conditional lobe projection failed")
    return two_spin_check(scale)


def two_spin_check(scale):
    # Compare both Gaussian coefficients against a direct fourth cumulant of two coupled spins.
    coupling = .3
    a = 1/math.sqrt(2*(1+math.tanh(coupling)))
    sqrt_w = math.sqrt(2)*a
    nodes = []
    for start in range(-8,8,2):
        for z,weight in scale["LEGENDRE"]:
            for sign in (-1,1):
                x = start+1+sign*z
                nodes.append((x,weight*math.exp(-x*x/2)/math.sqrt(2*math.pi)))
    result = [0.,0.,0.]
    for x,px in nodes:
        for y,py in nodes:
            records = [(math.exp(coupling*l*r+sqrt_w*(x*l+y*r)),a*l,a*r) for l in (-1,1) for r in (-1,1)]
            Z = sum(v for v,l,r in records)
            ml = sum(v*l for v,l,r in records)/Z
            mr = sum(v*r for v,l,r in records)/Z
            centered = [(v/Z,l-ml,r-mr) for v,l,r in records]
            s = sum(p*(l+r)**2 for p,l,r in centered)
            mixed = (sum(p*(l+r)**2*l*r for p,l,r in centered)-s*sum(p*l*r for p,l,r in centered)
                     -2*sum(p*(l+r)*l for p,l,r in centered)*sum(p*(l+r)*r for p,l,r in centered))
            U,D = (x+y)/math.sqrt(2),(x-y)/math.sqrt(2)
            xi = U*(U*U-D*D-2)/(2*math.sqrt(2))
            result[0] += px*py*xi*(ml+mr-U/2)
            result[1] += px*py*x*y*(s-.5)/math.sqrt(2)
            result[2] += px*py*math.sqrt(2)*mixed
    if max(result)-min(result)>2e-9:
        raise ArithmeticError("mixed Hermite and four-spin cumulant checks disagree")
    return result


def measure(scale,chain):
    if sorted(chain)!=[0,1,2,3]:
        raise ValueError("incomplete field in lobe archive")
    L,R = chain[0][:2]
    U,D = L+R,L-R
    psi,k,global_k = functions(scale,U,D)
    global_psi = scale["witness"](U)
    cubic_kernel = math.sqrt(2)*L*R
    cubic_witness = U*(U*U-D*D-2)/(2*math.sqrt(2))
    bias_weight = 2*math.exp(-.5)*math.sinh(L)*math.sinh(R)
    overlap = cubic_overlap(scale)
    samples = []
    for i in (0,2):
        l1,r1,m1,q1 = chain[i]
        l2,r2,m2,q2 = chain[i+1]
        if (L,R)!=(l1,r1) or (L,R)!=(l2,r2):
            raise ValueError("field changed between chains")
        r = (m1+m2)/2-U/2
        s = (q1+q2)/2-m1*m2-.5
        both,cubic = (psi*r+k*s)/2,(cubic_witness*r+cubic_kernel*s)/2
        samples.append(dict(mean=psi*r,variance=k*s,joint=both,difference=psi*r-k*s,
                            global_joint=(global_psi*r+global_k*s)/2,cubic_mean=cubic_witness*r,
                            cubic_variance=cubic_kernel*s,cubic_joint=cubic,
                            cubic_difference=cubic_witness*r-cubic_kernel*s,
                            higher_joint=(both-overlap*cubic)/math.sqrt(1-overlap**2),
                            aligned_minus_opposed=bias_weight*s))
    return {key: ((samples[0][key]+samples[1][key])/2,(samples[0][key]-samples[1][key])**2/4)
            for key in KEYS}


def report(scale,path):
    with gzip.open(path,"rt",newline="") as source:
        raw = defaultdict(lambda:defaultdict(dict))
        for row in csv.DictReader(source):
            R,H,i = (int(row[k]) for k in ("R","H","field"))
            seed_id = 1000000*R+i
            if R!=H or int(row["normal_seed"])!=scale["NORMAL_SEED"]+seed_id or \
                    int(row["chain_seed_base"])!=scale["SPIN_SEED"]+8*seed_id:
                raise ValueError("inconsistent geometry or seed in lobe archive")
            record = raw[int(row["variant"])][i]
            c = int(row["chain"])
            if c in record:
                raise ValueError("duplicated chain in lobe archive")
            record[c] = tuple(float(row[k]) for k in ("U_left","U_right","m","q"))
    if set(raw)!=set(range(13)) or not raw[0] or any(fields.keys()!=raw[0].keys() for fields in raw.values()):
        raise ValueError("inconsistent calibration variants or fields in lobe archive")
    values = {v:[measure(scale,fields[i]) for i in sorted(fields)] for v,fields in raw.items()}
    base = values[0]
    n = len(base)
    jack = scale["SCREEN"]["BILAYER"]["jack"]
    for key in KEYS:
        x = [r[key][0] for r in base]
        total_var = variance(x)
        thermal = fmean(r[key][1] for r in base)
        sc = jack([fmean(r[key][0] for r in seq) for v,seq in values.items() if v])
        print(f"lobe {key}: mean={fmean(x):.7f} disorder_se={math.sqrt(max(0,total_var-thermal)/n):.7f} "
              f"thermal_se={math.sqrt(thermal/n):.7f} calibration_se={sc:.7f} "
              f"total_se={math.sqrt(total_var/n+sc*sc):.7f}")
    def derived(fields):
        def square(key):
            x = [row[key][0] for row in fields]
            return fmean(x)**2-variance(x)/len(x)
        q = fmean(row["joint"][0] for row in fields)
        whole = fmean(row["global_joint"][0] for row in fields)
        return square("joint"),norm(scale)*q/whole if whole else math.nan,square("cubic_joint")+square("higher_joint")
    size = scale["GROUP"]
    for i,name in enumerate(("additive_mse_lower","global_projection_share","two_mode_mse_lower")):
        full = derived(base)[i]
        groups = [derived(base[:j]+base[j+size:])[i] for j in range(0,n,size)] if n>size else []
        sp = jack(groups) if groups else math.nan
        sc = jack([derived(seq)[i] for v,seq in values.items() if v])
        print(f"lobe {name}: mean={full:.7f} production_se={sp:.7f} calibration_se={sc:.7f}")
