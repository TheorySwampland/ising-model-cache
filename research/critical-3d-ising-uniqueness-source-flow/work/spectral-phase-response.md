# 一条复射线上的原谱相位比较两个实半径

取原磁场协方差的轴 Stieltjes 函数 $S(u)=d+\int(u+y)^{-1}\rho(dy)$。任意预定 $0<\theta<\pi$，读一个实数
$$
 \phi_\theta(x)=-\arg S(e^{x+i\theta}),\qquad 0\le\phi_\theta\le\theta .
$$
这是零场原格谱的有界读数。例如 $\theta=\pi/2$ 时为
$\arctan[(\int u/(y^2+u^2)\,d\rho)/(d+\int y/(y^2+u^2)\,d\rho)]$，其中 $u=e^x$，两个积分的权都非负。亦可用[原实轴谱概率](relative-momentum-profile.md)按 $z=u/(u+y)\in[0,1]$ 直接计算相位，其复读数除以 $S(u)$ 后恰为 $E_u[(1+(e^{i\theta}-1)z)^{-1}]$。以下使用原模型在同一物理半径上的谱，不需要预给临界指数。

## 实轴对数斜率的精确核

设 $g(x)=\log S(e^x)$，则在整个实轴有
$$
 -g'(x)=(K_\theta*\phi_\theta)(x),\qquad
 K_\theta(t)=\frac{\pi}{2\theta^2[\cosh(\pi t/\theta)+1]},\qquad
 \int K_\theta(t)dt=1/\theta.                                          \tag{1}
$$
每个谱积分的核在 $0<\Im z<\theta$ 时都位于辐角 $[-\Im z,0]$ 的凸锥中。因此 $\log S(e^z)$ 在此带内有单值解析支，其负虚部有界，下边界为零，上边界恰为 $\phi_\theta$。用 $w=e^{\pi z/\theta}$ 将带映到上半平面，应用有界调和函数的 Poisson 积分，只有负实边界贡献；端点零及无穷在谐测度下没有质量。换回上沿实坐标，带内高度 $s$ 的积分核为
$$
 \frac{\sin(\pi s/\theta)}{2\theta[\cosh(\pi t/\theta)+\cos(\pi s/\theta)]}.
