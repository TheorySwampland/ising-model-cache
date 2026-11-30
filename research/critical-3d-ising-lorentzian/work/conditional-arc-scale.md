# 真共同格点的全阶矩与接近单色前缀所需的尺度

取正 Coulomb 振幅分支及四枚固定分离光滑端源。红、蓝各有一份真实有源电流加一份独立真空，源分量为 $K_0,K_1$，两组独立。记 $\Gamma$ 为同一红有源电流的单色首达前缀，$p_R$ 为只有红蓝两份有源电流时四端在并图接通的概率。固定内窗的非负非零光滑权 $f$ 与端源分离。占据交点

$$
                   I_R=c_R\sum_{z\in K_0\cap K_1}f(z/R),
                          \qquad c_R\asymp R^{-1},
$$

用实际共同格点的规范，$EI_R$ 有正的有限极限。以 $I_R/EI_R$ 偏置再依 $f$ 选一个真格点 $w$，记 $P_{\rm mark}$。有两个有限尺度结果。

* $\|I_R\|_m\le C m^4$ 对所有整数 $m\ge1$、所有充分大的 $R$ 同时成立。因此物理概率为 $t$ 的任何事件，其共同点 Palm 质量至多为 $C t[\log(e/t)]^4$。
* 从红单色源分量开始交替纳入至多 $k$ 层另一颜色，记可达点集为 $A_k$，其包含真前缀 $\Gamma$。置 $t=\min(1,2kp_R)$。对 $0<\delta\le1/2$、$\delta\log R$ 大于固定几何常数，有

$$
 P_{\rm mark}\{\operatorname{dist}(w,A_k)\le R^{1-\delta}\}
                \le C\,t[\log(e/t)]^4/\delta .                    \tag{1}
$$

结合[正侧布朗续腿与原单色初弧的共同点下界 (9)](brownian-initial-arc.md)，即使名义指数趋于一，仍有一整个格距范围只承担趋零的 Palm 质量。这里的读数来自原四端概率和真正共同格点。

## 每组带固定标签的访问

先在有限自由图 $H$ 固定原磁端 $a,b$。给任意顶点表 $z_1,\ldots,z_m$，重复顶点作为不同标签保留。写 $K_{a b}$ 为 $ab$ 源加真空的完整源分量，$d_j=(-1)^{j-1}(\log\cosh)^{(2j)}(0)$。有

$$
 \begin{split}
 G(a,b)P(z_1,\ldots,z_m\in K_{a b})
 \le {}&\frac{d_{m+1}}{2^m m!}
   \sum_{\pi\in\mathfrak S_m} G(a,z_{\pi(1)})
        \left[\prod_{i=1}^{m-1}G(z_{\pi(i)},z_{\pi(i+1)})\right]
            G(z_{\pi(m)},b).
 \end{split}                                                       \tag{2}
$$

这是逐位置的界，允许用实际第二张独立图的访问指标作权。为证起自精确有场删簇式

$$
 \operatorname{Cov}_h(\sigma_a,\sigma_b)
   =G(a,b)E\exp\{2\phi_K(h)\},\qquad
 \phi_K=\log Z_{H-K}(h)-\log Z_H(h)
          -\log Z_{H-K}(0)+\log Z_H(0).
$$

