# 大自旋对有限面能流的约束

在[真实双磁表示](magnetic-spin.md)里固定一个测到无界自旋的紧正质量带。若应力对所有非负有限横窗 $b$ 及所有单位 $e$ 满足
$$
                 |\langle j_e(b)\rangle_\psi|\le\langle E(b)\rangle_\psi,
$$
且整面角动量矩给出 $J$，则每个能量有限、能量测度有一阶矩并属于上述角动量矩取极限域的归一态满足
$$
               |\langle J\rangle_\psi|\le \int |x|\,dE_\psi(x).        \tag{1}
$$
因为各有理稠密方向的面窗不等式给 $dj_\psi/dE_\psi$ 的向量模至多一。用 $x_1 j_2-x_2 j_1$ 乘光滑大面截断再取极限即得 (1)。固定有限面窗的正距算符有界，故若不等式已对普通有缓冲的磁准备成立，由稠密性也约束任意紧能量态。

[保留自旋的正能量核](spin-transfer.md)式 (5)–(6) 不能满足这一能流支配。正质量带内有任意大的实际 $S=|s|$，可逐次选一个出现的整数自旋 $s$，在相应质量及重数空间取单位截面，并张以归一径向包 $\psi_s(p)=S^{1/2}\varphi(S^{1/2}p)$，$\varphi$ 光滑紧支、径向。它的轨道角动量为零，故 $|\langle J\rangle|=S$；质量和能量仍在固定紧带上。对该正能量核，全能量积分为 $O(1)$，其二阶位置矩由 Plancherel 等于
$$
                  \|\nabla_p(\sqrt H\,\xi_p\psi_s)\|_2^2=O(S).        \tag{2}
$$
事实上在 $|p|=O(S^{-1/2})$ 时，质量离零使 $|\partial\alpha_p|=O(\sqrt S)$、$|\operatorname{Im}(\bar\alpha_p\partial\alpha_p)|=O(S|p|)=O(\sqrt S)$，故 $\|\partial\xi_p\|=O(\sqrt S)$，而 $\|\partial\psi_s\|_2=O(\sqrt S)$。界对所选质量截面一致。Cauchy–Schwarz 给 $\int |x|\,dE^+_{\psi_s}=O(\sqrt S)$，与 (1) 矛盾。因此这套正能量虽给实在的全部角动量，却缺少支配其有限面能流所需的横向能量矩。若希望另一套空带张量在有界质量能带中兼有正确角动量与能流支配，(1) 要求这些真实高自旋静止波包的能量平均半径至少随 $S$ 线性增长。
