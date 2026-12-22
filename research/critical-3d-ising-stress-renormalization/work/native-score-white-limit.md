# 原格单点条件得分的独立白噪声极限

取[原临界自由态及窗方差归一化](../input/foundation.md)，$A_R^2=R^3\chi_R$（此处 $\chi_R$ 指该窗方差除以 $R^3$，与盒磁化率可比）。记
$$
 m_x=\tanh\!\left(\beta_c\sum_{z\sim x}\sigma_z\right),\qquad
 E_x=(\sigma_x-m_x)/(1-m_x^2).
$$
选任意有限组固定半径的实有界函数 $D_x^a$，由 $D_0^a$ 平移得到，且不读中央坐标 $\sigma_x$。写 $\ell_x^a=D_x^aE_x$。在**每一条**原磁律收敛子列上，
$$
 Z_R^a(h)=R^{-3/2}\sum_x h(x/R)\ell_x^a
 \quad\Longrightarrow\quad W^a(h),\qquad
 \mathbb E W^a(h)W^b(k)=\Gamma_{ab}\int h k,qquad
 \Gamma_{ab}=\sum_{d\in\mathbb Z^3}\mathbb E[\ell_0^a\ell_d^b].       \tag{1}
$$
$W$ 是与整个磁切线 $X$ 独立的高斯白场；协方差和只有有限项，一般容许退化。此结论同时给所有固定阶联合矩。对 $D_x^0=1$ 及三个中央平移得分
$$
    D_x^i=(\sigma_{x-e_i}-\sigma_{x+e_i})/2,\qquad i=1,2,3,
$$
$\Gamma=\operatorname{diag}(\gamma_0,\gamma_1,\gamma_1,\gamma_1)$，两个常数都严格为正。这个白场存在于原格得分的涨落尺度，即使在原磁二点**无白接触**的子列上仍如此。

## 条件积分和有限格距的混合矩误差

取整数 $r\ge1$ 包住所有 $\ell_x^a$ 的支撑。恒有 $\mathbb E[E_x\mid\sigma_{\ne x}]=0$ 和 $\mathbb E[E_x\sigma_x\mid\sigma_{\ne x}]=1$，故单个得分均值为零，(1) 的格点协方差在中心相距超过 $2r$ 时为零。给定 $k$ 只得分窗 $h_j$ 和 $n$ 只原磁窗 $f_i$，均固定、光滑紧支，记 $P_R=\prod_{i=1}^nX_R(f_i)$。有
$$
 \mathbb E\big[P_R\prod_{j=1}^k Z_R^{a_j}(h_j)\big]
 =\mathbb E[P_R]
      \sum_{\pi\ {\rm pairing}}\prod_{\{i,j\}\in\pi}
              \Gamma_{a_i a_j}\!\int h_i h_j
       +O_{h,f,k,n,r}(R^{-1/2}+\chi_R^{-1/2}).                       \tag{2}
$$
奇数 $k$ 的和为零，$k=0$ 的和为一。速率是相对于同一有限 $R$ 的磁矩。

展开得分位置，对距离至多 $2r$ 的中心连边，包括重合标号。设有 $s$ 个单点分量、$t$ 个非单点分量，$d=k-s-2t\ge0$。各分量内部的格位移仅有固定有限种，各分量一只代表点有 $O(R^3)$ 个选择。给定所有单点中心之外的自旋，它们彼此无最近邻边，故条件独立；$D_x^a$、其余单点中心的 $m$ 与各非单点分量都不读此点。将每个磁窗拆成去掉这些中心的和、以及 $s$ 个显式原自旋项。要使条件期望非零，每个单点必须至少领到一个独立的外部标号，而且在该点出现的磁腿数为奇数。于是每个取位后的矩至多 $C A_R^{-s}$，若 $s>n$ 则精确为零。去点磁和的各固定 $L^p$ 界由[普通原磁矩控制](../input/foundation.md)及至多 $k$ 个有界修正项给出。故这类分量的总预算是
$$
 R^{-3k/2}R^{3(s+t)} A_R^{-s}
          =\chi_R^{-s/2} R^{-3d/2}.
$$
有单点或有三点及以上分量时，这是 (2) 允许的误差。这里用原临界 $\chi_R\to\infty$；同一[临界磁化率输入](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)还给出足以使 $R/\chi_R\to0$ 的下界。

余下每个分量恰有两个标号。固定配对及各对的近距格位移 $v$，放开不同对之间的排斥，误差 $O(R^{-3})$：任意两对代表点靠近时至少少一个自由格点和，单项与 $P_R$ 的矩有统一界。现在每对只贡献一个随机平均
$$
 B_R=R^{-3}\sum_x h_i(x/R)h_j((x+v)/R)\ell_x^{a_i}\ell_{x+v}^{a_j}.