$$
在 $s=0$ 取向上法向导数得到 $K_\theta$，Cauchy–Riemann 方程给 (1)。核的指数尾允许微分换序。[带域 Poisson 核](https://link.springer.com/article/10.1007/s11785-026-01997-3)

给任意真实半径 $R,S$，$x=-2\log R$、$y=-2\log S$，置 $H_R(b)=S(bR^{-2})/S(R^{-2})$。任意 $A>0,M\ge1$ 有
$$
 \sup_{|\log b|\le A}|\log H_R(b)-\log H_S(b)|
 \le A\left[\theta^{-1}\sup_{|t|\le A+M}|\phi_\theta(x+t)-\phi_\theta(y+t)|+
                  C_\theta e^{-\pi M/\theta}\right].                     \tag{2}
$$
积分 (1) 给出。不相邻的任意两个晚格距适用相同常数。并且对任意 $x_1<x_2$，
$$
 \left|\log\frac{S(e^{x_1})}{S(e^{x_2})}-
                 \frac1\theta\int_{x_1}^{x_2}\phi_\theta(u)du\right|
 \le 2\theta\int |t|K_\theta(t)dt.                                       \tag{3}
$$
把区间积分平移 $t$ 的误差至多 $2|t|\theta$，故右侧与区间长度无关。于是原二点在任意趋长晚区间上的上下增长指数，分别是 $2\phi_\theta(-2t)/\theta$ 在这些对数半径区间上的最小、最大极限均值。若这两个有界实读数的长区间平均严格分开，[两侧幂比较定理](supporting-momentum-tangent.md)给连续统多枚协方差不同的实际切线。

**原协方差沿全实尺度唯一，当且仅当 $\phi_\theta(x)$ 在 $x\to-\infty$ 有极限。** 若有极限 $l$，(1) 给 $g'\to-l/\theta$，比值协方差的动量幂指数为 $p=2l/\theta$。若已有唯一协方差，则 $H_R(b)\to b^{-p/2}$。该比值对复 $b$ 在割平面紧集内构成正规族，因为 $E[(1+(b-1)z)^{-1}]$ 的被积函数在紧集乘 $[0,1]$ 上一致有界。实轴极限按解析性唯一延拓，在 $b=e^{i\theta}$ 取相位即得 $l=p\theta/2$。由原模型长程界 $p\in[3/2,2]$。[相对动量协方差、窗归一化与端点](relative-momentum-profile.md)

## 对有限磁强的同一比较

还可将 (1) 用在一道正源的实际磁强轴上。若 $Y=X_{1/R}(f)$，$f\ge0$ 固定非零，设
$$
 D_Y(u)=\partial_u\log E e^{\sqrt uY}=c_Y+\sum_j\frac{w_j}{1+w_ju},
 \qquad D_Y(0)=EY^2/2>0 .
$$
这是 Lee–Yang 原根表示的 Stieltjes 函数，$c_Y\ge0$ 可含高斯项。对同一源的不同半径 $Y,Y'$，写 $\phi_Y(x)=-\arg D_Y(e^{x+i\theta})$。取 $0<\theta\le\pi/2$，则所有原半径上 $0\le\phi_Y(x)\le C_{f,\theta}\min(1,e^x)$。因为 $w_j\le D_Y(0)\le C_f$，在 $u=e^x\le1/(2C_f)$ 时每一项的相位模长至多 $2C_f u$，其正和亦如此。对每个 $U>0$、$L>1+|\log U|$，所有两尺度的归一化微分响应满足
$$
 \sup_{0<u\le U}\left|\log\frac{D_Y(u)/D_Y(0)}{D_{Y'}(u)/D_{Y'}(0)}\right|
 \le C_{f,U,\theta}\big[e^{-c_\theta L}+
              (L+1+|\log U|)\sup_{|x|\le L}|\phi_Y(x)-\phi_{Y'}(x)|\big].
 \tag{4}
$$
事实上从 $-\infty$ 积分 (1) 到 $\log u$；对输入坐标 $x<-L$ 先用相位的 $e^x$ 衰减，整个积分域上的带域核质量至多 $1/\theta$。对 $x>L$ 用核的指数尾积分。中段的长度至多 $2L$。这也说明 (4) 可取任何 $c_\theta\le\min(1,\pi/\theta)$ 并调整常数。已知 $EY^2$ 后再对 $u$ 作一次普通积分，得正源整个有限磁强区间的压力比较。归一化 $D_Y(0)$ 的误差由共同规范下的协方差另付。全尺度场唯一性因此可在同一角度比较原轴协方差相位、以及稠密正源锥上随磁强的微分响应相位：前者用 (2)，后者用 (4)，随后的极化与矩确定性见[场接口](../input/foundation.md)。还没有从临界律推出这组可观测相位本身的晚尺度振荡上界。

## 两个实半径间必须迁移的磁强响应

取题面原单位方差窗 $Y_R=b_R\sum_i\psi(i/R)\sigma_i$，记 $m_R=b_R\sum_i\psi(i/R)=\|Y_R\|_\infty$，并用 $\phi_R(x)$ 表示上节 $D_{Y_R}$ 的相位。对任意两个有限实半径都有精确的有符号和式
$$
 \frac1\theta\int_{\mathbb R}[\phi_R(x)-\phi_S(x)]\,dx
          =\log(m_S/m_R).                                               \tag{5}
$$
窗有有限格点支撑，全正图样有严格正概率。对固定半径，在 $x\to+\infty$，矩母函数的有限和中磁化取值 $m_R$ 的项占优，下一枚严格不同的磁化与它有正差。沿固定射线 $\Re\sqrt{e^{x+i\theta}}>0$，故 $2\sqrt{e^{x+i\theta}}D_{Y_R}(e^{x+i\theta})\to m_R$，误差为此固定半径上的 $O_R(\exp[-c_R e^{x/2}])$。于是 $\phi_R(x)\to\theta/2$，两半径的相位差在正半轴可积。负半轴绝对可积由上节的统一弱场界。对两份 (1) 作差后在整个实轴积分，核总质量为 $1/\theta$；实磁强端 $D_{Y_R}(0)=1/2$，$2\sqrt u D_{Y_R}(u)\to m_R$，即得 (5)。

此式的主要部分还可在预先有界的**格点外场**前读出。取 $S\ge R$，$L_S=\log(C_0 b_S^{-2})$，其中 $C_0$ 为充分大的固定数，则
$$
 \frac1\theta\int_{0}^{L_S}[\phi_R(x)-\phi_S(x)]\,dx
     =\log(m_S/m_R)+O(1)
     \ \ge\ \tfrac12\log(S/R)-C .                                     \tag{6}
$$
误差统一于两个晚半径。在正实磁强 $tY_R$ 下，单个自旋给定邻点的条件均值为 $\tanh[t b_R\psi(i/R)+\beta_c\sum_{j\sim i}\sigma_j]$。由 $1-\tanh v\le2e^{-2v}$ 及 $z e^{-s z}\le 1/(es)$，有
$$
 0\le1-\frac{E_{tY_R}Y_R}{m_R}
 \le C \frac{\sum_{i:\psi(i/R)>0}\psi(i/R)e^{-2t b_R\psi(i/R)}}{\sum_i\psi(i/R)}
 \le C'/(t b_R).
$$
最后一步用支撑格点数 $O(R^3)$、平顶内格点数 $\gtrsim R^3$。窗径向非增及 $G\ge0$ 给 $b_S\le b_R$，故在 $u=e^{L_S}$，两窗同时满足 $2\sqrt u D_{Y_j}(u)\asymp m_j$。在 $u=1$ 则 $D_{Y_j}(1)\asymp1$，由单位方差与 $w_i\le1/2$。分别对这两个 $D$ 用 (3) 于 $[0,L_S]$，得 (6) 的等式。又 $m_j\asymp (j^3/\chi_j)^{1/2}$，滑动红外界 $\chi_S/\chi_R\le C(S/R)^2$ 给下界。整个所用磁强带在大窗 $S$ 上的各格点实外场 $b_S e^{x/2}\psi(i/S)$ 至多固定常数。

每个有界正磁强 $u$ 和 $0<\theta\le\pi/2$ 上还有 $\phi_R(\log u)\asymp_{u,\theta}d_R$。因为 $-\Im D_{Y_R}(ue^{i\theta})=u\sin\theta\sum_j w_j^2/|1+ue^{i\theta}w_j|^2$，$\sum_j w_j^2=d_R/12$，实部有统一正上下界。因此 (5) 并不强迫固定磁强的缺口漂移。其正向净差可以出现在越来越大的磁强。更精确地，对每个 $\eta>0$，凡 $S\ge R^{1+\eta}$ 且 $R$ 充分大，区间
$$
 \tfrac14\log(S/R)\le x\le L_S
$$
中有至少 $c_{\eta,\theta}\log S$ 的长度满足 $\phi_R(x)-\phi_S(x)\ge c_{\eta,\theta}$。从 (6) 扣去第一段，剩余积分至少 $\theta\log(S/R)/4-O(1)$；$L_S=\log(C_0 b_S^{-2})\le5\log S+C$，而被积项至多 $\theta$，据此分阈值即可。此项在两个指定实半径上支付了真实的相位分离；磁强可随半径增长。原场方差规范的弱极限仍只由固定磁强决定。
