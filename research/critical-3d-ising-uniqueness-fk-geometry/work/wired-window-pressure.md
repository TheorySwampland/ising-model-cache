# 接线单臂约束原场的高斯分量与大磁化尾

令 $b_R=V(1/R)^{-1/2}$，$F_R(t;f)=\log\langle e^{t X_{1/R}(f)}\rangle$ 为原临界无限自由态的**退火**压强，包括全部几何和自旋的涨落。取 $\Lambda_r(x)=x+[-r,r]^3\cap\mathbb Z^3$。以 $w(r)$ 记固定 $\Lambda_r(0)$ 外邻层自旋全正时中心的一点均值，即该边界约定下的接线 FK 单臂概率。原无限自由 FK 单臂记为 $\pi(r)$。下文的上界用 $w(r)$。可先在有限图上证明所用随机序和 GHS 再作自由穷尽。

## 每个原格点各取自己的比较盒

对每个实紧支源 $f$、真实半径 $R$、非负整数 $r$ 与实参数 $t$，有
\[
 F_R(t;f)\le |t|b_R w(r)\sum_x|f_x|
       +\frac{t^2}{2} b_R^2\sum_{|x-y|_\infty\le r}|f_xf_y|G(x-y),
 \qquad f_x=f(x/R).                                                         \tag{1}
\]
第二项的系数正好是 $1/2$，各点无需使用同一个条件盒。事实上偶矩展开和零场自旋相关的非负性使退火矩母函数由 $|f|$ 源支配。对 $f\ge0,t\ge0$，在精确的导数 $F_R'(t)=b_R\sum_x f_x\langle\sigma_x\rangle_{t b_R f}$ 中，对每个 $x$ 单独将其盒外边界全改为正。条件铁磁单调性上盖该点的均值。在此有限盒从零增至 $t b_R f$ 的增量，按站点外场微分并用 GHS：截断二点在非负场下不大于该盒自由零场的二点，因为正边界等价于一层非负站点场。自由盒二点又不大于无限自由态的 $G(x-y)$。零点的一点均值正好为 $w(r)$。对 $t$ 积分即得 (1)。

对原正窗 $f=\psi$，记
\[
 v_R(r)=b_R^2\sum_{|x-y|_\infty\le r}\psi_x\psi_yG(x-y),\qquad
 a_R=b_R\sum_x\psi_x,\qquad D_R=3-\langle X_{1/R}(\psi)^4\rangle .
\]
由 Lee–Yang 零点积与 $\log(1+z)\ge z-z^2/2$（$z\ge0$），所有实 $t$ 有 $F_R(t;\psi)\ge t^2/2-D_Rt^4/24$。将其代回 (1)，取 $t=2\sqrt{(1-v_R(r))/D_R}$，得到在**任一**截取距离的原模型下界
\[
        a_R w(r)\sqrt{D_R}\ \ge\ \tfrac23[1-v_R(r)]^{3/2}.                   \tag{2}
\]
有限格距的非零有限正源有 $D_R>0$。式 (2) 直接以超出 $r$ 的真实端点对方差计量，并允许任意依格距变化的 $r$。例如在 $D_R\to0$ 而远对方差份额有正下界的尺度上，接线单臂相对于 $1/a_R\asymp\sqrt{\chi_R/R^3}$ 至少以 $D_R^{-1/2}$ 的速度发散。原有的固定内外源结论可见[接线局部磁量 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-lorentzian/work/wired-patch-pressure.md)。这里对截断半径取遍全程，也可在非高斯切线上用 (1) 读出强磁源。

## 切线上读出接触项的准确系数

