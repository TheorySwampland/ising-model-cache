# 端点真实泡的扣除与双层局域扩散

2026-11-30，作者推导。设三维临界最近邻 Ising 无限自由态的轴向指数 \(p_*=3/2\)。在一组正下密度的二进尺度上，同位双层竖键的零场方差 \(V_{\mathrm{ov}}\) 趋于无穷，其全部发散部分来自两枚竖键之间趋于无穷而又次于盒宽的格点距离。若原磁化的 Binder 缺口 \(d=D_R\to0\)，则在 \(|\gamma-1|\le c\sqrt d\) 内从竖键对数配分函数扣去 \(\gamma^2(V_{\mathrm{ov}}-1)/2\)，剩余量为 \(\frac14\log(1/d)+O(1)\)。两枚支撑相隔固定宏观距离的磁探针，在原双层局域 Langevin 扩散中即使相隔 \(c'\chi_R/\sqrt d\) 的时间，跨层协方差仍为 \(d^{-1/2}\) 量级。这些结论包括完全由单层二点函数确定的 \(\gamma=1\)。

## 选取真实平方泡发散的尺度

写 \(G(x)=\mu(\sigma_0\sigma_x)\)、\(q(k)=G(ke_1)\)、\(N=R^3\)、\(h=\chi_R/N\)、\(A_R=\chi_R/R^{3/2}\)、\(B_R=\sum_{|x|_\infty\le R}G(x)^2\)。固定 \(3/2<p<2\)。取 \(2^{np}q(2^n)\) 的严格历史最大记录，令 \(R=2^{n-H}\)，其中 \(H\) 是覆盖固定探针支撑、差集及范数转换所需的常数。端点已有 \(q(2^n)=2^{-3n/2+o(n)}\)。历史最大值的对数每步增量至多为 \(p\log2\)，截至 \(n\) 的总增量至少为 \((p-3/2)n\log2-o(n)\)。故这些记录的下密度至少为 \((p-3/2)/p\)。MMS 及记录对往前各层的比较给
\[
 c h\le G(i-j)\le Ch\left(\frac R{1+|i-j|_\infty}\right)^p
 \quad (i,j\text{ 在所需固定宏观盒内}),\qquad h\asymp q(2^n).       \tag{1}
\]
具体地，用 \(q(|i-j|_1)\ge q(2^n)\) 从下估计，再逐内壳求和记录上界，用 \(p<3\) 确定 \(\chi_R\)。普通 SQ 记录在其适用区域有 (1) 的 \(p=3/2\) 版本，后文的估计在这些记录同样成立。[端点二点幂，式 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md) · [SQ 记录的二点估计 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

取 \(a_i=\varphi(i/R)/\sqrt{\mu M_R(\varphi)^2}\)、\(F_i=(Ga)_i\)，在 \(I=\{a_i>0\}\) 设 \(w_i=a_i/F_i,\ W=\operatorname{diag}(w_i)\)。原单层的 \(Y=a\cdot\sigma\) 具有单位方差。由 (1)，\(F_i\asymp\sqrt h,\ a_i\le C/(N\sqrt h),\ w_i\le C/\chi_R\)，而在正平台的小立方上这几项都有同阶下界。取两份独立自旋，记
\[
 O=\sum_iw_i\sigma_i^1\sigma_i^2,\qquad
 T=W^{1/2}GW^{1/2},\qquad u_i=\sqrt{a_iF_i},\qquad
 V_{\mathrm{ov}}=\operatorname{Var}_0 O=\operatorname{Tr}T^2
 =-\tfrac12\sum_{ij}w_iw_j\kappa_4(\sigma_i,\sigma_i,\sigma_j,\sigma_j).
\]
最后一项使用了原自旋的精确重复根恒等式。在正平台中稍缩小首点的取值范围，其至第二点的位移包含一个固定比例盒。结合上界与 \(B_{cR}\asymp B_R\asymp B_{CR}\)，得到
\[
 V_{\mathrm{ov}}\asymp B_R/A_R^2,\qquad \sum_iw_i^2\asymp A_R^{-2}. \tag{2}
\]
固定倍数的泡比较可用 MMS 将外壳的上界与内部 \(\ell^1\) 球中同阶数目的点比较。

已有原模型结果给出 \(B_R/[\log R(\log\log R)^\sigma]\to\infty\) 对某个 \(\sigma>0\) 成立。端点还已有一组密度一的二进指标，在其上 \(A_R^2/B_R\to0\)。同时，在另一组密度一的指标上，\(P_R=R^{-1/2}\sum_{k\le R}(1+k)q(k)\to\infty\)。沿 (1) 的记录，\(p<2\) 给 \(P_R\le C A_R\)。与上述两组指标取交保留原下密度。这些尺度上 \(A_R\to\infty,\ V_{\mathrm{ov}}\to\infty\)。对每个固定 \(L\)，(2) 中 \(|i-j|\le L\) 的贡献至多 \(CB_L/A_R^2\to0\)。对每个固定 \(\delta>0\)，\(|i-j|>\delta R\) 的贡献由 (1) 上盖于 \(C_\delta\)。所以按 \(w_iw_jG(i-j)^2/V_{\mathrm{ov}}\) 抽取的两枚竖键，其距离在格点单位趋于无穷，在 \(R\) 单位趋于零，均依概率成立。以下称这批尺度为所选记录。[全半径真泡的下界](../../critical-3d-ising-lorentzian/work/iterated-bubble-growth.md) · [端点平方泡比值，式 (6)](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md) · [有界 \(P_R\) 的对数密度，式 (6)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 三次传播与四枚磁源

令 \(r=1-\gamma>0,\ s=\sqrt{1-\gamma^2}\)。以 \(e^{\gamma O}\) 耦合原两层，写 \(Z_{\rm s}(\gamma,h_1,h_2)=E\exp(\gamma O+h_1Y_1+h_2Y_2)\)，另以两份原协方差为 \(G\) 的独立高斯向量定义 \(Z_{\rm G}\)。记 \(J_{ij}=G(i-j)/(F_iF_j),\ \pi_i=u_i^2\)。有 \(T_{ij}=u_i u_j J_{ij},\ Tu=u,\ \|u\|_2=1,\ \pi_i\le C/N\)。(1) 亦给 \(J_{ij}\ge c\)，故转移矩阵 \(T_{ij}u_j/u_i\ge c\pi_j\)。全部非主特征值在 \([0,1-c]\) 内。

尽管 \(\operatorname{Tr}T^2\) 可以发散，所有记录仍有
\[
                (T^k)_{ij}\le C u_i u_j\quad(k\ge3),\qquad
           0\le\frac{G_\gamma(i,j)-G(i-j)}{F_iF_j}\le C/r.            \tag{3}
\]
这里 \(G_\gamma=W^{-1/2}T(I-\gamma^2T^2)^{-1}W^{-1/2}\) 是高斯双层的一层协方差。为证第一式，只需 \(k=3\)，其后用 \(Tu=u\) 及逐项非负。将三段 \(J\) 上盖于 \(K(x)=C[R/(1+|x|_\infty)]^p{\bf1}_{|x|_\infty\le C_0R}\)。以每格 \(1/N\) 为卷积测度，\(\|K\|_{3/2}\le C\)，因为 \(3p/2<3\)。Young 不等式给 \(\|K*K*K\|_\infty\le C\)，即所需三段和。第二式的首个修正正是 \(T^3\)，再对奇次幂的几何权求和。

写 \(q_{ijkl}=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\)、\(dQ_{ijkl}=a_i a_j a_k a_l q_{ijkl}\)，总质量为 \(d\)。有
\[
 \int J_{ij}J_{kl}\,dQ\le C d^\alpha,\qquad
 \int J_{ij}\,dQ\le C d^\beta,\qquad
 \alpha=\frac{3-p}{3+p},\quad\beta=\frac{2(3-p)}{6-p}>\tfrac12.       \tag{4}
\]
在第一式 \(1+|i-j|\le\delta R\) 的部分，用交叉配对 \(q_{ijkl}\le2G(i-k)G(j-l)\)，总和至多 \(2\sum_{ij\ {\rm near}} T_{ij}(T^3)_{ji}\le C\delta^{3-p}\)。\(k,l\) 接近时同理，两对均远至多 \(C d\delta^{-2p}\)，取 \(\delta=d^{1/(3+p)}\)。

为证第二式，固定正根 \(a,e_i\) 的四点矩阵半正定。原单根预算 \(q(a,a,a,i)\le C d\sqrt h\)，可将 \(i\) 连同三个源一起平移，在含 \(\asymp N\) 个平移的盒内用同一正包络上盖后求和。另一对角精确为 \(q(a,i,j,j)=2F_jG(i-j)\)。Cauchy–Schwarz 遂给 \(q(a,a,i,j)\le C\sqrt{d h G(i-j)}\)。近区的 \(\int J_{ij}\,dQ\) 由 \(C\sqrt d\sum_{\rm near}\pi_i\pi_j J_{ij}^{3/2}\le C\sqrt d\,\delta^{3-3p/2}\) 支付，远区至多 \(C d\delta^{-p}\)。取 \(\delta=d^{1/(6-p)}\)。当 \(\delta R<1\) 时近区为空。当 \(d>1\) 时调整常数即可。[固定正根及平移单根预算，式 (5)](shell-strength.md) · [四点的交叉配对与正根预算](vertical-gaussian.md)

把 (3)–(4) 代入原自旋 Wick 比较的四标记展开，得到在记录上一致的误差
\[
 E(d,r)=d^\alpha+r^{-1}d^\beta+r^{-2}d,\qquad
 0\le1-\frac{Z_{\rm s}(\gamma,h_1,h_2)}{Z_{\rm G}(\gamma,h_1,h_2)}
       \le C_L E(d,r)\quad(0\le h_1,h_2\le Ls).                       \tag{5}
\]
四个标记全部取均值时由 \(d/r^2\) 支付。两个均值和一对协方差由 \(d^\beta/r+d/r^2\) 支付。两个协方差的乘积由 (3) 及 (4) 支付。Wick 矩减实际矩的系数均非负，故在 \(|z_1|,|z_2|\le L\) 的复磁源上，相应误差由 \(h_i=s|z_i|\) 的实误差上盖。所有估计只在有限支持上展开，各有限盒先于尺度穷竭。[标记不等式与有源展开，式 (2)–(3)](vertical-gaussian.md)

取 \(Z_{\rm s}(\gamma)=Z_{\rm s}(\gamma,0,0)\)，本模型精确的二次自由能系数为 \(V_{\mathrm{ov}}/2\)。在 \(E(d,r)=o(1)\) 的窗口内，
\[
 \log Z_{\rm s}(\gamma)-\tfrac12\gamma^2(V_{\mathrm{ov}}-1)
   =-\tfrac12\log(1-\gamma^2)+H_R(\gamma)+O(E(d,r)),\quad
 H_R(\gamma)=\tfrac12\sum_{k\ge2}\frac{\gamma^{2k}}k
                     \sum_{\ell\ge2}\lambda_\ell(T)^{2k}.             \tag{6}
\]
式中扣去了非主模的二次项，主模全部保留在对数中。由 \(\operatorname{Tr}T^4\le C\) 及非主谱隙，\(H_R\) 和其前两阶导数在 \([0,1]\) 一致有界。于是即使 \(V_{\mathrm{ov}}\to\infty\)，整段 \(r/\sqrt d\to\infty\) 仍有 (6)。若 \(r=L_0\sqrt d\)，先取充分大且固定的 \(L_0\)，(5) 的误差可小到所需的固定常数。

## 在临界窗口完整保留真实二次项

存在固定 \(c_0>0\)，在 (1) 的全部记录及足够小的 \(d\) 上，
\[
 Z_{\rm s}(\gamma)\asymp
 \exp[\gamma^2(V_{\mathrm{ov}}-1)/2]\,d^{-1/4},
 \qquad |\gamma-1|\le c_0\sqrt d .                                   \tag{6a}
\]
上界用同批的单层 Wick 比较。该式只在非主谱上保留行列式，主模的积分由同一原磁化的 Lee–Yang 缺口上盖于 \(C d^{-1/4}\)。这里非主谱有固定隙且 \(\operatorname{Tr}T^4\le C\)，因而 \(-\frac12\sum_{\ell\ge2}\log(1-\gamma^2\lambda_\ell^2)=\gamma^2(V_{\mathrm{ov}}-1)/2+O(1)\) 在 (6a) 的窗口内统一成立。取足够小的 \(c_0\) 时，同一上界还允许在任一层的指数中加入 \(c_0\sqrt d\,Y_k^2\)。[单层 Wick 积分及稳定行列式，式 (3)–(5)](saturation-pressure.md)

下界在每个固定有限自由盒的正系数展开中证明。设有 \(m\) 个带标号的竖键插入，允许它们落在同一格点。两层各作高斯 Wick 配对，红、蓝为两层，所得带标号图是一族交替偶圈。放 \(\gamma_0=1-L\sqrt d\)，选固定大 \(L\)，使 \(0<\gamma_0\le\gamma\)。长度二的圈保留 \(\gamma^2\) 权，长度 \(2k\ge4\) 的圈赋 \(\gamma_0^{2k}\) 权。其余沿每条配对边使用原 \(G\)，每个竖键插入使用原 \(w_i\)。从指数系数 \(1/m!\) 得到独立圈的泊松展开，其未归一总质量为
\[
 Z_*=\exp\left[\frac{\gamma^2}{2}\operatorname{Tr}T^2+
      \frac12\sum_{k\ge2}\frac{\gamma_0^{2k}}{k}\operatorname{Tr}T^{2k}\right].
                                                                         \tag{6b}
\]
一个带颜色的 \(2k\) 圈可选择 \(2k\) 个首点，随后先走红边的方向已确定，故单圈权是 \(\operatorname{Tr}T^{2k}/(2k)\)，在 \(k=1\) 也成立。圈族的重复数再用各自的阶乘除去。主特征值在第二项中的总贡献为 \(-\tfrac12\log(1-\gamma_0^2)-\gamma_0^2/2\)，非主部分一致有界。因此 \(Z_*\asymp_L e^{\gamma^2(V_{\mathrm{ov}}-1)/2}d^{-1/4}\)。

给每一配对边独立抽一份指定两端的单电流原生奇边分量，重复端点的边取单顶点。若每一层内任两份分量的顶点都不交，则这些展开项的总质量至多为真实 \(Z_{\rm s}(\gamma)\)。具体地，固定互异格点的偶数标号时，原生分量 \(K\) 的未归一权为 \(t^K Z_{\rm ev}(H\setminus V(K))/Z_{\rm ev}(H)\)，其总和是配对的 \(G\)。固定不交的配对分量后，只保留余图全偶的原物理奇边图，所得权将各个删图配分比的乘积换为 \(Z_{\rm ev}(H\setminus\bigcup V(K))/Z_{\rm ev}(H)\)。后者由真空配分函数的删点超模性上盖原乘积。物理图中每个两端分量唯一确定其配对，于是不同保留记录可相加。若有重复标号，只有该处恰有两个且在本层互配时才可能完全不交。该对权一，先去掉这两个标号，对余下图作同一比较即可。两层分开比较，且所赋圈权不超过实际的 \(\gamma^m\)。[原生记录的精确权重及删点超模性，式 (1)–(3)](poisson-component.md)

在 (6b) 归一化后的圈系中计算不交失败的概率。给一层内两条不同红边的端点加标号 \(i,j,k,l\)。两份实际原生分量相遇的条件概率至多为 \(q_{ijkl}/[2G(i-j)G(k-l)]\)，因为相遇保证两份有源整数电流的并图接通，可用换源恒等式。若一条配对边的两端重合，而另一条端点不同，则由给后一条加入独立无源电流后的一访式上盖，恰得到同一右侧。若两条都退化，则相遇仅在两个顶点相同时成立，同一上界仍有效。[原生分量与真实四点换源](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md) · [增广一访，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

切掉两条红边后，含标记的圈留下两条从蓝边开始、以蓝边结束的交替开链，将四个标记按某种配对连起来。两枚标记原在同圈或者不同圈都如此。无标圈仍有 (6b) 的全部权，除以 \(Z_*\) 后正好消去。具体计数时可先给四个标记加方向及次序。其余标号沿两条链的次序排列，分配全部内部标号产生的阶乘由指数展开抵消。反向接回红边时只剩四个带方向端点的有限种配对，故上界只有绝对常数因子。若链的边数为 \(2l+1\)，可将其权上盖于 \(C\,\gamma_0^{2l}\)，再乘相应的 \(2l+1\) 个 \(G\) 及内部竖点权。确实长度二的原圈只留 \(l=0\) 的链，\(\gamma^2\) 一致有界，其余原圈按实际长圈赋权，指数足以支付其中两条链所需的全部 \(2l\)。每个标记端点的 \(w\) 单独保留。因此链核由
\[
 \sum_{l\ge0}\gamma_0^{2l}
        (W^{-1/2}T^{2l+1}W^{-1/2})_{ij}
       \le G(i-j)+C F_iF_j/(1-\gamma_0)
\]
上盖。切掉的两项 \(G\) 由上述相遇概率的分母精确消去。乘回四个端点权，用 \(w_iF_i=a_i\)，再对红、蓝两层及有限种配对求和。由 (4)，坏边对数的期望至多
\[
 C\left[d^\alpha+\frac{d^\beta}{L\sqrt d}+\frac1{L^2}\right].
\]
先固定足够大的 \(L\)，再取小 \(d\)，这项小于 \(1/2\)。完全不交的真实记录因而支付至少 \(Z_*/2\)，证成 (6a)。先在各盒用其真实 \(G,q\) 写出不交概率的开链上界，固定 \(R,\gamma_0<1\) 后耗尽。也可用足够大盒的 (1)–(4) 及其本盒磁化缺口，两者在每个固定 \(R\) 可逼近无限态。这个步骤保留发散泡的全部二次项，无需限制 \(d V_{\mathrm{ov}}\)。

## 相隔宏观距离的真实磁化

在 \(\varphi>0\) 的两个相离开集中各取一枚非零、非负的固定光滑探针。按同一原方差归一化，记其系数为 \(b,c\)，可使 \(b_i,c_i\le C a_i\)。写 \(Y_b=b\cdot\sigma\)、\(\lambda_b=\sum_i b_iF_i\)，于是 \(\lambda_b,\lambda_c\) 均有固定的正下界。式 (5) 的复磁源误差也适用于在不同层放入 \(s z_1Y_b,s z_2Y_c\)。确实实非负数下的配分函数差可逐系数用已有的 \(C s |z_i|Y_i\) 两源上盖。高斯模型中 \(W^{-1/2}b,W^{-1/2}c\) 的范数有界，沿单位主模的投影恰为 \(\lambda_b,\lambda_c\)。非主模有固定谱隙，故在 \(E(d,r)\) 足够小时 Cauchy 微分给
\[
 s^2\langle Y_b^1Y_c^2\rangle_\gamma
       =\gamma\lambda_b\lambda_c+O_{b,c}(r+E(d,r)).
\]
在 \(1-L_0\sqrt d\) 先取大 \(L_0\)，再用真实双层铁磁 GKS 把结果传到整个临界窗口。用 (6a) 作分母，同段的加磁化平方上界给 \(\langle e^{c\sqrt d Y_k^2}\rangle_\gamma\le C\)。二点正性与 \(b,c\le C a\) 支付上界，故
\[
             \langle Y_b^1Y_c^2\rangle_\gamma\asymp_{b,c}d^{-1/2}
                         \qquad (|\gamma-1|\le c\sqrt d).               \tag{7}
\]
同样的估计适用于两枚同层磁源。由两层之差的物理方差 \(\langle(Y_1-Y_2)^2\rangle_1\le2\) 还得 \(\gamma=1\) 时原探针两层的相关系数至少为 \(1-C\sqrt d\)。这些量只使用空间分离的宏观磁化或其普通方差。[差模的重叠域证明，式 (6)](vertical-response.md)

若 \(\gamma_R\uparrow1,\ r_R/\sqrt{d_R}\to\infty\)，则以 \(Y\) 为读数交替重抽一整层的真实平稳链满足
\[
 s_R Y_{\lfloor t/r_R\rfloor}\ \Rightarrow\ Z_t,\qquad
 dZ_t=-Z_t\,dt+\sqrt2\,dB_t,\quad Z_0\sim N(0,1),\qquad
 \operatorname{gap}(P_R)/r_R\longrightarrow1.                         \tag{8}
\]
原过程证明只需 \((1-\gamma^2)\operatorname{Var}_\gamma Y=1+o(1)\)、条件磁化的递增性及其坐标差分上界，和固定阶初态矩。前者及初态矩由 (5) 给出，后两项在任一外场适用。整层更新的时钟是刷新步数。下面的时间估计使用另一个过程，它具有原格的局域 Langevin 生成元。[鞅、原链谱隙与时间归一，式 (8)–(13)](vertical-gaussian.md)

## 原扩散上的重叠与磁化平方

继续取 (8) 的窗口。令 \(V_{\rm st}=V_{\mathrm{ov}}-1,\ L_R=(V_{\rm st}+r_R^{-2})^{1/2}\)，沿进一步子列取 \((r_R L_R)^{-1}\to\theta\in[0,1]\)。实际平稳双层服从
\[
 \left(s_RY_1,s_RY_2,\frac{O-\gamma_R V_{\rm st}}{L_R}\right)
 \ \Longrightarrow\
 \left(Z,Z,\sqrt{1-\theta^2}\,W+\tfrac{\theta}{2}Z^2\right),           \tag{9}
\]
其中 \(Z,W\) 为独立标准正态，固定阶联合矩也收敛。对此取固定小实数 \(t\)，令 \(\gamma'=\gamma_R+t/L_R\)，则 \(1-\gamma'\asymp r_R\)。倾斜后的矩母函数由 \(Z_{\rm s}(\gamma',s_R z_1,s_R z_2)/Z_{\rm s}(\gamma_R)\) 给出，再乘 \(e^{-t\gamma_R V_{\rm st}/L_R}\)。由 (5)–(6)，稳定模二次项只留下 \(t^2 V_{\rm st}/(2L_R^2)\)，\(H_R\) 的差趋零。主模给极限
\[
 \frac{\exp[(1-\theta^2)t^2/2]}{\sqrt{1-\theta t}}\,
                  \exp\!\left[\frac{(z_1+z_2)^2}{2(1-\theta t)}\right].
\]
在原点实邻域内此式确定联合律并给一致的指数矩，故可传递各固定矩。这里 \(\theta\) 依赖实际 \(d_R,V_{\rm st}\) 和所选 \(\gamma_R\)。例如 \(\theta>0\) 的这个窗口要求 \(d_RV_{\rm st}\to0\)。

给原双层图加标准格点 Langevin 提升，包括同位铁磁竖键和固定强度的格点高斯行。给定连续坐标 \(z\) 后，各点两层的全部物理自旋独立，条件均值为 \(m_i^k(z)=\tanh(\ell_i^k\cdot z)\)。沿局域扩散直接读
\[
 \mathcal O(z)=\sum_iw_i m_i^1(z)m_i^2(z),\qquad
 \mathcal Y_k(z)=\sum_i a_i m_i^k(z).
\]
条件 Hoeffding 界给 \(\|O-\mathcal O\|_{L^m}\le C_m/A_R\)、\(\|Y_k-\mathcal Y_k\|_{L^m}\le C_m/\sqrt{\chi_R}\) 对任意固定 \(m\) 成立。因此 (9) 的三个坐标都可在同一时刻的原局域扩散测出。每个 \(\ell_i^k\) 只用邻接键与格点行，行矩阵的算子范数关于自由盒及 \(0\le\gamma\le1\) 一致有界。逐点 \(|\tanh'|\le1\) 遂给
\[
 \|\nabla\mathcal O\|_2^2\le C A_R^{-2},\qquad
 \|\nabla\mathcal Y_k\|_2^2\le C/\chi_R.                              \tag{10}
\]
这些是连续坐标的梯度预算。自由盒可先取到使每个固定尺度的有限组静态量逼近原无限态值，时间界关于更大的自由盒一致。[原双层 Langevin 提升及可逆扩散，式 (7)–(9)](vertical-response.md)

由 (9)，\(\operatorname{Var}(\mathcal O)/L_R^2\to1-\theta^2/2\ge1/2\)。对平稳可逆半群 \(P_t\)，在中心化 \(\mathcal O\) 的归一谱测度上对 \(e^{-t\lambda}\) 用 Jensen，(2)、(10) 得
\[
 \operatorname{Corr}\big(\mathcal O(z_0),\mathcal O(z_t)\big)
      \ge \exp\!\left[-\frac{Ct}{B_R+A_R^2/r_R^2}\right].              \tag{11}
\]
在 \(\theta>0\) 的情形还有一段更长的时间下界。令 \(X=(\mathcal O-E\mathcal O)/L_R\)、\(C_2=(s_R\mathcal Y_1)^2-E(s_R\mathcal Y_1)^2\)。(9) 给 \(\langle X,C_2\rangle\to\theta,\ \|C_2\|_2^2\to2\)。(10) 和磁化二阶矩给 \(\mathcal E(C_2,C_2)\le C r_R/\chi_R\)。故任取 \(t_R=o(\chi_R/r_R)\) 有 \(\|P_{t_R/2}C_2-C_2\|_2\to0\)，从而
\[
  \liminf_R\langle X,P_{t_R}X\rangle
   \ge\liminf_R\frac{|\langle X,P_{t_R/2}C_2\rangle|^2}{\|C_2\|_2^2}
   =\theta^2/2.                                                        \tag{12}
\]
因此即使两个格点的重复根在原重叠方差中占优，只要共同模进入 (9) 的同一量级，实际扩散中的偶观测就必须保有磁化平方的慢分量。整层刷新 (8) 和空间局域的 (10)–(12) 使用各自的真实时钟。

在 \(|\gamma-1|\le c_1\sqrt d\) 的临界窗口本身，取 \(c_1>0\) 小于 (6a) 所用常数的四分之一。此时有
\[
 \operatorname{Var}_\gamma O\asymp V_{\rm st}+d^{-1},\qquad
 \operatorname{Corr}(\mathcal O(z_0),\mathcal O(z_t))
       \ge \exp[-Ct/(B_R+A_R^2/d)].                                   \tag{12a}
\]
写 \(K=(V_{\rm st}+d^{-1})^{1/2}\)、\(U=(O-\gamma V_{\rm st})/K\)。对固定小 \(t\) 用 (6a) 估计 \(Z_{\rm s}(\gamma+t/K)/Z_{\rm s}(\gamma)\)，给 \(E e^{tU}\le C e^{t^2/2}\)，故有方差上界。若下界失败，沿反例序列 \(d\to0\) 提取 \(dV_{\rm st}\to b\in[0,\infty]\)。若 \(b=\infty\)，任意固定 \(t\) 的 \(t/K\) 都是 \(o(\sqrt d)\)，(6a) 的两侧使 \(E e^{tU}\asymp e^{t^2V_{\rm st}/(2K^2)}\)，比较常数对每个固定 \(t\) 都相同。用 \(2t\) 给一致可积，方差趋零时任一极限为常数，其矩母函数不能在全实轴与 \(e^{t^2/2}\) 处处常数倍可比。

若 \(b<\infty\)，改用 \(\widetilde U=\sqrt d(O-\gamma V_{\rm st})\)，仍有趋零方差。对任意充分大的固定 \(L\)，\(\gamma'=\gamma-L\sqrt d\) 在亚临界一侧，且 (5) 的相对误差小于 \(1/2\)。其配分函数与 \(e^{(\gamma')^2V_{\rm st}/2}(L\sqrt d)^{-1/2}\) 可比，常数对这些 \(L\) 统一。除以 (6a)，得 \(E e^{-L\widetilde U}\asymp L^{-1/2}e^{L^2 dV_{\rm st}/2}\)。用 \(2L\) 给一致可积。若 \(\widetilde U\) 趋于常数 \(m\)，则 \(e^{-Lm}\) 必须对所有充分大固定 \(L\) 与 \(L^{-1/2}e^{bL^2/2}\) 可比，在 \(b=0\) 与 \(b>0\) 两种情况下都不可能。因此得到一致正的归一方差下界。用 (2)、(10) 和谱 Jensen 即得 (12a) 的真实时间相关。

对 (7) 中的两枚分离探针，读 \(\mathcal Y_b^1=\sum_i b_i m_i^1,\ \mathcal Y_c^2=\sum_i c_i m_i^2\)，其等时跨层协方差精确等于原自旋的跨层协方差，因为给定 \(z\) 后两层独立。各读数的 Dirichlet 能量至多 \(C/\chi_R\)。谱演算给 \(|\langle X,(I-P_t)Y\rangle|\le t\sqrt{\mathcal E(X,X)\mathcal E(Y,Y)}\)。因此有固定 \(c'>0\) 使
\[
 \langle\mathcal Y_b^1(z_0)\mathcal Y_c^2(z_t)\rangle_\gamma
    \asymp_{b,c}d^{-1/2}\qquad
 (|\gamma-1|\le c_1\sqrt d,\quad 0\le t\le c'\chi_R/\sqrt d).         \tag{12b}
\]
这里的原双层局域扩散同时保留空间分离、时间延迟和真实二次背景。即使 \(dV_{\rm st}\) 无界，也不需从被测的两个磁源中减去泡。

## 每个起始尺度的误差预算

在上述任意记录 \(R=2^j\) 写 \(\eta_j=1-Z_{\rm s}(\gamma_j)/Z_{\rm G}(\gamma_j)\)、\(e_j=1-(1-\gamma_j^2)\langle Y_1^2\rangle_{\gamma_j}\)，可任取 \(0\le\gamma_j<1\)。两者在 \([0,1]\)，\(e_j\ge0\) 由给定另一层后的方差及递增条件均值不等式给出。当 \(d_j/r_j^2\) 足够小时，(5) 与磁源微分给 \(\eta_j+e_j\le C(d_j/r_j^2)^\alpha\)，其余情形用常数二。于是写 \(s_j^{\rm IR}=\chi_{2^j}/2^{2j}\)，对全部充分大起点 \(n\)，
\[
 \sum_{\substack{j\ge n\\{\rm 记录}}}
      (s_j^{\rm IR})^2 r_j^2(\eta_j+e_j)^{1/\alpha}
   \le C (s_n^{\rm IR})^2\le C' n^{-2\varepsilon}.                    \tag{13}
\]
第一式用了原磁化经典四阶量的任意起点尾和，最后一步用了原红外对数增益。在端点 \(s_j^{\rm IR}=2^{-j/2+o(j)}\)，这组权重仍允许原方差归一缺口趋零。[四点窗口，式 (4)–(5)](quartic-window.md) · [全尺度红外增益，式 (2)](coulomb-rate.md)

若对 (7) 中任一对固定分离源能在无界所选记录上给 \(\langle Y_b^1Y_c^2\rangle_1\) 统一上界，便由 (7) 得到原单层 Binder 的正上极限。真实二次背景在 (6a) 中已经完整扣除。取得这个宏观响应上界，或在原局域扩散中排除 (12b) 的长时跨层磁化，仍需新的估计。