$$
它一致有界，而且 $\|B_R-\mathbb E B_R\|_2\le C R^{-1/2}$。对后一估计，对固定支撑的局部 $F$ 取线性函数 $L_F=\sum_z c_z\sigma_z$，使 $L_F\pm F$ 均为递增函数（$c_z$ 取该点翻转最大振幅的一半）。对 $L_F\pm F,L_G\pm G$ 两两应用原态关联性并分别相加，得 $|\operatorname{Cov}(F,G)|\le\operatorname{Cov}(L_F,L_G)$。故上述平均的方差至多 $CR^{-3}\sum_{|z|\le CR}G(z)\le C/R$；最后用[三维临界红外磁化率上界](microscopic-shear.md)。以 $\|P_R\|_2\le C$ 逐对换成均值，各换元总共只花 $O(R^{-1/2})$。每个均值以 $O(R^{-1})$ 误差给 $\mathbb E[\ell_0^{a_i}\ell_v^{a_j}]\int h_i h_j$，因为格位移 $v$ 固定。求和得到 (2)。没有外磁腿时，还有一个更快的矩估计：奇数 $k$ 的非零分量图必有至少一组三点，故总矩为 $O(R^{-3/2})$。偶数 $k$ 的配对平均展开成均值与中心化平均，只有至少两个中心化因子的项能产生误差，用两次 $L^2$ 界及其余平均的一致有界性，误差至多 $O(R^{-1})$，包含 Riemann 和的误差。

按支撑半径把格点分成有限组格距大于 $2r$ 的颜色。给定一色补集，该色各中央自旋条件独立，得分条件均值为零且有界。条件 Hoeffding 界和各色之间的 Hölder 给每一固定线性组合的共同次高斯界，方差预算至多常数乘 $R^{-3}\sum_x |h(x/R)|^2$（多窗可取绝对值之和）。故可由紧支窗逼近 Schwartz 窗，其特征泛函在 Schwartz 空间的原点一致等度连续，按基础稿的核空间紧性判据得所述联合广义场收敛。任意有限组磁窗本身具有统一指数矩；(2) 因而识别与磁律独立的白场。以上只使用两点红外上界、条件中心化及原磁存在性，未使用四点径向谱。

## 两种原生得分的白强度均有正下界

$E_x=\tfrac12\sigma_x(1+\cosh(2\beta_c S))-\tfrac12\sinh(2\beta_c S)$，$S=\sum_{z\sim x}\sigma_z$。令 $u=\sinh(2\beta_c)>0$。它的最高 Walsh 次数为七，中央点及全部六邻的系数为 $u^6/2$。对 $D_x^i E_x$，两轴向邻点相等时系数 $D_x^i$ 为零，相反时这两点在 $S$ 中抵消。把上式的 $S$ 换成四横邻之和再乘 $D_x^i$，最高次数为六。中央点、四横邻与一只轴邻构成的两只星的系数分别是 $u^4/4$ 与 $-u^4/4$。这也从[原平移得分的展开](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)直接读出。七点星的中心唯一；每只六点星的中心是唯一具有五个星内最近邻的点，缺的那只轴邻唯一确定方向及符号。

对标量权 $h$ 或向量权 $h_i$ 的未归一得分和，选上述一类星作块，中心取充分稀的固定子格。各块之间无原相互作用边，且任何得分支撑至多碰一块。冻结全部块外自旋，块条件律独立；未归一得分和成为常数加各块函数之和。有限能量使每个固定块的条件律以统一正因子支配均匀符号律。由方差的最小二乘定义和均匀 Walsh 正交，该块函数的条件方差下界为常数乘**全块单项系数的平方**。在标量和中该系数恰为 $h(x/R)u^6/2$，在纯向量和中是 $\pm h_i(x/R)u^4/4$。这是因相应单项在其和中已达最高次数，冻结别的自旋不会产生同一个全块单项，且该星唯一识别中心和方向。对非零权支撑附近的各稀疏块求和，除 $R^3$，Riemann 和给正下界，只需所选 $h$ 或 $h_i$ 非零。最后由全自旋反号，标量和向量间的二次项为零。坐标反射消去向量之间的非对角元，立方旋转使三个对角元相等。这证明 (1) 中所列两点强度均为正。

## Ward 归一化和普通涨落的尺度

[精确标量接触](spectral-contact.md)用 $E_R(h)=(A_R/R^3)\sum h(x/R)E_x$；于是 $E_R/\sqrt{\chi_R}=Z_R^0$。它在原归一化对一磁窗的配对为 $R^{-3}\sum h(x/R)f(x/R)$；在归一白噪声尺度这个配对趋零。[平移条件分部积分](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)则用 $S_R(h)=R\sum_{x,i}h_i(x/R)D_x^i E_x$。其各固定磁阶的接触按原稿成立，普通涨落满足
$$
      R^{-5/2} S_R(h)\ \Longrightarrow\
      \mathcal N\!\left(0,\gamma_1\int |h|^2\right)
$$
并与同一切线磁场独立。两种原始得分各自的标准差因而精确按 $\sqrt{\chi_R}$ 与 $R^{5/2}$ 增长，固定非零窗的极限常数由 (1) 给出。对于[单个精度磁腿与三条外磁根](screened-four-point.md)，这个微观标量得分在分离支撑逐格配对为零，非高斯磁场的逆协方差线性腿在任意预订四盒中仍有非零三磁读数。(1) 定出得分最先出现的独立普通涨落；应力构造仍须保留 Ward 尺度的混合分布并控制同一局部张量的体项。
