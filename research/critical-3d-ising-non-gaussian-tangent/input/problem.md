# 问题

在 \(\mathbb Z^3\) 上固定最近邻、单位耦合、零场铁磁 Ising 模型的精确临界逆温 \(\beta_c\)。记 \(\mu\) 为无限体积自由态。对固定 \(\varphi\in C_c^\infty(\mathbb R^3)\)、\(\varphi\ge0\)、\(\varphi\not\equiv0\)，定义
\[
M_R(f)=\sum_x f(x/R)\sigma_x,\quad
\Psi_R(f)=M_R(f)/\sqrt{\mu[M_R(\varphi)^2]},\quad
B_R(\varphi)=3-\mu[\Psi_R(\varphi)^4].
\]
目标是存在 \(R_j\to\infty\)，使 \(\Psi_{R_j}\) 收敛到一个非高斯随机分布。允许依尺度选择的方差归一化；固定幂律、全序列唯一性和完整共形性不属本命题。

## 输入

以下继承材料以 cache 的基线提交 `4777eff35dc0f2be7b0496e02bb41aa659bf5146` 为准。各证据的证明与假设以相应原文为准。

- [场接口](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)：固定正抹平下的紧性、混合矩收敛；§2–3。
- [环带方差](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md)：正密度好尺度、边界转四阶不等式；AV16–AV24。
- [边界混合响应](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)：边界到四阶亏损的证明；MR4–MR5。
- [带源电流容量](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)：备选路线，区分已证的衰减下界与尚缺的非消失下界。
