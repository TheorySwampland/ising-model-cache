# 原 Gibbs 边界下局部磁矩矩阵的逆矩

设 $D=x+[-l,l]^3\cap\mathbb Z^3$，取整数 $l\to\infty$。条件概率 $\mathbb P_\eta$ 是给定 $D$ 外原自旋后的最近邻临界 Gibbs 律，只依赖一层外邻边界。写 $v_l=l^3\chi_l$，$\chi_l=\sum_{|z|_\infty\le l}G(z)$。取固定的线性无关实多项式 $\phi_1,\ldots,\phi_d$，在 $[-1,1]^3$ 内读取
$$
 Z_j=v_l^{-1/2}\sum_{z\in D}\phi_j((z-x)/l)\sigma_z .
$$
固定整数 $k$，$m(Z)=(Z^\alpha)_{|\alpha|\le k}$ 含常数。原边界上的随机矩阵 $B_\eta=\mathbb E_\eta[m(Z)m(Z)^t]$ 满足
$$
 \sup_{l\ge l_0(d,k,\phi)}\mathbb E\|B_\eta^{-1}\|^q<\infty
                         \qquad(1\le q<\infty).                         \tag{1}
$$
期望取实际临界自由态的边界边缘律。不同中心及格距用同一常数。式 (3a) 给出整个矩阵最小特征值的拉伸指数下尾。特别，对一只正的常数窗，$\operatorname{Var}_\eta(\sum_D\sigma)/v_l$ 的逆有全部一致有限矩。下文也给这个标量的下尾估计。这里需要[六面电流反射 (18)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md)与[原临界磁化的 Fourier 估计 (2)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/dd324ed78275a27427d766d0cf588f50752a51c3/research/critical-3d-ising-uniqueness-scale-path/work/block-fourier.md)。这两项都按原态平均。

## 条件特征函数的绝对值与光滑化

记 $\varphi_\eta(t)=\mathbb E_\eta e^{it\cdot Z}$。所引 Fourier 稿的证明给出比无条件特征函数更强的
$$
 \mathbb E|\varphi_\eta(t)|\le C\exp(-c|t|^{2/5}),\qquad
                         |t|\le c_0\sqrt{v_l}.                          \tag{2}
$$
说明所需条件。对每个单位方向 $e$，$\sum e_j\phi_j$ 在 $D$ 的一个固定相对大小内立方上同号且模大于一共同常数，由有限维线性无关、紧性与梯度界可得。该立方内放 $N\asymp(l/r)^3$ 只互不相邻的边长 $\asymp r$ 小盒，令 $\mathcal E$ 为它们并集外的自旋。$\mathcal E$ 包含 $\eta$。各盒条件独立，于是 $\mathbb E|\varphi_\eta(t)|\le\mathbb E\prod_{a=1}^N F_a$，其中 $F_a$ 是小盒条件特征函数的模；外面固定的其余相位取模为一。原稿 (2) 的条件磁化方差下界与四矩上界使在 $|t|^2v_r/v_l\asymp1$ 的适当二幂上 $\mathbb E(1-F_a)\ge c$。原稿 (4) 以磁化的单调耦合控制 $\sum F_a$ 的上尾，再以 (5) 估计这个乘积本身，给 (2)。使用的是全外边界的真实边缘，未将不同盒的边界设为独立。小 $|t|$ 以扩大常数处理。不需要在任意方向上把这组非等步长磁化作精确的格局部极限。

取与系统独立的 $\mathbb R^d$ 噪声 $J$，密度非负、Schwartz、Fourier 支于单位球（取适当紧频光滑函数逆变换的模平方并归一化）。置 $\delta=C_0/\sqrt{v_l}$，使 $Z+\delta J$ 的特征函数只需 (2) 的频带。它在给定 $\eta$ 时有密度 $p_\eta$。因 $|\varphi_\eta|\le1$，(2) 及 Minkowski 对每个有限 $q$ 给
$$
 \|\|p_\eta\|_\infty\|_{L^q(\eta)}
 \le C_d\int_{|t|\le1/\delta}(\mathbb E|\varphi_\eta(t)|)^{1/q}dt
 \le C q^{5d/2}.
