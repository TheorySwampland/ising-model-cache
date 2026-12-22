# 用一个格点球层比较四点反演

三点放在同一个球面上，反演就只移动第四点。这里证明，在已知全律相似协变的分支，**仅这一类比较就能检出所有四点反演缺陷**。更精确地，四面体四个面的比较给出[碰撞振幅](four-point-collision.md)中 Ward 向量的四个法向分量。对最近邻格点模型，每个比较都是同一层原格自旋上的三次观测量，与从内外两侧分别解固定边界 Ising 模型所得磁化之差的相关。在 $\Delta<1$ 时，三个固定光滑面探针还给出内外条件磁化差的均方下界。

## 固定三点的反演

沿用相似协变磁场的分离四点函数 $M$、$g_e=A|x_i-x_j|^{-2\Delta}$ 及 $U=\sum_{ij|kl}g_{ij}g_{kl}-M$。在非退化四面体上，$E_{ij}=g_{ij}\partial_{g_{ij}}U$，$a_i=\sum_{j\ne i}E_{ij}-U$，$L=\Delta\sum x_i a_i$；由齐次性 $\sum_i a_i=0$。导数取几乎处处值。对球 $S$ 的反演记为 $J$，局部长度因子为 $\lambda(x)=R^2/|x-c|^2$。若前三点 $b=(b_1,b_2,b_3)$ 在 $S$ 上，定义
$$
 D_S(b,y)=\lambda(y)^\Delta M(b,Jy)-M(b,y).
$$
每个 Wick 配对在作差时精确消去。对一切非共线 $b$、分离的球内 $y$ 检验 $D_S=0$，只需使用**一个单位球**。平移、转动及放缩把这些检验传给所有球；外部检验由 $J^2=1$ 给出。

为说明完备性，轮流取四面体中与 $x_l$ 相对的面为 $b$。以面的外心为原点，外接圆半径为 $r$，平面单位法向为 $n_l$，有符号高为 $h_l=n_l\cdot x_l$。取球心 $t n_l$、半径 $\sqrt{t^2+r^2}$，记所得球为 $S_t$。令 $P$ 为该面所在平面的反射。前三点被 $P$ 及 $J_t$ 逐点固定；磁场对 $P$ 的协变给出 $M(b,J_t y)=M(b,PJ_t y)$。在分离点的有界集上，
$$
 PJ_t y=y+t^{-1}\big[2(n_l\cdot y)y+(r^2-|y|^2)n_l\big]+O(t^{-2}),\qquad
 \lambda_t(y)=1+2t^{-1}n_l\cdot y+O(t^{-2}).
$$
三条面内边的 $g_e$ 不变，另三条变成 $g_{il}\lambda_t(x_l)^{-\Delta}$。这条**精确的边长公式**和 Wick 抵消直接给
$$
 b_l:=\tfrac12\lim_{t\to+\infty} tD_{S_t}(b,x_l)
   =\Delta h_l\big(\sum_{i\ne l}E_{il}-U\big)=n_l\cdot L .          \tag{1}
$$
最后一步用了另外三个顶点都在该平面内。若四点协变，该读数为零。反向取 $N=\sum_l n_l n_l^{\mathsf T}$，则 $N$ 在每个非退化四面体上正定：一个顶点处三面的法向组成对偶基的三个非零倍数。令 $v=\sum_l n_l b_l$，有
$$
 L=N^{-1}v,\qquad |L|^2=v^{\mathsf T}N^{-2}v .                    \tag{2}
$$
右式可直接代入碰撞振幅的形状积分。故若单位球的这些读数都为零，振幅等于零，四点函数对任意反演协变。非零振幅必给出某个**有限半径**的非零读数；由分离点连续性，它在一组开构型上保有确定符号。这个判据只需三点信息通过分隔层与单磁源耦合。$N$ 的逆只逐形状使用，积分由已知的 $|L|^2$ 上界控制。

## 最近邻格点上的实现

在网格 $a\mathbb Z^3$ 用 $\phi_a(v)=c_a\sigma_v$ 表示点自旋，选择 $c_a$ 使体积积分 $X_a(f)=a^3\sum_v f(v)\phi_a(v)$ 沿磁子列趋于所取规范。固定一个球，把球上三个互异点分别舍入到最近格点 $b_i^a$。它们到球面的距离至多为 $\sqrt{3}a/2$，均落在下述分隔层内。有限格公式中用 $b_i$ 简记这些格点。令
$$
 B_a=\{v:\,||v-c|-R|\le a\},\qquad
 H_a(b)=\prod_{i=1}^3\phi_a(b_i)-\sum_{ij|k}G_a(b_i,b_j)\phi_a(b_k),
 \quad G_a=\langle\phi_a\phi_a\rangle .
$$
上式三项各取一次。一根最近邻键无法越过 $B_a$。给定原格自旋 $\tau=\sigma|_{B_a}$，令 $m_{\rm in}(f;\tau)$、$m_{\rm out}(f;\tau)$ 为两侧对 $X_a(f)$ 的条件均值。可先在自由盒中计算：删掉球层后，各连通分支只在接触球层的最近邻键上接受由 $\tau$ 产生的外场，两边的配分函数分解。再对外部条件均值取无限体积极限，或直接使用同一自由态的条件期望。给定支撑在球内且离层有正距离的 $f$，令 $f^J(w)=\lambda(w)^{3-\Delta}f(Jw)$；取紧支撑避开球心，使外部测试也有紧支撑。有限格上实际测量的是
$$
 \mathbb E_{\tau}\big[H_a(b)\{m_{\rm out}(f^J;\tau)
                                  -m_{\rm in}(f;\tau)\}\big].       \tag{3}
