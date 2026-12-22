# 从一张远处的平面屏蔽两侧体探针的协方差

2026-11-30，作者推导。取原单位耦合、零场、精确临界的无限体积自由态，\(X_R(f)=\sum_x f(x/R)\sigma_x/\sqrt{V_R(\varphi)}\)。在已有电流下界 \(d_R=R^{-2/5}[\log(2+R)]^{-7/5}\) 的一串尺度上，有两个固定非负平滑体探针 \(F=X_R(f),G=X_R(g)\) 和位于两者之间的**一张固定取向、固定物理中心**的稀疏面网。在其上施加方差归一的固定强度线性磁场，使 \(\operatorname{Cov}(F,G)\) 至少下降 \(c_hd_R\)。两探针的整个支撑位于该面不同侧，各离该面至少 \(\delta R\)。普通随机硬正钉也能在同一面上保留该幅度。这里的分离是欧氏位置的分离，有限层面的稀疏钉并不构成格图割集。

## 从四处体源得到分离几何

写 \(K(A,B,C,D)=-\kappa_4(A,B,C,D)\)。考虑无界尺度序列，已有四个非负包 \(f_i\)，支撑在两两分离的固定紧集上，使
\[
 K(X_R(f_1),X_R(f_2),X_R(f_3),X_R(f_4))\ge c b_R^* .                \tag{1}
\]
两类输入如下，序列可分别进一步抽取。

* 在实际 SQ 尺度 \(N\) 已选的宽窗口中可取 \(b_N^*=d_N\)。式 (64) 是保留交叉二点权的宽窗口下界；固定光滑上包络保留此下界与分离间隔。方差归一的固定平滑正探针之间的比较见稀疏面原稿。[宽窗口容量 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis) · [平面原稿](spatial-field-screen.md)
* 在四阶记录 \(R\le N\) 的进一步子列上，[缺口测度式 (2)–(4)](separated-deficit.md)给 \(b_R^*=D_R\)，其中 \(D_R=3-\mu[X_R(\varphi)^4]\)。这些尺度与原始 \(N\) 的区别在下文保留。

先以有限个小的非负光滑包细分四个原包，各项均非负，故总有一项保留固定比例。其几何可预先做到下述程度。若四中心的最小距离为 \(\delta_0>0\)，存在单位方向使全部六个投影差至少为各自距离的 \(1/12\)：球面均匀方向与一个固定单位向量的点积绝对值小于 \(1/12\) 的概率为 \(1/12\)，对六对求和。由固定的有限有理方向网逼近，仍可保留 \(1/24\)，取对应的本原整法向 \(k\)。初始紧集的最小间隔给 \(\delta_0\) 的一致下界。有限方向网先固定，每个 \(k\) 配一组整数幺模基 \(e_1,e_2,e_3\)，满足 \(k\cdot e_1=k\cdot e_2=0\)、\(k\cdot e_3=1\)（整数初等变换）。按所有这些基的最大范数及逆范数，预先取足够小的细分直径 \(\rho\ll\delta_0\)。在有限的小包和方向中取一组，在无界子列保留 (1)。按投影排序，两端包记 \(F_0,G_0\)，中间两包记 \(V,T\)。

