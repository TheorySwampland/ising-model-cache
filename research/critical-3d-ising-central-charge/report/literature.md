# 三维 Ising 中心荷的数值基准

检索核对截至 2026-12-17。对象是三维体相 CFT 的应力张量二点系数，平移 Ward 定标，单位为自由实标量 $C_B=3/(32\pi^2)$。若文献先在二点张量结构前提出球面积因子 $1/S_3^2$，自由值写作 $3/2$，无量纲比值相同。三维球面自由能 $F$、边界中心荷、二维 Virasoro 中心荷是不同的量。

## 数值

| 工作 | $C_T/C_B$ | 取值方式 |
| --- | ---: | --- |
| [El-Showk 等，2014，式 (3.1)](https://arxiv.org/pdf/1403.4545#page=14) | $0.946534(11)$ | 自旋四点函数自举，利用 Ising 拐点附近的中心荷极小值 |
| [Henriksson 与 van Loon，2018，表 1](https://arxiv.org/pdf/1801.03512#page=17) | $0.953972$ | $N=1$，$4-d$ 展开直接截断到四阶。同表三种 Padé 近似为 $0.948725,0.951076,0.951751$，离散程度不代表统计误差 |
| [Hu、He 与 Zhu，2023，表 I](https://arxiv.org/pdf/2303.08844#page=4) | $0.955(21)$ | 模糊球矩阵元给出 $f_{\sigma\sigma T}\simeq0.3248(35)$，比值取 [Chang 等表 1](https://arxiv.org/pdf/2411.15300#page=4) 的统一换算 |
| [Ayyar 等，2024，表 II、图 8(a)](https://arxiv.org/pdf/2311.01100#page=7) | $0.896(11)$ | 径向量子化 $\phi^4$ 格点蒙卡，直接外推。原文指出剩余系统偏差 |
| [Ayyar 等，表 IV](https://arxiv.org/pdf/2311.01100#page=12) 与 [Chang 等，表 1](https://arxiv.org/pdf/2411.15300#page=4) | $0.952(29)$ | 组合量换算，可用外部标量数据复算，见下文 |
| [Chang 等，2025，表 1、6 和 §5.2](https://arxiv.org/pdf/2411.15300#page=4) | $0.946538675(42)$ | $\sigma,\epsilon,T$ 混合自举，$\Lambda=43$。中心荷区间来自抽样允许点集的范围，依赖谱假设。表中的粗体严格界与此项不同 |
| [Fardelli、Fitzpatrick 与 Katz，2026，图 16](https://arxiv.org/pdf/2602.04958#page=28) | — | 模糊球分别由 $T\sigma\sigma$ 与 $T\epsilon\epsilon$ 经 Ward 恒等式读数。图右轴为 $\sqrt{C_B/C_T}$，两种有限尺寸拟合表现不同 |

## 蒙卡对照

[Ayyar 等的模拟与计算量](https://arxiv.org/pdf/2311.01100#page=4)采用 $\mathbb R\times S^2$ 的径向离散。每次扫描取格点体积量级的对跖四点构形，投影到 Legendre 分量后拟合共形块，再作连续外推。最细的 $L=64$ 指球面细分参数，800 次独立模拟用约 $6\times10^5$ 单核小时。该项是这一档的成本，包含多种 CFT 数据，硬件、体积含义及外推目标均与周期立方格点不同。

[表 II](https://arxiv.org/pdf/2311.01100#page=7)给出的模型平均结果有两列不同的物理量。直接的 $C_T/C_B$ 为 $0.896(11)$，另有

$$
X=\frac{C_T}{C_B}\frac{f_{\sigma\sigma\epsilon}^2}{\Delta_\epsilon^2}=0.528(16).
$$

用 [Chang 等表 1](https://arxiv.org/pdf/2411.15300#page=4) 的 $\Delta_\epsilon=1.41262528$、$f_{\sigma\sigma\epsilon}=1.05185373$ 作单位换算，可复现 $X(\Delta_\epsilon/f_{\sigma\sigma\epsilon})^2=0.95231\pm0.02886$。这里仅传播 $X$ 的误差。数值匹配说明表中 $0.952(29)$ 如何可以得到，无法据此判定编表时具体采用了哪套输入。

[Dantchev 与 Krech](https://arxiv.org/abs/cond-mat/0402238)用方向键的各向异性研究临界 Casimir 力与涨落。该方法支持在立方格测量剪切的物理动机，其力学观测量不能直接作为 $C_T$ 的精度基准。本次检索未核实到普通最近邻立方 Ising 自旋模型在同样的误差口径下给出 $C_T/C_B$ 和耗时的既有数据。这里不作优先权判断。

## 双距离公式

[Hasenbusch，2018，式 (35)、图 2–3](https://arxiv.org/pdf/1711.10946#page=14)在三维 Ising 普适类实际用过

$$
\Delta_{\rm eff}(x,\delta x)=
\frac{\log[g(x)/g(x+\delta x)]}{2\log[(x+\delta x)/x]}.
$$

令 $b=(x+\delta x)/x$，这正是一般双距离对数斜率。轴向取步长 2，图中包括 $4\to6$、$6\to8$。面对角线 $10\sqrt 2\to12\sqrt 2$ 所举的示例为 $0.5177(3)$。作者说明这个数字没有做精度优化。文中主数据来自改进 Blume–Capel 模型，§VII E 另用 $L=400,800$ 的普通自旋 $1/2$ Ising 检查标度修正。主图的数据归属与对照算例需要分开。

[Herdeiro 的普通三维 Ising 数据](https://arxiv.org/pdf/1705.11045#page=4)主要通过多点幂律拟合提取指数。现有证据足以说明一般双距离算法已有数值先例，但没有据此断言普通最近邻模型曾经把固定二倍距离作为主要估计量。

Hasenbusch 主要固定步长，因此 $x$ 增长时 $b\to1$。固定 $b>1$ 的极限与此有数学区别。若只知 $g(bx)/g(x)\to b^{-2\Delta}$ 对每个固定 $b$ 成立，直接取对数即可得到固定倍数公式。固定步长时分母约为 $2\delta x/x$，需要额外控制误差。对格点整数距离，用 $b=m/n$ 解释每对实测点，避免把非整数的取整误差带进分母。

[Tomita 与 Okabe，2002，图 1](https://arxiv.org/pdf/cond-mat/0210074#page=2)已在二维 Ising 使用同盒 $g(L/2)/g(L/4)$ 作无量纲交叉量。若 $g_L(r)=r^{-2\Delta}F(r/L)$，固定 $r/L$ 时，该比值保留 $F(1/2)/F(1/4)$。用同盒相关比寻找临界点、改变盒长外推、固定倍数求无限体积维数，三项操作有不同目的。

## 方差缩减

* [Hasenbusch，§IV–VI](https://arxiv.org/pdf/1711.10946#page=7)讨论了有限体积首项 $L^{-\Delta_\epsilon}$、互相隔开的格点块条件平均与子模拟。该文的精度和 CPU 年数针对标量 OPE 系数。
* [Lüscher 与 Weisz](https://arxiv.org/abs/hep-lat/0108014)说明了利用局域性实施分层采样的方法。其规范理论中的指数降噪结论不能直接移用于临界 Ising，本单元以实测方差比较。
* [Ferrenberg、Xu 与 Landau](https://pubmed.ncbi.nlm.nih.gov/29758673/)给出简单立方格点临界耦合 $0.221654626(5)$。这里用中心值。
