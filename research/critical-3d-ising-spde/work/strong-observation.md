# 任意固定强度的全格点布朗观测

2026-11-30，作者推导。在 $p_*<3/2$ 的严格记录上，若原 Binder 缺口 $D_R\to0$，则全部真实格点观测路径在每个固定强度 $T<\infty$ 都趋近于同协方差高斯输入的路径律，收敛可取总变差及相对熵。给定全阵列的任意固定次磁化矩也趋于一维高斯滤波的预测。这个结论从[小于一的完整局域观测](monotone-noise.md)延伸到任意有限强度，所依据的是物理后验的逐环境协方差控制。另一项定量结果用弱观测的实测误差指定一段趋于无穷的有效时钟。

## 强观测似然的一致可积性

沿用 $X_i=\sqrt{a_i/(Ga)_i}\,\sigma_i$，$Y=p\cdot X$，$p_i=\sqrt{a_i(Ga)_i}$，$\|p\|=1$，$K=\operatorname{Cov}X$，$Kp=p$。严格记录给 $B=\sup_R\operatorname{tr}K^2<\infty$。实际数据为 $O_t=tX+W_t$，$m_t=E(X\mid O_t)$，$H_t=\operatorname{Cov}(X\mid O_t)$。因 $\|X\|^2$ 为常数，所有真实后验都是原 Ising 在实外场中的倾斜。Ding–Song–Sun 与 FKG 给 $0\le(H_t)_{ij}\le K_{ij}$，故逐环境有 $\operatorname{tr}H_t^2\le B$ 且 $\|H_t\|_{\rm op}\le1$。写 $I_t=O_t-\int_0^t m_sds$ 为实际观测创新，则 $dm_t=H_t\,dI_t$。[原格点校准与创新等距](monotone-noise.md)

对固定 $T>0$，以 $L_T$ 表示真实观测路径相对于纯布朗运动的似然。在标准化终点 $y=O_T/\sqrt T$ 的白噪声底测度 $\gamma$ 下，它也是 $N_{0,T}(y)$，其中

$$
 N_{q,T}(y)=E\!\left[Y^q
       \exp\big(\sqrt T\,y\cdot X-T\|X\|^2/2\big)\right],
       \qquad q=0,1,\ldots .
$$

对于 $\delta_T=c/(1+T^2)$ 及充分小的绝对 $c>0$，有与格点个数无关的界

$$
 \|N_{q,T}\|_{L^{1+\delta_T}(\gamma)}
     +\|N^{\rm G}_{q,T}\|_{L^{1+\delta_T}(\gamma)}\le C_{q,T,B},         \tag{1}
$$

其中高斯对照输入为 $X^{\rm G}\sim N(0,K)$，$Y^{\rm G}=p\cdot X^{\rm G}$。为证 (1)，在植入信号的真实观测律 $\mathsf P$ 下有

$$
 \|m_t\|^2=\int_0^t\operatorname{tr}H_s^2\,ds+
                         2\int_0^t m_s^{\mathsf T}H_s\,dI_s .
$$

