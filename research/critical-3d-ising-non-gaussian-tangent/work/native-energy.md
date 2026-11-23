# 原始奇边分量的多尺度能量

**结果。** 以现有二点访问上界为输入，逐尺度删掉重盒，再对留下的点均匀加权，不足以从远小于 \(\chi_R\) 的已知质量预算证明所需能量。这里优化的是一种证明账本，不是对真实最优加权能量的下界。

## 实际近点对上界

用固定紧支撑的正源抹平，记 \(S\) 为实际带源奇边根簇，\(F_x\) 为源与 \(\sigma_x\) 的协方差。沿用[带源容量](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)的单簇二点访问上界 \(\mathbb P(x,y\in S)\le 2G(x-y)F_xF_y/V\)。这只借一个增广分量上界原始分量的二点访问；实际容量仍测 \(S\)，不把相交改成两个增广分量。

只看固定倍数 \(R\) 的体区，把 \(S\) 在尺度 \(r\) 的网格盒中计数为 \(m_B\)。由 \(F_x\lesssim\chi_R\)、\(V\asymp R^3\chi_R\)，逐对求和给
\[
  E\sum_B m_B^2\ \lesssim\ \chi_R\chi_r .
\]
对角线保留，常数可吸收盒径与 \(r\) 的固定倍数。与 [NC5–7](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-adaptive-cover-mass.md) 属同一输入。

## 阈值剪枝的最优账本

设已知体区内有 \(\ge M\) 个点的概率至少为固定 \(c_0>0\)。对每个二倍尺度 \(r\in[1,R]\) 选阈值 \(h_r>0\)，删掉任一尺度的原始重盒 \(m_B>h_r\) 内的全部点。合计损失的期望至多 \(C\sum_r\chi_R\chi_r/h_r\)。若这个和不超过足够小的 \(c_0 M\) 倍，由 Markov 可和质量事件相交，在固定正概率上剩下至少 \(M/2\) 点。

对剩余点作均匀概率权重 \(\nu\)。每个半径 \(O(r)\) 的邻域仅涉及有界数目网格盒，含点数至多 \(C h_r\)。由 MMS 二点上界分壳（含 \(r=1\) 的对角），得到
\[
 \mathcal E_G(\nu)\ \le\ \frac C M
     \sum_r\frac{\chi_r}{r^3}\,h_r .
\]
优化的输入约束是 \(\sum_r\chi_R\chi_r/h_r\lesssim M\)。Cauchy 给出这套账本能给的最小右侧量级（忽略整点及无效尺度）：
\[
 \inf_{(h_r)}\frac1M\sum_r\frac{\chi_r}{r^3}\,h_r
 \ \asymp\ \frac{\chi_R}{M^2}
              \left(\sum_r\frac{\chi_r}{r^{3/2}}\right)^2 .
\]
不等式由两和相乘；实数阈值取 \(h_r\propto r^{3/2}\) 可达到。单取 \(r\asymp R\) 项就比目标 \(\chi_R/R^3\) 多出 \((\chi_R/M)^2\)。在已有 \(\chi_r/\chi_R\lesssim(r/R)^{3/2}\) 的选定尺度，用该包络计算还会付平方对数。若完全略过大尺度剪枝，简单地用所有点总质量支付 \(r_*\) 以上的距离，其 MMS 上界 \(\chi_{r_*}/r_*^3\) 在 \(r_*=o(R)\) 时仍不够：滑动红外比较使这个显式上界至少是目标的 \(cR/r_*\) 倍。

因此仅调各尺度阈值不能把原先的访问估计变成常数级 Binder 下界。未排除真实原始分量在质量条件下显著改善平方占用和，或能构造利用这种信息的非均匀 \(\nu\)。
