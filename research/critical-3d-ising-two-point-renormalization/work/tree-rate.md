# 在平方和增长的实际宽环上放大磁场响应

写 $B_r=\sum_{|x|_\infty\le r}G(x)^2$，用 $M(H)$ 表示三维最近邻临界模型的齐次正场磁化。由[按易感率选窗的场下界 (1)](field-scale.md)，可将四点树图的收益保留到临界等温线。接用下列仓内原电流推导，全部充分小的场满足
$$
 \frac{M(H)}{H^{1/3}}\ge c[1+\log B_{\lfloor H^{-1/31}\rfloor}]^{1/3}
                 \ge c'[\log\log(1/H)]^{1/3}.                         \tag{1}
$$
对历史最大值可以给出更强的共同下界。令 $F(j)=P_{\rm FK,\beta_c}(|C(0)|>j)$，$\tau=\log\log Y$。每个充分大的整数 $Y$ 都有
$$
 \log\!\left(2+\max_{1\le j\le Y}
       \min\{j^{1/3}F(j),\,j^{1/3}M(1/j)\}\right)
        \ge c\sqrt{\tau\log\tau}.                                     \tag{2}
$$
这里两种观测使用同一个整数体积和对应的场。沿相应历史记录，它们同时超过任何固定次幂的 $\log\log j$。另在末节给出与指定平方和高记录同步的场界，以及适用于所有截止的增长上指数条件界。这些估计仍容许 $\log M(H)/\log H\to1/3$。

