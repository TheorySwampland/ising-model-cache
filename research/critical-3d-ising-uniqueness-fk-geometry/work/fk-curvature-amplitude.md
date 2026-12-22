# 一枚原点簇曲率约束的尺度带与磁振幅

三维最近邻精确临界自由态下，令 $M(R)=\sum_{|z|_2\le R}\mathbb P(0\leftrightarrow z)$，并用实际同心球定义
\[
 v_R=\tfrac13[M(2R)/M(R)-1],\qquad Q_R=[M(2R)+M(3R)]/M(R),\qquad
 U_R=[8M(2R)-3M(3R)-5M(R)]/M(R).
\]
以 $\delta=1/27$，$e_R=(U_R)_++R^{-\delta}$。前两节与磁振幅结论只用[原两点谱公式与三球缺口](fk-spectral-transition.md)：有 $L(R)=\int e^{-mR}\nu(dm)$、$M_0(R)=\int_0^R r L(r)dr$、$M/M_0=1+O(R^{-\delta})$。给 $M_0$ 的读数加上标 $0$，有 $U_R^0\ge0$、$0\le v_R^0\le1$。原格读数与参考读数差 $O(R^{-\delta})$。$U\to0$ 的原场聚点具有接触加 Coulomb 的高斯律。以下给出离开单个观测半径后仍然成立的定量约束。

## 一枚小缺口选出更大半径的纯场

对所有 $R>0$ 与 $s\ge1$，
\[
 \left|\frac{M_0(sR)}{M_0(R)}-\{1-v_R^0+v_R^0 s^2\}\right|
                         \le C s^3 U_R^0 .                                      \tag{1}
\]
因此当一列真实半径 $R\to\infty$ 满足 $e_R=o(v_R^{3/2})$，可取任意
\[
       s_R\to\infty,\qquad v_R^{-1/2}=o(s_R),\qquad s_R=o(v_R/e_R).
\]
其上的 $s_RR$ 给出原 $\psi$ 方差归一的纯 Coulomb 高斯场，原混合矩也收敛。这个条件允许初始半径 $R$ 的二倍球比趋向一，此时那些初始半径本身选出白噪声。在完全没有 Coulomb 场切线的分支上，有 $e_R\ge c v_R^{3/2}$ 于所有充分大的实际半径。常数 $c>0$ 由该分支的紧性反证给出。

证明令 $x(R)=M_0(R)/R^2$。三球缺口的原谱分子可分为两项非负量：
\[
 x U_R^0=5\int_1^2 z[L(zR)-L(2R)]dz+3\int_2^3 z[L(2R)-L(zR)]dz .
\]
定义 $W(z)=\frac52(z^2-1)$ 于 $1\le z\le2$，$W(z)=\frac32(9-z^2)$ 于 $2\le z\le3$。分部积分给 $x U_R^0= R\int_1^3 W(z)[-L'(zR)]dz$。由于 $-L'$ 递减，$-RL'(2R)\le CxU_R^0$。内环恒等式亦给 $0\le v_R^0-L(2R)/(2x)\le C U_R^0$。在 $1\le s\le2$ 对 $(M_0(sR)-M_0(R))/M_0(R)=\int_1^s zL(zR)dz/x$ 用内环上界；$s\ge2$ 再用 $0\le L(2R)-L(zR)\le (z-2)R[-L'(2R)]$ 并积分，得 (1)。在所选分支 $v_R^0/v_R\to1$、$U_R^0\le C e_R$。因此对各固定 $\lambda>0$，于 $s_R$ 及 $\lambda s_R$ 用 (1)，所得两球质量比趋于 $\lambda^2$，相对误差为 $O(s_R e_R/v_R)+o(1)$。换回格球只用这两处的相对误差。任一原场聚点遂具纯 Coulomb 协方差，经[端点整场刚性](spectral-band-selection.md)得所述结论。

