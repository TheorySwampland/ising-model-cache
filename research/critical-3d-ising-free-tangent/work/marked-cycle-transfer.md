# 两区罚项的混合圈在原 FK 图上只需读到两条标记

沿用[两处块内罚项](neutral-block-pressure.md)的几何和归一。两区 $D_1,D_2$ 彼此有固定宏观间距，各由格边长 $r$ 的不交块组成，$P_i$ 是这些块上的平均投影。置 $B_i=\sigma^{\mathsf T}P_i\sigma/\chi_R$，$L_\mu=\log[\langle e^{sB_1+tB_2}\rangle/(\langle e^{sB_1}\rangle\langle e^{tB_2}\rangle)]$。下面先在所有增长记录上界定增加磁键后热关联多出的份额。然后在严格记录的全高斯反设下，把两项连通自由能分别放回同一份未经倾斜的 FK 配置上。

## 全部增长记录上的单侧余量

对原稿允许的小 $s,t\ge0$，有
$$
  0\le L_\mu\le st\{\operatorname{Cov}_0(B_1,B_2)+C(s+t)\}.         \tag{1}
$$
常数与 $R,r$ 无关，不要求局部磁核平方可积。对 $u\le s,v\le t$ 加上正耦合 $J=2(uP_1+vP_2)/\chi_R$，对角线仅给常数。写 $C$ 和 $C_J$ 为两区上的零场原协方差、增键后协方差。已有 Lebowitz 插值给 $C\le C_J\le C(I-JC)^{-1}$ 逐项成立，且 $CJ$ 的行和及 $JC$ 的列和至多 $C_0(u+v)<1/2$。令 $h_R=\chi_R/R^3$。对 $x\in D_1,z\in D_2$，原格远磁腿 $C(x,z)\le C_1 h_R$。在 $C(JC)^k$ 的每条从 $x$ 到 $z$ 的链中，$J$ 不跨区，故某一枚 $C$ 跨区。用 $C_1h_R$ 上盖此腿，两边的矩阵分别用上述行和、列和求和；可能指定的腿有 $k+1$ 个。这样
$$
 0\le C_J(x,z)-C(x,z)\le C_1h_R\sum_{k\ge1}(k+1)[C_0(u+v)]^k
 \le C_2(u+v)h_R.
