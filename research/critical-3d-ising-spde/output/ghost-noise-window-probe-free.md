# 自由立方中的双磁窗势差与最近邻放大量

在最近邻零场三维 Ising 自由盒上，取 \(\beta=0.221654626\) 和 \(4R\) 的窗心距。\(17^3\) 与 \(25^3\) 两个盒的弱窗平均势分别比强窗高 \(0.19353(51)\)、\(0.17446(76)\)。所有真实最近邻同时计入后，放大布朗方差 \(\mathcal V_R\) 分别为 \(2.381(21)\)、\(0.980(14)\)。改用等强两窗，反射使窗均势严格相等，仍测得 \(0.478(14)\)、\(0.189(12)\) 的放大量。两种强度下，方差的大部分来自窗内的真实最近邻。括号表示末位的一倍独立分组标准误。[有限体积定义、磁腿与式 (6a)–(6c)](../work/rotor-ghost-noise-scale.md)

## 磁窗与势差

物理盒是 \(\{0,\ldots,8R\}^3\)，两窗中心为 \((4R,4R,2R)\)、\((4R,4R,6R)\)。三个坐标各取 \(b(t)=\exp[1-1/(1-t^2)]\) 于 \(|t|<1\)，其余取零，乘积给 \(\varphi\)。\(A,B\) 是按 \(\varphi((i-z)/R)\) 加权的自旋和，\(H=\sum_i\sigma_i\)。主源 \(X=A+B/2+\varepsilon H\)，\(\varepsilon=4^{-5}\)，\(V=\langle X^2\rangle\)，\(Y=X/\sqrt V\)。逐站势用 \(g_i=\langle\sigma_iX\rangle\)、\(h_i=\langle\sigma_iX^3\rangle\) 读成 \(c_i=(h_i/(Vg_i)-1)/2\)。报告的 \(\bar c_A\) 在强窗按 \(\varphi_i g_i\) 加权，\(\bar c_B\) 在弱窗作同样平均。表内 \(D_\varphi=3-\langle A^4\rangle/\langle A^2\rangle^2\)，\(\rho=\langle AB\rangle/\langle A^2\rangle\)，\(\Delta=\bar c_B-\bar c_A\)。

| 自由盒 | \(D_\varphi\) | \(\rho\) | \(\bar c_A\) | \(\bar c_B\) | \(\Delta\) | \(\Delta-3D_\varphi/10\) |
|---|---:|---:|---:|---:|---:|---:|
| \(9^3\) | 2（精确） | .04601(50) | .20178(11) | .70059(94) | .49882(83) | −.10118(83) |
| \(17^3\) | .91987(76) | .09200(53) | .62234(42) | .81587(82) | .19353(51) | −.08243(56) |
| \(25^3\) | .8378(11) | .09345(69) | .65526(65) | .8297(12) | .17446(76) | −.07689(79) |

归一前 \(V\) 依次为 \(1.39232(85),62.043(77),439.15(68)\)，相应双窗 \(d_Y=3-\langle Y^4\rangle\) 为 \(1.36823(44),0.66628(98),0.6094(15)\)。关掉桥项时同三盒 \(\Delta\) 为 .51692(82)、.20078(51)、.18088(75)。有限间距和有限桥均影响远距离独立窗预言。特别在 \(R=1,2,3\)，桥的系数总和与两窗系数总和之比分别为 .475、.222、.207。沿两窗连线的两侧自由外壁距较近窗的中心仅 \(2R\)，这些数值检验了固定外盒形状与固定相对间距的有限量。外壁耗尽、窗距增大及 \(R\to\infty\) 的误差还需要独立控制。[逐盒原矩、混合四阶与配对误差](ghost-noise-window-probe-free.summary.csv)

## 方差来自哪些边