设 $R_j\to\infty$ 给出原方差归一场切线 $X$，位移协方差为 $c\delta_0+K(x)dx$。假设有 $s_n\downarrow0$，对每个固定 $n$ 都满足
\[
       \liminf_j b_{R_j}R_j^3 w(\lfloor s_nR_j\rfloor)<\infty .              \tag{3}
\]
各个 $n$ 的界可以任意增长，所选进一步子列也可不同。则每个实光滑紧支探针有
\[
    \lim_{|t|\to\infty}\frac{2}{t^2}\log\mathbb E e^{t X(f)}
                    = c\int f(x)^2 dx .                                      \tag{4}
\]
证明对固定 $n$ 取 (3) 的一条有界进一步子列。共同指数矩及场收敛使左端压强在每个固定 $t$ 收敛。右侧的双点项在这条子列上趋于 $c\int f^2+\int_{|z|_\infty\le s_n}K(z)\int |f(y)f(y+z)|dy\,dz$。截断在正距离，边界面无极限位移质量；连续紧支的 $|f|$ 可用光滑源上下逼近，或直接用位移测度弱收敛。由 (1)，先除以 $t^2/2$ 令 $|t|\to\infty$，一次项消失；再 $n\to\infty$，局部可积的 $K$ 项消失。这给上界。[实际场切线的独立白噪声分解](../input/foundation.md)使压强至少为 $c t^2\|f\|_2^2/2$，得 (4)。

于是剥掉已知独立白噪声后的实际剩余场，在每个探针上的对数矩母函数均为 $o(t^2)$。特别地，若切线无接触，它没有任何非零独立高斯场因子；有接触时，每个独立高斯因子的协方差型均被 $c\langle f,g\rangle_{L^2}$ 按二次型支配。在[整簇的着色分解](deterministic-fk-dust.md)中，确定的尘双点测度已包含全部接触量，其非对角部分为非负测度。在非负源上使用上述支配，逼近一列紧集正包络，知该非对角部分为零。故此时全部接触白噪声都可由整簇提取，余下正质量簇携带全部规则协方差。

反向，若某个 $f$ 的强源二次增长上极限严格高于 $c\int f^2$（包括无接触的非零高斯切线），则存在 $s_0>0$，对所有固定 $0<s<s_0$，沿实现这条场切线的**整条**原格距序列 $b_R R^3 w(\lfloor sR\rfloor)\to\infty$。否则利用 $w$ 单调性或直接抽出 (3) 所需的 $s_n$，与 (4) 矛盾。

## 超过高斯尺度的退火尾概率

若同一列上对全部小二次幂 $s$ 有下述两个依次极限界，常数对 $s$ 一致，
\[
 \limsup_j\frac{\chi_{\lfloor sR_j\rfloor}}{\chi_{R_j}}\le C s^d,qquad
 \limsup_j b_{R_j}R_j^3 w(\lfloor sR_j\rfloor)\le C s^{-\alpha},
 \qquad d>0,\ \alpha>0,                                                     \tag{5}
\]
则 (1) 给 $F(t;f)\le C_f(|t|s^{-\alpha}+t^2s^d)$，对 $|t|\ge1$ 取 $s\asymp |t|^{-1/(d+\alpha)}$ 的二次幂得
\[
     F(t;f)\le C_f |t|^{(d+2\alpha)/(d+\alpha)},\qquad
     \mathbb P(|X(f)|>x)\le2\exp[-c_f x^{(d+2\alpha)/\alpha}]
                 \quad(x\text{ 充分大}).                                    \tag{6}
\]
如果磁化率比还由 $c s^d$ 下盖且 $\alpha=(3-d)/2$，在原正窗上由[给定几何后的尾概率下界 (4)](quenched-window-tail.md)，得到**退火和条件两种观测**的匹配指数：退火的 $-\log\mathbb P(X(\psi)>x)\asymp x^{6/(3-d)}$，其压强与 $|t|^{6/(3+d)}$ 可比。下盖传至退火只需在至少半数几何上使相同确定下界对该 $x$ 成立；按本稿的外邻层约定，自由臂到内边界满足 $\pi(r)\le w(r-1)$（$r\ge1$）：在第一次触及半径 $r$ 的格点处截断开路，盒外诱导的边界连通关系受全接线支配。对 $r=\lfloor sR_j\rfloor$，大 $j$ 时还可上盖为 $w(\lfloor sR_j/2\rfloor)$。因此用 (5) 在 $s/2$ 的上界、在 $s$ 的磁化率下盖和 $\alpha=(3-d)/2$ 即得到[单臂排序定理](one-arm-rank.md)所需的条件上盖。(5) 要求真实接线单臂，已知自由单臂上界单独不足以使用退火上盖。若上述两比例界在每条格距子列均用同一常数成立，紧性即给 $\liminf_R D_R>0$，因为高斯切线的正窗压强等于 $t^2/2$，已被 (6) 排除。
