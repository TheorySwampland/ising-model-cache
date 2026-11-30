# 原单层撤场至少需要对数倍的时间才能耗散固定比例制备熵

2026-11-30，作者推导。在 \(p_*<3/2\) 的严格二点记录上，用自由盒内的二点函数校准竖键，取任意 \(0<\gamma_-\le\gamma_R\le\gamma_+<\infty\)。制备两层，冻结第二层，再让第一层运行原零场速率一热浴。要耗散初始条件熵的固定比例，真实时间至少为 \(cJ_R\log R\)，其中 \(J_R=\chi_R^2/R^3\)。这个结论对原单层 Binder 缺口的大小没有假设。[初始实验、自由盒的规定及熵恒等式](block-entropy.md)

## 独立平衡中的重叠几乎冻结

沿用自由块 \(\Gamma=Q_{MR}\) 的归一化、单层自由律 \(\mu\)、\(G_{ij}=\mu(\sigma_i\sigma_j)\)、\(w_i=a_i/(Ga)_i\) 和 \(O=\sum_i w_i\sigma_i\tau_i\)。在两份独立原平衡态 \(\pi=\mu\otimes\mu\) 中，固定 \(\tau\)，只更新 \(\sigma\)，写 \(P_t\) 为该单层半群。以下也以 \(\pi\) 表示这条平稳参考路径的概率。令 \(G_t(i,j)=\langle\sigma_i,P_t\sigma_j\rangle_\mu\)。有
\[
 \mathbb E_\pi (O_t-O_0)^2
       =2\sum_{ij}w_iw_jG_{ij}[G_{ij}-G_t(i,j)].                     \tag{1}
\]
吸引性及 FKG 给 \(G_t(i,j)\ge0\)。此外 \(-\partial_t G_t(i,j)\) 等于两枚递增函数 \(P_{t/2}\sigma_i,P_{t/2}\sigma_j\) 的热浴 Dirichlet 配对。给定其余自旋时，单个二值坐标上的这个配对逐项非负。因此 \(0\le G_t\le G\) 逐项成立。

取严格记录包络中的 \(p_*<p<3/2\) 及 \(h_R=\chi_R/R^3\)。自由盒的 \(w_i\le C/\chi_R\)，并可用全格的 \(G_{ij}\le C h_R[R/(1+|i-j|)]^p\) 上盖整个支撑。故 (1) 中端点距离不超过 \(\ell\le R\) 的部分至多 \(C(\ell/R)^{3-2p}\)。这一步保留了原格点两条磁腿的平方。[严格二点包络与双腿空间和](response-intersection.md) · [自由块及原态的比较](dynamic-wick-square.md)

对于单个距离 \(r\ge1\) 的端点对有
\[
  |G_{ij}-G_t(i,j)|\le C[e^{-c r}+\exp(-c r^2/(1+t))].              \tag{2}
\]
简述实际热浴的证明。短时 \(-\partial_uG_u(i,j)\) 只用到 \(P_u\sigma_j\) 在 \(i\) 处的单点振幅。沿 Poisson 更新图，传播至少需要 \(r\) 次相邻的有序更新；所有路径的阶乘尾使任给 \(A\) 时，\(u\le c_A r\) 的差至多 \(C_Ae^{-Ar}\)。再令 \(n=\max(1,\lceil t\rceil)\)、\(P=P_{t/n}\)，将 \(P^n\) 展开成 \(T_k(2P-I)\) 的正混合，其中次数 \(k\) 为 \(2n\) 个公平符号之和的绝对值除以二。这由 \(\cos^{2n}(\theta/2)\) 的 Fourier 展开得到。\(k\le c_A r\) 时多项式系数绝对值和至多 \(7^k\)，其在 \(1\) 处取一，对各次幂使用短时差即可。其余次数的概率至多 \(2e^{-c r^2/n}\)，每个多项式在谱上的绝对值至多一。有限自由边界只会减少可能的传播路径。[已有的原热浴时空比较](memory-response.md)

