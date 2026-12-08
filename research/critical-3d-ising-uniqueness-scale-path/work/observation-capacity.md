# 按逐点揭示的磁化率估计显微观测

取边长 $n=\lfloor Lr\rfloor$ 的原格立方 $U$、磁化归一化 $b=b_r$、$V=L^3$、$Y=b\sum_U\sigma_x$。在 $U$ 内施加每站 $tb$，盒外零场，写 $P_t$ 为真实倾斜，$h$ 在正半轴固定紧区间。沿 $r,L\to\infty$ 及 $r^3P_{\rm lat}(b)\le K$，记 $\chi_s=\sum_{|x|_\infty\le s}\langle\sigma_0\sigma_x\rangle_0$。对任意确定布局的 $k$ 枚格点 $S$，在全部允许奇偶点 $|y-E_hY|\le C_0\sqrt V$ 上有
$$
 \begin{aligned}
 k=o\!\left(\max\{V,n^3/\chi_n\}\right)
 &\ \Longrightarrow\
 \chi^2\bigl(\operatorname{Law}_0(\sigma_S\mid Y=y)\Vert
                  \operatorname{Law}_h(\sigma_S)\bigr)\to0,\\
 k\chi_n=o(r^3)
 &\ \Longrightarrow\
 d_{\rm TV}\bigl(\operatorname{Law}_0(\sigma_S\mid Y=y),
                  \operatorname{Law}_0(\sigma_S)\bigr)\to0.            \tag{1}
 \end{aligned}
$$
第二式与原**未施场**自旋串比较；各探针均可放在稀薄磁化源的内部。两式都允许在适当的原格轨道上读取远多于 $L^3$ 枚自旋。例如 $L=\log r$ 时，绝对红外界 $\chi_n\le C n^2$ 使第一式允许任意 $k=o(r\log r)$，第二式允许 $k=o(r/(\log r)^2)$。全组仍使用原奇偶格点条件。没有假设两种体相压力匹配。

## 给每个格点依次记下实际信息增量

固定任一揭示次序 $z_1,\ldots,z_k$；$\mathcal F_j$ 表示前 $j$ 份自旋，$D_j$ 是删去前 $j-1$ 个顶点的自由图。定义零场剩余图磁化率行
$$
 a_j=b\sum_{x\in U\cap D_j}
       \langle\sigma_x\sigma_{z_j}\rangle^{\rm f}_{D_j,0}.
$$
可在大自由图内起算再穷尽。设 $I_t=\operatorname{Var}_t(E_t[Y\mid\sigma_S])$。对任何 $0\le t\le h$，
$$
 I_t\le C\sum_{j=1}^k a_j\,\langle Y;\sigma_{z_j}\rangle_t,\qquad
 \int_0^h I_t\,dt\le C\sum_{j=1}^k a_j\langle\sigma_{z_j}\rangle_h.   \tag{2}
$$
常数在原模型上统一。给定 $\mathcal F_{j-1}$，揭示一枚二值自旋所得的预测方差增量恰为
$$
 E_t\!\left[\frac{\langle Y;\sigma_{z_j}\mid\mathcal F_{j-1}\rangle_t^2}
                  {\operatorname{Var}_t(\sigma_{z_j}\mid\mathcal F_{j-1})}\right].
$$
分母由原格有限能量有统一正下界，亦可先给定其余全部自旋再投影回来。分子中条件协方差非负，且不超过 $a_j$：给定记录后，余图为有任意实场的铁磁 Ising 图，DSS 截断二点上盖逐项适用。因两份条件均值在已读自旋上都是递增函数，边缘 FKG 及全协方差公式给 $E_t\langle Y;\sigma_{z_j}\mid\mathcal F_{j-1}\rangle_t\le\langle Y;\sigma_{z_j}\rangle_t$。逐步相加，再用 $\partial_t\langle\sigma_z\rangle_t=\langle Y;\sigma_z\rangle_t$ 及零场翻转对称性即可。[任意实场的格胞比较](bounded-field-cell.md)