用 $e(d)$ 表示[原分离四点与树图之比的上确界](field-scale.md)。仓内按累积平方和给共同访问点加权，已有 $e(d)\le C/[1+\log B_{\lfloor d^{1/10}\rfloor}]$。在场下界中取 $d=\lfloor c_0 H^{-1/3}\rfloor$。有 $d^{1/10}\ge H^{-1/31}$ 于充分小场，且 $B_r\le C(1+r)$ 使分母中的 $H^{1/3}$ 可吸收。再用 $B_r\ge c\log r$ 即得 (1)。同一估计适用于该窗的归一压强，以及其零场根簇截断一矩与几何相对熵之和。[加权交点与树图 (1)、(3)、(5)](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [零场根簇与施场几何费用 (4)](field-scale.md)

## 轴向记录传到同一根簇和真实磁场

令 $q(r)=G(re_1)$、$A(r)=r^{3/2}q(r)$，取整数 $r\ge2$。仓内标记多环的原结论以 $g(s)=\log(2+B_s/\log(2+s))$、$g_{\max}(X)=\max_{3\le s\le X}g(s)$ 为量，给 $g_{\max}(X)\ge c\sqrt{t\log t}$，$t=\log\log X$。MMS 的 $B_s\le C(1+\max_{r\le X}A(r))^2\log(2+s)$ 遂给
$$
 \log\big(2+\max_{r\le X}A(r)\big)\ge c'\sqrt{t\log t}
$$
于每个充分大整数 $X$。这个仓内结论适用于三维最近邻临界无限自由态，无指数、慢变或全尺度平方和增量的附加假设。最大值可出现在 $X$ 之前很远。[标记宽环及原轴向历史界 (1)](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

给当前 $r$ 选 $m_r=r^3\sqrt{q(r)}$，记 $I(m)=E_0(|C(0)|\wedge m)$。对大 $r$ 有 $m_r\ge1$，由 $q(r)\ge c r^{-2}$。原球窗四矩及 MMS 给 $q(r)\le C[r^{-3}I(m)+F(m)^2]$。又 $F(m)\le I(m)/m$。代 $m=m_r$ 并除以 $q(r)$，得 $1\le C(y+y^2)$，其中 $y=I(m_r)/(r^3q(r))$。因此
$$
 I(m_r)\ge c r^3q(r),\qquad m_r^{-2/3}I(m_r)\ge c A(r)^{2/3}.
$$
原有场 FK 几何的倾斜因子 $\prod_C\cosh(H|C|)$ 随开边增加，故 Edwards–Sokal 着色及 FKG 给 $M(H)\ge E_0\tanh(H|C(0)|)\ge \tanh(1)H I(1/H)$。于是按当前轴向值选出的确切场 $1/m_r$ 已有 $m_r^{1/3}M(1/m_r)\ge c A(r)^{2/3}$。[根簇截断与原二点 (2)](intrinsic-density.md) · [退火磁化和零场根簇](cluster-tail.md)

为取得两种观测的同一记录，写 $K(m)=\max_{1\le j\le\lfloor m\rfloor} j^{1/3}F(j)$。用 $F$ 的整数阶梯延拓和 $I(m)=\int_0^mF(s)\,ds$ 得 $I(m)\le 1+C m^{2/3}K(m)$。故 $K(m_r)\ge c A(r)^{2/3}-1$，且取得最大值的 $j$ 同时有 $j^{1/3}M(1/j)\ge\tanh(1)j^{1/3}F(j)$。由三维红外 $q(r)\le C/r$，有 $m_r\le C_1r^{5/2}$。给定 $Y$，先取 $X=\lfloor(Y/C_1)^{2/5}\rfloor$，再取使 $A(r)$ 最大的整数 $r\le X$。当 $Y$ 增大时这些 $r$ 趋于无穷，且 $j\le m_r\le Y$、$\log\log X=\tau+O(1)$。已得的同一 $j$ 和记录下界合成 (2)。由于右侧趋于无穷，见证的 $j$ 也趋于无穷。式 (2) 沿历史记录给出的增长快于任意固定的迭代对数幂，(1) 则约束每个当前场值。

## 一组分离宽环的统一估计

以下在 $p_*=3/2$ 分支工作。此时 $G(x)=|x|^{-3/2+o(1)}$，加号盒中心磁化 $m^+_r\le C r^{-1/2}$。有固定整数 $D_0$ 使四份电流的内外事件在 $Q_s$ 与 $Q_{s^{D_0}}^c$ 上有绝对混合误差 $C/\sqrt{\log s}$，实际远端可在 $Q_{s^{D_0}}$ 外任意远处，电流组为两份根至远端的有源电流及两份真空。说明为什么[不规则外端的转换](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md)在这里仍适用。一次取 $r=s^6,m=s^{16},M=m^4,N=M^{12}$，Panis 的正则尺度定理给 $[m,M/2]$ 中至少 $c\log s$ 个固定间隔的正则环。用各外端自己的许可点集，引理 5.4 给转换平均误差 $C/\sqrt{\log s}$。外骨架靠近的费用 $Cr^2/m$ 使用许可点定义，其余三种保护费用由 $Cs^2 m^+_{\lfloor r/2\rfloor}$ 等以及 $CM^4m^+_{\lfloor N/2\rfloor}$ 上盖。最后一项已用三维原下界 $G(x-u)\ge cM^{-2}$ 支付内段的条件连通。上述幂使各项 $O(1/s)$。对位于正则环的两个远端，转换权总变差误差 $CM/N$。再以 $N$ 为输入半径重复转换，任意远端的转换点均在这一层选定的正则环内且在第一层的 $Q_N$ 外。把内部边际换成第一层的共同正则远端值，再用无内部事件的转换支付外部边际。故 $D_0$ 可固定为略大于两层幂次乘积的整数。这部分仅用了临界盒一臂的给定幂上盖及三维点态下界，常数与两枚远端无关。[完整转换费用](../../critical-3d-ising-lorentzian/work/logarithmic-current-mixing.md) · [Panis，定理 5.3、引理 5.4、式 (5.13)–(5.34)](https://arxiv.org/html/2406.15243v2#S5) · [端点的一臂和二点幂界](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

令大整数 $X$ 的参数为 $t=\log\log X$。先固定 $k$，取至多 $k+1$ 个从内到外互相分离的中间环 $(m_i,b_i]$，半径指 $|\cdot|_\infty$。固定 $h=16$，每个中环向内加 $m_i^{1/h^2},m_i^{1/h}$ 两层，向外加 $b_i^h,b_i^{h^2}$ 两层。相邻环的后一个内半径至少是先一个外半径的 $D$ 次幂，取固定 $D>4h^4 D_0$。最大 $b_i\le X$，最小 $m_i$ 满足 $\log\log m_i\ge t^v$，其中 $v>0$ 固定。令 $d=\lceil X^{4h^2 D_0}\rceil$。下面假设
$$
 t^{v_i}\lesssim\Theta_i=\sum_{m_i<r\le b_i}\frac{B_r-B_{r-1}}{B_r}
       \asymp\log(B_{b_i}/B_{m_i})\le t^J,                            \tag{3}
$$
其中 $v_i>0,J<\infty$ 固定。则
$$
                    e(d)\le C_k t^{-\sum_i v_i}.                     \tag{4}
$$
常数可依这些固定数和模型，与任意四枚远端及换源根无关。

为证，对互距大于 $d$ 的四端从每一对中选离换源根至少 $d/2$ 的端点。试验先取两份独立的“根至远端有源电流加一份真空”。以换源根为原点，在各中环独立以概率 $1-\exp(-1/T)$ 标记每个格点，$T=t^{1+\sum_i v_i}$。两远端到任何中环及其保护层的距离给统一的磁腿比。确实加性梯度与 $G(y)=|y|^{-3/2+o(1)}$ 给 $|\nabla G(y)|/G(y)\le |y|^{-1+o(1)}$，因此 $|w|\le X^{h^2}+O(1)$、$|y|\ge d/2$ 时相对位移误差 $\xi\le C X^{h^2}d^{-1/2}$。这比 (3) 所需的任一负 $t$ 幂都小。对各环以 $1/B_{|w|}$ 给实际两根分量的交点加权。加权一访均值为 $(1+O(\xi))\Theta_i$，方差至多 $C(1+\Theta_i+\xi\Theta_i^2)$。除去概率 $O(t^{-v_i})$ 后，中环中至少有 $c B_{m_i}\Theta_i$ 个实际公共点，因 $B_{m_i}\ge c\log m_i$，其中未中任何标点的概率也至多 $O(t^{-v_i})$。[加权两访估计 (3)](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

为将这个事件从环内的边读出，要求两份图各只有一个内外穿越分量，且两分量在中环共享标点。上述两层内保护、两层外保护，将各份骨架的两次返回和剥离余图额外穿越的费用限于 $C a^2 b^2 q(\lfloor b/2\rfloor)^2$，其中 $(a,b)$ 是相应保护半径。端点给 $q(\lfloor b/2\rfloor)\le C b^{-5/4}$，故 $b=a^h$ 时总费用为 $O(a^{2-h/2})$，远小于 $t^{-v_i}$。无这些坏事时，上一步的真实公共标点落在各自的局部唯一穿越上。反之，局部穿越唯一且共享标点时，两真源必穿该环，故它们实际命中这枚共同标点。由此各环局部失败事件的概率至多 $C_i t^{-v_i}$。这些确定性穿越比较及标记传回四源的步骤沿用[宽环标记证明](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)。

积分掉各环自己的独立标记，分离支持上的 $[0,1]$ 值函数仍有前述混合误差，由层集积分可得。依次合并失败事件时，每一步误差至多 $C/\sqrt{\log s}$，其中 $s$ 是前一完整环的外半径加一，$s^{D_0}$ 仍小于下一完整环的内缘及两枚远端的距离。最小 $s$ 给至多 $C\exp(-c t^v)$，环数预先固定，故全部失败概率为 $O_k(t^{-\sum v_i})$。固定整个标点集，部分源单调性将四源根律中实际交集不命中标点的概率上盖于刚才两份源加真空的结果。若四源根交集大小至多 $T$，条件于该交集，漏掉全部标点的概率至少 $e^{-1}$。平均后给四源交集大小倒数的期望至多 $O_k(t^{-\sum v_i})+T^{-1}$。在两独立增广腿的交集上按每个交点计此倒数，原四源切换遂给 (4)。所有中环按同一个 $X$ 选择，向任意换源根平移即可。[确定点集的部分源单调性](https://arxiv.org/html/1912.07973v4#A1.SS1) · [逐根倒数计数与树图](../../critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

## 单个平方和增长上指数选出的环

令
$$
 z=\limsup_{X\to\infty}
       \frac{\log(1+\log B_X)}{\log\log\log X}\in[1,\infty].
$$
下限来自 $B_X\ge c\log X$。以下沿任意一列 $X_j\to\infty$ 使定义中的比值趋向 $z$，写 $X=X_j$。为保持与这列真实截止同步，固定上述 $d=\lceil X^{4h^2D_0}\rceil$，取 $H_j=(c_0/(d+1/2))^3$。当 $z=\infty$，(1) 已覆盖 $B_X$，在这列指定场上的归一对数增益超过下述任何有限常数。对于 $1\le z<\infty$，任取 $\delta>0$，在所选列的尾部有 $\log B_X\ge t^{z-\delta}$。同时对所有充分大 $r$ 有 $\log B_r\le(\log\log r)^{z+\delta}$。

固定 $\lambda>z$、$a\in(0,1)$、整数 $k\ge1$。写 $a_i=a\lambda^{1-i}$，$r_i=\lfloor\exp\exp(t^{a_i})\rfloor$，$1\le i\le k+1$，并置 $r_0=X$。取中环 $(\lceil r_{i+1}^D\rceil,r_i]$，$0\le i\le k$。选择 $\delta>0$ 充分小使 $a(z+\delta)<z-\delta$ 且 $z+\delta<\lambda$。对最外环，
$$
 \log B_{\lceil r_1^D\rceil}\le (t^{a}+O_D(1))^{z+\delta}
          =o(t^{z-\delta}).
$$
其余的第 $i$ 环由 $\log B_{r_i}\ge c t^{a_i}$ 及
$\log B_{\lceil r_{i+1}^D\rceil}\le(t^{a_{i+1}}+O_D(1))^{z+\delta}=o(t^{a_i})$ 得到增量。于是 (3) 可用 $v_0=z-\delta$、$v_i=a_i$，并取 $J=z+2$、$v<a_{k+1}$。在 $H=(c_0/(d+1/2))^3$ 上，[场界 (1)](field-scale.md)及 (4) 给
$$
 \frac{M(H)}{H^{1/3}}\ \ge\
 c_{k,a,\lambda,\delta}\,
 t^{(z-\delta+a\sum_{j=0}^{k-1}\lambda^{-j})/3},
 \qquad \log\log(1/H)=t+O(1).                                       \tag{5}
$$
对这列给定的 $X_j$，每组固定参数均在全列尾部有效。先取 $j$ 的下极限，再让 $\delta$ 任意小、$a$ 趋一、$\lambda$ 趋 $z$ 及 $k$ 增大，得到
$$
 \liminf_{j\to\infty}
 \frac{\log\big(M(H_j)/H_j^{1/3}\big)}{\log\log\log(1/H_j)}
 \ \ge\
 \begin{cases}
 (z+z/(z-1))/3,&1<z<\infty,\\
 +\infty,&z=1\ \text{或}\ z=\infty .
 \end{cases}                                                        \tag{6}
$$
在 $1<z<\infty$，有 $z+z/(z-1)=2+(z-1)+(z-1)^{-1}\ge4$。所以任意这样的平方和高记录所对应的整列特定磁场，归一迭代对数下指数都至少为 $4/3$。这里无需先寻找式 (2) 里取到最大值的体积。

对于每个截止都能保留一部分收益。在 $1\le z<\infty$、$p_*=3/2$ 分支，不取平方和高纪录，改取 $a_i=\lambda^{-i}$（$\lambda>z$），在最外环用 $\log B_X\ge c t$。每个固定环数的同一估计给下指数至少 $\frac13\sum_{i=0}^k\lambda^{-i}$。给任意 $H$，取最大整数 $X$ 使 $\lceil X^{4h^2D_0}\rceil\le\lfloor c_0H^{-1/3}\rfloor$，树图前系数的单调性使 (4) 可直接用于原来的 $H$。令 $k\to\infty$、$\lambda\downarrow z$，得
$$
 \liminf_{H\downarrow0}
 \frac{\log\big(M(H)/H^{1/3}\big)}{\log\log\log(1/H)}
 \ \ge\
 \begin{cases}
 z/[3(z-1)],&1<z<\infty,\\
 +\infty,&z=1 .
 \end{cases}
$$
特别地，$\log B_X=(\log\log X)^{1+o(1)}$ 时，等温线在全部小场超过 $H^{1/3}$ 乘任意固定次幂的 $\log\log(1/H)$。此处容许平方和在单个固定幂环上几乎不变。

另外，若实际平方和在每个充分大 $r$ 上已有固定 $A>1,\eta>0$ 使 $B_{\lfloor r^A\rfloor}\ge(1+\eta)B_r$，则在端点分支有 $e(d)\le C(\log d)^{-\gamma_{A,\eta}}$。将 $b=m^A$ 的中环加上前述四个保护层，一访、两访的比给固定正相交概率，因 $B_{2b}\le C B_b$。从足够大的内半径出发，用同一固定幂隔开完整保护环，放入 $c\log\log d-O(1)$ 个局部事件。前述定量混合与原交点计数给所称对数收益，外源统一费用已在上面给出。[平方和有增量的中环](../../critical-3d-ising-lorentzian/work/bubble-growth-window.md) · [多环树图计数](../../critical-3d-ising-lorentzian/work/logarithmic-current-mixing.md) 故这一分支在全部小场有 $M(H)\ge cH^{1/3}[\log(1/H)]^{\gamma_{A,\eta}/3}$，包括剩余可行的正对数幂空间修正。获得 $p_*<3/2$ 需要将原树图收益推到固定的距离幂，或另获严格磁化幂界。
