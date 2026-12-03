# 扩张格块中的四阶有效作用与不规则尺度传递

在零外场三维临界最近邻 Ising 无限自由态中，取边长 $r$ 的立方格块 $C_i$，它们平铺一只边长 $Lr$ 的立方体。记 $m=L^3$，$S_i=\sum_{x\in C_i}\sigma_x$，$v_r=\operatorname{Var}(S_i)$，$X_i=S_i/\sqrt{v_r}$，$d_r=-\kappa_4(X_i)>0$。有限自由盒的恒等式先取热力学极限。以下误差在增长的格块数中相对一枚物理格块的四点亏损给出。

## 从 YM 取用的分块步骤

OpenAI 的 2026 年 10 月 Wilson 格点规范场构造以同一平移归一的局域噪声核推动零源密度及其带标记密度；积分前后保留同一个归一常数。其四次匹配在原作用上提取 Taylor 系数，余量须在适用的窗口中估计。这是本笔记采用的两个结构。YM 采用紧群值粗键及规范场的短距渐近自由；下面的标量高斯卷积和格块数估计在 Ising 原态上单独推导。[原提交说明](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md) · [正核的噪声归一化](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) · [push_integral](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Push.lean) · [ray_price 与四次投影](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/AnalyticNext/QUARTIC_MATCH/Leading.lean)

先前的 Ising Bałaban 工作已将交叉分隔网的消元余量控制到指数局域，保留的变量包括全部胞内构形；SPDE 工作已给单一及固定有限个磁化读数的密度展开。这里保留每胞一个带噪磁化，读的是整片联合边缘密度的同一四阶导数，应用到随 $r$ 增长的 $m$ 个胞。全高斯反设在这片上提供小参数 $d_r$。[既有分隔网估计](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md) · [固定读数的密度展开](../../critical-3d-ising-spde/work/native-density.md) · [单一四阶作用](../../critical-3d-ising-spde/work/transport-correction.md)

## 格块数增长时的一阶有效作用

令 $C=\mathbb E XX^{\mathsf T}$，取固定 $\tau>0$，并在原样本上独立读出 $Y=X+\sqrt\tau Z$，其中 $Z$ 是标准 $m$ 维正态。$T=C+\tau I$，令 $p$ 为 $Y$ 的正密度，$K=\partial^4(-\log p)(0)$。对任意方向 $e$ 且 $\|T^{-1/2}e\|_2\le1$，记 $d=d_r$，当 $d\downarrow0$、$m=o(d^{-1/12})$ 时一致有
$$
 \big|K[e^4]+\kappa_4((T^{-1}e)\cdot X)\big|
 \le C_\tau(d^{3/2}m^6+d^2m^8)+o(d^2).                         \tag{1}
$$
右端为 $o(d)$。平移、各胞相互位置及 $C$ 的最小本征值未进入常数。

对 $a_i\ge0$、$\sum a_i\le1$，四槽 Hölder 界使 $-\kappa_4(a\cdot X)\le d$，二阶矩至多一。单变量 Lee–Yang 乘积的共轭零点 $\pm i y_j$（$y_j>0$，计重数）给对数在 $2k$ 次的系数 $(-1)^{k+1}\sum_j y_j^{-2k}/k$，$k\ge2$，故其绝对值至多 $(d/12)^{k/2}/k$。有限图取零场自旋的有界非负磁源，零点乘积可配对；固定有限支撑后累积量界传到自由态。对实 $a$ 的正负部分，沿 $a^++z a^-$ 所得第 $2k$ 次累积量为 $z$ 的 $2k$ 次以下实多项式。若 $\|a\|_1\le1$，它在 $[0,1]$ 服从刚证的系数界，Chebyshev 外插到 $-1$ 只乘 $(3+\sqrt8)^{2k}$。于是对 $\|t\|_1\le c d^{-1/4}$ 有
$$
 \log\mathbb E e^{it\cdot X}
   =-t^{\mathsf T}Ct/2+\kappa_4(t\cdot X)/24+O(d^{3/2}\|t\|_1^6).
$$
取固定小 $c$ 使两修正均有界，指数展开的绝对余量相对于 $\exp(-t^{\mathsf T}Ct/2)$ 至多 $C(d^{3/2}\|t\|_1^6+d^2\|t\|_1^8)$。[原四槽 Hölder 与任意平移](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md) · [原磁源的 Lee–Yang 展开](../../critical-3d-ising-spde/work/conditional-force.md)