立方平移、MMS 及固定倍径比较给 $a_j\le C b\chi_n$，包括在大盒外的 $z_j$：相距不超过 $2n$ 的格位移直接求和，更远的格点二点上界为 $C\chi_n/n^3$。真实均匀场上盖给 $0\le\langle\sigma_z\rangle_h\le C/(r^3b)$。GHS 磁化凹性则给 $h\langle Y;\sigma_z\rangle_h\le\langle\sigma_z\rangle_h$。合并得
$$
          I_h+\int_0^h I_t\,dt\le C k\chi_n/r^3 .                    \tag{3}
$$
有特殊布局时可直接用 (2) 或对次序取下确界。边缘似然的得分为 $E_t[Y\mid\sigma_S]-E_tY$，故沿磁源路径取平方根密度的 $L^2$ 长度，Cauchy–Schwarz 和 (3) 给 $\|\operatorname{Law}_h(\sigma_S)-\operatorname{Law}_0(\sigma_S)\|_{\rm TV}\le C\sqrt{k\chi_n/r^3}$。此前[带场电流逐点界](sparse-field-information.md)给另一条 $I_h\le C k$。把两者取小，便控制 (1) 中全部低频：以条件均值的有序包络估计实、虚部，有
$$
 \| E_h[e^{isY/\sqrt V}\mid\sigma_S]-E_he^{isY/\sqrt V}\|_2
       \le C |s|\sqrt{\,k\min(1,\chi_n/r^3)/V\,}.                   \tag{4}
$$

## 一枚 Fourier 小胞内可以已经读到许多点

当 $k\gg V$，在每枚有探针的小胞外寻找保留区会删光整盒。这里在含有探针的胞内继续作格点反演。

依[原格条件相位的三段估计](bounded-field-cell.md)，对单个频率 $\xi$ 在 $U$ 内取一批边长 $m$ 格步、彼此有隔层的胞 $D$，其数 $N_m\asymp n^3/m^3$，单胞磁化 $Y_D=b\sum_D\sigma_x$ 的方差尺度 $w^2=b^2m^3\chi_m$。固定低频范围取小的固定物理胞 $m\asymp c r$；中频选择使 $|\xi|w$ 落在小的固定正区间中的二幂胞。先只给定各胞之外的全部自旋 $\eta$。所引原格估计保证，除去概率至多 $C e^{-cL}$（中频 $Ce^{-cL|\xi|^{2/5}}$）的外部记录，有至少 $cN_m$ 枚胞的条件方差不小于 $c_1 w^2$。在任何进一步的实条件场下，胞内磁化的条件**中心**四阶矩均至多 $Cw^4$，由逐点 DSS 及实源插值。

写 $k_D=|S\cap D|$。在此固定 $\eta$ 下逐点揭示该胞内的已读点。每步的分母仍远离零，条件协方差确定地至多为 $C b\chi_m$。所以预测方差之和至多 $Ck_D b^2\chi_m^2$，即使 $\eta$ 对每个胞施加不同的混合符号边界场也适用。若 $k_D\chi_m/m^3\le c_2$，对一枚上述好胞，在该胞进一步的针值上取期望仍有
$$
 E_\eta\operatorname{Var}(Y_D\mid\eta,\sigma_{S\cap D})\ge c_1 w^2/2.
$$
只须舍去至多 $k\chi_m/(c_2m^3)$ 枚胞。利用 $\chi_m\le C\chi_r$，当 $k\chi_r/n^3$ 充分小时，余下的好胞仍有 $c' N_m$ 枚。对每一枚，取相同针值下的两份独立条件样本作差，余弦的四阶余项给
$$
 E_\eta\!\left[1-\left|E(e^{i\xi Y_D}\mid\eta,\sigma_{S\cap D})\right|\right]
              \ge c |\xi|^2w^2
