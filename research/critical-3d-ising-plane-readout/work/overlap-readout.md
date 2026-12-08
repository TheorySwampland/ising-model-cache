# 有限精度的副本重叠读数能看见多少跨面磁预测

取零场临界无限自由态的两份独立副本，写 $q_u=\sigma^1_u\sigma^2_u$。两只普通体磁窗 $X,Y$ 互为镜像，各以真实方差归一；窗权非负，且是固定非零紧支光滑形状。两窗位于一条分隔带的两外侧。给出整条格带后两外侧条件独立，左右条件均值 $M_-,M_+$ 分别只依各自边面。单一分隔面也适用。记
\[
 c=E(XY),\quad \chi_R=\sum_{z\in Q_R}G(z),\quad h_R=\chi_R/R^3,\quad J_R=\chi_R^2/R^3,\quad
 B_R=\sum_{z\in Q_R}G(z)^2,\qquad Q_R=[-R,R]^3\cap\mathbb Z^3 .
\]
在分隔带内任意一个边长 $O(R)$ 的盒中作 $m$ 个报告，
\[
 W_j=\sum_{u\in S}w_{ju}q_u,\quad \operatorname{Var}W_j\le1,\qquad
 Z=W+\eta N,\quad N\sim N(0,I_m),\quad\eta>0 .
\]
假定窗数与精度固定。若所有 $w_{ju}\ge0$，允许逐格与逐宽选择全部系数，两个真实后验满足
\[
 \left\|E[M_-^1 M_+^2\mid Z]\right\|_1+
 \left\|E[M_-^1 M_+^1-c\mid Z]\right\|_1
 \ \le C_{m,\eta}\sqrt{J_R/B_R}.
 \tag{1}
\]
同宽的任一固定正平台体磁窗归一四阶缺口 $d_R$ 均满足 $d_R\ge c_0J_R/B_R$，由[原磁窗反泡式 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)得到。因此 (1) 的右侧也可写成 $C\sqrt{d_R}$。即使两边面相隔宏观距离，(1) 使用的仍是各自原边面的预测。把报告放在一般体区时，证明直接给出 (1) 中相应两项用 $X^1Y^2$、$X^1Y^1-c$ 替换的版本。

## 从两个互补域传到固定噪声

先在有限自由盒取 $s=(\sigma^1+\sigma^2)/2$、$d=(\sigma^1-\sigma^2)/2$。给定全重叠，两者分别在 $D=\{q=+\}$ 和补集上服从独立的 $2\beta_c$ 自由 Ising 律。记 $s_X,s_Y$ 为用两只原体窗的同一权重加和，定义
\[
 A(q)=E[s_Xs_Y\mid q]=\sum_{x,y}a_x b_y
 1_{x,y\in D}G^{2\beta_c}_{D}(x,y).
\]
$A$ 递增，$E[d_Xd_Y\mid q]=A(-q)$ 递减，且二者均值为 $c/2$。重叠律满足 FKG；这些互补域及重叠保序性均见[原副本构造](../../critical-3d-ising-spde/work/overlap-relaxation.md)。由副本独立性与整体翻号，
\[
 \operatorname{Cov}(A,q_u)=-\operatorname{Cov}(A(-q),q_u)
 =\tfrac12 E[X\sigma_u]E[Y\sigma_u]\le C h_R .                 \tag{2}
\]
最后一步用窗权上盖 $C/\sqrt{R^3\chi_R}$ 以及任意站到每只窗的二点行和 $O(\chi_R)$。该行和由 MMS 及固定倍径比较得到。

