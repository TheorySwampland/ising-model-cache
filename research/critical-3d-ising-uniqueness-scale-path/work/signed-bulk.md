# 符号变化的宏观磁源和有界体相磁化率

对指定临界自由态的任一场切线 $\mu$，设 $C$ 为它的零场位移协方差正测度，$\chi=C(\mathbb R^3)\in(0,\infty]$。沿用[体相磁压](bulk-magnetic-profile.md)的记号 $\Lambda(g)=\log E_\mu e^{X(g)}$、$p(h)=\lim_{L\to\infty} L^{-3}\Lambda(h 1_{[0,L)^3})$。在扩展实数意义下，有原点响应等式
$$
                 \lim_{h\downarrow0}\frac{2p(h)}{h^2}=\chi .          \tag{1}
$$
若右侧有限，所有有界紧支、实值 Riemann 可积宏观磁源 $g$ 均有
$$
        \lim_{L\to\infty}L^{-3}\Lambda(g(\cdot/L))
                  =\int p(g(u))\,du,\qquad p(-h)=p(h).                \tag{2}
$$
以下还给一项允许 $\chi=\infty$ 的真实边界影响充分条件。

## 协方差积分

任意固定边长 $l$ 的盒单位体积实压下界 $p(h)$ 由平铺和 FKG 得到。即 $p(h)\ge l^{-3}\Lambda(h1_{[0,l)^3})$。先在此有限盒送 $h\downarrow0$，再送 $l\to\infty$，其二次系数为 $\tfrac12\int\prod_i(1-|z_i|/l)_+\,C(dz)$，单调收敛到 $\chi/2$。反向，正源 GHS 或 Wick 上界在每个盒将实压盖在 $h^2/2$ 乘零场方差以下。由此得 (1)，亦包括 $p(h)=+\infty$ 于所有 $h>0$ 的情形。

对任意紧支实背景 $H$、非负 $g_1,g_2$，有
$$
  0\le \operatorname{Cov}_H(X(g_1),X(g_2))
      \le \iint g_1(x)g_2(x+z)\,dx\,C(dz).                            \tag{3}