对 $z_1,z_1,\ldots,z_m,z_m$ 的每个标签作场微分，在零场乘 $(-1)^m$。删图的有符号偶阶 Ursell 差逐项非负，故指数微分的各个分块同号。只取把每一指定相同位置标签对配成一块的项：$-\partial_{z_i}^2\phi_K(0)=\mathbf1_{z_i\in K}$。得到 $2^m G(a,b)P(z_1,\ldots,z_m\in K_{a b})$ 不超过带上述重复标签的有符号 $2m+2$ 阶累积量。[真实删簇协方差与全阶分块](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md) · [有符号 Ursell 耦合单调性](https://arxiv.org/abs/2207.12247) · [原定理证明的勘误](https://arxiv.org/abs/2611.09151)

为上盖该单一累积量，取 $a,b$ 为各出现一次的端标签，将每份 $z_i,z_i$ 用一条形式线连起。一个度数为 $2j$ 的累积量可按两枚不同已选槽为锚，上盖为把两锚分到两个奇数槽组、各组添锚所得的两个有符号累积量乘积之和。该式直接是低一阶有符号累积量对两锚间耦合求导非负，形式标签同站时由 $\sigma_z^2=1$ 给等式。在连通的关联图中取一条从 $a$ 到 $b$ 的 Euler 迹，选它两次相邻经过高阶因子之间所用的出入槽；二者已由因子外的那段迹连接。每种分拆后的关联图因此仍连通。递归到二阶后，每项恰为经过所有 $m$ 个标签一次的单链。其系数总和为 $d_{m+1}$，因为在单个无偏自旋上这些分拆逐次取等（也可从 $(\log\cosh)''=1-[(\log\cosh)']^2$ 读出递推）。最后对 $m$ 个标记对的重编号平均，得到 (2) 的 $m!$ 条链平均。此证明一直保留每个标签；没有从已求和的不等式直接比较多项式系数。[外部 Euler 迹选锚与连通链的证明 OM10–OM14](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md)

## 真实共同点的稀事件费用

在固定内窗，(2) 的两个外部腿之积除以端点二点至多 $C/R$，对实际平滑源的端点上一致。两组电流独立，故将两条链相乘。在对 $z_1,\ldots,z_m$ 求和时用 Cauchy–Schwarz；每条链的平方和可从一端逐点消去，因为在边长 $r$ 的小盒中 $\sup_x\sum_{y}G(x-y)^2\le Cr$。于是对于一个 $1\le r\le C_0R$ 的内窗小盒 $B$，得到

$$
 E\!\left[c_R\sum_{z\in K_0\cap K_1\cap B}f(z/R)\right]^m
 \le C^m\left(\frac{d_{m+1}}{2^m}\right)^2
                         (r/R)^{m+2}.                              \tag{3}
$$

这里的第一笔空间费用是盒体积 $Cr^3$，后面 $m-1$ 笔各为 $Cr$。两端的 $R^{-2}$ 和归一 $c_R^m$ 给所列幂次，两个置换平均不再添阶乘。扩大至整个内窗，并用 $\log\cosh$ 在固定复圆的解析性，得 $\|I_R\|_m\le Cm^4$。与一个常数比较 Taylor 系数也给 $\sup_R E e^{c I_R^{1/4}}<\infty$，其中 $c>0$ 足够小。对事件 $B'$ 的普通概率 $t$，取 $m=\max(2,\lceil\log(e/t)\rceil)$ 在 Hölder 不等式中，便有

$$
                  E[I_R\mathbf1_{B'}]\le C t[\log(e/t)]^4 .       \tag{4}
$$

固定 $R$ 先在足够大自由盒做所有标记，然后耗尽。位置重复包括在 (2) 内，(3) 因而一直到 $r=1$。

## 同一偶层的磁腿接通成本

冻结整个红图，令 $B'=\{A_k\cap K_1\ne\varnothing\}$。有限换色比较给 $P(B')\le\min(1,2kp_R)=t$。当 $\operatorname{dist}(w,A_k)\le s$、蓝分量已真访 $w$ 时，其剩余遇到 $A_k$ 的条件机会至少 $c\Theta/(1+\Theta)$，其中

$$
         \Theta=\sum_{j=\max(2,\lfloor s\rfloor+1)}^{\lfloor dR\rfloor}
                    [j\log(2+j)]^{-1}.
$$

这是从 $w$ 起的蓝 Palm 两源换色与给定红目标的确定性逐半径访问。$d>0$ 只依赖源窗余量。取 $s=R^{1-\delta}$，$0<\delta\le1/2$ 且 $\delta\log R$ 大于充分大的几何常数。因 $\log(dR)\ge \log R-O(1)$，按积分比较有 $\Theta\ge c\delta$，常数统一于这样的 $R,\delta$。将条件机会按真实共同点加权，对 $B'$ 用 (4) 即得 (1)。同样的不等式对以 $R^{-2}$ 归一的红占据在 $A_k$ 的这一邻域中的均值成立，因为独立蓝一访在内窗是 $R^{-1}$ 的常数倍。[真实 Palm 径向试验与交替层式 (8)–(8a)](brownian-support-transfer.md) · [各层的原四端接通上盖](magnetic-color-generation.md)

例如若 $k_Rp_R\to0$，可取 $\delta_R\downarrow0$ 且 $\delta_R/[k_Rp_R\log^4(e/(k_Rp_R))]\to\infty$、$\delta_R\log R\to\infty$，则 (1) 的右侧趋零。另一方面，对任意先固定的 $\epsilon>0$，真正共同点到同一红前缀的 $\epsilon R$ 邻域具有前一稿给出的统一正份额。故对适当趋零的 $\epsilon_R$，保持统一正 Palm 概率时同时有

$$
                  R^{1-\delta_R}<\operatorname{dist}(w,A_{k_R})
                 \le \operatorname{dist}(w,\Gamma)<\epsilon_R R .
                                                                    \tag{5}
$$

允许将 $\epsilon_R$ 选得缓慢，使 $\epsilon_R R>R^{1-\delta_R}$。式 (5) 描述的是真原电流在高斯分支必须满足的几何分离。若能在 $t\log^4(e/t)/\delta\to0$ 的同一尺度 $R^{1-\delta}$ 上保住前一稿的 Palm 份额，则 (1) 直接给原本色四端缺口以矛盾。当前首弧的宏观条件占据律尚无适用于该尺度的误差。

## 同一局部区域的两枚共点和两次原换源

还可在同一配置中保留红蓝两条真实前缀。将两枚早端源的紧窗及 $f$ 的紧窗放在同一个半径 $\eta$ 的负侧球中，三者仍有正间距。停止面离这个球的距离为一，两个晚端窗紧含正侧且彼此相离。每个 $\eta>0$ 先固定，四盘从未随格距合并。对两色的一访公式，在 $f$ 窗上各有 $D^-(u,x)/(Cu)(x)\ge1-C\eta$，因为镜像源势有界而真源势至少 $c/\eta$。这个比与其晚端无关。对两色分别用前稿的共同点下界再取并集，可使同一 $w$ 到两条真单色首达前缀的距离都小于 $\epsilon_R R$，其 Palm 概率下极限至少 $1-C'\eta$，其中某个 $\epsilon_R\downarrow0$ 可同时使用。

沿 $k_R,\delta_R$ 满足 (5) 前的条件，取

$$
                 s=R^{1-\delta_R},\qquad
                 r=R^{1-5\delta_R},\qquad L=R^{1-2\delta_R}.
$$

整数取整不改结论。存在固定 $c,c'>0$，使在有统一正 Palm 概率的同一批记录上，$w$ 到两色前 $k_R$ 层的距离均大于 $s$，到两条真前缀的距离均小于 $\epsilon_R R$。同时在

$$
          c' r<|v-w|_\infty<r
$$

至少有 $cr$ 枚不同格点 $v$。每一枚都是红、蓝共同格点，而且在 $w+Q_L$ 的**原红两色并图**以及**原蓝两色并图**中，$v$ 都能由盒内路径连到 $w$。整个 $w+Q_L$ 与前述两份 $A_{k_R}$ 均不相交。

为证计数，先给定 $w$ 是真共同根。共有 $r$ 量级邻近共同点的高概率小下尾由单根多环及共根换源给出，适用 $r\to\infty,r=o(R)$，端窗余量固定。在半径 $c'r$ 内，每色给定 $w$ 的两访上盖为 $C/(1+|w-v|)$，两色独立，内球共同数的条件均值至多 $C(1+c'r)$。先固定任意小的失败率，再取 $c'$ 小，就能把正份额限制在所写的环上。[共同真根在一切介观球内的质量下尾 (6)](ghost-arc-detection.md)

还须防止 $v,w$ 靠长绕路才接通。对一色给定两个远端及 $w\in K_i$，盒内错接式给

$$
 P(v\in K_i,\ w\not\leftrightarrow_{w+Q_L}v\mid w\in K_i)
                           \le C(R/L^2+1/L).
$$

具体地，仅在 $w,v$ 的单色骨架出盒时得到的未归一短腿至多 $C/L$，含双短腿的项再乘 $G(a,b)/[G(a,w)G(w,b)]\le CR$。另两项的长腿比均有界。再乘另一独立簇在该环内给定 $w$ 后的 $C/r$ 一访，对 $O(r^3)$ 个 $v$ 求和。任一色未在盒内连通所损失的共同点数，其期望除以 $r$ 至多

$$
                        C(rR/L^2+r/L)=o(1).                         \tag{6}
$$

由 (1) 同时去掉任一早层靠近 $w$ 的记录。选 $\eta$ 及上述失败率充分小，即得所有条件的共同下界。因为 $L/s\to0$，盒内见证也都远离早层。[两近点的双出盒费用 (2)](visible-magnetic-arc.md)

固定其中一枚合格 $v$，在每张原两色图内只用 $w+Q_L$ 的 $w v$ 路作源切换。红源由 $(ab,\varnothing)$ 换成 $(ab\triangle wv,wv)$，蓝源由 $(cd,\varnothing)$ 换成 $(cd\triangle wv,wv)$。这是标准的标号整数单位换色，各自总图和全部盒外带色记录不动；每个无色盒内连通事件在变换前后均保留。在原测度的正几何事件上，两次操作确实使用同一对格位置。这里的“离早层远”属于**换色前**的带色记录，若在换后读取须按逆换色取回。局部偶源对已有实际接通和计数，尚缺把其接到原未增广远端分量的同尺度概率。