$$
最后一步把 $e^{-c|t|^{2/5}/q}$ 在全空间作径向积分。原磁 Wick 上盖给 $\||Z|\|_{L^u}\le C\sqrt u$（$u\ge 2$），因为每只磁窗的绝对权有共同上盖。记 $D_0=4k+4$ 及 $H_\eta=1+\|p_\eta\|_\infty+\mathbb E_\eta(1+|Z|+\delta |J|)^{D_0}$。条件于 $\eta$ 先对独立的 $J$ 积分，末项至多 $C[1+\mathbb E_\eta |Z|^{D_0}+\delta^{D_0}\mathbb E|J|^{D_0}]$。条件 Jensen 因而给
$$
 \|H_\eta\|_{L^q}\le C q^{A},\qquad
 A=\max(5d/2,2k+2),\qquad q\ge1.
$$
取 $q$ 为 $(h/(eC))^{1/A}$ 附近的整数作 Markov 估计，得 $\mathbb P(H_\eta>h)\le C\exp(-c h^{1/A})$。

## 从密度到多项式范数

对于系数 Euclidean 范数一的实多项式 $Q$，次数至多 $k$，有
$$
 \mathbb E_\eta Q(Z+\delta J)^2\ge c H_\eta^{-C}.                       \tag{3}
$$
当 $k=0$ 时矩阵就是 $(1)$，以下设 $k\ge1$。取 $K=(4H_\eta)^{1/(4k+4)}$，Markov 界使 $Z+\delta J$ 在 $[-K,K]^d$ 中的条件质量至少 $3/4$。在此立方上，$|Q|\le u$ 的集合体积至多 $C K^d u^\theta$，$0<u<1$，$\theta>0$ 仅依 $d,k$。换元中系数范数只会增加，故只需单位立方的次水平界。一维时从测度为 $m$ 的集合挑 $k+1$ 个间距 $\gtrsim_k m$ 的点，Lagrange 插值使多项式系数范数至多 $C_k m^{-k}u$。多维时按最后一变量写系数多项式，至少一个的系数范数有固定正下界。由归纳它的绝对值小于 $\sqrt u$ 的底面积至多 $C u^{\theta'/2}$；余下切片直接用一维界，长度至多 $C u^{1/(2k)}$。常数多项式单独显然。取 $u=cH_\eta^{-C'}$，利用条件密度上界，此集合在大立方中的概率至多 $1/4$，给 (3)。原矩阵与光滑化矩阵的算子范数差至多 $C\delta H_\eta$，由固定个数单项式的乘积差与噪声的固定矩得出（独立性可在此直接展开）。若 $H_\eta\le\delta^{-\epsilon}$，取依赖 (3) 中 $C$ 的充分小 $\epsilon>0$，原矩阵便也有下界 $(c/2)H_\eta^{-C}I$。

处理剩余边界时需要一个适用于**每个边界**的粗界。可选 $d$ 个相异的内点 $y_i$，使 $\Phi(y_i)=(\phi_j(y_i))_j$ 为一组基。每个 $ly_i$ 附近取 $k$ 只不同格点，冻结这 $kd$ 只格点以外的自旋。每种指定符号的条件概率至少 $p_*^{kd}$，$p_*>0$ 是原模型单点有限能量下界。固定其余自旋，在每组中从全部负号起，依次翻转选定顺序的前 $n_i$ 只，$0\le n_i\le k$。减去全负配置的读数 $Z_*$ 并乘 $\sqrt{v_l}$ 后，这些向量一致趋近固定格 $(2\sum_i n_i\Phi(y_i))_n$。在这个格上，次数至多 $k$ 的多项式由其取值唯一确定，因在线性换元后的每个方向都有 $k+1$ 条值。因此求值矩阵的最小奇异值在扰动后仍有固定正下界。记 $P(z)=Q(Z_*+z/\sqrt{v_l})$，从 $Q(y)=P(\sqrt{v_l}(y-Z_*))$ 的二项展开得到
$$
  1=\|Q\|_{\mathrm{coef}}\le C(1+\sqrt{v_l}+\sqrt{v_l}|Z_*|)^k
                  \|P\|_{\mathrm{coef}}\le C l^{3k}\|P\|_{\mathrm{coef}}.
$$
这里 $\sqrt{v_l}|Z_*|\le C l^3$ 且 $v_l\le C l^5$。各配置的条件概率与求值矩阵的下界一起给出 $\mathbb E[Q(Z)^2\mid\text{其余自旋}]\ge c l^{-6k}$，再对其余自旋取条件期望。因此每个边界都有 $\lambda_{\min}(B_\eta)\ge c l^{-6k}$。

