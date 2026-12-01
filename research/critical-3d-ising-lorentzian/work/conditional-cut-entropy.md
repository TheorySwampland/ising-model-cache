# 有限磁码在稀疏子格之间的条件熵

设 $1<p<3/2$，$q(R)=R^{-p}\ell(R)$。在[真实过去制备、原自旋切面读回](spin-cut-readout.md)的 Riesz Gaussian 反设中，以 $W$ 为等概码字，$n\asymp M^2\log M$、$\log|\mathcal C|\asymp n$。给定[宏观磁报告](conditional-spin-cut-spectrum.md) $Y$ 后，可选实际正时间热平滑的切面码态，其与真实幺正制备的自旋测量分布可任意预定地接近（允许把原发送的截断误差计入）。对所有充分大 $M$，以 $D=[-AR,AR]^2\cap\Pi$，$A=A(M,Y)$ 足够大，平滑码有
$$
 \liminf_R I(W;\sigma_D\mid \sigma_{\Pi\setminus D},Y)\ge c M^2\log M .
 \tag{1}
$$
同时可将 $D$ 依格点的两个坐标模 $d_R$ 分色为子格 $B_\alpha$，$d_R^2\asymp_A R^2q(R)$，使
$$
 \sum_{\alpha} I(W;\sigma_{B_\alpha}\mid
                      \sigma_{\Pi\setminus B_\alpha},Y)
             \le C_{A,M,Y}\, Rq(R)\ \longrightarrow0 .
 \tag{2}
$$
每一色都可以有 $\asymp_A 1/q(R)$ 个微观自旋，所有颜色合在一起正是原盘。分别丢弃一整色的信息代价之和趋零。两式中的 $W$、磁报告和真实有限盘完全相同。以下先给不使用 Gaussian 假设的条件熵费用，再说明所取码态。

## 稀疏子格在实际外部环境下的熵费用

固定全层中两点 $u,v$ 以外的实际符号。两枚未定自旋的条件四格表，除中心层自身的横向耦合外，另有上下半空间各一份配分因子。将 $s_u,s_v$ 暂延至 $[-1,1]$，一份半空间的对数配分交叉导数是 $\beta_c^2$ 乘该有场半空间的 $((u,1),(v,1))$ 自旋截断二点。FKG 与任意有符号场的协方差比较将它逐场夹在零与 $\beta_c^2 G_{H_+}^{\rm f}((u,1),(v,1))$ 之间。积分两个变量的有限差，得两个条件值导致的 $u$ 单点条件律总变差至多
$$
       C_\beta\big(\mathbf1_{u\sim v}+G((u,0),(v,0))\big).
 \tag{3}
