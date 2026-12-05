# 积掉一枚真叶的相对熵由配分差支付

给两个有限零场铁磁 Ising 图，取中心自旋 $\tau$、叶自旋 $\sigma$，其未耦合律独立。用任意非负矩阵 $B$ 连两层，作用为 $t\,\sigma^{\mathsf T}B\tau$，$t\ge0$。记 $G$ 为未耦合叶层的真实两点矩阵，$Z(t\mid\tau)=E_\sigma e^{t\sigma^{\mathsf T}B\tau}$。真实中心边际 $\rho_t$ 相对中心原律 $\mu$ 的密度为 $Z(t\mid\tau)/Z_I$。另在同一中心原格上加确定的正键，使 $\widehat\rho_t$ 相对 $\mu$ 的密度为 $\exp[\tfrac12t^2 Q(\tau)]/Z_Q$，$Q(\tau)=\tau^{\mathsf T}B^{\mathsf T}G B\tau$。矩阵的对角只贡献配分常数。则有不含体积因子、也无需小 $t$ 的有限图不等式
$$
       0\le D(\rho_t\Vert\widehat\rho_t)\le \log Z_Q-\log Z_I.       \tag{1}
$$
这使一次真实积分的**全层微观律**和有效正键可只用同一剂量的真空压强作比较。

给完整的 $\tau$，令 $m_x(s\mid\tau)=\langle\sigma_x\rangle_{sB\tau}$、$\ell_x(s\mid\tau)=s(GB\tau)_x$。两者之差 $D_x=\ell_x-m_x$ 随每一枚 $\tau_i$ 不减，且为奇函数。确实对场 $h_y$，$G_{xy}-\partial_{h_y}m_x=G_{xy}-\operatorname{Cov}_{h}(\sigma_x,\sigma_y)\ge0$ 对任意混号场成立；沿翻动一枚 $\tau_i$ 的连续场插值，各分量增量为非负。真实中心边际 $\rho_t$ 是零场铁磁双层的边际，满足 FKG 且整体翻号对称。故对每个 $0\le s\le t$、每个 $x,i$，$E_{\rho_t}\tau_i D_x(s\mid\tau)\ge0$。将这个量乘 $B_{xi}$ 求和并积分，恰得
$$
 \log Z_Q-\log Z_I-D(\rho_t\Vert\widehat\rho_t)
   =\int_0^t ds\sum_{x,i}B_{xi}\,E_{\rho_t}[\tau_i D_x(s\mid\tau)]
   \ \ge0.                                                            \tag{2}
