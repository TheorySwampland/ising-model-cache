# 从一个自旋样本恢复全实尺度的场律与混合矩

在原三维最近邻零场临界自由 Ising 态中，固定任意 $\epsilon>0$。取 $R\in[2^j,2^{j+1})$，$L_j=j^{1/2+\epsilon}$，$D_j=\lceil 2^jL_j\rceil$，把 $[0,D_j)^3$ 内每个整数点 $z$ 当作观察中心。只读取一份自旋在 $E_j=[-D_j,2D_j]^3$ 中的值，盒外补零。置
\[
 M_{R,z}(f)=\sum_{x\in E_j} f((x-z)/R)\sigma_x,\qquad
 \widehat V_R=\operatorname{av}_z M_{R,z}(\psi)^2 .
\]
让 $\widehat\mu_R$ 给每个场 $f\mapsto M_{R,z}(f)/\sqrt{\widehat V_R}$ 相同的权重。分母偶然为零时可任意定义。以 $V_R$ 表示固定原窗在无限体积的真实方差，$\mu_{1/R}$ 表示题设场律。

在一个概率一的事件上，$\widehat V_R/V_R\to1$。沿**所有实半径**，样本经验场律和真实场律具有同一子列收敛行为：任一 $R_n\to\infty$ 上，只要一方弱收敛，另一方就弱收敛到相同的强 $\mathcal S'$ 场律。对任意固定阶数和 Schwartz 源，同列上经验与真实混合矩之差也趋零。上述概率一事件对半径列、探针及阶数共同成立；因此还可在读完样本后选半径。单一样本所需要的观测盒边长为 $O(R(\log R)^{1/2+\epsilon})$，并由样本本身给出原窗归一化。全尺度唯一性等价于该样本经验场律沿全实尺度有极限；经验场可能具有多个聚点。

## 平移估计与两种观测

先按 $b_R=1/\sqrt{V_R}$ 归一，简记 $X_z(f)=b_R M_{R,z}(f)$。以 $t=\log(R/2^j)\in[0,\log2]$ 参数化各段，固定该段的盒和中心。则 $\partial_tX_z(f)=X_z(v)$，其中 $v=(\partial_t\log b_R)f-u\cdot\nabla f(u)$，$|\partial_t\log b_R|\le C$ 由[窗方差比较](window-holder.md)。下文用同一确定正包络 $w(u)=(1+|u|)^{-8}$ 支配 $f$ 和 $v$，一般 $f$ 乘以相应 Schwartz 半范数。对任意两中心，包络的原协方差有一致界
\[
 K(z,z')\le C(1+|z-z'|/R)^{-1},\qquad
 \operatorname{av}_{z,z'}K(z,z')^k\le C L_j^{-k}\quad(k=1,2).                \tag{1}
\]
事实上，把包络分割在尺度 $R$ 的单位宏观立方格。每对格块在近处用自方差，在远处用[滑动红外界](fk-response-law.md)；核 $(1+|u|)^{-1}$ 与两份格点衰减 $(1+|m|)^{-8}$ 卷积，仍至多 $C(1+|u|)^{-1}$。删去 $E_j$ 外权重只会减少正源协方差。加权和的所有固定阶矩一致有界，尾界为 $C\exp(-c B^2)$：对带符号源用零场偶矩逐项取绝对值，再以 GHS 正源矩母界或 Wick 配对上盖。