取任意 $|H|\le1$，令 $g(q)=E_N H(W+\eta N)$。翻转站 $u$ 时 $g$ 的半差绝对值至多 $L_u=C\|w_{\cdot u}\|_2/\eta$，来自高斯密度沿单位方向一阶导数的 $L^1$ 范数。于是 $\sum L_uq_u\pm g$ 都递增。对这两式用 FKG，由 (2) 得
\[
 |\operatorname{Cov}(A,H(Z))|+
 |\operatorname{Cov}(A(-q),H(Z))|
 \le C h_R\eta^{-1}\sum_u\|w_{\cdot u}\|_2.                      \tag{3}
\]
在所有 $H$ 上取上确界即控制居中后验的一阶绝对矩。先在有限盒使用 (3)，原旋量与有限报告的联合律及二点均可直接随自由盒耗尽，对有噪声的有界可测 $H$ 可先做高斯卷积。这样进入无限原态无须假定任意既定无限重叠构形的自由律唯一。

给定重叠报告，副本仍可交换。因此两域预测之差是 $E[X^1Y^2\mid Z]$，和是 $E[X^1Y^1\mid Z]$，如由展开 $s_Xs_Y\pm d_Xd_Y$ 可见。报告局限在分隔带时，先给定其两份完整微观带及噪声，再用最近邻条件独立，将右边的 $X,Y$ 替成 $M_-,M_+$。

## 任意非负窗权的体积估计

对盒内非负系数 $w_u$ 置 $W_0=\sum w_u$。用边长 $r+1$ 的小立方分割盒，对各块质量的平方和用 Cauchy–Schwarz，得
\[
 H(r):=\sum_{|u-v|_\infty\le r}w_u w_v
 \ge c (r+1)^3 W_0^2/R^3,\qquad 0\le r\le R .
\]
写 $k(r)=G(0,3r e_1)^2$；MMS 给 $G(u-v)^2\ge k(|u-v|_\infty)$，$k$ 递减。用 Abel 求和，
\[
 \operatorname{Var}\sum_u w_u q_u
 \ge k(R)H(R)+\sum_{r<R}[k(r)-k(r+1)]H(r)
 \ge c\,\frac{W_0^2}{R^3}\sum_{r=0}^R (r+1)^2 k(r)
 \ge c'\,\frac{W_0^2 B_R}{R^3}.                                    \tag{4}
\]
最后一步先以 MMS 上界按壳求和，再把连续三个轴向半径分一组，用轴二点的单调性；原点项单列即可。由方差规范和 $w\ge0$，(3) 中的系数和至多 $\sum_j\sum_u w_{ju}\le C m R^{3/2}/\sqrt{B_R}$。代入即得 (1)。

## 对真正后验的直接均方界

(1) 左端两项也各满足
\[
             E\big|E[V\mid Z]\big|^2\le C_{m,\eta}\sqrt{J_R/B_R},       \tag{5}
\]
其中 $V=X^1Y^2$ 或 $X^1Y^1-c$；在分隔带内仍可用相应边面预测量的乘积。以下直接使用两份真实磁化的四点 Wick 上界。

记 $U(z)=E[V\mid Z=z]$，$p(z)=E\gamma_\eta(z-W)$。由 $EW=0$、$E|W|^2\le m$ 与指数的 Jensen 不等式，有 $p(z)\ge c_{m,\eta}\exp(-|z|^2/(2\eta^2))$。两个窗的磁化次高斯，$E\exp(b|V|)\le C$ 对小固定 $b>0$ 成立。对后验应用 Jensen，以高斯密度的上界控制分子，得到 $\exp(b|U(z)|)\le C_{m,\eta}/p(z)$。因此 $|U(z)|\le C_{m,\eta}(1+|z|^2)$；$g(w)=E_N U(w+\eta N)$ 的每个一阶导数均受 $C_{m,\eta}(1+|w|^2)$ 控制。

