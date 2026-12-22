# 逐键增加铁磁耦合时逆协方差的正余项

设 $G=(V,E)$ 为有限简单图、零场、自由边界，边 $e$ 的无量纲耦合 $J_e\ge0$ 有限。记 $Q_{xy}=\langle\sigma_x\sigma_y\rangle$。$Q$ 严格正定，因为每个自旋图样都有正概率。采用通常的 Bethe Hessian
$$
 H_{ii}=1+\sum_{e\ni i}\sinh^2 J_e,\qquad
 H_{ij}=-\sinh J_{ij}\cosh J_{ij}\quad(ij\in E),
$$
其余非对角元为零。记 $S=Q^{-1}-H$。以下一切矩阵比较都在全体实源上按二次型理解。Saade–Krzakala–Zdeborová 的高温相关上界在非回溯算子谱半径小于一的区域使用 $H^{-1}$，可参见其式 (7)、推论 2.3。这里直接取真实 $Q$ 的逆，无需假设 $H$ 可逆；所用正余项由删边图的四点给出。[Spectral Bounds for the Ising Ferromagnet on an Arbitrary Given Graph](https://arxiv.org/abs/1609.08269)

## 原格单键恒等式

对 $e=ij$，上标 $0$ 指只去掉该边且保留其余耦合的图。令 $k_e=Z^0/Z$，并在删边图置
$$
 C^0_{ij}(x,y)=-\tfrac12\kappa_4^0(\sigma_i,\sigma_j,\sigma_x,\sigma_y).
$$
则
$$
 \partial_{J_e}S=2 k_e^2 Q^{-1}C^0_{ij}Q^{-1}\succeq0 .             \tag{1}
$$
对任意带号源 $f$，$Y=\sum f_x\sigma_x$，Ding–Song–Sun 的任意实外场协方差比较保证 $h\mapsto\operatorname{Cov}_{hY}^0(\sigma_i,\sigma_j)$ 在零处取最大值；其二阶导数是 $\kappa_4^0(\sigma_i,\sigma_j,Y,Y)$。这证明了所需半正定性。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

为得等式，记 $h=\cosh J_e,\ s=\sinh J_e,\ a=Qf$。两态之间的密度之比只依赖二值自旋积 $T=\sigma_i\sigma_j$。两种条件于 $T=\pm1$ 的律均保持，两个条件的概率之积变为旧值的 $k_e^2$ 倍，因为 $e^{J_e}e^{-J_e}=1$。因此
$$
 \partial_{J_e} E Y^2=\operatorname{Cov}(T,Y^2)
             =k_e^2\operatorname{Cov}^0(T,Y^2).
$$
另由 $e^{-J_e T}=h-sT$ 及 $\sigma_i^2=\sigma_j^2=1$，有 $k_e(Q^0f)_i=h a_i-s a_j,\ k_e(Q^0f)_j=h a_j-s a_i$。在删边图展开四阶累积量，得
$$
 f^T(\partial_{J_e}Q)f
 =2(h a_i-s a_j)(h a_j-s a_i)-2k_e^2 f^T C^0_{ij}f
 =-a^T(\partial_{J_e}H)a-2k_e^2 f^T C^0_{ij}f .
$$
用 $\partial Q^{-1}=-Q^{-1}(\partial Q)Q^{-1}$ 即证 (1)。特别地，在任意独立加键、加大耦合的路径上 $S$ 单调，且 $S\succeq0$，因为零耦合起点 $Q=H=I$。桥边删去后两端独立，三种跨分量的槽数配置均使连通四点为零，故该边的 (1) 恒为零。有正耦合的旁路时 $C^0_{ij}(i,i)=G^0_{ij}>0$，故 (1) 为非零正算子。依次加边可见 $S=0$ 当且仅当正耦合的边构成森林。其余情形的算子不等式并不要求 $H$ 正定。

沿任一递增有限盒耗尽 $\mathbb Z^3$，把盒外站点视作独立自旋，将 $S_\Lambda$ 补零。于是同一 $\ell^2$ 上的 $S_\Lambda$ 单调增加。在 $\beta\le\beta_c$ 有一致算子上盖：条件于奇子格后，偶子格自旋独立，每个条件方差至少 $\operatorname{sech}^2(2d\beta_c)$；反向再做一次，得 $Q_\Lambda\succeq\frac12\operatorname{sech}^2(2d\beta_c)I$。而 $H_\Lambda$ 的范数由行和一致控制。因此 $S_\Lambda$ 强收敛；极限因有限子图的有向序而与耗尽无关。这给固定格上实际长程协方差的一族单调近似。

## 临界前各动量同时成立的热比较

在 $d$ 维最近邻立方格取共同 $J_e=\beta$；本文使用 $d=3$。写 $\omega(k)=2\sum_{\ell=1}^d(1-\cos k_\ell)$，则 Bethe Hessian 的 Fourier 符号为
$$
 H_\beta(k)=1-d(1-e^{-2\beta})+\tfrac12\sinh(2\beta)\,\omega(k).
$$
温度处于 $0\le\beta_1<\beta_2<\beta_c$ 时，对每个实动量 $k$，
$$
 \widehat G_{\beta_2}(k)^{-1}-\widehat G_{\beta_1}(k)^{-1}
 \ \ge\ -d(e^{-2\beta_1}-e^{-2\beta_2})
        +\tfrac12[\sinh(2\beta_2)-\sinh(2\beta_1)]\,\omega(k).       \tag{2}
$$
确实，对固定亚临界 $\beta$，盒二点由可和的 $G_\beta$ 逐元支配，局部收敛及尾和给出 $Q_\Lambda\to Q_\beta$ 的强算子收敛（外部补单位阵）。上述共同谱下盖给逆算子的强收敛。无限格平移不变，故对所有 $k$ 有 (2)，其中从几乎处处到处处用了亚临界 Fourier 级数的连续性。可取 $\beta_1=\beta_2$ 的导数版本，或只使用有限差。特别地，若 $\sum_\ell\cos k_\ell\le0$，$H_\beta(k)$ 随 $\beta$ 单调增加，所以在这整个动量区域升高耦合使真实结构因子 $\widehat G_\beta(k)$ 单调下降。

在 $k=0$ 处令 $\beta_2\uparrow\beta_c$，原 susceptibility 发散，故
$$
 \chi(\beta)\ge [d(e^{-2\beta}-e^{-2\beta_c})]^{-1},\qquad
 \liminf_{\beta\uparrow\beta_c}(\beta_c-\beta)\chi(\beta)
       \ge e^{2\beta_c}/(2d).                                        \tag{3}
$$
三维在临界点附近另有仓内更强的 $(\beta_c-\beta)\chi(\beta)\to\infty$ 结论；这里保留 (3) 作为一般图恒等式的有限温差推论。[临界有源电流的热导数](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) 这个系数还可从两份 susceptibility 加权有源电流直接得到：两起点相邻时，并图未接通要求共同起点键在两流内均为零，按自由终端的真实二点权平均、利用平移不变，每份流在该键为空的平均概率恰为 $e^{-\beta}$。本稿不将 (3) 的振幅写成等式。[Panis 的热导数与不相交概率](https://arxiv.org/html/2406.15243v2#S4)

对 $\beta>0$ 且几乎每个 $k\ne0$，(2) 中 $\beta_2$ 也可取为 $\beta_c$。确实，用有理温度列趋近 $\beta_c$，$\widehat G_{\beta_2}^{-1}-H_{\beta_2}$ 单调并由奇偶子格谱界有统一上盖。红外界 $\widehat G_{\beta_2}(k)\le C/\omega(k)$ 对 $\beta_2\ge\beta_c/2$ 一致，其右侧在三维可积，故结构因子几乎处处趋于一个可积函数。逐格热力学收敛和支配收敛识别该函数为临界二点的 Fourier 密度。临界 $S$ 的上述盒极限同样具有此 Fourier 符号：对所有有限盒和 $\beta<\beta_c$ 的双重单调有向族，先取 $\beta\uparrow\beta_c$ 或先耗尽盒均为同一上确界。

记 $a=d(e^{-2\beta}-e^{-2\beta_c})$、$b=[\sinh(2\beta_c)-\sinh(2\beta)]/2$。于上述动量，
$$
 \widehat G_\beta(k)\ \ge\
 \frac{\widehat G_c(k)}{1+[a-b\omega(k)]\widehat G_c(k)} .           \tag{4}
$$
分母为正由 (2) 及 $\widehat G_\beta(k)^{-1}>0$ 给出。若只需小动量可舍去有利的 $b\omega(k)$。这给任意近临界磁源各动量的统一热下盖，并在其 Fourier 权上积分保留原方差。比较同一温度的两个不同实半径还须进一步控制 $\widehat G_c(k)^{-1}-H_{\beta_c}(k)$ 的动量变化；(1) 单调的是耦合。

## 临界零动量的有限胞误差

取边长为 $L$ 的自由格立方 $D_L$，取其不相交平移铺满全格，只保留每胞的内键。随机均匀平移铺砌的原点，再按 (1) 补回所有跨胞边。由算子单调及平移平均，非负三角多项式
$$
 s_L(k)=L^{-d}\sum_{x,y\in D_L}e^{ik\cdot(x-y)}S_{D_L}(x,y)
$$
满足 $s_L(k)\le S_c(k)=\widehat G_c(k)^{-1}-H_{\beta_c}(k)$ 几乎处处。由有限图先拼有限多个胞再耗尽即可解释无限铺砌；当 $L$ 取二幂时再拼 $2^d$ 枚胞，便得 $s_L(k)\le s_{2L}(k)$ 对所有 $k$。更直接，在亚临界有 $s_{L,\beta}(0)\le\chi(\beta)^{-1}-H_\beta(0)$，有限胞连续，令 $\beta\uparrow\beta_c$ 得 $s_L(0)\le-H_{\beta_c}(0)$。反过来用 $Q_{D_L}^{-1}\succ0$ 及缺面边数精确计算，
$$
 0\le -H_{\beta_c}(0)-s_L(0)
 \le d(1-e^{-2\beta_c})/L .                                        \tag{5}
$$
实际上差额恰为右端减 $L^{-d}\langle{\bf1},Q_{D_L}^{-1}{\bf1}\rangle$。因此临界的零动量余项可从一个自由胞的实际逆协方差单调逼近，并有绝对 $O(1/L)$ 的截断上界。尤其 $L=2^j$ 时，全部后续正增量的总和至多 $d(1-e^{-2\beta_c})/2^j$。这项格尺度控制仍不能给出 $k\asymp L^{-1}$ 时真实磁化率的相对误差。


式 (5) 也给一列只用有限图的临界温度下界。令
$$
 g_L(\beta)=H_\beta(0)+s_{L,\beta}(0)
    =L^{-d}\langle{\bf1},Q_{D_L,\beta}^{-1}{\bf1}\rangle
                   -d(1-e^{-2\beta})/L .
$$
取 $b_L$ 为 $g_L$ 第一次取非正值的 $\beta\ge0$。$g_L(0)=1$，且 $g_L(\beta_c)\le0$，故该首次温度存在。拼胞表明 $g_L\le g_{2L}$，从而
$$
 b_{2^n}\ \uparrow\ \beta_c.                                        \tag{6}
$$
为证极限等于 $\beta_c$，固定任一亚临界 $\beta$。自由胞内 $Q_{D_L}{\bf1}$ 的各个分量均至多为 $\chi(\beta)$。距面大于 $K$ 的分量至少为边长 $2K+1$ 自由胞的中心行和，它随 $K\to\infty$ 增至 $\chi(\beta)$。因此 $L^{-d/2}\|(Q_{D_L}-\chi(\beta)I){\bf1}\|_2\to0$，再乘一致有界的逆协方差矩阵可得 $g_L(\beta)\to\chi(\beta)^{-1}$。在任何闭亚临界温度段，该极限连续严格正，二幂序列单调，故由 Dini 定理一致趋近。这排除首次零点在任何此类区间内聚积，即证 (6)。

例如三维 $b_1=\operatorname{arctanh}(1/5)$。边长二的立方有八个等价顶点。写 $\chi_{\Box}=\sum_jQ_{\Box}(i,j)$，$b_2$ 是 $1/\chi_{\Box}=(3/2)(1-e^{-2\beta})$ 的唯一正根，两侧分别严格下降、上升。为给出可复算的数值，按 $j=\sum_{e}\sigma_{e_-}\sigma_{e_+}$ 分组全部 $2^8$ 份配置。能量 $j=(-12,-6,-4,-2,0,2,4,6,12)$ 的个数是 $(2,16,30,48,64,48,30,16,2)$；同组内总磁化平方之和是 $(0,64,0,192,512,192,384,576,128)$。这两组数分别乘 $e^{\beta j}$ 求和，后者除以前者再除以八即为 $\chi_{\Box}$，给 $b_2\simeq0.204609613$。所得数值仅为 (6) 的第二项。


## 在同一份耦合上冷却整个尺度场

回到题面的 $d=3$，记 $\chi_R=\sum_{x\in Q_R}G_c(x)$、$b_R^2\asymp(R^3\chi_R)^{-1}$。在两个温度均采用原临界的 $b_R$ 形成 $X_c,X_\beta$，并令 $\theta=(\beta_c-\beta)\chi_R\le1$。选固定 $h(x)=(1+|x|^2)^{-4}$。所有 $R\ge1$、$\beta\ge\beta_c/2$，有
$$
 0\le E X_c(h)^2-E X_\beta(h)^2 \le C\sqrt\theta .                  \tag{7}
$$
下界由 $h\ge0$ 及 GKS。上界先将 (4) 分母中的 $-b\omega$ 舍去，从而逐动量有
$\widehat G_c-\widehat G_\beta\le\min(\widehat G_c,a\widehat G_c^2)$，$a\le C(\beta_c-\beta)$。这只用点态上界，积分时无须每个动量差都非负。已有原轴 Stieltjes 响应与全角比较给 $\widehat G_c(k)\le C\chi_{1/|k|}$ 于 $0<|k|\le1$，且 $\chi_s/\chi_r\le C(s/r)^2$ 于 $s\ge r\ge1$；布里渊区其余部分用红外上盖。因此 $\widehat G_c(q/R)\le C\chi_R\max(1,|q|^{-2})$ 对整个动量域有效。[原动量剖面与比较输入](relative-momentum-profile.md)

$h$ 的所有阶导数均可积，Poisson 公式给 $\big|\sum_xh(x/R)e^{ikx}\big|\le C_N R^3(1+R|k|)^{-N}$ 于布里渊区。用 $q=Rk$ 换元，归一因子恰支付 $R^3\chi_R$。在 $|q|\le\sqrt\theta$ 用 $|q|^{-2}$，在 $\sqrt\theta<|q|\le1$ 用 $\theta |q|^{-4}$，两个三维积分均为 $O(\sqrt\theta)$。其余部分因窗的 Fourier 衰减只需 $O(\theta)$。这给 (7)。

两原场可共同实现，且在该耦合中每个 $s>3/2$ 都满足
$$
 E\|h(X_c-X_\beta)\|_{H^{-s}(\mathbb R^3)}^2\le C_s\sqrt\theta .     \tag{8}
$$
取自由 FK 热力学态的单调耦合 $\omega_\beta\subseteq\omega_c$。每枚冷簇独立赋公平的正负色。对每个临界簇，选择其中使 $w_i=b_R\sum_{x\in i} h(x/R)$ 最大的冷簇，并取它的颜色作为临界簇颜色；平手可用一份固定枚举处理。$h$ 可和，故有正权的最大值可达到。不同临界簇所选的颜色相互独立，两个边际正是各自的 Ising 自旋律。

具体地，给 $|f|\le h$（允许复值），在一个临界簇内令 $u_i=b_R\sum_{x\in i}f(x/R)$，$*$ 为最大权冷簇。两场差在该簇内的条件二阶绝对矩为
$$
 \left|\sum_{i\ne *}u_i\right|^2+\sum_{i\ne *}|u_i|^2
 \le \left(\sum_{i\ne *}w_i\right)^2+\sum_{i\ne *} w_i^2
 \le \left(\sum_iw_i\right)^2-\sum_iw_i^2 .
$$
末步用 $\sum_{i\ne *}w_i^2\le w_*\sum_{i\ne *}w_i$。不同临界簇的贡献条件中心化且独立。相加取期望后，右端就是 (7) 的方差损失。代入同一耦合上的所有 $f(x)=h(x)e^{-i\xi x}$，乘 $(1+|\xi|^2)^{-s}$ 并对 $\xi$ 积分即证 (8)。这也给该加权空间的二阶 Wasserstein 距离 $O_s(\theta^{1/4})$。$h^{-1}$ 是多项式，因此 (8) 的趋零保证整个缓增分布差在强 $\mathcal S'$ 中依概率趋零。

还有较快的特征泛函比较。给实 $|f|\le h$，固定开边后，逐次合并冷簇的两枚独立颜色。每次 $\cos(u+v)-\cos u\cos v=-\sin u\sin v$ 的绝对值至多 $|u v|$，剩余因子绝对值至多一，所以
$$
 |E e^{it X_c(f)}-E e^{it X_\beta(f)}|
    \le \tfrac12 t^2 [E X_c(h)^2-E X_\beta(h)^2]
    \le C t^2\sqrt\theta .
$$
任意固定实 Schwartz 测试均可用常数倍 $h$ 支配，同一耦合同样处理有限组带号源。由此，任取 $\beta_c-\beta_R=o(1/\chi_R)$，用相同参考方差归一的冷态与原临界态在每条实半径子列上同进同出于同一个场极限。统一指数矩可由零场 Wick 上盖和 $|\langle\cdot\rangle_\beta|$ 的铁磁支配得到，各固定 Schwartz 混合矩也在这些子列上取相同极限。式 (7) 还允许把冷态参考窗改为按其自身方差归一，此时二种归一的比为 $1+O(\sqrt\theta)$。仍须选择这里共同留下的临界切线。


此前[主仓 W2、W17–18](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-critical-rate.md)已对紧窗取得 $O(\sqrt\theta)$ 方差损失和全场输运。本节给出 (4) 的逐动量推导及同一耦合上的带权负 Sobolev 距离。另由全未来磁化率比上盖还能改善精度。若在一批 $R$ 对所有 $s\ge1$ 实际有 $\chi_{sR}/\chi_R\le C s^\nu$，$3/2<\nu\le2$，上证在 $|q|\le1$ 的被积上盖可换成 $\min(|q|^{-\nu},C\theta|q|^{-2\nu})$。分界取 $|q|=\theta^{1/\nu}$，得 (7)、(8) 的右侧均可换作 $C_\nu\theta^{3/\nu-1}$。$\nu=3/2$ 时同一计算给 $C\theta[1+\log(1/\theta)]$。[原轴两侧幂比较](supporting-momentum-tangent.md)式 (3) 在 $p=P$ 的实际极大记录上保留所有未来时间。若 $P<2$，任意 $\nu\in(\max(P,3/2),2)$ 最终都可用。这里并未将该上盖假设用于其它半径。
