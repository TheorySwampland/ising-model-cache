# 热平滑磁化的时间扭转与局部奇函数的振幅变分界

在有限横截面原 Ising 圆柱中，可以对任意一枚真实切片函数作时间扭转。扭转配分函数有精确归一上界，它的线性项是这枚观测乘一个离散时间二阶差，二次费用是这枚观测自己的原转移振子强度。取向未来预测过的真实切片磁化，费用恰为滤掉微观正能谱后的余量；取有限邻域的奇自旋函数，则给经典 Coulomb 剩余振幅一族只含局部矩阵和单源 IIC 系数的上界。

## 任意切片观测的正交扭转

令 $T$ 是最大本征值已除至一的正定对称转移矩阵，所有矩阵元严格为正，$\Omega$ 是正单位真空。对实切片函数的对角矩阵 $U$ 置
$$
 A(U)=T^{-1/2}[U,T]T^{-1/2},\qquad A(U)^{\mathsf T}=-A(U).
$$
给出时间周期 $L$ 上的任意实切片函数 $U_j$。令 $O_j=\exp(\epsilon A(U_j))$、$T_j=T^{1/2}O_j^{\mathsf T}O_{j+1}T^{1/2}$。对每个实 $\epsilon$ 精确有
$$
 \left|\operatorname{Tr}\prod_{j=1}^L T_j\right|
 =\left|\operatorname{Tr}\prod_{j=1}^L O_jTO_j^{\mathsf T}\right|
 \le\operatorname{Tr}T^L . \tag{1}
$$
第一式是循环移动因子，第二式是 $L$ 个矩阵的 Schatten Hölder 不等式，因为正交共轭不变其全部奇异值。小 $\epsilon$ 时每个扭转键矩阵的所有元仍为正，可以在原格自旋路径上对其与原转移矩阵元之比取对数。其一阶项在有向时间键 $(s,s')$ 上为 $V_j(s)-V_j(s')$，$V_j=U_{j+1}-U_j$，这是 $T^{1/2}A(V_j)T^{1/2}=[V_j,T]$ 的逐元形式。整条路径的一阶项因此是
$$
 J=\sum_j (U_{j+1}-2U_j+U_{j-1})(s_j).
$$

对任意实切片函数 $V,W$ 定义
$$
 \mathcal E_T(V,W)=\langle V\Omega,(T^{-1}-T)W\Omega\rangle .
$$
它是半正定双线性型。令时间长度先趋无穷且保留有限组非零 $U_j$。式 (1) 的对数二阶导数给
$$
                    \operatorname{Var} J
       \ \le\ \sum_j \mathcal E_T(V_j,V_j). \tag{2}