$$
于 $|\xi|w$ 充分小时成立。不同胞在给定 $\eta$ 后彼此独立，胞内探针记录也独立。因此这些已对本胞针值作平均的相位模上界可以相乘。取外层期望及条件 Jensen，即给 $E_h|E_h(e^{i\xi Y}\mid\sigma_S)|$ 原有的三段上盖。格端从独立奇子格中去掉至多 $k$ 点，因为 $k\chi_r/n^3=o(1)$，还有 $\asymp n^3$ 枚。低频项为 $C(e^{-cV|\xi|^2}+e^{-cL})$，中频项 $C e^{-cL|\xi|^{2/5}}$，格端 $e^{-c n^3}$。同样的 $L^2$ 模界调整指数常数即可，因为相位模至多一。

具体当 $\chi_n\le r^3$ 时，由 (1) 第一式的假设得 $k\chi_n/n^3\to0$，故上述带针值反演可用；当 $\chi_n>r^3$ 时，假设给 $k=o(V)$，直接使用[只避开已读点的反演](sparse-field-information.md)。这两个情形可在同一列上交替。缩放频率 $s=\sqrt V\,\xi$ 上，(4) 使固定球内的相位差趋零，大球外由三段上盖给共同的积分尾。精确格点反演、Minkowski 及中心点密度下盖 $\sqrt V(2b)^{-1}P_h(Y=y)\ge c_{C_0}$ 给 (1) 第一式。由于 $k\chi_n/r^3\to0$ 蕴含 $k\chi_n/n^3\to0$，再用 (3) 后的总变差比较及三角不等式即得第二式。

## 连续观察区域和适应性查询

若观测格立方 $A$（边长 $a$ 格步）的全部自旋，$a=o(n)$，则在**任意**上述宽度且
$$
                  a^2=o\big(\max\{V,n^3/\chi_n\}\big)               \tag{5}
$$
时，(1) 第一式对 $\sigma_A$ 成立。将 $Y$ 分为 $A$ 里外，内磁化的方差由正场行和估计至多 $C a^3/r^3$。外磁化的条件均值只读 $A$ 的内侧格点边界，点数 $O(a^2)$。非负权、FKG 和同一行和估计使 (3) 第一项的证明对外磁化仍有效；逐点电流上盖亦允许权支撑取子集。高频在 $U\setminus A$ 的一枚固定比例保留立方中直接反演即可。(5) 特别覆盖 $a=o(\sqrt n)$ 的整个微观格盒，由绝对红外界 $\chi_n=O(n^2)$ 可见。若另有 $\chi_n=O(n^p)$、$p<2$，则 $a=o(n^{(3-p)/2})$ 亦可。一般的 $a=o(n)$ 在全部宽度上是否足够，仍待控制。

还有一个适应性版本不要求事先确定位置。给定初始独立随机数，第 $j$ 枚格点只依赖前 $j-1$ 份针值，查询上限 $k$，可记录全部位置、针值和停止时刻。若 $k=o(V)$ 且 $k(b\chi_n)^2=o(V)$，则 $(1)$ 第一式对整份查询历程仍成立。低频用给定每份历史后当前顶点确定、格点条件有限能量及 DSS 的 $C b\chi_n$ 行和上盖。可沿决策树逐步对 $\Re e^{i\xi Y}$ 和 $\Im e^{i\xi Y}$ 作鞅方差分解：在每个已定历史的铁磁条件律中，单次揭示的协方差绝对值至多 $|\xi|$ 乘 $Y$ 与当前自旋的条件协方差，由有序包络和 FKG 得到。故归一相位的方差至多 $Cs^2 k(b\chi_n)^2/V$，无须假设适应性历史本身具有关联性。远频先给定小胞外部，按实际历程观察。每一个固定叶事件只指定该条路径上的针值；给定叶和外部后，未触及的胞仍服从原条件核且彼此独立。任何叶至多触及 $k=o(N_m)$ 枚，故在原来有足够好胞的每一份外部上，都保留足够多的未查询好胞。格端同理，仍有共同可积尾，最后反演如前。此式不含决策树的叶数。