取正向量 $v_j=\mathbf1+e_j$（$1\le j\le m$），其张成 $\mathbb R^m$。函数
\[
 T(w)=K_{m,\eta}\sum_j[(v_j\!\cdot w)+(v_j\!\cdot w)^3]
\]
每个方向坐标的偏导均下盖 $K_{m,\eta}c_m(1+|w|^2)$，因所有分量至少一且 $\sum_j(v_j\cdot w)^2\ge c_m|w|^2$。取充分大的固定 $K_{m,\eta}$。各报告的系数非负，故 $T(W)\pm g(W)$ 都是重叠自旋的递增函数。$T$ 为奇函数，重叠律翻号对称；(2) 的同一保序比较给
\[
 EU(Z)^2=E[V g(W)]\le 2\operatorname{Cov}(A,T(W)).
\]
此处对 $V$ 的两种选取分别使用 $A(q)-A(-q)$、$A(q)+A(-q)-c$ 与 $g(W)$ 的配对；$\operatorname{Cov}(-A(-q),T(W))=\operatorname{Cov}(A(q),T(W))$。

任取上式涉及的 $L=v_j\cdot W=\sum l_uq_u$，有 $l_u\ge0$ 且 $\operatorname{Var}L\le C_m$。副本展开和原自旋奇偶性给
\[
 E[A L^3]=\tfrac12\sum_{i,j,k}l_i l_j l_k
  E[X\sigma_i\sigma_j\sigma_k]E[Y\sigma_i\sigma_j\sigma_k].
\]
四点 Wick 上界连同 $E[X\sigma_u],E[Y\sigma_u]\le C\sqrt{h_R}$，将右侧上盖为
\[
 C h_R\sum_{i,j,k}l_i l_j l_k(G_{ij}+G_{ik}+G_{jk})^2
 \le C'h_R(\sum l_i)\operatorname{Var}L .
\]
重复指标也满足同一 Wick 界。一次项由 (2) 上盖 $Ch_R\sum l_i$，而 (4) 给 $\sum l_i\le C_m R^{3/2}/\sqrt{B_R}$。将有限个一次与三次项相加即证 (5)。

## 一只真实盒报告达到相同的一阶量级

可把两窗取为分别集中在高度 $\pm t_0$ 的窄小正乘积窗，其中 $1<t_0<2$，切向中心均为零。固定足够小的 $\varepsilon$，使每只窗支撑在对应中心的 $\varepsilon$ 邻域。原曲率选宽适用于这只固定正窗，故在所选宽上 $c\ge\delta$。把分隔带的两边取在 $\pm t_0R/4$ 取整处，并令 $Q$ 为中心处半径 $\varepsilon R$ 的立方。写 $q_0(n)=G(0,ne_1)$。取整数 $r$ 为两窗点之间的最小 $\ell^\infty$ 距离。由源系数总质量各为 $O(h_R^{-1/2})$，MMS 给 $c\le Cq_0(r)/h_R$。而对 $u\in Q$，$u$ 到任一源站的 $\ell^1$ 距离均小于 $r$。每只源的总质量也至少为 $c'h_R^{-1/2}$，由 MMS 下界，$F_X(u)=E[X\sigma_u]$ 与 $F_Y(u)$ 在 $Q$ 上均至少为 $c''\sqrt{h_R}$。这一步只用了同宽的镜像协方差和两窗距离。

