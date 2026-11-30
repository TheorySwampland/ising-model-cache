# 临界二次倾斜热浴的轨迹熵与回到有界磁化区间的时间

2026-11-30，作者推导。比较同一初态的两种速率一逐点热浴，在真实自旋翻转的轨迹上确定常数因子以内的相对熵。沿 \(D_R\to0\) 的假设序列，本文还给出轨迹可区分时间与大磁化回返时间的定量分离。

## 磁化与秩一扰动

采用[题面](../input/problem.md)。固定大 \(R\)，记 \(a_x=\varphi(x/R)/\sqrt{V_R}\)、\(V_R=\mathbb E_\mu M_R(\varphi)^2\)、\(Y=\sum a_x\sigma_x\)、\(D=3-\mathbb E_\mu Y^4\)，并记
\[
 A=\sum_x a_x,\quad a_*=\max_x a_x,\quad S=\sum_x a_x^2,\quad
 \epsilon=(D/3)^{1/4},\quad d\nu=e^{Y^2/2}d\mu/Z .
\]
对每个非空探针 \(D>0\)：有界、方差为一的 \(Y\) 不能具有纯高斯的 Lee–Yang 乘积。在同一尺度与同一模型中引入辅助量 \(H\)，联合测度正比于 \(e^{-h^2/2+hY}dh\,d\mu\)。给定自旋，\(H=Y+G\)，其中 \(G\) 是独立标准正态。给定 \(H=h\)，自旋服从原态施加局部外场 \(h a_x\) 的测度 \(\mu_h\)。

