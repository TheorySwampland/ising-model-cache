# 隐去边界删场与热剖面后仍须支付的费用

在[单臂回返 (6)](arm-scale-return.md)的原尺度 $R=2^j$ 上，用[冷却试验](boundary-thermal-entropy.md)的物理正边界盒 $D=Q_{4n}$、核心 $A=Q_n$，其中 $n=\lfloor\rho R/6\rfloor$。观测 $X=|A|^{-1}\sum_{x\in A}\sigma_x$，写 $\mu_*$ 为临界普通加边界自旋律，$m_*=\mu_*X$，$h_j$ 为原无限自由态中边长 $R$ 的立方平均方差。$M_j=b(\lfloor\rho R\rfloor)\le m_*\le b(n)\to0$。以下同时允许各键取不同的降温量、各边界站随机失去不同比例的正场。获得的限制适用于试验**全部自旋**相对于 $\mu_*$ 的有向熵。最后给出只观察内部自旋时可以去掉的一笔真实费用。

将物理边界的有限场记作 $b_x^\partial\in[\beta_c,3\beta_c]$ 于外邻层接触站，其余取零。先抽一份铁磁耦合 $J_e=\beta_c-a_e$ 和边界场 $h_x=b_x^\partial-\delta h_x$，其中 $0\le J_e\le\beta_c$、$0\le\delta h_x\le b_x^\partial$。给定参数，抽该有限 Gibbs 律。记隐去参数后的自旋边际为 $\nu$，$D_*=D_{\rm KL}(\nu\|\mu_*)$；参数之间可以相关。定义

$$
 L_{\rm bd}=\mathbb E_J\langle X\rangle_{J,b^\partial}
                    -\mathbb E_{J,h}\langle X\rangle_{J,h}\ \ge0 .
$$

这是在试验自身的各个温度上只删边界正场造成的实际平均损失。令 $I(J;\sigma)$ 为试验中整个耦合剖面与所抽自旋的互信息，则

$$
                 \frac{L_{\rm bd}^2}{h_j}
             \ \le\ C_\rho\, m_*\,[D_*+I(J;\sigma)] .               \tag{1}
$$

固定任意非均匀冷却方案时，互信息为零，删场掩码可以任意相关并始终隐去。若使用 $k$ 种温度剖面，互信息至多 $\log k$。故在目标预算 $T_j=2^{(1-\eta)r(j)}$ 上，只要 $D_*+I(J;\sigma)\lesssim T_j$，边界稀疏部分传到实际核心的归一平方降幅为 $o(T_j)$。若要由稀疏化本身取得 $\epsilon m_*$ 的固定相对降幅，费用至少 $c_{\rho,\epsilon}m_*/h_j$，比该核心均值自身的归一平方多一个真实发散因子 $1/m_*$。因此这种边界试验不能支付三温度曲率中的大单臂。真正需要产生降幅的是内部温度改变，或者传给自旋远超预算的信息量的、自适配删场位置的随机热剖面。

## 由原局部条件律检测隐藏混合

对上述任意隐藏混合，有有限图不等式

$$
 D_*\ \ge\ c\sum_{x\in D}
    \left(\mathbb E\left[\delta h_x+
                    \sum_{y\in D:y\sim x}a_{xy}\right]\right)^2 .    \tag{2}
$$

常数只依赖有界度数和 $\beta_c$。取棋盘同色的一组站 $S$，给定 $D\setminus S$。在 $\mu_*$ 下，$\sigma_x$、$x\in S$ 条件独立，其均值为 $m_{x,*}^{\rm cond}=\tanh(b_x^\partial+\beta_c\sum_{y\in D:y\sim x}\sigma_y)$。对每个 $x$ 读出

$$
 Z_x={\bf1}_{\{\sigma_y=+\ \forall y\in D,\ y\sim x\}}
                    (\sigma_x-m_{x,*}^{\rm cond}).
$$