令 $L=\sum_{Q} q_u/(\operatorname{Var}\sum_Q q_u)^{1/2}$。由 (4) 及逐行上界，其分母可比于 $\sqrt{R^3B_R}$。对 $V=X^1Y^2$，副本独立给
\[
      E[VL]=\frac{\sum_{u\in Q}F_X(u)F_Y(u)}
                   {(\operatorname{Var}\sum_Q q_u)^{1/2}}
               \asymp\sqrt{J_R/B_R}.
\]
并且上述三次 Wick 界与 $F_X,F_Y$ 的下界合给 $E[VL^3]\le C E[VL]$。当 $p$ 为奇函数时 $E[V p(L)]=2\operatorname{Cov}(A,p(L))$。因 $z-\sin z$ 以及 $z^3/6-z+\sin z$ 均递增，$L$ 的所有站权非负，FKG 遂给
\[
       0\le E[V(tL-\sin(tL))]\le (t^3/6)E[VL^3] \qquad(t>0).
\]
取一个充分小的固定 $t$。固定噪声报告 $Z=L+\eta N$ 满足
\[
   \|E[M_-^1 M_+^2\mid Z]\|_1\ \ge E[V\sin(tZ)]
    = e^{-\eta^2t^2/2}E[V\sin(tL)]
    \ \ge c_{t,\eta}\sqrt{J_R/B_R}.                                  \tag{6}
\]
因此在这批镜像协方差有下界的原宽上，两条不同副本的边面预测乘积，在容许的固定数目正权重叠报告上取上确界，所得一阶绝对矩与 $\sqrt{J_R/B_R}$ 同阶。一只中央体盒报告和一个有界的正弦函数已达到该量级。相关两窗一直是普通光滑磁窗，中央重叠盒使用可任取的非负报告权；也可用在该盒中有平台的光滑紧支正权作相同计算。

## 可带号的薄层及硬读数

对任意实系数，把两份副本的奇棋盘自旋全部给定；偶棋盘上的自旋在每份副本内条件独立，因六邻有限场，偶点重叠的条件方差至少 $b=1-\tanh^4(6\beta_c)>0$。对换两色后得到
\[
 \operatorname{Var}\sum_u w_uq_u\ge(b/2)\sum_u |w_u|^2.
\]
所以 (3) 的右侧至多 $C\eta^{-1}h_R\sqrt{m|S|}$。若 $S$ 位于盒内任意 $\ell_R$ 张格平面上，上盖为 $C\eta^{-1}\sqrt{m\ell_R J_R/R}$。端点 $p_*=3/2$ 时 $J_R=R^{o(1)}$，故 $m\ell_R\le R^{1-\varepsilon}$ 即给消失，在此处无须先假设高斯化。对于预先选定的 $n$ 个原重叠硬读数，任一 $|H|\le1$ 的单站半差至多一；直接在 (2) 后用 FKG 给同一后验 $L^1$ 量的 $C n h_R$ 上盖。

对于原问题中同一张中心平面的 $M=E[X\mid\sigma_\Pi]$，上述薄层一阶界也达到准确量级。保持 (6) 的窄镜像磁窗，把中央盒换成中心平面的方片。若 $p_*>1$，MMS 的严格上包络使 $\sum_{z\in\Pi}G(z)^2<\infty$。于是方片重叠和的方差可比于 $R^2$，由原点对角线得下界。取该和按自身方差归一为 $L$，同一 $F_X,F_Y$ 界给 $E[X^1Y^2 L]\asymp R h_R$，且三次 Wick 界仍给 $E[X^1Y^2 L^3]\le C E[X^1Y^2 L]$。故上节的固定正弦测试给下盖 $cR h_R$。结合薄层上界，在端点曲率宽，
\[
 \sup_{W}\big\|E[M(\sigma^1_\Pi) M(\sigma^2_\Pi)\mid W+\eta N]\big\|_1
 \asymp_{m,\eta} R h_R=R^{-1/2+o(1)}.                                \tag{7}
\]
上确界取固定数目的报告、单位方差上界、固定 $O(R)$ 的中央窗口，容许带号权；一只非负方片或同位置的光滑正窗达到下界。被预测量自身的平方范数是 $c^2\ge\delta^2$，由两份原副本独立及 $EM^2=c$ 得到。

## 原整面非线性残差的两副本乘积

仍取中心分隔面 $\Pi$，令 $L=P_{\rm lin(\Pi)}X$、$r=M-L$。两份独立副本的同一个 $r$ 分别记为 $r^1,r^2$。在 $p_*=3/2$，对上述固定正乘积源及固定 $m,\eta$，有
\[
 \sup_W\big\|E[r^1r^2\mid W+\eta N]\big\|_1
       \le R^{-1/2+o(1)}.                                                \tag{8}
\]
这里 $W$ 取与 (7) 相同的所有中心面报告，允许任意带号的确定系数。曲率宽上 $\|r^1r^2\|_2=Er^2\ge\delta$，所以这项预测消失发生在真实强度有正下界的残差上。

