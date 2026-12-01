# 给定宏观磁化和全部盘外自旋以后的切面慢谱

设原临界模型沿 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$ 的正则尺度趋向 Riesz Gaussian 磁场。任意固定大 $M$，同一个时间零原盘内的条件热浴链必须有至少 $cM^2\log M$ 个非平凡慢模式。可以先报告任意有限组固定精度的宏观磁化，再给出盘外的**全部**原自旋。对于任意 $\epsilon>0$，半径取 $A(M,\epsilon)R$，上述结论在概率至少 $1-\epsilon$ 的真实条件环境下成立，每个慢本征值至多 $C(M,\epsilon)R q(R)$。点热浴按每站速率一运行。

宏观报告的形状、精度及数目可依赖 $M,\epsilon$，相应盘半径与常数也可依赖这些选择。取有限报告字母 $y$，给定宏观磁化向量 $X_R$ 后以概率 $\rho_y(X_R)$ 报告 $y$。各 $\rho_y$ 有界且 Lipschitz，满足 $\sum_y\rho_y=1,\ \inf\rho_y>0$。这包括先按固定仪器噪声和分箱测量、再以任意小的正概率独立随机报告的读取。真实条件链在每份外部环境仍有全支撑。全盘 Fisher 本身的下盖见[原自旋盘磁响应](spin-disk-fisher.md)。

## 盘外全部自旋对固定内磁实验的预测

设 $O_{A,R}$ 为零层 $[-AR,AR]^2$ 外的所有自旋。对任意固定有限组位于横向 $[-aR,aR]^2$ 的尖层或体磁源 $X_{j,R}$，假设各源的原系数绝对和至多 $C_j q(R)^{-1/2}$。给任意固定 Lipschitz 函数 $F$，
$$
 \operatorname{Var}\!\big(E[F(X_{1,R},\ldots,X_{m,R})\mid O_{A,R}]\big)
       \le C_F\,\frac{q(\lfloor c(A-a)R\rfloor)}{q(R)}
                        \qquad(A>a+1).
 \tag{1}
