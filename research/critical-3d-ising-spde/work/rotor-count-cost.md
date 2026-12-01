# 一次真实翻号计数能承受的热倾斜

2026-11-30，作者推导。原 Ising 的[可逆同步一步](rotor-parallel-update.md)有步长 \(\epsilon>0\)，在一个 \(n\asymp R^3\) 的真实自由盒统计全部翻号数 \(M\)。用权 \(W=(1+\gamma/\epsilon)^M\) 可产生全格滤波与相应热压力。对于 \(\gamma=t/\chi_R>0\) 的弱热尺度，适当选择固定的真实同步步使重要性抽样的相对二阶矩保持有界。对直接按目标密度独立翻角再重加权的原相位制备，相同量级曾给出指数于 \(n/\chi_R\) 的代价。两个结论针对同一弱热参数下不同的实际采样律。[独立翻角方案 (3)](rotor-intrinsic-update.md)

写 \({\cal Z}(x)=\sum_A x^{|A|}p_A,\ p_A=Z_AZ_{\Lambda\setminus A}/Z_\Lambda\)。对 \(x>-\epsilon\) 有 \(E(1+x/\epsilon)^M={\cal Z}(x)\)。于是
\[
      \log\frac{E W^2}{(E W)^2}
          =\log{\cal Z}(2\gamma+\gamma^2/\epsilon)
                                         -2\log{\cal Z}(\gamma).
 \tag{1}
\]
令 \(B_R^*=\sum_{|z|\le C R}G_{\beta_c}(z)^2\) 覆盖此自由盒，并设 \(0<\epsilon\le\epsilon_0(J)\)，其中 \(\epsilon_0\) 比同步更新允许的上限小一个固定因子。原有体积一致界
\[
    c\, n\gamma^2/\epsilon\ \le\
        \log\frac{E W^2}{(E W)^2}
      \le C n\gamma^2(1/\epsilon+1+B_R^*)
       \quad (0\le\gamma\le c_0\epsilon,\ \gamma\text{ 充分小}).
 \tag{2}
\]
下界亦适用于 \(|\gamma|\le c_0\epsilon\) 的负参数。为证，给定旧构形和隐边量，\(M\) 原为若干独立 Bernoulli 之和，各开率在 \([c\epsilon,C\epsilon]\)，且离一有固定余量。再按 \(e^{uM}\) 倾斜时，给定这些同一条件变量后仍独立，对任何有界 \(u\) 各条件方差至少 \(c'\epsilon\)。所以 \((\log E e^{u M})''\ge c'n\epsilon\)，在 \(0,\log(1+\gamma/\epsilon),2\log(1+\gamma/\epsilon)\) 作二次差得左界。

上界只需临界及亚临界磁关联。在真实 FK 图上 \(I(\omega)=\sum_i e^{J\deg i}{\bf1}_{\{i\text{ 孤立}\}}\)，\(\log{\cal Z}(x)=\log E_\phi e^{x I}+O(nx^2)\) 于固定小区间，见[有符号割边展开与压力比较](rotor-bridge-pressure.md)。取 \(g=\log(e^{2\beta_c}-1)\)，\(P(g)\) 为纯 FK 对数配分函数。对 \(x\ge0\)，抑制开边的度数权只需原 \(g\) 及 \(g-Cx\) 间的温度比较，得
\[
       |\log{\cal Z}(x)-x E_\phi I|
           \le C n x^2 + C x^2\sup_{g-Cx\le v\le g}P''(v).
\]
\(P''(v)\) 是开边总数的方差。给真实自旋态后开边独立，它的条件平均对各边磁能为仿射，故 \(P''(v)\le C[n+\operatorname{Var}_{J(v)}\sum q_iq_j]\)。Lebowitz 上界再以临界二点上盖，最多 \(Cn(1+B_R^*)\)。代入 (1)，余下未消的一阶项为 \((\gamma^2/\epsilon)E_\phi I\le C n\gamma^2/\epsilon\)。这证明 (2)。

沿 \(p_*<3/2\) 的严格记录，\(B_R^*\le C J_R,\ J_R=\chi_R^2/R^3\to\infty\)。对于固定 \(t>0\)、\(\gamma=t/\chi_R\)，若 \(\epsilon J_R\) 有固定正下界，即有
\[
          \log[E W^2/(EW)^2]\le C t^2[1+1/(\epsilon J_R)] .           \tag{3}
\]
在此区间 \(\gamma/\epsilon\to0\)，因为 \(J_R/\chi_R\to0\)。对有界读数，这给从原平衡快照和一次真实更新实施正热倾斜时的体积一致的蒙特卡罗方差预算。若 \(\gamma/\epsilon\) 仍小而 \(\epsilon J_R\to0\)，单是站币噪声已迫使该相对二阶矩发散。这里依赖于严格记录的是磁泡大小，并非额外的时间混合假设。

若再假设题面 \(D_R\to0\)，对固定允许的 \(\epsilon\)，两种符号的滤波权在略缩小的 \(|\gamma|\le c\log(1/D_R)/\chi_R\) 内还可在原报告的 \(L^2\) 中归一到一。具体地，对 \(|x|\) 在此区间的固定倍数内，上一段的 FK 有序比较和 (5) 中的两侧真实压力，给
\[
   |\log{\cal Z}(x)-x E_\phi I|
       \le C n x^2+C\,[P(g+C|x|)+P(g-C|x|)-2P(g)] .
\]
普通 FK 与普通自旋的 \(P\) 只差光滑的体积常数及光滑温标，温标的二阶误差亦只付 \(O(nx^2)\)。两边热压的中心指数矩由[临界两侧完整键似然的对数窗口 (6)](rotor-pressure-scale.md)趋零。严格记录上 \(n x^2=O(\log^2(1/D_R)/J_R)=o(1)\)：\(J_R\) 以正幂增长，原硬四点下界给 \(\log(1/D_R)=O(\log R)\)。将 \(x=\gamma,2\gamma+\gamma^2/\epsilon\) 代回 (1) 得 \(\|W/EW-1\|_2=o(1)\)。给出整套旧自旋、隐边币或同一步的全部翻号资料都不改变此结论，因为似然仅依赖 \(M\)。这项必要条件具体说明哪一种原动力制备会在弱热窗留下有界、甚至趋零的信息费用；在足以压低磁方差的实际强度上，(3) 的预算是否仍有固定上界尚不清楚。