为处理带号且可在整面延伸的 $L$，写其面系数为 $\lambda_y$。第 $n$ 层自旋向平面的线性回归 Fourier 乘子为 $G_n(k)/G_0(k)\in[0,1]$，见[整面投影及其二次范数](../../critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md)。固定光滑切向窗 $h(y/R)$ 的离散 Fourier 变换在二维频率环面有一致 $L^1$ 范数（Poisson 求和及 $\widehat h$ 快降），$L^2$ 范数为 $O(R)$（Plancherel）。每个切向截面有 $O((R^3\chi_R)^{-1/2})$ 的归一化前因子，仅 $O(R)$ 个高度有贡献。因此
\[
    \|\lambda\|_\infty\le C R/(R^3\chi_R)^{1/2},\qquad
    \|\lambda\|_2\le C R^2/(R^3\chi_R)^{1/2}.                          \tag{9}
\]
取任意 $1<p<3/2$，MMS 与 $p_*$ 定义给 $G(z)\le C_p(1+|z|)^{-p}$。以 $u\in\Pi$ 为中心分开平面近盘与远尾，则
\[
 \sum_{y\in\Pi}|\lambda_y|G(u-y)
 \le C_p\big[\|\lambda\|_\infty R^{2-p}
                +\|\lambda\|_2 R^{1-p}\big]
 \le C_p R^{3/2-p}/\sqrt{\chi_R}.                                     \tag{10}
\]
其中远尾用二维平方和及 Cauchy–Schwarz。端点已有 $\chi_R=R^{3/2+o(1)}$，令固定 $p$ 逼近 $3/2$，得到 (10) 至多为 $R^{-3/4+o(1)}$。这也上盖正源 $X,Y$ 的二点行 $O(\sqrt{h_R})$。

严格应用有限非负源比较时，将平面系数乘二维 Fejér 三角截断 $\prod_{i=1}^2(1-|y_i|/(K+1))_+$。截断保留 (9)、(10)，且在每个固定 $R$ 使线性读数收敛至 $L$ 于原平面方差范数：$\widehat\lambda$ 有界，其 Fejér 平均一致有界并在 Lebesgue 几乎处处趋于原函数。等时平面谱具有可积密度，例如原三维红外上界的谱密度沿法向积分即给绝对连续的等时谱。支配收敛可在这个加权范数使用。

对给定的 $Z=W+\eta N$，先给出两份完整平面及噪声，得到
\[
        E[r^1r^2\mid Z]=E[(X^1-L^1)(Y^2-L^2)\mid Z].
\]
反射保证 $Y$ 的平面最优线性预测仍为同一 $L$。先作有限 Fejér 截断，再把两个带号源各拆为正负两份，用 (2)–(3) 的副本差公式逐对比较；其右侧中的 $h_R$ 可换为每对非负源二点行乘积的共同上界。由 (10) 及正源行界，总费用至多 $R^{-3/2+o(1)}\eta^{-1}\sum_{u\in S}\|w_{\cdot u}\|_2$，常数不依截断。令 $K\to\infty$（两份读数的乘积依 $L^2$ 收敛而在 $L^1$ 收敛），再用 (7) 的棋盘系数估计，得 (8)。对于这个残差乘积，所有一次重叠读数本来就有 $E[r^1r^2 q_u]=(E[r\sigma_u])^2=0$；(8) 控制的是报告后允许使用的所有有界非线性检验。没有相应的同阶下界。

## 三次重叠读数的额外衰减

