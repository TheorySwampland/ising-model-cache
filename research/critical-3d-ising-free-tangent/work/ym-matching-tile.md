# 分块积分中近邻硬钉对的四阶误差

在[格块硬钉匹配 (10)–(11)](ym-block-input.md)的真实联合律中，研究相距太近的标记对。条件积分与对完整源重新加权后，单片的异常方向可在 $o(d_r)$ 内改为取对数均值，见 (1)、(6)。改从独立反向边的正展开出发，可以在**整个多对数窗口**直接禁止所有微观近遇，包括同一标记的两端太近。所得正权自旋测度与真实格块惩罚测度的四阶响应只差 $r^{-1+o(1)}=o(d_r)$，见 (8)。

## 记录和结论

每个格胞有 $n=r^3$ 站点，$v_r=\operatorname{Var}S_r\asymp n\chi_r$，$X_i=S_i/\sqrt{v_r}$，$h_r=\chi_r/n$，$J_r=v_r^2/n^3\asymp\chi_r^2/n$。$m$ 个胞组成当前窗口；假定 $m\le(\log(2+r))^a$，$a$ 为任一固定常数。将 $\exp[-\sum_i X_i^2/(2\tau)]$ 按 (10) 展开。匹配 $\mathcal M$ 的边只在各自胞内，每条边的两个真实自旋方向相反。记录方向 $\eta_p\in\{-1,1\}$ 时先固定每边的端点次序。

在窗口中选一片确定的小立方体 $D$，其边长至多 $b$ 个胞。必须是完整胞的并，以免匹配跨越边界。取固定的足够大 $\tau$ 及 $b^2\le c\tau$，其中 $c>0$ 只依赖原临界模型的常数。令 $O$ 是 $D$ 外全体标记方向。取 $q=K\log(2+mn)$，$K$ 为下文的充分大常数。若 $D$ 内一条标记的任一端点距离另一条 $D$ 内标记的某个端点至多 $q$（$\ell^\infty$ 距离），称它为异常，记这些方向为 $U$。其余称普通。单条标记自己的两端可以靠近；下文的方向条件概率对此仍适用。

