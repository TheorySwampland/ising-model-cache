# 任意次宏观厚度的薄带保留整面的非线性残差

把原格的法向坐标平移，使薄带为 $-m\le j\le0$，外部正光滑体窗 $X$ 的支撑在 $cR\le j\le CR$，按自身方差归一。记 $\mathcal L_0,\mathcal L_S$ 为第零层、整条薄带内所有单站自旋的闭线性张成，$P$ 表示相应正交投影；$M_0$ 为给定第零层全部自旋的预测均值。设 $1\le m\le c' R$，取[原磁化率跨宽比较](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)的一档统一指数 $1<\gamma<2$，即 $c s^\gamma\le\chi_{sr}/\chi_r\le C s^2$（$s\ge1$，整数取整调整常数）。有
\[
  0\le \|P_{\mathcal L_S}X\|^2-\|P_{\mathcal L_0}X\|^2
     =\|P_{\mathcal L_S}X-P_{\mathcal L_0}X\|^2
     \le C (m/R)^{\gamma-1}.                              \tag{1}
\]
两处完整非线性预测相同，因第零层隔开源与另一些层。所以对 $m=o(R)$，哪怕线性仪器同时使用这 $m+1$ 张无限格面的每一站、任取随宽变化的带号系数，所能解释的额外方差也趋零。 在入口曲率宽上，若原面残差方差至少为 $\delta$，则可先选一个固定 $a>0$ 使 $Ca^{\gamma-1}<\delta/2$。在厚度 $m=\lfloor aR\rfloor$ 的**固定宏观薄带**中，全部微观线性自旋仍留下至少 $\delta/2$ 的非线性预测方差。这一结论不预设磁场高斯。

更一般地，设 $D$ 是薄带内一组确定顶点，隔开薄带上下两侧。写 $M_D=E[X\mid\sigma_D]$，$L_D=P_{\mathcal L_D}X$。则
\[
 \|M_D-M_0\|^2\le C m/R,\qquad
 \|L_D-P_{\mathcal L_0}X\|^2\le C(m/R)^{\gamma-1}.          \tag{2}
\]
对于任意这样的 $D$，非线性残差 $M_D-L_D$ 与原面残差 $M_0-P_{\mathcal L_0}X$ 在同一原格样本上均方接近。因此曲率宽上的正常数残差在全部这些分隔集上同时保持。例子包括一张高度变化不超过 $m$、相邻柱高差至多一的粗糙图面，也允许带有侧壁的台阶几何。反射仅用于确定原面输入，无需对 $D$ 假设反射对称。

## 原协方差的层增量

