# 原 FK 交集给出的弱磁场检测门槛

在[局部白噪声观测](noisy-lattice-limit.md)的同一原格点上，记 $H_R=\sum_{|x|\le R}G(x)$、$B_R=\sum_{|x|\le R}G(x)^2$、$a_R=H_R^2/(\omega R^3 B_R)$，$\omega=4\pi/3$。以 $\phi_R=\sqrt{R^3/H_R}\,\sigma_{[Ru]}$ 表示格胞磁场。固定非零非负光滑紧支 $h$ 和立方 $D\supset\operatorname{supp}h$，用均值零、强度 $v>0$ 的独立白噪声观测 $W_v+t_R h\phi_R$ 的整个局部场。沿任何 $a_R\to0$ 的实际半径列，设 $K_R=\operatorname{Cov}(h\phi_R)|_{L^2(D)}$、$J_R=\|K_R\|_{\rm HS}$。则
\[
 J_R^2\sim \frac{\int h^4}{\omega a_R},\qquad
 \lim d_{\rm TV}\!\left(\mathcal L(W_v+t_R h\phi_R),\mathcal L(W_v)\right)
             = 2\Phi\!\left(\frac{\theta}{2\sqrt2}\right)-1,
 \qquad \frac{t_R^2 J_R}{v}\longrightarrow\theta\in[0,\infty].                \tag{1}
\]
$\Phi$ 为标准正态分布函数。若该比趋无穷，全变差趋一。因此临界信号强度为 $a_R^{1/4}$；其常数取决于 $h,v$。$B_R$ 是两份独立的实际 FK 原点簇在球中交集的期望质量。只用真实磁化两点核的一个二次统计在临界门槛达到最优判别率。本结论允许原磁化本身有不同的非高斯子列。

同一弱随机外场的对数配分函数已有[原均匀高斯环境的二次混沌展开 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/bd9ecd4b69113e8c7f7b19d49255e9278fabf5fd/research/critical-3d-ising-uniqueness-scale-path/work/gaussian-random-field.md)。在白噪声参考律下它就是本地观测的对数似然。下面给出所有信号强度的最优检验误差，以及直接用原自旋矩上盖得到的有限尺度行列式差。

## 格点偶矩和高斯似然的定量比较

选择每个非零格胞上的非负单位向量 $h\mathbf1_{\rm cell}/\|h\mathbf1_{\rm cell}\|_2$；这些正交向量张成全部信号。余下白噪声独立且在各输入律下相同。更一般地，写 $Y$ 为原自旋在若干非负探针上的实向量、$K=\mathbb E YY^\top$，$G_K$ 是同协方差高斯向量。用 $L_Y,L_G$ 分别表示 $W_v+tY,W_v+tG_K$ 相对 $W_v$ 的密度，设 $u=t^2/v$。当 $u\|K\|_{\rm op}<1$，有有限维上界
\[
 \|L_Y-L_G\|_2^2
    \le \det(I-u^2 K^2)^{-1/2}
                   -\exp\!\left(\tfrac12u^2\operatorname{Tr}K^2\right).        \tag{2}
\]
范数以白噪声律计算。对每组 $2k$ 个坐标标号（可重复），原零场矩 $S$ 被高斯 Wick 和 $W=\sum_\pi w_\pi$ 上盖，$w_\pi$ 是各配对两点核的积；GKS 给 $S\ge\max_\pi w_\pi$。各权非负，所以
\[
        (W-S)^2\le W^2-\sum_\pi w_\pi^2 .
\]
这是因为 $\sum w_\pi^2\le W\max w_\pi$。白噪声 Hermite 展开将左侧格点标号和乘 $u^{2k}/(2k)!$ 再按 $k$ 求和，准确给两密度的平方距离（奇矩均零）；见[密度的矩展开 (7)](local-covariance-noise.md)。每个配对的平方对标号求和等于 $(\operatorname{Tr}K^2)^k$，而高斯密度的平方范数为 $\det(I-u^2K^2)^{-1/2}$，由高斯积分直接得到。相加即证 (2)。平方可积也可先由同一逐阶上盖取得。

