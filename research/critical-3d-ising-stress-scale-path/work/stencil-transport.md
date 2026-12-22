# 用一个固定格点模板读取原模型的无迹剪切

取 $R=a^{-1}$、$b=\lfloor R^{3/4}\rfloor$、$A_R^2=R^3\chi_R$ 和 $d_R=\chi_R/A_R$。考虑[原条件得分给出的放大剪切][running]。它的对称无迹部分在任意固定磁积 $P=\prod_l X_\sigma(f_l)$ 上等于
$$
 S_R(H;P)=\frac{qR}{\bar w_* b\chi_R}
 \sum_{y,v}H(y/R):b^{-3}K^0(v/b)\,
              \operatorname{Cov}(\sigma_y\sigma_{y+v},P)+o(1).         \tag{1}
$$
其中 $K^0_{ij}(t)=(t_it_j-|t|^2\delta_{ij}/3)F(|t|^2)$ 是原稿给定的光滑径向环形核，$H$ 是光滑紧支测试。式 (1) 使用原稿的 $q,\bar w_*$。这里构造一个真实复制几何记录，每次在固定微观半径 $\sqrt2$ 内读取，在若干不同辅助时刻累加，以同一误差 $o(1)$ 得到 (1) 的全部固定磁阶。和[单一时刻的空间模板](terminal-shear.md)相比，这里支付的是辅助时刻的数目以及有符号系数的增长。

从原 Ising 自旋出发，每个有向最近邻以速率一复制，单祖先半群 $P_u=e^{u\Delta_{\rm lat}}$。在同一几何副本的同一时刻记 $Y_d(x,u)=\eta_u(x-d)\eta_u(x+d)$，并定义
$$
 Z_{ii}=\tfrac12\left(Y_{e_i}-\tfrac13\sum_kY_{e_k}\right),\qquad
 Z_{ij}=Z_{ji}=\tfrac18(Y_{e_i+e_j}-Y_{e_i-e_j})\quad(i<j).
                                                                    \tag{2}
$$
取整数 $m$，下文选有限个 $s_{jm}\in[m,m+1]$、实数 $c_{jm}$。取 $u_j=s_{jm}b^2/2$。再用同一初值的独立复制副本平均，在最大时刻读磁场 $\bar X$。所求的一次几何插入为
$$
 T_R(H)=\frac{qRb}{\bar w_*\chi_R}
       \sum_x H(x/R):\sum_j c_{jm}\,[Z(x,u_j)-\mathbb EZ(x,u_j)].       \tag{3}
$$
存在与测试及原磁子列无关的慢对角 $m(R)\to\infty$，使
$\mathbb E[T_R(H)\prod_l\bar X(f_l)]-S_R(H;P)\to0$。特别地，几何副本上的局部模板无需扩大到原剪切半径 $b$。本结论涉及一次张量插入，允许磁源重叠。

## 一次读取的合流代价

先用原磁腿，固定 $s>0$，令 $u=sb^2/2$。若忽略合流，式 (2) 用两条独立游走作用于原场。设 $p_u$ 是单祖先热核，把端点次序平均。固定 $d$ 时，相对祖先位移的系数恰为
$$
       \tfrac12[p_{2u}(v-2d)+p_{2u}(v+2d)] .
$$
实际单副本和上述替代的差只在两条独立祖先首次相遇时产生。若相遇于时刻 $t\le u$、位置 $z$，给定原态时该差的条件均值为 $1-(P_{u-t}\sigma(z))^2$。对每个非对角分量，相对游走的一个坐标反射交换 $e_i+e_j$ 与 $e_i-e_j$ 的初态；可交换两条游走的该坐标，使中点路径不变。相遇时间及位置完全相同。于是单副本的合流修正对这两个方向逐原构形精确消去。

对角分量需要控制 $e_i,e_j$ 两个方向的修正之差。置 $D$ 为两条独立游走之差，从 $2e_i$ 开始，$\tau$ 为其首次到零的时刻。按 $i,j$ 轴置换得到另一初态。在给定相对路径后，相对坐标沿某一轴的每一步，可以由任一祖先引起，这两种实现等可能且逐步条件独立。中点在该轴因此各以一半概率走 $\pm1/2$。在首次相遇时，每一轴的步数 $N_k(\tau)$ 都是偶数，因起终相对坐标为偶。碰撞位置相对 $x$ 的条件分布遂为三个一维半步卷积的积。置换前后只有 $i,j$ 的步数交换。

