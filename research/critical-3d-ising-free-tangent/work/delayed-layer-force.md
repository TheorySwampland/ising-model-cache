# 把六自旋层源移到宏观时间

在三维最近邻、零场、精确临界的无限自由态，假设没有一倍率易感率增长。取[三动量择一](three-momentum.md)中达到门槛的共同尺度 $R_j$。下面给这列尺度上的两项结论。

* 六自旋层源可以移到距离反射面 $R$ 层处，继续同原磁态比较；其归一投影范数的下极限大于 $0.0197$。这个下界容许切向协方差有位置接触。
* 若把磁态参照也向外移动，可对整个序列共同移动 $o(\sqrt{\chi_R})$ 层而保持原下界。到固定比例的 $R$ 时，有一个明确的分支：有限能量部分本身保留谱展宽，或一份正的谱权落在时间长度从 $c\sqrt{\chi_R}$ 到 $o(R)$ 的区域。

这些都是原二点择一的后果。要从它们反证全高斯，沿用[洛伦兹一倍率条件定理](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)，其独立复核状态见该单元。

## 保留原参照的时间位移

使用[层预解式](plane-resolvent.md)的记号，$T=e^{-E}$，$E$ 为格点时间能量，$H=2R^2(\cosh E-1)$，$b=7/8$，$X=(b+H)^{-1}$。$u$ 是以 $K_b$ 滤波并归一的磁态，$Q=I-uu^*$，$w=QXu$。$u$ 的谱概率记为 $m_R$，故 $\|w\|^2=\operatorname{Var}_{m_R}X$。该文的三频率比较给
$$
 \liminf_j\|w\|^2\ge v_*:=\frac{124}{2205}(5-3\sqrt2)>0.0425 .
$$
先在所述有限截面无限长圆柱上作算符计算。$W=R(T^{-1}-T)^{1/2}$，$v$ 为横向磁波包，$g(b)=\|W(b+H)^{-1/2}v\|^2$，层源 $j$ 满足 $Hv=R^2(\gamma v+j)$，其中 $\gamma=2\cosh(2\kappa)-2>0$。上一公式还给出**投影前**的等式
$$
 -\frac{W(b+H)^{-3/2} j}{(\gamma+b/R^2)\sqrt{g(b)}}
                 =(X-c_R)u,\qquad c_R=(\gamma R^2+b)^{-1}.          \tag{1}
$$
这只需将 $(b+H)^{-1}H=I-bX$ 展开。令 $w_\ell$ 为在 (1) 左边将 $j$ 换成 $T^\ell j$ 后施以同一个 $Q$ 的向量。所有谱乘子可交换，因而 $w_\ell=Q T^\ell(X-c_R)u$。原格上 $j$ 是相邻两层间一个预定六自旋函数在目标层的条件均值。其自相关展开的两端现在至少相隔 $2\ell$ 个时间步，与磁参照的混合项至少相隔 $\ell$ 步：所用有界滤波函数可在固定 $R$ 用非负次幂的转移多项式逼近，多项式系数允许有号。固定 $R$ 先逼近热力学极限，再沿 $R_j$ 取极限，按[圆柱逼近和向外取层的恒等式 (6a)](plane-resolvent.md)即可。

对 $\ell\ge0$，由 $H\ge R^2 E^2$ 和 $1-e^{-\ell E}\le\ell E$，
$$
 \|w_\ell-w\|\le\|(I-T^\ell)(X-c_R)u\|
       \le \frac{\ell}{2R\sqrt b}+c_R .                              \tag{2}
$$
因此取 $\ell=\lfloor R/10\rfloor$，范数下极限大于 $0.152$。以若干延迟的概率混合平滑六自旋模板时，(2) 中 $\ell$ 可换成平均延迟。

任意固定 $\tau>0$ 时还可直接利用谱变量的单调性。取 $\ell=\lfloor\tau R\rfloor$。给定 $x=X>0$ 写 $E_R(x)=\operatorname{arcosh}(1+(1/x-b)/(2R^2))$，$E_R(0)=\infty$。函数 $a_\ell(x)=e^{-\ell E_R(x)}$ 随 $x$ 单调增加。对 $x-y\ge d>0$ 有
$$
 x a_\ell(x)-y a_\ell(y)
 \ge (x-y)a_\ell(x)\ge (x-y)\exp[-\tau\sqrt{1/d-b}],