$$
每项 $\operatorname{Cov}_J(\sigma_x\sigma_y,\sigma_z\sigma_w)$ 是两种跨腿 Wick 项之和再减负四点累积量。真实零场铁磁耦合增大使后者逐项非减，包含重合指标。故热协方差增量由两种跨腿乘积增量从上控制，每项至多 $C(u+v)h_R^2$。两组二次权的总系数分别为 $|D_i|/\chi_R$，求和只付 $C(u+v)$；对 $u,v$ 双重积分即得 (1)。可在有限自由图先作矩阵运算再耗尽。[原插值](../../critical-3d-ising-spde/work/interaction-interpolation.md) · [Ursell 耦合单调性的修正](https://arxiv.org/abs/2611.09151)

## 严格记录上的原始标记实验

写 $m=(R/r)^3$，$d=-\kappa_4(\Phi_R)/\langle\Phi_R^2\rangle^2$ 为原稿的宽源 Binder。取 $p_*<3/2$ 的严格增长记录，并令 $dm^4\le1$。若 $d\to0$，可取 $m\to\infty$ 足够慢而保持这个预算。另取一份原始、自由、无增广磁键的 FK 图 $\omega$，记其各簇为 $K_\alpha$。每个 $D_i$ 中在同一块的不同格点无序对上独立放 Poisson 标记，均值 $4s_i/(r^3\chi_R)$，其中 $s_1=s,s_2=t$。测量以下两个量。

* $N_i$ 为第 $i$ 区中两端原先已在同一 FK 簇里的标记数。
* $\mathcal C_2$ 表示存在两份标记，各来自一区，且它们连接的是同一对**不同**的原 FK 簇。

全部标记与原 FK 图独立。若以 $L_{\rm base},L_{\rm cyc}$ 记[秩公式 (4)](neutral-block-pressure.md)的第一、第二项，则
$$
 \begin{aligned}
 L_{\rm base}&=\tfrac14\operatorname{Cov}(N_1,N_2)+O(st(s+t)),\\
 L_{\rm cyc}&=\tfrac14\mathbb P(\mathcal C_2)+O(st(s+t)).
 \end{aligned}                                                       \tag{2}
$$
两个误差分别一致于上述 $R,r$。第二式是整个倾斜秩自由能的近似，不声称条件倾斜以后每一类长圈的概率都受同一个误差上盖。重复标记以及许多块内原先已经闭合的圈可以存在。

## 先撤去两份不同的倾斜

严格记录给 $R^3\sum_{|z|\le CR}G(z)^2/\chi_R^2\le C$。因此 $K_i=C^{1/2}P_i C^{1/2}/\chi_R$ 的 Hilbert–Schmidt 范数一致有界，算子范数也一致有界。设 $Y_i=B_i-\langle B_i\rangle$。正源 Wick 比较给 $\sup\langle e^{uY_i}\rangle\le C$ 对某个固定 $u>0$ 成立：高斯行列式展开的线性迹与真实均值精确相消，其余迹从二次开始，由 $\|K_i\|_{\rm HS}$ 支付。并且
$$
                   \sup_{i,R,r}\langle |Y_i|^4\rangle\le C .       \tag{3}
$$
为证后一式，对 $k=2,3,4$ 展开原 $B_i^k$ 和同协方差高斯 $B_{G,i}^k$。全阶 Wick 差上界以一枚四根核和其余根的高斯配对来支付。每枚二次权不大于 $1/(r^3\chi_R)$。丢掉所有块限制后，四根核总和至多 $Cd R^6\chi_R^2$，其余每一对根的二点总和至多 $CR^3\chi_R$。所以原始 $k$ 阶矩之差至多 $C_k d m^k$。共同均值不超过 $Cm$，二项式展开后的中心四阶矩之差至多 $C d m^4$。高斯中心四阶矩由 $\|K_i\|_{\rm HS}^4$ 上盖，得 (3)。此处的严格记录负责消去随分辨率增加的平方积分成本。[严格记录与平方积分](block-energy-variance.md) · [全阶 Wick 差的常数及重复指标](neutral-block-pressure.md)

令 $W_i(u)=e^{uY_i}/\mathbb E e^{uY_i}$。由 (3) 和正指数矩，对所有固定足够小的 $u\ge0$ 有
$$
 W_i(u)=1+uY_i+R_i(u),\qquad \mathbb E R_i=0,\qquad
 \|R_i\|_2\le Cu^2 .
$$
这是用 $|e^z-1-z|\le C z^2e^{z_+}$ 的 $L^2$ 上盖：负半轴只付四阶矩，正半轴付稍大的指数矩。因而 $L_\mu=st\operatorname{Cov}(B_1,B_2)+O(st(s+t))$。设 $F_i=\mathbb E[B_i\mid\omega]$，则 $\mathbb E[W_i(u)\mid\omega]=1+u(F_i-\mathbb EF_i)+O_{L^2}(u^2)$，余项均值仍为零。给定 $\omega$，单区域秩的存活期望是 $\mathbb E[e^{uB_i}\mid\omega]$ 乘一个确定常数。因此 $L_{\rm base}=st\operatorname{Cov}_\omega(F_1,F_2)+O(st(s+t))$，进而
$$
 L_{\rm cyc}=st\,\mathbb E\operatorname{Cov}(B_1,B_2\mid\omega)+O(st(s+t)).
                                                                    \tag{4}
$$
两个方向都已包含增强磁键时原 FK 边缘的变化。

## 只计原图上两条平行标记

引入非负对称矩阵
$$
 b^i_{\alpha\beta}=\frac1{\chi_R r^3}\sum_{C\subset D_i}
                 |K_\alpha\cap C|\,|K_\beta\cap C|,
$$
求和遍历子立方。给各簇独立公平颜色 $\epsilon_\alpha$ 后，
$$
 B_i=F_i+2\sum_{\alpha<\beta}b^i_{\alpha\beta}\epsilon_\alpha\epsilon_\beta,
 \quad F_i=\sum_\alpha b^i_{\alpha\alpha},\quad
 v_i:=\operatorname{Var}(B_i\mid\omega)=4\sum_{\alpha<\beta}(b^i_{\alpha\beta})^2 .
$$
置 $c(\omega)=4\sum_{\alpha<\beta}b^1_{\alpha\beta}b^2_{\alpha\beta}
=\operatorname{Cov}(B_1,B_2\mid\omega)$。按 (3) 有 $\mathbb E v_i^2\le C$，因为 $v_i\le\mathbb E[Y_i^2\mid\omega]$，并有 $0\le c(\omega)\le\sqrt{v_1v_2}$。给定 $\omega$，两区 $N_i$ 的条件均值为 $2s_i[F_i-|D_i|/(\chi_R r^3)]$，且两数独立。这证明 (2) 第一式。

对每对 $\alpha<\beta$，各区的跨簇标记数条件独立，均值分别为 $x=4s b^1_{\alpha\beta},y=4t b^2_{\alpha\beta}$；不同无序簇对用到的格点对不交。令 $p_{\alpha\beta}=(1-e^{-x})(1-e^{-y})$，则 $\mathbb P(\mathcal C_2\mid\omega)=1-\prod_{\alpha<\beta}(1-p_{\alpha\beta})$。逐对用 $0\le xy-p_{\alpha\beta}\le xy(x+y)/2$，并以 $\tfrac12(\sum xy)^2$ 上盖并集的重复费用，得
$$
 0\le 4st c(\omega)-\mathbb P(\mathcal C_2\mid\omega)
 \le Cst\,c(\omega)(s\sqrt{v_1}+t\sqrt{v_2})+C (st)^2 c(\omega)^2 .
$$
全部右项在原 FK 律下可积且有统一常数；这与 (4) 合在一起证明 (2)。

因此在严格记录上，若全高斯反设迫使 $L_\mu\ge c_0 st$，先选 $s,t$ 固定足够小，即有
$$
          \operatorname{Cov}(N_1,N_2)+\mathbb P(\mathcal C_2)\ge c_1 st .
$$
若平行标记项承担固定份额，由 $\mathbb E c(\omega)^2\le C$，实际普通 FK 图中有固定正比例的记录本身具有 $c(\omega)\ge c_2$。其余情形的真实读数是两处原内部连接计数的正相关。要排除全高斯，仍需对这两个原几何读数在同一列上取得足够小的合计；判定其稀薄性时已经可以完全避开倾斜图和高阶混合圈。边际平方积分失去统一上盖时，式 (1) 仍有效，式 (2) 的统一误差需要额外尾部估计。

## 标记稀薄性与原簇在每格必须提供的质量

令 $N_{i,C}$ 为单个子立方中的原先闭合标记数。给定 $\omega$ 它为 Poisson 量，均值 $\ell_C=2s_i[\sum_\alpha |K_\alpha\cap C|^2-|C|]/(\chi_Rr^3)$。对任意固定整数 $k$，
$$
 \|\ell_C\|_k\le C_k s_i\chi_r/\chi_R.
$$
确实，$\sum_\alpha |K_\alpha\cap C|^2=\mathbb E[ (\sum_{x\in C}\sigma_x)^2\mid\omega]$，条件 Jensen 与原 $2k$ 阶 Wick 上盖给出所称尺度。对整数 $l\ge1$，用 $(N-l)_+\le\binom{N}{l+1}$ 和 Poisson 阶乘矩，逐格相加得到
$$
 \left\|\mathbb E\left[N_i-\sum_C\min(l,N_{i,C})\mid\omega\right]\right\|_2
 \le C_l\,m(s_i\chi_r/\chi_R)^{l+1}.                            \tag{5}
$$
严格记录有 $m(\chi_r/\chi_R)^2\le C(r/R)^{2a-3}$，其中 $a>3/2$。因此在 (2) 的基线协方差中可把 $N_i$ 换成仅记录每格有无一枚闭合标记的计数，误差为 $O(st(s+t)(r/R)^{2a-3})$。证明用两区标记在给定 $\omega$ 后独立、$\|F_i-\mathbb EF_i\|_2\le C$，再应用 (5)。只掌握三次稀薄界时可保留每格前两枚，仍按 (5) 支付条件均值的误差及另一区相应的二阶矩费用。这个删减针对原先闭合的标记，原始跨色端点的标记数本身可能很大。另外，以 (3) 上盖 $\mathbb E c(\omega)^2$，由上一段的乘积公式可知两个**不同无序簇对**都出现平行标记的概率至多 $C(st)^2$。

基线项还可以排除只在局部留下稀薄磁腿的跨区簇。对 $K=K_\alpha$ 记 $n_C(K)=|K\cap C|$，并令
$$
 d_i(K)=\frac1{\chi_R r^3}\sum_{C\subset D_i} n_C(K)[n_C(K)-c\chi_r]_+ .
$$
有只依赖块几何的 $c>0$ 使
$$
 0\le\operatorname{Cov}_\omega(F_1,F_2)
 \le \mathbb E\sum_K b^1_{KK}d_2(K),                              \tag{6}
$$
交换两区同样成立。此界不要求 $dm^4$ 小。为证，在 $D_1$ 的每对 $x,y$ 上揭示原 FK 簇 $K_x$。权为 $\mathbf1_{y\in K_x}$；揭示后余图取自由 FK 边界。给定这次揭示，相对于未揭示均值，第二个区域的每个子盒 $C$ 的未归一化预期增量恰为
$$
 n_C(K_x)^2-\sum_{z,w\in C}\big[G(z,w)-G_{H\setminus K_x}(z,w)\big].
$$
已删端点的二点置为零。GKS 使所有差额非负。仅取 $z\in C\cap K_x$ 的行，就在减项中得到至少 $c\chi_r n_C(K_x)$。这里对任意 $z\in C$，至少一个以 $z$ 为顶点的格点八分体小盒嵌入 $C$，按全格对称性和固定倍率易感率比较，其磁腿行和 $\sum_{w\in C}G(z,w)\ge c\chi_r$。先在有限自由外盒用其自身二点和确切删簇恒等式，再于固定 $R,r$ 耗尽，有限数目的下盖均保留。对 $y$、$x$ 及其全部子盒求和，并逐盒取正部，得 (6)。这项下盖来自实际删去原 FK 簇造成的磁化损失。

两种原几何读数还能丢弃某个局部质量过小的磁腿。取 $h_R=\chi_R/R^3$、任意 $\varepsilon>0$。对每对 $C\subset D_1,C'\subset D_2$，在 $c(\omega)$ 的展开或 (6) 的上盖中，只计所用的每一原簇均满足
$$
             n_C(K),\ n_{C'}(K)>\varepsilon r^3h_R .
$$
由此舍弃的**期望**总额至多 $C\varepsilon$。事实上 $T_{CC'}=\sum_K n_C(K)n_{C'}(K)$ 的期望至多 $C r^6h_R$。含任一小端质量的簇对这项和的贡献逐构形至多 $2\varepsilon r^6h_R$，因为对所有原簇求和的那一端质量总数是 $r^3$。在 $T_{CC'}^2$ 中舍弃的项至多 $4\varepsilon r^6h_RT_{CC'}$；两个展开的相应权都由这一上盖乘一个固定常数支付。再乘 $O(m^2)/(\chi_R r^3)^2$ 即得所称误差。于是第二种信号需要两枚**不同**的跨区簇在相同的两枚子盒均保有局部质量，基线项需要**同一**跨区簇在一端越过更高的 $c\chi_r$ 门槛。后者是加权上界，不能由其正期望直接推出一个不依赖分辨率的概率下界。能否在真实三维原态上把这些剩余的稠密跨区读数压小，仍有待证明。
