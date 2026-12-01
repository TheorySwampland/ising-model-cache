# 自由立方侧置场的有限和

原图和辅助网都取边长 \(L=R\) 的自由三维立方，\(\beta=0.221654626\)，\(K=k/L\)。每一站的侧置权按格心 \(u_j=(i_j+1/2)/L\) 计算为 \(w=b(8u_x-1)b(5(u_y-1/2))b(5(u_z-1/2))\)，端点 \(|t|=1\) 给零。令 \(M=\sum w_i\sigma_i,\ V=E_\mu M^2,\ a_i=w_i/\sqrt V,\ X_i=a_i\sigma_i,\ Y=\sum X_i,\ d=3-E_\mu Y^4\)。归一值 \(V\) 保留原输入的权幅。[逐站权与磁腿质量](../output/tilted-cube-probe-exact-sites.csv) · [完整原磁源自旋边际](../output/tilted-cube-probe-exact-states.csv)

\(L=3,5\) 各只有首 \(x\) 面正中心一站，翻号对称给两种自旋各一半，\(\pi=\delta,\ d=2\)。\(L=5\) 两根横坐标的相邻格点恰在窗的严格零边。\(L=4\) 在首面中间留下 \(2\times2\) 四站，各自权 \(e^{-50/39}\)，面对称群使 \(\pi_i=1/4\)。原模型精确给 \(V\in[0.5131143760448006,0.5131143760448008]\)，\(d\in[1.0724378415212288,1.0724378415212292]\)。因此三只离散源的支撑依次是 1、4、1，解释尺度变化时须计入这一格点效应。

## 原自旋边际

沿 \(x\) 层逐层消去，层内保留所有 \(2^{L^2}\) 个状态及不一致原键数的整系数多项式。一个层间二体因子对当前两状态多项式的作用为 \((f,g)\mapsto(f+qg,g+qf)\)，\(q=e^{-2\beta}\)。加入新层时按其层内坏键数乘上 \(q^n\)。保留前表面的实际支撑掩码即可得到所有源状态的多项式。对四立方每一固定四位掩码的总整数系数都严格等于 \(2^{60}\)，全局翻号逐系数成立。逐个固定终端层时，任一中间系数至多 \(2^{48}\)，因此整数更新用无符号 64 位可容纳。三立方也走了全层传输，五立方的单点边际直接由对称性取得。[整数能量系数](../output/tilted-cube-probe-exact-energy.csv.gz) · [层传输程序](tilted-cube-probe-exact.cpp)

## 同一快照读数

记 \(u=\mathbf1/N\)，\(p=u\) 或 \(p=\pi\)，\(B_p=K{\cal L}+\operatorname{diag}p,\ C_p=B_p^{-1}-\mathbf1\mathbf1^\mathsf T,\ q_p=X^\mathsf T C_pX\)。共同 Hubbard 参照的自旋边际为 \(\nu\propto e^{Y^2/2}\mu\)。实际软网的自旋权是 \(\nu e^{q_p/2}/E_\nu e^{q_p/2}\)，给定自旋后 \(H\sim N(B_p^{-1}X,B_p^{-1})\)。完整工作式见[平质量网](tilted-local-stiffness.md)和[磁腿质量网](tilted-local-mass-match.md)。

令 \(r=X-uY\)，两台共用的 \(S_{\rm flat}=r^\mathsf TH/\sqrt{q_u}\) 在每个自旋态上的均值、方差分别为 \(r^\mathsf TB_p^{-1}X/\sqrt{q_u}\)、\(r^\mathsf TB_p^{-1}r/q_u\)。各台的固有 \(S_p\) 给定自旋是 \(N(\sqrt{q_p},1)\)。当 \(q_p=0\) 时按原稿补一枚独立标准正态，并另列这部分在实际软网的概率。三、五立方的 \(\pi\) 网对每个自旋都有 \(q_\pi=0\)，所以 \(\log(Z_\pi/Z_\nu)=0\)。其共同读数仍有非零方差，均值恰为零。四立方的四站齐向时 \(q_\pi=0\)，主刚度下这两种态合占实际 \(\pi\) 网概率 0.5331780224。计算均由 \(p,X\) 的实际二维形式积分，不依赖路径抽样。[逐态条件高斯参数](../output/tilted-cube-probe-exact-conditional.csv)

主刚度 \(k=4\) 时，四立方均匀装置的共同 \(P(S\le1),P(S\le0),ES\) 分别为 0.7029512、0.3208682、0.4661075，校准装置为 0.8071401、0.4492681、0.1267759。两台的 \(\log(Z_p/Z_\nu)\) 为 0.1100783、0.0248149。校准装置自己的读数对应 0.7984220、0.4401875、0.1526821。完整三档均报告左尾。[三档严格区间](../output/tilted-cube-probe-exact-summary.csv) · [同量差值](../output/tilted-cube-probe-exact-difference.csv)

## 复算

在单元目录运行下列命令。所有公共表用 256 位 Arb 做有向包围，尾概率由正态分布函数直接给出，表中上下界再向外舍入为双精度。另从横向平面直接固定磁源站求 Gibbs 权，并用普通稠密矩阵对共同投影独立核算。[独立计算差](../output/tilted-cube-probe-exact-check.json)

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
uv run --script work/tilted-cube-probe-exact.py --rebuild
uv run --script work/tilted-cube-probe-exact-check.py
```
