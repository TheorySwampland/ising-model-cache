# 原球参与比的临界对数系数有严格间隙

取临界、零场、三维最近邻 Ising 无限自由态。在**欧氏格球**记 $H_R=\sum_{|x|\le R}G(x)$、$B_R^{\rm E}=\sum_{|x|\le R}G(x)^2$，$\omega=4\pi/3$，$c_R=H_R^2/(\omega R^3 B_R^{\rm E})$。有固定模型常数 $\delta,\epsilon>0$，使
$$
 \liminf_{X\to\infty}\frac{1}{\log\log X}
 \int_{3}^{X}
 \left[(\log R)c_R-\frac43-\delta\right]_+
               \frac{dR}{R\log R}\ \ge\ \epsilon .                    \tag{1}
$$
特别 $\limsup_R(\log R)c_R>4/3$，且与 $4/3$ 有固定间隙。若 $(\log R)c_R$ 最终有固定上界 $K$，则 $(\log R)c_R>4/3+\delta$ 的半径在 $dR/(R\log R)$ 下有正下密度；(1) 本身允许高值集中在稀疏尺度。整个结论不预设正则变化或 $p_*=3/2$。

推导使用[原格点 Yukawa 展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)及[真实平方泡增长环数的上界 (1)](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)，保留两项仓内研究输入的证明状态。后者在每个给定截止用原电流环、删域和非仿射逆谱配对比较四点，以下直接使用其对全部充分大前缀的原模型不等式。单独施加正径向谱不能给出 (1)。

## 在参与比低于门槛的尺度上积分

沿用[同球振幅](participation-amplitude.md)的连续径向核。置 $u=\log R$，$t=e^{3u}$，
$$
 f(t)=L(t^{1/3})/(4\pi t^{1/3}),\quad
 F(t)=\int_0^t f(s)ds,\quad J(t)=\int_0^t f(s)^2ds,\quad
 \mathcal B(u)=\omega J(e^{3u}),\quad
 C(u)=F(t)^2/[t J(t)],\quad y(u)=tf(t)/F(t).
$$
$L>0$ 是有限正质量谱的 Laplace 变换，故 $f>0$，上述积分在零处有限。原格绝对余项及单位格胞比较给 $H_R=\omega F(R^3)+O(R)$、$B_R^{\rm E}=\mathcal B(\log R)+O(\log(2+R))$。真实的 $H_R\gtrsim R^{4/3}$ 及 $B_R^{\rm E}/\log R\to\infty$ 使
$$
             c_R/C(\log R)\to1,\qquad B_R^{\rm E}/\mathcal B(\log R)\to1 .
                                                                        \tag{2}
$$
这里仅需相对误差趋零，无需对其在无限区间求和。[临界球质量与平方泡下界](../../critical-3d-ising-uniqueness-scale-path/work/bubble-coulomb-loss.md) · [超对数平方泡](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

撇表示对 $u$ 微分。$L$ 递减使 $F(t)\ge(3/2)t f(t)$，所以 $0<y\le2/3$；Cauchy–Schwarz 给 $0<C\le1$。写 $P=(\log C)'$，有
$$
 (\log\mathcal B)'=3Cy^2,\qquad P=3(2y-1-Cy^2),\qquad
 y'=y[\,2+RL'(R)/L(R)-3y\,]\le1/3 .
$$
最后一步用 $\max_{y\ge0}y(2-3y)=1/3$。因此 $|P|\le C_0$，并有单侧曲率界
$$
 P'=6(1-Cy)y'-3C' y^2\le 2+C_1 C .                                  \tag{3}
$$
它容许下降方向很陡。由 $y-1/2=P/6+Cy^2/2$ 可在 $0<C\le1$ 一致展开为
$$
                 3Cy^2=\tfrac34 C+\tfrac12 C'
                            +\tfrac1{12}CP^2+O(C^2).
                                                                        \tag{4}
$$
特别 $3Cy^2\le(4/3)C$。

固定 $1\le k\le2$、$u_0>1$。记 $\mathcal L=\{u:C(u)\le k/u\}$、$D=(k/u-C)_+$。在区间 $[u_0,U]$ 内，以下积分均用 $du$。正部的链式法则给
$$
 \int_{\mathcal L} CP^2
 =\int_{\mathcal L}(k/u)'P-\int D'P
 \le O(1/u_0)+2\int D .
$$
确实分部积分的边界项由 $|P|\le C_0,D\le k/u$ 支付；(3) 的余项在 $D>0$ 上至多 $C_1 k^2/u^2$。同理 $\int_{\mathcal L} C'=\int_{\mathcal L}(k/u)'-\int D'=O(1/u_0)$。等号层上两函数的导数几乎处处相等。代入 (4) 得
$$
 \int_{\mathcal L}(\log\mathcal B)'
 \le \frac{3k}{4}\int_{\mathcal L}\frac{du}{u}
             -\frac7{12}\int D+O(1/u_0).                              \tag{5}
$$
因此即使 $C$ 多次穿过门槛，仍能保住系数 $3/4$。高于门槛的部分定义为 $I_k(U)=\int_{u_0}^U C\,{\bf1}_{\{uC>k\}}du$，从而
$$
               \log\mathcal B(U)\le\tfrac{3k}{4}\log U
                                      +\tfrac43 I_k(U)+O_{u_0}(1).
                                                                        \tag{6}
$$
二次导数的单侧控制在这里用来支付低处的快速振荡。仅用 $y\le2/3$ 会失去临界系数。

