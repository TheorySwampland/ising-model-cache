# 临界父窗中稀疏子胞的自然剂量

在三维最近邻临界无限自由态取边长 $R=Lr$ 的立方 $Q_R$，划成 $m=L^3$ 个边长 $r$ 的子胞 $C_i$。原磁源 $Y=S_{Q_R}/\sqrt{v_R}$、$X_i=S_{C_i}/\sqrt{v_r}$，各方差一。令
$$
 A=\frac{v_R}{m v_r}\asymp\frac{\chi_R}{\chi_r},\qquad
 H_{ij}=\mathbb E X_i X_j,\qquad c_i=\mathbb E YX_i,\qquad
 d_R=-\kappa_4(Y),\quad d_r=-\kappa_4(X_i).
$$
以下只在原态读取自旋、添加独立观测噪声，或在原自旋上用已指定的有限胞平方作真实重权。对一份确定的稀疏子胞集，以各子胞**自身方差**归一的观测已经解释父磁方差的固定份额，并携带父四点的固定份额。正平方重权后的父、子四阶响应均可在原临界父窗中以原四点精度计算。

## 选择自然剂量的子胞

取 $L$ 二幂。在子胞坐标按三个坐标各模 $q$ 着色，$q$ 亦取二幂，取 $q^3\asymp A/\epsilon$，其中 $0<\epsilon<\epsilon_0$ 为小的固定数，比较常数可预先选大。滑动红外给 $A\le CL^2$，故在充分大的 $L$ 有 $q\mid L$。每种颜色 $u$ 的点集 $I_u$ 均有 $m/q^3$ 枚子胞。写 $\rho=A/q^3\asymp\epsilon$。在 $A\to\infty$ 的窗口，其体积分数趋零。各颜色的选中协方差矩阵满足
$$
 H_{I_u}=I+E_u,\quad
 \|E_u\|_{\infty\to\infty}\le\epsilon,\qquad
 c_0\sqrt{A/m}\le c_i\le C_0\sqrt{A/m}.                            \tag{1}
$$
第二项由行和 $H\mathbf1\asymp A\mathbf1$ 得到：任一微站朝父窗内部有一个半径可比于 $R$ 的正交象限。第一项须对每枚选中胞都成立。在距离第 $k$ 个颜色格壳的至多 $Ck^2$ 枚胞，每个协方差由 $C(r^3/\chi_r)G(\lfloor cqkr\rfloor e_1)$ 上盖。MMS 轴比较反向用在半径 $cqkr$ 的体壳：由单调性，将 $k^2 G(\lfloor cqkr\rfloor e_1)$ 与半径可比于 $qkr$、厚度可比于 $qr$ 的内侧球壳磁质量比较后，全部 $k$ 求和得到 $C\chi_R/(qr)^3$。可用互不相交的内侧径向区间 $[c'(k-1/2)qr,c'kqr]$，其中 $c'$ 足够小，使其 $\ell^1$ 距离均不超过所比的轴距。于是非对角行和至多 $C A/q^3$，选择 $q$ 的常数即得 (1)。[MMS 与滑动红外](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 原态自身的二点与四点

在单一颜色上观察 $Z_i=X_i+\sqrt{\tau}\,\xi_i$，$\xi_i$ 为独立标准正态，固定 $\tau\ge0$。父磁化的最佳线性预测为 $P_u=\sum_{i\in I_u}a_iZ_i$，$a=(H_{I_u}+\tau I)^{-1}c$。取 $\epsilon$ 小于仅取决于 (1) 两侧常数的阈值，Neumann 级数给 $a_i=(c_i/(1+\tau))(1+O(\epsilon/(1+\tau)))>0$。原态的精确投影量满足
$$
        \operatorname{Var}P_u=c^\top(H_{I_u}+\tau I)^{-1}c
                      \asymp\frac{\rho}{1+\tau}.                    \tag{2}
$$
因此给定这些真实读数后的平均条件方差至多 $1-c\rho/(1+\tau)$。取 $\tau=0$ 就只观察原格的子胞磁化，无任何测度改动。

