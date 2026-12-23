# 临界带源奇分量经过的小盒必须容纳多少奇边

在自由盒 $\Gamma=Q_{MR}$ 取[四枚磁化源](tetrahedron-contact.md)中的红色跨区配对。两端点均为距面至少 $\delta R$ 的内点，彼此的无穷范数距离至少 $dR$，$\delta,d>0$ 固定。$S$ 是真实带源电流中连接两端的整个奇边分量，$\xi$ 是其奇边集。$R$ 取原 SQ 半径。对访问点 $x\in S$ 和格点盒 $U=x+Q_r$，记 $m_x(r)=|\xi\cap E(U)|$，只数两端均在盒内的奇边。

假设全格临界二点满足 $G(z)\le C(1+|z|_\infty)^{-p}$，$5/4<p<3/2$。对每个固定 $D>0$，有 $c,C_D>0$，使概率至少 $1-O(R^{-D})$ 的记录同时满足

$$
m_x(r)\ge c\,\frac{r^{\alpha}}{(\log R)^{\alpha-1}},
\qquad \alpha=\frac{2p}{5-2p}, \qquad
x\in S,\quad C_D\log R\le r\le d R/4. \tag{1}
$$

若全尺度上包络可取 $p=3/2$，则在 $(\log R)^2\le r\le dR/4$ 有

$$
m_x(r)\ge c\,\frac{r^{3/2}}{\sqrt{\log R}\,\log(2+r)}. \tag{2}
$$

常数允许依赖 $D,p$ 和几何。若 $p_*=\liminf_n[-\log G(ne_1)]/\log n>5/4$，任意 $5/4<p<\min(p_*,3/2)$ 都可代入 (1)。若存在无界的 SQ 子列使 $R^{3/2}h_R$ 有界，则其内尺度上包络在固定 $z$ 处取 $R\to\infty$ 给出 (2) 所需的全格上界。单独 $p_*=3/2$ 只保证严格较小的幂。

## 访问迫使冷区出现长连接

先固定实际的红端点 $a,b$。[内盒任意两点下界](interior-point-correlation.md)给 $G_\Gamma(a,b)\ge c_{\delta,M}h_R$，$h_R\gtrsim R^{-3/2}$。在 $E(U)\cap E(\Gamma)$ 上把 $t_c=\tanh\beta_c$ 换为 $t_c e^{-u}$，其余键保持原值。齐次冷区耦合记为 $\beta(u)=\operatorname{arctanh}(t_ce^{-u})$，$\beta_c-\beta(u)\asymp u$ 于 $0<u\le u_0$。完整记录的未归一化权重为 $t^\xi Z_{\rm ev}(\Gamma\setminus S)/Z_{\rm ev}(\Gamma)$。任意选定键减弱时，后一个比值增大或不变。这源于 GKS 的偶图边占据导数比较。因此对原模型中的事件 $x\in S,\ m_x(r)\le m$，其未归一化质量至多是混合耦合下 $x\in S$ 的未归一化质量乘 $e^{um}$。比较对每条记录逐项成立，允许保留访问点指示函数。[完整记录的局部衰减比较](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/native-component-laplace.md)

混合耦合的自由 FK 模型满足 $G_{\Gamma,u}(a,b)=\phi_{\Gamma,u}(a\leftrightarrow b)$。条件于两端连通后，在开放边中均匀取边界为 $\{a,b\}$ 的模二边集就抽到了真实奇边图。因为 $2r<|a-b|_\infty$，至少一端在 $U$ 外。若 $x\in S$，从 $x$ 到这端的奇边路径必先到 $\partial U$。因此将混合耦合的未归一化访问质量上界为无条件 FK 事件 $\{x\leftrightarrow\partial U\text{ in }U\}$ 的概率。条件于 $U$ 外边，内边由冷耦合且边界全接线的 FK 盒从上支配。$U$ 若超出 $\Gamma$，先以自由域单调性扩到包含整个 $U$ 的大有限图，并在整个 $U$ 内保留冷耦合。[奇边与 FK 的联合构造](translated-path.md)

