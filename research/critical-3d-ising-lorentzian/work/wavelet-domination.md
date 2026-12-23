# 中间尺度块磁场的真实二点费用与跨盒磁压

取精确临界、零场、三维最近邻 Ising 无限自由态。假设 $q(R)=G(Re_1)=R^{-1}\ell(R)$，$\ell$ 正慢变，且 $\Lambda_R=1+\sum_{n\le R}q(n)\to\infty$。用 $q(R)$ 规范，则固定磁化具有协方差 $C(x,y)=|x-y|^{-1}$ 的高斯极限。以下结论不要求知道 $\ell$ 的数值。对于正 Coulomb 振幅的分支，最细格盒中的外场强度有额外的线性上界。[原场刚性与融合估计](nonconstant-coulomb-response.md) · [三维体磁化的 Fourier 带](volume-band-power.md)

取 $D$ 为有限个固定、互不重叠、与二进网格对齐的宏观立方盒的并。以 $T_D$ 记 $L^2(D)$ 上核为 $|x-y|^{-1}$ 的正算子，$\lambda_j$ 为其特征值，定义

$$
 F_D(t)=\sum_j\left[t\lambda_j-\tfrac12\log(1+2t\lambda_j)\right],\qquad t>0 . \tag{1}
$$

取二幂 $R\to\infty$，再取二幂 $r=r_R\to\infty$ 使 $r=o(R)$、$\Lambda_r/\Lambda_R\to0$。正 Coulomb 振幅时可取 $r=2^{\lfloor\sqrt{\log_2 R}\rfloor}$。下面的 $K$ 也是二幂，先固定至 $D$ 由边长 $1/K$ 的盒组成，再于 $R\to\infty$ 后令 $K\to\infty$。所有结论都可用充分慢的 $K_R\to\infty$ 在一条格上序列实现。

## 逐盒平衡的原磁场

在格点小胞 $x/R+[0,1/R)^3$ 上置 $u_R=\sigma_x/\sqrt{q(R)}$。令 $P_s$ 是 $L^2(D)$ 中到**格点边长** $s$ 的二进盒常数空间的正交投影，$Q_s=\|P_s u_R\|_2^2$。对于 $2r\le s\le R/K$ 的每个二幂及边长 $s$ 的盒 $B$，取七枚实 Haar 小波 $e_i$，即三个坐标上常数或左右半盒异号的张量积，略去全常数，并使每枚 $L^2$ 范数为一。小波支撑为 $B/R$，在八个子盒上常值且全盒积分为零。记

$$
 X_i=\langle u_R,e_i\rangle,\qquad
 H_D=Q_r-Q_{R/K}=\sum_i X_i^2,\qquad
 Y_D(\epsilon)=\sum_i\epsilon_iX_i ,\qquad
 \Sigma_{ij}=\mu_c(X_iX_j), \tag{2}
$$

其中 $\epsilon_i$ 独立且在 $\{-1,1\}$ 等概率。每一种符号给出的外场在每个最细 $r$ 盒内常值，在每个 $R/K$ 盒内的源和精确等于零。

正 Coulomb 振幅时，支撑边长 $s$ 的小波满足 $\|X_i\|_p\le C\sqrt p\,s/R$，$p\ge2$。确实，将系数取绝对值后的方差由 $G(z)\le C/(1+|z|)$、$q(R)\ge c/R$ 和盒内行和 $Cs^2$ 上盖。正系数自旋的 $2m$ 点 Wick 上界给 $\mu_c|X_i|^{2m}\le(2m-1)!![C(s/R)^2]^m$。同一估计适用于盒的归一常数。每个最细盒 $b$ 上，总源 $Y_D$ 是 $c_b X_b^0$，其中 $X_b^0=\langle u_R,|b/R|^{-1/2}{\bf1}_{b/R}\rangle$，且

$$
 |c_b|\le7\sum_{s=2r,4r,\ldots}(r/s)^{3/2}\le C. \tag{3}
$$

故整枚外场限制到每个 $r$ 盒的 $L^p(\mu_c)$ 强度至多 $C\sqrt p\,r/R$，对符号实现一致。一般慢变分支中，任取 $0<\nu<1/2$，Potter 包络将上述 $s/R$ 换成 $(s/R)^{1-\nu/2}$，相应地

$$
 \sum_i\|X_i\|_p^4\le C_{p,\nu}K^{-(1-2\nu)}. \tag{4}
$$

