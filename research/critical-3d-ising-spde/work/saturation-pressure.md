# 临界竖键的压力与格点 Langevin 的慢重叠

2026-11-30，作者推导。在 $p_*<3/2$ 的严格二点记录上，真实双层配分函数在临界竖键处满足 $Z(1)\asymp D_R^{-1/4}$。令 $d=D_R\to0$。在 $|\gamma-1|\le c\sqrt d$ 的窗口里，单层磁化方差为 $\asymp d^{-1/2}$，总竖键读数的方差为 $\asymp d^{-1}$。用原双层格点 Langevin 扩散读出两块相离窗口的重叠，其连通协方差在 $c\chi_R^2/(R^3d)$ 的时间内仍有 $c'/d$ 的下界。以下先给出有限图的压力不等式，再用严格记录控制其常数。

## 只将一层作 Wick 比较

取[题面](../input/problem.md)的单位方差磁化 $Y=a\cdot\sigma$，$G_{ij}=\mu(\sigma_i\sigma_j)$，$F=Ga$，$w_i=a_i/F_i$，只在 $I=\{a_i>0\}$ 上取矩阵。写 $W=\operatorname{diag}w_i$，$T=W^{1/2}GW^{1/2}$，$e=G^{1/2}a$ 及 $H=G^{1/2}WG^{1/2}$。$\|e\|_2=1$，$He=e$，$H,T$ 有相同的特征值 $1=\lambda_1\ge\lambda_2\ge\cdots\ge0$。两份独立自旋的重叠为 $O=\sum_{i\in I}w_i\sigma_i^1\sigma_i^2$，$Z(\gamma)=\mu^{\otimes2} e^{\gamma O}$，$\nu_\gamma$ 为相应双层平衡态。严格记录给出常数 $b\in(0,1)$、$g>0$ 和 $M<\infty$，使得

$$
 G_{ij}\ge bF_iF_j,\qquad \lambda_2\le1-g,\qquad
 \operatorname{tr}(T^2)\le M .
 \tag{1}
$$

可适当减小 $b$，留出逐项不等式的余量。固定 $R$ 时，有限自由盒可用本盒二点函数作全部归一化，或先取零场局部弱极限后加有限支撑的竖键。[原竖键及严格记录的两点估计](vertical-response.md)

给定非负实场 $h a$，写 $M(h)=\mu e^{hY}$，$\mu_h=e^{hY}\mu/M(h)$。对任意标号格点表 $A$，允许重复，有

$$
 0\le\mu_h\Big(\prod_{r\in A}\sigma_{i_r}\Big)
 \le \mathbb E\prod_{r\in A} X_{i_r},\qquad X\sim N(hF,G).
 \tag{2}
$$

