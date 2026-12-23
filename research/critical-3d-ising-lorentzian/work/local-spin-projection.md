# 有限邻域的非线性自旋观测在磁化尺度只留下一个系数

在精确临界、零场、三维最近邻 Ising 无限体积自由态下，令 $F$ 为有限邻域 $B_m$ 中任意实自旋函数，$\tau_x F$ 表示其平移。有一个可由原格电流给出的数 $\lambda(F)$，使任意固定有界体窗 $D$ 中的归一化和满足
$$
 \left\|b_R\sum_{x\in RD\cap\mathbb Z^3}
     \big[\tau_xF_{x,R}-\mu(F_{x,R})-\lambda(F_{x,R})\sigma_x\big]\right\|_2
       \longrightarrow0 . \tag{1}
$$
这里允许每个位置、每个尺度选择不同的确定性函数，收敛对所有依赖 $B_m$ 且 $\|F_{x,R}\|_\infty\le B$ 的选择一致，$m,B$ 先固定。任意有界的正负位置权都可吸收到函数中。此结论成立于全部整数尺度，无需假设标度场高斯、二点有纯幂律或存在唯一标度极限。[原场规范](../input/problem.md)

## 两个远端邻域的奇自旋乘积

原仓已得到固定局部奇函数在两端的投影公式及其体平均。这里用这一公式在有限维函数单位球上的一致性，加入局部偶函数，并应用于允许逐点选取非线性预测器的分离壳。[原仓的局部奇观测定理，式 (1)–(8)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md)

写 $\sigma_A=\prod_{v\in A}\sigma_v$，$\eta$ 为一份原整数电流各键的奇偶，$t=\tanh\beta_c$。对 $B_m$ 中每个奇数基数的 $A$，在固定格盒内取一组边 $P_A$ 使其模二边界为 $A\triangle\{0\}$。令
$$
 T_A(\eta)=\prod_{e\in P_A}t^{1-2\eta_e},\qquad
 \lambda_A=E^{0\infty}T_A .
