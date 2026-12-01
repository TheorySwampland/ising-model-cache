# 一枚受保护球以四次原钟小尾识别四端分量

取无二点接触原子的真实 Gaussian 锚，$C(x)=c|x|^{-p}$、$3/2\le p<3$，$U$ 为同一锚的非零首阶负四点。$\alpha=3-p$，$L=C^{-1}$ 是正倍数的 $(-\Delta)^{\alpha/2}$。$w_e$ 为直径 $e$ 的光滑正概率窗，$\ell_e=\sup_{\operatorname{supp}w_e}Cw_e\asymp e^{-p}$。子列条件仅是
$$
                  k_*=\limsup_{e\downarrow0}
                          U(w_e^4)/\ell_e^3>0 .                       \tag{1}
$$
这包括三绿边 Kac 的候选四点，还容许其它 $U$。原格一钟递推已给该上极限有限。[真正四端的单槽比较及三腿常数 (1)、(10)](one-clock-four-leg-relay.md)

取光滑 $0\le v\le1$ 紧支，在球 $B$ 上等于一；$V=1-v$。四枚固定非零正光滑磁源 $f_i$ 分处互不交的四个球，均与 $\operatorname{supp}v$ 有正距。令 $\mu$ 表以这四个实际磁端的连通权归一后，原两色同一完整分量的宏观占据极限。$U(\mathbf f)>0$ 由原单钟下盖。$\mu(V)$ 先在固定宏观紧窗过原尺度极限，再从内向外耗尽。存在常数 $a,c,C>0$，使充分小的 $\delta>0$ 有
$$
 c\delta^4\ \le\ P_{*,\mathbf f}\{\mu(V)\le\delta,\ \mu(B)\ge a\}
       \ \le\ P_{*,\mathbf f}\{\mu(V)\le\delta\}
       \ \le\ C\delta^4 .                                             \tag{2}
$$
这在同一份原四端记录上确实指定了质量所在的球。对有限多个 $\operatorname{supp}v_b$ 两两不交的球族，使用各自 $V_b=1-v_b$；取 $\delta<\min_b a_b$，(2) 左边的事件就在相同的 $P_{*,\mathbf f}$ 中彼此排斥。常数可依硬磁源及各球的位置。

## 四枚分离原端的上盖

先截 $V_M=V\chi_M\uparrow V$，使它在四枚磁源球上恒为一。记 $U_{TV_M}(\mathbf f)=U(\mathbf f)E_{*,\mathbf f}e^{-T\mu(V_M)}$。取分处原四球的非负光滑包络 $\phi_i\ge f_i$，在其支撑内部严格正。有 $\lambda_i>0$ 使 $L\phi_i\le\lambda_i\phi_i$。事实上取球内处处正的紧光滑 bump。在球边界 $\phi_i=0$ 且稳定跳跃生成元的积分严格负；$L\phi_i$ 连续使整个内侧边带也成立。在更小的紧球上 $\phi_i$ 有正下界，球外 $L\phi_i\le0$。正半群比较或预解恒等式因而给 $C_{TV_M}\phi_i\ge\phi_i/(T+\lambda_i)$。

给 $V_M$ 再加一段真实清除。把实际钟位分成四个不交的源支撑，逐区在原一访的下盖选择对应外槽。对 $\phi=(\phi_i)_i$ 便有
$$
 -\partial_T U_{TV_M}(\phi)\ge
                \sum_{i=1}^4(T+\lambda_i)^{-1}U_{TV_M}(\phi).
$$
原一访在每个位置分别成立；在四个分离区选择不同槽后可求和。固定正紧势的无原子高斯锚已经能把各光滑入腿识别为确定的清除 Green 势。积分并用四根非负磁源的单调性，得到与 $M$ 无关的
$$
 U_{TV_M}(\mathbf f)\le U_{TV_M}(\phi)
       \le U(\phi)\prod_i\frac{\lambda_i}{T+\lambda_i}
       \le C_{\mathbf f}T^{-4}\qquad(T\ge1).                         \tag{3}