$$
从 log-odds 到概率只用 logistic 函数的一致 Lipschitz 性。该估计可在有限自由盒先作，固定边界自旋的半空间核由临界唯一性及任意场边界比较传到无限自由态；原单点有限能在全部单点条件律中保留。[真实边界 Hessian 的有限差](film-dirichlet-seam.md#两个镜面同时折叠) · [Ding–Song–Sun 的逐场二点比较](https://arxiv.org/abs/2107.09243)

取 $d_R=\lceil C_A R\sqrt{q(R)}\rceil$。在任一色的点 $u$，(3) 在其他同色点上的行和至多 $C'_A R^2q(R)/d_R^2$，列和有同一界。确实第 $j$ 个同色方壳至多 $Cj$ 点，二点上盖为 $Cq(cj d_R)$，在 $j d_R\le 2AR$ 以指数 $p+\eta<2$ 作 Potter 求和即可。选 $C_A$ 足够大，谱范数至多 $1/2$。因此，在整个色外任一真实钉扎下，每份色内条件律都有与格距、格点数和外部符号无关的对数 Sobolev 界
$$
 \operatorname{Ent}_\mu(g^2)
    \le C_\beta\sum_{x\in B_\alpha}
                  E_\mu\operatorname{Var}_\mu(g\mid\sigma_{B_\alpha\setminus x}).
 \tag{4}
$$
这里用有限字母全条件律有正下界及 Dobrushin 影响矩阵的 $\ell^2$ 范数小于一，先作熵的近似张量化，再用有统一下界的二点对数 Sobolev 不等式。若另给报告 $y$，密度只乘 $\rho_y(X_R)$，其最大与最小比一致有限，(4) 至多多出这个比值。具体地，熵由 $\inf_{a>0}E[g^2\log(g^2/a)-g^2+a]$ 比较，每枚条件方差积分由对去一位函数取最小平方误差比较。[Marton 的离散乘积空间定理](https://arxiv.org/abs/1507.02803)

若各码字在全平面有实非负归一波函数 $u_w$，其构型密度为 $u_w^2d\pi$。对 $\mathcal B_\alpha=\sigma(\sigma_{\Pi\setminus B_\alpha},Y)$，以真实零场条件律作共同参照，KL 链式法则给
$$
 I(W;\sigma_{B_\alpha}\mid\mathcal B_\alpha)
 \le \sum_w P(W=w)\,E_{\pi,Y}\operatorname{Ent}(u_w^2\mid\mathcal B_\alpha).
$$
右端是将每个码字的条件 KL 取平均，再加上码混合本身的条件 KL，因此也是直接的相对熵上盖。将 (4) 代入，对全部颜色求和后每个原格点只收费一次。再以给定 $Y$ 只降低平均条件方差，得
$$
 \sum_\alpha I(W;\sigma_{B_\alpha}\mid\mathcal B_\alpha)
    \le C_{\beta,Y}\sum_w P(W=w)\sum_{x\in D}
                    E_\pi\operatorname{Var}(u_w\mid\sigma_{\Pi\setminus x}).
 \tag{5}
$$
此式对任意这样一组正层态成立。

## 码态的真实热平滑与联合条件信息

在每个固定 $M$ 的有限码本中，取[正切面近似](spin-cut-readout.md#原切面的正向量)
$g_w=E[F_w\mid\sigma_\Pi]/\|E[F_w\mid\sigma_\Pi]\|_2$，其中 $F_w$ 是严格未来一枚有限欧氏磁源的有界正 Lipschitz 函数。每个真实过去制备态可在整体相位后接近该函数，允许原有限程序的截断误差。由于码本在取格极限前固定，宏观能量谱紧性给 $s=s(M)>0$ 足够小，使
$$
           u_w=T^k g_w/\|T^k g_w\|,\qquad k=\max(1,\lfloor sR\rfloor),
$$
对全部码字只多花任给的小范数距离。确实在固定高概率的紧能窗上 $e^{-sE}$ 一致趋于一，其余付谱尾；近似与理想光滑态的差可在此前控制。整数热迭代保持正性，且仅将 $F_w$ 的未来插入整体平移 $k$ 步。有限码字的固定成功率和真能窗质量可保到任给的小精度。

在原一步 Dirichlet 不等式中取 $T^{k-1}g_w$ 为输入，
$$
 \sum_{x\in D}E_\pi\operatorname{Var}(u_w\mid\sigma_{\Pi\setminus x})
   \le C_\beta S_\partial(D)
       \frac{\|T^{k-1}g_w\|^2-\|T^kg_w\|^2}{\|T^kg_w\|^2}
   \le C_{A,s}Rq(R).
$$
最后一式在谱上用 $\sup_{0\le z\le1}(1-z^2)z^{2(k-1)}\le C/k$，归一分母有正下界，且 $S_\partial(D)\le C_A R^2q(R)$。代入 (5) 即得 (2)。这里的消失速率用于实际热平滑码；单靠固定精度的幺正态近似无法把它逐颜色求和后传回未平滑码。[原单步的全部低能扰动费用，式 (20)](local-magnetic-shear.md#全部洛伦兹低能态的切片扰动费用)

为证 (1)，未平滑的真实制备在全原平面有 $cn$ 的互信息，而任意给定的宏观磁报告在 Gaussian 极限只能读取 $CM^2[1+\log\log M]$。后一界对固定的报告通过其有界仪器概率和尖层联合极限传回真实格点。不同磁态或者不同自旋概率若总变差至多 $\delta$，有限码字的条件熵差至多 $2\delta\log|\mathcal C|+2h_{\rm bin}(\delta)$，可用耦合错配指示并作熵链式分解。取平滑精度足够高，两份信息间仍留 $c'n$。

还须排除由外部自旋与报告共同解码。每个 $u_w^2$ 恰为归一后的一枚正未来函数乘其时间反射对整面的条件期望。故对原外部的 $E_\pi[u_w^2\rho_y(X_R)\mid\sigma_{\Pi\setminus D}]$ 可使用[四竖面的内磁预测界，式 (1)](conditional-spin-cut-spectrum.md#盘外全部自旋对固定内磁实验的预测)。乘积有界、对有限个内磁读数 Lipschitz，归一分母在固定码本有正下界。先固定 $M$、全部近似及报告，再选 $A$ 足够大，于所有充分大的 $R$，真实 $(W,Y,\sigma_{\Pi\setminus D})$ 的联合律在总变差中任意接近 $(W,Y)$ 边际与零场外部边际的独立乘积。有限 $W$ 的条件熵连续性遂给 $I(W;\sigma_{\Pi\setminus D},Y)\le I(W;Y)+o_\delta(n)$（$\delta$ 是可预定的小近似精度）。由整面信息减去此项即得 (1)。

式 (2) 给在知道其他所有色时每一色尚能独立携带的信息以上盖。由 (1)，去掉“其他所有色”的联合条件后仍可存在大量跨色依赖。要给整个原切面以 $o(M^2\log M)$ 的条件熵上盖，还需控制这些跨色依赖，或在典型环境中排除[条件慢谱的高重数](conditional-spin-cut-spectrum.md)。