用单位环面的切向动量 $k$。原单自旋平移协方差的谱密度及正转移给几乎处处的表示
\[
 G_j(k)=\int_{[0,1]}\lambda^{|j|}\mu_k(d\lambda),\qquad
 \|G_0-G_b\|_{L^\infty(dk)}\le C\chi_b/b\quad(b\ge1).              \tag{3}
\]
说明第二项。由 [Aizenman–Duminil-Copin 的频率单调性及轴比较，命题 4.7 与推论 4.8](https://www.ihes.fr/~duminil/publi/20194dising.pdf)，三维谱密度 $\widehat G(k,\tau)$ 可上盖于 $C\chi_{\max(1,\lfloor1/|\tau|\rfloor)}$。确切地，先用坐标单调性压至法向轴，再在小频率把轴值盖于对角点 $(|\tau|/3,|\tau|/3,|\tau|/3)$ 的谱加常数。在该点坐标以下一个频率小立方上取平均给同一上界：在尺度 $a\asymp1/|\tau|$ 的此区间，边长约 $a$ 的格立方指标的 Fourier 平方模至少 $ca^6$（比例常数取小）；对应原方差至多 $C a^3\chi_a$，而频率小立方体积可比于 $a^{-3}$。这些比较可先在亚临界作，再用零场单调耗尽及临界红外界。远离零的频率由红外界控制。于 (3) 左侧积分核为 $(1-\cos b\tau)\widehat G(k,\tau)$。在 $|\tau|\asymp 2^l/b$，$l\ge0$，用 $\chi$ 的下增长使各项至多 $C(\chi_b/b)2^{-l(\gamma-1)}$；在 $|\tau|\asymp 2^{-l}/b$ 用 $1-\cos b\tau\le C b^2\tau^2$ 和上增长得 $C(\chi_b/b)2^{-l}$。这给 (3)，且
\[
     \mu_k\{1-\lambda>1/b\}\le C\chi_b/b.                          \tag{4}
\]

## 用原二点 Hilbert 空间同时比较带内全部磁自旋

写 $a_j(k)$ 为 $X$ 第 $j$ 层权重的切向 Fourier 变换，$A(k)=\sum_j|a_j(k)|$。正平台光滑窗的归一系数可比于 $(R^3\chi_R)^{-1/2}$，逐层 Plancherel 再用三角不等式，得 $\|A\|_{L^2(dk)}^2\le C R/\chi_R$。令
\[
 f(k,\lambda)=\sum_{j>0} a_j(k)\lambda^j,\qquad
 \ell(k)=\int f\,d\mu_k/\int d\mu_k .
\]
空纤维取零。$\ell$ 即原面线性预测的系数，$|f|,|\ell|\le A$，且 $\int |f|^2d\mu_k\,dk=E[X\theta X]\le1$。令 $u=f-\ell$，这是一枚在每条纤维上均值为零的初始向量。它对第 $-j$ 层的横向测试的协方差行是 $\int u\lambda^j d\mu_k$，正好等于 $X-P_{\mathcal L_0}X$ 的实际行。

将第零层及其过去的协方差实现于 Hilbert 空间的正交直和；对每个 $(k,\lambda)$，初始坐标为 $e_0$，各步创新坐标为 $e_1,\ldots,e_m$，均正交归一。第 $-j$ 层的向量为
\[
     v_j=\lambda^j e_0+\sqrt{1-\lambda^2}
                        \sum_{i=1}^j\lambda^{j-i}e_i .
\]
因为 $\langle v_i,v_j\rangle=\lambda^{|i-j|}$，按 $dk\,d\mu_k$ 直积分后是原带内线性磁自旋空间的等距模型。这里没有改变原磁场律或使用高斯假设。$ue_0$ 对这些层的投影范数恰为 (1) 中额外投影的范数。

取中间尺度 $m\le b\le R$，记 $B=\{1-\lambda\le1/b\}$，令 $\ell_B$ 为 $f$ 在每条纤维的 $B$ 部分上的平均（空时取零），$v=1_B(f-\ell_B)$。有 $\|v\|^2\le1$。在 $B^c$ 直接用 $2A$ 上盖；在 $B$ 上，若两部分均非空，$|\ell_B-\ell|\le 2A\mu_k(B^c)/\mu_k([0,1])$。由 (4) 得
\[
   \|u-v\|^2\le C \int A(k)^2\mu_k(B^c)\,dk
          \le C\frac{R\chi_b}{b\chi_R}\le C(b/R)^{\gamma-1}.          \tag{5}
\]
现在取 $b=m$。下列向量与整个带的原自旋正交：
\[
    v e_0 +\sum_{i=1}^m v\sqrt{(1-\lambda)/(1+\lambda)}\ e_i .
\]
它和 $v_j$ 的逐质量内积是 $v[\lambda^j+(1-\lambda)\sum_{i=1}^j\lambda^{j-i}]=v$；对每条纤维积分为零。其与 $ue_0$ 的距离平方为 $\|u-v\|^2+I$，其中
\[
   I=m\int_B\frac{1-\lambda}{1+\lambda}|v|^2d\mu_k\,dk .
\]
在 $1-\lambda\le1/R$ 的部分用 $\|v\|^2\le1$，费用至多 $m/R$。其余按 $s=2^l m\le R$ 分成 $1/(2s)<1-\lambda\le1/s$ 的带，各带用 $|v|\le2A$ 和 (4) 在 $2s$ 的界。得到
\[
 I\le C\left[\frac mR+\frac{R}{\chi_R}m\!\sum_{s=2^l m\le R}\frac{\chi_{2s}}{s^2}\right]
 \le C\left[\frac mR+\sum_{s=2^l m\le R}\frac m s(s/R)^{\gamma-1}\right]
 \le C'(m/R)^{\gamma-1}.
\]
末步用 $\gamma<2$。加上 (5) 即证 (1)。这也保留较精细的单列费用 $C[m/R+(R/\chi_R)(\chi_m/m+m\sum_{s=2^l m\le R}\chi_{2s}/s^2)]$。例如在入口端点，若 $m=R^{\alpha+o(1)}$ 且固定 $0<\alpha<1$，原尺度 $\chi_s=s^{3/2+o(1)}$ 使该费用为 $(m/R)^{1/2+o(1)}$ 的上界。

## 输运一个平面线性读数到起伏的分隔集

每个垂直柱必与 $D$ 相交，固定选取其一层，高度记为 $-h(z)$，$0\le h\le m$。将原面预测 $L_0$ 的系数 $\lambda_z$（即 $\ell$ 的 Fourier 系数）放到这些站。所得 $L'$ 属于 $\mathcal L_D$，并且
\[
    \|L'-L_0\|\le C(\chi_m/m)^{1/2}\|\lambda\|_2 .
                                                                         \tag{6}
\]
为证，将每个整数区间 $[0,h(z)]$ 写成互不重叠的对齐二进区间之并，每种长度至多一个。在长度 $a=2^l$ 的那些区间，按起点 $na$ 分组，记每组系数为 $c_n(z)$。对固定 $a$，$\sum_n\|c_n\|_2^2\le\|\lambda\|_2^2$。在动量 $k$ 的定质量纤维，序列 $v_{(n+1)a}-v_{na}$ 的 Toeplitz 协方差对角是 $2(1-\lambda^a)$，距对角 $s\ge1$ 处为 $-(1-\lambda^a)^2\lambda^{(s-1)a}$。故绝对行和至多 $4(1-\lambda^a)$，亦包括 $\lambda=1$。积分再用 (3)，本层级的总增量均方根至多 $C(\chi_a/a)^{1/2}\|\lambda\|_2$。对所有二进长度求和，用 $\gamma>1$ 保证此和由最大级上盖，证得 (6)。无限支撑的 $L_0$ 可先乘水平 Fejér 系数截断：$\ell$ 在每个固定 $R$ 有界，均值截断在平面谱范数收敛（该谱对 Lebesgue 绝对连续），且格点系数在 $\ell^2$ 收敛。(6) 因而也定义了截断搬移的 $L^2$ 极限。以上只用每柱有一个选中站，未用 $h$ 的光滑性。

$\|\lambda\|_2^2\le C R/\chi_R$，所以 (6) 的平方为 $O((m/R)^{\gamma-1})$。对 $X-L_0$ 用 (1) 及 $\mathcal L_D\subset\mathcal L_S$，同时对 $L_0$ 用 $L'$ 的逼近，即得 (2) 的线性估计。完整预测方面，最前平面、分隔集、最后平面依次屏蔽另一侧，故
\[
 \|M_0-M_D\|^2=\|M_0\|^2-\|M_D\|^2
       \le\|M_0\|^2-\|M_{-m}\|^2 .
\]
这里 $D$ 可与最前面相交；条件独立仍成立，因为原构形给定共同部分后各连通分量分开。对无限不规则分隔集可由 DLR 及任意外场下的远边界影响比较耗尽，正如[原平面的核](../../critical-3d-ising-lorentzian/work/stopped-plane-prediction.md)。上式右侧为 $\int(1-\lambda^{2m})|f|^2d\mu_k\,dk$。把原窗先向最前面平移 $\lfloor cR/2\rfloor$ 步，其层面预测范数仍至多一；移回去将纤维向量乘上相同次幂的 $\lambda$。故右端至多 $C m/R$，证毕。这些结论把次宏观厚度的全部线性读数排除在额外质量信息的主要来源之外；固定宏观厚度及有限非线性磁报告仍需控制。