对每对固定格点，已知由任意实外场二点协方差支配得到的矩阵 \(K(\sigma_a,\sigma_b,\cdot,\cdot)\) 半正定，各元素非负。对两端包系数求和，\(K(F_0,G_0,\cdot,\cdot)\) 继承这两种性质。故在 \(V,T\) 中至少有一个（进一步取固定选择，记 \(V\)）满足
\[
 K(F_0,G_0,V,V)\ge K(F_0,G_0,V,T)\ge c b_R^*.                      \tag{2}
\]
无界提取只用于固定有限候选之一。在提取后的序列，两个读数位置、法向、平面中心均与 \(R\) 无关。[逐根矩阵 (1.2)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

用 \(u=(\chi_R/R^3)^{1/2}\)、\(L=\max(1,\lceil\sqrt{\chi_R/R}\rceil)\)，取到 \(R\) 倍 \(V\) 中心的最近格点 \(c_R\)；令
\[
 P_R=c_R+\{L(i e_1+j e_2): |i|,|j|\le\lceil C_k\rho R/L\rceil\},
 \quad W=u\sum_{x\in P_R}\sigma_x,\quad v=\mu W^2,\quad B=W/\sqrt v .
 \tag{3}
\]
此处 \(C_k\) 固定足够大。在基坐标中对 \(W\) 作全部平移 \(s e_1+t e_2+w e_3\)，其中 \(0\le s,t<L,\ |w|\le C_k\rho R+2\)。它们的等权平均 \(\bar W\) 在 \(V\) 的每个格点上至少给出 \(c_\rho u/(RL^2)\asymp 1/\sqrt{V_R(\varphi)}\) 的系数，故系数逐项支配 \(V\) 至固定因子。矩阵非负性与半正定性分别给出
\[
 K(F_0,G_0,V,V)\le C K(F_0,G_0,\bar W,\bar W)
      \le C\max_z K(F_0,G_0,W_z,W_z)\le C'K(F,G,W,W).               \tag{4}
\]
在最后一步，将 \(W_z\) 平移回同一 \(P_R\)。两个同时逆平移的体包仍可由固定光滑包 \(F,G\) 逐项支配，因为平移量的物理长度至多 \(C'_k\rho+o(1)\)，其正常投影至多 \(C_k\rho+o(1)\)。初选 \(\rho\) 使这两处扩张支撑与无限仿射面 \(k\cdot(x-c_R)=0\) 仍各相隔 \(\delta R\)、位居两侧。正因如此，(4) 无需把任何读数扩大到面网内。

设
\[
 J=K(F,G,B,B),\qquad
 A(h)=\operatorname{Cov}_\mu(F,G)-\operatorname{Cov}_{hB}(F,G).
\]
(2)–(4) 与[逐根磁场比较](source-geometry.md)给 \(J\ge c b_R^*/v\)、\(c_hJ\le A(h)\le C_hJ\)，常数在固定正紧强度窗口上一致。反方向也有 \(J\le C_\varphi\sqrt{D_R}\)。确实，对固定 \(B\) 的二二矩阵使用 Cauchy–Schwarz，再用 \(K(F,F,B,B)\le (7/3)\sqrt{K(F,F,F,F)K(B,B,B,B)}\)，且 \(K(B,B,B,B)\le2\)。固定读数的各四阶纯项均由有限正平移覆盖及正锥 Minkowski 从上控制为 \(C_\varphi D_R\)。

## 表面代价与记录的同期性

在原 SQ \(N\) 上取 \(R=N\) 时，\(v\asymp1\)，\(P_R\) 的非对角二点行和至多 \(C\)，平方行和至多 \(Cu\)。证明与[水平面的行和估计](random-plane-pin.md)相同。对固定整数基而言，第 \(j\) 圈有 \(O(j)\) 个点，格点实距离至少 \(c_k L j\)，也可直接使用下述更一般估计并取 \(R=N\)。

在第二类输入中，固定 \(0<\gamma<13/10\)，\(R\) 是 \(N\) 之前的四阶记录。定义
\[
 E=(R/N)^{3/2}\chi_N/\chi_R .
\]
SQ 上包络给 \(E\ge c>0\)。由四阶记录的 \(H_R\ge (R/N)^\gamma H_N\)、\(H_s\asymp\chi_s\sqrt{D_s}\)，得到
\[
 D_R\ge cD_N (N/R)^{3-2\gamma} E^2
     \ge c_\gamma d_R E^2.                                          \tag{5}
\]
最后一步来自 \(D_N\ge c d_N\)、\(13/5-2\gamma>0\)，幂次足以吸收 \(\log(2+N)/\log(2+R)\)。这正是记录选择中未消掉的 \(\chi_N/\chi_R\) 因子。SQ 在 \(N\) 的点态上包络给 \(|z|\le C R\) 时 \(G(z)\le C_k E u^2[R/(1+|z|_\infty)]^{3/2}\)（超过原记录的定倍余段由轴向单调性支付）。按面网圈数求和，利用 \(L\asymp Ru\) 得
\[
 \sup_{i\in P_R}\sum_{j\ne i}G_{ij}\le C E,\qquad
 \sup_{i\in P_R}\sum_{j\ne i}G_{ij}^2\le C u E^2,\qquad
 c\le v\le C E.                                                       \tag{6}
\]
第一项使用 \(\sum_{j\le CR/L}j^{-1/2}\lesssim(R/L)^{1/2}\)，第二项使用 \(\sum_{j\ge1}j^{-2}<\infty\)，方差下界来自对角项。于是第二类尺度的 \(J\) 至少是 \(cD_R/v\ge c' d_R E\)。若实际表面行和一致有界，保留的是 \(D_R\) 的固定比例；若 \(E\) 发散，绝对下界较 \(d_R\) 本身有无界倍数增益。这里没有假设两类记录相交。

## 两侧协方差的典型硬钉扎

在给定 \(h\) 的面网上独立以 \(p(t)=\tanh(tu/\sqrt v)\) 选点，取 \(t=h\) 并将选中的 \(S\) 钉为正。平均钉数 \(\asymp_h (u\sqrt v)^{-1}\)；在原 SQ 尺度为 \(\Theta_h(u^{-1})\)。定义每个样本的混合损失
\[
 a(S)=\operatorname{Cov}_\mu(F,G)-\operatorname{Cov}_{\mu_S}(F,G).
\]
在以上两类尺度与固定正强度上，分别有
\[
 a(S)=(1+o_{\mathbb P}(1))A(h).                                     \tag{7}
\]
同样可均匀无放回选恰好 \(\lfloor |P_R|p(h)\rfloor\) 个点。以下说明[随机硬钉原稿式 (3)–(9)](random-plane-pin.md)在两处不同读数及可能不规则的行和下如何使用；分别作三个方差误差相减并不能给出 (7) 的相对精度。

统一设第一类尺度 \(E=1\)，第二类尺度使用 (5) 的 \(E\)，并可将 \(E\) 提高到至少 1，只影响常数。记 \(x=u E^2/(vJ)\)。两类尺度均有 \(x\le C u/d_R\to0\)。原掩码为普通独立律 \(\pi\)；按 \(Z(S)=2^{|S|}\mu(\sigma_S=+)\) 重加权得到 \(Q\)，其钉扎自旋态混合为 \(\mu_{tB}\)。

* 若 \(m_F(S)=\mu_S F\)、\(m_G(S)=\mu_S G\)，加一个正钉使各读数均值的增量介于 0 和 \(Cu\) 之间，由 GHS 及固定体探针协方差行和给出。全协方差公式给 \(\mathbb E_Q a=A(t)+\operatorname{Cov}_Q(m_F,m_G)\)。
* 对 \(Z\) 用独立掩码的方差不等式及平方似然余掩码的 \(4p\) 支配，用 (6) 得 \(\operatorname{Var}_\pi Z/\mathbb E_\pi Z^2\le C|P_R|p(p^2E^2+p u E^2)\le C uE^2/v\)。该比值为 \(O(xJ)=o(1)\)，所以 \(\chi^2(Q\Vert\pi)\le CxJ\)。对每个均值分别沿用四次矩方差估计，\(\operatorname{Var}_Q m_F,\operatorname{Var}_Q m_G\le C |P_R|p u^2\le C u/\sqrt v\le CxJ\)。
* 由 GHS，\(0\le a(S)\le\operatorname{Cov}_\mu(F,G)\le C\)，且 \(a(S)\) 随加钉增加。故普通均值 \(a_0(t)=\mathbb E_\pi a\) 满足 \(|a_0(t)-A(t)|\le C J(\sqrt x+x)\)。正场 GKS 使 \(\mu_S(FG)\) 随加钉增加，因而单点跳幅至多为 \(m_F\Delta m_G+m_G\Delta m_F+\Delta m_F\Delta m_G\)。普通掩码上各 \(m\le Cu|S|\)。在 \(|S|\le C_0/u\) 内跳幅至多 \(Cu\)，余下事件的概率指数小于 \(e^{-c/u}\)。函数 \(A\) 的 Lipschitz 常数至多 \(CJ\)，直接对同一删域配分函数比作差商并以两个读数的非负根权相加即可。
* 因此 \(\operatorname{Var}_\pi a\le C u\,a_0'(t)+O(e^{-c'/u})\)。在 \(h\) 两边宽度 \(\epsilon=x^{1/4}\) 的短区间上积分，再以同一组均匀数耦合并夹逼。得到 (7)，相对误差 \(O_h(\epsilon)\) 以概率 \(1-O_h(\sqrt x)\) 成立。固定钉数比较也可用稍宽、趋零的窗口；\(|P_R|p(h)\to\infty\) 因 \(v\le CE\lesssim d_R^{-1/2}\)、\(u\le CR^{-1/2}\)，故可令窗口与钉数标准差有足够间隔。

还可将该协方差落实到真正分隔两区的条件记录。在有限自由盒中，记 \(\mathcal T=\{x:|k\cdot(x-c_R)|\le\|k\|_\infty\}\) 为盒内的一层格点板，给定其全部自旋。最近邻一步在法向投影上至多跨 \(\|k\|_\infty\)，两侧在删去该板层后分属不同连通分量。因此 \(F,G\) 在条件律下独立，普通场或硬钉只改变板层自旋的边际律。令 \(m_f(\tau)=\mu_\Lambda(F\mid\sigma_{\mathcal T}=\tau)\)，同样定义 \(m_g\)。以 \(\theta,\theta'\) 分别表示零场和施场或钉扎后的板层边际，协方差损失精确等于 \(\operatorname{Cov}_{\theta}(m_f,m_g)-\operatorname{Cov}_{\theta'}(m_f,m_g)\)。两个预测函数共用同一零场条件核。固定 \(R\) 穷竭自由盒时，等式的物理自旋一侧收敛到上述无限态结论。

(7) 证明的是在远离读数支撑、位于两者之间的一层上进行的实际两区协方差屏蔽。已有幅度仍可趋零，尚缺在这张面上对 \(A(h)\) 或其硬钉实现建立尺度一致的正下界。