经典红外上界给 \(J_R\le CR\)。在 \(0\le T\le J_R\log R\) 统一取 \(\ell=\lceil R^{3/4}\rceil\)。远对的权重总和至多多项式量，(2) 的指数小误差可全部吸收，于是
\[
 \sup_{T\le J_R\log R}\mathbb E_\pi (O_T-O_0)^2\le C R^{-\alpha},
                \qquad \alpha=(3-2p)/4>0 .                            \tag{3}
\]

## 真正释放路径的熵预算

取 \(D=O_0-O_T\)、\(K=\max(1,T/J_R)\)。在参考过程固定 \(\tau\)，平稳可逆性将 \(D\) 表为正、反向 Dynkin 鞅之差的一半。跳幅至多 \(2w_{\max}\)，可预测平方变差至多 \(4T\sum w_i^2\le CK\)。逐跳指数鞅和 Cauchy–Schwarz 给出
\[
     \mathbb E_\pi e^{b|D|}\le 2 e^{Cb^2K}
            \qquad (|b|w_{\max}\le c,\ b\ge0).                       \tag{4}
\]
常数一致于冻结的 \(\tau\)。这是对真实时间增量的指数矩。静态单个重叠的两尾即使都很长，也不进入 (4)。

令 \(a=R^{-\alpha/4}\)。(3) 给 \(\pi(|D|>a)\le C R^{-\alpha/2}\)。在这个小概率事件上以 Cauchy–Schwarz 联用 (4)，其余事件上直接取 \(e^{ba}\)。选择 \(b=\epsilon\sqrt{\log R/K}\)，其中 \(\epsilon>0\) 足够小，使 \(\mathbb E_\pi e^{b|D|}\le C\)。严格记录上 \(w_{\max}\le C/\chi_R\ll1/\sqrt{\log R}\)，故 (4) 对 \(2b\) 亦适用。这里使用的两条估计具有不同作用：原磁腿的时空传播给负幂小的事件概率，局域热浴的跳幅控制这个事件上的指数权重。

在真正制备 \(\nu=Z(\gamma)^{-1}e^{\gamma O}\pi\) 下撤场时，给定初态后使用与 \(\pi\) 相同的路径核。两条路径律的相对熵恰为 \(H_{\rm pair}={\rm KL}(\nu\Vert\pi)\)。令 \(H_T\) 是冻结第二层后，第一层在 \(T\) 时相对其零场自由律的平均条件熵。分层对称给 \(H_{\rm pair}\le2H_0\)。熵变分界和真实的 Gibbs 制备恒等式于是给
\[
 0\le H_0-H_T\le\gamma\,\mathbb E_\nu D
       \le C (H_0+1)\sqrt{\frac{\max(1,T/J_R)}{\log R}} .             \tag{5}
\]
在使用熵变分界时可以直接测 \(|D|\)，无需假设逐条轨迹的符号。

最后，\(H_0\) 对上述全部 \(\gamma\) 有统一正下界。写 \(\psi(u)=\log\mathbb E_\pi e^{uO}\)，则 \(\psi''(0)={\rm Tr}[(W^{1/2}GW^{1/2})^2]\ge1\)，因为主特征值为一。在零点附近 \(\psi'''\) 由统一的亚临界 Wick 行列式界控制，故在一小段固定区间内 \(\psi''\ge1/2\)。于是 \(H_{\rm pair}=\int_0^\gamma u\psi''(u)\,du\ge c(\gamma_-)>0\)，再用 \(H_0\ge H_{\rm pair}/2\) 即得。[主特征值与严格记录上的行列式界](vertical-response.md)

因此，对固定 \(K_0>0\)，\((H_0-H_{K_0J_R})/H_0\le C_{K_0}/\sqrt{\log R}\)。更一般，\(T=o(J_R\log R)\) 时这个比例趋零。若其至少为固定的 \(\eta>0\)，则充分大尺度上 \(T\ge c_\eta J_R\log R\)；当 \(T>J_R\log R\) 时此结论直接成立。这排除了[单层熵检验 (8)](block-entropy.md) 在既定时钟上触发的可能。原四阶缺口仍待决定，空间分辨的条件信息与更长时间的熵损失仍可不同。
