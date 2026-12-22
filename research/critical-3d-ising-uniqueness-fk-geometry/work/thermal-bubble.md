# 由真实热响应给临界四阶缺口定价

固定原自由临界态及光滑窗。下列量均来自同一个最近邻单位耦合模型，$R$ 可以取实数：
\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c},\quad
 H_R=\sum_{|x|_\infty\le R}G(x),\quad
 B_R=\sum_{|x|_\infty\le R}G(x)^2,\quad
 D_R=3-\mathbb E X_{1/R}(\psi)^4.
\]
$H_R$ 即本单元其余文稿的 $\chi_R$。用 $X(\beta)=\sum_xG_\beta(x)$ 区别全空间的亚临界磁化率。存在与格距无关的 $c>0$，使所有充分大 $R$ 满足
\[
 \boxed{\displaystyle D_R\ge \frac{c H_R}{R^3}
 \max\left(1,\frac{H_R}{B_R^3}\right).}
 \tag{1}
\]
第一项来自有源电流删簇时原磁源自身的方差损失。第二项来自亚临界热响应，在 $H_R/B_R^3$ 很大的尺度给出更强约束。两项均可趋零。热响应还直接比较实际近临界磁化率与四阶缺口，式 (8)–(9) 给出相应的场律选择分支。

## 删去簇内磁源的损失

先在任意有限自由图上取非负 $w$，写 $Y=\sum w_x\sigma_x$，$v=\mathbb E Y^2$，$F_u=\mathbb E[Y\sigma_u]$。使用[有源电流删簇恒等式 (4)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/thermal-stability.md)，以 $\mu$ 记质量为 $v$ 的电流簇测度。则 $-\kappa_4(Y)=2\int(v-v_{V\setminus C})\,d\mu(C)$，且 $\mu[u\in C]=F_u^2$。对方差中的有序端点对，用 GKS 在删域外比较，凡第一端在 $C$ 中的项均全部失去。所以
\[
 -\kappa_4(Y)\ge2\sum_u w_u F_u^3
 \ge 2\frac{(\sum_u w_u F_u)^3}{(\sum_u w_u)^2}
 =2\frac{v^3}{(\sum_u w_u)^2}.
\]
中间一步对 $w_u/\sum w$ 用 Jensen。固定格距并穷尽自由盒后，取原归一化 $w_x=b(1/R)\psi(x/R)$，$v=1$，$(\sum w)^2\le C R^3/H_R$，即得 (1) 的第一项。结合[严格磁化率增长](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) $H_R/R^{4/3}\to\infty$，已有 $R^{5/3}D_R\to\infty$。

## 在自由盒中积分热导数

令 $w_x=b(1/R)\psi(x/R)$，$Y=\sum w_x\sigma_x$。固定足够大的 $L$，取边长约 $LR$ 且包住磁源的自由盒 $D$。以 $v(\beta)=\mathbb E^f_{D,\beta}Y^2$ 表示同一组权重在该盒的方差。[自由盒方差估计 (4)](free-box-screen.md)给出 $v(\beta_c)\ge3/4$。亚临界时 GKS 及格点位移 Cauchy–Schwarz 给出
\[
 v(\beta)\le X(\beta)\sum_x w_x^2\le C_\psi X(\beta)/H_R.
\]
选定 $0<a<1/(4C_\psi)$。对充分大的 $R$，定义 $t_R>0$ 为 $X(\beta_c-t_R)=aH_R$ 的温差。亚临界磁化率连续、严格递增并在临界点发散，故 $t_R$ 存在，且最终 $t_R<\beta_c/2$。这样 $v(\beta_c)-v(\beta_c-t_R)\ge1/2$。

