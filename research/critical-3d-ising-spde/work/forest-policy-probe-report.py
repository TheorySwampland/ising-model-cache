"""Publish the actual policy budgets, corrected Binder, and magnetic crossing using the common reference normalization."""
import csv,json,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"output"
def path(s):return root/f"forest-policy-probe.{s}"
def rows(s):
    with path(s).open() as f:return list(csv.DictReader(f))
def value(r,k):return float(r[k])
def f(r,k,n):return f"{value(r,k):.{n}f}"
def pm(r,k,n):
    err=abs(value(r,k+"_se"))
    while err and round(err,n)==0 and n<10:n+=1
    return f"{f(r,k,n)} ± {f(r,k+'_se',n)}"
def tab(head,lines):
    return "\n".join(["| "+" | ".join(head)+" |","|"+"|".join("---" for _ in head)+"|",*["| "+" | ".join(map(str,line))+" |" for line in lines]])
def main():
    raw=rows("summary.csv");m={(int(r["L"]),r["policy"]):r for r in raw}
    pair={(int(r["L"]),r["policy"]):r for r in rows("paired.csv")}
    common={(int(r["L"]),r["policy"]):r for r in rows("common.csv")}
    tail={(int(r["L"]),r["policy"]):r for r in rows("tail.csv")}
    details={(int(r["L"]),r["policy"],float(r["thermal_span"])):r for r in rows("detail.csv")}
    mixed={(int(r["L"]),r["policy"]):r for r in rows("mixed.csv")}
    main_sides=sorted({int(r["L"]) for r in raw if int(r["L"])>=5})
    extras=sorted({l for l,k in m if k=="cavity4"});big=max(main_sides);last=max(extras)
    eq=m[big,"equal"];c2=m[big,"cavity2"];c4=m[last,"cavity4"];paired=pair[big,"cavity2"]
    ledger=rows("cost.csv")+rows("deep-cost.csv");cpu=sum(float(r["sampler_cpu"]) for r in ledger)
    seed=json.loads(path("stream-audit.json").read_text());manifest=rows("archive.csv")
    source=rows("plan.csv");true_n=sum(int(r["CFTP_sites_configurations"]) for r in source);check=rows("small-check.csv")
    t=["# 真实三维硬自旋上的局域消元策略"]
    t.append(f"在自由边界三维 Ising 的 β = 0.221654626 上，{big}³ 盒的两步局域规则将叶磁方差的波动降至等分规则的 **{100*value(paired,'variance_ratio_to_equal'):.1f}% ± {100*value(paired,'variance_ratio_to_equal_se'):.1f}%**。等分叶的平均四阶缺口为 **{pm(eq,'expected_leaf_deficit',3)}**，减去方差修正后为 **{pm(eq,'net',3)}**。两步叶的对应值为 **{pm(c2,'expected_leaf_deficit',3)}** 与 **{pm(c2,'net',3)}**。同盒原 FK 参考直接给 **{pm(c2,'binder_ref',3)}**。每条观测均走到完整 Hamilton 链。")
    t.append("![叶方差、实际磁跨越和受限热跨度的四点贡献](forest-policy-probe.png)")
    t.append("## 统一磁源下的方差账目")
    t.append(r"写 \(\chi_0=E M^2/N\)、\(v_L=E_L M^2/N\)、\(D_L=3v_L^2-E_L M^4/N^2\)。下表使用同一盒的独立原 FK 参考 \(\chi_0\)。方差单位为 \(\chi_0^2\)。净值按 \(E[D_L-3(v_L-\chi_0)^2]/\chi_0^2\) 估计。表中 ± 为一个标准误，已计入独立归一误差。一份真实现场上的多个策略保留配对。[所有政策的均值、波动、修正与标准误](forest-policy-probe.summary.csv) · [同现场的策略差](forest-policy-probe.paired.csv)")
    t.append(tab(["盒","独立现场","原 χ₀","两步 E[v]/χ₀","等分 Var(v)/χ₀²","一步 Var(v)/χ₀²","两步 Var(v)/χ₀²","两步 E[D]/χ₀²","两步净值","原直接缺口"],[
        [f"{L}³",m[L,"cavity2"]["n"],pm(m[L,"cavity2"],"chi_ref",2),pm(m[L,"cavity2"],"mean_v",3),
         pm(m[L,"equal"],"var_v",4),pm(m[L,"cavity1"],"var_v",4),pm(m[L,"cavity2"],"var_v",4),
         pm(m[L,"cavity2"],"expected_leaf_deficit",3),pm(m[L,"cavity2"],"net",3),pm(m[L,"cavity2"],"binder_ref",3)]
        for L in main_sides]))
    t.append(f"等分规则的方差修正占平均叶缺口的比例从 5³ 的 {100*value(m[5,'equal'],'correction_share'):.1f}% 变为 {big}³ 的 {100*value(eq,'correction_share'):.1f}%，两步规则分别为 {100*value(m[5,'cavity2'],'correction_share'):.1f}% 和 {100*value(c2,'correction_share'):.1f}%。两步对等分的叶方差比由 5³ 的 {100*value(pair[5,'cavity2'],'variance_ratio_to_equal'):.1f}% 增至 {big}³ 的 {100*value(paired,'variance_ratio_to_equal'):.1f}%。{big}³ 以两步叶均值统一估原方差，三策略的净值为 {pm(common[big,'equal'],'net',3)}、{pm(common[big,'cavity1'],'net',3)}、{pm(common[big,'cavity2'],'net',3)}。这个附加归一共享真实现场，其两步叶的平均比值由定义固定为一。[共同经验归一](forest-policy-probe.common.csv) · [逐叶分位数和尾部贡献](forest-policy-probe.tail.csv)")
    t.append("## 两枚空间磁窗的链内传递")
    t.append(r"两窗位于原坐标轴的两个端部，各带原体积四分之一的磁权，截面取体积分数。\(C_L\) 为两窗的链内磁协方差除以 \(N\)。原协方差由独立参考 FK 簇读出。几何交替按正支撑计数，\(K_{\rm tr}\) 为各次异色改变的两端传递平方之和。第三、四列直接度量跨窗磁协方差中热距离至多一的份额。")
    t.append(tab(["盒","两步 E[C]/χ₀","等分短程份额","两步短程份额","两步几何交替","两步 E[Ktr]","两步最大单位窗磁质量"],[
        [f"{L}³",pm(m[L,"cavity2"],"cross",4),pm(m[L,"equal"],"cross_short_fraction",3),
         pm(m[L,"cavity2"],"cross_short_fraction",3),pm(m[L,"cavity2"],"raw_crossings",2),
         pm(m[L,"cavity2"],"transmitted_crossings",2),pm(m[L,"cavity2"],"sliding_over_sqrt_V0",3)]
        for L in main_sides]))
    t.append(f"{big}³ 的原磁协方差为 {pm(c2,'cross_ref',4)}。以几何交替数 K 作逐叶下界 2C²/K 后扣去方差成本，两步政策所得原缺口下界读数为 {pm(c2,'raw_geometry_original_lower',4)}。以上单位窗磁质量按 √(Nχ₀) 归一。几何交替数还受分数层是否进入正支撑影响。补充表给出对边界格层做体积分数混合后的计数。[受空间与热间隔限制的原磁跨越](forest-policy-probe.detail.csv)")
    t.append("## 四步规则与局域四点")
    t.append(r"四步规则在每个新头的删头图上搜索至多四步的自避路径，用有限邻域内的磁权来估两条候选边的响应。每个盒重新配对相同编号的现场和报告币。给链计算真实四阶缺口中四标号热跨度至多 \(s\) 的部分 \(D_L(s)\)，然后扣除整个叶方差成本。这样得到的 \([E D_L(s)-3\operatorname{Var}(v_L)]/\chi_0^2\) 对原缺口是真实下界，采样代入的数值带统计误差。[各政策的四种预设跨度](forest-policy-probe.detail.csv) · [补充样本量](forest-policy-probe.deep-plan.csv)")
    t.append(tab(["盒","配对现场","四步 E[v]/χ₀","四步 Var(v)/χ₀²","四步 E[D]/χ₀²","四步净值","跨度 1 后的净下界","跨度 2 后的净下界","跨度 4 后的净下界"],[
        [f"{L}³",m[L,"cavity4"]["n"],pm(m[L,"cavity4"],"mean_v",3),pm(m[L,"cavity4"],"var_v",4),
         pm(m[L,"cavity4"],"expected_leaf_deficit",3),pm(m[L,"cavity4"],"net",3),
         *[pm(details[L,"cavity4",v],"local_lower",3) for v in (1.,2.,4.)]]
        for L in extras]))
    t.append(f"{last}³ 四步政策的方差是同一批等分叶方差的 {100*value(pair[last,'cavity4'],'variance_ratio_to_equal'):.1f}% ± {100*value(pair[last,'cavity4'],'variance_ratio_to_equal_se'):.1f}%。在这批现场上，热跨度一保留其叶四阶缺口的 {100*value(details[last,'cavity4',1.],'fraction_of_leaf'):.1f}%，跨度二为 {100*value(details[last,'cavity4',2.],'fraction_of_leaf'):.1f}%，跨度四为 {100*value(details[last,'cavity4',4.],'fraction_of_leaf'):.1f}%。对四政策、四跨度和 {len(extras)} 盒一起作 Bonferroni 调整，{last}³ 四步政策在跨度二的单侧 95% 统计下端为 {f(details[last,'cavity4',2.],'local_lower95_grid',3)}。")
    t.append("## 经历两窗的四枚磁标号")
    t.append(r"给两端空间窗各放两枚标号，\(D_{22,L}\) 由四个链源的四阶矩极化得到。\(D_{22,\rm alt}\) 是这些标号沿链恰好交替两窗的非负部分。将 \(\operatorname{Cov}(v_A,v_B)+2\operatorname{Var}(C_L)\) 从平均叶混合四阶缺口扣除，得到原混合缺口。相同修正从交替部分扣除给原混合缺口的下界。原 FK 直接对照来自每份完整自旋现场的四张条件 FK 图，误差按现场聚类。[全部交替积分、差值与标准误](forest-policy-probe.mixed.csv)")
    t.append(tab(["盒与政策","E[D₂₂,L]/χ₀²","交替标号占比","混合方差修正","原混合缺口","原 FK 直接对照","交替部分净下界"],[
        [f"{L}³ {label}",pm(mixed[L,key],"leaf_cross_deficit",5),pm(mixed[L,key],"alternating_share",3),
         pm(mixed[L,key],"mixed_correction",5),pm(mixed[L,key],"mixed_net",5),
         pm(mixed[L,key],"direct_FK_mixed",5),pm(mixed[L,key],"alternating_original_lower",5)]
        for L in sorted({9,last}) for key,label in (("equal","等分"),("cavity2","两步"),("cavity4","四步"))]))
    positive=sum(value(mixed[last,k],"alternating_lower95_grid")>0 for k in ("equal","cavity1","cavity2","cavity4"))
    t.append(f"在最大补充盒 {last}³，四种政策中有 {positive} 种仅凭交替的两窗四点贡献便得到经过各盒各政策共同调整的正统计下端。有限样本的混合协方差扣项和四个磁标号的稀少交替共同影响这个读数。")
    t.append("## 核验与范围")
    t.append(f"在 2³ 的 24 条实际报告路径上，逐原构形更新似然后，终态与所称 Hamilton 链的最大总变差为 {max(float(k['posterior_TV']) for k in check):.2e}。对同一批固定链逐项和全部 8⁴ 个标号四元组，受限跨度和交替项的最大绝对差为 {max(float(r['max_quartet_discrepancy']) for r in rows('quartet-check.csv')):.2e}。{big}³ 的两步链每份平均产生 {f(c2,'mean_underflow_fills',1)} 个在线性尺度低于浮点可表示值的正填边，它们仍带正结构及对数强度参加比较。该政策的链中至少有一条数值传递为零的比例为 {f(c2,'P_chain_zero_repr',4)}，最极端填边的自然对数强度为 {float(tail[big,'cavity2']['min_logJ']):.3g}。指标统一以双精度输出。[逐原自旋后验](forest-policy-probe.small-check.csv) · [对数强度核验](forest-policy-probe.kernel-check.csv) · [全标号核验](forest-policy-probe.quartet-check.csv)")
    t.append(f"主试验使用 {true_n:,} 份独立 CFTP 原构形和 {seed['ref_chains']:,} 条独立平衡起点的参考轨迹。正式热任务逐个单线程执行，累计 {cpu:,.1f} 采样 CPU 秒。另有少量盲耗时试算，其中四步策略的 18 条计时前景短时与一条正式热任务同时运行。种子审计覆盖 {seed['total_distinct_streams']:,} 个实际负时间块、报告与参考更新流的起点。前一至八字的移位重复均为零。每种补充几何的前 32 份原自旋及四张完整叶链也已储存，共 {len(manifest)} 份原始归档可复核。[采样计划](forest-policy-probe.plan.csv) · [实际随机流审计](forest-policy-probe.stream-audit.json) · [原始包与 SHA-256](forest-policy-probe.archive.csv) · [公式及复算命令](../work/forest-policy-probe.md)")
    t.append("有限盒中局域响应改善了方差预算，留下的误差随盒长改变。要由此取得原无限态的非高斯子列，仍需在无界尺度同时下界空间或热局域的四阶质量、上盖方差扣项，并控制选用原探针的方差归一。")
    path("md").write_text("\n\n".join(t)+"\n")
    print("wrote",path("md").name,"largest",big,"largest paired four-step",last)
if __name__=="__main__":main()
