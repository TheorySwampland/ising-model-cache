# 真实接缝正模的临界层宽

取相邻两层上同形正方形的总磁化 $S_0,S_1$，包含 $N\asymp R^2$ 站。接回的键都是原最近邻键，剪断时是两个独立镜面自由半图。设
$$
 b=\operatorname{Var}_{\rm cut}(S_0)/N,\qquad
 s_+=\operatorname{Var}_{\rm sew}((S_0+S_1)/\sqrt2)/N,\qquad
 \Gamma=s_+/b\ge1 .
$$
$\Gamma$ 是实际正模的方差增益。若把同样的方差增益用单个高斯秩一剂量表示，至极点的距离是 $\Gamma^{-1}$。本文将它与真正剪面先验的非高斯临界层宽比较，得到一枚等价的实场二点试验 (1)。原接缝中的偶端口、单边增量和远端真空归一可以逐项支付。

## 用一次剪面实场读出层宽

令 $V_0=Nb$，$Y=(S_0+S_1)/\sqrt{2V_0}$，$d_0=-\kappa_{4,\rm cut}(Y)$。因两半独立，$d_0$ 是单半面 Binder 的一半。原半图只在这 $N$ 个面站上开实场 $h$，写 $b(h)=N^{-1}\operatorname{Var}_{\rm half,h}(S_0)$。取
$$
     h_*=\frac1b\sqrt{\frac{s_+}{2N}},\qquad
     X=\Gamma\sqrt{d_0},\qquad
     L_*=\Gamma\left[1-\frac{b(h_*)}{b}\right].
$$
逐有限图有
$$
             \frac{X^2}{6(1+X/\sqrt{12})}
                     \ \le\ L_*\ \le\ \frac{X^2}{2}.                 \tag{1}
$$
特别地，真实二点增益达到剪面先验的 $\sqrt{d_0}$ 层宽，即 $X$ 在同一列上离零，等价于 $L_*$ 在该列上离零。两量趋零、趋无穷也分别等价。只用真实零场剪面和接回方差设定 $h_*$，再测一次剪面半盒的场中截断二点。

令 $P(t)=\log\mathbb E_{\rm cut}e^{tY}$。其 Lee–Yang 正虚零点为 $ia_j$，$\sum a_j^{-2}=1/2$，$12\sum a_j^{-4}=d_0$。逐项取二阶导，$x_j=t^2/a_j^2$ 给
$$
       1-P''(t)=2t^2\sum_j a_j^{-4}\frac{3+x_j}{(1+x_j)^2}.
$$
最后因子至多三、至少 $1/(1+t^2\sqrt{d_0/12})$。取 $t=\sqrt\Gamma$：两独立半图使 $P''(t)=b(h_*)/b$，证明 (1)。在[真增长记录](layer-source-quartic-transfer.md)上，$s_+\asymp R^{2-p+o(1)}$、$b\ge1$，所以 $h_*$ 的格点强度趋零。

另有只使用**零场剪面二点**的充分排除条件。写 $H(z)$ 为半空间自由边界面二点，$B_{2/3}(R)=\sum_{|z|_\infty\le CR}H(z)^{2/3}$，$C$ 足以盖住面窗。则
$$
              X\le \frac{s_+ B_{2/3}(R)^{3/2}}{\sqrt N\,b^2}.       \tag{2}
