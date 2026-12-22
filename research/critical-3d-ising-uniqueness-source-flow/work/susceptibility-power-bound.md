# 原临界平方泡的相对尺度幂界

在精确临界、零场、三维最近邻各向同性 Ising 无限自由态，设 $G(x)=\langle\sigma_0\sigma_x\rangle$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$\chi_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$。采用下述仓内反泡下界及磁场切线刚性，可推出存在模型常数 $\eta_0>0,C<\infty$，对所有实数 $s\ge R\ge1$ 有

$$
 \frac{B_s}{B_R}\le C(s/R)^{1-2\eta_0},\qquad
 \chi_s\le C s^{3/2}(s/R)^{1/2-\eta_0}\sqrt{B_R}.                 \tag{1}
$$

取 $R=1$ 得 $\chi_s\le C s^{2-\eta_0}$ 及 $G(x)\le C(1+|x|_\infty)^{-1-\eta_0}$。若通常的异常维指数存在，则 $\eta\ge\eta_0$。本推导没有预设幂律、全高斯或统一的易感率增长，也不需要拟合 $\eta_0$。

## 输入与证明状态

对题面固定的非零非负光滑紧支窗 $\psi$，以其方差归一的块磁化定义 $d_R=3-\mathbb E X_{1/R}(\psi)^4$。反泡稿先在有限自由铁磁图上，对任意非负磁源 $f$ 及站权 $a$ 得到 $-\kappa_4(\sum f_x\sigma_x)\ge(\sum_x a_x(Gf)_x^2)^2/(9\sum_{x,y}a_xa_yG_{xy}^2)$。耗尽宿主并在窗内正平台选择 $a$，其式 (2) 给

$$
                       d_R\ge c_\psi\frac{\chi_R^2}{R^3 B_R}.       \tag{2}
$$