$$
其中 $0<d<1/b$。取两次独立的 $m_R$ 抽样，用 $\operatorname{Var} f(X)=\mathbb E(f(X)-f(X'))^2/2$，舍去 $|X-X'|<d$ 的部分。由 (1)，$c_R$ 对范数的影响至多 $c_R$，故
$$
 \liminf_j\|w_{\lfloor\tau R\rfloor}\|
 \ge \exp[-\tau\sqrt{1/d-b}]\sqrt{v_*-d^2/2},
 \qquad d^2<2v_* .                                                  \tag{3}
$$
取 $d=\sqrt{v_*}$ 和 $\tau=1$ 即得 $0.0197$ 的严格下界。若能在全高斯反设下，将**所有**到达三动量门槛的共同子列上这个同参照、同归一的延迟范数的上极限压到 $0.0197$ 以下，则 (3) 与之矛盾。这比要求恢复全部低能奇态少了一个量词，并允许六自旋模板与镜面有固定宏观距离。该模板内部的根仍处在格距量级。

## 磁参照同时移动到介观时间

采用横向系数平方和为一的波包。真实最近邻转移和规则为 $\int\sinh E\,d\mu_v(E)=s_c$，有限圆柱以自己的 $s_c=\cosh(2\kappa)-G_L(e_3)$ 代入，其上界一致。该式可由单步共轭反交换子及异点交换子为零得到，对复波包由实对称性和极化成立。由 $K_b=2\sinh E/[2(\cosh E-1)+b/R^2]$ 得
$$
 \int E^2 dm_R(E)\le\frac{2s_c}{g(b)},\qquad
 \|T^\ell u-u\|\le\ell\sqrt{2s_c/g(b)} .                           \tag{4}
$$
[原转移精确和规则及耗尽](../../critical-3d-ising-lorentzian/work/valley-transfer-noise.md) · [单步共轭](../../critical-3d-ising-lorentzian/work/one-step-bond.md)

令 $u_\ell=T^\ell u/\|T^\ell u\|$，$Q_\ell=I-u_\ell u_\ell^*$。同时在 (1) 移动两端并用相应归一化后，投影恰为 $Q_\ell Xu_\ell$。在所选波包与圆柱极限次序中 $g(b)\asymp\chi_R$。故 $\ell=o(\sqrt{\chi_R})$ 使 $\|u_\ell-u\|=o(1)$，由 $\|X\|\le1/b$ 得 $\|Q_\ell Xu_\ell-w\|=o(1)$。例如可统一取 $\ell=\lfloor R^{2/3}/\log R\rfloor$；此处只需原模型已有的 $\chi_R\ge cR^{4/3}$。[易感率下界推导，式 (13) 后](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md)

## 正时间部分与位置接触

进一步抽取子列使 $X$ 在 $m_R$ 下的律弱收敛至 $[0,1/b]$ 上的 $m$。有限尺度恒等式及整个切向的 Stieltjes 谱 $F$ 给出，对每个固定 $s>0$，
$$
   \int\frac{dm(x)}{1+(s-b)x}=\frac{F(s+1/8)}{F(1)} .
$$
这里沿用固定横动量平方 $1/8$。波包宽度在宏观动量中趋零，对每个有理 $s$ 先取共同对角子列即可，连续性覆盖所有 $s>0$。令 $s\to\infty$，得到 $\alpha=m(\{0\})=F(\infty)/F(1)$。$F(\infty)$ 正是位置空间协方差的接触系数。若以单位盒易感率归一位移测度，其值也等于 $\lim_{\eta\downarrow0}\lim_j\chi_{\lfloor\eta R_j\rfloor}/\chi_{R_j}$。此等式来自离原点的盒边界无质量；比较接触比例时仍须除以同归一的 $F(1)$。[切向谱与盒归一化](three-momentum.md)

写 $m=\alpha\delta_0+(1-\alpha)m_f$，$m_f$ 为给定 $x>0$ 的概率。$\operatorname{Var}_m X\ge v_*$ 确保 $\alpha<1$，且
$$
 v_*\le(1-\alpha)\operatorname{Var}_{m_f}X
       +\alpha(1-\alpha)(\mathbb E_{m_f}X)^2 .                      \tag{5}
$$
若 $\alpha(1-\alpha)<b^2v_*/2$，则 $\operatorname{Var}_{m_f}X>v_*/2$。在这种情形，有足够小的**固定** $\tau>0$，使两端同时外移 $\lfloor\tau R\rfloor$ 后 $\liminf_j\|Q_\ell Xu_\ell\|^2>v_*/3$。确实，相应的 $X$ 律在极限中由 $e^{-2\tau\sqrt{x^{-1}-b}}m(dx)$ 归一，在 $x=0$ 权为零。乘子收敛对每个 $x>0$ 的紧区间一致，因单调且有界，也可一致控制 $x$ 靠近零的贡献。再令 $\tau\downarrow0$ 就得到 $m_f$。这一步的 $\tau$ 可以依赖选中的切向。

另一支有 $\alpha\ge b^2v_*/2>0$。可慢选 $M_j\uparrow\infty$ 使 $m_{R_j}(R_j E>M_j)\to\alpha$，在连续阈值上由上面的 $X$ 极限即可。由 (4) 及 $g(b)\asymp\chi_R$，固定足够大的 $K$ 后，对所有充分大的 $j$ 有
$$
 m_{R_j}\{M_j/R_j<E\le K/\sqrt{\chi_{R_j}}\}\ge\alpha/2 .          \tag{6}
$$
这把可能破坏双边宏观延迟的权重定位在长度至少 $\sqrt{\chi_R}/K$、相对 $R$ 趋零的时间尺度。它允许许多二幂壳各承担很小的权重。高斯传播子加位置接触时，可以只有一枚有限质量；此时双边宏观延迟后的方差可消失，而保留原参照的 (3) 仍有正下界。因此两侧同时平滑能消去目标信号的情形，恰需在证明中单独处理。

## 原格上缺少的估计

式 (3) 指定了一项可直接反驳全高斯假设的上界。若改用两端平滑，则 (5) 分出了需控制的两个读数：一是有正传播时间的层源投影，二是 (6) 的介观质量。全高斯反设只控制固定光滑磁化的联合矩；这里的六个局域自旋经由同一磁态的长时间滤波进入投影。现有和规则支付了格距端及小于 $\sqrt{\chi_R}$ 的时间区间，尚未给出反向的常数界。