给定补集，$Z_x$ 居中、独立且每个值域长度至多二。故任意确定 $v_x\ge0$ 有 $\log\mu_*\exp(-\lambda\sum_{x\in S}v_x Z_x)\le\lambda^2\sum_{x\in S}v_x^2/2$。在给定试验参数后，每个邻站全正事件的概率有统一正下界，由有界局部场的有限能量逐站条件化即得。在此事件上，$\tanh$ 的实参恰减少 $\delta h_x+\sum_y a_{xy}$。所有实参的绝对值至多 $6\beta_c$，故 $-\nu Z_x\ge c\mathbb E[\delta h_x+\sum_y a_{xy}]$。即使删场与降键相邻，符号仍相同。以这些确定的期望和作 $v_x$，相对熵变分和一元优化给同色的下界。取两色中较大的一份得 (2)。积分中的条件律作用于各参数分量，变分式作用于已经隐去全部参数的 $\nu$。

## 单个边界站最多可传多少磁化

先固定 $J$，写 $f_J(B)$ 为只保留边界子集 $B$ 上全部物理正场所得的核心平均。$f_J(\varnothing)=0$，GKS 给单调性，GHS 给增场时边际增益递减，即集合函数子模。按任意顺序逐站加入边界，以 $w_x(J)$ 记该站加入时的增益。则

$$
 0\le w_x(J)\le C_\rho h_j,\qquad
 \sum_x w_x(J)=\langle X\rangle_{J,b^\partial}\le m_*,\qquad
 f_J(B)\ge\sum_{x\in B}w_x(J).                                    \tag{3}
$$

最后一式只需按同一顺序加入 $B$ 中的站，每步可见的前驱更少。一个站的增益至多为其单站磁场乘以零场协方差 $\operatorname{Cov}_{J,0}(X,\sigma_x)$。后者受 $|A|^{-1}\sum_{y\in A}G(x-y)\le C_\rho u_R/R^3\asymp C_\rho h_j$ 上盖。对于分数保留 $p_x=h_x/b_x^\partial$，在每个非零场站独立地以概率 $p_x$ 取整到原场或零。由 GHS 的逐坐标凹性，分数场的响应上盖随机取整的期望，故它也至少为 $\sum_x p_x w_x(J)$。

设 $\theta_x(J)=\mathbb E[\delta h_x/b_x^\partial\mid J]$。对每个 $J$ 应用 (3)，再在站与参数的乘积空间用 Cauchy–Schwarz，得

$$
 L_{\rm bd}^2\le
      \left(\mathbb E_J\sum_x \theta_x(J)^2\right)
      \left(\mathbb E_J\sum_x w_x(J)^2\right)
 \le C_\rho h_j m_*\,\mathbb E_J\sum_x\theta_x(J)^2.
$$

对固定 $J$ 的自旋边际 $\nu_J$ 用 (2)，仍让其删场掩码隐藏。因非零 $b_x^\partial\ge\beta_c$，最后一项的期望平方和受 $C\mathbb E_J D_{\rm KL}(\nu_J\|\mu_*)=C[D_*+I(J;\sigma)]$ 上盖，证明 (1)。例如若每站的条件平均保留率至少 $p$，冷端删场后的均值至少是该温度保留全边界时的 $p$ 倍。这对空间相关的掩码也成立。

## 一个库仑窗口还有多少实际面积可用

在 $p_*=6/5$ 的全高斯反设下，令 $\alpha=3/10$。沿回返稿指定的前缀，除去占比可任意小的短串中心，可保证

$$
                 r(j)\le(3/2+\zeta)j                                \tag{4}
$$

于任意给定 $\zeta>0$。具体固定小 $\gamma>0$，去掉 $j<\gamma N$。给定回返阈值 $m$、斜率 $\delta>0$，每个短串时刻距一枚前缀记录至多 $m+O(1)$，故 $x_j\ge\delta j-O(m+1)$。若 $b=j+r(j)$ 是串右端，所有这些时刻都有 $x_b\le(\alpha+o_N(1))b$。用 $e_i=1/2-(x_{i+1}-x_i)$ 及回返稿中的总亏损，得

$$
 (1/2-\alpha-o_N(1))r(j)
 \le(\alpha-\delta+o_N(1))j+
               \sum_{i\in\mathrm{全部短串}}[e_i]_+ +O(m+1).
$$

