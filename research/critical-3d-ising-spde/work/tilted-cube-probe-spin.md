# 侧置磁窗的原平衡自旋档

自由三维立方的各最近邻取 \(\beta=0.221654626\)，物理边长 \(L=R\) 为 9、17、25。每个采样时刻保留同一原自旋构形上六个对称侧窗的全部硬自旋。校准与评估从不重叠的 CFTP 起点分别出发，二者均使用原零场热平衡。档案给出裸磁腿质量与两种软网共用的原输入。[均匀裸质量](tilted-local-stiffness.md) · [磁腿裸质量](tilted-local-mass-match.md)

## 源和下标

令 \(u=(i+.5)/L\)，\(b(t)=\exp(1-1/(1-t^2))\) 于 \(|t|<1\)，外部取零。标准窗的 \(w=b(8u_x-1)b(5(u_y-.5))b(5(u_z-.5))\) 严格位于第一坐标首四分之一。程序用整数不等式判断支撑，避免把轮廓上的格点误计入。三个支持点数依次为 18、196、486。

每个整包以 little bit order 储存正自旋标志。数组 packed 的形状是（独立评估组，每链保留时刻，六个方向，每个方向字节数）。coords 的顺序为 \(x\) 外层、\(y\) 中层、\(z\) 内层的标准窗正支持坐标，w 是相同顺序的原系数。对于标准坐标 \((x,y,z)\)，六个方向在物理构形上依次读取 \((x,y,z),(L-1-x,y,z),(y,x,z),(y,L-1-x,z),(y,z,x),(y,z,L-1-x)\)。位值 1 表示 \(+1\)，位值 0 表示 \(-1\)，最后一字节的冗余高位填零。以下命令读一个组的一帧六窗。

~~~python
import numpy as np

d = np.load("output/tilted-cube-probe-spin.L17.npz")
q = np.unpackbits(d["packed"][0, 0], axis=-1, bitorder="little")
sigma = 2 * q[:, :len(d["w"])].astype(np.int8) - 1
raw_X = sigma @ d["w"]
~~~

## 校准与独立层级

每盒有 32 个独立校准起点，编号 64 至 95。每个起点保留 512 个时刻，相邻时刻相距四个单层 Swendsen–Wang 全盒步。32 组的 cal_v、cal_m4 分别是原 \(X=\sum w_i\sigma_i\) 的二阶、四阶 FK 条件矩，cal_g 各行是 \(g_i=E[\sigma_iX]\) 的支撑内估计。给 FK 簇权 \(s_C=\sum_{i\in C}w_i\)，这些读数逐构形取 \(\sum_Cs_C^2,\;3(\sum_Cs_C^2)^2-2\sum_Cs_C^4,\;s_{C(i)}\)。cal_g_sym 在各组内再平均保源的横截面方格对称，令 \(\hat v,\hat g\) 为校准组均值，即可取 \(a=w/\sqrt{\hat v}\)、\(F=\hat g/\sqrt{\hat v}\)、\(\pi=w\hat g/\hat v\)。每组都检验 \(\sum w_i g_i=V\)。cal_packed 储存同一校准时钟实际重上色后的六窗硬自旋。校准的轻量副档提前提供 coords、w、cal_ids、cal_g、cal_g_sym、cal_v、cal_m4。

cal_G_counts 的每行是该校准组稀疏时钟上 \(\mathbf 1_{i\leftrightarrow j}\) 的实际 FK 计数。每八个校准时刻保留一次，六个方向合计每组分母 cal_G_denominator 为 384。三角顺序与 np.triu_indices(len(w)) 相同。cal_G 是全部校准组平均的支撑内完整二点矩阵。cal_g_full 是相同稀疏时钟上的全盒原磁腿，形状（32，\(L,L,L\)）；其支撑内各组收缩与对应的 \(G w\) 已核对。

每盒独立评估起点编号 0 至 63。每条链每四步留一帧，9 和 17 的每条链各保留 1024 帧，25 的每条链保留 512 帧。物理时刻数依次是 65536、65536、32768。每帧的六个方向来自同一构形，误差估计将整条链及其六个方向共同归组。重复起点沿用既有森林试验的编号、极端态热浴 CFTP 和过去驱动，SW 驱动改为单独种子域。cal_cftp_depth、eval_cftp_depth 分别保留实际合流深度。各尺度的物理盒独立抽取，其他重用同一起点的档案间可相关。[原 CFTP 实现](activity-bilayer-probe.cpp) · [同种子构形的历史字节复核](../output/ghost-noise-window-probe-free.replay.csv)

cal_raw_moments、eval_raw_moments 每组四列依次是 \(X\)、\(X^2\)、\(X^4\) 均值及该组观测到的 \(\max |X|\)。按组统计的自相关诊断以每一时刻的六面平均为观测单位。表中 ESS 由时刻方差除以独立组均值标准误的平方获得，随观测函数而变。用 64 个组估计标准误会有波动，ESS 的点估计可略高于记录时刻数。三个盒的六面平均平方磁化在相邻记录时刻的自相关分别为 .008、.039、.066。Hubbard 权重和尾概率诊断用固定的独立校准方差，对应的标准误只含评估抽样误差。涉及裸质量或归一化的不确定性可用原校准组另行传播。[分组、原 Binder 和文件指纹](../output/tilted-cube-probe-spin.index.csv) · [时刻相关及有效样本量](../output/tilted-cube-probe-spin.diagnostic.csv)

三个正式整包均含校准和评估输入。新目录中重建时，将 TILTED_SPIN_OUTPUT 设为一个已有的空目录，按下列命令执行。主程序先编译单线程 C++ 采样器，逐盒原子发布。脚本和数据均按原物理盒的自由边界定义，不同外域的热力学极限需另行分析。[9 站边长](../output/tilted-cube-probe-spin.L9.npz) · [17 站边长](../output/tilted-cube-probe-spin.L17.npz) · [25 站边长](../output/tilted-cube-probe-spin.L25.npz) · [C++ 原采样器](tilted-cube-probe-spin.cpp) · [归档程序](tilted-cube-probe-spin.py)

~~~sh
uv run --script work/tilted-cube-probe-spin.py
uv run --script work/tilted-cube-probe-spin.py --diagnose
~~~
