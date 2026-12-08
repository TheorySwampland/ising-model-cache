# 用一个正窗测量亚临界白噪声的首项偏差

设三维最近邻 Ising 模型在零外场，$\beta_c/2\le\beta<\beta_c$。取无限自由态的 $G_\beta(z)=\langle\sigma_0\sigma_z\rangle_\beta$、$\chi=\sum_zG_\beta(z)$，并用同温总磁化率归一
$$
 W_{R,\beta}(g)=(R^3\chi)^{-1/2}\sum_xg(x/R)\sigma_x,\qquad
 P_\beta(z)=G_\beta(z)/\chi,\qquad m_j=\sum_z|z|^jP_\beta(z).
$$
这里的 $|z|$ 是 Euclidean 范数。记 $\xi_2^2=m_2/6$，$\ell_\beta$ 为与各正阶矩长度可比的热关联长度。使用此前同温矩估计 $m_j\asymp_j\ell_\beta^j$（下文最多用到 $j=5$）及 $\inf_{\beta\ge\beta_c/2}\ell_\beta>0$。[亚临界二点及同温矩长度](near-critical-pointwise-correlation.md)

固定任意非零实 $g\in C_c^\infty(\mathbb R^3)$，$S_R(g)=R^{-3}\sum_x g(x/R)^2$。设 $D_{R,\beta}=S_R(g)-E W_{R,\beta}(g)^2$。对所有充分大的实宽、所有上述逆温，
$$
        D_{R,\beta}\asymp_g\min\{1,\ell_\beta^2/R^2\}.                 \tag{1}
$$
在 $R\to\infty$ 的任一列上，单个窗的 $D_{R,\beta}\to0$、$\ell_\beta=o(R)$、全场 $W_{R,\beta}$ 趋标准高斯白噪声且所有固定混合矩收敛，三者等价。在这一区域首项还可读出关联长度的绝对系数。任给 $N$，有
$$
 D_{R,\beta}=\frac{\xi_2^2}{R^2}\int |\nabla g|^2
                 +O_{g,N}\big((\ell_\beta/R)^4+R^{-N}\big).          \tag{2}
$$
同宽任意有限个磁源的配分函数，抽去自己的实际协方差后，误差至多为 $O((\ell_\beta/R)^3)$，小于 (2) 的二阶项。因而亚临界趋标准白噪声时，同一窗所见的首项偏差完全来自二点函数。这里刻画的是 $R\gg\ell_\beta$ 一侧；$R\ll\ell_\beta$ 一侧保持原临界归一场的问题见[临界规范的单窗方差检验](thermal-variance-length.md)。

## 二点处的精确系数

由平移不变性，
$$
 D_{R,\beta}=\frac12\sum_z P_\beta(z)R^{-3}\sum_x
                 [g((x+z)/R)-g(x/R)]^2.                               \tag{3}
$$
内和对全部格移 $z$ 与 $\min\{1,|z/R|^2\}$ 双边可比。对足够小的 $|z|/R$，将差分除以 $|z|/R$ 得沿方向 $e=z/|z|$ 的一阶导数加 $O_g(|z|/R)$；离散方向导数平方和收敛到 $\int|e\cdot\nabla g|^2$，在单位球面上一致且有正下界。对有界且离零的位移，离散平方和一致趋于连续平移距离。非零紧支函数无非零平移周期，紧性于是给正下界。对大于支撑直径的位移，离散平方和恰为 $2S_R$。对 (3) 使用 $m_2\lesssim\ell_\beta^2$ 得上界。由 $m_1\gtrsim\ell_\beta$、$m_2\lesssim\ell_\beta^2$ 和 Paley–Zygmund 不等式，有固定正比例的 $P_\beta$ 质量满足 $|z|\ge c\ell_\beta$，给 (1) 下界。