若 $P$ 为至多两个变量中的固定次数多项式、在同时翻号下为偶，则
\[
 \operatorname{Var}\operatorname{av}_z P(X_z(f),X_z(v))
      \le C_P L_j^{-2}[1+\log(2+L_j)]^{C_P}.                               \tag{2}
\]
各探针受上述共同包络控制时常数一致。将每个坐标用奇光滑截断映射限制在 $[-2B,2B]$，在 $[-B,B]$ 上取恒等，取 $B=\sqrt{C_P'\log(2+L_j)}$。截断后的 Hessian 按 $B$ 的固定幂增长。对两个中心应用[偶磁观测的协方差界 (1)](even-window-correlation.md) 再用 (1)；截断误差的 $L^2$ 范数由逐窗尾界控制，取 $C_P'$ 充分大即得 (2)。对 $\cos X_z(f)$ 可直接用有界 Hessian，省去对数因子。

对 $F=\operatorname{av}_z\sin X_z(f)$ 需要保留颜色。在给定 FK 后 $F$ 的颜色均值为零，翻转簇 $C$ 的符号使 $F$ 改变至多 $2a_C$，其中 $a_C=\operatorname{av}_z b_R\sum_{x\in C\cap E_j}w((x-z)/R)$。独立符号的有界差分不等式给 $\mathbb E_{\rm col}|F|^4\le C(\sum a_C^2)^2$。由条件 Jensen 及四点配对，
\[
 \mathbb E(\textstyle\sum a_C^2)^2
 \le \mathbb E(\textstyle\sum_C a_C\sigma_C)^4
 \le 3(\operatorname{av}_{z,z'}K(z,z'))^2\le C/L_j^2,                        \tag{3}
\]
其中 $\sigma_C$ 是原簇颜色。(2)、(3) 的误差可在 $j$ 上求和。

## 一致控制实半径及场的紧性

对任一受上述包络控制的 $f$，令 $T_{j,f,p}(t)=\operatorname{av}_z X_z(f)^{2p}$，$p\ge1$。其导数等于 $2p\operatorname{av}_z X_z(f)^{2p-1}X_z(v)$。这两个多项式都是偶的。由一维 Sobolev 不等式，
\[
 \mathbb E\sup_t|T_{j,f,p}(t)-\mathbb E T_{j,f,p}(t)|^2
      \le C_p L_j^{-2}[1+\log(2+L_j)]^{C_p}.                                 \tag{4}
\]
特别地，应用于 $f=\psi,p=1$ 后，充分大 $j$ 使每个中心的固定原窗都在观测盒内；(4) 及 Borel–Cantelli 即给 $\widehat V_R/V_R\to1$，对每个尺度段一致。

为取得整场的共同紧性，取三维实 Hermite 基 $e_\nu$。有某固定 $a$，使 $f_\nu=e_\nu/[C(1+|\nu|)^a]$ 及上述 $v_\nu$ 全都受 $w$ 控制。此多项式增长界由坐标和偏导的 Hermite 升降递推及固定阶 Sobolev 上界得到。设 $w_\nu=c(1+|\nu|)^{-5}$、$\sum w_\nu=1$，定义负阶 Hilbert 范数 $\|u\|_-^2=\sum w_\nu |u(f_\nu)|^2$。对 (4) 用 $L^2$ 三角不等式作加权和，再用 Jensen 及每个单窗的矩上界，得到几乎处处对每个 $p\ge1$ 有
\[
 \sup_{j\ \mathrm{large}}\ \sup_t\ \operatorname{av}_z\|X_z\|_-^{2p}<\infty .
\]
具体地，右端所需的上盖是 $\sum w_\nu T_{j,f_\nu,p}$，其确定均值一致有界，中心化的段上确界满足同一可求和二阶矩估计。这个 Hilbert 范数的球在多降两阶的 Hermite 空间中相对紧（坐标尾由降阶权重一致截断），该空间连续嵌入强 $\mathcal S'$。同一紧性和矩界对真实场律也成立，用无限窗的逐源矩界即可。因而在每条半径列上，两族概率律均可在同一可分 Hilbert 空间提取弱收敛子列，且每组 Schwartz 混合矩均一致可积。

取可数稠密的实光滑紧支测试函数族，含其有理线性组合；在每段的可数稠密 $t$ 上，用 (2)、(3) 和 Borel–Cantelli。于是几乎处处每个这样的时刻、探针上，经验特征函数与真实特征函数之差随 $j$ 趋零。对固定 $f$，经验特征函数在 $t$ 的导数绝对值至多 $(\operatorname{av}_z|X_z(v)|^2)^{1/2}$。上式的共同 Hilbert 矩界及 $v$ 的确定 Schwartz 对偶范数一致有界，故导数在全段一致有界；真实特征函数亦然。由稠密性，两特征函数之差对每个探针在整个尺度段一致趋零。这里固定紧支测试在大 $j$ 时完全位于 $E_j$，因此无需为截掉的自旋支付误差。任何联合提取的两个弱极限有相同特征泛函，必为同一场律。最后以 $\widehat V_R$ 替换 $V_R$，由已证比值和 Hilbert 矩界不改变结论。此证明没有对同一盒内高度重叠的平移样本作独立假设。