记 \(M(h)=\mathbb E_\mu e^{hY}\)。Lee–Yang 乘积估计给出
\[
 e^{-u^4/8}\ \le\ e^{-h^2/2}M(h)\ \le\
 (1+u^2/2)e^{-u^2/2},\qquad u=\epsilon h .
 \tag{1}
\]
这是已有的零点估计；积分得到 \(\epsilon Z\asymp1\)。辅助场 \(\epsilon H\) 的密度夹在 (1) 两端各乘一个绝对正常数之间。因此 \(\mathbb E_\nu Y^2\asymp\epsilon^{-2}\)，且 \(\mathbb E_\nu|\epsilon Y|^k\le C_k\)。前者用 \(\mathbb E H^2=1+\mathbb E_\nu Y^2\) 和 (1) 的二阶矩上下界；当 \(\epsilon\) 远离零时还用 \(\mathbb E_\nu Y^2\ge\mathbb E_\mu Y^2=1\)，由 \(Y^2\) 和其递增指数的协方差非负即得。各阶上界也可条件于 \(Y\) 使用 Jensen（\(k\ge1\)）。同一密度上界给出
\[
 \nu(|Y|\le b)\le C(b+1)\epsilon,\qquad b\ge0.
 \tag{2}
\]
因为 \(|Y|\le b, |G|\le1\) 蕴含 \(|H|\le b+1\)。这里与后文均保留平方倾斜前的归一化。[已有乘积估计 (7)](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md) · [Curie–Weiss 扰动的文献来源](https://arxiv.org/abs/2111.05146)

## 临界态给出的绝对时间窗

令 \(m_+(s)\) 为精确临界铁磁模型在均匀正场 \(s\) 下的无穷体积加态磁化。定义 \(q_R=m_+(A a_*)\)。紧支撑探针的方差下界 \(V_R\ge c_\varphi R^{13/3}\) 给出 \(a_*\le CR^{-13/6}\)、\(A\le CR^{5/6}\)、\(S\le CR^{-4/3}\)。因此 \(A a_*\to0\)，由临界自发磁化为零及加态的右连续性，\(q_R\to0\)。前述方差下界来自仓库对公开两点不等式的推导，可在探针取正下界的小立方体内应用。[磁化率推导](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) · [临界磁化连续性](https://arxiv.org/abs/1311.1937) · [公开两点界](https://arxiv.org/abs/2404.05700)

在 \(0\le h\le A\) 上，铁磁外场比较给 \(m(h)=\mathbb E_{\mu_h}Y\le A q_R\)，因为每点受到的场至多 \(A a_*\)。在 \(h_R=2A q_R\) 处，充分大尺度有 \(0<h_R\le A\)，从而 \(h_R-m(h_R)\ge h_R/2\)。Lee–Yang 乘积在每个实 \(h>0\) 给 \(h-m(h)\le D h^3/6\)，故
\[
 D\ge\frac{3}{4A^2q_R^2},\qquad
 S\epsilon^{-2}\le 2SAq_R=O(R^{-1/2}q_R).
 \tag{3}
\]
取 \(q_R=1\) 并改用 \(h=2A\) 及硬上界 \(m(h)\le A\)，也能得到不使用临界连续性的较弱界。式 (3) 的尺度增益没有消去 \(A^2\)。[外场响应比较 CA9](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)

## 实际翻转路径的代价

在时间区间 \([0,T]\)，令 \(Q_T\) 为 \(\nu\) 的平稳热浴，\(P_T\) 为从**同一个 \(\nu\) 初态**运行的原零场热浴。记 \(u_x=\beta_c\sum_{z\sim x}\sigma_z\)，\(c_x(u)=(1-\sigma_x\tanh u)/2\)，\(\delta_x=a_x(Y-a_x\sigma_x)\)。两过程在相同记录上的跳率分别为 \(b_x=c_x(u_x+\delta_x)\) 和 \(c_x=c_x(u_x)\)。\(D,Q_T,P_T\) 均对应最初选定的同一个 \(R\)。

只有有限个 \(a_x\ne0\) 的点的率函数不同。轨迹对数似然为
\[
 \ell_T=\sum_x\int_0^T \log(b_x/c_x)\,dN_x-\int_0^T\sum_x(b_x-c_x)\,dt ,
 \tag{4}
\]
其中 \(N_x\) 数实际自旋翻转，各率取跳前值。这是在原点过程上用有限组有界正强度作换测度的似然：逐个实际跳时乘强度比，等待区间乘补偿指数。固定 \(R,T\) 时仅有限个改变强度的点，率比有界，密度随机指数为真鞅；换测度后的全部点具有目标强度，有限支撑耦合加最近邻有界率的图形构造给出唯一律。由此可直接取无限体积自由态，无需将有限盒动量界认作无限体积结论。

充分大 \(R\) 时 \(\sup|\delta_x|\le a_*(A+a_*)=o(1)\)，且 \(|u_x|\le6\beta_c\)。在这段固定紧区间内 \(c_x\) 正且与零、一分离，导数的绝对值也有正下界。于是 \(b_x\log(b_x/c_x)-b_x+c_x\asymp(b_x-c_x)^2\asymp\delta_x^2\)，常数只依赖 \(\beta_c\)。在 \(Q_T\) 下取 (4) 的期望，用平稳性得到
\[
 {\rm KL}(Q_T\Vert P_T)\asymp
 T\sum_xa_x^2\mathbb E_\nu(Y-a_x\sigma_x)^2
 \asymp TS\,\mathbb E_\nu Y^2
 \asymp TS/\epsilon^2 .
 \tag{5}
\]
第二个比较由 \((y-z)^2\ge y^2/2-z^2\)、\(\mathbb E_\nu Y^2\ge1\) 和 \(a_*=o(1)\) 得到，上界相同。Pinsker 不等式与 (3) 给出 \(\|Q_T-P_T\|_{\rm TV}\le C(TS/\epsilon^2)^{1/2}\)。特别地，两种自旋路径在 \(T=R^{1/2}\) 上的全变差趋零。这个时间窗比较了整个格点过程；若把 \(P_T\) 的初态改成 \(\mu\)，还要计入初始密度代价。

还有一个反方向。在 \(D_R\to0\)、\(TS/\epsilon^2\to\infty\) 时，全路径总变差趋一。令
\[
 B_T=\int_0^T\sum_x(\sqrt{b_x}-\sqrt{c_x})^2\,dt .
\]
它逐点可与 \(\int\sum\delta_x^2\) 比较。取 \(v=(TS/\epsilon^2)^{-1/4}\)，由 (2) 和平稳性，\(|Y_t|\le 1+v/\epsilon\) 的时间占比在 \(Q_T\) 下依概率趋零。在其余时间 \(|Y_t-a_x\sigma_x|\ge v/\epsilon\)；于是 \(B_T\to\infty\) 依概率成立。将强度 \(b_x\) 改为 \(\sqrt{b_xc_x}\) 的似然公式给 \(\mathbb E_Q e^{-\ell_T/2+B_T/2}=1\)，所以 \(Q_T(\ell_T\le k,B_T\ge b)\le e^{(k-b)/2}\)。每个固定 \(k\) 的 \(Q_T(\ell_T>k)\to1\)，而 \(P_T(\ell_T>k)\le e^{-k}\)。令 \(k\to\infty\) 即得。这里区分的是两个更新规则；同一观察投影后的轨迹仍可能比较接近。

## 向固定磁化区间回返

固定 \(K>0\)，记 \(\tau_K=\inf\{s\ge0:|Y_s|\le K\}\)。对于 \(Q_T\) 的平稳可逆热浴，
\[
 \mathbb E_Q\sup_{s\le T}|Y_s-Y_0|^2\le C TS .
 \tag{6}
\]
事实上 \(Y\) 是有界柱函数，\(\mathcal E_\nu(Y,Y)=\frac12\sum_x\mathbb E_\nu b_x(2a_x)^2\le2S\)。前向 Dynkin 鞅与在 \([0,T]\) 上反向的 Dynkin 鞅在相减时消去漂移，\(2(Y_s-Y_0)\) 为前向鞅增量与对应反向鞅增量之差。两鞅的末端二阶矩均为 \(2T\mathcal E_\nu(Y,Y)\)，对两者用 Doob 极大不等式即得 (6)；跳时由左右极限得到同一上界。

按起始位置分拆，任意 \(b>0\) 有 \(Q_T(\tau_K\le T)\le C(K+b+1)\epsilon+CTS/b^2\)。对 \(b\) 优化，
\[
 Q_T(\tau_K\le T)\le C(K+1)\epsilon+C(TS\epsilon^2)^{1/3}.
 \tag{7}
\]
若 \(D_R\to0\)，要保持某个固定的正回返概率就需要 \(TS\gtrsim\epsilon^{-2}\)。此时 \(TS/\epsilon^2\gtrsim D_R^{-1}\)，(5) 及其总变差反向结论适用。小代价的原热浴全路径移植与高斯假设下的典型回返，所需时钟相差至少 \(D_R^{-1}\) 的量级。待解的静态问题仍是 \(\nu(|Y|\le K)\) 在无界尺度上有正下界。若能独立证明在上述短时窗内有正的回返概率，(7) 会给出反证；全路径比较本身还未提供这种概率。
