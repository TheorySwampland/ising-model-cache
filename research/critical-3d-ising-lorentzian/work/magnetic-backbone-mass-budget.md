# 全尺度上原磁骨架的平均质量与临界热响应

采用旧稿的完整正空间模板 $w(x)=\exp[-|x|^2/(2R^2)]$，源函数形状固定。写 $F=G*w$、$\lambda=F(0)$、$V=G(w,w)$、$\mathcal B=\sum_z e^{-|z|^2/(4R^2)}G(z)^2$、$\mathcal A=\lambda^2/R^3$、$\delta=-\kappa_4(M(w)^4)/(2V^2)$，均在原精确临界无限自由态。$\mathcal A\le C\mathcal B$、$V\asymp R^3\lambda$、$\lambda w\le F\le\lambda$。第一式是带 Gaussian 权的 Cauchy–Schwarz，其余式及下文的原源律、容量、单色奇分量包含均直接采用旧稿。在两端按 $w(a)w(b)G(a,b)/V$ 混合的一份 $ab$ 原电流上取有序奇边骨架 $\gamma$，端点重合时保留该单点。固定大常数 $K$ 和 $Q=Q_{\lceil KR\rceil}$，令 $f_R=E|V(\gamma)\cap Q|/\lambda$，各顶点至多计一次。[旧稿 NMT1–4、NMT9](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md)

每个充分大 $R$、无额外指数或跨尺度增长假设，均有
$$
          \delta\ge c_K\,\frac{\mathcal A}{\mathcal B}
                      \frac{f_R}{\log(2+1/f_R)} .                      \tag{1}
$$
也可用真正的冷态易感率支付同一读数。取固定小 $\varepsilon>0$，以 $\chi(\beta(u_R))=\varepsilon\lambda$ 选 $u_R>0$，$\tanh\beta(u)=e^{-u}\tanh\beta_c$、$H_R=\max(1,u_R\lambda)$。则
$$
    \delta\ge c\,\frac{\mathcal A}{\mathcal B H_R\log(2+H_R)}
           \ \ge c'\frac{\lambda^2}
                      {R^3\mathcal B^2\log(2+\mathcal B)} .             \tag{2}
$$
旧 NMT7 用整个奇边分量的随机质量与二访能量给 $\lambda^2/(R^3\mathcal B^3)$ 的高概率容量下界。(1)–(2) 给平均四点下界，保留的是有序骨架本身的平均质量和同一张记录上各点的磁势。原完整奇分量的高概率陈述仍直接用旧稿。

## 在原骨架访问点上清去高磁势

对 $v\in Q$ 计算 $S_v=\sum_{z\in V(\gamma)\cap Q}G(v,z)$。任意有序互异站点 $z_1,\ldots,z_k$ 被依次首次访问的上界，其两条外磁腿现在恰由 $F(z_1)F(z_k)/V\le\lambda^2/V$ 支付。其余按原骨架的首次到点和自由域单调性仍给沿序列的磁腿乘积。$Q$ 中的加权行和 $\sup_{b,v\in Q}\sum_{z\in Q}G(b,z)G(v,z)\le C_K\mathcal B$。在列表中标定 $v$ 的位置，两侧依次付这份行和。于是前稿 (2) 的有序子集推导直接给
$$
              \Pr\{v\in V(\gamma),\ S_v>C_K\mathcal B t\}
                    \le C(\lambda^2/V)e^{-t},\qquad t\ge1.           \tag{3}