$$
为见准确系数，平衡下一步的联合层权是 $\Omega(s)T_{ss'}\Omega(s')$。即使不同时间的生成元不对易，二阶中的附加项 $[A(U_{j+1}),A(U_j)]$ 也反对称，其真空期望为零。其余的负对数键曲率为 $(V(s)-V(s'))^2-(T^{1/2}A(V)^2T^{1/2})_{ss'}/T_{ss'}$。第一项的平衡平均是 $2\langle V\Omega,(1-T)V\Omega\rangle$，第二项给 $\|A(V)\Omega\|^2=\langle V\Omega,(T^{-1}+T-2)V\Omega\rangle$。故总费用恰为 (2)。逐层有限词也可直接在 $\Omega$ 状态展开。对 Ising 的 $T=DKD/\lambda_0$，还可在时间键的独立单点张量积 $K$ 中实现同一扭转：$J_0=K^{1/2}D/\sqrt{\lambda_0}$ 满足 $J_0^{\mathsf T}J_0=T$，作极分解后 $A(U)$ 与 $K^{-1/2}[U,K]K^{-1/2}$ 正交等价。后者对支撑在 $B$ 的 $U$ 只作用于 $B$。这将局部切片函数与整层矩阵的记法联系起来。[原最近邻转移分解与正交旋转输入](rotation-spectral-reserve.md)

## 用真实未来预测削去正能谱

有限圆柱的层 Markov 核为 $P(s,s')=T_{ss'}\Omega(s')/\Omega(s)$。对一个固定源 $S$ 取 $U=P^\ell S$，即自旋状态给定时相隔 $\ell$ 个真实时间格的预测。$U\Omega=T^\ell S\Omega$。若 $\nu_S$ 是用 $(r^{-1}-r)\|P_r S\Omega\|^2$ 加权的 Stieltjes 谱、$r\in(0,1]$ 是转移本征值、$m=r^{-1}+r-2$，则
$$
 \mathcal E_T(U,U)=\int r^{2\ell}\,d\nu_S(m),\qquad
 \mathcal E_T(U,U)-\lambda\widehat C_U(\lambda)
          =\int\frac{m}{m+\lambda}r^{2\ell}\,d\nu_S(m) . \tag{3}
$$
$\lambda=2(1-\cos\omega)>0$，$\widehat C_U$ 为去均值后的时间二点 Fourier 变换。各式逐个本征值求和即得；因此只要 $\ell\ge1$，右侧至多 $C(\ell^2\lambda)^{-1}\mathcal E_T(S,S)$，来自 $\sup_{h\ge0}4\sinh^2(h/2)e^{-2\ell h}\le C/\ell^2$。当 $S$ 是整平面磁化、费用按截面积除，先在亚临界态耗尽横截面，再取临界极限，第一式是原层差 $F_{2\ell}$，并随 $\ell$ 增大趋 $4\pi A_c$。这里 $A_c$ 为 $R^{-5/2}$ 经典磁化规范下 $1/|x|$ 的振幅，允许为零。这个有限宽度上真实可定义的扭转，其二阶费用可任意接近真实剩余；对 $\ell$ 先固定时严格保留正能的代价。[层差、真实极限次序与 $F_n$，式 (13)](rotation-spectral-reserve.md)

## 有限邻域的变分问题

在横向平面选任意有限组固定实奇自旋函数 $F_i$，平移记为 $F_{i,x}$。令 $\lambda_i$ 为原模型的局部磁投影系数，可以用单源 IIC 期望，也可以取 $E(F_i\sigma_y)/G(y)$ 的远端极限。每个平移的时间振子双线性型有局部表达式
$$
 E_{ij}=\sum_{x\in\mathbb Z^2}
            \omega\!\left([F_{i,0},T^{-1}F_{j,x}T]\right).
$$
在有限横截面先计算：第一项期望是 $\langle F_{i,0}\Omega,T^{-1}F_{j,x}\Omega\rangle$，第二项是真实的正时间一层内积，利用实对称性即可得 $\mathcal E_T$。两个切片函数支撑不交时交换子为零。因为逆共轭 $D^{-1}K^{-1}F_{j,x}KD$ 中所有能翻转自旋的因子都只落在 $F_{j,x}$ 的原支撑上。故这里对 $x$ 的和仅有有限项，临界自由极限中每项是相邻两层上的有限局部期望：任一有限个翻转态的 $\Omega(s^A)/\Omega(s)$ 可用原相邻层条件期望写出。换去两函数并平移，$E$ 为实对称矩阵。[局部奇磁投影](local-spin-projection.md) · [翻转态比的原自旋公式 (12)](rotation-spectral-reserve.md)

这些量满足
$$
           E-4\pi A_c\,\lambda\lambda^{\mathsf T}\succeq0. \tag{4}
$$
若 $A_c=0$，这是 (2) 的空间缓变二次型非负性。其余情形，取线性组合 $F$，置 $U_j=\sum_x \phi(j/R,x/R)F_x$，$\phi$ 实光滑紧支撑。固定 $R$ 先耗尽圆柱。将 (2) 除以 $R$ 并令 $R\to\infty$。左侧是 $R^{-5/2}\sum R^2\Delta_t\phi\,F_x$ 的方差；时间二阶格差一致趋于 $\partial_t^2\phi$，$F$ 的局部奇投影与已证经典磁化极限给其极限
$$
 4\pi A_c\,\lambda(F)^2\int
       \frac{\omega^4}{\omega^2+|k|^2}|\widehat\phi(\omega,k)|^2
                            \frac{d\omega\,d^2k}{(2\pi)^3}.
$$
右侧因平面振子核仅有限范围，趋于 $E(F,F)\int |\partial_t\phi|^2$。选 $\phi(t,x)=b(t)a(x/L)$，先取上述极限，再令 $L\to\infty$。两边用同一空间体积除去后，其比由 $k$ 趋零和支配收敛确定，得到 (4)。这一步只用经典二点振幅和固定局部奇算子的原格投影，无需假设其它方差规范下的场为高斯。对 $F=\sigma_0$，$E(F,F)=\gamma$ 即原格旋转系数。[经典规范的二点识别](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

例如对 $F_A=\prod_{y\in A}\sigma_y$、$|A|$ 为奇，混合项还能直接用一枚切片自旋翻转来读。以 $w_x$ 为有界正的单翻转速度权，则
$$
 E(\sigma_0,F_A)=2\sum_{x\in A}
       E_\xi\!\left[w_x(\xi)\prod_{y\in A\setminus\{x\}}\sigma_y\right].
$$
这是 $\langle(T^{-1}-T)Z_x\Omega,F_A\Omega\rangle$ 在两种边界自旋值之间的差。[单点速度与真实层边际](plane-flip-response.md)

在任一逐步增大的有限奇函数族内，令 $c_B=\inf_{\sum_i v_i\lambda_i=1} v^{\mathsf T}E v$。它单调给出原模型剩余的上界 $4\pi A_c\le c_B$，可同时使用不同形状的多自旋算子。如果一列真实局部函数在单位磁投影下将此费用压至零，就排除了正 Coulomb 振幅。式 (3) 的非局部层预测在二阶上达到真正的 $4\pi A_c$ 极限。把这种准确费用传给局部形状的有限强度外场，仍需控制扭转路径中的有符号高阶键项及其空间范围；单凭 (2) 不能把原磁场指数按真实协方差上盖。