在 $\|m_t\|^2$ 首次达到 $u$ 或时间 $T$ 时停止。右侧的鞅在此前的括号至多 $4uT$，漂移至多 $BT$。连续鞅指数界给 $u\ge2BT$ 时 $\mathsf P(\sup_{t\le T}\|m_t\|^2\ge u)\le e^{-u/(32T)}$。因此 $Q_T=\int_0^T\|m_t\|^2dt$ 满足 $E_{\mathsf P}e^{c'Q_T/T^2}\le C_B$，取任一固定 $0<c'<1/32$。另一方面

$$
 \log L_T=\int_0^T m_t\cdot dI_t+\tfrac12 Q_T .
$$

Cauchy 与正的指数局部鞅给 $E_{\mathsf P}L_T^\delta\le [E_{\mathsf P} e^{(\delta+2\delta^2)Q_T}]^{1/2}$。同一证明适用于高斯输入，因为其后验协方差为 $C_t=K(I+tK)^{-1}$。最后 $N_{q,T}=L_T E(Y^q\mid O_T)$，在 $\mathsf P$ 下用 Hölder、条件 Jensen 与原磁化的全部一致矩，减小 $c$ 即得 (1)。这里允许 $\delta_T$ 在高强度时变小。

## 观测强度的 Ornstein–Uhlenbeck 延拓

令 $\mathsf S_z$ 为白噪声高斯空间的标准 Ornstein–Uhlenbeck 半群。对实 $s>0$，从已有的标准化观测中保留 $e^{-s}$ 倍再加标准差 $\sqrt{1-e^{-2s}}$ 的独立高斯；给定原信号，结果正是强度 $T_* e^{-2s}$ 的标准化观测。可逆性及带磁矩的同一计算给

$$
        \mathsf S_s N_{q,T_*}=N_{q,T_*e^{-2s}},
        \qquad \mathsf S_s N^{\rm G}_{q,T_*}=N^{\rm G}_{q,T_*e^{-2s}} .
                                                                            \tag{2}
$$

固定任何 $T_*<\infty$ 和 $1<l\le1+\delta_{T_*}$。高斯对称 OU 半群在 $L^l$ 上有与维数无关的全纯压缩扇形。所需的维数一致性也可直接从生成元看出。对复多项式 $f=r e^{i\theta}$，生成元 $A=-\Delta+x\cdot\nabla$ 的配对 $\int(Af)|f|^{l-2}\bar f\,d\gamma$，其实部为 $\int[(l-1)r^{l-2}|\nabla r|^2+r^l|\nabla\theta|^2]d\gamma$，虚部的绝对值至多 $|l-2|/(2\sqrt{l-1})$ 倍实部。零点用平滑正则化。于是当 $|\arg z|$ 足够小时，在该射线上求 $\|\mathsf S_zf\|_l^l$ 的导数得非正；有限 Hermite 多项式稠密，给出扇形内的压缩估计及全纯延拓。[对称压缩半群的解析角定理](https://arxiv.org/abs/1503.02895)

给任意随 $R$ 变化的实测函数 $\|g_R\|_\infty\le1$，定义标量全纯函数

$$
 F_R(z)=\int g_R\,\mathsf S_z(N_{q,T_*}-N^{\rm G}_{q,T_*})\,d\gamma .
$$

(1) 使其在上述开扇形中一致有界，与底空间的维数无关。对使 $T_*e^{-2s}<1$ 的实开区间，(2) 与[弱强度的全似然比较 (4c)](monotone-noise.md)给 $F_R(s)\to0$。Montel 紧性及解析函数的唯一性说明，在每个固定 $s>0$ 均有 $F_R(s)\to0$。现在给定任意目标 $T$，取 $T_*>T$、$s=\tfrac12\log(T_*/T)$；令 $g_R$ 为目标强度两密度差的符号，得到

$$
           \|N_{q,T}-N^{\rm G}_{q,T}\|_{L^1(\gamma)}\longrightarrow0
                \qquad\text{对每个固定 }T<\infty,\ q\ge0.               \tag{3}
$$

这是每个高维阵列上的绝对差积分。$q=0$ 给出全部观测路径的总变差收敛，因为终端标准化读数给定后的布朗桥相同。$q>0$ 时，由 (1) 与 (3) 插值得底密度差在某个 $L^{1+\delta'}$ 中仍趋零。高斯后验磁矩

$$
 g_{q,T}(O_T)=E_G\!\left[
       \left(\frac{p\cdot O_T}{1+T}+\frac{G}{\sqrt{1+T}}\right)^q
                         \right],\qquad G\sim N(0,1),
$$

在白噪声下有所有有限阶矩。因此在 (3) 中分别比较分子与 $g_{q,T}$ 乘分母，再回到真实数据律，有 $\|E(Y^q\mid O_T)-g_{q,T}(O_T)\|_{L^j(\mathsf P)}\to0$ 对每个固定 $1\le j<\infty$ 成立。最后一步使用原信号与布朗纵向读数的高阶矩作插值。

## 全格点磁响应与增长时钟

在每个固定 $T$，(3) 还给相对熵 $H(\mathsf P_{[0,T]}\mid\mathsf Q_{[0,T]})\to0$，$\mathsf Q$ 为同协方差高斯输入的真实观测律。证明中 $\log N^{\rm G}_{0,T}$ 是中心化的高斯二次型加一个常数。均值与方差由 $C_T B$ 上盖，因其中心平方系数是 $T\lambda_j/[2(1+T\lambda_j)]$，常数为 $\tfrac12\sum_j[T\lambda_j/(1+T\lambda_j)-\log(1+T\lambda_j)]$。中心高斯二次型的任意固定阶矩也由其二阶矩控制，这可由独立 $\chi_1^2$ 变量的指数母函数得到。(3) 与 (1) 使两密度的熵积分之差趋零，再与高斯对数密度用 Hölder 配对即得。于是完整格点滤波满足

$$
 E\sup_{t\le T}\|m_t-C_t O_t\|^2+
 E\int_0^T\|H_t-C_t\|_{\rm HS}^2dt\longrightarrow0,\qquad T<\infty .
                                                                            \tag{4}
$$

确实，相对熵为 $\tfrac12\int_0^T e(t)dt$，其中 $e(t)=E\|m_t-C_t O_t\|^2$。而 $\mathcal N_t=(I+tK)(m_t-C_t O_t)$ 是真实鞅，$d\mathcal N_t=(I+tK)(H_t-C_t)dI_t$。在稍大固定终点先用熵，再用此鞅的二阶矩单调性、等距和 Doob 不等式即可。若 $\int_0^T\|H_t-C_t\|_{\rm HS}^2dt$ 在一组原记录上有一致正的均值下界，则原 Binder 缺口有正上极限。这是任意有界强度的三维等时判据。

还可显式指定一个增长强度。固定 $0<t_0<1$，记 $\epsilon_R=e_R(t_0)$，由弱观测定理 $\epsilon_R\to0$。对 $T\ge t_0$，

$$
 e_R(t_0)\ \ge\
 e_R(T)\exp\!\left[-\frac{C_{t_0} B e^T T^3}{e_R(T)}\right],\qquad
 e_R(T)\le\frac{C_{t_0} B e^T T^3+1/e}{\log(1/\epsilon_R)}
                         \quad(0<\epsilon_R<1).                          \tag{5}
$$

给出强度因子的推导。对噪声方差 $s$ 用密度 $p_s=\mathcal L(X+\sqrt{s}G)$、$q_s=N(0,K+sI)$，定义 $w=\nabla\log(p_s/q_s)$、$E(s)=\int|w|^2p_s$、$D(s)=\int\|\nabla w\|_{\rm HS}^2p_s$，这里 $D(s)$ 是相对得分的 Dirichlet 能量。后验均值与得分给 $e(1/s)=s^2E(s)$。加权热流能量计算给

$$
 \frac{E'}E\ge-\frac DE-\frac2s,\qquad
      \left(\frac DE\right)'\le(s^{-2}+s^{-1})\,\frac DE,\qquad
 D(s)\le4B/s^4 .                                                        \tag{6}
$$

第一式用 $\nabla^2\log q_s=-(K+sI)^{-1}$；第二式使用 $\nabla^2\log p_s=-I/s+H_{1/s}/s^2\preceq(s^{-2}-s^{-1})I$ 及加权 Bochner；最后一式是同一真实后验及高斯后验的 Hilbert–Schmidt 界。[观测热流的完整实变量推导](observation-heat.md)

取 $s_0=1/T,\ b_1=1/t_0$，(6) 给 $D(s)/E(s)\le[D(s_0)/E(s_0)](s/s_0)e^{1/s_0-1/s}$。将其从 $s_0$ 到 $b_1$ 代入第一式，并用 $\int_0^{b_1}s e^{-1/s}ds<\infty$ 得 (5) 第一式。若得分能量在起点为零则对应读数已经一致；正起点的下界也排除了积分区间内首次归零。第二式使用 $x\log(1/x)\le1/e$。

因此只要 $e^{T_R}(1+T_R)^5=o(\log(1/\epsilon_R))$，(4) 在整个 $[0,T_R]$ 仍成立；例如取 $T_R=c\log\log(1/\epsilon_R)$，其中 $0<c<1$。这是因为两项至多 $5(1+T_R)^2e_R(T_R)$。全路径相对熵与总变差也趋于零，将 (5) 对 $[t_0,T_R]$ 积分并用原来 $[0,t_0]$ 的结论即可。若 $\epsilon_R=0$，则任意后续有限强度的 $e_R$ 均为零，此时可另选缓慢增长的时钟。这个增长率由弱观测的真实误差指定；尚未证明它已达到[横向三次读数的恢复强度](transverse-channel.md)，也没有得到固定强度下实际等时响应偏离 (4) 的正下界。

对于原硬自旋，上述显式充分时间本身至多是 $\log\log R$ 阶。设 $z=p\cdot O_t=tY+\sqrt t G$，$H_3=z^3-3t(1+t)z$。直接对独立高斯积分得

$$
 E\big[(p\cdot(m_t-C_tO_t))H_3\big]
 =E[(Y-z/(1+t))H_3]=-t^3D_R/(1+t).
$$

固定 $t=t_0$ 时 $EH_3^2\le C_{t_0}$，故 $\epsilon_R\ge c_{t_0}D_R^2$。硬自旋正磁源又有 $D_R\ge c_\varphi\chi_R/R^3$，来自普通磁场均值的硬上界和 Lee–Yang 展开。因此 $\log(1/\epsilon_R)\le C_\varphi\log(2+R)$。这是 (5) 所给保证的时间范围；更强方法能否把实际刚性延长至更大强度，仍属另一个问题。[硬自旋原四点下界](thermal-window.md)