令 $\gamma_T$ 为协方差 $T$ 的高斯密度。Fourier 反演得到 $p=\gamma_T+(\sum_{ijkl}\kappa_4(X_i,X_j,X_k,X_l)\partial_{ijkl}\gamma_T)/24+E$。以下是 $E$ 在原点的方向导数估计，并未假设对所有大场的相对点值展开。导数 $\partial_e^h$，$0\le h\le4$，只乘 $(it\cdot e)^h$（Fourier 符号约定不影响偶阶）。除以 $\gamma_T(0)$ 后，小动量误差由 $t\sim N(0,T^{-1})$ 的对应矩支付，$t\cdot e$ 方差至多一，而 $\|\|t\|_1\|_{L^k}\le C_{k,\tau}m$。大动量部分用 $|\mathbb E e^{it\cdot X}|\le1$ 和卷积噪声。$\|t\|_1>c d^{-1/4}$ 意味着 $|t|^2>c^2d^{-1/2}/m$；当抽出一半高斯权后，$\det T\le(1+\tau)^m$ 给出的归一费用为 $\exp(C_\tau m)$。因 $\|e\|_2\le\sqrt{m+\tau}$，各固定阶多项式代价也可吸收。两条高斯近似项用同一尾界。因此大动量误差为 $o(d^2)$。

$\partial_e^h(p/\gamma_T-1)(0)$ 为 $O_\tau(dm^4)$，上述 $E/\gamma_T$ 的至四阶导数有 (1) 右端的上界。将 $-\log(p/\gamma_T)$ 线性化再付 $O_\tau(d^2m^8)$。除以 $\gamma_T$ 的四阶高斯导数是四次 Hermite 多项式，其齐次四次项在 $e$ 上给 $\kappa_4((T^{-1}e)\cdot X)/24$。取四次导数得到 (1)，$-\log\gamma_T$ 的贡献为零。所有标记及相对误差使用同一 $p$。把 $e$ 的 $T^{-1}$ 范数扩大到任意固定常数只改变界的常数。

## 两个正方向的四次匹配足以传过不规则区间

置 $M=\mathbf1^{\mathsf T}C\mathbf1=v_{Lr}/v_r$，$J_r=v_r^2/r^9$。选择单胞方向 $u=T\mathbf e_i$ 和整片方向 $w=T\mathbf1/\sqrt M$。因 $M\ge m$ 而 $T_{ii}=1+\tau$，两者的 $T^{-1}$ 范数均至多 $\sqrt{1+\tau}$。式 (1) 精确选择了实际磁化读数，故
$$
 K[u^4]=d_r+O(\epsilon_r),\qquad K[w^4]=d_{Lr}+O(\epsilon_r),\qquad
 \epsilon_r=C_\tau(d^{3/2}m^6+d^2m^8)+o(d^2).                    \tag{2}
$$
同时有只依赖 $\tau$ 的常数 $C'_\tau$ 使
$$
 \sum_j u_j^4\le C'_\tau,\qquad
 \sum_j w_j^4\ge\frac{M^2}{m^3}=\frac{J_{Lr}}{J_r}.             \tag{3}