这一步使用原模型权重。原稿在共同访问点交换可辨电流单位，按首次命中对侧两条路径的时刻保留一条本色磁路，再用删簇配分比的条件 Jensen 将增广簇的命中概率付给原有源两色并图的四端接通。后者等于 $d_R/2$。此处采用该研究稿的结论，其有限图枚举可核对归一。Fernández–Fröhlich–Sokal §14.1.6 (14.76) 提出相应的体积积分猜想。本文的推导并不构成对原稿全链的独立复核。[原反泡不等式 (1)–(2) 与证明](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [原书 §14.1.6](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=328)

另用原模型场的子列紧性、固定测试矩收敛、任一尺度切线协方差的径向 Stieltjes 表示，以及纯无质量 Coulomb 协方差在此切线类内强制高斯的结论。后一个输入使用反射正性、分离点解析性、四点交叉配对上盖及消去对角接触的原磁矩控制。此处只需它给出固定光滑窗的 $d_R\to0$。[径向轴谱选择及出处](relative-momentum-profile.md) · [原模型 Coulomb 切线的刚性，式 (30)–(33)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)

## 格块二倍比及其等号

令 $R_j=2^j$，$h_j=\operatorname{Var}(R_j^{-3}\sum_{z\in[0,R_j)^3}\sigma_z)$，$A_j=2^{3j/2}h_j$。由立方自重叠核 $w(u)=\prod_{\ell=1}^3(1-|u_\ell|)_+$，
$h_j=R_j^{-3}\sum_z G(z)w(z/R_j)\asymp R_j^{-3}\chi_{R_j}$。这里 $w$ 在半径 $1/2$ 的内立方上有正下界。MMS 轴值单调给 $\chi_{2r}\le C\chi_r$，方法是在外壳用轴值 $G(\lfloor r\rfloor e_1)$ 上盖，并在内接 $\ell^1$ 球按同一轴值作下盖。故 $A_j\asymp2^{-3j/2}\chi_{R_j}$。

沿任一趋于无穷的二幂子列取协方差切线 $K$，以 $h_j$ 规范使 $\int w\,dK=1$。$w(u)$、$w(u/2)$ 连续紧支，故二倍比极限准确等于
$$
   \lim\frac{h_{j+1}}{h_j}
       =\frac{2^{-3}\int w(u/2)\,K(du)}{\int w(u)\,K(du)}.
$$
每个磁核是接触项 $b\delta_0$ 与正混合 $Y_m(u)\,du=e^{-m|u|}(4\pi|u|)^{-1}\,du$ 之和，允许 $m=0$。接触成分的二倍比为 $1/8$。质量 $m$ 成分在分子变元换成 $u=2v$ 后得到 $\int w(v)e^{-2m|v|}/(8\pi|v|)\,dv$，至多为分母的一半，当且仅当 $m=0$ 取等。混合取等遂强制 $K=cY_0\,du,\ c>0$。由紧性、上述刚性和四矩传递，
$$
  \limsup_{j\to\infty} A_{j+1}/A_j\le\sqrt2,\qquad
  A_{j+1}/A_j\to\sqrt2\ \text{的任一子列上均有 } d_{R_j}\to0 .       \tag{3}
$$
立方只用来测协方差二倍比，反泡界和四矩极限始终使用同一光滑窗 $\psi$。

## 各壳平方和与块量的比较

设 $P_j^2=\sum_{i=0}^{j}A_i^2$。取 $\mathcal S_0=Q_1$，$\mathcal S_i=Q_{2^i}\setminus Q_{2^{i-1}}$ 于 $i\ge1$，并记 $E_i=\sum_{\mathcal S_i}G^2$。由壳内 Cauchy–Schwarz，
$$
 A_i\le C 2^{-3i/2}\chi_{2^i}
 \le C\sum_{k=0}^i 2^{-3(i-k)/2}\sqrt{E_k}.
$$
在 $0,\ldots,j$ 之外将输入 $\sqrt{E_k}$ 延为零，以可和核 $2^{-3n/2}\mathbf1_{n\ge0}$ 用离散 Young 不等式，得 $P_j^2\le C\sum_{k\le j}E_k=C B_{2^j}$。反之，对 $i\ge1$，MMS 给 $\sup_{\mathcal S_i}G\le G(2^{i-1}e_1)$。半径 $2^{i-1}$ 的 $\ell^1$ 球内逐点至少为此轴值，故其至多为 $C2^{-3i}\chi_{2^i}$。于是 $E_i\le C2^{-3i}\chi_{2^i}^2\le C A_i^2$。有限的首壳可并入常数。由 (2) 同时得到
$$
         P_j^2\asymp B_{2^j},\qquad d_{R_j}\ge c\, A_j^2/P_j^2 .    \tag{4}
$$

## 累积块量的逐步严格幂界

写 $r_i=(A_{i+1}/A_i)^2,\ L_j=P_{j+1}^2/P_j^2$。若 $P_j$ 有限收敛，则 $L_j\to1$。其余情况下 $P_j\to\infty$。准确换指标给
$$
 L_j=1+\frac{A_{j+1}^2}{P_j^2}
     =\frac{A_0^2}{P_j^2}+\sum_{i=0}^{j}\frac{A_i^2}{P_j^2}\,r_i . \tag{5}
$$
由 (3)，$\limsup_i r_i\le2$。在第二式先去掉任意固定数目的早项，再把尾项上盖降至 $2$，即得 $\limsup_j L_j\le2$。

假设有子列 $L_j\to2$。第一式给 $A_{j+1}^2/P_j^2\to1$，且 $r_j\le2+o(1)$，故 $w_j=A_j^2/P_j^2\ge1/2-o(1)$。给定 $\epsilon>0$，可取固定 $I$ 使 $r_i\le2+\epsilon$ 于 $i\ge I$。第二式把 $i=j$ 单列后给 $L_j\le(1-w_j)(2+\epsilon)+w_j r_j+o(1)$，其中 $o(1)$ 只来自固定首段。令 $\epsilon\downarrow0$，得 $r_j\to2$。于是 (3) 给 $d_{R_j}\to0$，而 (4) 给 $d_{R_j}\ge c\,w_j\ge c/3$ 于充分大的该列，矛盾。故存在固定 $1<q<2$ 与 $J$ 使
$$
                           P_{j+1}^2\le qP_j^2\quad (j\ge J).       \tag{6}
$$

选 $2^a\le R<2^{a+1}$，$2^{b-1}<s\le2^b$。迭代 (6)，将至多 $J$ 个早期比值吸入同一常数，并用 (4) 及泡量的单调性，得到 $B_s/B_R\le Cq^{b-a}\le C'(s/R)^{\log_2q}$。取 $\eta_0=(1-\log_2q)/2>0$。最后 $\chi_s\le |Q_s|^{1/2}\sqrt{B_s}$ 给 (1) 的第二式。MMS 的同轴上下壳比较也给 $G(x)\le C\chi_r/r^3$，$r=|x|_\infty\ge1$，从而推出所述点态幂界。严格的逐步比率属于 $P_j^2$；将它转回原泡保留 (1) 中与首、末半径均无关的常数。

## 与归一化场有关的两个尺度

令 $\Xi_R=R^3B_R/\chi_R^2$。由 (1) 及定义，任意 $s\ge R\ge1$ 有
$$
 \frac{\chi_s}{\chi_R}\le C(s/R)^{2-\eta_0}\sqrt{\Xi_R/\Xi_s}.
 \tag{7}
$$
$\Xi_R$ 可随起始半径变大，故绝对异常幂与全部相对磁化率比之间仍有区别。更具体地，若有 $n_i\to\infty$ 和二幂起点 $2^{j_i}$，使 $\log_2(\chi_{2^{j_i+n_i}}/\chi_{2^{j_i}})=(2-o(1))n_i$，则
$$
 \log_2\big(\Xi_{2^{j_i}}/\Xi_{2^{j_i+n_i}}\big)=n_i+o(n_i).
 \tag{8}
$$
事实上置 $a_j=\log_2(\chi_{2^{j+1}}/\chi_{2^j})$、$b_j=\log_2(B_{2^{j+1}}/B_{2^j})$。每个晚尺度极限满足 $a\le2$，只有纯库仑时取等，因为对立方盒积分每个正质量 Yukawa 核在二倍时增长严格小于四，接触项保持常数。故饱和时程上，$a_j$ 依比例趋近二，所对应场律依比例趋近无质量高斯场。MMS 及 (2) 给 $0\le b_j\le C \Xi_{2^j}^{-1}\le C' d_{2^j}$，饱和时程上 $b_j$ 的平均趋零。对准确等式 $\log_2(\Xi_{2^j}/\Xi_{2^{j+1}})=2a_j-3-b_j$ 求和即得 (8)。这指出若原模型出现任意长的近库仑相对增长，进入该时段时必须有多大的平方泡储量。由[轴动量与磁化率的原格比较](relative-momentum-profile.md)还得到真正的全角界 $\widehat G(k)\le C |k|^{-2+\eta_0}$ 于 $0<|k|\le1$。固定窗归一后，是否会出现上述近饱和时段仍未判定。
