# 单调铁磁耦合路径上的全阶方差响应界

在同一个有限自由图上沿逐边不减的零场铁磁耦合改变键强度，固定点权 $H_x\ge0$ 和 $|g_x|\le B H_x$。记 $W_g=\sum_x g_x\sigma_x$，$V=\mathbb E W_H^2>0$。下列估计适用于[细网格与装饰粗网格的两条单调路径](decorated-bridge.md)。

**结论。** 沿路径有测度界
$$
 |d\kappa_{2p}(W_g)|\le (2p)! B^{2p} V^{p-1}\,dV,\qquad
 |d\mathbb E W_g^{2p}|\le C_p B^{2p} V^{p-1}\,dV .
 \tag{1}
$$
第一式也适用于固定 $2p$ 个分别被 $B_iH$ 控制的混合累积量，将 $B^{2p}$ 换成 $\prod_i B_i$。混合矩同样受控。在同一归一化下，实特征函数另有
$$
 |d\,\mathbb E e^{it W_g}|\le\tfrac12 t^2 B^2\, dV .
 \tag{2}
$$

证明。对路径上两点用自由 FK 单调耦合。大配置中合并两簇时，余弦乘积的变化绝对值至多 $t^2B^2u_1u_2$，其中 $u_1,u_2$ 是两簇的 $H$ 质量，对应的条件 $H$ 方差增加 $2u_1u_2$。求和、取期望给 (2)，见[自由盒中的分划合并估计](free-box-screen.md)；相同论证适用于同图增加键。

对两端 $J_-\le J_+$ 写 $V_\pm$。取 $s=1/\sqrt{V_+}$。对 $|z|\le s$，零场偶矩与 Wick 界给
$$
 |\mathbb E e^{zW_H}-1|\le \exp(V_+|z|^2/2)-1<1 .
$$
不等式在略大的圆盘也成立，故原点处的对数 Taylor 级数在 $is$ 绝对收敛。$\phi_\pm(s)=\mathbb E_\pm\cos(sW_H)\ge 1-s^2 V_\pm/2\ge1/2$。由 [Camia–Jiang–Newman 2026-11 勘误版定理 1 和注 1](https://arxiv.org/html/2611.09151v1)，对每个 $k$，带符号调整的格点累积量 $(-1)^{k-1}U_{2k}$ 在每条键强度下非负且不减，允许重复标签。勘误版给出新的完整证明，修复了[旧稿审查](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md)指出的原证明缺口。以非负源 $H$ 求和，得
$$
 -\log\phi_\pm(s)=\sum_{k\ge1}|\kappa_{2k,\pm}(W_H)|s^{2k}/(2k)! .
$$
两端之差逐项非负，因而任取一阶，
$$
 \frac{s^{2p}}{(2p)!}\Delta|\kappa_{2p}(W_H)|
 \le -\log\phi_+(s)+\log\phi_-(s)
 \le 2|\phi_+(s)-\phi_-(s)|\le s^2(V_+-V_-).
$$
对有符号源，逐个格点组应用同一单调性后取源系数绝对值，得到混合累积量的增量至多 $\prod_iB_i$ 乘右侧的包络累积量增量。于是有限区间上有系数 $(2p)!V_+^{p-1}$ 的界；细分区间（或在光滑路径取微分）得 (1) 第一式。把矩写成累积量多项式并用 Wick 界即可得第二式。具体地，对同一 $g$，
$$
 d\,\mathbb E W_g^{2p}=
 \sum_{k=1}^p {2p\choose 2k}\,
   \mathbb E W_g^{2p-2k}\,d\kappa_{2k}(W_g).
$$
取 $|\mathbb E W_g^{2j}|\le B^{2j}(2j-1)!!V^j$。混合矩可按被微分的标签子集展开。偶次矩采用正源时，其原始微分还由 GKS 非负。

在正包络方向还可同时控制全部阶。在 $dV$ 几乎处处令 $\alpha_p=(d|\kappa_{2p}(W_H)|/dV)/[(2p)!V^{p-1}]$。上述对数特征函数比较取暂时固定的 $s^2=c/V$，$0<c<2\log2$。在路径微分中保持 $s$ 固定，每个有限部分和均受 $|d\phi|/\phi\le s^2dV/(2-c)$ 控制，再取单调极限，得
$$
 \alpha_1=\tfrac12,\qquad \alpha_p\ge0,\qquad
 \sum_{p\ge1}c^{p-1}\alpha_p\le\frac1{2-c}.
$$
特别地，$\sum_{p\ge2}\alpha_p\le1/2$，取 $1<c<2\log2$ 还给出统一的阶数尾界。

给定路径终点 $J$，记 $V_{H,J}$、$V_{\psi,J}$ 分别为包络与指定归一化源的终点方差。终点标准化的 $2p$ 阶混合响应沿
$$
 s_p=(V/V_{H,J})^p
$$
绝对连续，密度绝对值至多 $C_p(\prod B_i)(V_{H,J}/V_{\psi,J})^p/p$；使用固定的 $V_{\psi,J}^{-p}$ 穿过整条路径。公式 (2) 同理，在 $s_1=V/V_{H,J}$ 时间中，$\mathbb E e^{it W_g/\sqrt{V_{\psi,J}}}$ 的密度绝对值至多 $(t^2B^2/2)(V_{H,J}/V_{\psi,J})$。两条比较路径的临界终点比值由固定窗与紧支包络估计一致控制。公共下模型在两端归一化后有二阶量 $O_{H,k}(1/\chi_{\lfloor R\rfloor})$；固定偶矩可用 Wick、特征函数可用 $|1-\phi(t)|\le t^2\mathbb E W_g^2/(2V_{\psi,J})$ 处理该端。方差速度为零的区段在 (1)–(2) 中贡献零。以上在有限自由盒计算，随后对整段积分按端点收敛即可穷尽。任意测度为 $\gamma$ 的方差区段对固定阶响应最多贡献 $C\gamma$，精细的响应无法集中在越来越短的区段。剩余任务是比较两个真实路径在同一方差分数的带符号密度积分；一致界已覆盖全阶与全部有限源。

## 整条几何网格上的比较

固定 $k\in\{2,3\}$、$R_j=k^j$ 以及一个紧支探针的固定偶矩（或一个固定特征响应）。将 $j$ 处两条单调路径按前述同一方差分数参数化。记 $I_j$ 为细端响应密度减粗端响应密度在 $[0,1]$ 的积分；每个 $j$ 先取自由盒穷尽，积分的极限由两个端点保证。对四阶原窗缺口，直接使用[装饰图式 (3)](decorated-bridge.md)，其密度属于 $[0,3]$。共同下模型的归一化偶矩或相对于一的特征响应为 $O(1/\chi_{R_j})$ 或更小。由装饰端点误差 (1)，原格距相邻增量与 $I_j$ 的差为 $O(R_j^{-1}+\chi_{R_j}^{-1/2})$。因此对任意 $m>n$，
\[
 \left|O_{k^m}-O_{k^n}-\sum_{j=n}^{m-1}I_j\right|
 \le C\sum_{j\ge n}(k^{-j}+\chi_{k^j}^{-1/2})\le C' k^{-2n/3} . \tag{3}
\]
这里 $O_A$ 表示在原模型尺度 $A$ 的同一个观测，末步只需已有 $\chi_A\gtrsim A^{4/3}$。这使 $\sup_{m>n}|\sum_{j=n}^{m-1}I_j|\to0$ 成为严格等价的格距 Cauchy 判据，两条网格各自检验即可。单个 $I_j\to0$ 仍容许非可求和的长期漂移。
