"""Render the numerical summary and verify every archived temperature/seed record."""
import csv
import hashlib
import io
import json
import math
import zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"output"
def path(s):return root/f"bridge-pressure-probe.{s}"
def read(s):
    with path(s).open() as f:return list(csv.DictReader(f))
def val(r,k):return float(r[k])
def f(r,k,n):return f"{val(r,k):.{n}f}"
def fm(r,k,n):return f"{f(r,k,n)} ± {f(r,k+'_se',n)}"
def find(rr,L,rule):
    return next(r for r in rr if int(r["L"])==L and rule in r["rule"].split("+"))
def table(headers,rows):
    return "\n".join(["| "+" | ".join(headers)+" |","|"+"|".join("---" for _ in headers)+"|",
                       *["| "+" | ".join(str(c) for c in row)+" |" for row in rows]])
def archive():
    manifest=[]
    for plan,prefix in [("plan.csv","L"),("extend-plan.csv","hot-L")]:
        jobs=read(plan)
        for L in sorted({int(r["L"]) for r in jobs}):
            zname=f"{prefix}{L}.zip";source=path(zname)
            rows=[r for r in jobs if int(r["L"])==L]
            with zipfile.ZipFile(source) as z:
                if z.testzip() is not None:raise ValueError("archive CRC failure")
                cost=list(csv.DictReader(io.StringIO(z.read("cost.csv").decode())))
                records={(v["beta"],v["rep"]):v for v in cost}
                for j in rows:
                    key=f"j{int(j['rung_index']):02d}-r{int(j['rep']):02d}.bin"
                    if z.getinfo(key).file_size!=int(j["draws"])*32:raise ValueError("raw length mismatch")
                    v=records[j["beta"],j["rep"]]
                    assert j["seed"]==v["seed"] and j["burn"]==v["burn"] and j["draws"]==v["draws"]
                assert len(records)==len(rows)
            digest=hashlib.sha256(source.read_bytes()).hexdigest()
            manifest.append(dict(file=source.name,L=L,phase="initial" if prefix=="L" else "extended_hot",
                             histories=len(rows),retained_sweeps=sum(int(r["draws"]) for r in rows),
                             CPU_seconds=sum(float(r["cpu"]) for r in cost),bytes=source.stat().st_size,sha256=digest))
    with path("manifest.csv").open("w") as f:
        w=csv.DictWriter(f,fieldnames=list(manifest[0]));w.writeheader();w.writerows(manifest)
    return manifest

def growth(a,b,metric):
    scale=math.log(int(b["L"])/int(a["L"]))
    slope=math.log(val(b,metric)/val(a,metric))/scale
    se=math.hypot(val(a,metric+"_se")/val(a,metric),val(b,metric+"_se")/val(b,metric))/scale
    return f"{slope:.2f} ± {se:.2f}"