这还给出以原格磁端表示的排除式。令 $q(k)=G(ke_1)$、$J_R=\sum_{k\le R}(1+k)q(k)$。原环 $R<|z|_2\le2R$ 上的 MMS 下界是 $G(z)\ge q(\lceil 4R\rceil)$。该环格点数至少为 $cR^3$，[Duminil-Copin–Panis 原格推论 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/1b5c6b95a32ef77e3d899b7b02b74aa10fb82838/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md)给 $q(\lceil4R\rceil)\ge c/(R J_R)$，此处已用 $J_{5R}\le C J_R$。故 $v_R\ge c/[M(R)J_R/R^2]$。在无 Coulomb 切线的分支，所有充分晚半径均满足
\[
                 e_R\,[M(R)J_R/R^2]^{3/2}\ge c .
\]
反过来只要乘积沿一列趋零，就选出原磁场的 Coulomb 子列，允许单尺度费用 $M(R)J_R/R^2$ 本身趋于无穷。

三球缺口还有反向的定量传播。设
\[
 A(R)=\frac{M_0(R)U_R^0}{R^3}
      =\int_1^3W(z)[-L'(zR)]dz=\int_1^3\!W(z)\int m e^{-mzR}\nu(dm)dz .
\]
这是完全单调函数，因此 $A$ 递减且对数凸。若 $\epsilon=U_R^0$，则
\[
     U_{sR}^0\le s^3\epsilon\quad(s\ge1),\qquad
     U_{R/k}^0\le C k^2\epsilon^{1/(2k-1)}\quad(k\ge1).                       \tag{2}
\]
第一式用 $M_0$ 递增。对第二式，将 $R/k$ 写成 $R/(2k)$ 与 $R$ 按后者权重 $1/(2k-1)$ 的凸组合。在 $R/(2k)$，$R^3 A(R/(2k))/M_0(R)\le C k^3$，因为 $U^0$ 一致有界。在 $R/k$，由 $M_0(R/k)\ge M_0(R)/k^2$，将对数凸得到的结果乘至多 $1/k$ 得 (2)。$k=1$ 直接成立。如果 $e_R\to0$，则在
\[
        R/k_R\le r\le s_R R,\quad s_R^3 e_R\to0,\quad
        k_R\log(2k_R)=o(\log(1/e_R)),\quad R/k_R\to\infty
\]
内一致有 $U_r\to0$。因实际场紧性，整段到接触加 Coulomb 高斯场族的距离趋零，各固定混合矩同样成立。另对固定 $s_i>0$，矩阵 $[R^3 A((s_i+s_j)R)/M_0(R)]_{ij}$ 半正定，由对同一正 Laplace 测度积分平方即得。以原三球分子替换分子并以原 $M(R)$ 归一，在这个固定矩阵上只付 $O_{(s_i)}(R^{-\delta})$ 的算子误差。

反向传播还能在正在趋近 Coulomb 的半径以前选出纯白噪声。设 $e_R\to0$，令 $H_R=\log(1/e_R)$、$a_R=(1-v_R)_+$。若
\[
             \sqrt{a_R}\,H_R/\log(2+H_R)\longrightarrow\infty ,
\]
选 $k_R\to\infty$ 使 $a_R^{-1/2}=o(k_R)$、$k_R=o(H_R/\log(2+H_R))$，则在较小的原半径 $R/k_R$ 上，原完整场沿此列收敛到白噪声。这里也允许 $v_R\to1$。为证，$e_R\ge R^{-\delta}$ 保证 $R/k_R\to\infty$ 且 $1-v_R^0\sim a_R$。写 $k=k_R$、$b=v^0_{R/k}$、$S=M_0(R)/M_0(R/k)\ge1$。在 $R/k$ 对倍率 $k,2k$ 使用 (1)、(2)，得
\[
     S=1-b+k^2 b+O(E),\qquad (1+3v_R^0)S=1-b+4k^2 b+O(E),\qquad
     E=Ck^5\exp[-H_R/(2k-1)] .
\]
$U_R^0\le C e_R$ 的固定常数已吸收于 $C$。所选 $k$ 使 $E=o(1)$。第一式乘四再减第二式，给 $(1-v_R^0)S=1-b+O(E)$。故 $b\le C/(k^2a_R)\to0$。二倍球比趋一只允许纯接触端点，其原场是白噪声。由此在完全没有白噪声切线的分支，每列 $e_R\to0$ 都有 $a_R=O([\log(2+H_R)/H_R]^2)$；这个速率使用三球完全单调性。

## 一段实尺度上的曲率与球增长

以 $t=\log R$，置 $y(t)=d\log M_0(e^t)/dt=L(R)/x(R)\in[0,2]$，$g(t)=-(dL(e^t)/dt)/x(R)\ge0$。精确地
\[
       y'=y(2-y)-g,\qquad
 U^0_{e^t}=\int_0^{\log3} W(e^h)\frac{x(e^{t+h})}{x(e^t)}g(t+h)dh.           \tag{3}
\]
核权的比介于 $e^{-2h}$ 与 $1$，且 $W$ 在内区严格正。任何有界长区间上 $\int g\le |I|+2$，由第一式直接积分。故在任意 $I=[a,b]$，$a\ge0$，长度 $T=b-a$ 上，
\[
 c\int_I y(2-y)dt-C\le\int_I U_{e^t}dt\le C\int_I y(2-y)dt+C .                \tag{4}
\]
确实第二式对 $I$ 积分，将 $\int_{I+h}g$ 换成 $\int_I g$ 的端部成本统一有界；$\int_I g$ 与 $\int_I y(2-y)$ 至多差二。在此及下文，$U^0$ 换为 $U$ 的区间积分误差至多 $C e^{-\delta a}$。

这个量也上下估计[真实两倍率上弦损失 (7)](fk-spectral-transition.md)。若 $d_I=[\log M(e^b)-\log M(e^a)]/T$，则
\[
 c\int_I U_{e^t}dt-C\le T(2+11d_I/2)-\int_I Q_{e^t}dt
                                \le C\int_I U_{e^t}dt+C .                       \tag{5}
\]
对两种 $h=\log2,\log3$ 写 $z_h(t)=\int_t^{t+h}y$. 旧稿的弦差夹在正的常倍 $z_h(2h-z_h)$ 之间，扣除固定区间端部成本即可。另一方面
\[
 z_h(2h-z_h)=h\int_t^{t+h}y(2-y)
                +h\int_t^{t+h}y^2-\left(\int_t^{t+h}y\right)^2 .
\]
后两项之和为非负方差，且至多 $C_h\int_t^{t+h}|y'|$，因 $0\le y\le2$。$|y'|\le y(2-y)+g$，于区间积分后由 (3)–(4) 支付。第一项在 $t$ 上的积分等于 $h^2\int_I y(2-y)+O_h(1)$。这证明 (5)。还可把 $I=[m\log2,(n+1)\log2]$ 上的曲率积分换成 $\sum_{j=m}^n U_{2^j}$，上下常倍比较至多损失统一加常数。$U^0_{sR}\le s^3U^0_R$ 向前分别使用在相邻两个二幂小段即得，原格误差可求和。

特别地，原两点输入已经给出
\[
 1+\int_I (U_{e^t})_+dt\ \ge\ c\frac{n-m+1}{1+\log \mathcal B_{2^{n+1}}},
 \qquad \mathcal B_R=\sum_{|z|_\infty\le R}G(z)^2 .                         \tag{6}
\]
前稿 (2)、(8) 以同一两端半径计算中间刻数 $K$，给出 $K+1\ge c(n-m+1)/(1+\log\mathcal B_{2^{n+1}})$，并将 $K$ 控在 (5) 中间项加常数的常倍之内。(5) 的上界据此得到 (6)。

## Coulomb 支的原振幅衰减

定义正环平均 $F(R)=\int_1^3 W(z)L(zR)dz/z$ 以及 $\kappa=27\log3-32\log2>0$。有准确通量
\[
        -\frac{d F(e^t)}{dt}=x(e^t)U^0_{e^t}.                                \tag{7}
\]
因此 $F\downarrow0$，用到 $L(R)\to0$（原模型的零谱原子已被排除）。若 $U_R\to0$，全半径球质量是指数二的正则变化函数，每个固定 $z>0$ 有 $L(zR)/x(R)\to2$。后一结论可将球环 $M_0((z+h)R)-M_0(zR)$ 用 $L(zR)$ 的单调性上下夹住，取极限后令 $h\downarrow0$；也可向左取环。由此
\[
     F(R)/x(R)\longrightarrow 2\int_1^3W(z)dz/z=\kappa .
\]
用 (7) 作 Stieltjes 积分，固定 $R_0\ge2$ 有
\[
 \boxed{\quad \int_{R_0}^R U_r\frac{dr}{r}
      \sim \kappa\log\frac{R^2}{M(R)}\quad(U_R\to0).\quad}                     \tag{8}
\]
事实上原谱被积测度等于 $(F/x)d[-\log F]$。$-\log F\to\infty$，且与 $\log[R^2/M(R)]$ 之差有界，故得 (8)。若仅知没有白噪声切线，仍有 $0<c\le F/x\le C$ 于充分晚的半径。上界由 $L(R)\le2x(R)$；下界若失败，取实际协方差聚点，由正谱表示，归一正环积分为零只容许纯接触协方差（环与原点分离，且每个有限质量及 Coulomb 在此环严格正）。输运 $F/x$ 的连续性也可直接把 $\int W(z)L(zR)dz/z$ 写为对单位化球质量测度 $dM_0(zR)/M_0(R)$ 的有界连续环测试 $W(z)/z^2$。此时对每一段 $[R,S]$，$1+\log[x(R)/x(S)]$ 与 $1+\int_R^S(U_r)_+dr/r$ 双侧常倍可比，应用 (7) 于两端并吸收有界项即可。

同一原模型的[磁化率对数上界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)给 $x(R)\le C(\log R)^{-\epsilon_0}$。所以 (8) 右端至少为 $c\log\log R$，即使 $U_R\to0$ 也有这个费用。无条件地，
\[
        \int_2^\infty (U_r)_+dr/r=\infty,qquad
        \limsup_{R\to\infty}U_R\log R>0 .                                    \tag{9}
\]
若 $U$ 不趋零，(2) 的正向传播使每次固定正峰之前的一段固定对数宽度保有正值，选开这些小段便得发散；另一项此时为无穷。若 $U\to0$，由 (8) 和上列原对数估计同时得出两项。整数半径读数亦通用，几何取整误差相对可求和，或直接比较同一平滑 $M_0$。

不采用反泡四点下界，还可用同一研究的[真实磁端长窗估计 (2)、(6)](https://github.com/TheorySwampland/ising-model-cache/blob/1b5c6b95a32ef77e3d899b7b02b74aa10fb82838/research/critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)。该稿使用原有源电流、反射误差和两种尺度的近根比较，给 $x(e^t)\le C\exp[-c t^{1/3}/(\log t)^{2/3}]$。于是 (9) 的第二项可加强为
\[
       \limsup_{R\to\infty}(\log R)^{2/3}(\log\log R)^{2/3}U_R>0 .             \tag{10}
\]
若 $U\to0$，用 (8) 并积分 $t^{-2/3}(\log t)^{-2/3}$ 即得；若不趋零则上极限无穷。

同一输入还给**全前缀**的下界，允许既有近白又有近 Coulomb 的尺度。对于每一固定 $p>3$，所有充分大的实数 $a$ 均有
\[
    \int_a^{a^p} (U_{e^t})_+dt\ge c,\qquad
    \int_2^R (U_r)_+dr/r\ge c_p\log\log\log R-C_p .                           \tag{11}
\]
证明中使用 (3) 的正核在内区有固定正质量。对 $b-a\ge 2\log3$，它还给没有端点加常数的单侧界
$\int_{a+\log3}^b g\le C\int_a^b U^0_{e^t}dt$，由 Fubini 将右端区间各个平移的共同内段保留下来即得。原 $M_0(R)\gtrsim R^{4/3}$、$M_0(R)\le C R^2$，故
$\int_{a+\log3}^{4a} y(t)dt\ge (16/3-2)a-O(1)$，存在 $u\in[a+\log3,4a]$ 满足 $y(u)\ge1$。若 $[a,b]$ 的曲率积分至多充分小固定数，由 $y'\ge-g$，$y(t)\ge1/2$ 在 $[u,b]$ 全部成立。由 $-d\log L(e^t)/dt=g(t)/y(t)$，得 $L(e^b)\ge c L(e^u)\ge c e^{-u}$。最后一下界用[原谱 DCP 约束 (1)](fk-spectral-transition.md)的 $L(r)\int_0^r L(v)dv\ge c$ 及 $L(0)<\infty$。另一方面 $L(e^b)\le2 x(e^b)$；当 $b=a^p$、$p>3$，上述伸缩对数上界与 $u\le4a$ 矛盾。换回原 $U$ 的积分误差为 $O(e^{-\delta a})$。从足够大的固定 $a_0$ 迭代 $a_{j+1}=a_j^p$ 并累加，得到 (11) 第二式。这里只需 $x(e^t)\le C\exp(-c t^\zeta)$ 于某个 $1/p<\zeta<1/3$。因此即使不用 (6) 的边界对数因子，(11) 依旧成立。

## 边缘指数的有符号修正

设 $U_R\to c$，则以前稿三球判据记唯一指数 $d\in[3/2,2]$，$c=f(d)=8\cdot2^d-3\cdot3^d-5$，$f'(d)<0$。下列恒等式直接用**原格球**，毋须微分阶梯函数 $M$。令 $H(t)=e^{-dt}M(e^t)$ 并置
\[
 V_d(t)=3\cdot3^d\int_0^{\log3}H(t+h)dh-
                  8\cdot2^d\int_0^{\log2}H(t+h)dh .
\]
则 $V_d'(t)=-H(t)(U_{e^t}-c)$ 几乎处处，并且 $V_d(t)/H(t)\to -f'(d)>0$。第一式是平移积分的导数，第二式来自 $M$ 的正则变化及固定倍率紧集上共同有界。于是 $U-c$ 绝对可积将迫使 $M(R)/R^d$ 收敛到一个有限正数。若 $d=3/2$，已证的[原临界极小费用推论 (2)](fk-growth-separation.md)却要求 $M(R)/R^{3/2}\to\infty$。故在该分支
\[
      \int_2^\infty [f(3/2)-U_r]_+\,dr/r=\infty .
\]
更精确地，在充分晚的固定起点 $R_0$ 后，左边截至 $R$ 至少为 $c_1\log[M(R)/R^{3/2}]-C$，只需对 $\log V_d$ 积分并用 $H/V_d$ 的上界。上端 $d=2$ 的校正方向相反，其准确振幅由 (8) 给出。邻研究的[球方差漂移 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/ed85cc0720/research/critical-3d-ising-uniqueness-scale-path/work/ball-drift.md)对块方差的正系数两倍率平均给出有界权重；这里的有符号三球曲率使用 $f'(d)<0$ 的物理解支。

## 另采用反泡下界的推论

本节额外采用原临界窗的[反泡四点估计 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。工作稿给出了证明，另稿[列明待独立复核的状态](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)。由前稿中间刻数 (5)、(8) 与本文 (5)，固定起点的每个晚前缀满足 $\int_{R_0}^R(U_r)_+dr/r\ge c\sqrt{\log R}-C$。若二幂格距的原窗四阶缺口趋零，此下界除以 $\sqrt{\log R}$ 后趋于无穷。

采用该四点输入时，整个 $U_R\to0$ 的 Coulomb 分支已被排除。这也有直接验证：若全半径 Coulomb，则 $M$ 指数二正则变化，$\chi_R\asymp M(R)$。取任一 $q\in(3/2,2)$，Potter 比较给 $\chi_s/\chi_R\le C(s/R)^q$ 于所有 $1\le s\le R$（固定小半径用同一增长下界吸收）。MMS 壳比较 $G(z)\le C\chi_s/s^3$ 于 $s\le|z|_\infty\le2s$，逐二幂壳求和得 $\mathcal B_R\le C\chi_R^2/R^3$。反泡下界使四阶缺口有固定正下界，与纯 Coulomb 完整场的高斯四阶矩矛盾。因此 (8) 的非平凡应用是仅使用二点及原端点刚性的情形，本文的结论未确定原模型的实际 $Q_R$ 极限。
