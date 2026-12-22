# 用真实正外场比较临界磁窗

取三维最近邻零场临界无限体积自由态，$h$ 是直接乘在自旋上的无量纲磁场。记 $H_R=\chi_R$、$B_R=\sum_{|z|_\infty\le R}G(z)^2$、$V_R=\mathbb E M_R^2\asymp R^3H_R$、$Y_R=M_R/\sqrt{V_R}$、$D_R=-\kappa_4(Y_R)$，$M_R=\sum_x\psi(x/R)\sigma_x$。对有限支撑正源 $Z$ 写 $P_Z(t)=\log\mathbb E e^{tZ}$、$m_Z(t)=P_Z'(t)$。$m_c(h)$ 是无限体积均匀场 $h>0$ 的单位点磁化，$p_c(h)$ 是相对零场的单位体积压力。

## 原均匀场的尺度下界

对每个充分大 $R$ 和每个 $h>0$，有
\[
 m_c(h)\ge\frac{c h H_R}{1+C h^2V_R D_R},\qquad
 p_c(h)\ge\frac{c}{R^3D_R}\log(1+c'h^2 V_R D_R).                            \tag{1}
\]
结合[原光滑窗同宽泡图估计 (1)](https://github.com/TheorySwampland/research-atlas-cache/blob/dcf2aad2092154c1f12017b6d33cacfbf773da66/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/window-bubble-bound.md)，充分小的真实正外场满足
\[
 m_c(h)\ge c h^{1/3}[\log\log(1/h)]^{1/3},\qquad
 p_c(h)\ge c h^{4/3}[\log\log(1/h)]^{1/3}.                                  \tag{2}
\]
该泡图输入对整数宽度成立，以下用二次幂宽度已足够。

正源的 Lee–Yang 乘积给出逆零点平方 $b_i\ge0$。对 $Y_R$，$2\sum b_i=1$、$12\sum b_i^2=D_R$。每个有限 $R$ 只有有限多个自旋位置，分布有界，偶整特征函数为指数型，故乘积中没有方差正的高斯因子；也可将一般乘积极限的高斯方差列作 $b=0$ 的加权原子。用权重 $2b_i$ 对 $b\mapsto(1+bt^2)^{-1}$ 作 Jensen 得
\[
 m_{Y_R}(t)=2t\sum_i\frac{b_i}{1+b_i t^2}\ge\frac{t}{1+D_R t^2/6}
 \quad (t\ge0).
\]
令 $t=h\sqrt{V_R}/\|\psi\|_\infty$。实际窗内各点的场为 $h\psi(x/R)/\|\psi\|_\infty\le h$，增加至全格均匀场使所有一点均值增大。于是 $\sqrt{V_R}m_{Y_R}(t)\le (\sum_x\psi(x/R))m_c(h)$；用 $\sum\psi(x/R)\asymp R^3$ 给出 (1) 第一式。对 $h$ 积分即得第二式。局部场可先在大自由图中施加，再穷尽，正外场的均匀磁化取通常的热力学极限。[原窗 Lee–Yang 系数](stationary-fourth.md)

由上述同宽泡图估计，$D_R\le C H_R^2/[R^3(1+\log B_R)]$ 且 $B_R\ge c\log R$。因此 (1) 分母至多 $1+C h^2 H_R^3/(1+\log B_R)$。固定小 $h$，取首个二次幂 $R$ 使 $H_R\ge h^{-2/3}(\log\log(1/h))^{1/3}$。$H_R\uparrow\infty$ 且相邻二次幂之比有界，故两边可比。由 $H_R\le C R^2$，$\log\log R\ge\log\log(1/h)-C$，分母一致有界，得磁化下界。将该界在 $[h/2,h]$ 上积分得压力下界。

若 $\rho=\limsup\log H_R/\log R>3/2$，任取 $3/2<q<\rho$，在 $H_R\ge R^q$ 的无界整数尺度列上，$B_R\ge cH_R^2/R^3$ 给 $1+\log B_R\ge c_q\log R$。令 $h_R=(\log R/H_R^3)^{1/2}$，(1) 给 $m_c(h_R)\ge c_q h_R^{1/3}(\log(1/h_R))^{1/3}$；压力有对应子列下界，由 (1) 或在 $[h_R/2,h_R]$ 用相同步骤积分。另一方面，若已知均匀场上界 $m_c(h)\le C h^{1/\delta}$、$\delta>1$，则在 $h=(V_RD_R)^{-1/2}$ 代回 (1) 得
\[
                       D_R\ge c R^{-3} H_R^{(\delta+1)/(\delta-1)} .           \tag{3}
\]
这个场强确实趋零，因为 $D_R\gtrsim H_R/R^3$。因此在 $H_R\ge cR^{3(\delta-1)/(\delta+1)}$ 的尺度列上，该磁化上界迫使同一原窗保有定值四阶缺口。式 (2) 本身没有给出严格大于三的等温线幂指数。

## 小窗与外层在实磁场中的共同响应

固定 $k>1$，精确分解 $X=M_R/\sqrt{V_{kR}}$、$Z=(M_{kR}-M_R)/\sqrt{V_{kR}}$。径向非增使两枚原格点权重均非负。置 $w=2\operatorname{Cov}_0(X,Z)$，并定义
\[
 A_R(t)=\frac{m_{X+Z}(t)-m_X(t)-m_Z(t)}{t w},\qquad A_R(0)=1 .              \tag{4}
\]
对固定 $k,\psi$，$c\le w\le C$。在实半轴上 $A_R$ 单调不增，值在 $[0,1]$ 内，并随 $t\to\infty$ 趋零。更定量地，在每个实际尺度上，
\[
  1-A_R(t)\asymp_{k,\psi} t^2D_R,\qquad
  \tfrac12t^2 w-[P_{X+Z}(t)-P_X(t)-P_Z(t)]\asymp_{k,\psi} t^4D_R
  \quad(0\le t\le c_{k,\psi}D_R^{-1/4}).                                    \tag{5}
\]
这比较同一格上的小窗与其余光滑权重。两者在过渡带有重叠；(5) 的统一下界正是利用了这个重叠。在 $t=c_{k,\psi}D_R^{-1/4}$ 处，实际实磁压力扣除零场交叉方差后的差有定值下界，包含 $D_R\to0$ 的尺度列。

写 $C_{tX+s t Z}(X,Z)$ 为以所标真实正外场倾斜的截断二点。对先加 $X$ 再加 $Z$ 及相反顺序分别积分，有准确式
\[
 wA_R(t)=\int_0^1[C_{tX+s t Z}(X,Z)+C_{s t X+tZ}(X,Z)]\,ds .               \tag{6}
\]
GKS 使两项非负，GHS 使它们随 $t\ge0$ 单调不增；零点值为 $w$。原源有界，故 (4) 的分子在 $t\to\infty$ 有界。取小开球使 $\psi$ 与 $\psi(\cdot/k)-\psi$ 均有正下界。这种球存在，因为若二者在 $\psi>0$ 上处处无正重叠，反复缩向原点会迫使 $\psi$ 在正支撑内处处等于其原点值，与光滑紧支及非零矛盾。该球直接给 $w\ge c$。对未归一四阶型 $T=-U_4$，上述小球的一枚平移缩窗被 $X,Z$ 两槽权重同时支配（乘回 $\sqrt{V_{kR}}$）。反过来用固定多个该缩窗的整数平移覆盖原 $R$ 窗，[四槽 Hölder](window-holder.md) 给此缩窗的原四阶至少 $cK_R$。因此
\[
 cD_R\le K(X+Z)-K(X)-K(Z)\le C D_R,\qquad K(W)=-\kappa_4(W),                \tag{7}
\]
下界可只取正的 $6T(X,X,Z,Z)$，上界仍由同一平移覆盖。对每枚 $W=X,Z,X+Z$，$b_{W,i}$ 为逆零点平方，$K(W)\le C D_R$。由正实轴的对数导数公式，
\[
 \frac{t\operatorname{Var}W-m_W(t)}{2t^3}=\sum_i\frac{b_{W,i}^2}{1+t^2b_{W,i}}
       =\frac{K(W)}{12}+O(t^2D_R^{3/2}),                                    \tag{8}
\]
最后用 $\max_i b_{W,i}\le\sqrt{K(W)/12}$。将三枚源的 (8) 代入 (4)，用 (7) 选择足够小的统一 $c_{k,\psi}$ 得 (5) 第一式。积分 $w\int_0^t s(1-A_R(s))ds$ 即得第二式。式 (6)、(8) 还表明，对每个 $t>0$，大窗在 (8) 中的实际零点和至少是两枚互相独立的小窗与外层的对应和之和。这个 Stieltjes 变换次序在实半轴全程成立。

## 不重叠格盒的累计变化

取格点立方体 $Q_R=\{0,\ldots,R-1\}^3$，整数 $R$，$S_R=\sum_{x\in Q_R}\sigma_x$。写 $p_R(h)=R^{-3}P_{S_R}(h)$，$M_R^{\rm box}(h)=p_R'(h)$。在 $Q_{kR}$ 中准确平铺 $k^3$ 个 $Q_R$，整数 $k\ge2$。将 (6) 对各个盒分别应用，
\[
 L_{kR}(h)-L_R(h)\ge0\ \text{且随 }h\ge0\text{ 单调不增},\qquad
 L_R(h)=M_R^{\rm box}(h)/h,\quad L_R(0)=R^{-3}\operatorname{Var}S_R.       \tag{9}
\]
具体地，对每盒的磁化比较仅该盒加场及所有盒加场，以参数 $s$ 同时打开其余各盒。除以 $h$ 后的差是该盒与其余盒在正实场中的截断协方差积分。求和除以 $|Q_{kR}|$，由 GKS、GHS 即证。$L_R(h)=2R^{-3}\sum_i b_{S_R,i}/(1+h^2 b_{S_R,i})$ 也是未经平滑的该盒 Lee–Yang 零点测度的实际 Stieltjes 变换。

沿 $R_j=k^j R_0$，任意初始 $j=m$ 和任意 $h>0$ 有
\[
 0\le \sum_{j=m}^\infty [L_{R_{j+1}}(h)-L_{R_j}(h)]
    =m_c(h)/h-L_{R_m}(h)\le\frac{C}{h^2 R_m}.                               \tag{10}
\]
证明先比较压强。固定 $h$，在无限自由态中切断盒边界键，窗内场相对于零场的对数配分函数之差改变至多 $2\beta_c|\partial_E Q_R|$，与 $h$ 无关；可先在更大自由盒证明后穷尽。把自由大盒切成 $Q_R$ 小盒的同一边界估计给 $|p_c(h)-p_R(h)|\le C/R$。又由 (9)，$p_{kR}-p_R$ 及其一阶导数在 $h>0$ 非负，故 $p_R$ 沿几何网格从下方趋于 $p_c$。由 $h>0$ 的均匀场刻画（或凸压强收敛及 Lee–Yang 可微性），$p_R'(h)\to m_c(h)$。对 (9) 的非增差在 $0\le s\le h$ 用下界 $L_{kR}(h)-L_R(h)$ 并乘 $s$ 积分，得 $p_{kR}(h)-p_R(h)\ge\tfrac12 h^2[L_{kR}(h)-L_R(h)]$。逐层求和给 (10)。因此在 $h\downarrow0$ 时也可同时控制某些原格距区间的真实均匀场响应漂移；$h^2R_m\to\infty$ 给变换本身的尾差趋零。在方差归一临界场强 $h\asymp V_R^{-1/2}$，这个面积上界尚不足以选定缩放函数。