$$
下界是实场 FKG，上界为[Ding–Song–Sun 的原格任意场协方差定理，推论 1.3](https://arxiv.org/abs/2107.09243)。先在有限自由模型采用逐点不等式，再耗尽外盒并沿实现切线的序列传递；固定实源及各导数的收敛来自共同指数矩。有界、紧支的 Riemann 可积源用同支集的 $L^2$ 逼近，见[锐盒和实倾斜的处理](bulk-magnetic-profile.md)。任意有符号双探针可按正负部分展开，绝对值由右侧换成绝对探针上盖。

将支撑的大立方分成固定数量的小立方，并按胞分解宏观源为 $g_{i,L}$，$|g_{i,L}|\le H_*$。逐胞添加磁源，沿当前胞与全部先前胞分别作一次实插值。(3) 给
$$
 |\Lambda(\textstyle\sum_i g_{i,L})-\sum_i\Lambda(g_{i,L})|
 \le H_*^2\sum_{i<j}\operatorname{Cov}_0(X(1_{Q_{i,L}}),X(1_{Q_{j,L}})).    \tag{4}
$$
当 $\chi<\infty$，每对不相交胞的右端除以 $L^3$ 后趋零：给定 $z$，跨胞起点集合的截断体积分数趋零，而对所有 $z$ 此比例一致有界，可对 $C(dz)$ 支配收敛。阶梯源的 (2) 由各胞翻转对称和均匀体积磁压立即得到。对一般 $g$，(3) 及一次实插值给 $|\Lambda(g_L)-\Lambda(v_L)|\le \chi\|g-v\|_2(\|g\|_2+\|v\|_2)L^3$，其中 $g_L=g(\cdot/L)$，用到在零场均值为零并从零积分梯度。可用阶梯源在 $L^2$ 中逼近。这里允许宏观磁场穿过零，也允许两胞共用一个平面边界。

## 一项适用于发散磁化率的边界条件

现仅假设 $p(1)<\infty$。设 $R_j\to\infty$ 实现 $\mu$，$m^+_r$ 为格点临界零场在半边长 $r$ 的立方、全正边界下的中心磁化。若在这列上
$$
   \lim_{D\to\infty}\limsup_{j\to\infty} R_j^3 b_{R_j} m^+_{\lfloor D R_j\rfloor}=0,       \tag{5}
$$
则 (2) 对所有实的有界紧支 Riemann 可积 $g$ 仍成立。此条件比较真实有线一臂和实际方差归一化；不预设一臂或两点函数的临界指数。它在一般临界子列上仍待证明。

先对固定阶梯源证明。在每个宏观胞内去掉靠边厚度 $\gamma L$ 的层，$\gamma>0$ 固定而小。在原格点对留下的各胞源作插值。考察一处给定胞内且有源的 $x$，在相同本胞源值下比较“已打开早先各胞”与“只打开本胞”的磁化。以 $x$ 为中心、半边长 $\lfloor D R_j\rfloor$ 的格盒在 $D<\gamma L/2$ 时完全在该胞，盒内两个场逐点相同。给定盒外自旋，内点边缘均值被同一盒内的全正、全负边界均值夹住。DSS 定理 1.1 将这个差在任意内部实场下一致盖在零场差 $2m^+_{\lfloor D R_j\rfloor}$ 以下。因此对所有源格点求和并乘原来的 $b_{R_j}$，插值误差除以 $L^3$ 至多为 $C_g R_j^3 b_{R_j} m^+_{\lfloor D R_j\rfloor}$。先固定 $L,\gamma,D$ 传切线，再送 $L\to\infty$、$D\to\infty$，(5) 使去边层后的各胞实压相加在体积主阶精确。保留下来的单胞仍为立方，均匀场用 (1) 定义之前的体积公式和自旋反演。

恢复边层不需要估计表层的最坏格点磁化。一般对同支撑立方内 $|u|,|v|\le H_*$，$0<\epsilon\le1$，用 Hölder 和 $\Lambda(k)\le\Lambda(|k|)$ 得
$$
 \Lambda(u_L)\le (1+\epsilon)^{-1}\Lambda((1+\epsilon)v_L)
       +\tfrac{\epsilon}{1+\epsilon}\Lambda((1+\epsilon)|u_L-v_L|/\epsilon).
$$
如果 $u-v$ 只在体积分数 $O(\gamma)$ 的固定 Riemann 区域不为零，对第二项应用已证的**正源**局部磁压公式，单位体积上极限至多 $C\epsilon\gamma p(C H_*/\epsilon)$。第一项从 $v$ 提强到 $(1+\epsilon)v$ 的代价至多 $C\epsilon L^3$，常数与 $\gamma$ 无关：$V(t)=\Lambda(t v_L)$ 偶、非负、凸，$V'(1+\epsilon)\le V(3)$ 在 $\epsilon\le1$ 时成立，且 $V(3)$ 被整个外盒中的恒定正强度压力盖住。交换 $u,v$ 即得反向。先送 $\gamma\to0$、再送 $\epsilon\downarrow0$。同一 Hölder 比较也允许一般有界 Riemann 可积源：选一致有界格阶梯 $v_n\to u$ 几乎处处，正源公式使上述差项对每个固定 $\epsilon$ 由 $\int p((1+\epsilon)|u-v_n|/\epsilon)$ 控制，支配收敛后送 $\epsilon\downarrow0$。

## 一般有限磁压上的正负两部

不假设 (5)，也不要求 $\chi<\infty$。写 $m=p'(0+)\ge0$，有限凸性保证它有限；$g_+=\max(g,0)$、$g_-=\max(-g,0)$。有直接的符号源下界
$$
 \liminf_{L\to\infty}L^{-3}\Lambda(g(\cdot/L))
 \ \ge\ \max_{(a,b)=(g_+,g_-),(g_-,g_+)}
            \left\{\int p(a)-m\int b\right\}.                         \tag{6}
$$
证明中在真实正源 $a_L$ 倾斜下用 Jensen，$\Lambda(a_L-b_L)\ge\Lambda(a_L)-E_{a_L}X(b_L)$。后一个均值至多为 $[\Lambda(a_L+\delta b_L)-\Lambda(a_L)]/\delta$。两源无交正部，正源局部公式给单位体积斜率上极限至多 $\int p(\delta b)/\delta$；先送 $L$ 后送 $\delta\downarrow0$ 得到 $m\int b$。全场自旋反演给另一项。上极限至多为 $\int p(|g|)$。故只要 $m=0$，任何符号源的下极限至少为正、负两部各自压力的较大者，特别至少为上盖的一半。

例如，对每一枚有限压、离散自相似的真实切线，设单步空间倍率 $b>1$、场倍率 $a>1$、$q=3\log b/\log a>1$。其 $p(ah)=b^3p(h)$ 给 $p'(0+)=0$，且 $p(h)\asymp |h|^q$ 于全部强度。对任一非零有符号有界紧支 Riemann 可积 $g$（非零指正测度上不为零），使用 $g$ 的每一符号部分及 (6)，有 $c_g t^q\le\Lambda(tg)\le C_g t^q$ 于所有充分大 $t$。在 $t=a^n$ 由缩放直接得此式，以偶性和实强度单调性补全之间的 $t$。于是 $-\log\Pr(X(g)>u)\asymp_g u^{q/(q-1)}$：上概率用 Chernoff，反向对 $e^{tX(g)}$ 用 Paley–Zygmund，在 $t$ 取 $u^{1/(q-1)}$ 的足够大固定倍数即可。在连续自相似且 $p(h)=A|h|^q$ 时更有 $\liminf t^{-q}\Lambda(tg)\ge A\max(\int g_+^q,\int g_-^q)$，上极限至多 $A\int|g|^q$。这给符号变化的整枚源同一尾指数，不需要先证两种符号区域的界面成本在体积主阶消失。