\(\pi_i=w_i g_i/V\)，其中 \(w_i\) 为 \(X\) 的原系数。下表相加的是 \(R^2N\pi_i\pi_j(c_i-c_j)^2/(c_ic_j)\)，每条真实存在的无向最近邻只计一次，\(N=\#\{w_i>0\}\)。正桥时三盒全部站点均计入。“交界”表示恰有一端在窗支撑，“桥内”表示两个端点都在窗外。

| 自由盒 | 强窗内 | 弱窗内 | 交界 | 桥内 | \(\mathcal V_R\) | 统计保守下界 | 等强窗 \(\mathcal V_R\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(9^3\) | 0 | 0 | .05914 | .0000845 | .05922(37) | .00555 | .001447(21) |
| \(17^3\) | 2.37048 | .01056 | .000350 | .00000385 | 2.381(21) | .5416 | .478(14) |
| \(25^3\) | .96577 | .01392 | .000115 | .00000280 | .980(14) | .1469 | .189(12) |

\(R=1\) 的两窗各只有一个站点。较大两盒在等强控制下，单个窗内贡献分别为 .23910 和 .09439，两侧由反射精确相等。两政策重用同一平衡起点和每段历史的前四分之一。按同组删一估计，非对称双窗与等强双窗的放大量之比依次为 40.93(58)、4.98(14)、5.19(31)。[等强双窗](ghost-noise-window-probe-free.equal-summary.csv) · [同组强度比较](ghost-noise-window-probe-free.paired.csv)

直接取 \(\varepsilon=0\)，三盒的活跃点数分别为 2、54、250，测得 \(\mathcal V_R=0,\,0.03151(25),\,0.01861(24)\)。从严格正桥取 \(\varepsilon\downarrow0\) 时 \(N\) 保持全盒大小，极限分别为 \(0,\,2.8669(230),\,1.1634(151)\)。在固定有限盒，\(g_i\) 和 \(c_i\) 随源连续且此处为正，因此交界边贡献至少带一阶桥权，两端都在桥内的边至少带二阶桥权。前表中 .05922、2.381、.980 处于预先选定的有限桥强。

## 平衡样本与平方误差

每盒独立起点按既有平衡构形编号重放，从正负两极耦合到过去，随后独立驱动 Swendsen–Wang 链。三盒分别有 512、256、128 条独立历史，每条 256、1024、2048 步，合计主试验 655360 步。每一盒将整条历史分入 64 个不重叠的重复组，轴置换、反射、同一历史中各步在组内处理。等强控制重放完全相同起点和随机驱动，每条只取前四分之一。两次热试验用 287.84 单核秒。每盒另与原路径档逐位比对前 32 份 CFTP 构形，共校验 85152 字节。[主试验分组](ghost-noise-window-probe-free.plan.csv) · [等强试验分组](ghost-noise-window-probe-free.equal-plan.csv) · [原构形校验](ghost-noise-window-probe-free.replay.csv)

给定 FK 簇，记 \(s_C=\sum_{i\in C}w_i\)、\(S_2=\sum_Cs_C^2\)。逐根的条件颜色期望为 \(g_i\) 的 \(s_{C(i)}\) 和 \(h_i\) 的 \(s_{C(i)}(3S_2-2s_{C(i)}^2)\)。对三条原格轴及两个方向共同旋转完整磁源，再按保留原轴的横截面八个对称平均。每组均核对了 \(\sum_i w_i g_i=V\)、\(\sum_i w_i h_i=\langle X^4\rangle\)，以及强窗收缩。无桥两单点的七项二、四次矩恒等式在两种强度下的全部 64 组均通过。[条件矩程序](../work/ghost-noise-window-probe-free.cpp) · [单点恒等式审计](ghost-noise-window-probe-free.check.csv)

令 \(D_{ij}=h_i g_j-h_jg_i\)，\(r_i=h_i-Vg_i\)。则
\[
  \mathcal V_R=\frac{R^2N}{V^2}\sum_{i\sim j}
        \frac{w_iw_jD_{ij}^2}{r_ir_j}.
\]
每条边的 \(D_{ij}^2\) 用来自四个相异独立组的矩乘积平均。64 组分成四折轮换，每折 16 组估计平方，余下 48 组估计倒分母，并用删一组修正倒数的一阶偏差。误差按 64 个整组删一，分母偏差修正采用一阶删组近似。用两折替代四折，\(25^3\) 的全量由 .97981 移至 .98026。所有正桥活跃点的 \(g_i\) 最大相对标准误为 .78%、1.09%、1.73%。在固定已测场上随机回填独立中心符号生成零对照，\(25^3\) 原始平方平均 .000568，独立交乘中心为 −.0000075，256 次符号重排的标准差 .000300。[独立组分析](../work/ghost-noise-window-probe-free-analysis.py) · [符号零对照](ghost-noise-window-probe-free.null.csv) · [逐轨道根矩与误差](ghost-noise-window-probe-free.orbit.csv.gz)

保守下界另用 \(r_i=\operatorname{Cov}(\sigma_iX,X^2)\) 及 \(r_ir_j\le V(\langle X^4\rangle-V^2)\)。总分子的无偏四组估计可以共享全部 64 组。用 63 自由度单侧 \(t\) 标度并对三盒、各四项做 Bonferroni 修正，在分子取下端，在共同分母取上端，得到表列同时近似 95% 下端。Cauchy 上盖在真实总体上严格成立，表中端点仍依赖有限重复组的区间近似。三个离散尺度给出了有分辨率的正信号，渐近子列需要额外的解析或尺度控制。

## 复算

在单元目录下可直接由六份组均值档再生数据表。主档以小端六个 32 位整数记录 \(R\)、组数、每组起点数、每起点步数、轨道数、全局矩数。每组随后有两套源强各 11 个双精度全局矩，并按轨道记录 \(g_0,h_0,g_\varepsilon,h_\varepsilon\)。轨道由 \((\max(|x-4R|,|y-4R|),\min(|x-4R|,|y-4R|),z)\) 编号，具体顺序与列名在分析程序中。[9³ 主档](ghost-noise-window-probe-free.R1.bin.gz) · [17³ 主档](ghost-noise-window-probe-free.R2.bin.gz) · [25³ 主档](ghost-noise-window-probe-free.R3.bin.gz) · [9³ 等强档](ghost-noise-window-probe-free.equal-R1.bin.gz) · [17³ 等强档](ghost-noise-window-probe-free.equal-R2.bin.gz) · [25³ 等强档](ghost-noise-window-probe-free.equal-R3.bin.gz)

~~~sh
uv run --script work/ghost-noise-window-probe-free-analysis.py
uv run --script work/ghost-noise-window-probe-free-analysis.py --symmetric
uv run --script work/ghost-noise-window-probe-free-analysis.py --paired
c++ -O3 -std=c++17 work/ghost-noise-window-probe-free.cpp -o /tmp/ghost-noise-window-probe-free
uv run --script work/ghost-noise-window-probe-free-check.py
~~~

从头重放轨迹时，将环境变量 GHOST_FREE_OUTPUT 设为已有的空输出目录，先以 uv run 执行采样程序，再带 --symmetric 参数执行一次。相同变量也可用于在新目录中汇总再生数据。[采样程序](../work/ghost-noise-window-probe-free-run.py) · [逐位校验程序](../work/ghost-noise-window-probe-free-check.py)
