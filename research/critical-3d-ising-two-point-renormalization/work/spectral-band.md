# 一枚真横键在有限磁能带上的四点缺额

取轴向为 $e_1$，横键为 $e=e_2$。在原临界无限自由态中，或在同温度参数 $b>0$ 的纵向无限自由柱中，将横键平移至第 $n$ 层。比较同一模型的两个居中偶观测
$$
 E_x=\sigma_x\sigma_{x+e}-\langle\sigma_x\sigma_{x+e}\rangle,\qquad
 W_x= (\sigma_x\tau_{x+e}+\sigma_{x+e}\tau_x)/\sqrt2 ,
$$
其中 $\tau$ 是独立原副本。记它们各自的轴向协方差为 $C_E(n),C_W(n)$，相应的正转移能量谱为 $\mu_E,\mu_W$，即 $C_J(n)=\int e^{-nH}\mu_J(dH)$ 于 $n>0$。有限柱中是同一个原转移矩阵及其张量平方的真能级和。全格可在逐渐增大的自由柱上抽取 $z=e^{-H}\in[0,1]$ 的正矩测度，所有固定层的相关收敛、紧区间矩确定性给所述表示。$z=0$ 的可能质量不影响下述有限能窗。

## 真连接的固定份额

写 $a=0,c=e,d=ne_1,f=ne_1+e$，下面 $n\ge1$。两副本独立性给 $C_W(n)=G_{ad}G_{cf}+G_{af}G_{cd}$。由两有源电流的换源恒等式，
$$
 C_W(n)-C_E(n)=-\kappa_4(\sigma_a,\sigma_c,\sigma_d,\sigma_f)
   =2G_{ad}G_{cf}\,\mathbb P^{ad,cf}(a\longleftrightarrow c)
   \ge 2\kappa(b)G_{ad}G_{cf},\quad
 \kappa(b)=1-\operatorname{sech}^4 b>0 .                     \tag{1}
