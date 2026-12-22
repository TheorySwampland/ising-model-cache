# 在分裂半径磁化率定标下消失的原四点剪切

记 $Q=[-1,1]^3$，沿同一条实际磁矩收敛子列令 $M(s)=K(sQ)$。对[按 $\chi_b$ 定标的三次得分通量][flux]，若
$$
                    s/M(s)\longrightarrow0,\qquad s\downarrow0,       \tag{1}
$$
则其在任一无散度紧支位移上的原磁散度读数趋零。此处 $b/R$ 按原通量构造中的缓慢台阶趋零，外磁源允许重叠，归一化系数 $\lambda$ 固定。若协方差含非零非接触部分，某一对固定分离磁窗的相对平移接触严格非零，于是这一候选漏掉整项。该判定适用于带正接触原子的任意非零传播谱，无需先求四点极限的具体值。

## 将固定根的格点反射移到中点

以 $u_R^2=\chi_R/R^3$ 归一，记 $m_R(x,v)$ 为两个原自旋 $\sigma_x,\sigma_{x+v}$ 与已平滑的外磁源 $F,G$ 的四点累积量除以 $u_R^2$。[固定根的格点反射估计][fold]给
$$
 |m_R(x,v)-m_R(x,Cv)|\le C_{f,g}|v|/R
$$
对每个立方群元素 $C$ 成立。在固定物理紧集与有界 $|v|/R$ 内，其证明的常数统一：反射磁窗的光滑包络与根的紧集可同时选定，平移测试函数的换位只付 $|v|/R$。固定 $s$、$|v|\lesssim sR$ 时可直接使用这一证明。电流的两个交叉配对界还给 $|m_R|\le C_{f,g}$。更高固定磁阶用其[全阶反射版本][fold]及中心化双槽响应，结论相同。

具体取紧支光滑无迹应变 $H=(\nabla h+\nabla h^{\mathsf T})/2$。令 $L^0(t)$ 为[中点展开式 (4)][flux]中的无迹核；它光滑紧支、立方协变，立方轨道平均为零。要估计的是
$$
 I_s=\int dx\,dt\ H(x+st/2):L^0(t)\, C_{fg}(x,x+st),                \tag{2}
$$
$x$ 为第一根的物理位置。先将 $H(x+st/2)$ 换为 $H(x)$，由有界密度及有限一阶核矩，误差为 $O(s)$。对锚定后的量，在格上取位移格 $t=v/(sR)$，格点权重为 $R^{-3}(sR)^{-3}$。立方变换是这张位移格的精确置换；故可以从 $m_R(x,v)$ 减去其整条立方轨道的均值而不改变和。剩下的被积函数由反射界控制为 $C s|t||L^0(t)|$。先固定 $s$，由光滑双测试的磁矩收敛取得 (2) 的连续值，再用上述一致 $O(s)$ 界。这个论证只积分密度，在任何固定切片上都不需给四点分布指定代表元。

## 完整候选及相对平移的差额

[原格完整通量公式][flux]以 $M(s)$ 为分母乘 (2)，中点 Taylor 余项为 $O(s^2/M(s))$；两个跨腿二点乘积的散度也是 $O(s^2/M(s))$，因为卷积 $K*f,K*g$ 在磁窗平移的紧集上光滑。因此两源散度的绝对值至多
$$
                 C\frac{s+s^2}{M(s)}+o_R(1).                         \tag{3}
$$
其中 $o_R(1)$ 在固定 $s$ 先取格点极限，或沿原稿规定的足够缓慢台阶取联合极限。若使用全阶中心化双槽，已包括二点跨对及其余外腿，得到同阶界。对具有正接触原子的谱，$M(s)\ge\gamma>0$；(1) 还允许满足同一小尺度质量条件的无接触谱。

设 $f,g$ 是沿 $e_1$ 前后分离的非负非零小磁窗，取紧支无散度 $h$ 仅在第一窗上等于 $e_1$、在第二窗附近为零。例如在第一窗附近将产生常向量场的线性向量势乘以截断，再取旋度。接触原子在两窗间没有贡献，每一个正 Yukawa 核的定向导数在两支撑差集上严格同号；非零正质量测度积分后，$\langle\Phi(\partial_1 f)\Phi(g)\rangle\ne0$。由 (1)–(3) 原通量极限为零。对于 $M(s)$ 比 $s$ 小的尺度，(3) 不能决定角积分相对于 $M(s)$ 的幅度或符号。多质量 Gaussian 场也可能有严格非零的候选误差，其实际局部 Ward 须使用按质量分辨的另一原格插入。

[fold]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/reflected-shear.md
[flux]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/tangent-four-point.md

平行单元的[正径向核构造](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/positive-shear-kernel.md)也给出这条消失界，并支付可随分裂比变化的内外截断核。
