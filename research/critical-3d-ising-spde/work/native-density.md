# 原 Langevin 读数的局部极限与带符号的 Fourier 界

2026-11-30，作者推导。令 $D_R=3-EY_R^4$，$b_R=[\operatorname{Var}M_R(\varphi)]^{-1/2}$，$X_j=b_RM_R(f_j)$。可用单个原探针，也可用[条件力研究](conditional-force.md)中四枚支撑分离、非负、非零的固定探针，令 $d$ 为探针数，假定 $\operatorname{Cov}X\succeq cI$。原格点 Langevin 读数为 $C_j=X_j+\sqrt{\tau_j}\,g_j$，$g_j$ 是独立标准高斯且独立于原自旋，$\tau_j=s^{-2}b_R^2\sum_x f_j(x/R)^2$，辅助参数 $s>1$ 固定。[格点读数的精确联合律 (2)](lattice-langevin.md)

即使 Fourier 方向含有正负两类空间源，原自旋特征函数在 $|t|\le cD_R^{-1/2}$ 上也有一致的 $e^{-c'|t|^2}$ 衰减。于是对任一固定阶数 $m$，若使用额外 OU 坐标，标准差 $K_m\sqrt{D_R\log(e/D_R)}$ 已足以得到四阶局部展开。在 $p_*=3/2$ 的端点分支，真实盒内自旋还提供衰减到全部高频的第二个区间。两个区间可以用原二点及硬边界磁化作定量衔接，满足文末 (9) 时可撤掉额外坐标。

## 任意带符号磁源的特征函数

对任意有限零场铁磁 Ising 图、实系数 $v_i$ 及非负系数 $w_i\ge|v_i|$，记 $V=\sum v_i\sigma_i$、$W=\sum w_i\sigma_i$。对所有实数 $t$ 有

$$
 \left|E e^{itV}\right|\le
 \exp\!\left[-\tfrac12t^2\operatorname{Var}V+\tfrac1{24}t^4(-\kappa_4(W))\right]. \tag{1}
$$

单个非负方向可直接对 Lee–Yang 零点乘积使用 $\log|1-x|\le-x+x^2/2$。对符号任意的 $v$，先把两个方向同时写进一个实多项式。在 $I=\{i:w_i>0\}$ 上，对偶整数 $n$ 定义

$$
 P_n(u,t)=E\prod_{j\in I}\big[1+\mathrm i\sigma_j(uw_j+tv_j)/n\big]^n . \tag{2}
$$

自旋翻转使系数为实、$P_n(-u,-t)=P_n(u,t)$，且 $P_n(0,0)=1$。固定实 $t$，把每个负自旋因子提出后，正自旋的逸度为 $[(1+\mathrm i(uw_j+tv_j)/n)/(1-\mathrm i(uw_j+tv_j)/n)]^n$，在 $\operatorname{Im}u>0$ 时全部严格落在单位圆盘内。未观测自旋的逸度一可从盘内逼近，Hurwitz 定理给边际逸度多项式在开多圆盘上或非零或恒零；其在全体观测逸度为正实数时取正值。因此一元 $P_n(\cdot,t)$ 的零点全为实。[Ruelle 的多变量 Lee–Yang 多项式与铁磁对作用](https://annals.math.princeton.edu/2010/171-1/p16)

令 $k=n|I|$。由于 $n$ 偶，(2) 的最高齐次部为非零常数乘 $\prod_{j\in I}(uw_j+tv_j)^n$，且 $u^k$ 系数不消失。三元齐次化 $H_n(u,t,z)=z^kP_n(u/z,t/z)$ 关于 $u$ 方向双曲。对实 $t,z$ 且 $z\ne0$ 这来自上段，$z=0$ 则来自最高齐次部。Helton–Vinnikov 定理给同阶实对称矩阵 $A,B$ 与正常数或负常数 $c_n\ne0$，使

$$
 H_n(u,t,z)=c_n\det(uI+tB+zA).
$$

在 $z=0$ 的最高齐次部比较可知 $B$ 的特征值为各 $v_i/w_i$，每个重复 $n$ 次，所以 $\|B\|_{\rm op}\le1$。而 $P_n(0,0)=1$ 保证 $A$ 可逆。这里仅使用三个齐次变量的行列式表示，空间根数没有上限。[Helton–Vinnikov](https://arxiv.org/abs/math/0306180) · [Lewis–Parrilo–Ramana 的三元双曲形式定理](https://arxiv.org/pdf/math/0304104)

以 $\lambda_j$ 记 $A^{-1}B$ 的特征值，可非实。由于 $P_n(0,t)=\det(I+tA^{-1}B)$ 为偶多项式，非零特征值成正负对。矩阵的酉 Schur 三角化及两个平方和估计给 $\sum|\lambda_j|^4\le\|A^{-1}B\|_{S_4}^4\le\operatorname{tr}A^{-4}$。具体地，对 Schur 上三角矩阵 $T$，$\sum|T_{jj}|^4\le\sum[(T^*T)_{jj}]^2\le\operatorname{tr}(T^*T)^2$；右乘收缩不增加任一奇异值。由 $\log|1-z|\le-\operatorname{Re}z+|z|^2/2$ 对全部复 $z$ 成立，

$$
 \log|P_n(0,t)|=\tfrac12\sum_j\log|1-t^2\lambda_j^2|
 \le -\tfrac{t^2}2\operatorname{tr}\big[(A^{-1}B)^2\big]+\tfrac{t^4}4\operatorname{tr}A^{-4}. \tag{3}
$$

$P_n$ 在复紧集上一致收敛至 $E\exp[\mathrm i(uW+tV)]$，在原点取对数后各 Taylor 系数也收敛。$[t^2]\log P_n(0,t)=-\operatorname{tr}[(A^{-1}B)^2]/2\to-\operatorname{Var}V/2$，$[u^4]\log P_n(u,0)=-\operatorname{tr}A^{-4}/4\to\kappa_4(W)/24$。先在固定有限图令 $n\to\infty$ 得 (1)，再固定探针支撑耗尽自由外盒即可用于原无限态。

相同的两个方向还给出直接由**真实普通外场压力**定价的全强度界，

$$
 \log|Ee^{itV}|\le-\tfrac12t^2\operatorname{Var}V
 +7\big[\tfrac12t^2\operatorname{Var}W-\log Ee^{tW}\big]. \tag{3a}
$$

令 $\psi(x)=x-\log(1+x)$，在 $x\ge0$ 上递增且凸。对任意复 $z$ 有 $\log|1-z|+\operatorname{Re}z\le7\psi(|z|)$，因为 $|z|\le1$ 时左边至多 $|z|^2/2$ 且 $\psi(|z|)\ge |z|^2/4$，$|z|\ge1$ 时左边至多 $2|z|$ 且 $\psi(|z|)\ge (1-\log 2)|z|$。沿用 $A^{-1}B$ 的 Schur 三角矩阵 $T$，先以 $(T^*T)_{jj}$ 上盖 $|\lambda_j|^2$ 再对谱分解用 Jensen，得 $\sum_j\psi(t^2|\lambda_j|^2)\le\operatorname{tr}\psi(t^2 T^*T)\le\operatorname{tr}\psi(t^2 A^{-2})$。最后一步用 $(A^{-1}B)(A^{-1}B)^*\preceq A^{-2}$ 的有序特征值。由 $P_n(u,0)$ 偶，$A^{-1}$ 特征值成对，所以后一迹恰等于 $t^2\operatorname{tr}A^{-2}-2\log P_n(\mathrm it,0)$。在 (3) 的对数乘积中使用此估计并通过相同极限，即得 (3a)。在实外场下只要右边方括号为 $o(t^2)$，此界也可越过 (1) 的四阶窗口。

任意单位 Fourier 方向 $\theta$ 用 $v=b_R\sum_j\theta_j f_j(\cdot/R)$、$w=b_R\sum_j|f_j(\cdot/R)|$。紧支撑正包络及四点正锥三角不等式给 $-\kappa_4(W)\le CD_R$。由协方差下界，(1) 给 $|Ee^{it\theta\cdot X}|\le e^{-c't^2}$ 于 $|t|\le cD_R^{-1/2}$。这越过四阶对数展开的半径 $c'D_R^{-1/4}$。若以独立高斯平滑，其标准差 $K_m\sqrt{D_R\log(e/D_R)}$ 在其余频率的带权积分已为 $O_m(D_R^{3/2})$，取 $K_m$ 足够大即可。若要求同一个选择兼顾所有固定 $m$，取 $K_m$ 的位置为任意缓慢趋于无穷的因子且标准差仍趋零。例如 $\sqrt{D_R}\log(e/D_R)$ 可行。[低频局部展开及条件得分 (1)–(3)](conditional-force.md)

## 给定其它自旋的真实盒内方差

以下设 $p_*=3/2$，$q(r)=G(re_1)$，$G(x)=E\sigma_0\sigma_x$，$m_l^+$ 为半径 $l$ 临界加号方盒的中心磁化。取覆盖探针几何的固定 $C_0\ge2$，令 $K=K_R\ge2$ 为下列各项及其所需固定几何倍数的上界，具体可取其最大值再乘固定常数，

$$
  (1+|x|_\infty)^{3/2}G(x),\quad
  [(1+|x|_\infty)^{3/2}G(x)]^{-1},\quad
  (1+l)^{3/4}m_l^+,
  \qquad |x|_\infty,l\le C_0R . \tag{4}
$$

已知该分支上 $G(x)=|x|^{-3/2+o(1)}$、$m_l^+=l^{-3/4+o(1)}$，于是 $K_R=R^{o(1)}$ 且 $cK^{-1}R^{-9/2}\le b_R^2\le CKR^{-9/2}$。所有后续损失均保留 (4) 的实际值。[临界端点的尖锐热、磁尺度 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

在 $|\theta_j|$ 最大那枚探针的正平台内，放置 $\asymp (R/L)^3$ 个边长 $L$ 的互不邻接格盒，$1\le L\le cR$。固定全部盒外自旋，每个盒取真实的最近邻 Gibbs 规格，并条件独立。将该盒对 $\theta\cdot X$ 的贡献按整盒固定符号取正，记为 $Z$，其各格点系数介于 $c b_R$ 和 $C b_R$。对每一种边界，

$$
 \operatorname{Var}(Z\mid\mathrm{ext})\ge c b_R^2 L^{9/2}K^{-4},\qquad
 E[(Z-E[Z\mid\mathrm{ext}])^4\mid\mathrm{ext}]\le C(b_R^2 L^{9/2}K)^2. \tag{5}
$$

对下界，有限铁磁图的绝对场矩阵比较表明，任意实边界场给出的协方差二次型从下支配全正外边界的同一二次型。全正边界的未截断二点由 wired FK 边界单调性从下支配原无限态的 $G(x-y)$，边界外相连允许通过 wired 顶点计算。盒中央半盒的点磁化至多 $m^+_{\lfloor cL\rfloor}\le C K L^{-3/4}$，故中央两点的连通相关至少 $G(x-y)-CK^2L^{-3/2}$。当 $1+|x-y|_\infty\le c' L/K^2$ 时，(4) 使后项至多 $G(x-y)/2$。对中央固定比例的 $L^3$ 个 $x$ 及这些 $y$ 求和，保留全正场下其余各项的 FKG 正性，得 $c b_R^2L^3 K^{-1}(L/K^2)^{3/2}$。若 $L/K^2$ 太小，则单点有限能方差与 FKG 已给 $c b_R^2 L^3$，同样足够。[绝对场 Loewner 比较 (3.1)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

对上界，在该外部场以及再加任意实数倍的 $Z$ 后，Ding–Song–Sun 将每项连通二点上盖于自由零场二点，再由域单调性上盖于 $G$。格点系数均为正，行和给所有这些倾斜下的方差上界 $C b_R^2L^3\chi_{CL}\le C b_R^2 K L^{9/2}$。沿倾斜参数积分得到条件中心化次高斯界，尾积分即给 (5) 的四阶矩。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

## Fourier 高频与原生读数的交叉条件

条件于相同盒外后，令 $Z'$ 是该盒的独立副本。由 $|Ee^{itZ}|^2=E\cos(t(Z-Z'))$ 与四阶 Taylor 上界，(5) 给逐盒的 $\exp[-ct^2 b_R^2L^{9/2}K^{-4}]$，只需 $|t|\le c b_R^{-1}K^{-3}L^{-9/4}$。固定盒外相乘再积分，得到

$$
 |Ee^{it\theta\cdot X}|
 \le \exp[-c t^2 b_R^2 R^3 L^{3/2}K^{-4}]. \tag{6}
$$

按整数近似取 $L\asymp\min(cR,(c' b_R |t| K^3)^{-4/9})$，至少取一。常数选到满足上一条件；若达到 $cR$，只在有界频段内出现，可缩小指数常数。代入 $b_R^{4/3}R^3\ge cK^{-2/3}$ 得

$$
 |Ee^{it\theta\cdot X}|\le C\exp[-c (|t|/K^5)^{4/3}],
 \qquad 1\le |t|\le t_*=c b_R^{-1}K^{-3}. \tag{7}
$$

这对全部 Fourier 方向一致。每个固定 $\epsilon>0$ 时，$|t|\ge R^\epsilon$ 与 (7) 重叠的区域有超多项式衰减。在更高频率上，原生读数有 $\min_j\tau_j\asymp_s b_R^2R^3$，因而 $\min_j\tau_j t_*^2\ge c_sR^3/K^6$。对任何固定 $m,k$，

$$
 \int_{|t|\ge \max(t_*,R^\epsilon)}(1+|t|)^m|Ee^{it\cdot C}|\,dt=o(R^{-k}). \tag{8}
$$

若在该分支的一条 $D_R\to0$ 子列上有

$$
             D_R K_R^{10}[\log(e/D_R)]^{3/2}\longrightarrow0 , \tag{9}
$$

则原生 $C$ 在每个固定 $C_b^m$ 范数中具有误差 $O_m(D_R^{3/2})$ 的四阶 Edgeworth 展开，协方差取 $\Sigma_R=\operatorname{Cov}C$。具体地，其高斯密度的修正项为 $\sum_{i,j,k,l}\kappa(X_i,X_j,X_k,X_l)\partial_{ijkl}\gamma_{\Sigma_R}/24$。证明先用[低频展开](conditional-force.md)到 $c D_R^{-1/4}$。从这里至 $T_0=c' D_R^{-1/2}$ 用 (1) 的高斯衰减。由 (9)，$(T_0/K^5)^{4/3}/\log(e/D_R)\to\infty$ 且 $\log K=O(\log(e/D_R))$，所以 (7) 的其余带权尾积分小于 $D_R$ 的任意固定次幂。$t_*$ 后用原生高斯的 (8)，其未加 $R^\epsilon$ 的同一估计亦成立。原四点张量逐项非负，单取四根重合即给 $D_R\ge2b_R^4\sum_x\varphi(x/R)^4\ge cR^{-9}$，足以把该尾部转成 $o(D_R^k)$。各区间在端点次序交错时只取非空部分。Fourier 反演完成结论，条件于原读数的恢复力相应等于 $-\nabla\log p_C$。

条件 (9) 可只用实际二点、加号方盒磁化及原探针缺口检验，例如 $D_R\le K_R^{-10-\delta}$、$K_R\to\infty$ 与任意固定 $\delta>0$ 就足够。$p_*=3/2$ 只给 $K_R=R^{o(1)}$，目前尚未在给出正远区四点质量的同一记录上证明 (9)。因此全方向的 $D_R^{-1/2}$ Fourier 窗口与 (7)–(8) 各自成立，原生四维局部展开仍带有上述慢变因子的交叉条件。