对精细展开，将 (3) 中的离散内和换为连续平方平移距离，误差为 $O_{g,N}(R^{-N})$，对任意格移一致。确实 $g^2$ 的求和可直接用 Poisson 公式，混合积 $g(\cdot)g(\cdot+z/R)$ 的支撑及各阶 $L^1$ 导数均有共同上界。连续内和的一半是 $\int(1-\cos(k\cdot z/R))|\widehat g(k)|^2\,dk/(2\pi)^3$，取 $\widehat g(k)=\int g(x)e^{-ik\cdot x}dx$。由立方对称性，$E_{P_\beta}z_i z_j=(m_2/3)\delta_{ij}$。余项由 $C_gm_4/R^4$ 控制，得到 (2)。特别在 $\ell_\beta=o(R)$ 时，$R^2D_{R,\beta}/(\xi_2^2\int|\nabla g|^2)\to1$。

## 磁源的非高斯项比二点修正低一阶

对任意配对 $ij|kl$，零场 switching 给 $0\le-U_4(x_1,x_2,x_3,x_4)\le2G_\beta(x_i-x_j)G_\beta(x_k-x_l)$，容许重复端点。选取达到四点最大间距 $d$ 的 $ij$。固定一站后在三个位移上求和：可用 $u=x_j-x_i,v=x_l-x_k,w=x_k-x_i$ 作参数，固定一站时它们唯一恢复全部站点。此时 $d=|u|$ 且 $|w|\le |u|$，故锚点 $w$ 至多有 $C(1+|u|)^3$ 种选择。放松对 $v$ 的限制，最后累加有限种配对，得
$$
 \sum_{x_2,x_3,x_4}(-U_4)(0,x_2,x_3,x_4)
 \le C\chi\sum_u(1+|u|)^3G_\beta(u)\le C\chi^2\ell_\beta^3.         \tag{4}
$$
对任意实或复 Schwartz 源 $f$，乘四枚 $|f|$ 时保留一槽的 $\ell^1$ 范数，其余三槽用上确界。因此 $d_f=-\kappa_4(W_{R,\beta}(|f|))\le C_f(\ell_\beta/R)^3$。Young 卷积界也给 $V_{|f|}=E W_{R,\beta}(|f|)^2\le R^{-3}\sum|f(x/R)|^2$。这些估计在有限维源空间的紧集上一致。

写 $V_f=E[W_{R,\beta}(f)^2]$，对复源按双线性延拓。同协方差高斯的每个偶数阶自旋矩减去真实偶矩，逐个位置非负，由铁磁 Wick 上盖得到。展开指数并对每一槽取绝对值，因此
$$
 \left|E e^{W_{R,\beta}(f)}-e^{V_f/2}\right|
 \le e^{V_{|f|}/2}-E e^{W_{R,\beta}(|f|)}
 \le e^{V_{|f|}/2}d_f/24.                                            \tag{5}
$$
末步对正源使用 Lee–Yang 乘积：$V_{|f|}/2-\log E e^{W(|f|)}=\sum_j(s_j-\log(1+s_j))\le\sum_j s_j^2/2=d_f/24$。可先取有限支撑与自由盒再耗尽。[正源的乘积与四阶缺口](fourth-cumulant-source-flow.md)

取 $f=it g$ 并用 (2)，亚临界态的实际特征函数满足
$$
 E e^{it W_{R,\beta}(g)}
  = e^{-t^2\|g\|_2^2/2}
    \left(1+\frac{t^2\xi_2^2}{2R^2}\|\nabla g\|_2^2\right)
       +O_{g,t,N}((\ell_\beta/R)^3+R^{-N}),\qquad \ell_\beta\le R .   \tag{6}
$$
同样的双线性展开适用于紧支光滑复源。联合紧性由前述共同二矩 Schwartz 半范数得到，(3) 对 Schwartz 测试按尾部截断延拓，而 (5) 的局部一致复源估计传递所有混合矩。反过来，若全场趋标准白噪声，则任一实紧支源二矩收敛，由正包络的统一 Wick 矩界即使仅假设弱收敛也成立。代回 (1) 即得长度必要性。对任给固定 $t\ne0$ 及正源，$\log E e^{t W(g)}\le t^2 E W(g)^2/2$；所以若只知该单窗在这一个剂量的压力趋标准白噪声值，(1) 仍使原列全场及所有混合矩趋标准白噪声。