$$
若 $f$ 在外部，两侧指标随之互换。按全期望公式，(3) 精确等于 $\mathbb E[H_a(b)X_a(f^J-f)]$。$H_a$ 的线性扣除使后者逐项为原四阶累积量的差。球外磁化由同一个球层的自旋作边值；有跨过该层的长键时，上述两个独立边值问题的表示就失去依据。参见[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)。

固定 $S,b,f$，式 (3) 沿磁子列趋于 $\int f(y)D_S(b,y)\,dy$。确实，[原格分离磁矩的局部一致收敛，第 (2) 式](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)从同一子列的磁窗联合矩收敛推出，对任意舍入的互离点均适用。因此 (3) 展开后各项的 Riemann 和收敛；再用 $w=Jy$ 换元及固定球面点的二点权即得结论。对 (1) 的曲率系数，先取磁子列极限，再把第四窗缩到一个分离可微构型，最后令 $t\to\infty$。这个顺序只用固定球上的格点收敛。

## 在同一张固定球层上检出缺陷

在物理区间 $1/2<\Delta<1$（以下论证只需 $0<\Delta<1$），还可以固定同一个单位球及其一层格点 $B_a$，不随三元组移动。若 $C_4>0$，则存在光滑源 $f$ 支在球内、与球面和球心分离，使
$$
 \liminf_{a\to0}
 \big\|m_{\rm out}(f^J;\tau)-m_{\rm in}(f;\tau)\big\|_2>0          \tag{4}
$$
沿同一磁子列成立。区别内外磁化的球层观测量可由**三个固定的光滑面探针**制备。以下给出其归一化下界；各固定线性面探针对这项差的极限响应则为零。

设 $S$ 为单位球，$dS$ 为面积元。取三个互不相交的光滑非负面探针 $s_i$。在 $S$ 的法向坐标中把 $s_i\,dS$ 分别向内、外侧距离 $\delta$ 处磨光，宽度取 $\delta/4$，把所得体积磁窗记为 $Z^\pm_{i,a,\delta}$（$-$ 为内侧）。取非负、质量为一的法向权，并计入法向坐标的 Jacobian。记 $b_{i,a,\delta}=\mathbf E[Z^-_{i,a,\delta}\mid B_a]$。当 $a\ll\delta$ 时，最近邻条件独立精确给出
$$
 \mathbf E\operatorname{Var}(Z^-\mid B_a)
 +\mathbf E\operatorname{Var}(Z^+\mid B_a)
 +\big\|\mathbf E[Z^- -Z^+\mid B_a]\big\|_2^2
 =\|Z^- -Z^+\|_2^2 .                                                \tag{5}
$$
先去格距，再令 $\delta\to0$，右边趋于零。事实上，四种二点积分都趋于同一个面探针的方差，二维面上的奇性 $|b-b'|^{-2\Delta}$ 可积，局部法向推移的二点积分被一个共同的可积角向核控制。于是在此顺序下，$b_i-Z^-_i$ 趋零于 $L^2$；也趋零于每个有限的 $L^p$。后一结论用正磁窗的 Wick 上界控制一切高偶矩，对条件均值用 Jensen，再作插值。因而三只条件均值的乘积同样可以在 $L^2$ 中用三个内侧磁窗的乘积替换。此处不取任何原格尖锐面场的极限。

定义 $H_{a,\delta}=b_1 b_2 b_3-\sum_{ij|k}\mathbb E[Z^-_i Z^-_j]b_k$。对第四窗内外之差记 $d_a=m_{\rm out}(f^J;\tau)-m_{\rm in}(f;\tau)$。由于 $H_{a,\delta}$ 可由 $B_a$ 读取，其与 $d_a$ 的内积等于其与 $X_a(f^J-f)$ 的内积。用 (5) 把 $b_i$ 换为内侧磁窗，误差由 $\|X_a(f^J-f)\|_2$ 乘上述 $L^2$ 近似误差控制。各个固定体积测试先取磁子列极限。最后令 $\delta\to0$，面探针间有正距离，分离四点函数连续，二点配对在反演下相消。于是
$$
 \lim_{\delta\downarrow0}\limsup_{a\to0}
 \left|\langle H_{a,\delta},d_a\rangle-I\right|=0,\qquad
 I=\int_{(S\times S\times S)\times\mathbb R^3}
        \Big[\prod_i s_i(b_i)dS(b_i)\Big] f(y)D_S(b,y)\,dy,          \tag{6}
$$
由二点的球面反演等式，同法将 $H_{a,\delta}$ 换为任何单个面探针的条件均值，(6) 的右侧读数为零。

取面探针和 $f$ 的支撑在上节非零读数的定号邻域，便有 $I\ne0$。记 $M_H=\limsup_{\delta\downarrow0}\limsup_{a\to0}\|H_{a,\delta}\|_2$；上述 Wick 界给 $M_H<\infty$，而 $I\ne0$ 保证 $M_H>0$。Cauchy–Schwarz 对 (4) 给出具体下界 $|I|/M_H$。更精确地，若对这个固定球的全部分离三次面探针及内部磁窗，(6) 的相关都趋于零，则 $C_4=0$。因此三次面读数在红外保留了检出四点反演所需的信息；还需控制真实最近邻条件律对这些探针的响应。
