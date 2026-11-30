# 增长邻域中的奇自旋乘积如何耦合远磁端

在精确临界三维最近邻自由态下，设 $p_*=\liminf -\log q(n)/\log n>1$。令 $A$ 为有限奇数点集、$d=|A|$，$\sigma_A=\prod_{z\in A}\sigma_z$。存在常数 $\delta,\eta>0$，对所有充分大的 $r$、所有 $\operatorname{diam}_\infty A\le r^\delta$、$\operatorname{dist}_\infty(A,y)\in[r,2r]$，存在只依 $A$ 的非负系数 $b_c(A)$，满足
$$
 \left|\langle\sigma_A\sigma_y\rangle-
            \sum_{c\in A} b_c(A)G(c,y)\right|
 \le C\max_{c\in A}G(c,y)
              \left[\frac{d}{\sqrt{\log r}}+d^3 r^{-\eta}\right],
 \qquad 0\le b_c(A)\le1.                                           \tag{1}
$$
位置和近点的奇数个数都可随尺度选。这里的误差没有随近点间连线的长度增加一个指数。以普通磁化的规范累加这类局部观测后，(1) 排除了一类可能读取到多质量隐藏模式的时间零磁盘。

## 每个相遇簇分配一单位

先在有限自由图 $H$ 取远端 $y\notin A$。在 $\mathbf n^{A\triangle\{y\}}+\mathbf n^\varnothing$ 上，$y$ 的总分量内有奇数枚 $A$ 中的源。将一单位按该分量内的源数均分，对每份 $c$ 交换 $\{c,y\}$。反向律已经含一条真正的 $cy$ 有源腿，且翻色保持总图。记 $S=A\setminus\{c\}$，换后 $C_c$ 为独立的 $S$ 电流与 $cy$ 电流之并的完整 $c$ 分量。这给准确等式
$$
 \langle\sigma_A\sigma_y\rangle_H
  =\sum_{c\in A}G_H(c,y)\langle\sigma_S\rangle_H
         E^{S,cy}_H\frac1{|A\cap C_c|}.                            \tag{2}
$$
源的个数发生在原始带标签的构形中。若一开始给的是重复格点的单项式，先按 $\sigma_x^2=1$ 约去重复点。当 $A=\{c\}$ 时 (2) 只有 $G(c,y)$ 一项。