在 (8) 的同一端点分支，写 $V=r^1r^2$。对相同的报告及每个充分大原宽，有
\[
   \sup_{\deg P\le3,\ E|P(Z)|^2\le1}|E[V P(Z)]|
       \le R^{-3/2+o(1)} .                                             \tag{11}
\]
式 (10) 还控制任意体站 $z$ 的行和：以 $z$ 的切向投影为中心作同一近远分解，使用三维距离至少是投影距离。连同正体磁窗的行和界即得 $f_R:=\sup_z(E[X\sigma_z]+\sum_u|\lambda_u|G(z-u))\le R^{-3/4+o(1)}$。以下各次幂上界表示对每个固定 $\epsilon>0$ 均可损失 $R^\epsilon$。

先取一只 $W=\sum_i w_iq_i$。由于 $E[r\sigma_i]=0$，$E[VW]=0$。偶次项由一份副本整体翻号而消失。对三次有
$$
 E[VW^3]=\sum_{i,j,k}w_iw_jw_k\,\ell_{ijk}^2,\qquad
 \ell_{ijk}=E[r\sigma_i\sigma_j\sigma_k]
           =\kappa_4(X-L,\sigma_i,\sigma_j,\sigma_k).
$$
最后的等号先把条件均值换回 $X$，再由平面正交性消去三个 Wick 配对。若面指标重复，$\ell_{ijk}=0$。对其余指标，[原 Ising 随机电流树图界，式 (1.22)](https://arxiv.org/html/1912.07973v4#S1.E22)给
$$
 |\ell_{ijk}|\le C_p f_R H_{ijk},\qquad
 H_{ijk}=\sum_{z\in\mathbb Z^3}\prod_{a=i,j,k}(1+|z-a|)^{-p}
 \le C_p (1+\operatorname{diam}\{i,j,k\})^{3-3p}.
$$
对有限近似先在线性累积量中应用树图界，再取极限；源点与面指标重合时同一界也由 $\sigma_i^2=1$ 直接得到。证明卷积界时，取 $s=1+\operatorname{diam}\{i,j,k\}$。在三点周围 $O(s)$ 大球内，至少一个最远点对的因子为 $O(s^{-p})$，其余两因子之积的格和由 Cauchy–Schwarz 及 $2p<3$ 压到 $O(s^{3-2p})$。球外逐壳求和用 $3p>3$。

以边长 $s$ 的方片分割平面，直径不超过 $s$ 的三点落在某片的固定倍邻域。该邻域的 $\ell^1$ 权至多为 $Cs$ 乘局部 $\ell^2$ 范数，邻域的重数有界，故 $\sum_{\operatorname{diam}\le s}|w_i w_j w_k|\le Cs^3\|w\|_2^3$。按二幂直径加到 $CR$，得到
$$
 |E[VW^3]|\le C_p f_R^2\|w\|_2^3\,R^{9-6p}\le R^{-3/2+o(1)}.
$$
增加固定噪声后三次项只多出 $3\eta^2 E[VW]=0$。多个报告的混合三次项可将上界应用于有限个固定线性组合后极化得到。最后，给定 $W$ 后，把 $P(W+\eta N)$ 投影到独立噪声的三阶 Hermite 多项式，其范数控制 $P$ 的全部齐三次系数（常数只依 $m,\eta$）。其余系数与 $V$ 的配对均为零，故得 (11)。这里尚未给出整份非多项式回归同样的额外一幂衰减。

这里限制的是以副本乘积为输入的平滑或稀疏报告。原问题中的报告则是单份自旋的体磁化。若 (1) 的左端在曲率宽上有正下界，则上述反泡估计传出 $d_R>c_1$（取同一只镜像窗作 $d_R$）；以两档固定噪声比较该磁窗与其镜像的三次回归，正的 $c=E[XY]$ 又将这一缺口传给一次真正的单副本磁报告。曲率宽目前只为 $c$ 及整面非线性预测提供正下界。