记 $H_R(x)=H(x/R)$。对 $x$ 求和，把碰撞中点的位移移到 $H_R$ 上，磁窗保持原位置。两套卷积作用于 $H_R$ 的差，其格点 $\ell^1$ 范数至多 $C_H R|N_i-N_j|$。消掉共同的步数后，其余半步每两步合并，其与恒等的差为该轴格点二阶差分的四分之一。概率卷积收缩 $\ell^1$，且 $\|\Delta_k H_R\|_1\le C_H R$。剩下的磁配对 $\operatorname{Cov}((P_{u-t}\sigma(z))^2,P)$ 由[两条跨对界][cross]控制为 $C_P d_R^2$。这一估计也可在根和热平滑磁窗均截到稍大的物理紧集后使用：固定 $s$ 时越出该集的游走概率超多项式小，可以用自旋有界和测试的幂次范数支付。

无条件下 $N_i(t),N_j(t)$ 是相互独立的速率四 Poisson 过程。在时间段 $[T,2T]$，$T\ge1$，
$$
 \mathbb P(T\le\tau<\infty)\le (P^{\rm rel}_T H_{\rm hit})(2e_i)
 \le C T^{-1/2}.
$$
这里 $H_{\rm hit}(r)\le C/(1+|r|)$，第二步用相对热核。由 Poisson 指数鞅，$\sup_{t\le2T}|N_i(t)-N_j(t)|$ 超过 $C\sqrt T\log(2+T)$ 的概率小于 $C_k T^{-k}$（可按固定 $k$ 取常数）；其二阶矩为 $O(T)$。分割事件并用 Cauchy–Schwarz，每个倍增时间段贡献至多 $C\log(2+T)$，故
$$
 \mathbb E[1_{\tau\le u}|N_i(\tau)-N_j(\tau)|]\le C\log^2(2+u).
$$
因为 $R^3d_R^2=\chi_R$，式 (3) 的一次对角读取和独立祖先之间的带符号误差至多 $C_{H,P}(b/R)\log^2(2+u)+o(1)$。最近邻初态在三维有正的最终合流概率，直接按这个概率取绝对值不能支付 (3) 的放大。

## 独立祖先的核

令 $J(A,B)$ 是式 (2) 的两条独立祖先在 $x+A,x+B$ 的有符号联合系数，端点已平均。由 $p_u\otimes p_u$ 沿 $(-d,d)$ 的对称二阶差分，
$$
 \sum_{A,B}(1+|A|+|B|)^k |J(A,B)|
       \le C_k(1+u)^{(k-2)/2},\qquad k=0,1,2 .
$$
例如将每个固定步长差分写成坐标一阶差分之和，将两次差分分配给时间 $u/2$ 的两个热卷积；单轴热核的加权一阶差分界见[面对角核](reflected-plaquette.md)。这些估计同样给出固定 $s$ 时在 $|A|+|B|> b\log R$ 外的超多项式尾界，可直接借助未差分的热核尾界。

固定 $y=x+A,v=B-A$。$J(A,B)=J(-B,-A)$，故测试权与其关于 $y+v/2$ 对称的权可平均。用 $H((y+v/2)/R)$ 替代的格点绝对和代价至多 $C_H R |A+B|^2$。再以两端测试的平均替代中点，代价至多 $C_H R |v|^2$。相对核为偶，端点互换后两项总和相等。乘式 (3) 的系数、两跨对界及二阶矩，重新锚定的总误差为 $O(b/R)$。

记 $J_{\rm rel}(v)=\sum_A J(A,A+v)$。在固定 $s$ 和各分量上，
$$
 \sum_v(1+|v|/b)\left|b^2J_{\rm rel}(v)-
       b^{-3}(\partial_i\partial_j)^0 p_s(v/b)\right|\longrightarrow0,   \tag{4}
$$
$p_s(t)=(4\pi s)^{-3/2}e^{-|t|^2/(4s)}$，上标零表示减去迹的三分之一。事实上相对核为 $p_{2u}$ 的上述有限移位，轴向对称移位 $\pm2d$ 的二阶 Taylor 系数为 $2(d\cdot\nabla)^2$，故 (2) 正给 (4) 的系数。严格地，将 Fourier 变量放大为 $\xi=bk$，中心差分乘子乘 $b^2$ 后在有界频域一致趋于相应二阶符号。格热乘子为 $\exp[-2s b^2\sum_l(1-\cos(\xi_l/b))]$，它及乘差分后的任意固定阶导数均有一致的多项式乘高斯上界。用原点附近截断、对其补集作周期积分分部即可得带任意固定空间多项式权的局部极限定理，进而得 (4)。