更明确地，对任一固定 $t\ne0$ 和非零非负紧支光滑 $g$，设 $H_{R,\beta}(t)=t^2S_R(g)/2-\log E e^{t W_{R,\beta}(g)}$。正源乘积给 $0\le H-t^2D_{R,\beta}/2\le t^4d_g/24$，而 $\log E e^{tW}\ge0$。故在所有充分大实宽上 $H\asymp_{g,t}\min(1,\ell_\beta^2/R^2)$，并且当 $\ell_\beta=o(R)$ 时，
$$
 \frac{2R^2 H_{R,\beta}(t)}
 {t^2\,\xi_2^2\,\int|\nabla g|^2}\ \longrightarrow\ 1 .
$$
这给只用一个固定强度的真实磁压力读出二阶矩关联长度的办法；归一只使用同温总磁化率和已知格窗。

## 从第二个剂量读出零动量连通四点

令 $\chi_4^+=\sum_{y,z,w}(-U_4)(0,y,z,w)$，$g_4(\beta)=\chi_4^+/(\chi^2\ell_\beta^3)$。式 (4) 给 $0<g_4(\beta)\le C$。置 $q=\ell_\beta/R\le1$，固定上述非零非负光滑窗，记 $Z(t)=E e^{tW_{R,\beta}(g)}$。对任意固定 $t\ne0$，有
$$
 \frac{2[4\log Z(t)-\log Z(2t)]}{t^4 q^3\int g^4}
       =g_4(\beta)+O_{g,t,N}(q^{3/2}+R^{-N}).                       \tag{7}
$$
两次实磁压在同温同宽读取，任何协方差修正都在该组合中精确消失。$\beta$ 可沿原列趋向临界值，(7) 给相对于有界无量纲耦合的绝对误差。

为证明 (7)，把 (4) 的四点和再乘最大间距 $d$ 的平方，右端改为 $C\chi\sum_u (1+|u|)^5G_\beta(u)\le C\chi^2\ell_\beta^5$，仍由同温矩长度估计。对位移 $a=(y,z,w)/R$ 考察
$$
 T(a)=\int g(x)g(x+y/R)g(x+z/R)g(x+w/R)\,d^3x .
$$
格和与该积分的误差 $O_{g,N}(R^{-N})$ 对全部位移一致，按 (2) 的求和论证得到。$T(0)=\int g^4$，每个偏导在零点均为零，因为 $\int g^3\nabla g=0$；二阶导数全域有界。故 $|T(a)-T(0)|\le C_g d^2/R^2$。先在四点格和内对共同平移求和，再用这两项估计，得到
$$
 d_g=g_4(\beta)q^3\int g^4+O_{g,N}(q^5+q^3R^{-N}).
$$
正源的 Lee–Yang 乘积对固定实剂量给 $\log Z(t)=t^2 V_g/2-t^4 d_g/24+O_t(d_g^{3/2})$。事实上 $|\log(1+u)-u+u^2/2|\le u^3/3$ 对 $u\ge0$，且 $\sum_j s_j^3\le(\sum_j s_j^2)^{3/2}$。取 $4\log Z(t)-\log Z(2t)$ 即得 (7)。合并 (2)，单剂量的磁压亏损还满足
$$
 H_{R,\beta}(t)=\frac{t^2\xi_2^2}{2R^2}\int|\nabla g|^2
            +\frac{t^4}{24}g_4(\beta) q^3\int g^4
            +O_{g,t,N}(q^4+R^{-N}).
$$
因此两阶修正分别检验二点矩长度和连通四点的空间总量。式 (7) 仍容许 $g_4(\beta)$ 在趋临界时漂移。
