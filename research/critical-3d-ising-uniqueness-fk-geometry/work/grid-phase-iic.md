# 格网平移误差的 IIC 协方差与同一样本的无色重建

在三维临界自由态，设 $m=2n+1\to\infty$，$m/R\to0$，$e_R=\chi_m/\chi_R\to0$，$w=b_Rm^3$，$N=(R/m)^3$。对 $s\in\mathbb Z^3$，在 $s+m\mathbb Z^3$ 各站 $c$ 检验 $I_c=\mathbf1_{\{c\leftrightarrow c+\partial B_n\}}$。用同一份原键及簇色，记
\[
 Y_s(f)=w\sum_{c\in s+m\mathbb Z^3}f(c/R)I_c\sigma_c,\qquad D_s(f)=Y_s(f)-X_R(f).
\]
只需 $Nw^2\pi(n)\to\lambda<\infty$。任意给定 $\lambda>0$ 可沿每个实半径校准，见[确定格网定理 (1a)](fixed-grid-arm-law.md)。取 $\rho(z)=\nu(z\in C(0))$，其中 $\nu$ 是 Panis 初生无限簇律。沿 $X_R\Rightarrow X$，在任意确定基准偏移 $s_R$、有限组固定格点平移 $u$ 和紧支光滑源下，
\[
 (X_R,\{D_{s_R+u}\}_u)\ \Longrightarrow\ (X,\{W_u\}_u),\qquad
 \mathbb E W_u(f) W_v(g)=\lambda\rho(v-u)\int f g .                       \tag{1}
\]
$\{W_u\}$ 是独立于 $X$ 的中心高斯族。其偏移参数以原格距计量。特别地，$\rho(0)=1$，相邻偏移的附加白噪声具有实际 IIC 给出的互相关。

## 同一格胞中多个邻近中心

固定有限集合 $U$ 及实源 $f_u$。将同一格胞标签 $c\in s_R+m\mathbb Z^3$ 对测试和的贡献并为
\[
 Z_c=w\sum_{u\in U} f_u((c+u)/R) I_{c+u}\sigma_{c+u}.
\]
先使每枚 $c$ 至多出现一次。对 $\mathbb E[e^{iX_R(g)}\prod_c(1+iZ_c)]$ 作多项式和指数展开，所得极限与 $\mathbb E\exp[iX_R(g+\sum_u f_u)]$ 相同。为说明不同偏移的影响，在[去自配对与高阶连通块求积](fixed-grid-arm-law.md)的每个固定阶选定有限个 $u$ 标签。两个不同胞的抽样点位移为 $mk+u-v$，$k\ne0$。固定近壳的去自质量为 $O_A(\chi_{CAm}/\chi_R)$，因为当 $m$ 大于 $4\max_{u,v}|u-v|_\infty$ 时，原证明的逐壳内缩 MMS 比较仍成立。远壳的两个抽样点值 $G(mk+u-v),G(mk)$ 之差由同一胞及紧邻胞的极差上盖；在坐标反射面隔开后仍是原式 (6) 的逐行望远镜，只多固定个平移胞及边层，归一化总成本 $O(1/A)$。源的坐标偏移造成 $O_U(1/R)$ 的光滑求积误差。与密网配对维持原证明的行和及每胞 $O(1/N)$ 边缘界；同胞的相对位移求和无重数。因而独立配对中两标签落在同一胞的误差仍为 $O(1/N)$。在分离的高阶连通块上，固定格点偏移除以 $R$ 趋零，归一化连通核的局部一致收敛给同一积分。在近碰撞区则沿用不含该近对的配对上界。所选格胞若不相同，失败点的簇局限在其半径 $n$ 的内盒，不能含有其它被选的稀格点，因为胞间点距至少 $m-O_U(1)>n$。与某一密格点同簇的误差按同一原稿的 $O(\chi_{2m}/\chi_R+1/N)$ 支付。逐阶求和用固定有限测试族及有界总质量的 Wick 配对控制，故多项式乘积确有上述极限。这些估计对基准偏移一致。

现在计算 $\sum_c Z_c^2$。对固定 $u,v$ 写 $A=I_{c+u},B=I_{c+v}$，$K_c=A B\mathbf1_{\{c+u\leftrightarrow c+v\}}$。相同簇时 $AB\sigma_{c+u}\sigma_{c+v}=K_c$。给定 $c+u$ 的完整簇后，$A$ 已确定；若 $c+v$ 在其外，则余域为自由 FK，$c+v$ 有臂的条件概率至多 $\pi(n)$。因此不同簇误差的期望至多 $\pi(n)^2$。在 $A$ 的条件下，$c+v$ 在同一簇中的概率趋于 $\rho(v-u)$：固定两点的全图分划可从局部极限传递，因为局部判错需两点在任意大盒内分属两枚都到盒边的分量，而[极限全图只有一枚无限簇](iic-frontier-volume.md)。在同簇且 $c+u$ 的臂达到 $n+|v-u|_\infty$ 时，$c+v$ 必有自己的 $n$ 臂。由[自由单臂的逐层概率比及局部极限](free-one-arm-iic.md)，丢去的样本概率为 $o(\pi(n))$。遂有 $\mathbb E K_c/\pi(n)\to\rho(v-u)$。

