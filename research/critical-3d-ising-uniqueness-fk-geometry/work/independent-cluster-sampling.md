# 用一份独立 FK 图中的远端连通点抽样

取三维最近邻临界自由原样本 $(\omega,\sigma)$，另取一份独立 FK 图 $\omega' $。固定非负非零光滑 $\varphi$，支撑在 $1<|z|<2$。对 $r\ge1$ 足够大，用第二份图的实际同簇关系给每站权重
\[
  d_r=\sum_z\varphi(z/r)G(z)\asymp\chi_r,\qquad
  m_r(x)=d_r^{-1}\sum_z\varphi(z/r)1_{x\leftrightarrow x+z\text{ in }\omega'} .
\]
这里 $\mathbb E' m_r(x)=1$，权重为正只可能发生在第二图中伸到距离 $r$ 的簇上。$r\to\infty$ 时这些站的平均密度趋零，由临界自由 FK 态无无限簇可知。下式表明同一份独立图足以选点，无须对许多独立环境先取平均。

令 $u_C(f)=b_R\sum_{x\in C}f(x/R)$、$v_C(f)=b_R\sum_{x\in C}f(x/R)m_r(x)$。对任何非零紧支实光滑窗 $f$、$1<s<\min(2,p_-)$ 及 $1\ll r\le R$，全实格距一致有
\[
 \mathbb E\sum_C|v_C(f)-u_C(f)|^2
 =\mathbb E\left| b_R\sum_x f(x/R)\sigma_x(m_r(x)-1)\right|^2
 \le C_{f,s}(r/R)^s .                                                       \tag{1}
\]
因而对任意 $r\to\infty$、$r/R\to0$，只在上述独立图的稀薄站集上读取原样本，按实际相连端点数加权，能均方恢复同一配置的磁化和按物理簇身份排列的质量。$r$ 可任意缓慢地小于 $R$。这一结论使用仓内[全尺度平面删键估计](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)。

## 同尺度的二阶矩

格点两点核在尺度 $r$、固定宏观盒内有
$k_r(x,y)=(b_r r^3)^2G(\lfloor rx\rfloor-\lfloor ry\rfloor)\le C(|x-y|+1/r)^{-(3-s)}$。记 $N_r=r^{-3}\sum_x m_r(x)\delta_{x/r}$。若 $A$ 位于固定盒内，$W$ 是能覆盖所有与 $A$ 相距至多三的点的固定大盒，则逐样本有
\[
 N_r(A)\le C Q'_r(1_A,1_W)\le C\sqrt{Q'_r(1_A,1_A)Q'_r(1_W,1_W)} .
\]
这里 $Q'_r$ 是第二图按 $b_r$ 归一的同簇配对测度；第一式用 $d_r\asymp\chi_r$ 及 $b_r^2\asymp1/(r^3\chi_r)$。任取 $3-s<d<(3+s)/2$。对半径 $h\ge1/r$ 的球，$\mathbb E Q'_r(B_h,B_h)\le C h^{3+s}$，由磁化偶矩和条件 Jensen 得平方根的一致次高斯尾。对每个二进半径的 $O(h^{-3})$ 个网格球作并集界并求和，得
\[
             N_r(B(z,h))\le M_r(h+1/r)^d ,
\]
其中固定盒内 $M_r$ 的所有固定阶矩一致有界，小于一格时用一格界。[原簇及其平方质量的球估计](cluster-plane-disintegration.md) · [独立测度上的能量估计](cluster-intersection-measure.md) 在球壳上积分上述核，因 $d>3-s$，对固定倍数 $r$ 盒 $A_r$ 有
\[
     b_r^2\,\mathbb E'\sum_{x,y\in A_r} G(x-y)m_r(x)m_r(y)\le C .            \tag{2}
\]
这一步控制了取样权本身在格点尺度的集中，亦适用于未经平方控制的原两点核族。界与盒的平移无关。

## 两个尺度的方差

记 $A_{uv}=1_{u\leftrightarrow v}$。由 FK 正关联、独立簇着色和零场四点 Lebowitz 上界，
\[
 0\le\operatorname{Cov}(A_{uv},A_{ab})
       \le G(u-a)G(v-b)+G(u-b)G(v-a).                                      \tag{3}
\]
确实，物理四自旋的条件着色平均至少为 $A_{uv} A_{ab}$；从 Wick 配对上界中减去 $G(u-v)G(a-b)$。若 $|x-y|=l\ge 8r$，则 (3)、固定倍数的两点比较及滑动红外界给
\[
     0\le\operatorname{Cov}(m_r(x),m_r(y))
       \le C(r^3/\chi_r)^2(\chi_l/l^3)^2\le C(r/l)^2 .
\]
两份图独立，(1) 的精确方差是 $b_R^2\sum f(x/R)f(y/R)G(x-y)\operatorname{Cov}(m_r(x),m_r(y))$。对 $l<8r$，按 $r$ 盒分组并在其固定扩大盒应用 (2)，贡献至多 $C b_R^2 (R/r)^3 b_r^{-2}\le C\chi_r/\chi_R$。对 $l\ge8r$，以 $l\asymp2^jr$ 分壳，至多 $C\sum_j(\chi_{2^jr}/\chi_R)2^{-2j}$；用 $s<2$ 的滑动下增长界求和即得 (1)。带号源以绝对值包络上盖。相同的分盒估计去掉 $G(x-y)$ 后还给
\[
 \operatorname{Var}\!\left(R^{-3}\sum_x w(x/R)m_r(x)\right)
                              \le C_w(r/R)^2                                  \tag{4}
\]
对有界紧支 $w$ 成立，小盒项用 $\mathbb E N_r(W)^2\le C$。

## 稀疏读取原图

在一个固定观测盒中给定第二图，于每站放独立 $\operatorname{Pois}(\zeta m_r(x))$ 枚标记。$N=\zeta R^3$ 是单位宏观体积的期望标记数，$a=b_R/\zeta=k_R/N$。一次标记只读取站点的原自旋，若要测量几何，还须知道标记间在原物理图中是否同簇。用于设计权重的第二份 FK 图另行给定。这些预算计第一份原样本的读取量。令 $\widehat u_C(f)=a\sum_{\ell\in C}f(x_\ell/R)$。

* 若 $N/k_R\to\infty$，这些站点间的无色分组足以在原样本上恢复正质量簇及总平方质量。对后者使用同簇的**不同标记**，$\widehat Q(f,g)=a^2\sum_{\ell\ne j:\ell\sim j} f(x_\ell/R)g(x_j/R)$。给定两张图它的期望为 $\sum_C v_C(f)v_C(g)$，与 $Q_R(f,g)$ 的差由 (1) 及 Cauchy–Schwarz 在 $L^1$ 中控制。给定两图的方差至多
\[
       C_{f,g}\left[a\sum_C v_C(W)^3+a^2\sum_C v_C(W)^2\right],
\]
其中 $W$ 是包住测试的非负窗。展开两对不同标记，只有共用一个或两个标记的项对方差有贡献，得到上述界。$\sum v_C(W)^2$ 由 (1) 及原窗矩界一致紧，故条件方差依概率趋零。窗内的每枚正质量头部的读数都集中于 $v_C(f)$，其条件方差至多 $C_f a v_C(W)$。也不会误报一枚由大量稀疏标记造成的假头部：对窗内真实加权质量 $v_C(1_K)\le v/4$ 的簇，Poisson 移位二阶阶乘矩及 Chernoff 界给 $\Pr(\widehat u_C(1_K)>v\mid\omega,\omega')\le C(v_C(1_K)/a)^2e^{-c v/a}$（固定 $v>0$、$a$ 足够小）。对所有这类簇求和仍趋零，其余由共同平方质量界截取有限头部。(1) 的证明也适用于有界指标。因而这些观测在每个有限窗恢复原几何的同列联合切线，包括扣去正簇后的剩余协方差。
* 若 $N/k_R^2\to\infty$，带色和 $\widehat X_R(f)=a\sum_\ell \sigma_{x_\ell}f(x_\ell/R)$ 恢复同一份原带色样本。抽样给出的附加均方误差为 $b_R^2\sum_x f(x/R)^2/\zeta\le C_fk_R^2/N$，其条件均值误差由 (1) 控制。若 $N/k_R^2\to\lambda\in(0,\infty)$，任一原联合切线上，这个读数趋于 $X(f)+\lambda^{-1/2}\mathcal W(f)$，$\mathcal W$ 是独立白噪声。给定两图及原色时 Poisson 跳量最大为 $O_f(a)=o(1)$，方差由 (4) 趋于 $\lambda^{-1}\int f^2$；对有限线性组合用条件特征函数即可。这个结论允许 $r$ 任意逼近大尺度，只需 $r/R\to0$。