$$
特别是同一次实际抽样 $\rho_t$ 在整段 $s$ 上都可使用。这个证明没有对每个给定的有号场假定 Gaussian 二次型逐样本上盖真实磁功。[Ding–Song–Sun，任意有号场的截断两点比较](https://arxiv.org/abs/2107.09243)

## 单叶的全部亚极点剂量

回到三维最近邻精确临界自由态，填 $B_{xi}=U^{-1}f(x/r)\mathbf1_{x=i}$，沿[体簇包络 (1)](marginal-vacuum-loop-occupation.md)中的好切核，仍作全高斯反设。沿用[真实临界符号场 (1)](critical-spin-pattern-response.md)的 $N,U,h,\mathcal C_r,T_r,T$、$\lambda=\|T\|$、$\alpha<2$。对**每个固定 $|t|\lambda<1$**，
$$
 \begin{split}
 D(\rho_t\Vert\widehat\rho_t)
       &\le C_{\eta,t,f}\big[d_{C r}^{(3-\alpha)/(3+\alpha)}
                                      +r^{-(3-\alpha)}\big],\\
 \log Z(t\mid\tau)-\tfrac12t^2Q(\tau)&\longrightarrow0
                      \quad\text{于普通临界 }\tau\text{ 概率}.
 \end{split}                                                          \tag{3}
$$
其中 $\eta$ 是固定谱隙。负 $t$ 只须翻一层。全 Gaussian 配分 $Z_*$ 对 $Z_Q,Z_I$ 均有正展开上盖，且 $Z_I\le Z_Q$；取有限自由耗尽后，已有 $\log Z_*-\log Z_I$ 的同阶上盖。Pinsker 将 (1) 变成全层总变差界。第二式还须从真实改键边际回到**普通**中心自旋。写 $v=t^2 E_\mu Q/2$，由三者夹逼及四圈收敛，$e^{-v}Z_Q,e^{-v}Z_I\to m(t)=\det_2(I-t^2T^2)^{-1/2}\in(0,\infty)$。已知 $Q-E_\mu Q$ 的极限是 $\sum_j\lambda_j^2(Z_j^2-1)$，其 $t^2/2$ 的指数均值也是 $m(t)$，故有效密度一致可积且其倒数在 $\mu$ 概率中紧。于是 $\mu,\widehat\rho_t$ 双向连续于此列的趋零概率事件；$\rho_t$ 与 $\widehat\rho_t$ 总变差趋零，亦同。两种归一密度在 $\mu$ 的 $L^1$ 差趋零，再用有效密度的下尾及确定归一比即证 (3)。协方差与压强差都在同一有限格的真实二点上校准。[两层真空的定量差 (4)–(6)](marginal-replica-normalization.md) · [中心真实二次型的分布 (6)](critical-spin-pattern-response.md)

## 条件磁化的均方控制也可只用一叶

在 $\rho_t$ 下，$m_x$ 与 $D_x$ 同为递增奇函数（以下 $t\ge0$）。故 $E_{\rho_t}D_x^2\le E_{\rho_t}\ell_x D_x$。右侧只需实际双层的未截断两点。记 $C_s,\bar C_s$ 为两层的真实及同初始磁核的 Gaussian 协方差，以下格核用 $h$ 归一，格胞体积 $1/N$；两点输运保证 $C_s\le\bar C_s$ 逐项成立。在 Gaussian 参照，给定中心层的叶均值恰为 $\ell_x$。把 $E_{\rho_t}\ell_x^2$ 按正系数用 Gaussian 中心层二点上盖，在混合项中保留真实两点，得
$$
 \frac{E_{\rho_t} D_x^2}{h}
 \ \le\ t\int \mathcal C_r(x,z)\,f_z\,
         (\bar C_t-C_t)_{\tau\sigma}(z,x)\,dz.                        \tag{4}
$$
在这里 $\mathcal C_r(x,z)=G(x,z)/h$ 作格胞积分核。这个上盖也说明需要实际有号场下截断两点的**逐站**最大性，单用对平滑磁窗的无序平均不足以推出平方差。

(4) 在固定有界非负窗 $w(x)$ 上积分为 $o(1)$。在 $|z-x|>\epsilon$ 的部分，原磁腿有一致上盖，非负的混合两点差在固定正包络的双窗中积分趋零。近对角把差上盖成 Gaussian 混合核；其首项只有两条磁腿 $\mathcal C_r f\mathcal C_r$，更高项由三条以上的有界卷积与谱隙一致支付。因此乘回第一腿的近区积分至多为三边圈的近对角部分加一次可积短腿之和，随 $\epsilon\downarrow0$ 趋零。用 (3) 的双向连续性可同时在普通 $\mu$ 与真实 $\rho_t$ 下得
$$
             \frac1{Nh}\sum_x w_x|m_x(t\mid\tau)-\ell_x(t\mid\tau)|^2
                       \longrightarrow0\quad\text{于概率}.           \tag{5}
$$
真实一步有号磁化的全部剖面及局部自相关损的预测因而在整个亚极点有效。这里微观 $\tau$ 若从原律抽，(13) 的随机剖面仍用原磁场；若从改键边际抽，则中心场用相应改变了的两点律。[空间剖面的 Hilbert 空间极限 (12)–(13)](critical-spin-pattern-response.md)

给定 $b\ge0$ 的宏观体窗，写 $Y=Y_\sigma(b)$、$m_b=E[Y\mid\tau]$、$\ell_b=tY_\tau(f\mathcal C_r b)$。同一个 FKG 论证对三量的平滑版也给 $E_{\rho_t}|m_b-\ell_b|^2=o(1)$，两条测试均平滑有界即可，亦可由 (4) 的积分和 Cauchy–Schwarz 得到。真实双层的 $Y-\ell_b$ 在退火律中趋于方差 $V(b)=\lim\operatorname{Var}_0Y$ 的中心 Gaussian；此处用两点输运及平滑四槽输运回零时的 $d_{Cr}\to0$，再用原 Wick 误差，容许系数取负。因此 $Y-m_b$ 有同一无条件极限。与此同时，对每份 $\tau$ 和任意实 $s$，DSS 给
$$
 E[e^{s(Y-m_b)}\mid\tau]\le e^{s^2\operatorname{Var}_0(Y)/2}.         \tag{6}
$$
确实沿 $sb$ 加场的方差逐对上盖为无场，$b$ 非负保证求和后仍成立。Fatou 用真实中心 Gaussian 极限给期望的反向下界，故 (6) 在 $\rho_t$ 的 $L^1$ 中与右端之差趋零。联合正测试和每个窗的正负指数矩再识别条件有限维律与各固定矩。用双向连续性将结论送回普通临界 $\tau$。由此[条件磁窗的位移、方差和高阶矩 (8)–(9)](critical-spin-pattern-response.md)也覆盖全部严格亚极点的单叶。原来的双叶均方计算另给压强密度误差的 $L^2$ 速率，其谱隙仍依二叶星图决定。

这一熵上盖把“原三维磁层能否由另一层的两点核代替”直接放到了完整实格自旋边际中。在任一好切核列及任一严格亚极点，若能以实际测量在总变差上区分这两份微观律，或证明普通临界符号引起的非线性磁功 / 格站均方差保持正数，即与全高斯相矛盾。式 (1)–(2) 本身适用于其它耦合强度，但接近或超过首极点时，精度需靠真实配分差重新支付。
