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