和除以 $N$ 后的相应上极限至多 $D_{\alpha,\delta}/2=O(\delta)$。依序取前缀、长回返阈值，再取 $\delta$ 足够小，给 $j\ge\gamma N$ 的 (4)，最后可令 $\gamma$ 任意小。特别地，均匀随机删去平均比例 $\theta$ 的物理边场，其实际全自旋熵至少 $c\theta^2 R^2$。若要在这些中心符合 $D_*\le C T_j$，必须 $\theta\le C_\rho 2^{(1-\eta)r(j)/2}/R$。取 $\zeta$ 足够小后，右端至多 $R^{-1/4}$。局部热剖面与掩码随机相关亦不能绕过这项对平均删场比例的限制。[回返的总亏损和共同极限次序](arm-scale-return.md#到下一次长回返的窗口占比)

## 弱热层须覆盖的实际键数

现在设所有参与降温的内部键位于 $Q_{2n}$，且 $K_j=b(n)/b(5n)\le K$。这样的限制只损失 $O(1/\log K)$ 全前缀比例。令 $d_e=\mathbb E a_e$、$N_{\rm eff}=(\sum_e d_e)^2/\sum_e d_e^2$，只在 $\sum_e d_e>0$ 时使用。任意固定 $J$ 先按直线恢复这些键、保留全正边界。沿途 GHS 给每条键对 $X$ 的导数至多 $m_u\operatorname{Cov}(X,\sigma_v)+m_v\operatorname{Cov}(X,\sigma_u)$。每个单站均值至多 $b(n)\le K m_*$，每根连通磁腿至多 $C_\rho h_j$。故

$$
 0\le m_*-\mathbb E_J\langle X\rangle_{J,b^\partial}
                 \le C_\rho K m_*h_j\sum_e d_e,\qquad
 D_*\ge c\sum_e d_e^2.                                              \tag{5}
$$

第二项直接来自 (2)，不涉及热层是否提供锐长度见证。若内部降温本身负责 $\epsilon m_*$ 的真实降幅，则

$$
                  D_*\ge \frac{c_{\rho,K,\epsilon}}
                                      {N_{\rm eff}\,h_j^2}.          \tag{6}
$$

例如固定位置的热层至多含 $C R^2 w$ 条键，$w\ge1$。它要在 $T_j$ 内成功，必须 $w\gtrsim 1/(R^2h_j^2 T_j)$。由于 $p_*=6/5$ 给所有尺度 $h_j\le R^{-6/5+o(1)}$，在任何 $r(j)\le(2/5-\xi)j$ 的中心，面积量级的薄层至少超预算一个 $R^{\xi+o(1)}$ 因子。使用回返的位置还能改进系数。对 $j\ge\gamma N$，(4) 的同一推导给

$$
 \log_2 h_j=x_j-\tfrac32j
        \le-\tfrac65j-\tfrac15r(j)+\zeta j                           \tag{6a}
$$

于上述共同极限中，其中 $\zeta>0$ 可预定得任意小。的确 $x_j\le x_b-r(j)/2+\sum_{\rm 短串}[e_i]_+$，对右侧使用 $x_b\le(\alpha+o_N(1))b$。因此必要宽度的二进制对数至少为 $2j/5-(3/5-\eta)r(j)-2\zeta j-O(1)$。取任意固定 $0<\kappa<2/3$，在 $r(j)\le\kappa j$ 的中心必须有一个正幂的层厚。每个短串 $[a,b)$ 至少有 $\kappa/(1+\kappa)$ 份额的时刻满足 $b-j\le\kappa j$，至多差一个整数取整。这样从同一批占比趋 $3/5$ 的中心中取到固定正比例。将 $\kappa$ 趋近 $2/3$，可取到距离全前缀 $6/25$ 任意近的下界，再按需舍去 (5) 的坏倍径、过早时刻、有限余时和固定窗偏离库仑的少数中心。

若完整隔离核心，从核心一面出发的 $cR^2$ 条边不交直线迫使每份切割至少删去 $cR^2$ 条物理键。切割确定时，(2)、(4) 在几乎全部短串中心都排除按整个自旋律支付这种切割。若切面隐藏且随机，(2) 给 $D_*\ge cR$，因为 $\sum_e d_e\ge cR^2$ 且可选位置至多 $CR^3$。逐剖面应用 (2) 另给 $D_*+I(J;\sigma)\ge cR^2$。所以即使把完整切面对数目为 $\exp(o(R^2))$ 的位置作混合，也保留面积量级的实际熵下界。

## 温度积分中单臂实际开始下降的时刻

对[正边界热熵 (2)–(4)](plus-thermal-entropy.md)，记 $\tau$ 为降温量，$a_e(\tau)=\tau j_e$，$w_x=\sum_{e\ni x}j_e$，$W(\tau)=\sum_{uv}j_{uv}m_u(\tau)m_v(\tau)$。在整个温区内各活跃键的耦合至少为 $\beta_c/2$。任意 $\tau_1<\tau_2$ 均有

$$
       W(\tau_1)-W(\tau_2)\ \ge\
          c\sum_x w_x[m_x(\tau_1)-m_x(\tau_2)]^2 .                  \tag{6b}
$$

确实，若 $d_x=m_x(\tau_1)-m_x(\tau_2)\ge0$，每对端点的乘积下降至少为 $[m_u(\tau_1)d_v+m_v(\tau_1)d_u]/2$。GKS 沿单键给 $m_u(\tau_1)\ge\tanh(\beta_c/2)m_v(\tau_1)$，反向同样成立，逐键求和便得 (6b)。令 $\bar m(\tau)=\langle X\rangle_{\tau,b^\partial}$，假设 $w_x\ge c_0>0$ 在整个核心成立，包含前文冷却全内盒的方案。若 $\bar m(\Delta)\le m_*/2$，以连续单调性取首次 $\bar m(\tau_{1/4})=3m_*/4$。在 $[\tau_{1/4},\Delta]$ 用 (6b) 及 Jensen 得

$$
 \begin{aligned}
 \Delta[W(0)-W(\Delta)] &\ge c\,(\Delta u_R)\,m_*^2/h_j,\\
 \int_0^\Delta \tau[-W'(\tau)]\,d\tau
                 &\ge c\,(\tau_{1/4}u_R)\,m_*^2/h_j.                 \tag{6c}
 \end{aligned}
$$

这给真实单臂端点费用一个与时间位置有关的下界。依靠深锐长度见证时 $\Delta u_R\to\infty$，第一种预算必然超过原归一均值平方。若实际四分之一降幅也要等到 $\tau_{1/4}u_R\to\infty$，保留单向权重的第二种预算同样超出。若四分之一降幅出现在有界的 $\tau u_R$ 内，则这批温度仍由原热窗定理保留临界的自由体方差，形成可以独立检验的早期边界响应。只在与核心分离的环带减键时，(6b) 中核心内的 $w_x$ 为零，相应的 (6c) 限制不适用。

## 只观察核心会减去的真实信息

对 $X$ 或任何仅依赖核心自旋的报告 $Y$，设一批待测站 $S$ 彼此不相邻、都在核心之外。前述条件中心化的腔报告在给定 $D\setminus S$ 后仍次高斯。相对熵链式分解和同一变分估计给

$$
 D_{\rm KL}(\nu_Y\|\mu_{*,Y})
 \le D_* -c\sum_{x\in S}
                \left(\mathbb E[\delta h_x+\sum_{y\sim x}a_{xy}]\right)^2.
                                                                        \tag{7}
$$

事实上核心报告相对熵至多为补集自旋的相对熵。被减掉的条件熵在给定补集后用原条件指数矩估计，再在试验补集上平均，即得 (7)。特别是远处的硬边场和完整切层留下的那一笔面积量级局部证据，可以从报告费用中严格扣除。式 (7) 未上盖剩余的核心报告熵。它指向可继续求证的两个分支，即直接控制核心报告所见的有号边界曲率，或使温降作用在满足 (6) 的足够厚的区域并单独估计近邻根经边界分离的热响应。三温度曲率在目标正比例上低于回返门槛仍待证明。[边界压强二阶差 (8a)](boundary-thermal-entropy.md#回返尺度上可以直接检验的预算) · [真实截断边能的逐键上盖](plus-thermal-entropy.md)
