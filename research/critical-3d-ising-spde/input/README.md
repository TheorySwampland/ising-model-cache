# 研究输入

## 首个待证估计

沿用[题面](problem.md)的方差归一化，令 \(Z_R=\mathbb E_\mu e^{Y_R^2/2}\)，\(d\nu_R=Z_R^{-1}e^{Y_R^2/2}\,d\mu\)。寻找固定的 \(K<\infty,p>0\) 和一串 \(R_j\to\infty\)，使 \(\nu_{R_j}(|Y_{R_j}|\le K)\ge p\)。拟从保持 \(\nu_R\) 的热浴生成元寻找 Lyapunov 函数，在大磁化区域控制向内漂移，并与有界区域的漂移比较。这个尺度一致估计仍待证明。

## 已有推导

* 本机 Lee–Yang 原稿给出 \(Z_R\asymp(3-\mathbb E_\mu Y_R^4)^{-1/4}\)。正向质量下界通过 \(Z_R^{-1}=\mathbb E_{\nu_R}e^{-Y_R^2/2}\) 接回原零场的四阶缺口。[二次倾斜原稿](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md) · [Curie–Weiss 扰动的文献先例](https://arxiv.org/abs/2111.05146)
* 原热浴生成元已有三阶 Hermite 检验和关于瞬时微观快分量的估计。原稿中定量误差使用高斯形状的空间探针，迁移到题面的紧支撑探针时须核对适用范围。[三阶检验 LN10](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/local-noise.md) · [力的谱估计](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/spectral-bridge.md)
* 前次有限自由盒计算测量了单位归一化外场下簇磁化饱和与簇几何重加权的抵消，使用近临界数值耦合和原 Binder 采样种子。这些结果可用作有限尺度对照。[原始采样说明](../../critical-3d-ising-current-numerics/output/binder.md) · [复算包](finite-box-response.zip) · [外场与四阶缺口的比较 CA9](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)
* Qiu 2026 年 11 月的预印本给出单位最近邻耦合的临界区间 \(0.2164203058<\beta_c<0.2293910295\)，并公开有限不等式的有理数证书。该区间可用于同时包住不同温度的实际热浴；此前固定 \(\beta=0.221654626\) 的磁化实验使用数值临界估计。[论文与归一化](https://arxiv.org/abs/2611.31872) · [作者的核验代码与证书](https://github.com/whyihaveyou/ising3d-critical-interval)

## SPDE 文献

* Chandra–Chevyrev 用平稳生成元和 Hermite 正交性排除一类多项式 SPDE 的高斯不变测度，适用范围为 Da Prato–Debussche 区域。[论文](https://arxiv.org/abs/2501.06612)
* Hairer–Steele 通过倾斜后的动力学控制三维连续场的四次指数尾。Duch–Gubinelli–Rinaldi 将小尺度流方程与耗散估计用于分数阶模型。两者为恢复力估计提供方法参照。[四次指数尾](https://arxiv.org/abs/2102.11685) · [分数阶随机量子化](https://arxiv.org/abs/2303.18112)
* Grazieschi–Matetski–Weber 从相互作用半径趋于无穷的三维 Ising–Kac 模型得到动力学 \(\Phi^4_3\)，可对照其漂移识别与温度调节所用的假设。[论文](https://arxiv.org/abs/2303.10242)
* Masaoka–Soejima–Watanabe 将原自旋 Glauber 生成元写成无挫折的局域算子和。他们的定理 1 证明，在 \(d\ge2\) 的周期盒、\(\beta\ge\beta_c\) 时，谱隙至多为 \(C(\log L/L)^2\)。它控制最长弛豫时间。要用于本题，还需在相同的慢频率中识别指定磁化与三阶 Hermite 观测的带符号配对。[论文及定理 1](https://doi.org/10.1007/s10955-025-03456-3)
* Ding–Huang–Xia 在二维纯模型的临界温度，以边界影响减半定义相关长度，证明弱 iid 高斯磁场下该长度为 \(\Theta(\epsilon^{-8/7})\)。Bowditch–Sun 构造了二维临界随机场磁化的连续极限。本单元的三维检验针对指定体磁化在已知一份外场后的条件方差及样本间涨落，使用原三维二点数据校准强度。[二维临界相关长度](https://arxiv.org/abs/2310.12141) · [二维连续随机场模型](https://arxiv.org/abs/2008.12158) · [三维观测公式](../work/observation-heat.md)
