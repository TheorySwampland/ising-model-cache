# 一枚反射磁二点很小时的长区间白噪声比较

取[有限原宽的格面实验](finite-width-plane-prediction.md)中的单窗反射二点 $b_R=E[(\theta Y_R(0))Y_R(0)]>0$，以及题面的原场 $X_{1/S}$，其归一因子记 $b(1/S)$。固定 $0<\delta<1/2$。若 $b=b_R$ 足够小，写 $L=\log(1/b)$，定义
$$
 \mathcal I_R=[R L^{-1+\delta},\ R b^{-1/2+\delta}],
 \qquad \Delta=L^{-2\delta}.
$$
在这个实际区间有
$$
 \sup_{S\in\mathcal I_R}\left|\frac{\chi_S}{\chi_R}-1\right|
                 \le C_\delta\Delta .                                  \tag{1}
$$
任意两区间内半径的每个固定光滑紧支带号源压力相差 $O_{f,\delta}(\Delta)$。还有更强的联合结论。在 $\mathcal I_R$ 中取任意多枚二幂间隔的半径 $S_{j+1}\ge2 S_j$，在各自任意格中心 $x_j$ 取源 $F_j=X_{1/S_j}(f_j(\cdot-x_j/S_j))$，其中 $f_j$ 从固定有限组实光滑紧支窗 $\mathcal F$ 中选。对任意带号剂量 $\sum_j t_j^2\le H^2$，
$$
 \left|\log E e^{\sum_j t_jF_j}
 -\frac1{2\|\psi\|_2^2}
       \left\|\sum_j t_j S_j^{-3/2} f_j((\,\cdot-x_j)/S_j)\right\|_2^2\right|
       \le C_{H,\mathcal F,\delta}\Delta[1+\log(1/\Delta)]^3 .          \tag{2}
$$
比较场是一份相同的连续高斯白噪声，所有窗的实际重叠保留在 $L^2(\mathbb R^3)$ 范数中。原格仅需在起点读一枚二点；若该量是 $R$ 的负幂，上端可比起点大一个正的半径幂。

## 原质量谱中低质量的代价

令 $F(u)=\int (u+\tau)^{-1}\nu(d\tau)$ 为真实轴磁谱，$T_R=F(R^{-2})\asymp\chi_R$。把原测度经 $m=R\sqrt\tau$ 推前并以 $(R^{-2}+\tau)^{-1}/T_R$ 加权，得概率 $\pi_R(dm)$。前稿的连续参照在起点的正窗反射二点为
$$
 b^*=S_R(1)\int (1+m^2)v(m)\,\pi_R(dm),\qquad S_R(1)\asymp1 .
