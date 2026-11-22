# 当前状态

**未证非高斯子列。** 继承的紧性与混合矩收敛已够用：交付判据为固定正抹平 \(\limsup_R B_R(\varphi)>0\)。

## 主线

记 \(S_R=\sum_{x\in B_R}\sigma_x\)、\(V_R=\mu[S_R^2]\)，\(M_R^+=E_{B_{2R},+}S_R\)，以及 \(u_R=M_R^+/\sqrt{V_R}\)。分母始终是无限体积临界自由态的方差。Session 4 的 [AV19](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md#5-transfer-to-a-fixed-bulk-fourth-cumulant) 已经在正密度的好环带尺度给出 \(B_R(\varphi)\ge c_\varphi/u_R^2\)。只需在这批尺度中找到趋于无穷的一列、其 \(u_R\) 有界。仅有固定尺度严格正性或衰减下界不交付目标。

已推进：[环带单臂](../work/annular-arm.md) 在同一批尺度上给出自由单臂与目标同量级的**下**界。它也把待证上界等价地写成 wired 单臂与自由态远环带的大簇质量事件的比较；只证 arm 抵达不能替代该比较。

## 备选

带源电流的容量估计见[输入](../input/problem.md#输入)。相交事件必须对应真正的四阶缺陷；两边均独立增广的上界不能倒用。若换主线，先说明新估计如何支付正 Binder 振幅。

## 文件约定

本页只保留当前结论、一个活跃卡点、一个备选。推导进 `work/`，一份文件只负责一个命题或一个反例。已有证明只链接，不复制；不另建 DAG，不把诊断和条件改写计成完成。