证明中先对零场偶数个标号，指定首根 $i$。其矩至多为把 $i$ 与其它每一根 $j$ 配对后，$G_{ij}$ 乘余下真实自旋矩的和。对互异根，这是把有根及空源电流叠加，在 $i$ 的分量中至少还有一根，逐根作并集上界并换源。若 $i$ 有相同格点的另一标号，与它配对的一项已经等于原矩。其它格点的重复标号按奇偶约去后再使用互异根的论证。将 $e^{hY}$ 展开，每次只选择 $A$ 中的一根来配对。与场展开中的标号配对后，指数系数给 $hF_i$，余下还是原场指数。与 $A$ 的另一标号配对给 $G_{ij}$。零场奇矩为零，全部偶矩及场系数非负，对 $|A|$ 归纳得到 (2)。[Aizenman–Duminil-Copin，换源引理及式 (3.7)](https://arxiv.org/pdf/1912.07973)

为同时控制磁化尾，加入 $\eta Y_1^2/2$，$\eta\ge0$。在原始格点标号上展开 $e^{\gamma O+\eta Y_1^2/2}$，以零场 Wick 上界替换第二层的矩，第一层的每一项仍非负。积掉该高斯层后得到

$$
 Z(\gamma,\eta):=\mu^{\otimes2}e^{\gamma O+\eta Y_1^2/2}
 \le \mu\exp\!\left[\tfrac12\sigma^{\mathsf T}
              (\gamma^2 WGW+\eta aa^{\mathsf T})\sigma\right].
 \tag{3}
$$

由 (1)，$B=WGW-baa^{\mathsf T}$ 逐项非负。$S=G^{1/2}BG^{1/2}=H^2-bee^{\mathsf T}$ 在 $e$ 上的特征值为 $1-b$，其余为 $\lambda_j^2$。对 $(\gamma^2 b+\eta)Y^2/2$ 作一维高斯积分，在给定的 $h$ 下用 (2) 处理剩余的 $\gamma^2\sigma^{\mathsf T}B\sigma/2$。当 $h<0$ 时用全体自旋翻转，剩余二次型为偶函数。令 $k_\gamma=1-\gamma^2(1-b)$，$\Delta(h)=h^2/2-\log M(h)$。对 $\gamma^2\|S\|<1$ 且 $\gamma^2b+\eta>0$ 有

$$
 Z(\gamma,\eta)\le
 \frac{\det(I-\gamma^2 S)^{-1/2}}{\sqrt{2\pi(\gamma^2 b+\eta)}}\!
 \int_{\mathbb R}\!
 \exp\!\left[-\Delta(h)-
 \frac{1-\gamma^2-\eta}{(\gamma^2 b+\eta)k_\gamma}\frac{h^2}{2}\right]dh .
 \tag{4}
$$

确实，$N(hF,G)$ 上剩余二次型的高斯积分给行列式，并给指数 $h^2\gamma^2(1-b)/(2k_\gamma)$。再计入 $M(h)$ 与高斯积分密度即得 (4)。特别地，在 $\gamma=1,\eta=0$ 精确消去了标量二次项，得到有限图估计

$$
 Z(1)\le
 \frac1b\prod_{j\ge2}(1-\lambda_j^2)^{-1/2}\,
           \mu e^{Y^2/2}.
 \tag{5}
$$

因此整个稳定模行列式只付固定因子。其余部分取的是同一原自旋的临界二次倾斜。在严格记录、$\gamma\le1$ 时，本单元另有通过整层条件均值及双向相对熵得到的 $Z(1)\asymp d^{-1/4}$ 与磁化方差比较。(4) 同时保留可改变的标量二次项，以下用它穿过临界强度并改变局部竖键。[整层条件均值、秩一律与互信息 (1a)–(1c)](collective-mode.md)

## 穿过临界强度的窗口

Lee–Yang 乘积给 $\psi(h^2\sqrt{d/12})\le\Delta(h)\le d h^4/24$，其中 $\psi(x)=x-\log(1+x)$。故在 $|\gamma-1|+\eta\le c_0\sqrt d$ 时，取只依赖 (1) 的足够小 $c_0>0$，即使 (4) 的剩余二次项变为正增长，它也至多用掉 $h^2\sqrt{d/12}$ 的一半。积分为 $O(d^{-1/4})$。另一方面，对每个固定 $L>0$，$Z(1-L\sqrt d)\ge c_L d^{-1/4}$，来自沿 $Y_1Y_2$ 的张量投影。非负竖键的配分函数随强度递增。由此在 $|\gamma-1|\le c_1\sqrt d$、$c_1<c_0/4$ 时，

$$
 Z(\gamma)\asymp d^{-1/4},\qquad
 \mathbb E_{\nu_\gamma}e^{c_1\sqrt d\,Y_k^2}+
 \mathbb E_{\nu_\gamma}e^{c_1\sqrt d\,|O|}\le C .
 \tag{6}
$$

第二项用 $Z(\gamma\pm c_1\sqrt d)/Z(\gamma)$ 的和。单层方差、跨层磁化及总竖键的已知下界在 $1-L\sqrt d$ 处成立，GKS 将其向上转移。因此 (6) 给 $\nu_\gamma(Y_k^2)\asymp\nu_\gamma(Y_1Y_2)\asymp\nu_\gamma(O)\asymp d^{-1/2}$，特别包括由二点数据单独设定的 $\gamma=1$。[投影、Lee–Yang 估计和原竖键响应下界 (1)–(6)](vertical-response.md)

总重叠在这个量级上也有真正的涨落。写 $U=\sqrt d\,O$。对所有充分小 $d$，有常数 $K,c_2>0$ 使

$$
 \nu_\gamma(0\le U\le x)\asymp\sqrt x
       \quad(K\sqrt d\le x\le c_2),\qquad
 \operatorname{Var}_{\nu_\gamma}(O)\asymp d^{-1}.
 \tag{7}
$$

为证，取 $L_0\le L\le c/\sqrt d$，$L_0>2+2c_1$，固定小 $c$，则 $\gamma-L\sqrt d\in[1/2,1]$。亚临界行列式上界及标量投影下界各给一侧，于是

$$
 \mathbb E_{\nu_\gamma}e^{-LU}
       =Z(\gamma-L\sqrt d)/Z(\gamma)\asymp L^{-1/2}.
$$

其中 $U<0$ 对该期望的贡献至多 $1/Z(\gamma)\le C d^{1/4}$，直接在零竖键测度下使用 $\gamma-L\sqrt d\ge0$ 即可。取固定大 $A$，$U>A/L$ 的贡献至多 $e^{-A/2}\mathbb E e^{-(L/2)U}\le C e^{-A/2}/\sqrt L$。对 $L\le c'/\sqrt d$ 取 $c'$ 充分小，再用 $L=A/x$ 得 (7) 的区间概率下界。上界用 $L=1/x$ 及 $1_{0\le U\le x}\le e e^{-LU}$。取小的固定 $x$，在 $[0,x]$ 有固定正质量；由 $\nu_\gamma(U)\ge c$ 和 (6) 的二阶矩，在某固定正距离之外也有固定正质量。这给方差下界，上界已在 (6) 中。

## 竖键响应的空间分布

令 $\pi_i=a_iF_i$，其和为一。对任意确定的 $|f_i|\le1$、$\sum_i\pi_i f_i=0$，及 $O_f=\sum_i w_i f_i\sigma_i^1\sigma_i^2$，有

$$
       \mathbb E_{\nu_\gamma}\exp\big[c d^{1/4}|O_f|\big]\le C .
 \tag{8}
$$

常数对随尺度改变的窗和符号同样一致。取 $V_s=W(\gamma I+s\operatorname{diag} f)$。当 $|s|$ 小且 $\gamma$ 近一，所有竖键非负，$V_s G V_s-baa^{\mathsf T}$ 也逐项非负，这里使用 (1) 留出的余量。保持同一个普通磁源和同一秩一系数 $b$，照 (3)–(4) 上盖其配分函数。此时剩余算子、积分中的二次系数分别为

$$
 S_{\gamma,s}=(G^{1/2}V_s G^{1/2})^2-bee^{\mathsf T},\qquad
 A_{\gamma,s}=b^{-1}-e^{\mathsf T}(I-S_{\gamma,s})^{-1}e .
$$

于是积分被积函数为 $e^{-\Delta(h)-A_{\gamma,s}h^2/2}$，前因子为 $\det(I-S_{\gamma,s})^{-1/2}/\sqrt{2\pi b}$。这个高斯积分只要求 $\|S_{\gamma,s}\|<1$。在原坐标对剩余二次型作 Wick 比较使用的是系数逐项非负。记 $H_f=G^{1/2}W\operatorname{diag}(f)G^{1/2}$，则 $-H\preceq H_f\preceq H$，$\|H_f\|\le1$。基点 $(1,0)$ 的谱隙和算子范数扰动给固定邻域内的一致 $\|S_{\gamma,s}\|\le1-c$。其迹范数至多 $b+\sum_{ij}(V_s)_{ii}(V_s)_{jj}G_{ij}^2\le C$，故行列式也一致有界。基点 $A_{1,0}=0$，且

$$
 \partial_s A_{1,0}=-2b^{-2}e^{\mathsf T}H_f e
                    =-2b^{-2}\sum_i\pi_i f_i=0 .
$$

两次微分预解式给 $|A_{\gamma,s}|\le C(|\gamma-1|+s^2)$，一致于上述全部 $f$。减小 $c_1$ 并令 $s=\pm c d^{1/4}$，(6) 的积分包络与分母下界给 (8)。例如任一确定窗口 $J$ 的 $O_J$ 表示取 $f=1_J$ 的读数，$O_J-\pi(J)O$ 的 $L^2$ 范数至多 $C d^{-1/4}$。在 $\sqrt d$ 归一化后，每一固定窗的误差都趋零。

## 格点生成元中的偶读数

在两层各保留固定 $s_0>1$ 的格点行及原最近邻边行，另为每个竖键加一行，两个端点的系数都是 $\sqrt{\gamma w_i}$，记所得矩阵为 $Q$，列为 $\ell_i^k$。令 $m_i^k(z)=\tanh(\ell_i^k\cdot z)$。这套平稳局域扩散及其非负生成元为

$$
 dz_t=(-z_t+Qm(z_t))dt+\sqrt2\,dB_t,\qquad
 \mathcal A=-\Delta+(z-Qm(z))\cdot\nabla .
$$

给定 $z$ 时所有物理自旋独立。定义光滑的偶读数 $B_f(z)=\sum_i w_i f_i m_i^1(z)m_i^2(z)=\mathbb E[O_f\mid z]$，记 $B=B_1$。对任意 $|f|\le1$，

$$
 \|O_f-B_f\|_2^2\le\sum_i w_i^2,\qquad
 \mathcal E(B_f)=\langle B_f,\mathcal A B_f\rangle
      =\mathbb E|\nabla B_f|^2
      \le C_{s_0}\sum_i w_i^2\le C_{s_0}/J_R,
 \qquad J_R=\chi_R^2/R^3 .
 \tag{9}
$$

第一式按条件独立对不同行求和。第二式的梯度是 $Q$ 作用在两列系数 $w_i f_i(1-(m_i^k)^2)m_i^{3-k}$ 上；$\|Q\|^2\le s_0^2+12\beta_c+2\max_i\gamma w_i$。最后使用 $w_i\le C/\chi_R$ 及 $|I|=O(R^3)$；严格记录上 $J_R\to\infty$。[局域噪声表示及 Dirichlet 型](lattice-langevin.md)

由 (7)、(9)，$\operatorname{Var}(B)\asymp d^{-1}$。只在全体自旋翻转相应的偶子空间取变分，中心化 $B$ 给

$$
     \operatorname{gap}_{\rm even}(\mathcal A)\le C_{s_0} d/J_R .
 \tag{10}
$$

取两块彼此相离的宏观窗口 $J,K$，使 $\pi(J),\pi(K)\ge p_0>0$，例如在探针正平台中取两块固定小立方。由 (8) 和条件 Jensen，$\|B_{1_J}-\pi(J)B\|_2+\|B_{1_K}-\pi(K)B\|_2\le C d^{-1/4}$。故在零时差，跨两窗连通协方差为 $\pi(J)\pi(K)\operatorname{Var}(B)+O(d^{-3/4})$。在平稳扩散的物理时间中，谱演算给这项相对于零时差的改变量至多 $t\sqrt{\mathcal E(B_{1_J})\mathcal E(B_{1_K})}$。于是

$$
 \operatorname{Cov}\big(B_{1_J}(z_0),B_{1_K}(z_t)\big)\ge c/d,
 \qquad 0\le t\le c'_{s_0,p_0}\frac{\chi_R^2}{R^3d}.
 \tag{11}
$$

还可在整段连续轨迹上限制两个重叠水平之间的转移。对 $|f|\le1$，(9) 的梯度界逐点成立。在平稳轨迹 $[0,T]$ 上，对 $B_f(z_t)$ 作正走与逆走 Itô 分解。令 $M,\widetilde M$ 为对应的鞅项，由可逆性两者的括号都至多 $C_{s_0}T/J_R$，且

$$
 2[B_f(z_t)-B_f(z_0)]=M_t-(\widetilde M_T-\widetilde M_{T-t}).
$$

两次连续鞅最大不等式遂给

$$
 \mathbb P\!\left(\sup_{0\le t\le T}
   \sqrt d\,|B_f(z_t)-B_f(z_0)|\ge u\right)
    \le C\exp[-c_{s_0}u^2 J_R/(dT)].
 \tag{12}
$$

例如，固定 $0<x<y$ 使 $\sqrt d B$ 的低区 $[-x,x]$ 和高区 $[y,\infty)$ 各有固定正概率，这由 (6)、(7)、(9) 得到。从在低区条件化的真实平衡初态启动，到时刻 $T$ 前进入高区的概率至多为 (12) 在 $u=y-x$ 的右端除以低区质量。两块正质量窗口可分别用于准备和读出。先用 (8) 将其初始归一化读数与 $\pi(J)\sqrt d B,\pi(K)\sqrt d B$ 对齐，再将 (12) 用于读出窗；给固定幅度的初始对齐误差所付概率至多 $C\exp[-c d^{-1/4}]$。

在同一物理时钟上，整枚空间重叠场也有过程子列。固定一个包含缩放探针支撑的三维环面，在其中定义 $\pi_R=\sum_i\pi_i\delta_{i/R}$ 及

$$
 \mathcal U_R(t)=\sqrt d\sum_i w_i
   m_i^1(z_{tJ_R/d})m_i^2(z_{tJ_R/d})\,\delta_{i/R}.
$$

对每个 $s>3/2$，这些平稳过程在 $C([0,T],H^{-s})$ 紧。沿 $\pi_R\Rightarrow\pi$ 的进一步子列，每个过程极限都写成 $\pi(dx)U(t)$。$U$ 是连续平稳标量过程，单时刻分布支撑于 $[0,\infty)$ 且方差有固定正下界，因而非高斯。在本时钟上 $U$ 是否随时间改变仍待确定。

具体地，(6)、(8) 给每个模至多一的 Fourier 测试一致的初始矩界，(12) 给任意 $p\ge2$ 下增量的 $L^p$ 范数至多 $C_p|t-t'|^{1/2}$，复测试拆成实部与虚部。取 $3/2<s'<s$，用 Minkowski 对可和的 $(1+|k|^2)^{-s'}$ 加权求和，两个界同样适用于 $H^{-s'}$ 范数。取足够大 $p$ 后，用 Kolmogorov 连续性估计和 $H^{-s'}\hookrightarrow H^{-s}$ 的紧嵌入得到过程紧性。在每个固定时刻 $t$，(8) 和条件 Jensen 给 $\mathcal U_R(t)-\pi_R\langle\mathcal U_R(t),\mathbf1\rangle$ 的每个 Fourier 系数 $L^2$ 范数至多 $C d^{1/4}$。再按 $H^{-s}$ 权求和，并由有理时刻及连续性识别全部轨迹。原自旋下 $\nu_\gamma(O<0)\le1/Z(\gamma)$，(7)、(9) 及指数矩界将单时刻的支撑与方差结论传给 $U$。每个 $R$ 可用充分大的有限自由盒使原归一化误差趋零；上述过程紧性不依赖外盒大小。

奇读数也有与原下界匹配的上界。用各层格点行的线性磁化提升 $C_k$，其等时跨层协方差为 $\nu_\gamma(Y_1Y_2)\asymp d^{-1/2}$，方差为 $\nu_\gamma(Y_k^2)+O(1/\chi_R)\asymp d^{-1/2}$。各自的能量为 $O(1/\chi_R)$，故同一生成元有 $\operatorname{gap}_{\rm odd}(\mathcal A)\le C\sqrt d/\chi_R$，跨层奇协方差在 $0\le t\le c\chi_R/\sqrt d$ 具有 $\asymp d^{-1/2}$ 的双边界。[原扩散在两时刻的磁化及其能量 (7)–(8)](vertical-response.md)

## 改变临界竖键后的响应时间

从 $\gamma=1$ 的平衡态出发，仅将窗口 $K$ 内竖键的系数增加固定小常数 $\delta>0$ 乘 $\sqrt d$，在相离窗口 $J$ 读出响应，仍设 $\pi(J),\pi(K)\ge p_0>0$。为使两种强度使用同一初态及同一组噪声，先将竖键的额外高斯行积掉，仅保留两层原格点行和水平边行 $z=(z_1,z_2)$。令 $x_i=m_i^1(z_1)m_i^2(z_2)$，此处 $m_i^k$ 仅用原行计算，$v_i=\tanh(\gamma_i w_i)$。连续平衡密度正比于 $\rho_0(z)\prod_i(1+v_i x_i)$，其中 $\rho_0$ 为独立两层的原连续边际。给定 $z$，不同地点的自旋对独立，窗口重叠的条件均值为

$$
 D_J(z)=\sum_{i\in J} w_i\frac{x_i+v_i}{1+v_i x_i}.
$$

因只改变 $K$，两套扩散在 $J$ 用的是同一函数 $D_J$。取 $\Phi(u)=\max(-M,\min(M,u))$，$M$ 为固定大常数，$H_J(z)=\Phi(\sqrt d\,D_J(z)/\pi(J))$。这枚有界读数的两个平衡期待相差至少 $c\delta$。事实上，物理自旋的真实密度改变正比于 $e^{\delta\sqrt d O_K}$。由 (8)，$\sqrt d\,O_K=\pi(K)U+O_{L^2}(d^{1/4})$，且余项有一致指数尾。结合 (6)，在固定小 $0\le t\le\delta$ 上，$e^{t\sqrt d O_K}$ 和 $e^{t\pi(K)U}$ 的 $L^1$ 距离至多 $C t d^{1/4}$，两者均有有界二阶矩。读数 $\Phi(\sqrt d O_J/\pi(J))$ 同样可在 $L^2$ 下用 $\Phi(U)$ 代替。由 (6)、(7)，$\operatorname{Cov}(\Phi(U),U)\ge c$，将 $M$ 取大即可。小实场 $e^{t\pi(K)U}$ 下该协方差对 $t$ 的导数一致有界，故标量平衡期待的改变至少为 $c\delta\pi(K)$。用 $H_J(z)$ 代替物理读数只多付条件标准差 $C\sqrt{d/J_R}$。固定 $\delta$ 后，上述误差均可吸收。

这一固定坐标下仍取梯度扩散 $dz=\nabla\log\rho(z)dt+\sqrt2\,dB_t$。竖键的漂移来自 $\sum_i[v_i/(1+v_i x_i)]\nabla x_i$。由于 $w_i\le1$ 且 $\gamma_i$ 在固定有界区间，分母有一致的正下界，系数关于 $\gamma_i$ 的导数至多 $Cw_i$。再用原行矩阵的算子范数界，两种漂移差的平方逐态至多 $C_{s_0}\delta^2 d\sum_{i\in K}w_i^2$。记 $\mathbb P_0^T,\mathbb P_1^T$ 为同从原临界竖键平衡态启动、分别保持强度及增加窗口强度的 $[0,T]$ 路径，则

$$
  {\rm KL}(\mathbb P_1^T\Vert\mathbb P_0^T)
          \le C_{s_0}T\delta^2 d/J_R .
 \tag{13}
$$

这是有界漂移差的 Girsanov 公式。在第零种动力学中 $H_J$ 的期待恒为原值。若向 $K$ 加强竖键后，$J$ 在指定时间 $T$ 已获得上述平衡改变的一半，则其有界读数的期望至少改变 $c\delta/2$。Pinsker 不等式及 (13) 给 $T\ge c'_{s_0,p_0}J_R/d$，对每个固定的 $\delta$ 和充分小的 $d$ 成立。[同噪声局域扩散与竖键漂移](vertical-response.md)

同一实验在无穷小扰动下有生成元恒等式。令 $P_t$ 为固定坐标、临界竖键的原半群，$D_K^\circ$ 为去均值的 $D_K$。给 $K$ 的所有 $\gamma_i$ 增加强度 $s$ 时，平衡对数密度的导数恰为 $D_K^\circ$，漂移导数为 $\nabla D_K$。动力学从未扰动平衡态启动，Duhamel 公式和可逆分部积分给

$$
 \left.\frac{d}{ds}\mathbb E^{s}[D_J(z_T)]\right|_{s=0}
   =\int_0^T\!\langle\nabla D_K,\nabla P_tD_J\rangle\,dt
   =\langle D_K^\circ,(I-P_T)D_J^\circ\rangle ,
 \qquad
 \left|\langle D_K^\circ,(I-P_T)D_J^\circ\rangle\right|
   \le C_{s_0}T/J_R.
 \tag{14}
$$

最后一步对 $D_J,D_K$ 使用与 (9) 相同的梯度算子界，分式的一阶导数一致有界。两个窗不交，故等时 $\operatorname{Cov}(D_K,D_J)=\operatorname{Cov}_{\nu_1}(O_K,O_J)\asymp d^{-1}$；给定 $z$ 时跨窗自旋条件独立。式 (14) 因而把半数平衡响应所需的时间直接落在同一原局域生成元上。对奇通道，改在第一层沿站点行加入普通磁源 $h C_1$，并读取 $C_2$。同一分部积分给时刻 $T$ 的线性响应 $\langle C_1,(I-P_T)C_2\rangle$，绝对值至多 $C T/\chi_R$，其平衡响应为 $\asymp d^{-1/2}$。这一奇通道达到半数静态响应至少需要 $c\chi_R/\sqrt d$。

## 临界窗口中稳定的空间磁化

每一层的普通磁化也可逐窗分解。冻结一层时条件均值在主方向以外的总平方质量、与秩一耦合的双向相对熵见[整层条件估计 (1a)–(1b)](collective-mode.md)。下面在微超临界窗口用一个逐窗形式接到局域磁化平方。写 $Y_f=\sum_i a_i f_i\sigma_i$，其中 $f$ 为任意确定的有界格点函数，$Y_{\mathbf1}=Y$。定义零场二点给出的转移矩阵及真实条件残差

$$
 K_{ij}=G_{ij}a_j/F_i,\qquad
 g_f(\tau)=\gamma Y_{Kf}(\tau)-m_f(\tau),\qquad
 m_f(\tau)=\mathbb E_{\nu_\gamma}[Y_f^1\mid\sigma^2=\tau].
$$

对 (6) 的整个窗口、任一层 $k$ 和全部 $p\ge2$，

$$
       \left\|Y_f^k-\pi(f)Y_k\right\|_{L^p(\nu_\gamma)}
                \le C\sqrt p\,\|f\|_\infty .
 \tag{14a}
$$

证明。$\gamma a_j(Kf)_j=\gamma w_j\sum_i a_i f_iG_{ij}$。改变一枚输入自旋时，真实条件均值的增量对相应普通单层外场的二点截断相关积分。由 FKG 和任意实场下的二点上界 $0\le C_{ij}(h)\le G_{ij}$，每个坐标的差分都满足 $|\Delta_jg_f|\le\|f\|_\infty\Delta_j g_{\mathbf1}$。因此 $\|f\|_\infty g_{\mathbf1}\pm g_f$ 都是递增奇函数。两层铁磁平衡态的第二层边际满足 FKG，使这两个函数的乘积期望非负，从而 $\|g_f\|_2\le\|f\|_\infty\|g_{\mathbf1}\|_2$。此外 $g_{\mathbf1},m_{\mathbf1}$ 均递增且中心化，故

$$
 \|g_{\mathbf1}\|_2^2\le
  2\langle m_{\mathbf1},g_{\mathbf1}\rangle+\|g_{\mathbf1}\|_2^2
  =(\gamma^2-1)\nu_\gamma(Y_1^2)
         +\mathbb E_{\nu_\gamma}\operatorname{Var}(Y_1\mid\tau)\le C .
$$

末步用 (6) 及条件方差至多一。高阶矩也有一致上界。给定重叠 $q$，差 $Y_2-Y_1$ 来自异号域中两倍的磁化，其每个偶矩由 GKS 随异号域扩大而增大；正竖场使 $q$ 在 FKG 序中递增。因此其偶矩至多为独立两层时的值，$\nu_\gamma(e^{t(Y_2-Y_1)})\le M(t)^2\le e^{t^2}$。又 $g_{\mathbf1}=E[\gamma Y_2-Y_1\mid\tau]$，条件 Jensen、Cauchy 及 (6) 给 $E e^{t g_{\mathbf1}}\le C e^{Ct^2}$，因为 $|\gamma-1|\le c_1\sqrt d$。取 $A=\|f\|_\infty g_{\mathbf1}+g_f$、$D=\|f\|_\infty g_{\mathbf1}-g_f$，二者递增且奇。于是对 $t\ge0$，两次 FKG 及自旋翻转给

$$
 E e^{t g_f}\le E e^{tA/2}\,E e^{-tD/2}
              = E e^{tA/2}\,E e^{tD/2}
              \le E e^{t\|f\|_\infty g_{\mathbf1}} .
$$

故 $\|g_f\|_p\le C\sqrt p\,\|f\|_\infty$。一般 $f$ 的条件创新 $Y_f^1-m_f(\tau)$ 也有这个 $L^p$ 界，在任意实场沿 $af$ 继续倾斜，磁化方差仍至多 $\|f\|_\infty^2$，对场强积分两次即可。于是 $\|Y_f\|_p\le\gamma\|Y_{Kf}\|_p+C\sqrt p\,\|f\|_\infty$。$K$ 的不变分布为 $\pi$，且 (1) 给 $K_{ij}\ge b\pi_j$。若 $\pi(f)=0$，从 $K$ 扣除 $b\mathbf1\pi^{\mathsf T}$ 并除以 $1-b$ 得另一个保持 $\pi$ 的转移矩阵，故 $\|K^n f\|_\infty\le(1-b)^n\|f\|_\infty$。在上述递推中迭代并用 $\gamma(1-b)<1$，得 (14a)。余项趋零可先固定 $R$，使用 $|Y_{K^n f}|\le\|K^n f\|_\infty\sum_i a_i$。一般 $f$ 再减去其 $\pi$ 均值。[单层有符号外场的二点控制，Ding–Song–Sun](https://arxiv.org/abs/2107.09243) · [临界耦合的条件均值递增性](vertical-screen.md)

两层的差还满足 $\nu_\gamma((Y_1-Y_2)^2)\le2$。原重叠域论证对所有 $\gamma\ge0$ 均成立，因正竖场使 $q$ 按 FKG 递增，而给定 $q$ 的差模方差随异号域缩小而减小。对每个 $f$ 和两层 $k$，取格点行的线性读数 $C_{f,k}$，给定自旋时它只比 $Y_f^k$ 多方差至多 $C\|f\|_\infty^2/\chi_R$ 的独立高斯噪声。故在物理时间 $t\chi_R/\sqrt d$，两份测量 $d^{1/4} C_{f,k}$ 所定义的整层空间场有联合过程子列，每个极限具有 $(\pi(dx)X(t),\pi(dx)X(t))$ 的形式。这里仍在上面同一环面的 $C([0,T],H^{-s})$，$s>3/2$。确实单时刻的横向 $L^2$ 误差由 (14a) 控制，时间增量由正逆 Itô 分解及逐态能量 $\mathcal E(C_{f,k})\le C\|f\|_\infty^2/\chi_R$ 控制；再按前述 Fourier 权求和。初始矩界来自偶矩逐项比较 $\nu_\gamma(Y_f^{2n})\le\|f\|_\infty^{2n}\nu_\gamma(Y^{2n})$ 和 (6)。标量 $X$ 是对称的连续平稳过程，方差有固定正下界。此处尚未识别其时间生成元或单时刻分布。[两层之差的重叠域证明 (6)](vertical-response.md)

## 重叠中的共同磁化平方

取窗口 $J$ 正平台内的固定非负非零光滑探针，按原方差归一后的系数记为 $b_i'\le C a_i$，写 $Y_{b'}^k=b'\cdot\sigma^k$ 和 $V=\sqrt d\,(Y_{b'}^1+Y_{b'}^2)^2$。在 $|\gamma-1|\le c_1\sqrt d$ 的同一窗口，

$$
          \operatorname{Cov}_{\nu_\gamma}(U,V)\ge c_J>0 .
 \tag{15}
$$

先说明改变竖键时 $V$ 的均值差。取 $f_i=b_i'/a_i$，其 $\pi(f)=\sum_i b'_i F_i$ 有固定正下界。由 (6)、(14a)，$\nu_\gamma(V)\ge c$。各固定阶矩一致有界，由 $b'\le Ca$ 下的偶矩逐项比较和 (6) 得到。另一方面，所有 $t<1$ 都有 $\nu_t(Y_1^2)\le(1-t^2)^{-1}$。确实，条件均值 $m=E_t(Y_1\mid\sigma^2)$ 和 $tY_2-m$ 都是递增奇函数，$E_tm^2\le t^2\nu_t(Y_2^2)$，而条件方差不超过一。因此在 $\gamma'=\gamma-L\sqrt d$，有 $\nu_{\gamma'}(V)\le C/L$。取 $L$ 充分大，(7) 的配分函数比给

$$
 -\operatorname{Cov}_{\nu_\gamma}(V,e^{-LU})
   =\mathbb E_{\nu_\gamma}(e^{-LU})
        [\nu_\gamma(V)-\nu_{\gamma'}(V)]\ge c_L>0 .
$$

把递增函数改为 $F_L(u)=1-e^{-L\max(u,0)}$，其与 $1-e^{-Lu}$ 在 $U$ 上的 $L^2$ 距离趋零。负半轴的平方误差由 $Z(\gamma)^{-1}$ 上盖，因为 $\gamma-2L\sqrt d\ge0$。给定重叠 $q$，$V$ 的条件期望为 $4\sqrt d\sum_{i,j\in\{q=+\}}b'_i b'_j G_{\{q=+\},2\beta_c}(i,j)$，随 $q$ 递增。重叠的边际有 FKG 格条件，正竖场保留它。$LU-F_L(U)$ 亦随所有 $q_i$ 递增，故 $L\operatorname{Cov}(U,V)\ge\operatorname{Cov}(F_L(U),V)\ge c_L/2$。这证明 (15)。[亚临界两源比较及条件均值界 (6)–(8)](vertical-gaussian.md) · [分离探针的同一投影 (7)](endpoint-bubble.md) · [重叠域的条件符号律及 FKG](vertical-response.md)

以 $C_{b',k}$ 为普通格点行提升，令 $V_z=\sqrt d(C_{b',1}+C_{b',2})^2$。给定物理自旋，括号仅比两层磁化和多一枚方差 $O(1/\chi_R)$ 的独立高斯。故 $\|V_z-V\|_2=o(1)$，$\|V_z\|_2\le C$，且 $\mathcal E(V_z)\le C\sqrt d/\chi_R$，最后由平方函数的梯度及 (6) 得出。$U_z=\sqrt d B$ 则由 (9) 在 $L^2$ 中逼近 $U$。令 $E_{\le l}$ 为生成元在中心化空间中截于 $l$ 的谱投影。因 $\|(I-E_{\le l})V_z^\circ\|_2^2\le\mathcal E(V_z)/l$，取 $l=C'\sqrt d/\chi_R$、$C'$ 充分大，(15) 迫使 $\|E_{\le l}U_z^\circ\|_2^2\ge c$。因此重叠自身还有 $\operatorname{Cov}(U_z(0),U_z(t))\ge c e^{-C't\sqrt d/\chi_R}$。由 (8) 给两块读数作空间投影，(11) 的跨窗连通协方差下界实际上一直保持到

$$
    0\le t\le c_{s_0,p_0}\max\!\left\{J_R/d,\ \chi_R/\sqrt d\right\}.
 \tag{16}
$$

严格记录的小缺口序列另有 $h_R/\sqrt d\to0$，$h_R=\chi_R/R^3$，因此 (16) 中 $J_R/d=o(\chi_R/\sqrt d)$。共同磁化平方确实将符号为偶的重叠转移到更长的物理时间。[单点条件均值的饱和限制 (1e)、(3c)](collective-mode.md)

同一投影也用于积掉竖行的扩散，以 $\sqrt d D_I$ 代替 $U_z$。其条件方差和 Dirichlet 界分别来自不同位置自旋对的条件独立及 $x_i\mapsto(x_i+v_i)/(1+v_i x_i)$ 的一致导数界。在两种实现中，$V_z$ 另给偶谱隙上界 $C\sqrt d/\chi_R$。

还可以在 (13) 的有限扰动中直接读取 $J$ 内的这枚磁化平方。初态下 $\operatorname{Cov}(V,\sqrt d O_K)\ge c$，由 (8)、(15) 及 $\pi(K)\ge p_0$ 得出。对 $e^{t\sqrt d O_K}$ 的倾斜，(6)、(8) 及 $V$ 的固定阶矩使 $E_t V$ 的二阶导数在小区间上一致有界。因此只加强相离窗 $K$ 的竖键，$J$ 中 $V$ 的平衡均值至少改变 $c\delta$。读 $V_z$ 的两个平衡均值之差与物理读数严格相同，附加高斯的方差为同一常数。

记固定坐标的原、新平衡律为 $\rho,\widetilde\rho$，新半群为 $\widetilde P_t$。由于提升中给定自旋的原格点与水平边坐标律保持相同，由条件 Jensen，

$$
 \|d\rho/d\widetilde\rho-1\|_{L^2(\widetilde\rho)}^2
 \le \mathbb E_{\nu_1} e^{\delta\sqrt d O_K}
           \mathbb E_{\nu_1} e^{-\delta\sqrt d O_K}-1\le C\delta^2 .
$$

新平衡律下 $\mathcal E_{\widetilde\rho}(V_z)\le C\sqrt d/\chi_R$ 仍成立，对均方磁化使用上述倾斜的有界二阶矩即可。从旧平衡态启动时，

$$
 \big|\rho(\widetilde P_T V_z-V_z)\big|
  \le \|d\rho/d\widetilde\rho-1\|_2\,
                \|(I-\widetilde P_T)V_z\|_2
  \le C\delta\sqrt{T\sqrt d/\chi_R}.
 \tag{17}
$$

所以真实局域扩散在 $J$ 内产生半数平衡磁化平方响应至少需要 $c\chi_R/\sqrt d$。输入和读数位于两块相离的宏观窗，所改变的是 $K$ 内同位两层的物理耦合。

这些转移先在充分大的有限自由盒中进行，每个固定 $R$ 先穷竭外盒，二点表、有限竖键和探针矩按此顺序逼近原态，能量界与外盒大小无关。式 (5) 将临界竖键的有界压力与原临界二次倾斜的有界压力在严格记录上联系起来，(11) 给出检验高斯化所需出现的分离窗口、幅度和物理时长。依赖 $d$ 的所有上界仍允许这项慢模存在。单层 Binder 缺口在无界尺度上的固定正下界仍待证明。