确实，边长 $s$ 的指标数为 $O((R/s)^3)$，逐二幂相加即可。正振幅可取 $\nu=0$。这里及下文使用的是对每组格点逐项成立的原 Ising 偶矩配对上界。[Aizenman–Duminil-Copin，式 (6.44) 的左侧不等式](https://arxiv.org/html/1912.07973v4#S6.SS3)

最细盒的常值磁场自身服从真实二点指数上界。对 $U_b=\sqrt{2t}\,c_bX_b^0$，正系数的偶矩上界与自旋翻转对称性给 $\log\mu_c e^{U_b}\le\mu_c U_b^2/2$。另一方面 $\mu_c e^{U_b}\ge1+\mu_c U_b^2/2$。于是对全部符号一致有

$$
 0\le \sum_b\left[\tfrac12\mu_c U_b^2-\log\mu_c e^{U_b}\right]
 \le C_t(r/R)^{1-2\nu}. \tag{5}
$$

## 四点迹在粗盒对中的位置

用上横线表示减去本测度的期望。对 $D$ 的任一固定二进子盒 $A$，有 $\overline{Q_r(A)}\to0$ 于 $L^2(\mu_c)$。展开得到系数 $[R^3q(R)r^3]^{-1}$ 乘 $\sigma_x\sigma_{x+v}$ 对同一最细盒中的点对求和，$|v|\le\sqrt3 r$。固定 $v$，只留同盒的指标是取一部分非负系数。四自旋的两对协方差由 GKS 逐项非负，故其中心化和的范数由支撑上大于一的固定非负光滑包络所对应的完整位移和上盖。该完整和对 $|v|\le\sqrt3r$ 的范数一致趋零，最后按 $O(r^3)$ 个位移取平均。[位移融合的统一界 (4)](volume-band-power.md)

对固定 $K$ 的每个粗盒 $A$，令 $H_A$ 为只留其内全部小波的平方和，$e_A=|A|^{-1/2}{\bf1}_A$，此处 $|A|$ 是宏观体积。则 $\overline H_A$ 联合趋于 $-[\Phi(e_A)^2-E\Phi(e_A)^2]$，含二阶矩收敛。粗端只有一枚固定的盒磁化。将盒指标用光滑函数在窄边层逼近，差的偶矩由绝对系数的二点方差及 Wick 上界支付，可用平方可积的 Potter 包络使之趋零。因此固定测试的混合矩收敛适用于这些指标。对总和再令 $K\to\infty$，得

$$
 \overline H_D\Longrightarrow-W_D,\qquad
 W_D=\int_D :\!\Phi(x)^2\!:\,d^3x
 \ \stackrel{\mathrm{law}}{=}\ \sum_j\lambda_j(\xi_j^2-1), \tag{6}
$$

其中 $\xi_j$ 独立标准高斯。固定 $K$ 的高斯二次形式算子是 $T_D^{1/2}P_{R/K}T_D^{1/2}$，此处 $P_{R/K}$ 在宏观空间只依 $K$。$T_D$ 属于 Hilbert–Schmidt 类，$P_{R/K}\to I$ 强收敛，用有限秩逼近可见上述算子以 Hilbert–Schmidt 范数趋于 $T_D$。

记 $T_{D,R}$ 为 $u_R$ 的协方差算子。其逐格小胞常值核 $G(x-y)/q(R)$ 由穿孔紧集收敛及平方可积 Potter 上界给出 $T_{D,R}\to T_D$ 于 Hilbert–Schmidt 范数。$\Sigma$ 是该算子在带内的压缩，于是

$$
 \limsup_R\operatorname{Tr}\Sigma^2
 \le\|(I-P_{R/K})T_D\|_{\rm HS}^2\le C_D/K . \tag{7}
$$

最后一式在边长 $h=1/K$ 的每个 $x$ 盒中取平均。对固定 $y$，$|x-y|\le Ch$ 的核平方积分是 $O(h)$，远处的平方振荡由 $Ch^2|x-y|^{-4}$ 上盖，积分也是 $O(h)$。对近区盒可用 Jensen 并将近区放宽一个盒径。$D$ 的边界与盒对齐。

对粗盒 $A,B$，在 $A\times B$ 上置四点迹密度为常数

$$
 d_{R,K}(x,y)=\frac{1}{|A||B|}
          \sum_{i\subset A,\,j\subset B}\kappa_4(X_i,X_i,X_j,X_j).
$$

则整个净迹有空间极限

$$
 \lim_{K\to\infty}\limsup_R
     \left\|d_{R,K}(x,y)-2|x-y|^{-2}\right\|_{L^1(D\times D)}=0. \tag{8}
$$

确实，$A\times B$ 的迹质量等于 $\operatorname{Cov}(H_A,H_B)-2\sum_{i\subset A,j\subset B}\Sigma_{ij}^2$。固定 $K$，第一项趋于 $2\langle e_A,T_De_B\rangle^2$，粗盒对数目有限。第二项在所有盒对上的绝对质量由 (7) 支付。将第一项的极限除以 $|A||B|$，所得是 $2$ 倍 $|x-y|^{-1}$ 在该盒对上平均值的平方。分块平均在 $L^2(D\times D)$ 趋于原核，平方在 $L^1$ 收敛。特别地，距离不超过 $\rho$ 的盒对所承担的净迹绝对值之和，在固定 $K$ 的 $R$ 上极限至多 $C_D(\rho+K^{-1})$。可直接用 Jensen，将核平方在距离不超过 $\rho+2\sqrt3/K$ 的区域积分，再加 (7)。任意两个正体积、彼此分离的固定二进子盒 $A,B$ 相应承担 $2\int_{A\times B}|x-y|^{-2}dx\,dy>0$。

## 独立符号的指数费用

写 $\mathcal P_D(\epsilon,t)=\log\mu_c\exp(\sqrt{2t}\,Y_D(\epsilon))$。对每个 $t>0$ 都有

$$
 \liminf_{K\to\infty}\liminf_R\max_\epsilon
 \left[\mathcal P_D(\epsilon,t)-t\,\mu_c(Y_D(\epsilon)^2)\right]\ge F_D(t)>0 . \tag{9}
$$

此外存在 $t_0(D)>0$，使每个 $0<t<t_0(D)$ 都有更强的典型符号极限

$$
 \mathcal P_D(\epsilon,t)-t\,\mu_c(Y_D(\epsilon)^2)
          \longrightarrow F_D(t)\qquad\text{于符号概率中}. \tag{10}
$$

概率收敛沿上述先 $R$ 后 $K$ 的次序。结合 (5)，若从磁压中扣去每个 $r$ 盒的完整磁压以及各异盒之间的全部真实二点项，(9)、(10) 的右端相同。

令 $N_D=e^{\mathcal P_D-t\operatorname{Tr}\Sigma}$。在原自旋上先平均符号，得到

$$
 E_\epsilon N_D=\mu_c\exp\!\left[\sum_i\log\cosh(\sqrt{2t}X_i)
                                  -t\operatorname{Tr}\Sigma\right]. \tag{11}
$$

$0\le z^2/2-\log\cosh z\le C z^4$，所以指数与 $t\overline H_D$ 的 $L^2(\mu_c)$ 误差由 (4) 上盖为 $C_tK^{-1+2\nu}$。由 (6) 对正指数先取有界截断，再提高截断，得 $\liminf_K\liminf_R E_\epsilon N_D\ge E e^{-tW_D}=e^{F_D(t)}$。最后的恒等式先在有限高斯和上计算，再以两倍 $t$ 的相同公式控制一致可积性。$F_D(t)$ 有限，因为每个和项至多 $t^2\lambda_j^2$。

实际二点费用为 $t\epsilon^{\mathsf T}\Sigma\epsilon$。引入一份独立标准高斯向量 $g$，对 $e^{\sqrt{2t}\,\epsilon^{\mathsf T}\Sigma^{1/2}g}$ 先作符号平均并用 $\cosh z\le e^{z^2/2}$，得到

$$
 1\le E_\epsilon e^{t(\epsilon^{\mathsf T}\Sigma\epsilon-\operatorname{Tr}\Sigma)}
 \le e^{-t\operatorname{Tr}\Sigma}\det(I-2t\Sigma)^{-1/2}\to1 . \tag{12}
$$

下界是 Jensen；对固定 $t$，(7) 最终使 $2t\|\Sigma\|<1/2$，右端对数是 $O_t(\operatorname{Tr}\Sigma^2)$。比较 (11) 和 (12) 即得 (9)。若 $D$ 包含一枚开立方盒，还可定量得 $F_D(t)\ge c_D t^{3/2}$，$t\ge1$。整空间 $4\pi(-\Delta)^{-1}$ 的变分式限制于该内盒的 $H_0^1$ 测试，给压缩库仑算子以该盒 $4\pi(-\Delta_{\rm Dir})^{-1}$ 的二次型下界。内盒的正弦特征函数计数及 min–max 给 $\lambda_j\ge c_D j^{-2/3}$。当 $t$ 足够大，前 $c'_Dt^{3/2}$ 个和项各有固定正下界，有限 $t$ 段由 (1) 吸收入常数。

## 两份原自旋给出典型磁压

首先，存在只依 $D$ 的 $u_0>0$，使 $0<u<u_0$ 时

$$
 \lim_{K\to\infty}\lim_R\mu_c e^{u\overline H_D}=e^{F_D(u)}. \tag{13}
$$

为证一致可积性，取 $M\ge1$ 上盖 $\|T_{D,R}\|_{\rm HS}$。细端的格上核 $P_r$ 逐项非负，可对 $e^{uQ_r}$ 的每个幂逐项使用正系数 Ising 偶矩 Wick 上界。设 $B_f=T_{D,R}^{1/2}P_rT_{D,R}^{1/2}$，则

$$
 \mu_c e^{u\overline Q_r}\le
 e^{-u\operatorname{Tr}B_f}\det(I-2uB_f)^{-1/2}\le e^{C u^2 M^2}
                 \qquad(0\le u\le1/(4M)). \tag{14}
$$

$\|B_f\|_{\rm HS}\le M$ 由 Schatten Hölder 得到。固定 $K$ 时 $\overline H_D\le \overline Q_r+\mu_c Q_{R/K}$，粗端期望一致有界，因为其秩只依 $K$。故可用 (14) 在略高指数证明固定 $K$ 的一致可积性，将 $\overline H_D$ 的分布极限传给指数。再令 $K\to\infty$，相应高斯二次形式的负指数由 (6) 及其两倍指数的高斯行列式一致上盖。这证明 (13)。

取两份独立原自旋 $\sigma,\tau$ 和双线性量 $S=\sum_i X_i(\sigma)X_i(\tau)$。有 $E S^2=\operatorname{Tr}\Sigma^2$。另有固定 $v_0>0$ 使 $E e^{vS}$ 对 $K,R$ 及 $|v|\le v_0$ 一致有界。确实，在格小胞的非负归一基中，双线性核的绝对值逐项至多 $P_r+P_{R/K}$。将 $e^{vS}$ 展开，奇项由独立翻转消失。偶项逐项取绝对值，再给两份自旋各用一次真实二点 Wick 上界，所得高斯双线性指数为

$$
 E e^{vS}\le\det(I-v^2 B_+^2)^{-1/2},\qquad
 B_+=T_{D,R}^{1/2}(P_r+P_{R/K})T_{D,R}^{1/2},\qquad
 \|B_+\|_{\rm HS}\le2M . \tag{15}
$$

因此右端在 $|v|\le1/(4M)$ 统一有界。这里的双线性指数没有线性迹项。

$E_\epsilon N_D^2$ 在两份自旋上由 (11) 给出，只需将每个 $X_i$ 换成 $X_i(\sigma)+X_i(\tau)$，迹项加倍。该随机指数与

$$
 t\overline H_D(\sigma)+t\overline H_D(\tau)+2t S
$$

的 $L^2$ 误差仍为 $O_t(K^{-1+2\nu})$，且前者逐样本至多为后者。因此 (6)、(7) 给出 $-t(W_D^{(1)}+W_D^{(2)})$ 的分布极限，两份 $W_D$ 独立。对充分小的 $t>0$，(13)、(15) 与 Cauchy–Schwarz 在略高指数上给一致可积性。例如取 $p>1$ 且 $2pt<u_0,\ 4pt<v_0$，分别控制 $e^{2pt(\overline H_D(\sigma)+\overline H_D(\tau))}$ 和 $e^{4ptS}$。同理 (11) 的一次矩可传极限。因此

$$
 \lim_{K\to\infty}\limsup_R E_\epsilon|N_D-e^{F_D(t)}|^2=0 . \tag{16}
$$

同时 $\operatorname{Var}_\epsilon(\epsilon^{\mathsf T}\Sigma\epsilon)\le2\operatorname{Tr}\Sigma^2$。取对数并用 (7) 就得到 (10)。整个证明先在无限自由态取每一个有限支撑磁源，再过尺度极限。

## 两枚分离盒的磁压

取正距离分离的固定二进立方盒 $A,B$，两侧符号独立，令 $D=A\cup B$。对于同一组符号和充分小的固定 $t>0$，有

$$
 \mathcal P_D-\mathcal P_A-\mathcal P_B
 -2t\,\mu_c(Y_A Y_B)
 \ \longrightarrow\ F_D(t)-F_A(t)-F_B(t)>0
                  \qquad\text{于符号概率中}. \tag{17}
$$

三次应用 (10) 并展开真实方差即得。跨盒二点本身的符号二阶矩是 $\sum_{i\subset A,j\subset B}\Sigma_{ij}^2$，也由 (7) 趋零。若 $C_{AB}:L^2(B)\to L^2(A)$ 为两盒间的库仑核，置 $J_t=2t(I+2tT_A)^{-1/2}C_{AB}(I+2tT_B)^{-1/2}$。两个对角块的 Schur 补给出

$$
 F_D(t)-F_A(t)-F_B(t)
   =-\tfrac12\log\det(I-J_t^*J_t)
   =2t^2\int_{A\times B}|x-y|^{-2}\,dx\,dy+O_{A,B}(t^3). \tag{18}
$$

可先对分别逼近两盒恒等算子的有限秩投影应用普通行列式公式，三个线性迹逐项抵消。压缩在 Hilbert–Schmidt 范数收敛，$J_t^*J_t$ 在迹范数收敛。$I+2tT_D\ge I$ 给 $\|J_t\|<1$，且 $C_{AB}\ne0$，故该值严格为正。

式 (17) 已扣除各自区域内所有阶数、所有最细格盒的内部响应。若在原模型获得 (17) 左端趋零的独立跨区估计，即可排除题首的 Coulomb 分支。

## 固定磁化对平衡块源的响应

置 $d\mu_{R,\epsilon,t}=e^{\sqrt{2t}Y_D-\mathcal P_D}\,d\mu_c$。在 (10) 的小固定 $t$ 区间，对任意有限组固定光滑体磁化 $V_{R,f}=\langle u_R,f\rangle$，倾斜原态的联合分布于符号概率中趋于一个中心高斯分布。这里 $u_R$ 在探针所在的整个紧集上沿用格胞常值定义。记 $v_f(x)=\int |x-y|^{-1}f(y)\,dy$，$x\in D$，则其协方差为

$$
 C_t(f,g)=C(f,g)-2t\langle v_f,(I+2tT_D)^{-1}v_g\rangle_{L^2(D)}. \tag{19}
$$

因而对任何一枚支撑与 $D$ 相距正距离的固定非零非负磁化，其真实方差在倾斜后有严格正常数的下降。磁化期望本身于符号概率中趋零。

给任一有界连续函数 $J$，在 $N_D$ 的自旋期望内插入 $J(V_R)$，记所得为 $N_D(J)$。式 (11)–(16) 的一次矩多出这枚有界因子，二次矩则在两份独立自旋中各有一份。粗盒磁化与 $V_R$ 的固定混合矩收敛，以及细端中心化的 $L^2$ 消失，给出 (6) 与 $V_R$ 的联合极限。相同的一致可积性便给

$$
 N_D(J)\longrightarrow E[J(\Phi)e^{-tW_D}]
                      \qquad\text{于符号 }L^2 . \tag{20}
$$

以 (16) 相除，得到连续高斯原场按 $e^{-tW_D}$ 加权的概率律。沿 $T_D$ 的前 $m$ 个特征向量保留二次势，在有限个高斯坐标上完成平方，得到 (19) 对应的有限秩修正。各 $v_f$ 属于 $L^2(D)$，故修正收敛；高斯负二次指数在略高指数一致可积，可以去掉 $m$。对于固定磁化的一、二阶矩，先截断 $J$，再由原零场磁化的任意固定高矩与 (13)、(15) 在略高指数的界作 Hölder，(20) 也成立。式 (19) 识别了该分支上远端原探针对中间尺度磁源的响应；目前尚未证明这个响应与最近邻临界态的其余性质矛盾。

## 真实冷却实现一次远端响应的最低成本

近根定理还扩大了 (6)–(20) 的适用范围。若 $q(R)=R^{-1}\ell(R)$ 正则慢变，轴线和有限时也可取一条极慢增长的 $r_R$：对每个固定近端距离，三维真实避让率一致趋零，再对可容许距离逐级对角选取。此时 $\overline Q_r\to0$ 的证明使用原固定近根结论，其余的正测试矩、平方可积 Potter 包络及 Coulomb 刚性均保留。更一般地，对严格 SQ 记录，如 $G(z)/h_R\le C(|z|/R+R^{-1})^{-p}$、$1<p<3/2$，并反设该子列固定磁化高斯，同一证明把 $T_D$ 换成实际极限协方差在 $D$ 上的压缩。式 (4) 右端变为 $C K^{-(3-2p)}$，(7) 的 Hilbert–Schmidt 误差由固定协方差核的平方可积性趋零，即够推出 (10)、(17)、(19)。这些情形的 $r_R$ 均可低于任意预先指定的发散上限。[原固定根接通与逐级选窗，式 (3)](fused-mass-continuum.md) · [正则协方差的支路与热稳定性](thermal-operator-weight.md)

固定正距离分离的宏观盒 $D$ 与非零非负光滑磁源 $f$，写 $V=V_{R,f}$。在 $RD$ 的无向最近邻键上任意降耦合 $0\le w_e\le\beta_c$，允许完全删键。对 $e=ab$、$e'=cd$ 定义

$$
 L(e,e')=G_c(a-c)G_c(b-d)+G_c(a-d)G_c(b-c),\qquad
 \mathcal E(w)=\sum_e w_e^2+\sum_{e,e'}w_ew_{e'} L(e,e'). \tag{21}
$$

令 $p_R$ 为一条降温区最近邻键的两端各自接至 $f$ 支撑中任意两个格点时，两份临界有源电流的最大避让率，计两种远端配对。三维固定近根定理给 $p_R\to0$；正的两侧 Coulomb 界给 $p_R\le C(1+\log\log R)^{-1/2}$。在 $q(R)=R^{-1}\ell(R)$ 的正则分支，无论轴线和是否发散，此种冷却满足

$$
 0\le \mu_c(V^2)-\mu_{\beta_c-w}(V^2)
 \le C_f \sqrt{\mathcal E(w)}\,e^{C\mathcal E(w)}\sqrt{p_R}. \tag{22}
$$

因此任何真实局部冷却若能给出 (19) 的固定方差下降，其 $\mathcal E(w)$ 必趋无穷。在两侧 Coulomb 界下更须 $\mathcal E(w)\ge c\log\log\log R$ 于全部符合固定下降的充分大尺度。[近根接通与两种远端配对](current-ergodic-intersection.md) · [常数倍 Coulomb 界的实际避让率 (5)](native-ray-recurrence.md)

在有限自由图作证明。置 $J_e=\beta_c-sw_e$，$0\le s\le1$，其余边不动，逐边置 $\widetilde J_e=J_e^2/\beta_c$。对固定两对端点 $xu,yv$ 及任一两电流事件 $A$，按 $\prod_e(J_e/\beta_c)^{n_1(e)+n_2(e)}$ 改变两份未归一电流权重并用 Cauchy–Schwarz，有

$$
 \begin{aligned}
 &G_J(x,u)G_J(y,v)P_J^{xu,yv}(A)\\
 &\quad\le \frac{Z(\beta_c)Z(\widetilde J)}{Z(J)^2}
 \sqrt{G_c(x,u)G_c(y,v)G_{\widetilde J}(x,u)G_{\widetilde J}(y,v)}\,
          \sqrt{P_c^{xu,yv}(A)} . \tag{23}
 \end{aligned}
$$

$Z$ 是零场自旋配分，所有耦合非负。即使端点被完全隔开，左边可按未归一有源电流质量解释。GKS 给 $G_{\widetilde J}\le G_c$。记 $M_e=(\beta_c+\widetilde J_e)/2$，则 $M_e-J_e=s^2w_e^2/(2\beta_c)$。因每键能量绝对值至多一，$2\log[Z(M)/Z(J)]\le\beta_c^{-1}\sum w_e^2$。从 $\widetilde J$ 到 $\beta_c$ 的整条线段上，$\log Z$ 的二阶方向导数由 Lebowitz 及 GKS 上盖为 $4\sum w_e w_{e'}L(e,e')$。取中点二阶差，即得 (23) 的配分比至多 $e^{C\mathcal E(w)}$。固定 $R$ 耗尽时，右侧 $A$ 若取两流的全局避让，其带两磁腿的质量和临界换源等价，可以直接按二点与四点矩传极限。

取 $A$ 为避让。在 $-\partial_s\mu_J(V^2)$ 的每条键上，热协方差是两种跨组配对的真实避让质量之和。因降温区与 $f$ 正距，(23) 给每键归一化读数以 $C_f q(R)e^{C\mathcal E}\sqrt{p_R}$ 上界。又因 $D$ 有界，MMS 与正则变化在 $RD$ 内给全部 $G_c(a-c)\ge c_Dq(R)$，故 $q(R)\sum w_e\le C_D\sqrt{\mathcal E(w)}$。积分得 (22)。例如在正振幅分支，在宏观体盒中以网距 $\asymp R^{1/3}$ 选 $\asymp R^2$ 条平行键，各降 $R^{-1}$，则 $\sum w_e^2\asymp1$、$\sum w_e\asymp R$，而 $\mathcal E(w)=O(1)$。后式按此网格的 $j$ 层求和，每枚键的其余平方核之和至多 $C\sum_{j\le CR^{2/3}}j^2/(jR^{1/3})^2=O(1)$。式 (22) 使这一稀疏热扰动的远端磁化效应仍趋零。[已有按最大键强度控制的热窗](thermal-operator-weight.md)

## 保持逐键强度，独立重取方向

每个 Haar 指标选择一个异号坐标。仅在该方向的有向键上沿每条格线对它的格磁源求一维部分和，过盒另一面时恰归零。由求和分部，这给出支撑在同一盒内的原函数，写成 $X_i=\sum_e u_{ie}\nabla_e\sigma$，其中 $\nabla_e\sigma=\sigma_x-\sigma_y$。取 $Y=\sqrt{2t}Y_D=\sum_e u_e\nabla_e\sigma$，其中 $u_e=\sqrt{2t}\sum_i\epsilon_i u_{ie}$。双侧正 Coulomb 分支中，边长 $s$ 的单格磁源绝对值为 $O((Rs^{3/2})^{-1})$，所以每层的原函数至多 $C/(R\sqrt s)$。每条边每层至多有七项，求二幂和得

$$
 \max_e|u_e|\le C_t/(R\sqrt r),\qquad
 \sum_e u_e^2\le C_t R/r,\qquad
 \sum_e u_e^4\le C_t/(Rr^2). \tag{24}
$$

现在固定任意一份 $u$，保留 $a_e=|u_e|$，只将各有向键的符号独立重取为 $\eta_e=\pm1$，记 $Y'=\sum_e\eta_e a_e\nabla_e\sigma$。对这些独立符号有

$$
 \log\mu_c e^{Y'}-\tfrac12\mu_c((Y')^2)\to0,
 \qquad \frac{\mu_c[J(V_R)e^{Y'}]}{\mu_c e^{Y'}}-\mu_c[J(V_R)]\to0
            \qquad\text{于符号概率中}. \tag{25}
$$

第二式适用于任一组固定磁化的有界可测函数 $J$，也适于一、二阶矩。全部误差对原 $\epsilon$ 一致。对 $A,B,A\cup B$ 各用一次 (25)，重取方向后的 (17) 左侧趋零。相同的逐边绝对强度因此能分别给出 (17)、(19) 与 (25) 两种原模型读数。

令 $w_e=\tfrac12\log\cosh(2a_e)$。在一份自旋上平均独立符号，恰有

$$
 E_\eta e^{Y'}=\prod_e\cosh(a_e\nabla_e\sigma)
              =\exp\!\left[\sum_e w_e(1-\sigma_x\sigma_y)\right]. \tag{26}
$$

故符号平均后的自旋服从真实冷却 $J_e=\beta_c-w_e$。由 (24)，$w_e\le a_e^2\le C_t/(R^2r)$，$\mathcal E(w)=O_t(r^{-2})$。对任意固定 $p$，$\beta_c-pw_e\ge0$ 于充分大尺度。从临界到此值的整段用 (21) 的 Lebowitz 曲率界，得 $\log\mu_c e^{-p\sum w_e(B_e-g)}=O_p(\mathcal E(w))$，$B_e=\sigma_x\sigma_y$、$g=G_c(e_1)$。故 $J$ 的似然相对 $\mu_c$ 在每个固定 $L^p$ 趋一。

用两份独立 $J$ 自旋 $\sigma,\tau$ 计算 $\mu_c e^{Y'}$ 在符号中的归一二阶矩，(26) 中已计入的两份均值约掉后，只剩

$$
 E_{J\otimes J}\prod_e(1+b_e\nabla_e\sigma\nabla_e\tau),
                   \qquad b_e=\tfrac14\tanh^2(2a_e). \tag{27}
$$

因 $\tanh(a_e\nabla_e\sigma)=\tfrac12\tanh(2a_e)\nabla_e\sigma$，(27) 是精确式。其对数与 $S=\sum b_e\nabla_e\sigma\nabla_e\tau$ 逐配置只差 $O(\sum a_e^4)$。在临界双副本下，条件于 $\tau$，经典全指数 Gaussian domination 给

$$
 E_{c\otimes c} e^{vS}\le\exp(C v^2\sum_e b_e^2) . \tag{28}
$$

这是因为外场为边流 $v b_e\nabla_e\tau$ 的散度，$\langle\nabla^*j,(-\Delta)^{-1}\nabla^*j\rangle\le\sum j_e^2$。由 (24)、(28)，(27) 的乘积在临界双副本下于每个固定 $L^p$ 趋一。前述热似然界将之传至 $J\otimes J$。所以 $\mu_c e^{Y'}/E_\eta\mu_c e^{Y'}\to1$ 于符号 $L^2$。插入有界 $J(V_R)$ 后同样算一次矩与两副本的二次矩，得其归一分子减去 $\mu_c J(V_R)$ 亦在符号 $L^2$ 趋零。固定磁化矩可由较高矩及 (28) 作 Hölder 截断。[经典全指数移位上界，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf)

由 (26) 及热似然估计，$\log E_\eta\mu_c e^{Y'}=(1-g)\sum_e a_e^2+o(1)$，这里 $\sum_e|w_e-a_e^2|=O(\sum a_e^4)$。全梯度的协方差矩阵 $C_\nabla$ 由同一 Gaussian domination 的二阶式满足 $\|C_\nabla\|_{\rm op}\le C$。取对角矩阵 $A_{ee}=a_e$，Schatten Hölder 给 $\|AC_\nabla A\|_{\rm HS}^2\le C\sum a_e^4$。于是 $\mu_c((Y')^2)/2$ 在符号中的方差趋零，而均值恰是 $(1-g)\sum_e a_e^2$，这完成 (25)。

## 时间柱初始曲率的非局部费用

仍在两侧 Coulomb 分支，令 $D$ 为坐标置换对称的立方盒，让固定远磁源 $f\ge0$ 也有此对称性，例如置于空间对角线上另一点的小球中。给定 $0<\alpha<1$，取 $r=2^{\lfloor\alpha\log_2R\rfloor}$，此处只用初始曲率。粗宽 $1/K$ 可预先固定。令 $I_3$ 为第三轴异号的 Haar 指标集合，$Y_3=\sum_{i\in I_3}\epsilon_iX_i$。沿第三轴取原函数，便有 $Y_3=\sum_{e\parallel e_3}u_e\nabla_e\sigma$ 且 (24) 成立。每条时间柱在每个粗时间格段上都有精确零源。对于第三轴键矩阵

$$
 \mathcal K_{ee'}=-\kappa_4(\nabla_e\sigma,\nabla_{e'}\sigma,V,V)
$$

有 $\mathcal K\succeq0$。事实上，Ding–Song–Sun 使 $\operatorname{Var}_{h}V$ 在零外场达最大，因 $V$ 系数非负；沿任意实源的二阶导数即为相应四阶累积量。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

存在 $c_\alpha>0$，使所有充分大的二幂 $R$ 都有

$$
 P_\epsilon\!\left[-\left.\frac{d^2}{ds^2}
      \operatorname{Var}_{sY_3}(V)\right|_{s=0}
        =u^{\mathsf T}\mathcal K u\ge c_\alpha\right]\ge1/12,
 \qquad
 \sum_{e,e'\subset RD,\ e,e'\parallel e_3}|\mathcal K_{ee'}|
     \ge c_\alpha R^2 r . \tag{29}
$$

对全体 Haar 指标，$\sum_i[-\kappa_4(X_i,X_i,V,V)]$ 等于最细与最粗两投影的负累积量之差。最细投影在每个 $r$ 盒对所有自旋对作均匀正平均。其端点距至多 $Cr$，两枚远端均距盒至少 $cR$。径向接通式 (5) 给每项负四阶以 $c_\alpha$ 倍两条跨区真实磁腿乘积的下界，重复近端时该下界也成立。每块投影核的行和为一，求和带 $q(R)$ 的原规范后，全部最细端的负累积量至少为 $c'_{D,f,\alpha}>0$。固定粗端只有有限个固定盒磁化，它们与 $V$ 的对应累积量趋零。这证明了全指标的正下界。[原径向接通的正份额](native-ray-recurrence.md)

由上述半正定性，每个 $-\kappa_4(X_i,X_i,V,V)$ 非负。每枚非平凡 Haar 指标至少在一根轴上异号，且三根轴的总贡献相等，因此 $I_3$ 的和至少占全体的三分之一。令 $K_{ij}=-\kappa_4(X_i,X_j,V,V)$ 限于 $I_3$，仍是半正定矩阵。$\epsilon^{\mathsf T}K\epsilon$ 的均值是 $\operatorname{Tr}K$，二阶矩至多 $3(\operatorname{Tr}K)^2$。Paley–Zygmund 给 (29) 的概率下界，再用 (24) 的最大系数即得绝对和下界。特别地，每个 $\delta>0$ 都有 $R^\delta |RD|^{-1}\sum_{e,e'}|\mathcal K_{ee'}|\to\infty$，取 $1-\alpha<\delta$ 即可。

单条时间键的真实费用很小。因 $(\nabla_e\sigma)^2=2(1-B_e)$，

$$
 \mathcal K_{ee}=2\operatorname{Cov}_c(B_e,V^2)
                +2\mu_c(\nabla_e\sigma\,V)^2
       \le C R^{-1}(p_R+R^{-2}). \tag{30}
$$

第一项用两种跨组配对的避让公式，第二项用正距支撑间的加性梯度 $|G(z+e_3)-G(z)|\le C R^{-2}$ 再作磁化求和。若一组有序键对每条键至多有 $m_R$ 个指定邻居，则由半正定 Cauchy–Schwarz 及 (24)，这些键对的绝对加权费用至多 $C m_R(p_R+R^{-2})/r$。特别地，即使每键计入 $o(r\sqrt{1+\log\log R})$ 个邻居，它们的总费用仍趋零。式 (29) 给只用时间方向的实际检验；若原时间转移可使上述完整绝对行和的平均值有任一正幂的衰减，就会排除非零 Coulomb 振幅。现有单键热响应只给 (30)。

在 (29) 的好符号上，还可将 (24) 的平方和代入 Rayleigh 商，得到 $\|\mathcal K\|_{\rm op}\ge c_\alpha r/R$。所以对每个 $\delta>0$，$R^\delta\|\mathcal K\|_{\rm op}\to\infty$。这免去对矩阵每个绝对值分别估算的要求。

## 时间柱上的有限强度磁源

可使 (9) 的有限强度磁压下界逐条时间柱平衡。用 $P_b^\perp$ 表示横向边长 $b$ 的两维方块常数投影，$P_s^t$ 为时间长度 $s$ 的常数投影，均用格点单位。宏观体盒取与网格对齐的立方体或这种体盒的有限不交并，投影限制在各块内。细端仍为 $P_r^\perp P_r^t$，粗端改为 $P_r^\perp P_{R/K}^t$。其差是正交投影，实基为每个横向 $r$ 方块的归一指标乘一维时间 Haar 小波，时间支撑长度 $s=2r,4r,\ldots,R/K$。同一横向方块中，每条时间柱在每个粗时间段都严格零和。最细 $r$ 立方盒上的常数系数依旧有界，因为各时间祖先相对最细盒的系数至多 $(r/s)^{1/2}$，二幂和收敛。

取上述能使细端融合的 $r_R$。在正则 Coulomb 分支或满足上述平方可积严格记录的高斯候选上，柱带中心化后与固定磁化联合趋于 $-W_D$，并有二阶矩收敛；此处 $W_D$ 总是用该子列的实际候选协方差定义。

设四枚格自旋的宏观位置为 $z_1,\ldots,z_4$。在以下开集上，除以 $h_R^2$ 的四点矩局部一致趋于候选高斯 Wick 值：对 $v=e_3,e_3+e_1,e_3+e_2$ 中的每个法向，四个数 $v\cdot z_j$ 互不相等。取该开集的一块紧子集，全部间隔至少 $cR$。沿一个 $v$ 先把某一切口右方的**全组**同时平移一格。若左边有 $k$ 枚自旋，用两侧反射正性将未平移的乘积写成正矩阵元 $\int q^n\,dM_{12}(q)$ 的非对角项，测度矩阵半正定，$0\le q\le1$，$n\asymp R$。具体可在切口间隔之中放反射面，将右组沿 $-v$ 平移 $n$ 格以形成右侧观测 $A_2$，左组作反射形成 $A_1$；选 $n$ 使两组完整支撑到面的距离仍 $\ge c'R$。两种原格移位反射给这对观测的矩阵矩表示。两条对角的零阶质量分别是同组及其镜像的 $2k$ 点、$2(4-k)$ 点期望。组内和镜像间所有点两两相距 $\ge c''R$，故 Wick 上界分别为 $Ch_R^k,Ch_R^{4-k}$。于是切口一格差由 $\sup q^n(1-q)\le C/R$ 和矩阵测度的 Cauchy–Schwarz 上盖为 $Ch_R^2/R$。对两条相邻切口分别移位可只移动一枚插入；若需整体平移，用平移不变性。三个 $v$ 构成整数基，因此得到局部全坐标等度连续。固定光滑四磁化的分布收敛识别出唯一的点态极限。这里同一方向的所有投影须留有间隔，反射作用于整组支撑。[坐标与面对角的移位反射矩表示](rotation-spectral-reserve.md) · [双矩阵元构造，式 F5](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/native-energy-spectrum.md)

固定 $K$，记长柱粗端的中心平方为 $U_r=\overline{\|P_r^\perp P_{R/K}^t u_R\|^2}$。再用固定横向网格宽 $1/M$ 将其替为 $U_{R/M}$。有

$$
 \lim_{M\to\infty}\limsup_R\mu_c|U_r-U_{R/M}|^2=0. \tag{31}
$$

展开两项方差及交叉协方差，每个投影选一对端点，其两个横坐标在同一指定方块中均匀取样，两个时间则在同一粗时间段中独立均匀取样；各宏观格块按自身三维体积加权。两投影的端点对独立选取。极限时 $r/R\to0$ 的横向方块成为相同横坐标，四个时间仍独立，给定粗时间段后都有有界密度。因此上段三个法向的投影重合事件各为零，哪怕同一对端点的两个横坐标完全相同。

为支付碰撞，选 $1<p<3/2$ 使 $G/h_R$ 在所需窗有 $C(|z|+R^{-1})^{-p}$ 上盖。两对磁化的协方差绝对值由两种跨组 Wick 磁腿的乘积控制。在每种乘积中四个时间各只出现一次。固定各横坐标，分别积分两腿的时间差，每腿的平均值至多为 $C_K(|z_\perp|+R^{-1})^{1-p}$。离散证明只需将时间差的绝对值按格壳求和，零层贡献为 $O_K(R^{-1}(|z_\perp|+R^{-1})^{-p})$。两腿乘积以两平方之和上盖。每一跨组的横向点对独立且各自有有界的两维宏观格密度；当两份首横坐标距离至多 $\epsilon$ 时，另一跨组差也至多 $\epsilon+C(1/M+r/R)$。对该区域的平方费用积分至多 $C_K(\epsilon+C/M+Cr/R+1/R)^{4-2p}$。两个长柱都用宽 $r$ 或都用宽 $R/M$ 的情形相同。

也可在任一固定 $M$ 先取 $R$ 的极限。对上述两腿时间平均的乘积，任取 $b>1$ 足够接近一使 $bp<2$。将 Wick 磁腿各自提高到 $b$ 次，再用相同的时间积分，给全部协方差被积函数以一致 $L^b$ 界，因为 $|z_\perp|^{2-2bp}$ 在两维可积。这就允许在所有三种端点配对上使用前述几乎处处点态极限。各块的均匀格点可与连续均匀点按网格取整耦合，宽度趋零的横向块中两个点取同一极限；固定宽块的边界为零测。于是对固定 $K,M$，(31) 的格点二阶式趋于相同连续高斯二次式的方差。相应算子之差为 $T_D^{1/2}(I-P_{R/M}^\perp)P_{R/K}^tT_D^{1/2}$，其 Hilbert–Schmidt 范数随 $M\to\infty$ 趋零。这证明 (31)。

固定 $K,M$ 的 $U_{R/M}$ 只有有限枚固定测试，故 (31) 将柱粗端的联合分布及二阶矩识别为高斯算子 $T_D^{1/2}P_{R/K}^t T_D^{1/2}$ 的中心二次式。再令 $K\to\infty$ 即得到 $W_D$。柱带中匹配高斯的 $\operatorname{Tr}\Sigma^2$ 由 $\|(I-P_{R/K}^t)T_{D,R}\|_{\rm HS}^2$ 上盖，在迭代极限为零。一枚 $r\times r\times s$ 柱内的正测试方差至多 $C(r/R)^{3-p}$：对半径小于 $r$ 的格点按三维壳求和，较长时距部分按截面面积 $O(r^2)$ 乘 $\sum_{j\ge r}j^{-p}$ 求和，再放回 $R^{p-3}$。全部小波数至多 $C(R/r)^3$，故 $\sum_i\|X_i\|_m^4\le C_m(r/R)^{3-2p}\to0$。两端投影均有逐项非负的核。

由 (11) 的截断正指数和 (12) 的真实二点比较，这些结论给柱源版本的 (9)，即每个固定 $t>0$ 在某些逐时间柱平衡的真实源上仍有 $F_D(t)$ 的完整正下界。若要求符号概率趋一的 (10)，柱粗端的 $\mu_c Q_{\rm coarse}$ 随 $R$ 可能发散，须再付 (13) 中的负指数费用。具体地，$Q=\|P_r^\perp P_{R/K}^t u_R\|^2$ 虽大于固定秩的 $Q^{(M)}=\|P_{R/M}^\perp P_{R/K}^t u_R\|^2$，但中心化的 (31) 对 $\mu_c(Q-Q^{(M)})$ 没有上界。柱源版本的典型磁压及其一般倾斜律 (19) 仍缺 $e^{-t\overline Q}$ 的一致可积估计。

## 固定时间延迟的相反磁源

取 $A$ 为固定二进立方盒，$B=A+Te_3$，$T$ 为固定正二进有理数，使两盒间有正的宏观时间隙。给 $A,B$ 中相同位置的**立方 Haar** 指标使用同一个 $\epsilon_i$，并在 $B$ 中反号。对

$$
 Z_i=X_{A,i}-X_{B,i},\qquad Y_{\rm pair}=Y_A(\epsilon)-Y_B(\epsilon)
$$

所有时间柱在这一固定宏观窗中都精确零和。令 $D=A\cup B$。小固定 $t$ 的典型磁压式 (10) 和宏观倾斜协方差式 (19) 对 $Y_{\rm pair}$ 成立，右边是完整的 $F_D(t)$ 与 $C_t$。两盒的独立磁压读数亦可各按同一组符号取，真实二点归一后仍有 (18) 的正联合余量。在正 Coulomb 振幅分支，该对源的格点系数绝对值至多 $C_t/(Rr^{3/2})$，故沿每条时间柱的有限部分和至多 $C_{A,T,t}r^{-3/2}$，在最后一枚磁源之后恰归零。

关键是同一份自旋上的离时双线性量

$$
 S_{AB}=\sum_i X_{A,i}X_{B,i}=L_r-L_{R/K},\qquad
 L_s=\sum_{b\subset A}\langle u_R,e_b\rangle\langle u_R,e_{b+Te_3}\rangle ,
 \tag{32}
$$

其中 $e_b$ 为 $s$ 盒的归一指标。此处 $b$ 在宏观单位中边长为 $s/R$。有 $\lim_{K\to\infty}\limsup_R\mu_c(S_{AB}^2)=0$。为证此式，展开三项二阶矩。$L_r$ 的每对端点在极限是 $(x,x+Te_3)$，$x$ 在 $A$ 中均匀抽取；粗端则在互为平移的两块中独立均匀抽取端点，块按体积加权。一项二阶矩内两对端点独立选取。任一跨时隙的二点均有 $C h_R$ 上盖。剩下的四点 Wick 上界中含一个 $A$ 内二点与一个 $B$ 内二点的乘积。两者各自端点独立均匀，因 $2p<3$，Cauchy–Schwarz 给全被积函数以统一的略高于一次的矩。每个法向 $e_3,e_3+e_1,e_3+e_2$ 上，一对平移端点的投影相差固定 $T$，不同抽样对的投影重合是零测。所以上节的点态四点结论传入这三项原二阶矩。连续极限正是高斯离时乘积的细、粗近似之差的二阶矩。粗投影随 $K$ 强趋恒等，中心高斯双线性形式的差由 Hilbert–Schmidt 逼近在均方趋零；未中心的均值差也趋零，因为两盒间协方差核连续且有界。这证明了 (32) 的消失。

该离时乘积还可在零附近作**两侧**指数控制。将 $S_{AB}$ 的核逐项取绝对值，以平移至 $A\times B$ 的 $P_r+P_{R/K}$ 及其转置对称化上盖，记所得对称核为 $J$（两方向各取一半系数）。逐幂用格点 Ising 的偶矩配对上界，有

$$
 \mu_c e^{vS_{AB}}\le E_{G_R}\exp(|v|\langle u_R,J u_R\rangle)\le C_{A,B}
                         \qquad (|v|\le v_1). \tag{33}
$$

最后的不等式用匹配格高斯的行列式。$\|T_{D,R}^{1/2}JT_{D,R}^{1/2}\|_{\rm HS}\le C$，因为两个移位投影的算子范数有界，且 $\|T_{D,R}\|_{\rm HS}$ 有共同上界。这里毋须 $J$ 半正定。其线性迹的绝对值也至多 $C_{A,B}$，因为 $J$ 只配对位于两枚正距盒的端点，行和有界。对小固定 $|v|$ 展开有限维行列式，其二阶以上的和由 Hilbert–Schmidt 平方上盖，得到 (33)。

现在 $\sum_i Z_i^2=H_A+H_B-2S_{AB}$，(6)、(32) 识别其中心极限为 $-W_A-W_B=-W_D$。两枚 $W$ 取自同一场。每个 $H$ 的小正指数由 (13) 控制，离时项由 (33) 控制，Hölder 便给所需的略高指数一致可积性。两份独立自旋上的 $\sum_i Z_i(\sigma)Z_i(\tau)$ 在均方趋零：压缩协方差的 Hilbert–Schmidt 范数至多两枚同侧带压缩的范数和及两枚交叉压缩的范数和，后者同样由在 $A\cup B$ 的全带压缩界 (7) 支付。其小指数照 (15)，逐项以两侧的同盒正核及其移位复制上盖，双线性高斯行列式没有线性迹。由 (4) 得 $\sum_i\|Z_i\|_8^4\to0$。所以 (11)–(16) 和带观测插入的 (20) 均适用，得所述典型结论。分别在 $A,B$ 使用 (10)，再用同组符号的并集结论，便得到扣除全部真实二点的 (18)。此构造将时间柱的补偿安排在与首源有固定延迟的另一盒；式 (29) 的短时间柱检验则在单个粗时间段内已有正常数初始曲率。

## 缩短每条时间柱的补偿间距

给定前面的宏观立方盒 $D$，将时间每个宽 $h=1/L$ 的二进区间均分四段。令 $A_L$ 是 $D$ 中全部第一段的并，$B_L=A_L+(h/2)e_3$ 是全部第三段的并，记 $E_L=A_L\cup B_L$；$L$ 足够大使 $D$ 的端面与网格对齐。在 $A_L,B_L$ 上分别放同符号、相反方向的上一节磁源。每个固定 $L$，$A_L$ 是有限个二进盒的并，与其平移的整个 $B_L$ 至少相距 $h/4$。先按 (32)–(33) 取 $R\to\infty$、$K\to\infty$，典型磁压与原远磁化协方差相应为 $F_{E_L}(t)$ 与 $C_{E_L,t}(f,g)$。所有 $L$ 可使用同一小正参数区间：在 (13)、(15)、(33) 中，投影、移位、压缩的算子范数有共同上界，而 $\|T_{E_L,R}\|_{\rm HS}\le\|T_{D,R}\|_{\rm HS}$。正距离决定 (33) 的线性迹上界，可依 $L$；在已固定 $L$ 的尺度极限中它只贡献有限乘数。

最后令 $L\to\infty$。$w_L={\bf1}_{E_L}$ 在 $L^\infty(D)$ 弱星趋于常数 $1/2$。在同一候选高斯场上

$$
 E|W_{E_L}-W_D/2|^2
 =2\iint_{D^2} C(x,y)^2[w_L(x)-1/2][w_L(y)-1/2]dx\,dy\to0 . \tag{34}
$$

将 $L^1$ 核 $C^2$ 用有限和张量积逼近即可。高斯负二次指数于两倍任意固定 $t$ 都由 $\exp(Ct^2\|T_D\|_{\rm HS}^2)$ 上盖，故 $F_{E_L}(t)\to F_D(t/2)$，加上固定高斯磁化的矩作同样截断即得 $C_{E_L,t}(f,g)\to C_{D,t/2}(f,g)$。因此可作缓慢对角选取 $L_R\to\infty$、$K_R/L_R\to\infty$、$r_R K_R/R\to0$；每条时间柱在每个宽 $R/L_R=o(R)$ 的格段内精确零和，对典型符号仍有 (10)、(19) 的正响应，参数改为 $t/2$。若同时对两个分离区域及其并使用同样的时间分段，两区各自的全部磁压也可扣除，(18) 在参数 $t/2$ 处保留。这给只涉及真实时间方向磁源原函数的有限强度检验。
