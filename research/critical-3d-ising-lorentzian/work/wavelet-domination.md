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