$K_c$ 是递增的，且给定 $c+u$ 的完整簇即可判断。对不同 $c,d$，揭开这枚簇后，如 $d+u$ 未被揭到，$K_d$ 在自由余域按同一规则判断，条件均值至多其全格均值。故
$0\le\operatorname{Cov}(K_c,K_d)\le G(d-c)$。去自配对总质量有界，$K_c\le A$，由此加权对角和的方差为 $O(w^2(1+Nw^2\pi(n)))=o(1)$，此处 $w\to0$ 是上述格网定理在有限噪声下的结论。对不同簇的有符号误差，求和的期望绝对值为 $O(Nw^2\pi(n)^2)=o(1)$。于是
\[
 \sum_c Z_c^2\longrightarrow
       \lambda\sum_{u,v\in U}\rho(v-u)\int f_u f_v
                          \quad\text{于 }L^1 .
\]
$\sum_c Z_c^2$ 的任意固定指数矩一致有界：逐项用 $Z_c^2\le |U|w^2\sum_u f_u^2 I_{c+u}$，再对有限个边际用 Hölder 及原稿 (5) 的单格网指数矩。$\max_c|Z_c|=O_U(w)$。将 $\prod(1+iZ_c)$ 换成 $\exp[i\sum Z_c+\frac12\sum Z_c^2]$ 的期望误差因而趋零，联合特征函数给出 (1)。特别地这里的 $\rho(v-u)$ 由同簇且两臂通过的真实二点读数产生。

## 一份样本内的偏移平均

对任何 $L_R\to\infty$ 的整数，取 $H_R=s_R+\{0,\ldots,L_R-1\}^3$；可要求 $L_R=o(m)$，增长速度任意慢。对有限窗 $U$、有限源，记 $D_{s+U}$ 为相应向量。任一有界连续测试 $F$ 有
\[
 \frac1{|H_R|}\sum_{s\in H_R}F(D_{s+U})
           \longrightarrow \mathbb E F(W_U)\quad\text{于均方}.               \tag{2}
\]
证明中先将偏移盒铺成固定边长 $L$ 的小盒。余下比例 $O(L/L_R)$。各小盒的平均相对所述常数的均方根，由 (1) 在极限中一致上盖于高斯族在边长 $L$ 盒平均的均方根误差，任一可能违反一致性的基准序列同样满足 (1)。三角不等式允许这些小盒任意相关。由 [IIC 的远处占点概率 (6)](iic-frontier-volume.md)，$\rho(z)\to0$，故高斯族在相距趋远的两批固定偏移上渐近独立，有限测试的协方差趋零。送 $L\to\infty$ 得 (2)。其无界线性测试版本也成立：单偏移均方由[原格网误差式 (7)](fixed-grid-arm-law.md)收敛至高斯二矩。结合 (1) 得平方一致可积及固定小盒全部二矩收敛，再用同一铺盒论证即可。因此在给定原键与全部原色后，在 $H_R$ 中均匀随机抽一个偏移，误差向量的条件律依原样本概率弱收敛到 (1) 的确定高斯律。

特别地，给原簇 $C$ 定义 $a_{C,s}(f)=w\sum_{c\in C\cap(s+m\mathbb Z^3)}I_cf(c/R)$，$a_C(f)=b_R\sum_{x\in C}f(x/R)$。用 (2) 的线性版、再条件原簇颜色，
\[
 \mathbb E\sum_C\left| |H_R|^{-1}\sum_{s\in H_R}a_{C,s}(f)-a_C(f)\right|^2\to0 . \tag{3}
\]
这在同一份 FK 图上控制全部簇的平方误差。若只查询**各偏移内部**的分划，每个偏移把同簇查询点分组，只发布至少两点的组。置
\[
 P_s(f)=\prod_{\gamma}\operatorname{Re}\prod_{c\in\gamma}(1+iw f(c/R)).
\]
空组与单点组的因子都是一。可在过臂中心上查询；直接对支撑中的全部中心查询也给完全相同的非单点组。记 $\Phi_R(f)=\prod_C\cos a_C(f)$ 为原键给定时的磁场特征函数。则
\[
 \mathbb E\left|\, |H_R|^{-1}\sum_{s\in H_R}P_s(f)-\Phi_R(f)\,\right|^2\to0 . \tag{4}
\]
事实上 $P_s$ 等于给定键时 $\prod_c(1+iw f_c I_c\sigma_c)$ 的颜色期望，单格网对角集中及其全部固定指数矩使它与 $e^{\lambda\int f^2/2}\mathbb E_{\rm color}(e^{iY_s(f)}\mid\omega)$ 的均方差一致趋零，直接用乘积对数展开及一致可积性即可。(2) 对 $F(z)=e^{iz}$ 给偏移平均的 $e^{iD_s(f)}$ 在均方下趋于 $e^{-\lambda\int f^2/2}$。乘 $e^{iX_R(f)}$ 再条件于键，用条件期望的均方收缩即得 (4)。同一批无色分划可对各有限源组合估计。按[条件特征泛函的逐样本反演](screened-cluster-record.md)，这给该窗各正质量簇测度及确定尘协方差的联合切线提供了确定格网的观测；(4) 的读数不要求知道两个偏移上的点是否属于同一枚簇。
