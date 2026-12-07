# 在同一温度区间比较两个原格距

固定 $k=2$ 或 $3$，记 $A=R,kR$，对原均匀无限体积自由模型令 $Y_A(f)=b(1/A)\sum_x f(x/A)\sigma_x$。即使改变温度，$b(1/A)$ 始终是该尺度的临界窗归一化。下文给出同时适用于两尺度的热区间，区间两端之外的累积比较误差可统一控制。记 $H_R=\chi_R$、$B_R=\sum_{|x|_\infty\le R}G_c(x)^2$、$D_A=3-\mathbb E_cY_A(\psi)^4$。

两条路径都可以从零耦合起步，在同一温度 $\beta$ 终止。在[公共细图表示](decorated-bridge.md)中，细端的每条边取 $\beta$，粗端的链边取 $\operatorname{arctanh}((\tanh\beta)^{1/k})$，其余边取零。每个 $\beta$ 上的粗锚点精确服从原模型的 $\beta$ 律。下文直接对锚点源和细格源在各自原格上计算，两个观察尺度使用同一 $\beta$。零温差对应临界端点。

## 距离临界点较远的一端

写 $X(\beta)=\sum_xG_\beta(x)$，令 $t(s)$ 为亚临界磁化率等于 $s$ 时的 $\beta_c-\beta$。对 $s>1$，[三段泡图估计和 AF 微分不等式](thermal-bubble.md) 实际给出一个绝对常数 $C$ 使
\[
 t(s)\le C\left(\frac{B_R}{s}+\frac{H_R^{3/2}}{R^3\sqrt s}\right). \tag{1}
\]
为看清常数与 $s/H_R$ 无关，若中间积分变量 $X\le H_R$，直接在 $R$ 切开平方和，内段至多 $B_R$，外段至多 $C H_R X/R^3\le C H_R^{3/2}\sqrt X/R^3$。$X\ge H_R$ 时用原稿的 $R\sqrt{X/H_R}$ 分割。从 $s$ 到无穷积分即得 (1)。由 $H_R^2/R^3\le C B_R$，当 $t\ge T B_R/H_R$ 且 $T$ 大于绝对常数时，有
\[
 X(\beta_c-t)\le C B_R/t\le C H_R/T . \tag{2}
\]
这是先用 (1) 在 $s=H_R$ 处定位，再对 $s\le H_R$ 使用同一式。对充分大的 $R$，$B_R/H_R\to0$，由 $B_R\lesssim\sqrt{H_R}$ 即得。对 $A=R,kR$，位移 Cauchy–Schwarz 给出 $\mathbb E_\beta Y_A(h)^2\le C_h X(\beta)/H_A$，$H_A\ge H_R$。故 (2) 所涵盖的整个亚临界端上，任意有限个有固定非负紧支包络的源，其 $2n$ 阶归一化混合矩和累积量绝对值都至多 $C_{n,h}T^{-n}$，由 Wick 界与矩–累积量展开即得。特征函数与一的差至多 $C/T$。

## 非常靠近临界点的一端

先取正窗 $\psi$，以 $v_A(\beta)=\mathbb E_\beta Y_A(\psi)^2$ 记全空间方差。由临界自由盒筛除及有限盒热导数估计，对 $0\le t\le\beta_c/2$ 有
\[
 0\le1-v_A(\beta_c-t)\le C/L+C_{k,L}\, t\sqrt{R^3 B_R D_A}. \tag{3}
\]
事实上在 $\beta_c$ 用边长约 $LA$ 的自由盒付 $C/L$，在同盒对固定归一化窗积分[热导数 (2)](thermal-bubble.md)。临界时和亚临界时都用自由边界；在亚临界端放回外部只会增加方差。$B_{C_LA}\le C_{k,L}B_R$ 已由平方和的外段估计得到。证明完全在有限盒积分，未使用无限体积在临界点的可微性。

取 $D_*=\max(D_R,D_{kR})>0$。在 $t_-=\epsilon/\sqrt{R^3B_RD_*}$ 以内，(3) 同时控制两个观察尺度，误差至多 $C/L+C_{k,L}\epsilon$。沿均匀耦合路径，对 $|g|\le B\psi$ 用[方差响应界](variance-clock.md)把它传给各尺度全部固定阶混合矩、累积量和固定参数的特征函数。任意紧支有限源族可改用一个在其支撑上等于一的非负光滑窗 $h$ 作包络；对应的 (3) 用 $-\kappa_{4,c}(Y_A(h))$ 替换 $D_A$，常数随 $h$ 改变。全场仍采用同一 $b(1/A)$。

例如令 $O_A(\beta)$ 是原窗的归一化第四矩，$t_+=TB_R/H_R$。只要 $L,T$ 充分大、$\epsilon$ 充分小，所有充分大 $R$ 都有 $t_-<t_+$：由[热下界 (1)](thermal-bubble.md) 即知 $t_-/t_+\le C\epsilon/T$。在真正共同的温差区间 $[t_-,t_+]$ 上比较端点增量，得到
\[
 \left|\big[O_{kR}(\beta_c)-O_R(\beta_c)\big]
 -\left[\{O_{kR}(\beta_c-t_-)-O_{kR}(\beta_c-t_+)\}
       -\{O_R(\beta_c-t_-)-O_R(\beta_c-t_+)\}\right]\right|
 \le C/T^2+C/L+C_{k,L}\epsilon . \tag{4}
\]
对于固定 $2n$ 阶矩或累积量，远端误差相应为 $C_n T^{-n}$。误差预算的次序是先固定 $T,L$，再取 $\epsilon$。临界端附近的宽度会随真实缺口改变，泡图控制的另一端宽度对两格距相同。式 (4) 将剩余差定位在同一原模型的亚临界区间内；仍要控制该区间里两种空间尺度的热响应之差，并在整段对数格距上控制累计漂移。固定倍数的相邻增量趋零本身也容许缓慢漂移。
