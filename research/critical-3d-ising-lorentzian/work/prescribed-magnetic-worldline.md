# 四个预定时空点的物理缺口与独立实时间读数

任取四个预定的、互不相同的横向位置 $x_1,\ldots,x_4\in\mathbb R^2$。在精确临界最近邻三维 Ising 无限自由态中，给定
$$
                     b>\gamma=\frac{19-7\sqrt7}{2},
$$
可选四枚固定的实紧光滑时间形状 $f_i$ 与无界 SQ 子列，使四个真实点脉冲 $A_i=A_R(\lfloor Rx_i\rfloor,f_i)$ 满足
$$
               \limsup_R R^b
     |\omega(A_4 A_3 A_2 A_1)-{\rm Wick}_R(A_4 A_3 A_2 A_1)|=\infty .
                                                                    \tag{1}
$$
四个时间支撑严格依次分离，相邻两窗的最短间隔大于横向最大间距。点脉冲只沿各自独立的实时间变量抹平，以原磁化长腿 $h_R^{-1/2}$ 归一；改用题面 $b_R R^3$ 亦可。该式读取有序连通 Wightman 的复模。由于使用固定的四条原世界线，若获得常数下界，便能排除该 SQ 子列为高斯。[固定世界线的原场识别](timelike-point-magnetic-pulse.md)

## 将真实四源的接通从任意固定点传给四个面片

记 $H$ 为图，$G$ 为其自由二点，$p_H(ab;cd)$ 为两份分别有源的独立整数电流在并图中四端接通的概率。对彼此相距在 $[\delta R,MR]$ 的任意四点，负累积量恰为 $2G(a,b)G(c,d)p_H(ab;cd)$。在 SQ 下，所有这些磁腿在全格均介于 $c_{\delta,M}h_R$ 与 $C_{\delta,M}h_R$；固定大自由盒内也有相同的带内边余量比较。[自由盒内逐点的磁腿下盖](interior-point-correlation.md)

以 $u,v,c,d$ 为当前四点，令 $\mu$ 是一枚远离这四点的非负格点概率权，距各点均在 $[\delta R,MR]$。可在原 $uv+0$ 源加真空的分量 $T$ 上标一次实际访问。记
$$
    m_z=\frac{G(u,z)G(z,v)}{G(u,v)},\qquad
    U=\sum_z\frac{\mu(z)}{m_z}\mathbf1_{z\in T},\qquad
    L=1-\frac{G_{H-T}(c,d)}{G_H(c,d)} .
$$
二点遇删点作零。原分离分量的两种揭示次序给
$$
       \sum_z\mu(z)p_H(uz;cd)\le E[UL],\qquad
       EL=p_H(uv;cd),\qquad EU=1,\qquad 0\le L\le1 .               \tag{2}