设 $M(y,v)=\operatorname{Cov}(\sigma_y\sigma_{y+v},P)$。在固定紧集上，[立方反射估计][ref]给 $|M(y,v)-M(y,Ov)|\le C_P d_R^2 |v|/R$，$O$ 为有符号坐标置换；对 $|v|\le b\log R$ 可直接用其同一光滑源包络。两端核都是立方协变无迹矩阵，每个立方轨道上的矩阵和为零。因而用两核之差替代 (1) 中的归一化核，混合插入误差至多为 (4) 左边乘 $C_{H,P}$ 再加 $o(1)$。反射抵消支付了 $R/b$ 的放大。

## 选择时刻，保持同一磁场

令 $Q_{ij}(t)=t_it_j-|t|^2\delta_{ij}/3$。连续核为 $(\partial_i\partial_j)^0p_s=Q_{ij}p_s/(4s^2)$。任意固定开区间内的 $s>0$ 所给的径向因子，其实线性包在所需加权范数中稠密。令 $z=|t|^2$，相应一维权为 $z^{3/2}(1+\sqrt z)dz$。若一个有界对偶函数湮灭所有该区间中的 $e^{-z/(4s)}$，则乘此权的 Laplace 变换在正半平面解析、且在一段实区间上为零。解析唯一性及 Fourier 唯一性（先乘 $e^{-z}$）给出对偶函数几乎处处为零。于是对每个整数 $m\ge1$ 可在 $(m,m+1)$ 中取有限个时刻，同一组系数同时使
$$
 \left\|K^0-\sum_j c_{jm}(\partial_i\partial_j)^0p_{s_{jm}}\right\|_
             {L^1((1+|t|)dt)}\le1/m                                   \tag{5}
$$
成立（矩阵范数）。对固定 $m$，格样本的加权和收敛至该积分，反射界再次支付放大，得到误差上极限 $C_{H,P}/m$。

磁副本数取 $\lceil R^{24}\rceil$。将其平均磁腿换为条件均值 $X_\sigma(P_{u_{\max}}f)$，固定 $p$ 的条件 $L^p$ 误差至多 $C_{p,f}R^3/(A_R R^{12})$。条件均值的矩一致有界，式 (3) 的确定性绝对值至多 $C_H R^4 b\sum_j |c_{jm}|/\chi_R$，逐腿替换的误差趋零。对这些热平滑源使用上述原磁腿证明，常数由固定光滑半范数控制。其与原测试的差在相同半范数下为 $O_m(b^2/R^2)$；在固定稍大的紧集以外截断只花超多项式误差。由 (1) 的一致多线性界，换回原磁腿后同样得到 (5) 的误差上界。对固定的紧集、磁阶及有界的测试半范数逐类作慢对角，令 $m=m(R)\to\infty$，$m\le\log R$，且时刻数 $J_m$ 与 $\sum_j|c_{jm}|$ 均为 $R^{o(1)}$。这证明 (3)，保留同一原磁子列。

有符号合成的振幅无法一致有界。对任一非零分量及其 Fourier 值非零的固定频率 $\xi\ne0$，(5) 要求 $\sum_j|c_{jm}|\ge c_\xi e^{m|\xi|^2}$。非零紧支核在任意远的频带有非零值，故 $m^{-1}\log\sum_j|c_{jm}|\to\infty$。对一个固定非对角测试，最后时刻的箭头噪声甚至使这个实际读数在普通概率下不紧，证明见[单副本方差和区间概率](stencil-variance.md)。

同一几何副本记录的局部联合律也可比较。在有限个格点和上述时刻反向追踪，到最早记录时刻时尚有至多 $k$ 条祖先，$k$ 为所读时空点总数。更早的箭头独立，故[单时刻多祖先界](voter-transport.md)逐条件适用，至平衡 voter 过程在**相同时间差**记录的总变差距离至多 $Ck^2/\sqrt{u_{\min}}$。对格边长 $R^\alpha$ 的方块，$k=O(J_m R^{3\alpha})$，每个固定 $\alpha<1/8$ 都使此界趋零。式 (3) 的混合矩比较来自带符号核证明，不能用这个总变差界乘无界记录代替。并行的[原格缩窗检验](https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/dilated-contact.md)已在所选的一条实际磁子列上给出一对固定分离测试，使这个候选的差额至少为接触绝对值的一半。因此上述终端代表在同一测试上继承这一差额。按分裂半径的磁化率重新定标后得到另一候选，其完整散度的输运另见[磁化率定标](susceptibility-transport.md)。

[running]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/running-shear.md
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/two-cross-contact.md
[ref]: https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/reflected-shear.md