def main():
    man=archive();sides=(9,17,25,33,49,65)
    ordinary=[r for r in read("summary.csv") if r["normalization"]=="activity+bridge"]
    wide=[r for r in read("summary-wide.csv") if r["normalization"]=="activity+bridge"]
    continuous=read("continuous.csv");envelope=read("continuous-envelope.csv")
    h={int(r["L"]):r for r in read("half.csv")};fis={int(r["L"]):r for r in read("fisher.csv")}
    heat={int(r["L"]):r for r in read("response.csv")}
    legrows=read("legendre.csv");legs={int(r["L"]):r for r in legrows if float(r["m"])==1.}
    legsh={int(r["L"]):r for r in legrows if float(r["m"])==.5}
    fkb={int(r["L"]):r for r in read("legendre-fk.csv") if float(r["m"])==1.}
    choices=json.loads(path("continuous-choice.json").read_text())["rules"]
    rawchoices=json.loads(path("choice-wide.json").read_text())["selection"]
    first,last=sides[0],sides[-1]
    dfirst=find(ordinary,first,"asymmetric");dlast=find(ordinary,last,"asymmetric")
    bfirst=find(continuous,first,"harmonic");blast=find(continuous,last,"harmonic")
    lines=["# 自由立方盒温移的压力费用与原 Binder"]
    lines.append(f"在零场、自由边界的最近邻三维 Ising 盒，取 β = 0.221654626，以全盒磁化临界方差归一。将热端磁方差压到原值一半、冷端温差取热端的两倍时，真实压力费从 9³ 的 **{fm(h[first],'A',3)}** 增到 65³ 的 **{fm(h[last],'A',3)}**。不使用端点四阶矩、两腿和试探磁场都可优化的 Binder 下界从 **{fm(bfirst,'d_both',4)}** 变为 **{fm(blast,'d_both',4)}**。相同规范的直接 Binder 为 **{fm(dfirst,'binder',4)}** 和 **{fm(dlast,'binder',4)}**。误差为一个抽样标准误。")
    lines.append("![自由立方盒的半方差热压力与 Binder 对照](bridge-pressure-probe.png)")
    lines.append("## 在相同的磁方差下降处")
    lines.append(r"记 \(P=\log Z\)，\(\delta_*\) 满足 \(\chi(J-\delta_*)=\chi(J)/2\)。\(A_{1:1}\) 在 \(J\pm\delta_*\) 取对称弦差，\(A_{1:2}\) 在 \(J-\delta_*,J+2\delta_*\) 以热端权 \(2/3\) 取弦差。在后一情形，只用热端磁方差即有 \(d\ge 0.113046217\ldots/A_{1:2}\)。主估计的半值来自另一次精确平衡起点的活动率实验，同一批新热链估计压力。末列另用直接磁读数界定半值上端、再以真实热能的单调积分上和代入。[联合误差与积分上和](bridge-pressure-probe.half.csv)")
    lines.append(table(["盒","半值温差","对称压力","非对称压力","半值单热端下界","保守统计下端"],
        [[f"{L}³",fm(h[L],"delta_half",6),fm(h[L],"A_sym",3),fm(h[L],"A",3),
          fm(h[L],"d_log",4),f(h[L],"qualified_d_lower",4)] for L in sides]))
    lines.append(f"非对称压力的两端对数斜率在 9 至 65 为 {growth(h[9],h[65],'A')}，在 33 至 65 为 {growth(h[33],h[65],'A')}。用热链重加权的磁曲线给 65³ 半值 {fm(h[65],'delta_half_FK',6)}。表格另列半对数逆插及直接磁读数夹住半值的温差区间。保守列采用两项各 5% 的家族误差预算，对六盒共同的名义下覆盖为 90%，并依赖热链达到平衡及误差近似。")
    lines.append("## 优化对称温差和两腿权重")
    q,one,both=(choices[k] for k in ("symmetric_quadratic","asymmetric","harmonic"))
    def pair(o):return f"({o['x_hot']:.2f}, {o['x_cold']:.2f})"
    lines.append(f"用四个较小物理盒各温点的四条训练链，在统一的无量纲温差网格选择相同规则。网格间隔为各盒独立先导尺度 h 的 0.05 倍。原对称二次公式选温腿 {pair(q)}h，单热端对数界选 {pair(one)}h，两端方差的对数界选 {pair(both)}h。后者热端权为 {both['x_cold']/(both['x_hot']+both['x_cold']):.3f}。在每个盒的其余八条链上分别测量。表中 A 与两侧磁方差比对应双端公式。直接缺口采用 3−E[Y⁴]，通常除以三的 Binder 规范可将相应各列同除以三。[预定网格的训练选择](bridge-pressure-probe.continuous-choice.json) · [独立验证与误差](bridge-pressure-probe.continuous.csv)")
    lines.append(table(["盒","原对称二次界","双端温区 A","热端方差比","冷端方差比","单热端对数界","双端对数界","同盒直接缺口"],
        [[f"{L}³",fm(find(continuous,L,"symmetric_quadratic"),"d_one_quadratic",4),
          fm(find(continuous,L,"harmonic"),"A",2),f(find(continuous,L,"harmonic"),"v_minus",3),
          f(find(continuous,L,"harmonic"),"v_plus",2),fm(find(continuous,L,"asymmetric"),"d_one",4),
          fm(find(continuous,L,"harmonic"),"d_both",4),fm(find(ordinary,L,"asymmetric"),"binder",4)] for L in sides]))
    ev=find(envelope,65,"harmonic");grid=find(wide,65,"harmonic")
    lines.append(f"65³ 的双端界约为直接缺口的 {100*val(blast,'d_both')/val(dlast,'binder'):.1f}%。对六个物理盒同时调整后的单侧 95% 统计下端，在 65³ 为 {f(blast,'d_both_lower95_six',4)}。改用实际温点 {tuple(rawchoices['harmonic'])}h 的 Bennett 压力后，65³ 双端界为 {fm(grid,'d_both',4)}。以原实测网点的单调能量上和替代压力，同一双端界的六盒统计下端仍为 {f(grid,'d_both_rectangle_lower95_six',4)}。把 65³ 的验证曲线单独用作描述性选温，细网格最高值为 {f(ev,'descriptive_mesh_max',4)}，邻格单调性推得的上端点估为 {f(ev,'descriptive_cell_upper',4)}。这最后两项未给输入曲线作同时置信包围。[实测温点与矩形上盖](bridge-pressure-probe.summary-wide.csv) · [连续温区的角点检验](bridge-pressure-probe.continuous-envelope.csv)")
    lines.append("## 临界点至热侧半值之间")
    lines.append(r"在三个耦合 \(J,\ J-a_1,\ J-a_1-a_2\) 上，磁方差依次为原值的 \(1,2/3,1/2\)，故两段倒方差增量相等。沿这两段实际温区测 \(a_1/a_2\)、全程 Fisher 长度 \(\ell=\int\sqrt{\operatorname{Var}B}\,d\beta\)，并在九个固定节点测 \(\rho^2=\operatorname{Corr}(B,M^2)^2\)。若 \(a_1>a_2\)，选择中间耦合做温度桥中心，其两端有效磁方差小于一。最后一列给该中点下界按正磁源的四阶缺口单调性乘 \((2/3)^2\) 后传回 \(J\) 的值。[两段长度、协方差与区间误差](bridge-pressure-probe.fisher.csv)")
    lines.append(table(["盒","两段温差比","Fisher 总长","临界 ρ²","中点 ρ²","半值 ρ²","中点实际 A","传回的原缺口界"],
           [[f"{L}³",fm(fis[L],"interval_ratio",3),fm(fis[L],"fisher_total",3),f(fis[L],"rho2_center",3),
             f(fis[L],"rho2_middle",3),f(fis[L],"rho2_half",3),fm(fis[L],"pressure_middle",3),
             fm(fis[L],"d_center_transferred",5)] for L in sides]))
    lines.append(f"65³ 两段温差为 {fm(fis[65],'delta_first',7)} 与 {fm(fis[65],'delta_second',7)}。以真实温点直接插值给比值 {fm(fis[65],'direct_interval_ratio',3)}，这项交叉读数使用原平衡热浴的中心与热端磁矩。在全程九个节点中，65³ 的最小 ρ² 为 {fm(fis[65],'rho2_mesh_min',4)}。两种表示给的 Fisher 长度之差为 {fm(fis[65],'fisher_representation_difference',3)}。用完整 Fisher 长度上盖中间非对称压力，在 65³ 得 {fm(fis[65],'pressure_fisher_cap_weighted',3)}。")
    lines.append(f"临界温点的无量纲热曲率 δ*² Var(B) 从 9³ 的 {fm(heat[9],'half_scaled_heat',2)} 到 65³ 的 {fm(heat[65],'half_scaled_heat',2)}。在同一温点只按磁化平方作最优线性投影，其解释的热方差份额分别为 {fm(heat[9],'rho_square',3)} 和 {fm(heat[65],'rho_square',3)}。热能的其余正交波动同样进入温度桥的压力。[原自旋与 FK 的热曲率分解](bridge-pressure-probe.response.csv)")
    lines.append("## 固定相同平均磁化")
    lines.append(r"对预定实际温点 \((J-h_L,J,J+2h_L)\)，各选实场维持 \(EY=1\)。单点 Legendre 费用为 \(I_b(1)=h_b-\log E_b\exp(h_bY)\)。于是 \(A_0-A_1=(2I_-+I_+)/3-I_J\) 完全消去了不与磁化相互作用的旁观系统对热压力的贡献。三张磁律都直接采用真实自旋及原临界磁化归一。[实场、Legendre 费和配对不确定度](bridge-pressure-probe.legendre.csv)")
    lines.append(table(["盒","原热费 A₀","消去旁观量后的 A₀−A₁","占原压力","热端有效观测比例"],
        [[f"{L}³",fm(legs[L],"A",3),fm(legs[L],"A_zero_minus_A_m",3),
          f"{100*val(legs[L],'fraction'):.1f}%",f(legs[L],"ESS_hot",3)] for L in sides]))
    lines.append(r"对应的非高斯读数是 \(L_m=m^2[w/v_-+(1-w)/v_+-1/v_0]/2-(A_0-A_m)\)。三份方差与实场均从相同的原自旋 \(M\) 取得，并共同删一。条件 FK 图还给另一组夹围，最大簇的完整场精确计入，其余簇利用已存的二、四次幂作上下界。末列同时外扩了两端抽样标准误。[FK 夹围、几何宽度与统计区间](bridge-pressure-probe.legendre-fk.csv) · [2³ 完整 FK 配对与原自旋实场数值核验](bridge-pressure-probe.field-validation.csv)")
    lines.append(table(["盒","原自旋 L₀.₅","原自旋 L₁","FK 的 L₁ 点估夹围","FK 的 L₁ 约 95% 包围"],
       [[f"{L}³",fm(legsh[L],"L_m",5),fm(legs[L],"L_m",5),
         f"[{f(fkb[L],'L_low',5)}, {f(fkb[L],'L_high',5)}]",
         f"[{f(fkb[L],'L_coverage_lo95',5)}, {f(fkb[L],'L_coverage_hi95',5)}]"] for L in sides]))
    intervals=read("legendre-fk.csv")
    unresolved=sum(val(r,"L_coverage_lo95")<=0<=val(r,"L_coverage_hi95") for r in intervals)
    lines.append(f"在六盒和两个固定平均磁化的 {len(intervals)} 项检验中，{unresolved} 项条件 FK 统计包围含零。旁观热量消去后留下约 {min(val(r,'A_zero_minus_A_m') for r in legs.values()):.2f} 至 {max(val(r,'A_zero_minus_A_m') for r in legs.values()):.2f} 的 Legendre 费差，仍须减去相同磁方差解释的部分才能判断这个 Binder 判据的符号。")
    lines.append("## 校验与适用范围")
    adjacent=[r for r in read("adjacent.csv") if int(r["L"])>3];rung=[r for r in read("rung.csv") if int(r["L"])>3]
    rz=max(abs(float(r["chi_archive_z"])) for r in rung if r["chi_archive_z"])
    sz=max(abs(float(r["z"])) for r in read("stability.csv") if int(r["L"])>3)
    repz=max(abs(val(find(ordinary,L,"asymmetric"),"A_minus_A_FK"))/val(find(ordinary,L,"asymmetric"),"A_minus_A_FK_se") for L in sides)
    lines.append(f"原始 17 温点中，相邻自旋与 FK 分布的最小 Fermi 重叠为 {min(val(r,'overlap') for r in adjacent):.3f} 与 {min(val(r,'FK_overlap') for r in adjacent):.3f}，完全重合时为 0.5。原网格预选非对称读数中，两种压力的最大配对差为 {repz:.2f} 个标准误。能量积分的初值与前后半时段对照最大为 {sz:.2f} 个标准误。两批独立磁化样本在共用温点的最大差为 {rz:.2f} 个标准误。新热链通过有限步平衡准备，另一次实验的起点由从过去耦合制备。[各温点读数](bridge-pressure-probe.rung.csv) · [双向分布重叠](bridge-pressure-probe.adjacent.csv) · [热链初值与时段对照](bridge-pressure-probe.stability.csv)")
    check=next(r for r in read("check.csv") if r["field"]=="A" and "asymmetric" in r["rule"].split("+"))
    lines.append(f"3³ 枚举了全部 134,217,728 个自旋态，中心缺口为 0.5681835749731049。把整数态密度转换为两种精确分布，生产用的归一差方程在所有相邻温点与精确结果相差至多 4.8×10⁻¹³。这个校验盒的原网格非对称压力精确为 {f(check,'exact',6)}，同一模拟程序给 {f(check,'estimate',6)} ± {f(check,'se',6)}。只有完全计数的小盒有数值区间认证。端点四矩的另一种下界在 3³ 的小温移能回收较多直接缺口，六个物理盒在预定 (h,h) 与 (h,2h) 温区的读数见表。[整数枚举与有向区间](bridge-pressure-probe.exact.csv) · [精确分布下的生产方程核验](bridge-pressure-probe.validation.csv) · [有限链与精确结果](bridge-pressure-probe.check.csv) · [端点四矩对照](bridge-pressure-probe.fourth.csv)")
    cpus=sum(r["CPU_seconds"] for r in man);draws=sum(r["retained_sweeps"] for r in man)
    lines.append(f"新仿真始终只运行一个热采样进程，共 {cpus:.1f} 个采样 CPU 秒，保留 {draws:,} 步。另复用了 880 条已有精确起点热历史的分组磁化矩。原始记录、完整温点、种子及摘要均可复算。[采样计划](bridge-pressure-probe.plan.csv) · [扩温计划](bridge-pressure-probe.extend-plan.csv) · [原始包清单与 SHA-256](bridge-pressure-probe.manifest.csv) · [复用的逐链磁矩](bridge-pressure-probe.activity.csv.gz) · [公式与复算命令](../work/bridge-pressure-probe.md)")
    lines.append("这些有限盒的测量给出了可分辨的正下界，也显示相同磁方差抑制的热费随有限尺度有所增长。要对原无限态得出一致的正 Binder，下界还需要沿无界尺度控制热压力、磁方差比例，并核对自由盒磁源向原探针传递的归一。")
    path("md").write_text("\n\n".join(lines)+"\n")
    print("verified and signed",len(man),"archives;",cpus,"CPU seconds;",draws,"retained sweeps")
if __name__=="__main__":main()