令 $Y=\sum_i e_i X_i$，$e$ 取确定系数且 $\|e\|_1\le(\log(2+r))^{a'}$，其中 $a'$ 固定。[单胞与父方向](ym-block-input.md)均满足此上界。记 $\kappa_4(Y\mid\cdot)$ 为对应条件律的四阶累积量。足够大 $r$ 上有
$$
 \mathbb E_{\mathcal M}\sup_{O}
 \left|\kappa_4(Y\mid\mathcal M,O)
   -\mathbb E_{U\mid\mathcal M,O}\kappa_4(Y\mid\mathcal M,O,U)\right|
         \le r^{-5/6+o(1)}=o(d_r).                                    \tag{1}
$$
这里 $\mathcal M$ 取真实零粗场后验的匹配位置边缘。对任意给定位置、方向的正概率配置均保留同一最近邻原自旋条件律。(1) 先在固定位置比较两次条件积分，再对位置取期望。上界对 $D$ 的位置一致。最后一步用旧原场全尺度 $d_r\gg r^{-3/4}/\log r$。对格块指标，可先在内部取固定平滑非负小探针，用负四点逐项正性和方差可比转移。[原场路径容量下界 (5.5) 及后续的径向矩改进](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)

## 普通方向的影响矩阵

固定 $\mathcal M$ 及其它所有方向，在原态上变更一条硬钉方向 $p$。给定这些钉后剩下的是原铁磁作用加硬钉造成的实场。任意两枚不同标记 $p,p'$ 的单方向条件概率影响满足
$$
 c_{pp'}\ \le\ C_\beta\sum_{u\in p,v\in p'}G(u,v),\qquad
 \operatorname{osc}_{p}\mathbb E[Y\mid\mathcal M,\eta]
                   \ \le\ l:=C\sqrt{h_r}\|e\|_1 .                    \tag{2}
$$
对第一式，先不钉住 $p=(x,y)$，则 $\eta_p=+$ 的条件概率是 $\mathbb P(\sigma_x=+,\sigma_y=-)/\mathbb P(\sigma_x\ne\sigma_y)$。分母由逐站有限能两次给出正下界。将 $p'$ 的两端分两次翻号。每次可用 FKG 单调耦合，$x,y$ 任何事件的概率变化至多为两个单站的分歧概率之和。Ding–Song–Sun 的任意实场硬钉影响界把每份分歧用原零场磁二点上盖；把其它钉删成边界场之后可用 GKS 恢复所删原键。比值的上界只再付有限能常数。第二式同样逐端翻号，$\sup_x\langle \sigma_x X_i\rangle\le C\chi_r/\sqrt{v_r}\le C\sqrt{h_r}$。含被翻号自旋的源也允许，用 $G(x,x)=1$。式 (2) 对外部的任何硬钉方向统一。若加实场 $tY$、$|t|\le1$，各未钉站的额外场至多 $\|e\|_1/\sqrt{v_r}=o(1)$，分母的有限能常数仍统一；DSS 亦适用。[Ding–Song–Sun 定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

将 (2) 第一项的对称上盖记为 $A_{pp'}$。存在仅依赖匹配位置的高概率事件，在其上，每一枚 $D$ 内标记（包括异常标记）对其它普通标记的 $A$ 行和均不超过 $1/3$。证明如下。给定全部自旋，指定 $k$ 条边同时入选的概率至多 $\gamma^k$，其中 $\gamma\le C/(\tau n\chi_r)$；共用顶点的边概率为零，跨胞用条件独立性。故任何带非负边权 $a_p$ 的标记线性和都有
$$
 \mathbb E[\exp(t\sum_{p\in\mathcal M}a_p)\mid\sigma]
       \le \exp\!\left(\gamma\sum_{p\ {\rm 候选}}(e^{ta_p}-1)\right),
             \qquad t\ge0 .                                          \tag{3}
$$
固定候选微站 $x$，对 $D$ 内各候选边给权 $a_p=\sum_{z\in p}G(x,z)\mathbf1_{|x-z|>q}$。红外上盖给 $a_p\le C/q$；每点至多 $n-1$ 枚边，故 $\gamma\sum a_p\le C\chi_{Cbr}/(\tau\chi_r)\le C' b^2/\tau$。这一对最坏中心的磁质量上界来自 MMS 与滑动红外。在 (3) 取 $t=c_1q$，使 $e^{ta_p}-1\le2ta_p$。选择 $b^2/\tau$ 足够小，Markov 界以 $e^{-c_2q}$ 的失败率使该点对所有远端的行和不超过 $1/(6C_\beta)$。对窗口 $mn$ 个微站取并集；两个不同标记中只要一枚普通，它的两端离另一枚的两端都大于 $q$。这就给出行和断言。取够大的 $K$ 使失败概率小于 $r^{-10}$，还可同时对窗口内固定多对数个 $D$ 成立。证法对任意真实自旋条件一致。

记 $B$ 为 $D$ 内异常标记数。对每个固定整数 $k\ge1$，
$$
 \mathbb E[(lB)^k]\ \le\ r^{-k/2+o(1)}.                             \tag{4}
$$
为证，从大窗口计数所有近遇的不同标记对，$B$ 至多为这个数的两倍。令 $u=(1+q)^3$，$\mu_*=mnu/\chi_r^2$。展开 $k$ 次幂，以不同标记为顶点、所要求的近遇为边，得到有限类的关联图。每一连通分量有 $j\ge2$ 条不同标记，先选其中一条的 $O(mn^2)$ 种位置，再沿一棵生成树放其余各条，每次最多 $C_kun$ 种。乘联合入选上盖 $\gamma^j$，给每分量最多 $C_k\mu_*(C_k u/\chi_r)^{j-2}$。反复使用同一近遇不另计顶点。在大 $r$ 有 $u\ll\chi_r$，故 $\mathbb E B^k\le C_k\sum_{c=1}^k \mu_*^c$。用 $\chi_r\gtrsim r^{4/3}$、$\chi_r\lesssim r^2$，得到 $\sqrt{h_r}\le Cr^{-1/2}$、$\sqrt{h_r}\mu_*\le C mu\sqrt n/\chi_r^{3/2}\le r^{-1/2+o(1)}$，即 (4)。证明不以 $J_r\to\infty$ 为前提。[易感率下界的原推导](../../critical-3d-ising-lorentzian/work/gaussian-scale-orbit.md) · [滑动红外](https://arxiv.org/html/1912.07973v4#S5.SS3)

另由 (3) 在全部候选边取 $a_p=1$，可用任意固定负幂的小失败率保证 $|\mathcal M|\le C(m n/\chi_r+\log r)$，从而 $h_r|\mathcal M|\le r^{o(1)}$ 且只是多对数量级。由 (4) 取 $k=30$，$lB>1$ 的概率小于 $r^{-10}$（充分大 $r$）。将这两项与影响矩阵的好事件合并。

## 积分异常方向的代价

在好位置上，给定外部和异常方向，普通方向的条件矩阵按行和按列都由 $1/3$ 上盖。在部分普通方向也被固定后同一上界成立。若只改一枚异常方向，普通子系统的外部影响列和也至多 $1/3$。为见传播误差，可在有限普通标签上耦合逐站热浴：每次用最优二值耦合，在联合平稳分布内普通分歧率向量 $p$ 逐项满足 $p\le Ap+c$，$c$ 为改动方向的单列，故 $\sum p\le(1-1/3)^{-1}\sum c$。同一论证适用于先固定一部分普通方向后改动一个已定标签。因此，对同一 $\mathcal M,O$ 的两组异常方向，积分普通方向后的磁化均值变化至多 $C l B$。此论断也适用于上述 $tY$ 实倾斜。

写 $L_U(t)=\log\mathbb E[e^{tY}\mid\mathcal M,O,U]$，并令
$$
 D(t)=\log\mathbb E[e^{tY}\mid\mathcal M,O]
                     -\mathbb E_{U\mid\mathcal M,O}L_U(t).
$$
$L_U(0)=0$，其导数为倾斜后的磁化均值，所以在 $|t|\le1$ 时各 $U$ 的 $L_U(t)$ 极差至多 $C |t|lB$。对任意异常方向联合律用有界变量 Hoeffding 引理，
$$
                   0\le D(t)\le C t^2(lB)^2 .                       \tag{5}
$$

还需在原点读取四阶导数。给定全部标记方向，$Y$ 减条件均值后为次高斯，方差代理至多 $\|e\|_1^2$：对任意实 $t$ 将原截断二点用零场 $G$ 逐项上盖后，二次积分即可，源有号时以绝对值上盖。有 $U,O$ 固定时，条件均值作为普通方向的函数有逐个坐标极差 $l$。按次序揭示普通标签，上一段耦合使每个 Doob 增量的条件极差至多 $Cl$；其总次高斯方差代理至多 $C |\mathcal M|l^2$。混合条件子高斯界并取真实均值后，$Y\mid\mathcal M,O,U$ 的次高斯参数为 $K_*\le C\|e\|_1(1+\sqrt{h_r|\mathcal M|})$。积分 $U$ 时其均值极差又至多 $ClB$，故 $Y\mid\mathcal M,O$ 具有参数 $C(K_*+1)$。这些参数在好位置上统一为多对数量级，允许 $O$ 任取。

对参数 $K$ 的中心次高斯变量，$|z|\le c/(1+K)$ 上的复矩母函数满足 $|\mathbb E e^{z(Y-\mathbb EY)}-1|\le1/2$，由绝对指数矩直接得到。由 Cauchy，中心化对数矩母函数在更小实区间的十四阶导数有 $C(1+K)^{14}$ 上盖，线性均值项不影响它。令 $t=r^{-1/12}$；在 $0,t,\ldots,13t$ 使用对至多十三次多项式精确的四阶差分插值权。Taylor 余项及 (5) 给
$$
 |D^{(4)}(0)|\le C(lB)^2t^{-2}+C(1+K_*)^{14}t^{10}.
$$
在好位置上按 (4) 取期望得到 $r^{-5/6+o(1)}$。坏位置上对所有方向用 $|Y|\le\|e\|_1n/\sqrt{v_r}$，故四阶累积量至多 $r^{10/3+o(1)}$；失败概率已付到 $r^{-10}$。最后 $D^{(4)}(0)$ 即 (1) 中的差。

## 全部记录混合后的单片替换

写 $\omega=(\mathcal M,O)$，其零粗场真实分布为 $\pi$。定义
$$
 H_\omega(t)=\log\mathbb E(e^{tY}\mid\omega),\qquad
 \widetilde H_\omega(t)=\mathbb E_{U\mid\omega}L_U(t),\qquad
 F(t)=\log\mathbb E_\pi e^{H_\omega(t)},\qquad
 \widetilde F(t)=\log\mathbb E_\pi e^{\widetilde H_\omega(t)} .
$$
$F$ 是加了原格块惩罚后的真实源对数配分函数，$\widetilde F$ 只将这一个固定片内异常方向的对数条件源函数取均值。剩余记录在两个配分函数中均先指数化再积分。对任一上述源及单片，一致有
$$
 \left|F^{(4)}(0)-\widetilde F^{(4)}(0)\right|
                    \le r^{-5/6+o(1)}=o(d_r).                       \tag{6}
$$

令 $J_\omega=H_\omega-\widetilde H_\omega$。逐记录 $J_\omega'(0)=0$。由全方差公式，$J_\omega''(0)$ 是异常方向混合下的条件磁化均值方差。结合 (4) 及均值极差，$\|J_\omega''(0)\|_{L^2(\pi)}\le r^{-1+o(1)}$。用上述十三次插值读取三阶导数，则好事件上
$$
 |J_\omega'''(0)|\le C(lB)^2t^{-1}+C(1+K_*)^{14}t^{11}.
$$
同取 $t=r^{-1/12}$，由 (4) 的四次矩得 $\|J_\omega'''(0)\|_2\le r^{-11/12+o(1)}$。坏事件对这两个二次矩亦可用 $r^{-10}$ 失败率与 $|Y|\le r^{5/6+o(1)}$ 处理。(1) 已给 $\mathbb E_\pi|J_\omega^{(4)}(0)|\le r^{-5/6+o(1)}$。

记 $s_\omega=H_\omega'(0)$，$v_\omega=H_\omega''(0)$。由 Jensen 与条件方差，$\|s_\omega^2\|_2+\|v_\omega\|_2\le2(\mathbb E_{\mu_0}Y^4)^{1/2}$，$\mu_0$ 为加了格块惩罚的原态。相对于格块惩罚前的原态 $\mu$，归一化常数由 Jensen 下盖为 $\exp[-m/(2\tau)]$。在 $\mu$ 下，零场自旋翻转对称与 DSS 给 $Y$ 次高斯代理 $\|e\|_1^2$。故
$$
 \mu_0(|Y|>s)\le\min\{1,2\exp[m/(2\tau)-s^2/(2\|e\|_1^2)]\}.
$$
积分此尾界即知 $\|s_\omega^2\|_2+\|v_\omega\|_2$ 至多为多对数量级。

写 $J_j=J_\omega^{(j)}(0)$，$s^0=s_\omega-\mathbb E_\pi s_\omega$。对完整混合精确微分给出
$$
 F^{(4)}-\widetilde F^{(4)}
   =\mathbb E_\pi J_4+4\operatorname{Cov}_\pi(s_\omega,J_3)
        +6\operatorname{Cov}_\pi(v_\omega,J_2)-3\operatorname{Var}_\pi(J_2)
        +6\operatorname{Cov}_\pi((s^0)^2,J_2)
                 \quad(t=0).
$$
各交叉项用 Cauchy–Schwarz，得 (6)。若 $\omega$ 改为全窗口匹配位置及全部普通方向，$U$ 改为全窗口异常方向，则给定 $\omega,U$ 后只有原铁磁自旋的硬钉条件律。一条方向在 $tY$ 下的直接均值影响由 (2) 给出，各 $U$ 的对数源函数极差仍为 $C|t|lB$。(4) 原已在整个窗口计数。所以 (6) 对这个同时替换也成立，可取任意固定 $\tau>0$。这个版本把异常方向先作平均，其余普通方向仍按真实权重积分。

## 在完整窗口中直接禁止近遇

在每个胞内取所有无序不同微站对 $e=\{x,y\}$ 为候选边。写 $a=2/(\tau v_r)$，$z=e^a-1$，$p=z/(1+z)$。给定原自旋，称 $e$ 兼容当 $\sigma_x\ne\sigma_y$，兼容边集记为 $\mathcal A_\sigma$。格块罚因子有另一个精确展开，
$$
 e^{-\sum_i S_i^2/(2\tau v_r)}
       =e^{-mn^2/(2\tau v_r)}
          \prod_{e\in\mathcal A_\sigma}(1+z).
$$
这表示各兼容边以概率 $p$ 独立标记。采用同一立方窗口的周期微观距离定义排斥：所有已标记的端点，包括同一边的两端，须两两距离大于 $q=K\log(2+mn)$。这也禁止两边共用端点。周期化只用于排斥的几何计数，原自旋仍为无限体积临界态。记 $Z_{\mathrm{sep}}(\sigma)$ 为将上式的乘积展开后，仅保留符合排斥的标记集的总权（略去公共的指数常数），$Z_{\mathrm{all}}(\sigma)=(1+z)^{|\mathcal A_\sigma|}$。$\mu_{\mathrm{sep}}$ 和 $\mu_0$ 分别按 $Z_{\mathrm{sep}}$ 与 $Z_{\mathrm{all}}$ 对原态重权并归一化。取 $u=(2\lfloor q\rfloor+1)^3$。对所有微观自旋，有只依赖窗口的常数 $c_{r,L}=-p^2 n^2(mn)u/8$ 满足
$$
 \left|\log\frac{Z_{\mathrm{sep}}(\sigma)}{Z_{\mathrm{all}}(\sigma)}
                        -c_{r,L}\right|
   \le C_\tau\left\{\frac{mnu^2}{\chi_r^3}
              +\frac{mu}{\chi_r}+\frac{mu^2}{\chi_r^2}
              +\frac{u}{\chi_r}\sum_i X_i^2\right\}.                \tag{7}
$$
这里及以下 $r$ 足够大，所有固定 $\tau>0$ 均可。特别地，$\chi_r\gtrsim r^{4/3}$ 给出
$$
 \left\|\frac{d\mu_{\mathrm{sep}}}{d\mu_0}-1\right\|_{L^2(\mu_0)}
                   \le r^{-1+o(1)},\qquad
 \left|\kappa_{4,\mu_{\mathrm{sep}}}(Y)
             -\kappa_{4,\mu_0}(Y)\right|
                   \le r^{-1+o(1)}=o(d_r).                           \tag{8}
$$
两式均已按全部位置及方向的真实权重积分。确定源满足前述多对数一范数即可，上界对整个多对数窗口一致。保留下来的正权匹配逐项对应相距至少 $q$ 的异向硬钉，给定标记位置和方向后仍然是原铁磁模型的硬钉条件律。

**固定自旋的二标记展开。** 先删去自身端点距离至多 $q$ 的短边，总对数代价至多 $a mnu$。在余下兼容边上作冲突图，两边各有一端相距至多 $q$ 时相连。其最大度 $D\le Cnu$，顶点数至多 $mn^2$。正活动度 $z$ 的独立集配分函数相对于自由乘积有对数差
$$
       -p^2\,\#\{\text{无序冲突对}\}
                         +O(mn^2p^3(D+1)^2).
$$
逐个加入候选边即可证明。给定已加入的图，任一顶点的单点条件占据概率为 $p$ 或 $0$，故一顶点边缘为 $p+O(p^2D)$，两个不同顶点同时占据率至多 $p^2$。若新顶点有 $d\le D$ 个此前邻居，邻居至少一枚被占的概率 $w$ 依 Bonferroni 等于 $pd+O(p^2(D+1)d)$。加入新顶点的对数增量扣除 $\log(1+z)$ 后是 $\log(1-pw)=-p^2d+O(p^3(D+1)d)$。累加得式。这里 $pD=O_\tau(u/\chi_r)$。

令 $x\sim y$ 表示两个微站的周期距离至多 $q$，含 $x=y$。所有兼容边在 $x$ 的度数恰为 $d(x)=(n-\sigma_x S_{i(x)})/2$。因此
$$
  \#\{\text{无序冲突对}\}
            =\frac12\sum_{x\sim y}d(x)d(y)+O(mn^2u^2).
$$
右侧对 $x,y$ 作有序求和。边与自己配对多计至多 $Cmn^2$。一边为短边的候选冲突对至多 $C(mnu)(nu)$。不同两边有两个以上近遇时，若两次近遇共用一个端点，先选该点、它的同边搭档和另边两个近遇点，至多 $C(mn)n u^2$ 种；若端点互异，选第一条边后另两点各有至多 $u$ 个选择。

将 $d(x)d(y)$ 展开，常数部分给 $c_{r,L}$。每个 $x$ 有相同的 $u$ 个邻点，两份线性和按胞合并，每一份的绝对值为 $nu\sum_i S_i^2$（略去公因子 $1/4$）。二次和用 $|S_i S_j|\le(S_i^2+S_j^2)/2$，也至多 $nu\sum_i S_i^2$。代 $p=O_\tau((n\chi_r)^{-1})$ 与 $v_r\asymp n\chi_r$，得 (7)。

**源的四阶响应。** 设右侧前三项之和为 $\varepsilon_r$，末项系数为 $\delta_r$，并写 $V=\sum_i X_i^2$。有 $\varepsilon_r\le r^{-1+o(1)}$ 和 $\delta_r\le r^{-4/3+o(1)}$。由 (6) 之前的真实惩罚态尾界，$\mu_0(\max_i X_i^2>s)\le\min(1,2m e^{m/(2\tau)-s/2})$。令 $s_0=2\log(2m)+m/\tau$，则 $\max_i X_i^2$ 由 $s_0$ 加上参数 $1/2$ 的指数变量作随机上盖。因 $V\le m\max_i X_i^2$，$\delta_r m s_0=o(1)$，有 $\mathbb E_{\mu_0}[(1+V)^4e^{4\delta_r V}]\le r^{o(1)}$。在 (7) 扣掉确定常数后，$|e^x-1|\le |x|e^{|x|}$ 给出相对权的 $L^2$ 误差 $r^{-1+o(1)}$；归一化仍有同一误差。$\|Y^4\|_{L^2(\mu_0)}\le r^{o(1)}$ 也由此尾界给出。两种态都自旋翻转对称，分别比较二、四阶矩即得 (8)。

式 (8) 使全部普通标记之间保持对数级微观距离。剩下的原模型输入是这些稀疏、分散标记在相隔多个胞时的共同磁化响应，以及它对母块有效四阶顶点负部的影响。

## 全窗口偶极的零场线性响应

在 (7)–(8) 取 $q=(\log(2+mn))^2$，其证明和幂次均保持成立。给每枚候选标记 $e=(x,y)$ 任意固定端点次序，写 $b_e=\delta_x-\delta_y$。对实际分离位置 $M$，令 $K_M=(b_e^\top G b_f)_{e,f\in M}$，$G$ 为加粗场惩罚与任何硬约束以前的原零场二点。对每个固定 $A>0$，以至少 $1-r^{-A}$ 的概率，
$$
 \|K_M-\operatorname{diag}K_M\|_{\ell^2\to\ell^2}
     \le \frac{C}{\tau}
        +C_A\left(\frac{q^3}{\tau\chi_r}
             +\sqrt{\frac{Lr\log r}{\tau\chi_r}}
             +\frac{\log r}{q}\right)
     =\frac{C}{\tau}+o(1).                                          \tag{9}
$$
常数 $C$ 与 $L$ 无关，概率对生成位置时所给的每份真实自旋条件一致。$\tau$ 可取任一固定正数，取大时使整个窗口的非对角范数小。这是对任意位置依赖系数的偶极响应，保留两端真实符号。

设 $D$ 是全部候选边的微站关联矩阵，第 $e$ 列为 $b_e$。在每胞是完全图，故 $DD^\top=nP$，$P$ 投影到逐胞和为零的测试。[胞内平衡源易感率](ym-block-input.md)给 $\|PGP\|\le C\chi_r$，于是 $\|D^\top GD\|\le Cn\chi_r$。在这个候选矩阵中把对角及至少一对端点周期距离 $\le q$ 的项置零，称为 $H$。每行至多删除 $Cnu$ 项，原矩阵逐项绝对值不超过 $4$，因而 $\|H\|\le Cn(\chi_r+u)$。红外上盖给 $\|H\|_{\max}\le C/q$，且
$$
                  \|H\|_{1\to2}^2\le Cn Lr .
$$
后式对固定标记的两个端点分别使用 $\sum_{z\ {\rm 在窗口}}G(x,z)^2\le C Lr$，每个微站出现于至多 $n-1$ 条候选边。周期排斥保证未删条目的真实格距离也大于 $q$。

给定真实自旋，在分离位置气体中每个候选占据的全条件概率为 $0$ 或 $p$，顺次耦合即可将其占据集包含在独立 Bernoulli-$p$ 选点 $R$ 内。任意实对称矩阵的主子矩阵谱范数在扩充指标集时单调。对零对角 $H$ 用 Tropp 的随机主子矩阵定理，取矩阶 $s\ge\max(2\log(mn^2),A\log r)$，有
$$
 \big(\mathbb E\|H_{R,R}\|^s\big)^{1/s}
    \le C\{s\|H\|_{\max}+\sqrt{ps}\|H\|_{1\to2}+p\|H\|\}.
$$
Markov 给 (9)，因为在分离位置上 $H_{M,M}$ 正是 $K_M$ 的非对角部。对角为 $2(1-G(x,y))\le2$。若原场为具有同一 $G$ 的中心高斯场，再条件于所有标记的两端和均为零，剩余偶极的协方差由 Schur 补在半正定序下小于等于 $K_M$，从而上端仍为 $2+C/\tau+o(1)$。真实 Ising 态的硬钉条件四点响应还需要额外输入。[Tropp，定理 1.1](https://tropp.caltech.edu/papers/Tro08-Norms-Random-v3.pdf)