$$
右边取单个临界电流从 $0$ 通往无穷的局部极限，$\lambda_{\{0\}}=1$。在有限盒的高温展开中，切换 $P_A$ 上的奇偶逐配置把源 $0,y$ 变成 $A\triangle\{y\}$，权比正好是 $T_A$。它只读有限个奇偶，且上下有正常数界，所以可先取固定端点的自由耗尽。这也给 $\lambda_A=\lim_{|y|\to\infty}\mu(\sigma_A\sigma_y)/G(y)$，独立于 $P_A$ 的选择。[已有单端锚点的奇偶变换](../../critical-3d-ising-non-gaussian-tangent/work/remote-anchor-contrast.md) · [Panis，定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

取第二个奇集 $B$。对 $|x-y|_\infty$ 足够大，分别在 $x,y$ 两端切换不相交的两组边，精确得到
$$
 \frac{\mu(\tau_x\sigma_A\,\tau_y\sigma_B)}{G(y-x)}
   =E^{xy}[\,(\tau_x T_A)(\tau_y T_B)\,]
   \longrightarrow\lambda_A\lambda_B . \tag{2}
$$
Panis 定理 2.5 的式 (2.8) 将一端固定邻域内的事件与远端另一邻域内的事件解耦，误差对远端位置一致。用有限奇偶模式展开后即可应用于这两个有界函数。各端的一点期望由式 (2.9) 或定理 3.1 收敛，第二端用平移及 $xy$ 源的交换对称性。式 (2) 因而对所有分离方向成立，固定 $m$ 时也对所有成对局部单项式一致。[原定理与式 (2.8)–(2.10)](https://arxiv.org/html/2406.15243v2#S2.SS1)

把任意局部函数展开为自旋单项式，对奇集按 $\lambda_A$ 线性延拓，对偶集令系数为零。自旋翻转对称性使奇偶交叉协方差为零。对两个分别放在远端的非空偶集 $I,J$，切换引理还给
$$
 0\le\operatorname{Cov}(\sigma_I,\sigma_J)
 \le \sum_{i\in I,j\in J}G(i-j)\,\mu(\sigma_{I\setminus\{i\}}\sigma_{J\setminus\{j\}}).
 \tag{3}
$$
确实，协方差等于 $\mu(\sigma_{I\cup J})$ 乘 $I\cup J,\varnothing$ 并图中某个分量含奇数枚 $J$ 标记的概率。这样的分量同时含有 $I,J$ 中各一枚标记。对相接的一对作换源即得上界。剩下两端各奇，按 (2) 以 $C_m G(y-x)$ 上盖；$G(i-j)$ 也可用固定短路的 GKS 比较以上式上盖。故偶项协方差是 $O_m(G(y-x)^2)$。临界二点在无穷远趋零。

## 全尺度的均方替换与原壳预测

令 $\bar F=F-\mu F-\lambda(F)\sigma_0$。有限维自旋单项式展开中，各系数的绝对值不超过 $\|F\|_\infty$。由 (2)、(3) 及 $\lambda(\bar F)=0$，对于固定 $m,B$ 有
$$
 \sup_{\|F\|_\infty,\|J\|_\infty\le B}
 |\mu(\tau_x\bar F\,\tau_y\bar J)|\le e_{m,B}(L)G(y-x)
 \quad (|y-x|_\infty>L),\qquad e_{m,B}(L)\longrightarrow0 ,
$$
上确界只取该邻域内函数。在 (1) 的方差双和中，距离不超过 $L$ 的部分至多 $C_{m,B,L,D} b_R^2 R^3\to0$，因为临界易感率 $\chi_R\to\infty$ 且 $b_R^2R^3\asymp1/\chi_R$。余项由 $C_D e_{m,B}(L)b_R^2R^3\chi_{c_D R}\le C_D' e_{m,B}(L)$ 上盖，先取 $R$ 再取 $L$。这也给出一列与所有局部函数选择无关的 $m_R,B_R\uparrow\infty$，使 (1) 仍一致成立。具体可对 $m=B=k$ 依次选使误差至多 $1/k$ 的阈值，并把阈值取得至少为 $k^2$。此对角选择不给 $m_R$ 的幂次速率。[原方差及固定倍数易感率比较](free-cylinder-variance.md)

在 $p_*>1$ 的方差记录上固定有界隔离壳 $S$ 及严格位于两侧的非负光滑源 $u,v$。记 $m_{w,R}=E[\Psi_R(w)\mid\sigma|_{S_R}]$，$\mathcal H_R$ 为壳内全部单自旋的线性空间，$L_{w,R}$ 为其最优线性预测。允许在 $\mathcal H_R$ 的任意元素上再加 (1) 左侧对应的中心化局部函数和，各中心位于 $S_R$ 且函数只用壳中自旋，记所得预测类为 $\mathcal A_R$。式 (1) 将每个这类预测在均方中一致逼近到 $\mathcal H_R$，同时 $\mathcal H_R\subset\mathcal A_R$。所以对 $w=u,v$ 各自有
$$
 \inf_{Y\in\mathcal A_R}\|m_{w,R}-Y\|_2
       =\|m_{w,R}-L_{w,R}\|_2+o(1),\qquad
 \liminf_R\|m_{w,R}-L_{w,R}\|_2>0 . \tag{4}
$$
最后的不等式来自这两个误差交叉期望的统一正下界及原磁化方差上界。于是即便逐点优化局部非线性、再加上系数完全自由的线性回归，仍漏掉这份预测。此处局部非线性和的系数按原磁化规范有界，或按前述对角速度放宽。跨越许多格距的联合函数、以更大系数提取次阶局部场等机制仍可承担完整条件预测。式 (4) 在原临界测度中成立，完整预测的极限识别仍是原非高斯问题的一部分。[固定壳的格点交叉误差](positive-shell-jump.md)