$$
四个磁端互异。给定两份电流各边的奇偶形状后，各边重数独立。偶数边空置的条件概率为 $1/\cosh b$，奇数边必开。根部和远端两条不同的横键，在两份电流中只要有一次开通，两个原源分量就已接通，因为各份电流连接自己的两个源。四次全空的条件概率至多为 $\operatorname{sech}^4 b$。先在有限自由图应用，再耗尽即可。这是原四点的下界，未给谱差规定符号。[换源表示及重合标签约定](https://arxiv.org/html/2112.04248)

## 真实有限柱的能带

置 $q(n)=G_{\beta_c}(ne_1)$。有固定 $M$ 和 $c>0$ 使下述结论成立。对每个 $R=2^j$，取横半宽 $\lceil MR\rceil$、逆温 $b_R=\beta_c-R^{-3}(1+\log R)^{-2}$ 的柱。任给 $0<d_0<1$，可固定 $0<a_0<B<\infty$，使得在下密度至少 $d_0$ 的二幂指标上，
$$
 \int_{a_0\le RH\le B} e^{-RH}(\mu_W-\mu_E)(dH)
       \ge c\,q(R)^2 .                                             \tag{2}
$$
这里谱测度属于该层选定的有限截面。平滑端点 $q(R)=R^{-3/2}\ell(R)$、$\ell$ 慢变时，(2) 在同一个固定能窗对全部充分大整数 $R$ 成立，还可将上述温差换为任一固定 $\kappa_0 R^{-2}$，$\kappa_0>0$。

为证无正则性的断言，采用[原格径向展开及全半径相对误差](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)。因 $q(n)=(1+o(1))L(n)/(4\pi n)$ 且 $L$ 递减，有
$$
 q(k)/q(R)\le(1+o(1))R/k\qquad(k\ge R\to\infty)
$$
且误差对 $k$ 一致。[横面反射及热积分](cylinder-resolvent.md)分别将两条轴磁腿的去边损失上盖于 $4q(2(\lceil MR\rceil-1))$，温移损失上盖于 $C(\beta_c-b_R)B^{\rm cyl}(\lceil MR\rceil+1)$。中心偏移一格，只使最短镜距减二。三维红外给柱内平方和 $B^{\rm cyl}(W)\le CW$，点态临界下界给 $q(R)\ge cR^{-2}$。故温移损失为 $o(q(R))$，固定 $M$ 充分大后两腿各至少为 $q(R)/2$。由 (1) 得到全能谱的 Laplace 差至少为 $c_0q(R)^2$，其中 $c_0>0$ 固定。若已知正则端点，固定纵横比柱中 $B^{\rm cyl}(MR)\le C_\eta R^{2\eta}$ 对每个小 $\eta>0$ 成立：按三维壳求到 $MR$，更远处每层仅有 $O_M(R^2)$ 格点，并用 $G(x)\le C_\eta(1+|x|_\infty)^{-3/2+\eta}$。于是温差 $\kappa_0R^{-2}$ 同样只损失 $o(q(R))$。正则分支也可以直接用 $q(2MR)/q(R)\to(2M)^{-3/2}$ 估价镜面，无需径向稿。

去掉窗外的谱差，只须上盖正测度 $\mu_W$ 的两端。柱内各磁腿由 GKS 和 MMS 至多为原 $q(n)$，故 $C_W(n)\le2q(n)^2$。低能 $H<a_0/R$ 处，$e^{-\lfloor R/a_0\rfloor H}\ge e^{-1}$，从而
$$
 \mu_W([0,a_0/R))\le e C_W(\lfloor R/a_0\rfloor)
            \le2e(1+o(1))a_0^2 q(R)^2 .
$$
高能 $H>B/R$ 处的加权质量至多为 $2 e^{-B/2}q(\lfloor R/2\rfloor)^2$。先取小 $a_0$。对 $R=2^j$ 令 $l_j=\log[q(2^{j-1})/q(2^j)]\ge0$，望远镜与 $q(2^J)\ge c2^{-2J}$ 给 $\sum_{j=1}^J l_j\le2J\log2+C$。因此 $l_j\le K$ 的下密度至少为 $1-2\log(2)/K$。选 $K$ 使其超过 $d_0$，然后取 $B$ 足够大，使两端合计小于 $c_0q(R)^2/2$。在正则端点 $q(\lfloor R/2\rfloor)/q(R)\to2^{3/2}$，无需选层。有限柱证明逐半径完成，也直接适用于精确临界全格。

## 正则变化时的每一固定能带

若全格 $q(n)=n^{-p}\ell(n)$，$p>0$，正则变化，MMS 给 $q(n+1)\le G(ne_1\pm e)\le q(n)$。因此全格
$$
 C_W(\lfloor tR\rfloor)/q(\lfloor R\rfloor)^2\to2t^{-2p},\qquad
 0\le C_E(\lfloor tR\rfloor)\le C_W(\lfloor tR\rfloor)
                         -2\kappa(\beta_c)q(\lfloor tR\rfloor)^2.       \tag{3}
$$
固定 $t>0$。取 $\nu_R^J(A)=\mu_J(\{H:RH\in A\})/q(\lfloor R\rfloor)^2$。由正谱 Laplace 收敛和唯一性，
$\nu_R^W\to [2/\Gamma(2p)]s^{2p-1}ds$ 在紧能窗弱收敛。对 $E$ 不必假设逐尺度极限。任取固定 $0<u<v<\infty$ 与迟到的对数区间 $[s_i,s_i+w_i]$，其中 $s_i,w_i\to\infty$，则
$$
 \liminf_i\frac1{w_i}\int_{s_i}^{s_i+w_i}
   (\nu_{e^s}^W-\nu_{e^s}^E)([u,v])\,ds
  \ge \frac{2\kappa(\beta_c)}{\Gamma(2p)}
                      \int_u^v y^{2p-1}dy .                          \tag{4}
$$
这允许任意预先选定的窄能窗，且 (4) 中没有指数权。

证明时，正测度 $\nu_R^E$ 在每个紧窗的质量一致有界，由 (3) 在 $t=1$ 即得。对数区间平均的任一含端点零的局部弱极限 $\nu$，在伸缩 $s\mapsto s+\log c$ 下只付两个定长边段；正则变化把 $q(\lfloor cR\rfloor)/q(\lfloor R\rfloor)$ 的系数一致送到 $c^{-p}$。故 $\nu(c A)=c^{2p}\nu(A)$，其形式只能是 $d\nu=k y^{2p-1}dy$，在零点无原子。用 (3) 在 $t=1$ 的 Laplace 上盖和正测试的截断，得 $k\Gamma(2p)\le2[1-\kappa(\beta_c)]$。Laplace 中实时间与整数时间的夹逼只需取相邻整数及 (3)。该极限在 $u,v$ 无原子，代回区间给 (4)。

## 让四枚磁端的格距同时发散

将横向分裂改为固定整数 $h$ 步。在近、远端各取一条长 $h$ 的横向直路。给定两份源电流的各边奇偶后，并图每边开通概率至少为 $b_0=1-\operatorname{sech}^2\beta_c$，并在不同边间独立。任一路全开即接通，因此可用 $\kappa_h=1-(1-b_0^h)^2\ge b_0^h$ 代替 (1) 的常数。由于 $q(n+h)\le G(ne_1\pm he_2)\le q(n)$，对每个固定 $h$，(4) 在精确临界全格同样成立，只将常数换为 $\kappa_h$。

在平滑端点，(2) 的原格下界尺度为 $R^{-3}\ell(R)^2$，(4) 的参照密度为 $s^2ds$。接用[折叠壳的端点振幅结论](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md) $\ell(R)\to\infty$，可对每个预定的 $[u,v]\subset(0,\infty)$ 递推选出 $h\to\infty, R_h\to\infty$，使 $h/R_h\to0$ 且
$$
 R_h^3(\mu_{W,h}-\mu_{E,h})([u/R_h,v/R_h])\longrightarrow+\infty .
$$
具体地，固定 $h$ 后在足够晚的对数窗口以 (4) 选一个归一化差至少为 $c_{u,v}\kappa_h$ 的半径，并预先令整窗满足 $R>h^2$ 和 $\kappa_h\ell(\lfloor R\rfloor)^2>h$。这里两种局部观测都用长度 $h$ 的分裂，谱差仍是同一原模型的真实四点响应。该推论允许四端格距全趋于无穷；两个近对的尺度与宏观分离距离之比仍趋于零。原磁场本身的 Gaussian 子列与这种微观融合损失可以相容。固定振幅及严格指数还须控制宏观分离磁窗的响应。

## 固定振幅的带权与阶段读数

在全格上，固定 $b>1,p>0$。如果一枚未归一双副本带在全部大实数 $R$ 满足 $R^{2p}\mu_W((1/(bR),1/R])\to c\in(0,\infty)$，则
$$
 n^p q(n)\longrightarrow
   \left[\frac{c\,\Gamma(2p+1)}{2(1-b^{-2p})}\right]^{1/2}.
$$
确实，$C_W(n)\le2q(n)^2\to0$ 排除零能原子；以相邻的 $b$ 倍窄带向零求和，几何支配给 $\mu_W([0,x])\sim c x^{2p}/(1-b^{-2p})$。正谱 Laplace 渐近给 $n^{2p}C_W(n)$ 的极限。无需预设原 $q$ 正则变化：正转移谱使 $q(n+1)/q(n)$ 非减、至多为一，临界下界 $q(n)\ge c'n^{-2}$ 迫使其极限为一，故 MMS 夹逼给 $C_W(n)/q(n)^2\to2$。反向由 (3) 的双副本谱收敛得到该带的极限。若改问阶段界，只要经任意横宽的真实亚临界或临界自由柱观测，$\mu_E([0,H/R])\ge R^{-3+2\epsilon}$ 对固定 $H$ 在无穷多整数 $R$ 成立，就由 $e^{-H}R^{-3+2\epsilon}\le C_E(R)\le C_W(R)\le2q(R)^2$ 得 $p_*\le3/2-\epsilon$。本稿的同带缺额是 (2)、(4) 所述的下界；这两项新的能带极限或储量条件仍待取得。