$$
在先揭 $cd+0$ 分量的次序，带标分离质量须同时保留 $uz$ 和 $zv$ 两磁腿；以一上盖第二条腿的余图比就得到不等式。先揭 $uv+0$ 则留下 $(1-L)U$ 的原质量。(2) 对实际固定的四端逐构形使用。[带一枚访问的双次序等式 (13)](palm-arc-relay.md#以另一枚真实磁端的占据替换近根)

设 $\sup_{y\in{\rm supp}\,\mu}\sum_z\mu(z)G(y,z)\le C h_R$。每个固定宏观平盘上逐格至多 $C/R^2$ 的概率权、固定体窗上逐格至多 $C/R^3$ 的概率权都满足这一行和界。事实上二维平盘中已经可以对 SQ 的 $3/2$ 次幂包络求和。这一假设使任意整数 $m\ge1$ 上有 $\|U\|_m\le C m^2$。为见此，置 $D_{zz}=\mu(z)/m_z$、$F(z)=G(z,v)$。真正源加真空分量的全阶占据估计给
$$
                     EU^m\le (C m^2)^m
                             \frac{[(GD)^mF](u)}{G(u,v)} .
$$
在 $\mu$ 的支撑内有 $m_z\asymp h_R$，$F(z)/G(u,v)\le C$，$\sum_zG(u,z)D_{zz}\le C$。每个后续行和由假设至多为 $C$，故右侧至多 $(C' m^2)^m$。用有限图占据式时可先在点源 $\delta_v$ 中添任意小的正背景、把所有测试率乘一个共同的小数，消去齐次因子后再撤背景；固定 $R$ 后自由耗尽。此处只需真源分量的矩上盖。[原有限图全阶占据矩 OM2](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md) · [点根与固定远磁端的应用 (4)](thermal-current-survival.md#一枚根附近的确定性电势)

在 (2) 对 $p=EL>0$ 取 $m=\max(2,\lceil\log(1/p)\rceil)$，Hölder 给 $E[UL]\le C p[2+\log(1/p)]^2$；$p=0$ 时左边为零。令
$$
        \Phi(s)=\min\{1,C s[2+\log(1/s)]^2\},\qquad \Phi(0)=0 .
$$
取大 $C$ 使 $\Phi(s)\ge s$ 于 $[0,1]$。$\Phi$ 递增凹，故每次随机更换一枚端点后，都可以在 $\Phi$ 内取已经换过的端点的平均。预先另置四枚彼此及与原四点分离的正磁盘，分别记其格概率权为 $\mu_i$。以它们依次代替原四点，轮换两条磁腿及每条腿的标记次序即足够。整个过程中所有长腿都在同一比较范围，故
$$
    E_{\mu_1\otimes\cdots\otimes\mu_4}p_H(z_1z_2;z_3z_4)
           \le\Phi^{\circ4}(p_H(ab;cd))
           \le C'\,p_H(ab;cd)[2+\log(1/p_H(ab;cd))]^8 .            \tag{3}
$$
最后的对数幂使用每轮的输入均不小于最初的 $p_H$。磁腿加权的面片接通率与这里按四份独立概率平均的值在固定倍数内相同。可把四盘全体一次平移，放在远离目标构形紧集的预定位置，其内在四点读数由平移不变性保持。于是 (3) 的常数对给定分离紧集的全部目标四点统一。任一四个分离体窗若有归一化四阶缺口的常数下界，所有这些预定点上的负累积量除以 $h_R^2$ 就均有常数下界。

在本单元已经给出的临界 SQ 子列上，四个固定面盘的归一负累积量至少为 $c_\epsilon R^{-\gamma-\epsilon}$。用 (3)，将对数幂吸收到任意小的幂损失中，得到
$$
       \inf_{\substack{a,b,c,d\in Q_{MR}\\
                            \min_{i\ne j}|a_i-a_j|\ge\delta R}}
                \frac{-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)}
                     {h_R^2}\ \ge\ c_{\delta,M,\epsilon}
                                      R^{-\gamma-\epsilon} .        \tag{4}
$$
这里 $a_1,a_2,a_3,a_4$ 指这四个格点；只取非空的构形族。固定的 $\delta,M$ 可以在挑选好尺度后配置。沿每个 $p_*=\liminf[-\log q(r)]/\log r$ 的内点支可沿相应子列用 $\min\{p_*(p_*-1)/2,p_*(3-2p_*)/(3-p_*)\}$ 代替 $\gamma$；在 $p_*=1,3/2$ 分支为任意小的幂。若 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 正则变化，全尺度可取 $p(p-1)/2+\epsilon$。若 $q(R)=\ell(R)/R$ 且 $\ell$ 慢变趋零，全尺度可用 $c_\epsilon\ell(R)^{1/2+\epsilon}$；在 (3) 中对 $\ell$ 本身吸收其对数损失。后二者取 $h_R=q(R)$。这是对四个确定的真实端点的估计，允许它们同处欧氏格层。[四个面盘缺口的记录与全尺度输入](averaged-root-retarded.md)

## 从四个真正指定的端点取得固定洛伦兹实验

仍取一组预定横点，将四个点自旋分别放在欧氏层 $0,\lambda R,2\lambda R,3\lambda R$，$\lambda$ 为任意先固定的正整数。以 $X_{i,R}=h_R^{-1/2}Z_{\lfloor Rx_i\rfloor}$。把三个热间隔同时换为复数 $\lambda z$，写 $F_R(z)$ 为此原态有序值减其匹配 Wick 值，故 $-F_R(1)$ 满足 (4)。用实偶滤核 $\widehat g_n(E)=1-(1-\widehat\eta(E/n))^n$ 独立地抹平每个时间插入，$\eta$ 是固定短紧支撑的非负光滑自相关，$\int\eta=1$。$g_n$ 支撑固定，任一固定 Schwartz 半范数只长 $n$ 的固定幂。在 $|E|\le cn$ 上，$1-\widehat g_n$ 连同固定阶导数为 $O(n^C2^{-n})$。[紧滤核的构造与界 (2)–(3)](lorentz-spectral-return.md#紧时间滤波和低能误差)

所得函数 $F_{R,n}$ 在右半平面解析，到虚轴的边值是四个点脉冲的真实有序读数。对这里随格距增长的点算符，需要两条尺度一致的估计：
$$
       |F_{R,n}(1)-F_R(1)|\le C e^{-c'n},\qquad
       |F_{R,n}(is)|\le C(1+n)^C(1+|s|)^C .                        \tag{5}
$$
在三个正部分能量 $E_j$ 上用[世界线证明的二进壳预算](timelike-point-magnetic-pulse.md#四次真实插入的能尾与空间位移)。热误差乘子是 $e^{-\lambda\sum_j E_j}(\prod_i\widehat g_n(E_{i-1}-E_i)-1)$。将每个 $E_j$ 在负半轴光滑截到 $E_j\ge-2$，对非负谱无影响。壳 $K\le c_0 n$ 取足够小的 $c_0$ 使所有差在滤后低能区；热权配导数给 $O_l((1+n+K)^{C_l}2^{-n})$。在 $K>c_0n$ 壳，至少一个正部分能量是 $K$ 的固定倍数，另两枚能量下界为 $-2$，故得 $O_l((1+n+K)^{C_l}e^{-c_1K})$。这些重标导数控制同样的 Chebyshev 系数；每壳另至多付 $C K^3$，在高于 $cR$ 的壳用 Fourier 反演有相同费用。求和即证首式。第二式用同一世界线壳估计，对四份实核分别平移到 $0,\lambda s,2\lambda s,3\lambda s$，有限阶 Schwartz 半范数满足所写的多项式界。真实模型与匹配 Gaussian 参照均适用。

任选 $\gamma<a<b$，先取 $J=[u,v]\subset(0,\infty)$ 使右半平面 $z=1$ 处 $iJ\cup(-iJ)$ 的调和测度 $m=(2/\pi)(\arctan v-\arctan u)>a/b$。取固定 $\lambda$ 使 $\lambda u$ 大于横向最大间距并留支撑余量。在 (4) 的 $R^{-a}$ 子列取 $n=\lceil C_0\log R\rceil$。对 $F_{R,n}(z)/(1+z)^{C+1}$ 用调和测度和 (5)，实自旋与实对称转移使两段边值互为共轭，得到
$$
            \max_{s\in J}|F_{R,n}(is)|
                     \ge c R^{-a/m} (1+\log R)^{-C_J} .
$$
有限分割 $J$，取子列使最大值总落在同一小区间，对应的四个时间窗严格按所需因果间隔排序。若每组固定实紧光滑测试的连通值乘 $R^b$ 在该子列都一致有界，对四线性形式用 Baire 一致有界原理，便得到一次有限阶 $C^k$ 半范数的统一上盖。代入上述实际平移滤核，最大值至多为 $C R^{-b}(1+\log R)^{C_k}$，与 $a/m<b$ 矛盾，故存在 (1) 的固定形状。该论证也可使用其它分支在 (4) 中相应的幂。[调和测度及固定四测试的提取 (7)–(8)](lorentz-spectral-return.md) · [原高斯切向的世界线消失](timelike-point-magnetic-pulse.md#与同一磁化切向相认)
