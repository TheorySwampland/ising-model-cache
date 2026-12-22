# 在镜像窗内稀疏抽样的普通 FK 连接质量

在原零场 Edwards–Sokal 耦合中，写 $X=\sum_x a_x\sigma_x$、$Y=\sum_x b_x\sigma_x$ 为方差一的正体窗及镜像。令 $U=\{b_x>0\}$，$B=\sum b_x$，$c=EXY$，$D=3c-E[XY^3]$，$d=3-EY^4$。$a_C,b_C$ 是物理簇 $C$ 上相应权重之和。固定 $\lambda>0$，与原图及颜色独立地抽取 $N_x\sim\mathrm{Pois}(\lambda B b_x)$，彼此独立。记 $P=\{x:N_x>0\}\subset U$。在端点分支 $B\asymp(R^3/\chi_R)^{1/2}=R^{3/4+o(1)}$，故含重数的探针期望个数为 $\lambda B^2=R^{3/2+o(1)}$。

## 原图上带符号质量的有限宽下界

设簇色为 $\epsilon_C$，写 $S_P=\sum_{C:C\cap P\ne\varnothing}a_C\epsilon_C$，$J_P=\sum_{C:C\cap P\ne\varnothing}a_C$。把图、各点抽样数及 $P$ 上自旋给出后，每个触及 $P$ 的簇颜色已知，余下各色仍为独立公平号。因此 $S_P=E[X\mid\omega,N,\sigma_P]$。给定整张原图，各簇的命中事件独立，概率分别为 $p_C=1-e^{-\lambda B b_C}$，并与原色独立。故
\[
 F_\lambda(s):=E e^{sS_P}
 = E_{\rm FK}\prod_C\big[1+p_C(\cosh(sa_C)-1)\big]\le e^{s^2/2}.
                                                                    \tag{1}
\]
上界来自条件 Jensen 和正窗 Wick 界。令 $\widehat Y=(\lambda B)^{-1}\sum N_x\sigma_x$。给定自旋其均值为 $Y$、方差为 $1/\lambda$，所以 $E[S_P\widehat Y]=c$ 及
\[
          E_{\rm FK}\sum_Cp_C a_C^2=ES_P^2\ge c^2/(1+\lambda^{-1}).
\]
更有仅依赖 $\lambda$ 的正数 $k_\lambda,C_\lambda$，使 $0\le s\le k_\lambda B$ 时
\[
 \log F_\lambda(s)\ge
 \frac{c^2s^2}{2(1+\lambda^{-1})}-C_\lambda(D+B^{-2})s^4.           \tag{2}
\]
证明时对图、色、标记的联合律以 $e^{t\widehat Y}$ 倾斜。令 $u=t/(\lambda B)$，$A=\lambda B^2(\cosh u-1)$，$z=\lambda B\sinh u$，$\Lambda(z)=\log E e^{zY}$。给定原自旋，Poisson 母函数给出总对数配分函数 $\Psi(t)=A+\Lambda(z)$。因倾斜密度对所揭示信息可测，$E_t S_P=E_t X=E[Xe^{zY}]/E[e^{zY}]\ge cz-Dz^3/6$，末步用[混合 Lee–Yang 表示](mirror-regression.md)。熵变分下界为
\[
             \log F_\lambda(s)\ge s E_t S_P-[t\Psi'(t)-\Psi(t)] .
\]
在 $0\le t\le k_\lambda B$，$z\ge t$，$z-t$ 与 $tz'-z$ 均为 $O_\lambda(t^3/B^2)$，$tA'-A\le t^2/(2\lambda)+O_\lambda(t^4/B^2)$。正场下 $0\le\Lambda''(z)\le1$，故 $z\Lambda'(z)-\Lambda(z)\le z^2/2$，$0\le\Lambda'(z)\le z$。[单窗任意外场协方差界的应用](tilted-bridge.md) 合并得 $t\Psi'-\Psi\le(1+\lambda^{-1})t^2/2+O_\lambda(t^4/B^2)$。取 $t=cs/(1+\lambda^{-1})$ 并用 $c\le1$ 即得 (2)。下界的左边只取普通零场图期望。

因而在 $c\ge\delta>0$ 的宽上，若固定 $s>0$ 的 (1) 对数低于 (2) 的二次项一个正常数，便得到 $D$ 的正常数下界。在 $D\to0$ 的宽上，(2) 还控制 $s\to\infty$、$s=o(\min\{B,D^{-1/2}\})$ 的增长率。

## 同一批探针可恢复的线性信号

允许有限组真实磁窗 $Y_j=\sum_x b^j_x\sigma_x$ 带号，支撑均在 $U$ 内。取 $h_x\ge\max_j|b^j_x|$，在 $U$ 外令 $h_x=0$，$B_h=\sum h_x\asymp B$。改用 $N_x\sim\mathrm{Pois}(\lambda B_h h_x)$，由同批自旋构成
\[
 \widehat Y_j=(\lambda B_h)^{-1}\sum_{h_x>0} N_x\sigma_x b^j_x/h_x,
 \qquad K_{ij}=(\lambda B_h)^{-1}\sum_{h_x>0} b^i_x b^j_x/h_x .
\]
式 (1) 仍成立，将 $p_C$ 换为 $1-e^{-\lambda B_h\sum_{x\in C}h_x}$。$E[\widehat Y\mid\sigma]=Y_{\rm vec}$，附加误差的条件协方差恰为确定矩阵 $K$，各元素模至多 $1/\lambda$。固定频率 $v$，给定原自旋的居中误差之特征函数，其 Poisson 指数为 $-v^{\mathsf T}Kv/2+O_{v,\lambda}(B_h^{-1})$，一致于所有颜色。此式逐点展开指数，利用单次带号读数至多 $\|v\|_1/(\lambda B_h)$，并将总强度 $\lambda B_h^2$ 乘上三阶余项即可。

设沿一列实际宽度有高斯场极限。再取 $K$ 收敛的子列，以 $K_*$ 记极限，则 $(X,\widehat Y)\Rightarrow (G_X,H)$，其中 $H=G_{Y_{\rm vec}}+Z$，$Z\sim N(0,K_*)$ 独立于原极限场。写 $u=\operatorname{Cov}(H,G_X)$、$T=\operatorname{Cov}(H)$、$v_*=u^{\mathsf T}T^\dagger u$，$\dagger$ 表示 Moore–Penrose 逆。对任一有界连续 $g$，原宽有 $E[S_Pg(\widehat Y)]=E[Xg(\widehat Y)]$。由 (1) 的矩界，把该恒等式传到 $(S_P,X,\widehat Y)$ 的任一联合子极限，得 $E[S_\infty\mid H]=E[G_X\mid H]$。后者为方差 $v_*$ 的中心高斯量。因此
\[
          N(0,v_*)\ \le_{\rm cx}\ S_\infty .                         \tag{3}
\]
即对一切凸函数，右侧期望大于等于左侧（期望取扩展值）。特别 $\liminf E e^{sS_P}\ge e^{v_*s^2/2}$。又 $|S_P|\le J_P\le J_U$；对 $0<v\le v_*$，高斯平方指数矩发散，故该列 $\liminf E e^{J_P^2/(2v)}=\infty$（在上述已固定极限的子列）。从 (3) 和非负下半连续函数的弱收敛下界即得。

## 同一镜像支撑内严格超过单窗阈值

取入口固定光滑非负乘积窗，取 $Y_1=Y$，令 $Y_2$ 采样 $Y$ 的测试函数在远离中心面方向平移时的导数，使用 $Y$ 的同一归一因子。非负光滑函数在其零点一阶导数为零，故这些实际带号格权在 $U$ 外全为零。写 $b_x^{(2)}$ 为第二枚窗的系数，则可取 $h_x=b_x+|b_x^{(2)}|$，总权 $B_h\asymp B$。平移不变性给任何场子极限中 $\operatorname{Cov}(G_{Y_1},G_{Y_2})=0$，对该式只需二阶矩。$\operatorname{Var}(G_{Y_2})\le C_f$ 由固定紧支窗的二阶上界得到。

在入口的曲率见证宽，每个协方差子极限都有 $c_0=\lim c_R\ge\delta>0$。记 $f(k,t)$ 为窗的切向 Fourier 变换，$t>0$ 为到中心面的深度。分离支撑消去接触项；按[法向传播公式及谱紧性](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)，跨面协方差 $c_0$ 为正谱积分，被积权含 $|\int f(k,t)e^{-t\omega}dt|^2$，$\omega=(|k|^2+m^2)^{1/2}$，积分测度为 $d^2k\,d\rho(m)/(2\omega)$（略去公单位）。对负侧窗平移求导，使同一被积权多出 $-\omega$。法向间距为正，求导可在积分中进行。这个正谱测度在 $\omega=0$ 没有原子；既然 $c_0>0$，$|\alpha|=|\operatorname{Cov}(G_X,G_{Y_2})|>0$。固定窗联合二阶矩紧性使所有见证宽极限有统一 $|\alpha|\ge\alpha_0>0$，否则再取一列极限宽即与上式矛盾。

于是两枚无噪声读数的线性投影方差为 $c_0^2+\alpha^2/\operatorname{Var}G_{Y_2}\ge c_0^2+\alpha_0^2/C_f$。两窗协方差矩阵最小特征值至少为 $\min(1,\alpha_0^2)$，因为 $\operatorname{Var}G_X=1$。加上 $\|K_*\|\le2/\lambda$，由逆矩阵恒等式可选取一个固定有限 $\lambda$ 和 $\epsilon>0$，使所有这类极限的 $v_*\ge c_0^2+\epsilon$。所有探针仍在原负窗内。

具体地，取任一列曲率见证宽，$c_*=\liminf c_R$。若在上述固定强度下，对某个 $0<v\le c_*^2+\epsilon$ 有 $\sup_R E\exp[J_P^2/(2v)]<\infty$，则此列 $\liminf d_R>0$，进而 $\liminf\max(G_2,G_3)>0$。证明是从 $d_R\to0$ 的反例列抽实际场极限；[固定正窗四阶判别与两档回归](mirror-regression.md)保证极限高斯，(3) 给出矛盾。也可用 $J_U$ 的同一上界，或用某个固定 $s>0$ 的 $\limsup\log E e^{sS_P}<s^2(c_*^2+\epsilon)/2$。相较[原跨窗质量尾判据](tilted-bridge.md)，这里允许更大的尾方差常数，并只需被稀疏探针命中的物理簇。原临界自由态的这个上界仍待证明。

## 原抽样权下的定量严格改进

上述严格增量还可直接送入有限宽估计 (2)。在足够大的曲率见证宽上，存在同一组 $\lambda,k,\varepsilon,C>0$，使以**原来的 $b_x$ 抽样**的 (1) 满足
\[
 \log F_\lambda(s)\ge
   (c_R^2+\varepsilon)s^2/2-C(D_R+B^{-2})s^4,
             \qquad 0\le s\le kB.                                    \tag{4}
\]
这里 $\varepsilon$ 可取得比下证所得的严格增量小。

以 $f$ 记负侧窗的物理剖面，$w$ 记上段平移导数取相反号后的剖面，故其与 $X$ 的极限协方差统一至少为 $\alpha_0$，而与 $Y$ 的极限协方差为零。取光滑截断 $w_n=w\psi(nf)$，其中 $0\le\psi\le1$，在 $[0,1]$ 为零、在 $[2,\infty)$ 为一。由于 $w$ 在 $f=0$ 处为零且支撑紧，$\|w-w_n\|_\infty\to0$；固定 $n$ 时 $|w_n|\le L_n f$。在 $Y$ 的归一单位下相应磁读数记 $W,W_n$。取一枚固定正平台覆盖共同支撑的光滑窗，二点非负给 $\|W-W_n\|_2\le C\|w-w_n\|_\infty$ 一致于原宽。固定充分大的 $n$，便在所有充分大的见证宽上有
\[
             E[XW_n]-c_R E[YW_n]\ge\alpha_0/2,\qquad EW_n^2\le C_f'.
\]
取小的固定 $\tau>0$，使 $\tau L_n\le1/2$。把 $Y+\tau W_n$ 再归一至方差一，记 $Y'$, $c'=EXY'$。在 $\tau=0$ 对 $c'=(c_R+\tau EXW_n)/(1+2\tau EYW_n+\tau^2 EW_n^2)^{1/2}$ 求导得上式的第一项，二阶导数在原点的小固定邻域一致有界。可选一个同宽无关的 $\tau$ 使 $c'\ge c_R+\kappa$，$\kappa>0$。原 $Y'$ 的系数 $b'_x$ 逐站满足 $c_1 b_x\le b'_x\le C_1 b_x$，所以 $B'=\sum b'_x\asymp B$。又由逐格点 Lebowitz 不等式，负四阶累积核非负，于是四线性展开给 $D'=-\kappa_4(X,Y',Y',Y')\le C_1^3 D_R$。

