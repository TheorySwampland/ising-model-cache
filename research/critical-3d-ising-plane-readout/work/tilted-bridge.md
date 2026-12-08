# 从负侧施加磁场测量真实跨窗簇

取方差一的正体窗 $X$ 和镜像 $Y$，记 $c=E[XY]$，$D=3c-E[XY^3]$，$d=3-EY^4$。在普通零场 Edwards–Sokal 图上，$a_C,b_C$ 分别是簇 $C$ 在两只窗内的归一质量。固定 $t>0$，只在负侧加入格点场 $tY$。写 $E_t$ 为所加外场下的期望（仅对图函数取期望时用它的图边际），置
\[
 A_t=\sum_C a_C\tanh(tb_C),\quad U_t=\sum_C b_C\tanh(tb_C),\quad
 B_{t,K}=\sum_{0<b_C\le K/t}a_C b_C,\quad J=\sum_{b_C>0}a_C .
\]
$J$ 计入所有从正窗连到负窗的质量，$A_t$ 则按负窗内实际质量连续加权。下列估计均在每个原宽成立。

## 哪些簇承担带场的跨窗磁化率

给定无色图，各簇的条件符号独立且均值为 $\tanh(t b_C)$。相应图律相对零场普通 FK 律的密度是
\[
    \frac{\prod_C\cosh(t b_C)}{E_0 e^{tY}} .
\]
所以 $E_t[X\mid\omega]=A_t$，$E_t[Y\mid\omega]=U_t$。全协方差公式给出真实单副本跨窗响应
\[
 \frac{d}{dt}E_t X
 =E_t\sum_C a_C b_C\operatorname{sech}^2(t b_C)+L_t,\qquad
 L_t=\operatorname{Cov}_t(A_t,U_t).                                    \tag{1}
\]
在同一张带场图上按各簇正号概率 $(1+\tanh(t b_C))/2$ 独立着色两次，得到 $X^{(1)},Y^{(2)}$，则 $L_t=\operatorname{Cov}_t(X^{(1)},Y^{(2)})$。正场图边际也可从加正鬼点的 FK 图删去鬼键得到，保留物理键的递增函数仍满足 FKG；$A_t,U_t$ 随物理簇合并均递增，故 $L_t\ge0$。

原零场[混合 Lee–Yang 表示 (3)](mirror-regression.md)给
\[
  E_t X=t\sum_i\frac{w_i}{1+\ell_i t^2},\qquad
  w_i,\ell_i\ge0,\quad \sum_iw_i=c,\quad 6\sum_i w_i\ell_i=D .
\]
可先在有限自由盒使用，再对固定格窗及 $t$ 传给无限自由态。于是
\[
 \frac{ct}{1+Dt^2/(6c)}\le E_t X\le ct,
 \qquad c-\tfrac12 Dt^2\le \frac{d}{dt}E_t X\le c.                  \tag{2}
\]
首个下界用 Jensen。导数下界来自 $1-(1-u)/(1+u)^2\le3u$，$u\ge0$；导数的原格表达只涉及固定 $t$ 下的有限磁源矩。对 $K>0$ 置 $\rho(K)=2K/\sinh(2K)$。因 $x\operatorname{sech}^2 x/\tanh x=2x/\sinh(2x)$ 随 $x>0$ 递减，所有 $tb_C>K$ 的簇在 (1) 首项合计至多 $\rho(K)E_t A_t/t\le c\rho(K)$。所以
\[
     E_t B_{t,K}+L_t\ \ge\ (1-\rho(K))c-\tfrac12 Dt^2.              \tag{3}
\]
式 (3) 保留了跨窗两端的原始质量及完整图的重新着色项。若在 $c\ge\delta$ 的宽上 $d\to0$，则因 $D\le d$，对任意 $t=t_R\to\infty$、$t^2d\to0$，左端仍至少为 $(1-\rho(K))c-o(1)$。$p_*=3/2$ 时，原格反泡界和 $\chi_R=R^{3/2+o(1)},\ B_R=\sum_{|x|_\infty\le R}G(x)^2=R^{o(1)}$ 给 $d_R\ge R^{-o(1)}$。因而这种 $t$ 至多为 $R^{o(1)}$，每站的附加磁场仍至多为 $t O((R^3\chi_R)^{-1/2})=R^{-9/4+o(1)}$。[原格反泡与尺度预算](aligned-scale.md) 此时 $B_{t,K}$ 只计负窗质量至多 $K/t\to0$ 的跨窗簇。若这些小簇的总贡献趋零，带场图上两次独立着色所得磁化仍有正常数协方差。反之，在一档固定 $t,K$ 上测得 $(1-\rho(K))c-E_tB_{t,K}-L_t\ge\varepsilon>0$，便有 $D\ge2\varepsilon/t^2$。两档镜像回归立即给原单副本正常数增益。[四源 Hölder 界及两档回归](finite-window-regression.md)

## 在普通零场图中必须出现的质量尾部

将 $A_t$ 直接视作**原零场图**的一项统计。在任意 $s,u>0$ 且 $e^{-s^2/2}+e^{-u^2/2}<1$ 时，
\[
 \Pr_0\!\left\{A_t\ge \frac{ct}{1+Dt^2/(6c)}-s\right\}
 \ge (1-e^{-s^2/2}-e^{-u^2/2})
           \exp[-t^2/2-tu].                                          \tag{4}
\]
令 $\Lambda(t)=\log E_0 e^{tY}$。Ding–Song–Sun 的任意实外场两点协方差上界与正窗权给 $\operatorname{Var}_h X,\operatorname{Var}_h Y\le1$。沿相应窗方向积分，带场律下的居中磁化在两侧均有方差代理一的高斯尾。因为 $A_t=E_t[X\mid\omega]$，条件 Jensen 给相同的居中尾；由 (2)，(4) 的事件在带场律下概率至少为 $1-e^{-s^2/2}$。再限制 $Y\le\Lambda'(t)+u$，至多失去 $e^{-u^2/2}$。联合图色律在这项交集上从带场换回零场，密度下界为 $\exp[\Lambda(t)-t\Lambda'(t)-tu]$。用
\[
   t\Lambda'(t)-\Lambda(t)=\int_0^t x\operatorname{Var}_x Y\,dx
              \le t^2/2
\]
即得 (4)。每个有限格窗只涉及有限多个带质量的簇，联合倾斜也可直接在无限零场 Edwards–Sokal 律上施行。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

特别在 $c\ge\delta$、$d\to0$ 的同一批宽，任取 $t\to\infty$ 且 $t^2d\to0$，令 $s=u=\sqrt t$。原图经 $\tanh(tb_C)$ 加权的跨窗质量至少为 $(c-o(1))t$ 的概率，下界为 $\exp[-(1/2+o(1))t^2]$。这给出了含抵消的原 FK 律的一项独立检验。譬如在无界的宽度列上，若有常数 $0<v<c_*^2$ 满足
\[
   \inf_R c_R\ge c_*>0,\qquad \sup_R E_0\exp[J_R^2/(2v)]<\infty,       \tag{5}
\]
则该列 $\liminf D_R>0$。否则取 $D_R\to0$ 的子列，在 (4) 中选 $t\to\infty$ 且 $D_Rt^2\to0$；$J_R\ge A_t$ 及 (5) 的指数 Markov 上界给出的指数系数至少为 $c_*^2/(2v)>1/2$，与 (4) 矛盾。这个充分条件只测普通图的跨窗质量，不需另估 $L_t$。端点曲率宽已保证 $c_R$ 的正下界，其上的小簇传递份额、带场重新着色协方差与 (5) 的尾尺度仍待从原格几何确定。