$$
这里改用完整体源后，上式既允许 $v$ 在端点窗口内，也允许两端重合。零步骨架对一个标点用同一外磁腿上界，对两个互异标点的事件没有贡献。[单枚标定访问点的指数矩 (2)](endpoint-retarded-backbone.md#一条有序磁骨架上标定一枚访问点)

(3) 在 $Q$ 求和给坏点期望至多 $C_K\lambda e^{-t}$，也有 $0<f_R\le C_K$。取 $t=C_K'\log(2+1/f_R)$，保有期望至少 $f_R\lambda/2$ 个好点。每份记录在这些好点上放单位格点权重，计数为 $N$；$N=0$ 时取零。旧 NMT3 的容量下盖现在是
$$
       c_R(S_{\rm odd})\ge
        \frac{(\inf_{Q}F)^2}{V}\frac{N}{C_K\mathcal B t},
$$
因为试探电荷在真实奇分量内，且每个好点对同一份全部好点的磁势至多 $C_K\mathcal B t$。取期望，使用 $\inf_Q F\ge c_K\lambda$ 及旧 $E c_R(S_{\rm odd})\le2\delta$，就是 (1)。整个证明只以第一次访问标点时的剩图磁腿上盖，不需预设 $N$ 的任何分位数。[旧 NMT3 的正容量及相遇比较](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md)

对有序骨架用逐条 $\rho_c(\gamma)e^{-u|\gamma|}\le\rho_{\beta(u)}(\gamma)$，步数至多 $6|V(\gamma)|$。全源软腿在冷态有 $G_{\beta(u)}(w,w)\le\|w\|_2^2\chi(\beta(u))$。因此对 $n=\lfloor1/u_R\rfloor$，全骨架少于 $n$ 站的概率至多 $C e^6\varepsilon$。旧 NMT4 已给包含骨架的整个奇分量落在 $Q$ 的一致高概率。先定小 $\varepsilon$、大 $K$，便有 $f_R\ge c/H_R$。旧 NMT17 还给 $\chi(\beta(u))\le C[\mathcal B/u+(\lambda/R^2)^3/u^2]$；取 $u=C_\varepsilon\mathcal B/\lambda$ 及 $\mathcal A\le C\mathcal B$ 可使右侧至多 $\varepsilon\lambda$，故 $H_R\le C_\varepsilon\mathcal B$。这里 $\mathcal B/\lambda\to0$ 可由 $G(z)\to0$、固定倍率的 $\lambda$ 比较与 $\lambda\to\infty$ 分内外求和得到。由 (1) 得 (2)。[骨架的真实降温比较 (4) 前](film-pressure-bound.md#每个分量只交给磁试验一枚反足标记) · [旧 NMT17 在同一物理温度的易感率界](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md)

## 原临界键的导数和真实附着点

在同一带源电流上叠加独立原真空。设 $P_Q$ 为 $Q$ 内删掉整条物理键会隔开 $a,b$ 的键数。它们全在单色骨架上，故 $E P_Q\le6 f_R\lambda$。将 $Q$ 内键的无量纲耦合一齐增加 $t$，盒外仍取 $\beta_c$，令 $D_Q=\partial_t\log G_t(w,w)|_{t=0}$。原单键割桥恒等式给 $E P_Q=(\sinh\beta_c\cosh\beta_c)D_Q$。在 (1) 中可直接以 $c D_Q/\lambda$ 代替 $f_R$。例如在 $\mathcal A/\mathcal B\ge c_0$ 的子列，若磁化趋于高斯且 $\delta\to0$，则
$$
       E|V(\gamma)\cap Q|+D_Q
                       \le C_K\lambda\,\delta\log(2+1/\delta).        \tag{4}
$$
在严格平方可积记录上 $\mathcal B\le C\mathcal A$ 由过去的平方核行和给出，Gaussian 正模板的固定外壳仍由其指数尾支配。$D_Q$ 可先在有限自由图中作导数，固定 $R,t=0$ 的每键协方差及软外端经控制收敛传给无限态。这是精确临界点附近的真实局部温度响应。[原桥的逐键恒等式 (1)](magnetic-current-bridge.md#切去一份电流单位) · [严格平方记录的平方行和](two-site-vacuum-center.md#用原热键支付两个近端归一)

同一单色骨架给增广源分量 $K_*$ 的访问点一个物理解释。以未归一权 $\sum_{z\in K_*\cap Q}1$ 取样并标出 $z$，它的总质量是 $\sum_{z\in Q}F(z)^2/V\asymp_K\lambda$。给定骨架的完整检查前缀（直到 $b$），已查边集为 $I_\gamma$，每条已查边都接在 $\gamma$ 的某站。第一色在 $D=H-I_\gamma$ 上余下的是一份真无源电流，第二色仍是独立的全图真空。在增广分量中由 $z$ 通往 $\gamma$，一定可以只用 $D$ 内的总整数占据，先抵达 $V(\gamma)$ 的一格邻域；$z$ 已在邻域时允许空路。对确定 $v$，该剩余双流在 $D$ 内连通 $z,v$ 的概率恰为 $G_D(z,v)G_H(z,v)$，由大小图换源在 $D$ 内的可换单位路得到。给定 $\gamma$ 后两图已确定。[有序骨架的原余图](first-backbone-meeting.md#在相遇点发出四条原磁腿) · [大小图的电流换源](https://arxiv.org/html/1912.07973v4#S3)

若只取距 $z$ 至多 $r\le R$ 的实际邻域附着站 $v$，上述概率之和至多 $\sum_v G_H(z,v)^2$，$v$ 限于这两项约束。每个在 $Q+Q_{r+1}$ 的骨架站只产生至多七枚 $v$。对 $z$ 求和及按原律取期望，再除真实标记总质量，得
$$
 \Pr_{\rm visit}\{\text{存在距 }z\text{ 不超过 }r
                   \text{ 的可达骨架邻点}\}
       \le C_K\, f_R(K+2)\sum_{|x|_\infty\le r}G(x)^2 .              \tag{5}
$$
此处 $f_R(K+2)$ 表在固定更大盒中计算同一骨架的归一平均站数。若全高斯严格记录上右边的平方和乘 $\delta\log(2+1/\delta)$ 趋零，则典型的真实标记在余流中只能经更远的骨架邻点接上。标记仍属于完整有源分量。

对达到 $1<p_*<3/2$ 且已有热窗发散的全高斯记录，另有
$$
                   \mathcal A_R\,\delta_R\log(2+1/\delta_R)
                                         \longrightarrow\infty .       \tag{6}
$$
确实在那一列，两个归一概率外源 $g_1,g_2$ 的最近邻定向热响应之和 $\sum_{e\subset Q}\operatorname{Cov}(\sigma_e,M(g_1)M(g_2))$ 发散。$w/\sum w$ 在它们的固定宏观支撑逐点支配 $c g_i$，逐外端热协方差非负。把左侧外磁源换成两枚 $w/\sum w$ 后仍发散。所得总响应等于 $[V/(\sum w)^2]D_Q\asymp(\lambda/R^3)D_Q$，再用 (4) 即得 (6)。原全高斯反设对 Gaussian 模板的矩传递可由紧截、Gaussian 权尾的方差上盖和 Wick 矩界得到。这个发散尚未迫使 $D_Q/\lambda$ 有正下极限。[严格记录的最近邻原热窗与概率外源](two-site-thermal-collision.md)