$$
其中 $v$ 见前稿，直接保留 $1\le |k|\le2$ 及 $\varphi$ 的一个正区，给 $(1+m^2)v(m)\ge c e^{-C_0m}$。角向比较在这两窗上的绝对误差为 $C R/T_R+O(R^{-1})$，前稿以 $\chi_R\gtrsim R^{4/3}$ 将它上盖为 $C R^{-1/3}$。这里保留实际分母。三维折叠下界与红外上界 $q(k)=G(ke_1)\le C/(1+k)$ 给 $q(\lceil C_1 R\rceil)\ge c_{C_1} R^{-2}$。两枚固定正窗内各留一小盒，MMS 给 $b_R\ge c R^3 q(\lceil C_1R\rceil)/T_R\ge c R/T_R$。又 $T_R\le C R^2$。所以 $b^*\le C b_R$，且 $L\le C+\log R$，不必给观测 $b_R$ 加格距误差底。[临界折叠下界，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [实际角向误差与格面磁窗](finite-width-plane-prediction.md)

取 $M=c_\delta L$，常数足够小使 $C_0 M\le\delta L$。上式给
$$
                   \pi_R([0,M])\le C_\delta b^{1-\delta}.             \tag{3}
$$
对 $s=S/R$ 有精确公式
$$
 \frac{F(|k|^2/S^2)}{T_R}
   =\int\frac{1+m^2}{m^2+|k|^2/s^2}\pi_R(dm).
$$
在 $m>M$，被积函数减一至多 $C(1+|k|^2/s^2)/M^2$ 的绝对值；在小质量上用 $1+s^2/|k|^2$ 作绝对差上盖。对 $S\in\mathcal I_R$，因此
$$
 \left|\frac{F(|k|^2/S^2)}{T_R}-1\right|
       \le C_\delta\Delta(1+|k|^2+|k|^{-2}).                           \tag{4}
$$
具体地，$s^{-2}\le L^{2-2\delta}$，而 $b^{1-\delta}s^2\le b^\delta$。在小格动量，以 $\widehat G(k/S)$ 取代 $F(|k|^2/S^2)$ 的误差除 $T_R$ 后至多 $C S/(T_R|k|)\le C s b/|k|$。它也受 (4) 上盖。特别地，在三维原动量环带 $\mathcal I_R^{-1}=[1/\sup\mathcal I_R,1/\inf\mathcal I_R]$ 内，沿所有角度都有 $|\widehat G(p)/T_R-1|\le C_\delta\Delta$，只须取 $S=|p|^{-1}, |k|=1$。[原角向 Stieltjes 比较](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md)

## 从动量环带传到全部原源

令 $H_S=\sum_z G(z)e^{-|z|^2/S^2}$，$u_S H_S=\sum_zG(z)(|z|/S)^2e^{-|z|^2/S^2}$。在 (4) 对实际动量密度分别以两个热窗的 Schwartz Fourier 权积分，得到
$$
       H_S/T_R=1+O_\delta(\Delta),\qquad 0\le u_S\le C_\delta\Delta .
                                                                        \tag{5}
$$
常数密度的贡献分别为两枚位置窗在零点的值一和零。Poisson 求和的非主 Fourier 像有任意逆幂误差：$S\ge R L^{-1+\delta}$，小动量奇性在三维可积；元胞内 $|k|\ge cS$ 时密度有红外上盖，测试快速下降。这个论证对任意固定 Schwartz 乘积权的绝对误差积分也给 $O(\Delta)$。对 sharp 的 $\chi_S$，在 $|z|_\infty\le S$ 用 $1-e^{-|z|^2/S^2}\le C (|z|/S)^2e^{-|z|^2/S^2}$，在盒外以同一加权二阶项盖住被删的热尾。故 $|\chi_S-H_S|\le C H_Su_S$。应用到 $S$ 及 $R$ 即为 (1)。

暂用 $F_j^0=(S_j^3 T_R)^{-1/2}\sum_z f_j((z-x_j)/S_j)\sigma_z$。记 $f_{j,*}=S_j^{-3/2}f_j((\,\cdot-x_j)/S_j)$。上段的绝对误差积分用于每枚窗的 $|\widehat f_j|^2$，在原格动量变量下对乘子 $|\widehat G/T_R-1|$ 作 Cauchy–Schwarz，得
$$
   |E F_i^0 F_j^0-\langle f_{i,*},f_{j,*}\rangle|\le C_{\mathcal F}\Delta .
$$
具体地，分别用两枚窗各自的尺度积分其 Fourier 权，二者的积分均为 $O(\Delta)$；格中心平移只给模一相位。常数乘子下，格 Riemann 内积与连续内积的误差为 $O_N(\min(S_i,S_j)^{-N})$，可逐窗用 Poisson 求和的非主像 $L^2$ 小量控制，并用 Plancherel 处理主项。取参考窗 $\psi$ 得 $S_j^3T_R b(1/S_j)^2=\|\psi\|_2^{-2}+O(\Delta)$；恢复题面归一后，以上协方差比较的连续项须除以 $\|\psi\|_2^2$。

对 $i<j$，原窗绝对权协方差及连续白噪声的绝对权内积皆至多 $C2^{-(j-i)/2}$。前者用较小窗的点数、任意平移下较大窗的行和 $C\chi_{C S_j}$ 及滑动磁化率比 $\chi_{S_j}/\chi_{S_i}\le C(S_j/S_i)^2$；后者直接用两窗体积。故任一行的绝对协方差误差和至多 $C\Delta[1+\log(1/\Delta)]$，从而对任何带号 $\ell^2$ 有界剂量，二次型在此精度内一致。[原格的两宽行和与四槽估计](scale-averaged-fourth-response.md)

给所有 $f_j$ 选固定非负光滑紧支包络（容许平移），相应场记作 $G_j$。相邻单元[原模型白噪声四点估计 (5)–(6)](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md)和 (5) 给每个 $-\kappa_4(G_j)\le C\Delta^{3/2}$，因 $S_j^{-1}\ll\sqrt{\Delta}$。四槽 Hölder 将此上盖传给任意四个包络的混合负四阶。又由四点换源的交叉配对上界，对排序 $i\le j\le k\le l$ 有 $B_{ijkl}:=-\kappa_4(G_i,G_j,G_k,G_l)\le C 2^{-(l-i)/2}$。因此
$$
 \sum_{i,j,k,l}|t_it_jt_kt_l|B_{ijkl}
 \le C\Delta^{3/2}[1+\log(1/\Delta)]^3\sum_j|t_j|^4 .
$$
固定跨度 $l-i=n$，其中间两个指标至多 $C(1+n)^2$ 种；对乘积用四次幂的算术平均。对固定槽指标的总重数仍至多 $C(1+n)^2$，包括其位于中间的情形。以此计数对 $\min(C\Delta^{3/2},C 2^{-n/2})$ 分段求和即得。共同包络 $\sum|t_j|G_j$ 的方差由二点行和至多 $C H^2$，其负四阶受上述上盖控制。原格带号 Wick 缺口在每阶均由正包络缺口乘至多 $\binom{2m}{4}(2m-5)!!$ 和包络方差的 $m-2$ 次幂支配。逐阶除以 $(2m)!$ 求和，给真实磁矩母函数与具有其自身方差的高斯母函数的绝对误差至多 $C_{H,\mathcal F}\Delta^{3/2}[1+\log(1/\Delta)]^3$。两者都至少一；取对数并加入二次型误差得 (2)。单窗时去掉求和的对数损失，由 (5) 给开头的任意两宽压力比较。[带号混合 Wick 缺口与级数](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md#signed-sources-covariance-and-the-fixed-window)

## 区间内部的代数精度

更换共同比较常数，可在原宽右侧提高精度。固定质量截断在 $m=1$，置
$$
 C_R^{\rm hi}=T_R\int_{m>1}\frac{1+m^2}{m^2}\pi_R(dm),\qquad
 E(s)=s^{-2}+b_R s^2\quad(s\ge1).
$$
由正窗权在 $[0,1]$ 的下盖，$\pi_R([0,1])\le C b_R$，故 $1-C b_R\le C_R^{\rm hi}/T_R\le2$。对所有 $s\ge1$，
$$
 \left|\frac{F(|k|^2/(sR)^2)-C_R^{\rm hi}}{T_R}\right|
       \le C E(s)(1+|k|^2+|k|^{-2}).
$$
确实，$m>1$ 的被积函数与 $(1+m^2)/m^2$ 之差至多 $2|k|^2/s^2$；低质量谱的全部贡献至多 $C b_R(1+s^2/|k|^2)$。原格的角向误差至多 $C s b_R/|k|$，也由同一右端控制。因此 $E(s)$ 小时，重复 (5) 的两个热窗积分及锐盒比较即得
$$
 |H_{sR}/C_R^{\rm hi}-1|+|\chi_{sR}/C_R^{\rm hi}-1|+u_{sR}
 \le C E(s).                                                         \tag{7}
$$
非主 Fourier 像的任意逆幂误差可由 $S=sR\ge R,\ b_R\ge c/R$ 吸收。特别在一枚由起点读数确定的宽度 $S=R b_R^{-1/4}$，全部固定紧支源的压力与归一白噪声相差 $O_f(\sqrt{b_R})$，而同宽四阶缺口 $d_S\le C b_R^{3/4}$。前稿同宽的对数精度在这枚稍晚的真实宽度上成为代数精度。

更一般地，任取 $0<\alpha\le\beta<1/2$，在整个 $[R b_R^{-\alpha},R b_R^{-\beta}]$ 用 (7) 和同一 $C_R^{\rm hi}$ 代替 (5) 及 $T_R$，则 (2) 的右端可改成
$$
 C_{H,\mathcal F,\alpha,\beta}\,
 b_R^{\min(2\alpha,\,1-2\beta)}[1+\log(1/b_R)]^3 .
$$
仍是在一份原自旋构形中，覆盖这些半径的任意多层带号磁源。如果在每一晚实宽的四阶缺口有 $d_S\ge S^{-o(1)}$，(7) 也迫使 $b_R\ge R^{-o(1)}$：反设 $b_R\le R^{-\zeta}$，用 $b_R\ge c/R$ 有 $S\le C R^{5/4}$，这与 $d_S\le C b_R^{3/4}$ 相冲突。


## 严格分开磁化率的两个增长指数

令 $P_0=\liminf\log\chi_R/\log R$、$P=\limsup\log\chi_R/\log R$。假如存在无界宽列 $b_R\le R^{-\zeta+o(1)}$、$\zeta>0$，则
$$
                       P\ge (1+\zeta/2)P_0.                            \tag{6}
$$
确实，取 (1) 的右端尺度 $S=R b_R^{-1/2+\delta}$。其对数至少 $(1+\zeta(1/2-\delta)-o(1))\log R$，而 $\log\chi_S=\log\chi_R+o(1)$。由两个增长指数定义，再令 $\delta\downarrow0$ 即得。平台本身还给局部长区间的最低增长指数 $p_-=0$；它和 $p_+\ge P_0>0$ 严格分开，由[原轴二点的两侧幂比较](supporting-momentum-tangent.md)给连续统多个协方差互异的场切线。

在前稿的反射预测实验中，若某列由 $q_R=o(\log R)$ 种格面观测达到 $D_{R,q_R}\le R^{-\gamma}$，则可在 (6) 取 $\zeta=\min(\gamma,1/3)/2$，按较小的指数趋近边界。因此只要原格盒磁化率的对数增长指数存在（允许实际相对振幅持续漂移），$b_R\ge R^{-o(1)}$ 在全实宽成立，对所有充分大宽度及任意固定 $\gamma>0$，精度 $R^{-\gamma}$ 均需且只需 $\Theta_\gamma(\log R)$ 种观测。这进一步覆盖 $P=P_0>3/2$ 的情形。[有限格距的增长预算](finite-width-plane-prediction.md)

目前原模型仍允许 $b_R$ 稳定离开零。上式支付的是同一真实观测很小时跨过整个增长区间的源漂移，不预设它沿某列变小。