在实际格胞基上，$K_{ij}=H_R^{-1}\,h_i h_jG(i-j)$，其中 $h_i^2$ 为 $h^2$ 在第 $i$ 个格胞上的均值。固定倍数磁化率比较使 $\|K_R\|_{\rm op}\le C_h$。在 $J_R^2$ 的双和里，$|i-j|\ge\delta R$ 部分对每个固定 $\delta>0$ 总共至多 $C_{h,\delta}$，用 $G(i-j)\le C_{h,\delta}H_R/R^3$ 及支撑有界即可。对 $|i-j|\le\delta R$，$R^{-3}\sum_i h_i^2 h_{i+d}^2$，其中 $d$ 为固定格点位移，这个 $h^2$ 自相关，与 $\int h^4$ 的差至多 $C_h(\delta+R^{-1})$。同一环区界给 $B_{\delta R}/B_R\to1$，因为 $R^3B_R/H_R^2\to\infty$。先传极限再缩 $\delta$，得到 (1) 首式。

## 门槛处的整个局部统计试验

令 $z$ 为观测的格胞坐标除以 $\sqrt v$，定义
\[
       T_R=\frac{z^\top K_R z-\operatorname{Tr}K_R}{\sqrt2 J_R}.
\]
在零信号下 $T_R\Rightarrow N(0,1)$：对 $K_R$ 对角化后是独立中心化 $\chi^2_1$ 项的加权和，平方权重归一化、最大权重至多 $C_h/J_R\to0$。对任何固定 $\theta\ge0$，以 $u_R=t_R^2/v=\theta/J_R$ 选择信号，其在零信号律下的对数似然满足
\[
                    \log L_Y=\theta T_R/\sqrt2-\theta^2/4+o_{\Pr}(1).         \tag{3}
\]
同一 $T_R$ 同时用于全部固定参数。事实上 (2) 中对数行列式除去首项的误差至多 $C_\theta u_R^4\|K_R\|_{\rm op}^2 J_R^2=o(1)$，故真实似然与高斯似然在 $L^2$ 下趋近。写 $\lambda_j=u_R\kappa_j(K_R)$，在零信号的独立标准正态坐标中高斯对数似然为
\[
 -\tfrac12\sum_j\log(1+\lambda_j)
       +\tfrac12\sum_j\frac{\lambda_j}{1+\lambda_j}z_j^2 .
\]
$\max\lambda_j\to0$、$\sum\lambda_j^2=\theta^2$，展开后余下的确定误差为 $O(\theta^2\max\lambda_j)$、中心化二次误差方差为 $O(\sum\lambda_j^4)$。这证明高斯版本的 (3)，其极限似然几乎处处为正，故真实版本亦成立。所有估计对有界 $\theta$ 统一，允许 $u_RJ_R$ 仅趋于 $\theta$。似然的一致二阶矩界允许换测度，所以信号下 $T_R\Rightarrow N(\theta/\sqrt2,1)$。两固定参数 $\theta_1,\theta_2$ 的整个局部律，全变差趋于 $2\Phi(|\theta_1-\theta_2|/(2\sqrt2))-1$，由同时的似然收敛及一致可积性得到。以两个极限均值中点阈值化 $T_R$ 达到同一判别率。

当 $u_RJ_R\to\infty$，直接用 $z^\top K_R z$：均值相对零信号增加 $u_R J_R^2$，两侧方差至多 $2(1+u_R\|K_R\|_{\rm op})^2J_R^2$，由原格 GKS、四点配对和非负基上的[二次统计估计 (3)](local-covariance-noise.md)。均值差与标准差之比发散，给出 (1) 的无穷端点。$u_RJ_R\to0$ 时 (2) 或 (3) 给全变差趋零。

例如若实际球质量 $H_R\sim A R^{3/2}(\log R)^\beta$，$\beta>0$，则[球质量的协方差选择](spectral-band-selection.md)及[分离点一致收敛](../input/foundation.md)给 $G(x)\sim(3A/(8\pi)) |x|^{-3/2}(\log|x|)^\beta$，对方向一致（单位球上 $|u|^{-3/2}$ 的积分为 $8\pi/3$）。径向求和得
\[
            J_R^2\sim \frac{9\int h^4}{16\pi(2\beta+1)}\log R .
\]
在这个条件分支，$(\log R)^{-1/4}$ 强度上的检测功效由 (1) 定量给出；无需以 $A$ 校准。实际原模型的球质量是否遵从上述渐近仍待确定。