在无限格记 $C_c^{(K)}$ 为只用 $Q_K(c)$ 内边能从 $c$ 达到的顶点，令 $b_{c,K}(A)=\langle\sigma_S\rangle E^{S,c\infty}[1/|A\cap C_c^{(K)}|]$。其中第二份电流是原单源 IIC，第一份仍是独立的原 $S$ 源。$c$ 在所有分母中，故这些系数随 $K$ 递减至 $b_c(A)\in[0,1]$。有限偶源 $S$ 的自由态可由高温奇偶在有限键集上换源构造；固定 $A,K$ 后作自由耗尽即可。若只用双有限图陈述，也可用下述一致截断将第二远端送至无穷，得到同一系数。[临界单源 IIC 与局部收敛](https://arxiv.org/html/2406.15243v2#S3.SS1)

## 局部化时保留原偶源的归一化

固定 $1<p_0<\min(p_*,3/2)$，全格 $G(z)\le C(1+|z|)^{-p_0}$。先取很小的固定 $k>0$，使 $K=\lfloor r^k\rfloor$ 可以用[两远端原电流的定量局部混合 (3)–(6)](power-root-contact.md#有固定幂保护距离的端点替换)。再取 $0<l<(p_0-1)k$ 且 $l<p_0-1$，置 $M=\lfloor r^l\rfloor$；选 $\delta<l$ 使 $A\subset Q_{M/4}(c)$。可缩小各指数以吸收固定的保护倍率。

给 $cy$ 电流取原有序骨架 $\Gamma$。它从 $c$ 首次达到 $\partial Q_K(c)$ 后又返回 $Q_M(c)$ 的概率至多
$$
 C K^2M^2 q(\lfloor c_0K\rfloor)^2\le C r^{-\eta_1}.
$$
其中 $c_0>0$ 固定。确实，按首次外面点 $v$ 与后返内面点 $w$ 的次序，对 $G(c,v)G(v,w)G(w,y)/G(c,y)$ 求和。对 $|w-c|\le CM$、$|y-c|\ge r$，加性梯度及临界点态下界使末腿比有统一上界。该估计也对更远的第二端一致。[原骨架的有序返回上盖](current-ergodic-intersection.md) · [这里的端点比率](power-root-contact.md#有固定幂保护距离的端点替换)

现固定整条 $cy$ 骨架及已查键 $I$，写 $J=H-I$。避开全部骨架顶点的路只用 $J$ 中的公共未查边，因为每枚已查键至少有一端在骨架上。未查部分是 $J$ 上的无源奇图，带回条件整数即一份 $J$ 上的无源电流。独立的另一色仍是 $H$ 上的 $S$ 源。对任一 $u\in A$ 和 $v\in\partial Q_{\lfloor M/2\rfloor}(c)$，两色沿一条避骨架的公共路换 $\{u,v\}$，再丢掉换后仍有该路的条件，给
$$
 \langle\sigma_S\rangle_H
 P^{S,\varnothing}_{H,J}(u\leftrightarrow v
                  \text{ 经公共未查边})
 \le G_J(u,v)\langle\sigma_{S\triangle\{u,v\}}\rangle_H
 \le C(d+1)q(\lfloor c_1M\rfloor)^2 .                              \tag{3}
$$
后一步用 $G_J\le G$。$v$ 是余下自旋乘积中唯一的远标，把它与任何一枚近标配对再上盖剩余磁矩于一，费用至多 $(d+1)q(\lfloor c_1M\rfloor)$。这是换源的第一标记并集界。未曾除以可能极小的奇源磁矩 $\langle\sigma_S\rangle_H$。在不同图的公共边上交换的逐记录双射只移动可辨单位，非公共边完全保留。[删去已读骨架后的公共边换源](magnetic-capacity-recursion.md#两条真实单色轨迹之间的平方核)

若全图 $u$ 连到 $c$ 而在 $Q_K(c)$ 内不能连到它，沿一条路从 $u$ 走至首次碰 $\Gamma$。如该段在首次接触之前到达 $\partial Q_{\lfloor M/2\rfloor}(c)$，便被 (3) 支付；若首次接触恰在这张面上，可把计费面先向内移两格。否则接触点在 $Q_M(c)$ 内，且前段路在 $Q_K(c)$ 内。排除上面的骨架后返后，接触点在首出 $Q_K(c)$ 以前的骨架上，于是两点已在小图连通。对 $u,v$ 计数，得到
$$
 \langle\sigma_S\rangle
  P^{S,cy}\{A\cap C_c\ne A\cap C_c^{(K)}\}
 \le C r^{-\eta_1}+C d(d+1)M^2 q(\lfloor c_1M\rfloor)^2
 \le C(d+1)^2 r^{-\eta}.                                          \tag{4}
$$
这里取 $0<\eta<\min(\eta_1,2l(p_0-1))$。可先在任意大有限自由图作公共边换源，所有分子以全格磁腿上盖，再固定端点与试验窗作自由耗尽。更远端 $y'$ 的同一误差一致，故 (4) 也可把 $cy$ 改为 $c\infty$。具体地先在任一更大固定盒读到越过截断的有限路，再送远端，最后用盒的单调耗尽。

$Q_K$ 内的倒数权至多一。在这个盒上用原 $cy$ 向 $c\infty$ 的总变差比较，费用至多 $C/\sqrt{\log r}$。具体可令混合式的内参数为 $r^{k'}$，使 $k'>k$ 且 $r$ 超出它所需的固定幂外径，$S$ 电流原样独立加入。两端使用 (4)，乘回 (2) 的长磁腿便得 (1)。对固定 $A$ 将 $y$ 送远，可见 $\sum_c b_c(A)=\lambda(\sigma_A)$，与[固定格邻域的 IIC 系数](local-spin-projection.md)相同。

## 对一个实际时间零磁盘探针的限制

设 $F$ 为 $A_0$ 中自旋的有界函数，按公平独立符号的 Walsh 基展开为 $F=\sum_{B\subset A_0} f_B\sigma_B$。与远处单磁端配对时只有奇数集 $B$ 贡献。按 (1) 线性替换，令
$$
                 L(F)=\sum_{\substack{B\subset A_0\\|B|\ {\rm 奇}}}
                              f_B\sum_{c\in B} b_c(B)\sigma_c .
$$
设 $m=|A_0|$，则对 $\|F\|_\infty\le1$，由公平乘积律的 Parseval 不等式有 $\sum_B|f_B|\le 2^{m/2}$。对所有 $\operatorname{diam} A_0\le r^\delta$，若 $m\le c\log\log r$、$c<1/\log 2$，(1) 给
$$
 |\langle (F-L(F))\sigma_y\rangle|
                          =o(1)\max_{x\in A_0}G(x,y) .             \tag{5}
$$
更一般地，若 $\sum_B |B|\,|f_B|\le C$，则大小为 $O(r^{2\delta})$ 的二维块亦有 (5)，只需一开始另取 $4\delta<\eta$。上述推导仍按 (4) 的固定 $k,l$ 先取得 $\eta$、再缩 $\delta$。此时 $L(F)$ 的系数绝对和也有一致上界。(5) 比较的是实际磁响应，不主张 $F-L(F)$ 在格点概率空间中趋零。

取 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 的 Riesz 二点切向，令 $Y_R$ 为一枚正欧氏深度的、对整个宏观零层磁化线性不可见的未来源。一致于每个固定宏观紧盘中的格点 $x$，有 $|\langle\sigma_x Y_R\rangle|/\sqrt{q(R)}\to0$。在离对角紧集对实际二点除 $q(R)$ 作 Riemann 配对，给极限 Riesz 势在该层的值；它在每点为零，由该源的穿孔横动量构造可知。时间有固定正距，横向 Schwartz 尾以 MMS 及磁腿总质量支付，紧域内可用原二点定量径向逼近与正则变化取一致极限。[多质量时真正的线性不可见源](mass-resolved-boundary.md#整个单自旋平面的投影) · [单点的 Yukawa 逼近](near-pair-magnetic-shell.md#单点与小球停止分布的磁误差)

在该盘每个格点 $x$ 允许选一个确定的 $F_{x,R}$，其支撑在本层 $x+Q_{R^\delta}$。若各自的 $\sum_B |B|\,|f_{B;x,R}|$ 有一致上界，任意
$$
       Z_R=\frac1{R^2\sqrt{q(R)}}\sum_{x\in D_R} t_{x,R}F_{x,R},
                    \qquad |t_{x,R}|\le C ,
$$
都满足 $\langle Z_RY_R\rangle\to0$。确实，(1) 可用于所有未来的磁端，因为其距零层至少 $cR$。更远的点可使用同一 $R$ 的保护盒及混合误差。其磁腿至多 $C q(R)$，$Y_R$ 的绝对格点系数总量至多 $C/\sqrt{q(R)}$。故 (5) 的所有误差累加仍为 $o(1)$。其余线性项用上段的逐点消失与有界系数总和。这包括每项任取固定个数的、在一个小正幂尺度内任意散布的自旋，并允许取这些自旋的任意一致有界函数。原盘函数 $B_R$ 已有 $\langle B_RY_R\rangle\ge c>0$ 及一枚空间分离的固定线性波包的真实迟滞读数。由 $Y_R$ 二阶矩有界，这些 $Z_R$ 与 $B_R$ 的均方距离有统一正下界。[有界非线性磁盘的构造及其正时间测量](local-magnetic-shear.md#一枚固定的远侧线性磁源)

这个排除同时允许大量相互重叠的局部观测和随尺度变化的布点；它仍容许原盘通过更复杂的多点系数保留信息。该盘能否由有限个固定宏观磁化泛函恢复，仍关系到原非高斯性问题。