$$
同一估计可用有限面 $\sup_x\sum_{y\text{ 在面窗}}H(x,y)^{2/3}$。确实零场切换公式给 $-U_4(x_1,\ldots,x_4)$ 至多为三种配对二点乘积之最小值的两倍，故至多 $2\prod_{i<j}H(x_i,x_j)^{1/3}$。在 $K_4$ 的均匀生成树中每条边出现率 $1/2$，按各树使用 Hölder，再逐叶求和，单半面总四点至多 $2N B_{2/3}(R)^3$。两半对称 $d_0$ 有额外的 $1/2$，得到 (2)。[原四点的切换及配对上盖](https://arxiv.org/html/1912.07973v4#S3)

若在同一模型能独立测得或证明 $H(z)\le C(1+|z|)^{-q}$ 且 $q>4-p$，则 (2) 的右端趋零，包括 $q\ge3$ 时的对数情形。于是这条实际接缝在方差上虽已锁住相邻层，按剪面单模尺度仍未进入强源层。反之若 $X\ge c>0$，真实二维端口必满足 $B_{2/3}(R)\gtrsim (\sqrt N\, b^2/s_+)^{2/3}$。这里没有假定三维自由面具有某个未经证明的指数。

## 正模增益来自哪一份零场权

把两半在零场的耦合权 $e^{\sum_e k_e\sigma_e\sigma'_e}$ 换为其偶部 $\cosh(\sum_e k_e\sigma_e\sigma'_e)$，每次均以本态配分函数归一。记得到的正测度为 $\nu$。其完整法向高温展开只保留偶数个端口。对原物理缝态另抽独立公平符号乘在整个右半，便**准确生成 $\nu$**。因而其单半的全部磁矩、特别是从剪面起增加的单侧方差，已完全等于真缝态。恢复相对符号在正模方差上至多再给因子二。

用已缝单面方差 $V$ 设 $X_j=S_j/\sqrt V$，$A_\pm=(X_0\pm X_1)/2$，$v_\pm=\operatorname{Var}_{\rm sew}A_\pm$，$D_\pm=-\kappa_{4,\rm sew}(A_\pm)$，$c=\mathbb E_{\rm sew}X_0X_1$。在偶核中 $A_+$ 的方差恰为 $1/2$，其按自身方差归一的四点缺口是
$$
          d_{\nu,+}=2(D_++D_-)-3c^2
                    =-3+2d_\Sigma+o(d_\Sigma).                       \tag{3}
$$
第一式为同权两态的全四阶累积量公式：每态均居中，$v_+-v_-=c$。第二式用于[真实层传递的记录，式 (3)、(4)、(6a)](layer-source-quartic-transfer.md)：$D_+=d_\Sigma(1+o(1))$；原缝反向场的高斯上盖使 $|D_-|\le C s_\Sigma^{-2}$，$1-c^2=O(s_\Sigma^{-1})=o(d_\Sigma)$。若 $d_\Sigma\to0$，此正偶核的标准化 Binder 趋于 $-3$，其余正权端口回到原物理态时把这一正常数抵消。更具体地，若原单层磁化趋标准正态，则偶核中 $A_+$ 的极限为 $\tfrac12\delta_0+\tfrac12N(0,1)$。这里两态用相同的真实缝键幅度，差别精确是一枚全局相对符号。

写 $M_\pm(h)=\mathbb E_{\rm sew} e^{hA_\pm}$。还有 $\mathbb E_\nu e^{hA_+}=(M_+(h)+M_-(h))/2$。在 $h=t d_\Sigma^{-1/4}$、固定 $t>0$ 和 $d_\Sigma\to0$ 的反设下，[带源与真空的实际接缝比](physical-seam-magnetic-mode.md#真空归一的同向与反向场)给 $\log(M_+/M_-)=c h^2/2+O_t(1)$。所以
$$
 \log M_+(h)-\log\mathbb E_\nu e^{hA_+}
                    =\log2+O_t(e^{-c_t/\sqrt{d_\Sigma}}).           \tag{4}
$$
在相同物理强场上这份符号修正有明确大小，零场时它为零。

## 真实键的有限步四点收费

给镜面对接的原物理键取任意确定次序。令 $F=(S_0+S_1)/\sqrt2$，当前态尚未接入下一枚边 $e=(x,y)$，记其规范化磁场二点 $a_e(h)=\langle\sigma_x\sigma_y\rangle_{hF}$。添入强度 $k_e$ 后，相对原态的**带源/真空**因子准确为 $1+\lambda_e[a_e(h)-a_e(0)]$，其中
$$
          \lambda_e=\tanh k_e/(1+\tanh k_e\,a_e(0)).
$$
设 $\Delta_e V$、$\Delta_e D$ 分别为 $\operatorname{Var}F$、$-\kappa_4(F)$ 的真实增量。在零场对对数因子取二、四导数即得
$$
 \Delta_e V=\lambda_e a_e''(0)\ge0,\qquad
 \Delta_e D=-\lambda_e a_e^{(4)}(0)+3(\Delta_e V)^2
                                  \ge3(\Delta_e V)^2.                \tag{5}
$$
因为 $-a_e^{(4)}(0)=\partial_{J_e}[-\kappa_4(F)]$，其非负性来自正源 Ursell 增键单调性。这不是将一次线性微分当作整枚键的效果。[CJN 原定理](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

在有限自由面板累加 (5)，亦可逐板耗尽。各边 $a_e''(0)\le2\langle F\sigma_x\rangle\langle F\sigma_y\rangle$，由零场四点符号；实际递增路径上的各磁腿均由接回后的齐次全格上盖。对记录中的面方形，即使端口在源支撑以外，MMS 和二维壳和给 $\sup_x\langle F\sigma_x\rangle\le C s_\Sigma$。故 $\max_e\Delta_e V\le C s_\Sigma^2$，而 $\sum_e\Delta_eV\le V_{\rm sew}(F)\asymp N s_\Sigma$。得到对任意次序一致的
$$
  0\le\frac{\sum_e3(\Delta_eV)^2}{V_{\rm sew}(F)^2}
                \le C s_\Sigma/N=R^{-p+o(1)}=o(d_\Sigma) .          \tag{6}
$$
最后一步用同一真实记录上的 $d_\Sigma\ge R^{-(3-2p)-o(1)}$、$p>1$。若正模四点从剪面到接回发生物理量级的增长，(5) 表明它必须出现在原键磁相关的四阶场响应 $-\sum_e\lambda_e a_e^{(4)}(0)$ 中，不能由单键二点增量的平方累计承担。在镜像场中 $a_e(h)$ 又恰是该对站的双半图重叠均值，所以剩余量只读每条真实接缝的一个局部重叠。

固定支撑、有限场强先在镜像有限自由盒实施，接回全部实际键后作自由耗尽；切断得到真正自由半空间。式 (6) 的一致上盖允许先付全部有限端口、再取该极限。式 (1) 判定同一剪面先验与真实增益的方差层宽；它不提供穿过这层时秩一的四阶作用在原缝上的复现。即使 (1) 达到正常数，(3) 已给出需要独立支付的全阶偶端口抵消。