这也给出跨越原格距下限的最小特征值尾。存在只依赖 $d,k$ 的 $\kappa>0$ 使
$$
  \mathbb P\{\lambda_{\min}(B_\eta)<s\}\le C \exp(-c s^{-\kappa}),
                     \qquad 0<s\le1,\ l\ge l_0.                    \tag{3a}
$$
记 (3) 中的 $H_\eta$ 指数为 $B>0$。好边界上若最小特征值小于 $s$，由 (3) 的去光滑化界有 $H_\eta>(c/(2s))^{1/B}$，故其概率至多 $C\exp(-c s^{-1/(AB)})$。而坏边界的总概率至多 $C\exp(-c l^{3\epsilon/(2A)})$，因为 $\delta\le C l^{-3/2}$。当 $s\le c l^{-6k}$ 时事件为空，否则 $l^{3\epsilon/(2A)}\ge c' s^{-\epsilon/(4kA)}$。可取 $\kappa=\min(1/(AB),\epsilon/(4kA))$。积分 (3a) 即得 (1)。常数窗取 $k=1$，对 $Z-u$ 的系数范数至少为一，故 $\inf_u\mathbb E_\eta(Z-u)^2\ge\lambda_{\min}(B_\eta)$。

## 条件磁化率的下尾

常数窗的方差还有
$$
 \mathbb P\big(\operatorname{Var}_\eta(\sum_D\sigma)<s v_l\big)
                   \le C e^{-c/\sqrt s},\qquad 0<s\le s_*.              \tag{4}
$$
在 $D$ 内放 $N\asymp(l/r)^3$ 只不相邻的边长 $\asymp r$ 小盒。写 $Y_a=\sum_{D_a}\sigma/\sqrt{v_r}$，$W_a$ 为将 $Y_a$ 截断至 $[-T,T]$ 后的条件方差，条件取上面的 $\mathcal E$。固定充分大的 $T$，由六面反射给 $\mathbb E\operatorname{Var}(Y_a|\mathcal E)\ge c$、无条件高矩一致，故 $\mathbb E W_a\ge c/2$；截断为一阶 Lipschitz 函数又保证 $W_a\le\operatorname{Var}(Y_a|\mathcal E)$。在有序边界的单调耦合下，$W_a$ 的变化模至多为 $4T$ 乘 $m_a=\mathbb E[Y_a|\mathcal E]$ 的增量，这是将二阶矩和一次矩平方分别作差。因而 $V\pm U$ 均单调，其中 $V=4T\sum_a m_a$、$U=\sum_a W_a$。用真实边界的关联性及所引 Fourier 稿 (4) 于 $-U$，得到 $\mathbb E\exp[-t(U-\mathbb EU)]\le\exp(C t^2 v_l/v_r)$：对 $V$ 的矩母函数用条件 Jensen 和全盒正源 Wick 界。条件 Jensen 又给相同界于 $\mathbb E[U|\eta]$。全方差公式及小盒独立性使 $\operatorname{Var}_\eta(\sum_D\sigma)\ge v_r\mathbb E[U|\eta]$。因此它低于 $cNv_r$ 的概率至多 $\exp(-c N^2v_r/v_l)\le\exp(-c l/r)$。这里用原滑动红外 $\chi_l/\chi_r\le C(l/r)^2$，还有 $Nv_r/v_l\ge c(r/l)^2$。给定 $D$ 内的一色子格及边界，另一色自旋条件独立且单点方差统一为正，故所有边界条件下的块磁化方差均至少 $c l^3$。由 $v_l\le C l^5$，存在 $a>0$ 使 $s\le a/l^2$ 时事件为空。在余下范围取 $r=\max(r_0,\lceil A\sqrt{s}\,l\rceil)$，$r_0$ 为上述小盒估计的固定下限，$A$ 大到使 $c Nv_r\ge s v_l$。由 $\sqrt{s}\,l>\sqrt a$ 得 $r\le C\sqrt{s}\,l$，取 $s_*$ 小以容纳全部小盒。代入 $\exp(-c l/r)$ 即得 (4)。

这些引理使每个固定空间 Taylor 阶、固定外磁阶的局部条件分部积分可以用原边界的有限概率矩阵求解，并且其系数保有全部普通矩。下面的应用用同一块的条件律校准接触。