对上述区间上的每个 $\beta$，在固定自由盒中对所有内部边同时改变耦合。[自适应稀释不等式 (1)、(9)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/thermal-stability.md)取 $q_e=1,K_e=\beta$，每条边的耦合有统一正下界，端点个数为 $O_L(R^3)$。GKS 将盒中二点函数压在 $G$ 之下，故
\[
 0\le v'(\beta)\le C_L\sqrt{R^3 B_{C_L R}}\,
 \sqrt{-\kappa_{4,D,\beta}(Y)}
 \le C_L\sqrt{R^3 B_{C_L R}D_R}.
 \tag{2}
\]
末步使用 [Camia–Jiang–Newman 更正证明，定理 1](https://arxiv.org/html/2611.09151v1)：任意有限自由铁磁图中，带重复标记也有 $-u_4$ 随每条非负耦合单调增加。将自由盒嵌入更大自由盒，先把新增边设为零，再将全部耦合增至 $\beta_c$，利用 $w\ge0$ 求和并穷尽，得到 (2)。这里一直固定原临界全空间的权重。旧热估计文稿中为弥补原 CJN 证明错误而保留的额外路径假设 (P)，在此由更正定理承担。由 (2) 积分，
\[
 D_R\ge \frac{c_L}{t_R^2 R^3 B_{C_LR}} .
 \tag{3}
\]

## 用临界泡图控制所需温差

写 $B(\beta)=\sum_xG_\beta(x)^2$。零场无限体积亚临界磁化率满足
\[
 \frac{dX}{d\beta}\ge
 \frac{|J|X^2}{1+2\beta |J| B(\beta)},\qquad |J|=6 .
 \tag{4}
\]
出处为 [Aizenman–Fernández (1986)，印刷页 434，式 (5.31)，及附录 A 的 (A.3)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=42)。仓库[亚临界积分与零场适用范围](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md#susceptibility-integration)给出同一归一化。

由 MMS 的 $G(x)\le C\chi_{4r}/r^3$（$r=|x|_\infty\ge1$）及[滑动尺度红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)，
\[
 G(x)\le C\frac{H_R}{R^2|x|_\infty}\quad (|x|_\infty\ge R).
 \tag{5}
\]
特别地，$B_{CR}-B_R\le C' H_R^2/R^3$ 对每个固定 $C\ge1$ 成立，而 $H_R^2\le |\Lambda_R|B_R$，所以 $B_{CR}\le C''B_R$。

固定 $X=X(\beta)\ge aH_R$ 并令 $m=R\max(1,\sqrt{X/H_R})$。把亚临界泡图按半径分成 $[0,R],(R,m],(m,\infty)$。第一段用 GKS。中段由 (5) 对 $|x|_\infty^{-2}$ 求和，末段用 $G_\beta(x)^2\le [C H_R/(R^2m)]G_\beta(x)$，得到
\[
 B(\beta)\le B_R+C\frac{H_R^2m}{R^4}
                   +C\frac{H_R X}{R^2m}
 \le C_a\left[B_R+\frac{H_R^{3/2}\sqrt X}{R^3}\right].
\]
当 $aH_R\le X\le H_R$ 时，中段为空，且 $H_R^2/R^3\le C B_R$。由 (4) 以 $X$ 为积分变量，从 $aH_R$ 积至无穷即得
\[
 t_R\le C_a\int_{aH_R}^\infty
 \frac{B_R+R^{-3}H_R^{3/2}\sqrt X}{X^2}\,dX
 \le C'_a\left(\frac{B_R}{H_R}+\frac{H_R}{R^3}\right)
 \le C''_a \frac{B_R}{H_R}.
 \tag{6}
\]
将 (6) 代回 (3)，得 (1) 中的热响应项。普通红外界给 $B_R\le C\sqrt{H_R}$：在 $u=\sqrt{H_R}$ 处分割，近部平方和至多 $C(1+u)$，远部至多 $C H_R/u$。若仅用这个较粗的不等式，则热响应只给 $D_R\gtrsim\sqrt{H_R}/R^3$，比直接删源界弱。这里保留 $B_R$ 以及真实温差 $t_R$。

## 磁化率增长较快的尺度

令 $\rho=\limsup_{R\to\infty}\log H_R/\log R\in[3/2,2]$，沿 dyadic 前缀 $N_l\to\infty$ 使 $\log_2 H_{2^{N_l}}/N_l\to\rho$。若 $3/2<q<\rho$，选 $\log_2 H_{2^j}-qj$ 创历史最高值的 $R=2^j$。在这些前缀中，选中时刻所占比例的下极限至少 $(\rho-q)/(2-q)>0$，见[纪录选取 (8)](logarithmic-selection.md)。这给出全体尺度的正上密度；所给 $\rho$ 是上增长指数。

在同一批纪录尺度上，$H_s\le C(s/R)^qH_R$ 对 $1\le s\le R$ 成立。对 $1\le s\lesssim R$ 的 dyadic 环带用 MMS 与此界，最外面有限个环带用 (5) 或固定倍数比较，得到
\[
 B_R\le C+C_q H_R^2 R^{-2q}
                 \sum_{2^k\le R}(2^k)^{2q-3}
 \le C_q H_R^2/R^3 .
 \tag{7}
\]
记录从尺度一开始，故 $H_R\gtrsim R^q$，常数项也满足末界。由 (1)、(3)、(7)，这些尺度满足两条更直接的约束
\[
 D_R\ge c_q/B_R^2,qquad t_R H_R\sqrt{D_R}\ge c_q .
 \tag{8}
\]
第一条用 (6)，第二条独立于温差上界。

* 若额外有 $X(\beta_c-t)\le C/t$ 对全部小 $t>0$ 成立，则 $t_R H_R\le C/a$。由 (8)，所有上述纪录尺度均有 $D_R\ge c>0$。故当 $\rho>3/2$ 时，原格距轨道存在一个给非高斯切线赋正权重的经验极限。更具体地，上述任一前缀序列的经验极限在 $D\ge c$ 上至少有 $(\rho-q)/(2-q)$ 的权重，因 $D$ 在紧闭包上连续。这里的单极点上界是附加条件。
* 若 $\rho=2$，固定任意 $q\in(3/2,2)$，**同一批**达到指数二的前缀上，纪录时刻的比例趋于一。由[光滑窗尺度选择 (2)–(5)](logarithmic-selection.md)，这些前缀的场律经验分布趋于唯一的归一化 Coulomb 高斯场点质量，故 $D_{2^j}$ 在这些前缀上依密度趋零。具体机制是 $\Phi(\mu)=\log_2(2^{-3}\mathbb E_\mu X(\psi_2)^2)\le2$ 在所有切线上成立，其经验均值趋于二，等号由[端点识别](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)强制整个场为 Coulomb 高斯场。于是对每个定值 $M$，在这些前缀上 $t_{2^j}H_{2^j}>M$ 的时刻比例趋于一。这由纪录比例与小 $D$ 比例求交，再用 (8) 得到，无须分别从不同子列挑选。特别地，
\[
 \rho=2\quad\Longrightarrow\quad
 \limsup_{t\downarrow0}t\,X(\beta_c-t)=\infty .
 \tag{9}
\]
因而单极点上界会排除 $\rho=2$。没有断言亚临界磁化率在所有温差都有这样的放大，也没有从中推出格距全序列的唯一性。

对照旧[热稳定性稿 §Defect rate](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/thermal-stability.md)，其三维无条件二点上盖 $p=1$ 下的式 (22) 仍要求额外路径比较，所得速率为 $R^{-8/3}(\log R)^{-4/3}$。此处在先固定的临界自由盒中比较两个温度，并用实际临界泡图上界控制使亚临界方差坍缩的温差。式 (1) 对原临界无限自由态成立，式 (8) 的第二条给出可逐尺度检验的非高斯判据。