(2) 的证明只用两枚非负窗的方差归一，故可对 $X,Y'$ 使用。先取固定 $\lambda'$ 足够大，使 $c'^2/(1+1/\lambda')\ge c_R^2+2\varepsilon$。再在原窗取 $\lambda=C_1^2\lambda'$；原站点强度 $\lambda B b_x$ 逐点盖住 $\lambda'B'b'_x$。各图的乘积 (1) 随强度递增，故适用于新窗的 (2) 立刻推出 (4)，并留有 $\varepsilon$ 的系数余量。

例如在任意见证宽列令 $c_*=\liminf c_R$。如有 $0<v\le c_*^2+\varepsilon$ 和 $\sup_R E\exp[J_P^2/(2v)]<\infty$，便有 $\liminf D_R>0$。事实上 $sS_P\le J_P^2/(2v)+vs^2/2$；若 $D_R\to0$，在相应子列取 $s\to\infty$、$s^2(D_R+B^{-2})\to0$ 并在 (4) 的二次项保留上述余量，即得矛盾。固定 $s>0$ 的压力亏损由 (4) 直接量化 $D_R$；两档回归随即量化原磁窗的增益。该估计仍只给稀疏连接质量的必要增长下界。

## 更少探针时的无条件上界

将原窗探针总期望改成 $n>0$，逐点强度为 $n b_x/B$。以 $S_{P_n}$ 记命中簇的带符号质量，并令 $L=\operatorname{Cov}_{\rm FK}(\sum_Ca_Cb_C,\sum_Cb_C^2)$。则
\[
  \frac{c^2}{1+B^2/n}\le E S_{P_n}^2
  \le \min\Big\{1,\frac nB\sqrt{3},
                   \frac nB\sqrt{c(D+3L)/2}\Big\}.                   \tag{5}
\]
下界在 (1) 后的方差式中取 $\lambda=n/B^2$。上界用 $1-e^{-nb_C/B}\le nb_C/B$。首先 $\sum a_C^2 b_C\le (\sum a_C^2)(\sum b_C^2)^{1/2}$，而 $E(\sum a_C^2)^2\le EX^4\le3$、$E\sum b_C^2=1$。再对图和簇的乘积测度用 Cauchy–Schwarz，得 $(E\sum a_C^2b_C)^2\le c E\sum a_C^3 b_C$。反射使末项中的簇和与 $E\sum a_C b_C^3$ 相等，后者由[普通图及一次重新着色的恒等式](bridge-cluster.md)恰为 $(D+3L)/2$。

因此 $n=o(B)$ 时原图的 $S_{P_n}$ 在 $L^2$ 趋零，对每个固定 $s$ 其对数母函数也趋零，由 (1) 的一致指数矩界可得。$n=O(B)$ 时，若 $D\to0$ 而仍能检出正常数带符号方差，则一次重新着色协方差 $L$ 必有正常数下界。$n\asymp B^2$ 已由 (5) 保证能读到正常数方差。哪一档中间预算首先读到正方差以及 (4) 所用预算上的压力上界，仍取决于原跨窗簇质量分布。