记 $T=-U_4$ 为未扰动的真实负四点，$W_u=\sum_{i\in I_u}c_i X_i$。系数逐项有 $q^{-3}\sum_u W_u\asymp \rho Y$，由 (1) 及 $Y=(mA)^{-1/2}\sum_iX_i$ 可见。因此存在一份确定颜色 $u$，随 $r,R$ 选择，使
$$
 T(Y^3,W_u)\ge c\rho d_R,\qquad
 T(Y^3,P_u)\ge\frac{c\rho d_R}{1+\tau},\qquad
 \frac{-\kappa_4(P_u)}{(\operatorname{Var}P_u)^2}
              \ge \frac{c'\rho^2}{(1+\tau)^2} d_R .                 \tag{3}
$$
任选颜色均满足 (2)。第一式按颜色平均使用零场 $T$ 逐项非负。固定位形后，独立 Gaussian 噪声在四阶累积量中消失，$a_i$ 的正下盖给第二式。对 $P_u$ 的自旋部分应用[四槽 Hölder 界](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)，$T(Y^3,P_u)^4\le d_R^3[-\kappa_4(P_u)]$，再代 (2) 得最后一式。

## 对同一颜色施加真实单层子剂量

给上一节的颜色 $I=I_u$ 加入 $t\sum_{i\in I}X_i^2/2$ 到单层原格作用，取固定充分小 $t>0$，例如在 (1) 的常数固定后取下述传播半径的一半。每个选中子胞的固有剂量都是 $t$。新增相互作用逐项铁磁，支撑限于父窗。用下标 $t$ 记此原自旋重权。写 $s=t/(1-t)$。若 $d_R\to0$ 且 $L\to\infty$ 足够慢，则有
$$
 \begin{aligned}
 \operatorname{Var}_t Y&\ge1+c t\rho-o(1),\\
 -\kappa_{4,t}(Y)&\ge (1+c s\rho)d_R
                    +c s^4\rho\,\frac A m\,d_r-o(d_R),\\
 -\kappa_{4,t}(X_i)&=(1-t)^{-4}d_r+O_t(\epsilon)d_r+o(d_r)
                         \qquad(i\in I).                              \tag{4}
 \end{aligned}
$$
这些是实际单层态的二点和四点。正重权是一个可在原态有限维磁化上精确重加权的试验；(4) 的第二式按原父方差规范，尚须另控制扰动后的方差才可作为其 Binder 比。

证明如下。把 $Y,X_i$ 亦视为微观源，写 $K=\sum_{i\in I} X_i\otimes X_i$（这里的 $X_i$ 指源系数），$F=Y+W_u$，$G$ 为原未扰二点。由 (1)
$$
 KG F\le\Gamma F,\quad \Gamma\le2+C\epsilon,\qquad
 K\le_{\rm ent} B F\otimes F,\quad B\le C m/A,\qquad
 F\le_{\rm ent}(1+CA)Y.
$$
特别 $d_F=T(F^4)\le(1+CA)^4d_R$，且 $\operatorname{Var}F$ 一致有界。令 $P_t=(I-tKG)^{-1}$，取 $t\Gamma$ 低于一枚固定的小于一的常数。在单层用[四槽正传播 (6)](translation-invariant-block-source.md)的同一方程，得到逐项非负的上解误差
$$
 \begin{aligned}
  [GP_t-G_t](F^2)&\le C_t B d_F,\\
  [T(P_t\,\cdot,\ldots,P_t\,\cdot)-T_t](F^4)
            &\le C_t(Bd_F^{3/2}+B^2d_F^2)=:\eta .
 \end{aligned}                                                        \tag{5}
$$
为见单层的改动，$\partial_tG_t=G_tKG_t-\tfrac12T_t\star K$，$\partial_tT_t$ 的四个传播腿之外是 $-\tfrac12U_{6,t}\star K$。$\star K$ 收缩最后两个磁槽。与双层不同，在 $t=0$ 收缩项可以非零。直接使用 $T_t(F^4)\le C_t d_F$、$U_{6,t}(F^6)\le C_t(d_F^{3/2}+B d_F^2)$ 上盖各收缩。前式由 $P_tF\le F/(1-t\Gamma)$，后式由正六阶微分、$3+3$ 项的 $K\le B F\otimes F$ 及原李–杨界给出。两腿误差的积分至多 $C_t B d_F$；$KE_GF\le BF E_G(F^2)$，再对四腿误差积分即得 (5)。这也解释了为何 (5) 无须对实际有号的取向逐份估计。

未加额外收缩的真空传播显式为
$$
 P_tY=Y+t\sum_{i\in I}[(I-tH_I)^{-1}c]_i X_i
                       \ge_{\rm ent}Y+sW_u .
$$
因此四点上解的正展开至少含 $d_R+4sT(Y^3,W_u)+s^4\sum_{i\in I}c_i^4 d_r$，其中最后一项与 $s^4\rho (A/m)d_r$ 可比。二点上解也至少含 $1+t\sum c_i^2$。对子胞，$P_tX_i$ 在这些子胞上的系数向量是 $(I-tH_I)^{-1}e_i=(1-t)^{-1}e_i+O_t(\epsilon)$，误差在一范数中；四槽 Hölder 对任意四枚子胞给上盖 $d_r$。原尺度间有
$$
        d_R\le(m/A)^2 d_r,\qquad d_r\le(mA)^2 d_R,
$$
分别由 $Y$ 的正子胞分解、$X_i\le\sqrt{mA}\,Y$ 得到。故 $(m/A)^2\eta=o(d_r)$ 也可在同一慢列支付，所需的 $c_i^{-4}$ 仅为 $O((m/A)^2)$。具体可取 $L\le d_R^{-1/100}$ 且 $L\to\infty$，用 $A\le C L^2$、$m=L^3$ 可见所有 (5) 的误差在 (4) 所列精度内消失。

单一稳定层间试验的颜色容量在幂次上已达上限。对任意子胞集 $I$，原协方差的 Schur 补给 $H_I\succeq cc^\top$。故若 $\|H_I\|\le C$，则 $|I|\le C'm/A$。另给选中胞各配一份独立、方差归一的辅助副本时，耦合后的线性传播矩阵的非零谱半径为 $\sqrt{\rho(H_I)}$；要施加同一固定的自然剂量并保持传播有界，仍须 $|I|=O_t(m/A)$。使用正相关且方差一的辅助层只会增大该非负矩阵乘积的 Perron 半径。式 (4) 因而留下约 $A$ 份颜色的合并费用。

## 将所有子胞的四腿份额汇总到原态

记 $D_i(t)$ 为单独加 $tX_i^2/2$ 时父磁化 $Y$ 的真实负四阶，按原父方差规范。取一枚充分小的固定 $b>0$，令 $s_j=jb,\ t_j=s_j/(1+s_j)$，$j=0,\ldots,4$。取第四前差权 $w_j=(-1)^{4-j}\binom4j/(4!b^4)$。令
$$
 \mathcal J=\sum_{i=1}^m\sum_{j=0}^4 w_j D_i(t_j),\qquad
 S_*=\sum_i c_i^4 d_r\asymp (A^2/m)d_r .
$$
在下述同一组尺度上有
$$
          |\mathcal J-S_*|=o(d_R),\qquad
          |\mathcal J-S_*|=o(S_*).                                   \tag{6}
$$
单胞秩一核的传播恰为 $P_tY=Y+s c_i X_i$。所以 $D_i(t_j)$ 与 $T((Y+s_j c_i X_i)^4)$ 仅差 (5) 的单胞误差，且上界对 $i,j$ 一致。四次多项式的第四前差只保留 $c_i^4 d_r$。每份 $D_i$ 都可直接用原最近邻态读取：置 $M_{ij}=e^{t_j X_i^2/2}/\mathbb E e^{t_j X_i^2/2}$，则
$$
 D_i(t_j)-d_R
      =-\operatorname{Cov}(\operatorname{He}_4(Y),M_{ij})
                           +3\operatorname{Cov}(Y^2,M_{ij})^2 .
$$
从而 (6) 不要求各子胞的正重权同时出现，也没有在不同扰动态之间比较截断关联。这里 $\operatorname{He}_n$ 为概率论 Hermite 多项式。

甚至可用**一个未扰动的局部八次观测总和**在同一父窗读出 $S_*$：
$$
 -\operatorname{Cov}\!\left(\operatorname{He}_4(Y),
                      \sum_{i=1}^m\operatorname{He}_8(X_i)\right)
                   =1680 S_*+\operatorname{err},
            \qquad |\operatorname{err}|=o(d_R),\quad
                   |\operatorname{err}|=o(S_*).                     \tag{7}
$$
这是原模型的联合矩恒等式加定量余项。写 $\Delta=\max(d_R,d_r)$，固定总阶 $2j\le12$ 的任一混合累积量满足 $|U_{2j}(Y^k,X_i^{2j-k})|\le C_j\Delta^{j/2}$（$j\ge2$）。因为有正幅度符号，可先用 $Y+X_i$ 的同阶累积量上盖，再由四槽 Hölder 和 Lee–Yang 零点上盖。用两个变量 $v,w$ 的形式生成函数
$$
 \mathbb E e^{vY-v^2/2+wX_i-w^2/2}
     =\exp\left(c_i v w-\tfrac1{24}T((vY+wX_i)^4)
                        +\sum_{j\ge3}\frac{U_{2j}((vY+wX_i)^{2j})}{(2j)!}\right)
$$
读取 $v^4w^8$，只须至十二阶。在一阶四点项中只能选 $-d_r w^4/24$ 和 $(c_i v w)^4/4!$。其余都至少含一枚六阶或两枚四阶。乘以 $4!8!$ 得 $-1680 c_i^4 d_r+O(\Delta^{3/2})$；独立的两个均值乘积也在此余项内。对 $i$ 求和即得 (7)。这直接给出了原场中此前需要 $A$ 种稀疏颜色才能凑齐的未归一四腿量。它同时说明，若要由此得到 $d_R\gtrsim(A^2/m)d_r$，需要给 (7) 左侧一枚 $O(d_R)$ 的独立上盖。

**同列误差与选尺度。** 给定一条二幂父列 $R\to\infty$、$d_R\to0$，令 $L$ 取不超过 $\min(R^{1/100},d_R^{-1/200})$ 的最大二幂，$r=R/L$，$m=L^3$。于是 $r\to\infty$，$1\le A\le CL^2$；无需对子列外的 $d_r$ 另作假设。若 $d_R$ 为全尺度趋零，这个选择也可以处处作。由前述两个尺度间的界，$\Delta\le C(mA)^2d_R$ 且 $S_*\ge c A^4 m^{-3}d_R\ge c m^{-3}d_R$。(7) 的总绝对余项至多 $C m(mA)^3d_R^{3/2}$，相对于 $d_R$ 是 $O(L^{18}\sqrt{d_R})$，相对于 $S_*$ 是 $O(L^{27}\sqrt{d_R})$。(6) 的误差至多 $C_bm\eta$，其中 $\eta\le C_b[mA^5d_R^{3/2}+m^2A^6d_R^2]$；再乘 $m^3/d_R$ 仍趋零。这样两个 little-$o$ 是同一批实际立方和同一全体子胞上的两个同时结论。其它界中需 $A\to\infty$ 的仅是「所选颜色体积分数趋零」的表述。

## 对补偿响应作独立上盖

用真实单胞 $L^2$ 内积，将 $\operatorname{He}_8(X_i)$ 的中心化读数正交投影到 $\operatorname{He}_4(X_i)$ 的中心化读数，其系数为
$$
 \lambda_r=\frac{\operatorname{Cov}(\operatorname{He}_8(X_i),
                                     \operatorname{He}_4(X_i))}
                  {\operatorname{Var}\operatorname{He}_4(X_i)}
                  =-70d_r+O(d_r^{3/2}).
$$
分子用 (7) 单胞 $Y=X_i$，分母为 $24+O(d_r)$。同一矩展开给 $\operatorname{Cov}(\operatorname{He}_4(Y),\operatorname{He}_4(X_i))=24c_i^4+O(\Delta)$。故对投影残差 $B_i^\perp$，逐胞再求绝对值仍有
$$
 \sum_i|\operatorname{Cov}(\operatorname{He}_4(Y),B_i^\perp)|
           \le C m\Delta^{3/2}=o(d_R),\qquad
 \sum_i|\operatorname{Cov}(\operatorname{He}_4(Y),B_i^\perp)|=o(S_*).
                                                                         \tag{8}
$$
这支付了全部真正与子胞四次读数正交的局部余项。

相应四次读数的**子胞平方部分**也有独立的 $o(d_R)$ 上盖。对任意 $i$，在原格加 $tX_i^2/2$ 于零剂量取导，精确有
$$
 0\le-\operatorname{Cov}(\operatorname{He}_4(Y),X_i^2)
       =8c_i T(Y^3,X_i)-U_6(Y^4,X_i^2)
       \le8c_iT(Y^3,X_i).
$$
首个符号来自每条真铁磁键的 Ursell 耦合单调性，末个符号来自六点 Ursell 非负。又 $\sum_i c_i X_i\le CA Y$，故上述绝对协方差之和至多 $CA d_R$。真实单胞将中心 $\operatorname{He}_4(X_i)$ 投影到 $X_i^2-1$ 的系数是 $\gamma_r=[U_6(X_i^6)-8d_r]/(2-d_r)=O(d_r)$。因此
$$
 |\lambda_r\gamma_r|\sum_i
      |\operatorname{Cov}(\operatorname{He}_4(Y),X_i^2)|
                \le C A d_r^2 d_R=o(d_R),\qquad \text{亦为 }o(S_*).
                                                                         \tag{9}
$$
最后两式使用同一慢列与前述尺度间界。置 $P_{4,i}=\operatorname{He}_4(X_i)-\mathbb E\operatorname{He}_4(X_i)-\gamma_r(X_i^2-1)$。余下对 (7) 有贡献的全是 $\lambda_r\sum_iP_{4,i}$；其与父四次读数的相关包含 $\lambda_r 24\sum_i c_i^4$。这部分在无相互作用 Gaussian 比较中的四次对四次协方差本来就有 $24c_i^4$，实际单胞投影系数 $\lambda_r$ 把它带回原四点量级。

在有宏观跨腿下盖的[真实增长窗](shell-thermal-response.md)还可排除局部函数内部的一切条件噪声。将父磁探针和子胞区域分别放在物理距离 $\asymp R$ 的两枚等大平移立方中，两立方边长取记录尺度的一个固定小比例。跨窗的每枚微观磁腿至少为该尺度的 $c\chi_R/R^3$，其上盖为相同量级；两磁方差及 $d_R$ 仍使用所选立方自身的规范。因此 $c_i\asymp\sqrt{A/m}$，(7)–(9) 与同列误差继续成立。(9) 的求和上盖在此用 $T(Y^3,Y')\le d_R$，其中 $Y'$ 是对侧同形父窗。最近邻 Markov 性给精确的
$$
 \operatorname{Cov}(\operatorname{He}_4(Y),P_{4,i})
  =\operatorname{Cov}\!\left(\operatorname{He}_4(Y),
       \mathbb E[P_{4,i}\mid \sigma|_{\partial^+ C_i}]\right).         \tag{10}
$$
所以在这些窗口上，待上盖的是原真实边界传出的、与子胞常数和平方都正交的四次投影。式 (8)–(10) 已将高阶残差、子胞平方投影和给定真实边界后的内部噪声排除；尚未得到该边界四次投影总贡献的 $O(d_R)$ 上盖。