$$
前式用平移格块之间的协方差 $C_{ij}\le C/(1+|i-j|_\infty)$。相邻块用方差 Cauchy–Schwarz，较远的块用滑动红外 $G(x)\le C\chi_r/(r^2|x|)$，再除以 $v_r\asymp r^3\chi_r$。其四次幂的壳和在三维一致有界。后式用一阶和 $\sum_j w_j=(M+\tau m)/\sqrt M\ge\sqrt M$ 与 Hölder。[滑动红外，定理 5.6 及式 (5.36)](https://arxiv.org/html/1912.07973v4#S5.SS3)

真正的匹配输入只需要两条单向不等式。假定原态全高斯极限反设成立，故 $d_r\to0$。从任意足够大的二幂 $r$ 起，以 $r\mapsto r L(r)$ 连续前进，$L(r)$ 取不超过 $\min(\log r,d_r^{-1/100})$ 的最大二幂。若在这条轨道的每个充分大起点，都有 $\lambda_r>0$ 和与 $r$ 无关的 $0<c<C<\infty$ 满足
$$
       K[u^4]\le C\lambda_r\sum_j u_j^4,
       \qquad K[w^4]\ge c\lambda_r\sum_j w_j^4,                    \tag{4}
$$
则 $p_*=3/2$。单胞只需一个 $i$。例如有效作用在正方向上的四阶部分由 $\lambda_r\sum v_j^4$ 与相对大小不超过固定 $\zeta<1$ 的余量组成，便能支付 (4)。常数精度的单程匹配已足够，$\lambda_r$ 的数值及逐尺度 beta 函数均无需指定。

由所选 $m=L^3$ 有 $\epsilon_r=o(d_r/m)$。用 (2)–(4)，$\lambda_r\ge c'd_r$，又因 $J_{Lr}/J_r=M^2/m^3\ge1/m$，缩小常数可得
$$
                \frac{d_{Lr}}{J_{Lr}}\ge c_0\frac{d_r}{J_r}.       \tag{5}
$$
有限尺度的 $d_r>0$ 由探针的正系数及同站 $-\kappa_4(\sigma_x)=2$ 保证。沿此轨道迭代，至 $S$ 所需步数为 $o(\log S)$，因为 $L(r)\to\infty$。$d_S\le2$ 给 $J_S\le S^{o(1)}$ 于轨道站点。任意 $r\le R\le S=rL(r)$ 均有 $v_R\le v_S$（嵌套立方与 GKS），$J_R\le (S/R)^9 J_S$。相邻对数间距至多 $O(\log\log r)$，故得到全尺度上界。最后 $v_R\ge cR^6G(Re_1)$ 可在 $\ell^1$ 距离小于 $R$ 的小立方体上用 MMS 取得，于是 $R^3G(Re_1)^2\le C J_R\le R^{o(1)}$。临界反射下界已给 $p_*\le3/2$，遂得断言。[原模型的慢指数界](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

因此在任何 $p_*<3/2$ 的不规则分支，全高斯要求同一片有效作用的两个正方向发生无界的四次匹配失衡：沿此轨道无法选到固定 $c,C$ 使 (4) 保持。这里尚缺原模型导出的 (4)，在 $p_*=3/2$ 还需进一步减少 (5) 每步允许的常数损失。仅控制联合读数的首阶展开已经支付 (2)，它自己不会支付 (4)。特别地，条件于整片 $Y=0$ 时原自旋权乘 $\exp[-\sum_i X_i^2/(2\tau)]$，在每胞内引入负的全对耦合，原零场 GKS 不能直接用于这个后验。增大 $\tau$ 到随 $m$ 无界会破坏 (3) 中单胞方向的统一常数。这正是迁移到最近邻 Ising 后需要独立处理的粗场局域性与符号问题。

## 将胞内负平方改写成原铁磁图上的弱实场

上述后验可用正的 Hubbard–Stratonovich 分解保留最近邻铁磁作用。写 $n=r^3$、$s=n/(\tau v_r)$。令 $P$ 在每个胞上减去常数平均，取各胞独立的中心高斯场 $h\sim N(0,sP)$，嵌入原格且胞外取零。在每一胞上，$\sum\sigma_x^2=n$ 给准确恒等式
$$
 e^{-S_i^2/(2\tau v_r)}
 =e^{-sn/2}\mathbb E_h\exp\!\left(\sum_{x\in C_i}h_x\sigma_x\right).
                                                                    \tag{6}
$$
全片的联合测度相对于原零场自旋与上述高斯场的乘积，密度正比于 $e^{h\cdot\sigma}$。其自旋边缘为 $Y=0$ 后验，给定 $h$ 的自旋是原最近邻零场自由态施加这份有限支撑实场；所有 DSS 磁腿上界逐 $h$ 仍可用。$h$ 的边缘密度含真实的 $\mathbb E_\mu e^{h\cdot\sigma}$ 偏置。为控制偏置后的大场，反向条件于自旋给
$$
 h\mid\sigma\ \sim N(sP\sigma,sP),\quad
 \mathbb P\{\|h\|_\infty>2s+t\}\le2mn e^{-t^2/(2s)} .              \tag{7}
$$
沿上述轨道 $s\asymp1/(\tau\chi_r)$；原临界下界 $\chi_r\gtrsim r^{4/3}$ 使微观场以高概率一致趋零。任一非零固定 $y$ 另加胞内确定场 $y_i/(\tau\sqrt{v_r})$。保留中性随机场后，(6) 没有改动任何微观键强度。

确定的中心还具有涨落强制性。对每胞求和为零的实荷 $f$，其零场谱能量满足
$$
            f^{\mathsf T}G f\le K\chi_r\|f\|_2^2 .                 \tag{8}
$$
先在 $\beta<\beta_c$ 且 $\beta\ge\beta_c/2$ 工作。写 $s_p=\max(1,\lceil1/\|p\|_\infty\rceil)$。当 $p$ 足够接近原点，对 $\|q\|_1\le\|p\|_\infty$ 的小窗，ADC 推论 5.5 和轴向谱单调性给 $\widehat G(q)\ge\widehat G(p)-C/\beta$。用论文式 (5.28)、(5.30) 在 $s_p$ 的高斯动量窗上积分得 $\widehat G(p)\lesssim \chi_{s_p}$；加性常数由 $\chi_{s_p}\ge1$ 支付，离原点用通常红外界即可。由滑动红外及单调性，$\widehat G(p)\le C\chi_r[1+(r\|p\|_\infty)^{-2}]$。各独立格盒上解 Neumann 方程可写 $f=\nabla^*F$，流只走胞内的边，$\|F\|_2^2\le Cr^2\|f\|_2^2$，由盒的第一正 Laplace 特征值 $\gtrsim r^{-2}$ 得到。Fourier 空间 $|\widehat f(p)|^2\le C\|p\|_\infty^2\sum_j|\widehat F_j(p)|^2$，即可积分。对有限支撑 $f$ 取自由临界极限得到 (8)，常数与胞数无关。[ADC 推论 5.5、定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) · [格胞的 Neumann 流](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md)

在真实中性实场的边缘负对数密度 $B(h)=|h|^2/(2s)-\log\mathbb E_\mu e^{h\cdot\sigma}+\mathrm{const}$ 中，由 (8)，当固定 $\tau$ 足够大时
$$
              \frac{1}{2s}I\ \preceq\ B''(0)\ \preceq\frac1s I
                          \qquad\text{于 }\operatorname{Ran} P .     \tag{9}
$$
这给出同一分块核的高斯中心涨落估计。非零背景 $h$ 的 $B''(h)=s^{-1}I-P\operatorname{Cov}_{\mu_h}(\sigma)P$ 作用在有号荷上，逐项的 DSS 界不能直接替换 (8)。若用 (7) 分开小场与大场，还须证明小场在整个块上的非线性响应足以传递 (4)。

具体而言，对 $Y=0$ 的后验 $\mu_0$ 有 $K[e^4]=-\tau^{-4}\kappa_{4,\mu_0}(e\cdot X)$。在上述实场边缘中取期望，记 $m_h,v_h,t_h,k_h$ 为 $e\cdot X$ 在 $\mu_h$ 内的前四个累积量。翻号对称性和四阶矩分解给
$$
 \kappa_{4,\mu_0}(e\cdot X)=
 \mathbb E k_h+4\mathbb E[m_h t_h]+3\operatorname{Var}(v_h)
      +6\operatorname{Cov}(m_h^2,v_h)+\kappa_4(m_h).
$$
(4) 所需的两个方向均为正，故 $v_h\le\operatorname{Var}_{\mu}(e\cdot X)$。要利用这种实场分解，必须同时估计四阶式中的方差及混合项；仅把每胞场限制为小幅度仍会漏掉它们。

对一个固定胞 $C_i$，(9) 的同一强制界对任意其余胞的中性场及任意本胞场都成立，只在该胞上取二次型。事实上，DSS 及 $\sup_{x\in C_i}\sum_{y\in C_i}G(x,y)\le C\chi_r$ 给 $|f|^{\mathsf T}G|f|\le C\chi_r\|f\|_2^2$ 于所有支撑在 $C_i$ 的 $f$，可直接代入每一真实场下的该局部 Hessian。这支付一个胞的任意外部记录涨落。跨许多胞的 $P$ 仍有符号。

也可在原外场的凸势上读取相同的四次系数。令 $\Gamma=(\log\langle e^{z\cdot X}\rangle+\tau|z|^2/2)^*$ 为凸对偶。其原点 Hessian 是 $T^{-1}$；原源三次导数为零，逆函数求导给 $\partial^4\Gamma(0)[e^4]=-\kappa_4((T^{-1}e)\cdot X)$。此式对任意有限 $m$ 精确。式 (1) 的作用是将同一方向在归一分块密度上的 Wilson 四次读数与这个对偶读数比较到 $o(d_r)$；仅作凸对偶并未给出 (4)。

## 精确的反向硬钉匹配

还可将同一负平方直接写成互不共享顶点的硬钉对的正混合，适用于全部有限胞。给定胞内自旋，置 $N_\pm=|\{x:\sigma_x=\pm1\}|$，$t=N_+N_-$，$a=2/(\tau v_r)$。由于 $S_i^2=n^2-4t$，去掉构形无关常数后权为 $e^{at}$。取 $t_j=j(n-j)$、$0\le j\le\lfloor n/2\rfloor$，定义
$$
 b_k=k!\,[t_0,\ldots,t_k]\exp(a\,\cdot),\qquad
 e^{at}=\sum_{M}b_{|M|}\prod_{\{x,y\}\in M}\mathbf1_{\sigma_x\ne\sigma_y}.
                                                                    \tag{10}
$$
求和遍及胞内无向点对的所有匹配，包括空匹配。证明是节点 $t_j$ 上的 Newton 插值。对每份实际记录，$t=t_{\min(N_+,N_-)}$ 正好是节点；$\prod_{j<k}(t-t_j)=(N_+)_{\underline k}(N_-)_{\underline k}$，而右侧除以 $k!$ 即该记录中 $k$ 对异号匹配的数目。正指数的各阶差商皆为正，因此 (10) 可用于概率解体。各胞同时展开，给定一组匹配和每对方向后，完整自旋条件律就是原图上的普通铁磁 Ising 加这些硬钉。删去两端并将相邻键转为实场亦可。每枚硬钉对在所属胞的 $S_i$ 中正负相消，任意在各胞内常数的磁源只需作用于剩余站点。非零粗场位移只给各胞另加确定磁场，不改变 (10)。

系数满足
$$
                 a\le b_{k+1}/b_k\le a e^{an}.                    \tag{11}
$$
由差商的单纯形积分，$b_k=a^k\mathbb E\exp(aZ_k)$，其中 $Z_k$ 是以均匀单纯形权重对 $t_0,\ldots,t_k$ 求平均。取 $k$ 枚独立均匀 $[0,1]$ 点，$N_k(u)$ 数不超过 $u$ 的点，于是 $Z_k=\int_0^1 t_{N_k(u)}du$ 具有所需分布。多加一个独立点后，$0\le Z_{k+1}-Z_k\le n$，得 (11)。对给定自旋及 $l$ 枚规定不交边，从包含它们的每份匹配中删去这 $l$ 边并用 (11) 比较权重，得到同时入选概率至多 $(ae^{an})^l$。

令 $b\ge1$ 为格距。$s=n/(\tau v_r)$ 有界，故每胞两个不同标记的端点相距 $\le b$ 的概率至多 $C_\tau(1+b)^3/J_r$，同一标记的两个端点相距 $\le b$ 的概率至多 $C_\tau(1+b)^3/\chi_r$。全片的第一个估计也包括邻胞之间的近遇，乘 $m$ 即可。确实，选两枚不同边时先定第一个端点并在其 $O((1+b)^3)$ 邻域定另一近端，另外两个端点各有最多 $n$ 种选择；对全片有 $O(mn^3(1+b)^3)$ 种可能。跨胞时在给定全体自旋后各胞匹配独立，两种情况用同一 $(ae^{an})^2$。单边短距的选法仅为 $O(mn(1+b)^3)$。这些都是对任意真实自旋构形一致的条件上盖。若 $J_r\to\infty$，在相应原尺度可以令 $m,b$ 都充分慢地趋无穷，以高概率得到所有端点遥分的真实反向硬钉，胞内匹配性则无须概率误差。估计 (4) 要求原四点量级的精度，单凭概率趋一不能丢弃异常部分。

对 $b\ge2$ 且上述近遇均不发生的记录，将每枚反向钉的方向也积分。给定其余微观自旋，每对 $x,y$ 的邻场为 $h_x=\beta_c\sum_{z\sim x}\sigma_z$、$h_y=\beta_c\sum_{z\sim y}\sigma_z$（零外源）。两端自由求和为 $4\cosh h_x\cosh h_y$，强制反向为 $2\cosh(h_x-h_y)$。因此条件相对因子恰为 $[1-\tanh h_x\tanh h_y]/2$，整批因子相乘；所有端点在格图中构成独立集。每对生成的因子落在 $[(1-\tanh^2(6\beta_c))/2,(1+\tanh^2(6\beta_c))/2]$，有与 $r$ 无关的正下界。它仍在远隔的两个微观星之间传递偶关联。

另有逐翻转的近邻价格。把胞内任意点集 $A$ 上的自旋全部翻号，记胞内边界的边数为 $|\partial A|$。两个 $S_i^2$ 相差 $4|(\sum_{x\in A}\sigma_x)(\sum_{x\notin A}\sigma_x)|\le4|A|(n-|A|)$。对格盒内的有序点对采用逐坐标改动的最短路，每条边至多承载 $Crn$ 条这样的路，故 $|A|(n-|A|)\le Crn|\partial A|$。跨胞翻转取各胞边界之和，从而
$$
 \left|\Delta\sum_i\frac{S_i^2}{2\tau v_r}\right|
               \le C\frac{r}{\tau\chi_r}\sum_i |\partial_{C_i} A| .      \tag{12}
$$
在已知临界下界下，单位界面边费用趋零。这利用了微观自旋的二值性。式 (10)–(12) 给四次匹配提供了两个原格抓手：同胞正负硬钉不消耗所测磁荷，且微观翻转的单位边扰动趋零。大量边的累计影响与稀钉对的长距偶关联仍是从这些恒等式走到 (4) 时要控制的量。

## 只支付四阶张量的负部

在粗坐标基上置 $K^\pm_{abcd}=\max(\pm K_{abcd},0)$，$N_\pm=\sum_{abcd}K^\pm_{abcd}$；这里的 $N_\pm$ 只用于四阶张量。单胞方向 $u_i=T\mathbf e_i$ 逐项非负。任意固定 $a,b,c,d$ 都有
$$
 \sum_i T_{ia}T_{ib}T_{ic}T_{id}\le C'_\tau
$$
（各列四次和有界再用 Hölder）。对 (2) 的第一个式子按 $i$ 求和可得 $N_+\ge m(d_r-O(\epsilon_r))/C'_\tau$。同时实际格胞中 $T\mathbf1$ 的每个分量均与 $M/m$ 可比，其中固定的 $\tau$ 可并入常数。对 $C\mathbf1$，任一细点在大立方内至少有一个朝里的大小 $Lr/2$ 正交象限，其磁质量由坐标反射、$\chi_{Lr/2}\asymp\chi_{Lr}$ 下盖；另一侧用整大盒易感率上盖。对该胞细点求和并用 $v_r\asymp r^3\chi_r$ 即得。故
$$
 K[w^4]\ge\frac{M^2}{m^4}\big(c_1N_+-C_1 N_-\big).              \tag{13}
$$
因此只需每个轨道窗上 $N_-\le\delta m d_r$，其中 $\delta>0$ 为足够小的固定常数，即有 (5)。此条件允许任意长程顶点甚至很大的总正质量。由 (1) 对四个坐标用极化定理，从 $K$ 换到准确的凸对偶张量 $\bar K=\partial^4\Gamma(0)$ 时，每项误差 $O_\tau(\epsilon_r)$，所有绝对误差的和至多 $C_\tau m^4\epsilon_r=o(m d_r)$，用的是上面固定的 $m\le d_r^{-3/100}$。两种负部预算遂可互换。若 $p_*<3/2$ 且全高斯，则在每条这样的自适应轨道上，二者的负部均须在无穷多个窗口达到 $c m d_r$。

在单位格胞 $r=1$，$|X|^2=m$ 在所有自旋构形上完全相同。于是精确 Wilson 张量满足 $K_{abcd}=\tau^{-4}[-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)]\ge0$。这给 (13) 所需符号一个无误差的最近邻原格起点；在粗场上如何控制新生成的负部仍需证明。

## 缓升噪声的价格

单独使用精确凸对偶张量，可把 (13) 写成允许慢增不均匀噪声的形式。令 $T=C+\operatorname{diag}(\tau_i)$，$b=1+\max_i\tau_i$，$0<\tau_i$。设 $b\lesssim M/m$。上述和界改为 $Cb^4$，而 $w_i\asymp\sqrt M/m$ 的常数仍统一。因此有
$$
 d_{Lr}\ge\frac{M^2}{m^3}\left(c_2 b^{-4}d_r
             -C_2\,\frac{\sum(\bar K_{abcd})_-}{m}\right).          \tag{14}
$$
若 $b=L^{o(1)}$ 且沿轨道每步的负部至多 $\delta m d_r b^{-4}$，仍推出 $p_*=3/2$：迭代中的额外对数损失 $4\sum\log b=o(\sum\log L)$。对不均匀噪声，这里只用精确凸对偶公式。若所有方差有统一正下界，(1) 的 Fourier 证明对 $\tau_i\ge\tau_0$ 也可使用：将噪声对角预白化，$\operatorname{tr}(D^{-1/2}CD^{-1/2})\le m/\tau_0$，尾部的行列式代价仍至多 $\exp(C_{\tau_0}m)$；对方向误差另付实际的 $\|T^{-1/2}e\|^4$。若 $b$ 亚幂，选择更慢的 $L$ 即能控制这些误差。

单靠调大读数噪声，(14) 的负部预算可能持续失败。作为证明方法的对照，在格点上取一份归一的三维离散无质量 Gaussian free field $Z_x$，再取独立于它且逐站独立的 $P$ 枚公平符号和 $U_x=P^{-1/2}\sum_{j\le P}\varepsilon_{xj}$。令 $X_x=\sqrt{1-\eta}\,Z_x+\sqrt\eta\,U_x$，固定 $0<\eta<1$。其同点方差一，$C_{xy}\asymp (1+|x-y|)^{-1}$，且原负四点张量精确为 $d\sum_x\mathbf e_x^{\otimes4}$，$d=2\eta^2/P$ 可任意小。对 $L$ 立方有 $M/m\asymp L^2$，而父磁化亏损恰为 $d m/M^2$。代回 (14)，在 $b=o(M/m)$ 时得到
$$
                    \sum(\bar K_{abcd})_-\ \ge\ c m d b^{-4}.       \tag{15}
$$
所以即使任意选各胞噪声，所有亚幂方差都可能留下与该判据要求同阶的负部。这个比较场有独立的高斯传播分量和局域符号分量。原最近邻单站 Ising 的 $\sigma_x^2=1$ 及 (10) 的硬钉方向仍可能进一步约束它的顶点。

另一种设想是使整个截肢矩阵 $T^{-1}$ 的元素均非负，以便对任意正四点直接保号。在平移不变的有限周期格上这一做法本身有谱价格。若附加噪声协方差为半正定且平移不变，$T\mathbf1=t_0\mathbf1$，$t_0\ge M/m$。若另有 $T^{-1}_{ij}\ge0$，其行和为 $1/t_0$，故其算子范数至多 $1/t_0$。于是 $T\succeq t_0 I$，每枚单胞的 $\ell^4$ 列价格至少为 $t_0^4$。只靠该种逐项正截肢会同时失去所求的磁化率放大。需利用原四点和原二点之间共享同一自旋规格的结构。

## 有限窗口的局部吸收怎样给出粗坐标的符号

上一节的比较场说明单靠调节 $\tau$ 会失败。对已经包含局部吸收信息的首阶切向，可以把这项信息转给 (13)，并保持常数对窗口边长统一。这里给出由连续核到格块的独立引理。

以一条真实子列提取单位胞 $Q$ 的方差归一协方差 $C$ 和 $U=\lim(-\kappa_4)/d_r$。在此引理中只用 $C$ 的径向 Stieltjes 表示以及 $U$ 的局部测度解释。$C$ 的位置测度可包含接触，$C(B_D)\le C_0D^2$ 于 $D\ge1$，来自滑动红外及单位胞规范。写 $A=C^{-1}$（正的从属 Brownian 生成元，可含杀灭）。$\Omega$ 是有限个互不重叠的单位胞的并，$B$ 取胞积分，$B^*$ 将胞向量延为各胞内的常数、胞外为零；$P_0=B^*B$。都在同一窗口取
$$
 T_\Omega=\tau I+BCB^*,\quad H=CB^*T_\Omega^{-1},\quad
 M_\lambda=\lambda(A+\lambda)^{-1},\quad\lambda=1/\tau .
$$
$M_\lambda$ 是全空间的正次概率卷积核。其位置核为一个原点原子加径向非增密度，来自从属半群的正高斯混合；由带常数杀灭的势表示，作为测度 $M_\lambda\le\lambda C$。在任一单位胞上，对任意有界输入 $f$，
$$
 \| (I-P_0)M_\lambda f\|_{L^\infty(\Omega)}
      \le \varepsilon\|f\|_\infty,\qquad \varepsilon\le C_1\tau^{-1/3},
               \quad \tau\ge1 .                                     \tag{16}
$$
每个径向递减概率密度均可按球半径分层为均匀球测度的正混合。在 $D\ge1$ 内的小球部分连同原子，总质量至多 $M_\lambda(B_D)\le C_0\lambda D^2$。较大各均匀球在固定有界平移下的总变差至多 $C/D$，由平移球的对称差体积得出。取 $D=\tau^{1/3}$ 后，任两同胞位置的行差即给 (16)。这只使用平移模量，对带体接触的核同样适用。

对任何有限胞向量 $a$，$\|a\|_\infty\le1$，令 $g=Ha$。$g$ 是有限源的有界势，满足
$$
 g=M_\lambda[g+\mathbf1_\Omega(B^*a-P_0g)],\qquad
 g=Q_\Omega[B^*a+\mathbf1_\Omega(I-P_0)g],\qquad
 Q_\Omega=(A+\lambda\mathbf1_\Omega)^{-1}\lambda\mathbf1_\Omega .
$$
二式皆由 $(A+\lambda P_0)g=\lambda B^*a$ 得到；在有界紧源上亦可先加均匀杀灭再撤去。$Q_\Omega$ 是在 $\Omega$ 内按率 $\lambda$ 被吸收的位置分布，行质量至多一。记 $e=\|(I-P_0)g\|_{L^\infty(\Omega)}$，第一式给 $e\le\varepsilon(2\|g\|_\infty+1)$，第二式给 $\|g\|_\infty\le1+e$。所以对足够大的固定 $\tau$，$e\le3\varepsilon/(1-2\varepsilon)=:\eta$。特别地对几乎处处的 $x\in\Omega$，
$$
                  \sum_i |(I-P_0)H_i(x)|\le\eta,qquad H_i=H\mathbf e_i .
                                                                    \tag{17}
$$
由于 $a$ 只取有限维 $\ell^\infty$ 单位球，取有限个符号向量即可。此论证容许非周期有限窗口。若需要比较胞外的行，第二式也给 $|g-Q_\Omega B^*a|(x)\le\eta Q_\Omega1(x)$。

所需的原模型输入可以减至一项共同的有限势。设
$$
 U_\lambda(f_1,f_2,f_3,f_4)
    :=U(S f_1,S f_2,S f_3,S f_4)\ge0,
 \qquad S=(I+\lambda\mathbf1_\Omega C)^{-1},\quad f_i\ge0,        \tag{18}
$$
其中 $f_i$ 是 $\Omega$ 内的有界测试，或已证正性可由适当近似延伸到以下测试的类。这里所用的 $\lambda$ 可以是同一个足够小的正常数，所有腿用同一个 $\Omega$。令 $b_i=B^*T_\Omega^{-1}\mathbf e_i$，则
$$
 S^{-1}b_i=\lambda\mathbf1_\Omega [B^*\mathbf e_i+(I-P_0)H_i].
$$
这是把 $T_\Omega^{-1}+\lambda BC B^* T_\Omega^{-1}=\lambda I$ 代回的精确式。记极限胞张量 $K^0_{ijkl}=U(b_i,b_j,b_k,b_l)$。对每个 $x$，括号内第一项是所在胞的指标，第二项按所有指标加绝对值的和至多 $\eta$。利用 (18) 的四线性正性展开并求和，有
$$
 \sum(K^0_{ijkl})_-
 \le \lambda^4[(1+\eta)^4-1] U_\lambda(\mathbf1_\Omega^4),\qquad
 \sum K^0_{ijkl}\ge \lambda^4(1-\eta)^4 U_\lambda(\mathbf1_\Omega^4).
                                                                    \tag{19}
$$
因此负质量至多为总正质量的 $O(\tau^{-1/3})$，常数独立于 $L$。此种相对负部界即已足够用于 (13)：$N_+\ge c_\tau m d_r$，父方向上的负项又只能消耗正项的固定小份额。对固定 $\tau$ 与固定窗口，原胞张量的 $d_r$ 首阶极限由 (1) 给出；先逐窗口取极限，再作慢的对角选择。

在能取得正全截肢表示 $U(f_i)=\int\prod (Cf_i)(x_i)\,V(d\mathbf x)$ 的切向上，(18) 是其直接后果，$CS=(A+\lambda\mathbf1_\Omega)^{-1}$ 为正。也可直接引用局部有限势的首阶正性，不需要重构整个 $V$。仅有 $A^{\otimes4}U$ 作为分布正时，还要留意零频余项；仅有严格历史记录的体积结论也未自动给 (18)。原格已有对局部吸收得到 (18) 的构造用到了胞内更细尺度的磁平方可积控制。任意非正则锚上，仍须用原硬钉或四副本信息建立该共同有限势的正性或相应负部上界。若所有轨道站点的每个固定窗口切向均有 (18)，由有限窗紧性可选增长得足够慢的 $L(r)$，对 (13) 保住常数，再按 (5) 排除全部 $p_*<3/2$ 分支。[已有的局部磁平方正势](../../critical-3d-ising-lorentzian/work/marked-wick-trace-amputation.md) · [严格历史记录的体积输入](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)