$$
各源可在镜子的两侧。先对一个非负线性源 $L=\sum l_u\sigma_u$ 考察任意确定的有限观测集 $O\subseteq O_{A,R}$。真实自旋预测的已解释方差受普通双真空清除碰 $O$ 分量所损失的磁协方差上盖。在 $u,v$ 项，其未归一损失恰为 $G(u,v)\mathbb P^{uv,0}(C_{uv}\cap O\ne\varnothing)$，$C_{uv}$ 是实际有源加真空的完整源分量。由定序清除的有限图公式可取任意确定的观察集；也可将该集时钟的强度升至无穷。[真实后验的清除上盖](volume-mask-prediction.md#随机清除与真实后验) · [有源分量的命中等式](current-occupation-limit.md#对任意固定局部势的准确-laplace-变换)

该分量若碰到 $O$，就要先碰四张横向竖直格面之一。对每张面，完整有源加真空的碰面权至多 $2G(u,\vartheta v)$，其中 $\vartheta$ 为该面反射；重复 $u=v$ 同样成立。两磁端在该面的同侧，故像点二点至多 $Cq(\lfloor c(A-a)R\rfloor)$。对四面求和并使用 $(\sum l_u)^2$ 即得线性结论。先取自由外图极限，最后用递增有限集穷尽 $O_{A,R}$。一般 $F$ 选择每个输入自旋的 Lipschitz 振幅线性包络 $L$，从而 $L+F,L-F$ 都逐点递增，且 $\sum l_u\le C_F q(R)^{-1/2}$。给定有限外部报告后，两个条件期望仍是报告自旋的递增函数。由其边际 FKG，$\operatorname{Var}(E[F\mid O])\le\operatorname{Var}(E[L\mid O])$。[带源的一张镜面和重复根，式 (3a)、(5)](vacuum-arm-volume.md)

例如固定有限个有界连续的内磁读数时，其与全部外部的任何有界测试的相关，在先 $R\to\infty$ 后 $A\to\infty$ 可同时任意压小。对于下文的一、二次读数乘 $\rho_y$，先在大固定区间截断，余项由真实磁源的一致高阶矩支付。式 (1) 的费用依赖这些截断，仍允许先固定形状与精度。

## 逐环境的条件 Gram

取[跨切面的近锥发送](null-mass-memory.md)上的时间反射实得分 $s_i=i(u_i^--u_i^+)/2$。几何层和稀疏中心给 $n_0\asymp M^2\log M$ 枚向量的 Gram 有统一正上下界；单标号的正下盖来自 $\int z^{-b}(\Im\widehat h(z))^2dz>0$。投向全部宏观零层磁场的一粒子空间 $P_0$ 损失的总迹至多 $CM^2$，由单纤维 Bessel 界求和。故 $(1-P_0)s_i$ 张成的实空间中可选 $n\ge c M^2\log M$ 个正交单位向量 $v_1,\ldots,v_n$，都与任何宏观零层磁化正交。[实得分和原二点](spin-disk-fisher.md#原自旋读数的精确切向) · [近锥纤维的 Bessel 费用](null-mass-memory.md#少数磁层所漏的质量方向)

对每个 $v_i$，以真实未来有限线性欧氏磁源 $F_{i,R}$ 的整层预测 $h_{i,R}=E[F_{i,R}\mid\sigma_\Pi]$ 任意精确地逼近其一粒子向量。空间和时间支撑可先选成有限宏观窗。稠密性来自正能量上的 Laplace 唯一性，再用光滑空间函数逼近。可从 $F_{i,R}$ 中扣去所报告的有限个零层磁化的线性组合，使其 Gaussian 极限与这些磁化的协方差严格为零。选其线性独立基、在极限 Gram 上正交投影，因 $v_i\perp\operatorname{Ran}P_0$，不会增加 Hilbert 空间逼近误差。[真实热源对反射实空间的逼近](spin-cut-readout.md#原切面的正向量)

若 $\mathcal G=\sigma(O_{A,R},y)$，两半原模型的条件独立给
$$
 E[h_{i,R}\mid\mathcal G]=E[F_{i,R}\mid\mathcal G],\qquad
 E[h_{i,R}h_{j,R}\mid\mathcal G]
         =E[F_{i,R}\,\vartheta F_{j,R}\mid\mathcal G].
 \tag{2}
$$
零层项由两半共享，不改变恒等式。对每种 $y$，右侧由给定 $O_{A,R}$ 后的相应内磁读数乘 $\rho_y(X_R)$ 的条件期望，除以 $E[\rho_y(X_R)\mid O_{A,R}]$ 给出；分母有固定正下界。(1) 和截断使这里每项接近其无外部条件的值。在 Gaussian 极限中，$F_i,\vartheta F_j$ 均独立于所报告的全部宏观磁化，并且两者的交叉矩正是相应 $h_i,h_j$ 的一粒子内积。于是对任给精度，先作足够好的 $v_i$ 逼近，再选有限 $A$ 足够大，所有条件一矩接近零、二矩矩阵接近 $I_n$，以大于 $1-\epsilon/3$ 的概率成立于所有充分大的 $R$。这里 $n$ 在取这三个精度时有限。

取固定足够大的 $K=K(M,\epsilon)$，在原切面将 $h_{i,R}$ 用 $u_{i,R}=\chi(RH)h_{i,R}$ 替换，$0\le\chi\le1$ 连续、在 $[0,K/2]$ 为一、在 $K$ 外为零。近似的有限多个真实磁热行的谱 Gram 收敛，故可使 $\limsup_R\|u_{i,R}-h_{i,R}\|_2$ 任意小。各条件均值和协方差的变更在环境平均 $L^1$ 中也任意小，来自 $L^2$ 压缩和 Cauchy–Schwarz。调节上述精度，可保证在概率至少 $1-2\epsilon/3$ 的环境中，
$$
        \big(\operatorname{Cov}(u_{i,R},u_{j,R}\mid\mathcal G)\big)_{i,j}
                                      \succeq \tfrac12 I_n .
 \tag{3}
$$
这一步区分了逐环境的独立慢方向与只在混合环境上正交的函数。

## 条件单点转移的能量

给定 $\omega=(O_{A,R},y)$，以 $\pi_\omega$ 记有限盘 $D=[-AR,AR]^2\cap\Pi$ 的真实条件律。用
$$
  \mathcal E_\omega(v)=\sum_{x\in D}
     E_{\pi_\omega}\operatorname{Var}_{\pi_\omega}(v\mid\sigma_{D\setminus x})
$$
定义逐站热浴 Dirichlet 形式。对任何真实 $RH\le K$ 的态 $u$ 有
$$
 E_\omega\mathcal E_\omega(u)
  \le \sum_{x\in D} E\operatorname{Var}(u\mid\sigma_{\Pi\setminus x})
  \le C_\beta(e^{2K/R}-1) S_\partial(D)\|u\|_2^2
  \le C_{A,K} Rq(R)\|u\|_2^2.
 \tag{4}
$$
第一步只增加条件 $y$。中项为原半空间单键时间转移的 Dirichlet 不等式，$S_\partial(D)$ 是自由表面二点在盘上的最大行和。以全格上盖、常规变化及 $p<2$ 作二维求和给 $S_\partial(D)\le C_A R^2q(R)$。[全部真实低能态的单点翻转预算，式 (20)–(21)](local-magnetic-shear.md#全部洛伦兹低能态的切片扰动费用)

将 (4) 对 $n$ 个向量求和，用 Markov 不等式，在概率至少 $1-\epsilon/3$ 的环境中总费用至多 $C_{A,K,\epsilon} n Rq(R)$。联合 (3)，在相应条件 Hilbert 空间里从各 $u_{i,R}$ 扣去本环境的均值，再以其条件 Gram 的逆平方根正交化，至多使总费用乘二。所得 $n$ 维零均空间中至少 $n/2$ 个方向的全部 Rayleigh 商均不超过 $4C_{A,K,\epsilon}Rq(R)$。由极小极大原理，在同一份真实条件盘上有这么多个非平凡小本征值。因 $Rq(R)\to0$，其局部恢复时间至少是常数乘 $1/[Rq(R)]$。仪器的正概率与原单站有限能使每个剩余单站的两个值都可更新。

若能在这些真实条件环境中上盖此慢谱的计数，低于 $cM^2\log M$ 就能排除相应 Gaussian 分支。当前证明给的是高斯反设迫使的谱重数；保证所有条件矩的 $A(M,\epsilon)$ 还未得到与 $M$ 的统一比例。
