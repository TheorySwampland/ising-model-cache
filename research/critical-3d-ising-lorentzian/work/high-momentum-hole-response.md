# 稀有四端分量把一枚固定软磁源的响应转移到高动量

在精确临界三维最近邻零场无限自由态取 $q(R)=R^{-p}\ell(R)$，$1<p<3/2$，$\ell$ 正慢变。设全体方差归一磁化切向均高斯。取一枚宽正磁源 $F_1$，$h=q(R)$，$\delta_R=-\kappa_4(F_1)/2$ 用体磁化规范。选[向后尺度记录](connected-current-pair-occupation.md#归一占据在格距处的磁能)以及四端全接通的条件律 $P_*$；四枚端源可都用 $F_1$。记完整分量为 $K$、删图为 $D=H-K$，在被删站点把 $G_D$ 补零。可取无界记录使 $\delta_R\to0$、$\delta_R=R^{-o(1)}$，并使向后指数任意小。固定 $0<\zeta<1/6$、$0<\gamma<3-2p$，置 $\epsilon_R=\delta_R^\zeta$、$r=R\epsilon_R$，所以 $r\to\infty$。

对格点实电荷 $b$ 写 $X_b=h^{-1/2}\sum b_x\sigma_x$、$\mathcal V_J(b,c)=h^{-1}\sum b_xG_J(x,y)c_y$。可先固定一枚非负 Schwartz 密度 $f$，其 Fourier 支撑在单位球内，取 $b^f_x=R^{-3}f(x/R)$。对一份实际删图衡量
$$
 \mathcal E_{R,r}(D;f)=
     \sup_{\substack{a\ {\rm 实},\ a\in\ell^1,\ \widehat a(k)=0\
                         (|k|_\infty\le 1/r)\\0<\mathcal V_H(a,a)<\infty}}
           \frac{|\mathcal V_D(a,b^f)|^2}{\mathcal V_H(a,a)}.          \tag{1}
$$
这里 $k$ 为原三维格动量，$\mathcal V_H$ 给出未穿孔全图的成本。对任意 $0<\eta<1$，在所有充分大的所选记录上有
$$
      P_*\{\mathcal E_{R,r}(D;f)\ge c_{\eta,\gamma}\,
                                     \delta_R^{-\zeta\gamma}\}
                               \ge 1-\eta .                          \tag{2}
$$
在 $D=H$，(1) 恰为零。对每一项磁试探，输入 $f$ 在整个实验中预定。输出可依据当次所见的孔选取，仅有宏观动量 $R|k|_\infty>\delta_R^{-\zeta}$。也可使输出在一个指定格方向有该下截断，同时在一条子列保持正常数成功率；可将这个方向选作转移切片内的横向。此处的读数是余图的静磁线性响应，未规定高动量的上边缘。

## 用同一分量的磁占据构造真实电荷

令 $\mu=(R^3h)^{-1}\sum_{x\in K} f_1(x/R)\delta_x$，$f_1$ 为一枚原端窗的非负紧形状，在此式中用格点坐标记录电荷。其支撑含在固定的 $RB$ 内。由[稀有四端分量的下尾](connected-current-mass.md#该稀有分量在所有原磁窗的联合下尾)，对每个 $\eta$ 可先选 $c_\eta>0$，使 $\mu(1)\ge c_\eta$ 的概率至少为 $1-\eta/4$。在这个事件上取 $\nu=\mu/\mu(1)$。由[两访的近对角能量上盖 (8)](connected-current-pair-occupation.md#归一占据在格距处的磁能)，选足够小的记录指数与 Potter 余量可得
$$
 E_*\, h^{-1}\!\sum_{|x-y|\le sR}\mu_x G(x-y)\mu_y
                             \le C_\gamma(s+R^{-1})^\gamma,
                         \qquad 0<s\le C_B.                          \tag{3}
$$
同一记录同时有对每两枚固定非负紧光滑体源 $f_2,f_3$ 的真实损失
$$
 0\le E_*[(\mathcal V_H-\mathcal V_D)(b^{f_2},b^{f_3})]
                                             \le C_{f_2,f_3}\sqrt{\delta_R}.
                                                                        \tag{4}
$$
式 (4) 使用实际四端簇在同图六源试验的揭示次序。[额外磁腿的损失 (2)](connected-current-response.md)

取实偶 $0\le\chi\le1$，在 $[-1,1]$ 为一、在 $[-2,2]$ 外为零且光滑。令 $P_r$ 在 Brillouin 区的乘子为 $\prod_{j=1}^3\chi(rk_j)$。其格卷积核是一个固定实 Schwartz 函数以宽 $r$ 取样、乘 $r^{-3}$；总和为一，一范数有界。选 $r>2$ 即不叠高频像。令
$$
                   a=\nu-P_r\nu .
$$
每个实现都在 (1) 所述低动量立方体上严格消失。对 $r\ge2$、$|z|\le C_B R$，有
$$
 \big|(I-P_r)^2G(z)\big|
       \le C G(z)\min\{1,r/(1+|z|)\}.                              \tag{5}
$$
说明近格点的求和。$P_r$ 及 $P_r^2$ 的格核都以 $C_Nr^{-3}(1+|u|/r)^{-N}$ 为包络，且质量为一。$|z|\le 4r$ 时，先对 $|u|\le 8r$ 用 $\sum_{Q_{Cr}}G\le Cr^3q(r)$，外侧逐倍求和，给卷积绝对值至多 $C q(r)\le C'G(z)$。当 $|z|>4r$，对 $|u|<|z|/2$ 用原格梯度 $|G(z+u)-G(z)|\le C |u|G(z)/|z|$。其余以 $|u|\asymp 2^k|z|$ 分壳，局部一次行和及 Potter 界给 $C_N(r/|z|)^{N-3}G(z)$，取 $N$ 大即可。这同时适用于两个核，故 (5) 成立。[原格梯度及磁核局部行和](annular-screening-binder.md#有一枚任意远磁端时的局部预解)

在全图，$\mathcal V_H(a,a)=h^{-1}\sum\nu_x[(I-P_r)^2G](x-y)\nu_y$。对 $|x-y|\le r$ 用 (3)–(5)，其外从 $s=\epsilon_R$ 逐倍把 (3) 乘 $\epsilon_R/s$ 后求和。$\gamma<3-2p<1$ 保证几何和由首层支付，故
$$
 E_*[{\bf1}_{\mu(1)\ge c_\eta}\mathcal V_H(a,a)]
                                       \le C_\eta \epsilon_R^\gamma .  \tag{6}
$$
特别这枚实际依孔构造的高动量源，在一张独立的完整临界磁场内以均方趋零。

## 固定软磁源在被删图上的响应

可令 $f=|\psi|^2$，其中 $\psi$ 是非零实 Schwartz 函数，Fourier 光滑支撑于充分小的球；平移并归一化后 $f$ 在某个固定体窗内有正下界。穿孔紧集上的二点下盖给 $\mathcal V_H(\nu,b^f)\ge c_B>0$，对 $B$ 中每个概率荷一致。格 Fourier 取样保证在全部充分大的 $R$ 恰有 $P_r b^f=b^f$。由平移不变性，$\mathcal V_H(P_r\nu,b^f)=\mathcal V_H(\nu,b^f)$，而 $\mathcal V_H(a,b^f)=0$。

在余图，$\nu$ 全落在已删站点，所以 $\mathcal V_D(a,b^f)=-\mathcal V_D(P_r\nu,b^f)$。将后者换回全图只产生一个依概率趋零的误差。在距 $RB$ 至多 $R$ 的固定大窗内，$|(P_r\nu)_x|\le C r^{-3}$。对 $b^f$ 先限在固定大窗 $Q_{MR}$，取光滑紧正包络，以核损失 $G-G_D\ge0$ 的逐点性质和 (4) 支付该区的期望误差 $C_M\epsilon_R^{-3}\sqrt{\delta_R}$。$P_r\nu$ 在第一大窗以外的绝对总质量为 $O_N(\epsilon_R^N)$，而 $h^{-1}G|b^f|$ 在全格一致有界，来自局部行和与 Schwartz 尾。在第一大窗内，$h^{-1}G(|b^f|{\bf1}_{|y|>MR})$ 至多 $C_N M^{-N}$，且 $\|P_r\nu\|_1\le C$。先固定 $M$ 再取极限并令 $M\to\infty$，$\zeta<1/6$ 使上述误差趋零。可在坏质量事件把 $\nu$ 改作 $RB$ 内一枚预定概率荷来作这项上盖，成功事件仍用真实簇荷。

所以以至少 $1-\eta/2$ 的概率，$\mathcal V_D(a,b^f)\le-c_B/2$。再用 (6) 和 Markov，把 $\mathcal V_H(a,a)$ 上盖于 $C'_\eta \epsilon_R^\gamma$，得到 (2)。实非零可和格电荷的零场方差严格正，例如在同色子格条件化后留有独立且条件方差有正下界的自旋；可对两种子格分别用该下界。热力学极限先取在每个实际尺度，带 Schwartz 尾的求和也可经截断和绝对格上界读出。

若要限制一个方向，记 $P_i$ 为单坐标乘子 $\chi(rk_i)$，将 $a$ 写为 $(I-P_1)\nu+P_1(I-P_2)\nu+P_1P_2(I-P_3)\nu$。三项分别在 $|k_i|\le1/r$ 上消失，各自的全图磁方差均至多为 $\mathcal V_H(a,a)$，因为每个实乘子介于零与 $1-\prod_i\chi(rk_i)$ 之间。一项必保留至少三分之一的真实交叉响应。对三种固定方向取概率及子列，若需指定切片则用原模型格轴置换。证明只依赖真实删图的磁二点、四端权与二访。将 (1) 替换成完整格图上预先固定的四枚软磁脉冲，仍须控制删孔造成的高动量转移。