$$
[原格一访的指定下盖](connected-current-mass.md) · [无接触锚的清除与积分导数 (4)–(5)](atomless-single-leg-clearing.md#同一四端分量的实际一访给两侧线性界)

## 在软球内留下同一原四端的标记

在 $B$ 的深处取固定小立方 $Q$。对实现 (1) 的 $e$，以间距 $\ell_e^{-1/3}$ 的格网及任意一份基本格胞内的整体平移，将 $N_e\asymp\ell_e$ 枚同形小窗 $w_{e,j}$ 摆在 $Q$。它们互不交，写 $W_e=\ell_e^{-1}\sum_j w_{e,j}$、$u_e=U(w_{e,j}^4)$。磁行和给
$$
   \sup_{\operatorname{supp} W_e} C W_e+
     \sup_i\frac1{\ell_e}\sum_j\sup_{\operatorname{supp}w_{e,j}}
                                      C w_{e,i}\le C_Q .             \tag{4}
$$
自窗贡献有界，其余各距离壳用网格基本胞及 $|x|^{-p}$ 的一次行积分。各项对整体平移一致。

以四根均为 $w_{e,i}$ 的真实连通分量作临时的条件取样。原一访总和及四槽 Hölder 以 $u_e$ 上盖 $U(w_{e,i}^3,w_{e,j})$，再用 (4) 得 $E_{*,i}\mu(W_e)\le C_Q$。另一方面，固定 $M$ 时 $E_{*,i}\mu(V_M)\le C_M/\ell_e$。为见此，$\operatorname{supp}V_M$ 与 $Q$ 隔正距，其中 $Cw_{e,i}$ 有统一上界。一访的余四点可用 $C_M U(w_{e,i}^3,F_M)$ 支付，$F_M$ 是大的光滑紧正包络。$CF_M$ 在全部小窗处有固定正下盖，两次原格单钟比较给
$$
 U(w_{e,i}^3,F_M)\le C_M\ell_e^2 U(w_{e,i},F_M^3)
                                             \le C'_M\ell_e^2 .
$$
后一界只需把三枚宽源包在其一切单位平移的包络中，再共同平均平移以抹平唯一的小窗。除以 $u_e\ge k_*\ell_e^3/2$ 即足。故对每个固定 $T,M$ 可取 $e$ 充分小，使 $T E_{*,i}\mu(V_M)\le1$；真实存活恒等式及 Jensen 给
$$
             U_{TV_M+sW_e}(w_{e,i}^4)\ge c_Q u_e
                              \qquad 0\le s\le1 .                     \tag{5}
$$
常数与 $T,M,i,e$ 无关。

在 $Q$，四个实际硬源的入腿满足 $C_{TV}f_i\asymp_{\mathbf f,Q} T^{-1}$。恒杀稳定 Green 核在分离窗间为 $\asymp T^{-2}$，从恒杀图按局部缺下的 $Tv$ 预解一次，球内 Dirichlet 势有正下界。对应上界由 $\sup_{x\in Q}\int_{\operatorname{supp}v}C(x,y)dy<\infty$。于是借 (4)，取足够小的固定 $s_0>0$、$4s_0\le1$，在全部小窗上有
$$
 C_{TV_M+sW_e}f_i\ge C_{TV+sW_e}f_i
       \ge C_{TV}f_i-s C(W_e C_{TV}f_i)\ge c_{\mathbf f,Q}/T
                              \qquad(0\le s\le4s_0).                  \tag{6}
$$
[软球与分离硬源的稳定 Green 核 (7)](fused-pair-last-clock.md#保留软球时指定一槽的下盖)

在起始暴露 $TV_M$ 之后用 $W_e$ 连续四段，每段长度 $s_0$。第一段要保留真实的首钟损失，后三段依次用指定槽的一访下盖，各次用 (6) 及余四点对清除强度的单调性。每个 $s>0$，总暴露 $TV_M+sW_e\ge sW_e$ 保证现有单腿均方识别适用于所需的 $W_e$ 窗。于是
$$
 \begin{aligned}
  U_{TV_M}(\mathbf f)-U_{TV_M+4s_0W_e}(\mathbf f)
    &\ge (c s_0/T)^4 U_{TV_M+4s_0W_e}(W_e^4)\\
    &\ge (c s_0/T)^4\ell_e^{-4}
                       \sum_{i=1}^{N_e}U_{TV_M+4s_0W_e}(w_{e,i}^4)
     \ \ge\ c' k_*T^{-4}.                                           \tag{7}
 \end{aligned}
$$
第一个左端实际等于 $U(\mathbf f)E_{*,\mathbf f}\{e^{-T\mu(V_M)}[1-e^{-4s_0\mu(W_e)}]\}$。现在独立均匀平移整个基本格胞，逐位置 $E_{\rm 格网} W_e\le C_Q\mathbf1_B$，因为点密度是 $\ell_e$，每窗总质量为 $1/\ell_e$。对给定的同一原 $\mu$，$1-e^{-x}$ 凹，于是随机细窗的响钟率由一枚固定 $B$ 势的响钟率上盖。由 (7) 和 $M\uparrow\infty$ 得
$$
 U(\mathbf f)E_{*,\mathbf f}
   [e^{-T\mu(V)}(1-e^{-C_Q'\mu(B)})]\ge c'k_* T^{-4}.              \tag{8}
$$
小窗仅用于证明 (8)；它可对每个固定 $T,M$ 后取，最后的球、外源和原条件律均固定。对同一份原占据，不同 $M$ 下的指数递减有界，可以直接耗尽。

写 $X=\mu(V)$、$Y=1-e^{-C_Q'\mu(B)}$。由 (3) 有 $Ee^{-TX}\le A T^{-4}$，由 (8) 有 $Ee^{-TX}Y\ge bT^{-4}$。在 $X>L/T$ 的部分，$Ee^{-TX}\mathbf1_{X>L/T}\le e^{-L/2}E e^{-TX/2}\le16Ae^{-L/2}T^{-4}$；在 $Y<\eta$ 的部分至多 $\eta A T^{-4}$。固定大 $L$、小 $\eta$ 后，两笔费用之和至多 $bT^{-4}/2$。另一方面 $P(X\le L/T)\le e^L E e^{-TX}$。取 $T=L/\delta$ 便证 (2)。

此标记在小盒饱和的高核上给不同保护区真正可加的原四端记录。若保护区离硬源增加，(6) 中的常数须付稳定过程的远跳强度；同一固定小岛对距离 $D$ 的局部硬源，其 $T C_{TV}f$ 的界带 $D^{-3-\alpha}$。仅凭 (2) 不能将这笔费用改为 $C(D)\asymp D^{-(3-\alpha)}$，对长返回区间的全中心体积比较仍有这项差距。