接线边界的一臂概率等于冷 Ising 盒的正边界磁化。钉住外层以后，内盒为带非负边界场的 Ising 模型，该场各项 $\le6\beta_c$。沿边界场从零积分，GHS 将每项响应上界为内盒的零场自由二点。GKS 再将后者上界为全格冷二点。于是对 $r\ge3$，

$$
\mathbb P_{\Gamma,c}^{ab}\{x\in S,\ m_x(r)\le m\}
\le C h_R^{-1} r^2 \exp\{um-cr/\ell(\beta(u))\}. \tag{3}
$$

这里 $\ell$ 是齐次模型的 sharp length。已证的近临界比较在全格幂上包络下给 $\ell(\beta(u))\le C u^{-1/\alpha}$。端点 $p=3/2$ 时给 $C u^{-2/3}[\log(1/u)]^{2/3}$。所用外部三维输入为 sharp length 内的二点下界及 sharp length 外的指数衰减。[冷侧长度推导式 (10)–(17)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-2/msg/current-local-growth.md) · [Duminil-Copin–Panis，定理 1.3 与式 (1.11)](https://arxiv.org/html/2404.05700v2)

取 $u=(K\log R/r)^\alpha$，$m=\lfloor\log R/u\rfloor$。固定足够大的 $K=K(D)$ 后，提高 $C_D$ 使 $u\le u_0$。在 (3) 中 $r/\ell\ge cK\log R$，足以支付 $h_R^{-1}$、边面积，以及对 $O_M(R^3)$ 个中心和 $O(R)$ 个整数半径的并集。端点情形取 $u=(K\log R/r)^{3/2}\log(2+r)$，因 $\log(1/u)\le C\log(2+r)$ 仍有相同指数增益，取 $r\ge(\log R)^2$ 保证 $u\le u_0$。得到 (1)、(2)，随后按原二点权重混合端点。全事件的多项式小误差对每对端点一致。$m_x(r)\le3|S\cap U|$ 也给出顶点数的下界。

## 局部横向厚度

对同一红色磁化源混合，[全阶局部占据矩式 (3)](tetrahedron-occupation.md)给出以下同时上界。以每个二进尺度 $t$ 的格盒及固定倍扩大盒覆盖 $\Gamma$，则

$$
|S\cap B|\le C_D(\log R)^2\,t^{3-p} \tag{4}
$$

以概率 $1-O(R^{-D})$ 对所有这些盒成立。确实，同一尺度的 $m$ 阶矩总和至多 $C D_m\lambda_R\chi_{Ct}^{m-1}$，$\lambda_R\le C_M R^3$，$D_m^{1/(m-1)}\le C m^2$。取 $m=\lceil\log R\rceil$，在 Markov 不等式中增大阈值常数以支付 $R^3$ 和尺度数，再用 $\chi_{Ct}\le C t^{3-p}$。此上界在原端点混合中使用，(1) 的端点一致性允许两者取交。

假设 $S\cap(x+Q_r)$ 全在某条直线宽 $w\ge1$ 的管内。对 $w\le r$，这段管只交 $O(1+r/w)$ 枚边长在 $[w,2w]$ 的二进盒，方向和位置可在看过记录后选择。在 (4) 中求和并与 (1) 比较给

$$
w\ \ge\ c
\left(\frac{r^{\alpha-1}}{(\log R)^{\alpha+1}}\right)^{1/(2-p)}. \tag{5}
$$

若 $p=3/2$ 满足上述全尺度假设，用 (2) 得 $w\ge c\,r/[(\log R)^5\log^2(2+r)]$。对于 $w>r$ 两个下界自动成立。于是任何一次访问在所述介观尺度都带着局部质量；在端点包络分支，任何可以包下它的直管仅能比该尺度窄一个对数幂。均匀于所有访问点使这项结论也适用于观察电流以后才选定的盒。把局部质量分配成对实际二点核有 $O(h_R)$ 能量的单位电荷仍需估计。