## 实际增长环支付高于门槛的部分

计环沿用原有定理的**最大范数立方**，记其平方和为 $B^Q_R$。取 $R_j=\lfloor\exp(2^j)\rfloor$、$u_j=\log R_j$、$\theta=\tfrac12\log2$，令
$$
 b_j=\log(B^Q_{R_{j+1}}/B^Q_{R_j}),\quad
 m_N=\#\{1\le j<N:b_j\ge\theta\},\quad
 f_N=\log^+(B^Q_{R_N}/\log R_N).
$$
仓内[增长环与结尾平方和预算 (1)](../../critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)对全部充分大 $N$ 给
$$
                          m_N\le C_*(1+\log N+f_N).                   \tag{7}
$$
原定理毋须所有中环都增长，对不规则远源和未落在中环内的换源根已分别估价。本稿未把定性电流混合另行解释成定量定理。

MMS 内接球比较使 $B_R^{\rm E}\le B_R^Q\le C B_R^{\rm E}$，与 (2) 给充分晚时 $\log B_R^Q=\log\mathcal B(\log R)+O(1)$。因而每个晚环有
$$
 b_j\le C_2+\tfrac43\int_{u_j}^{u_{j+1}} C(s)\,ds
 \le C_3+\tfrac43\int_{u_j}^{u_{j+1}}
                             C(s){\bf1}_{\{sC(s)>k\}}ds .
$$
$C_3$ 对 $1\le k\le2$ 统一，因为低处的积分至多 $k\log(u_{j+1}/u_j)$。这里只在被计入的增长环上累计几何比较常数。不被计入的环直接付 $\theta$。又 $B^Q_{R_N}\ge c\log R_N$ 给 $\sum_{j<N}b_j\ge N\log2-O(1)$。故
$$
  N\log2-O(1)\le N\theta+C_3m_N+\tfrac43 I_k(u_N).                   \tag{8}
$$

先固定充分小的 $\epsilon_1>0$。若一个足够晚的截止有 $I_k(u_N)\le\epsilon_1\log u_N$，则 (8) 给 $m_N\ge c_1 N$，且 $c_1>0$ 对所有这样的 $k,\epsilon_1$ 可统一。由 (7) 得 $f_N\ge c_2 N$。因 $\log u_N=N\log2+o(1)$，同一截止有
$$
                          \log\mathcal B(u_N)\ge(1+c_3)\log u_N          \tag{9}
$$
于充分大的 $N$，其中 $c_3>0$ 固定。另一方面先取 $k=4/3+\delta_1<2$ 且 $3\delta_1/4<c_3/3$，再将 $\epsilon_1$ 缩小到 $4\epsilon_1/3<c_3/3$。若上述小费用出现，(6) 在同一 $u_N$ 会与 (9) 矛盾。因此 $I_k(u_N)>\epsilon_1\log u_N$ 对每个充分大的 $N$ 都成立。用积分的单调性和 $\log u_{N+1}/\log u_N\to1$ 得全实截止的同一下极限。

最后选 $4/3<k'<k$。由 (2)，在所有充分晚的 $uC(u)>k$ 上，有 $u c_{\exp u}-k'\ge c_4 u C(u)$，$c_4>0$ 固定。将其按 $du/u$ 积分便得到 (1)，$\delta=k'-4/3$。若 $u c_{\exp u}\le K$ 最终成立，超额不超过 $K{\bf1}_{\{uc_{\exp u}>k'\}}$，故相应正下密度至少 $\epsilon/K$。同一预算还给这种有界情形在所有大 $R$ 上 $B_R^{\rm E}\ge(\log R)^{1+c/(1+K)}$，其中 $c>0$ 可统一。事实上若 $uC(u)\le 2K$ 在尾部成立，每个晚环 $b_j\le C(1+K)$，由 (8) 之前的总增量直接得到 $m_N\ge cN/(1+K)-O_K(1)$。应用 (7) 及半径的单调性即可，适当缩小指数吸收常数和取整。

## 慢变端点的读数

若实际各方向 $G(x)\sim A |x|^{-3/2}(\log |x|)^\beta l(\log |x|)$，其中 $A>0$、$l$ 正慢变、$\beta>-1/2$，同球两次径向求和给出
$$
                    \lim_{R\to\infty}(\log R)c_R
                                   =\tfrac43(1+2\beta).
$$
一次和为 $(8\pi A/3)R^{3/2}(\log R)^\beta l(\log R)$ 的等价量，平方和以 $u=\log R$ 积分 $4\pi A^2 u^{2\beta}l(u)^2$。因此 (1) 强迫 $\beta$ 有固定正下界。既有工作已在带正则假设的振幅分支证明对数改进；(1) 也排除没有慢变极限、却在上述加权意义下接近系数 $4/3$ 的不规则振幅。[正则端点的既有壳排除](../../critical-3d-ising-lorentzian/work/logarithmic-shell-exclusion.md)

作为正谱校准，取有限正密度 $\mathbf1_{0<m<e^{-1}}m^{-1/2}(\log(1/m))^\beta dm$，其径向 Yukawa 核具有上述 $\beta$、$l=1$ 的渐近，可选任意小正 $\beta$，于是其平方泡仍超对数。排除它作为原 Ising 全尺度二点，确实用到了 (7)。阶段目标仍需排掉所有 $p_*=3/2$ 轨道；(1) 允许对数幂较大的端点及不受统一高度约束的稀少尖峰。
