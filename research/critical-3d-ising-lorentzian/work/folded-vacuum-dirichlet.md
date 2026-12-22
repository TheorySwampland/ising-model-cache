# 同一折叠真空穿孔域中的原磁腿与 Dirichlet 游走

设 $H=\{(j,z):j\ge1,\ z\in\mathbb Z^2\}$，$\theta(j,z)=(-j,z)$。在关于 $j=0$ 对称的原三维最近邻 Ising 有限自由盒中，取**一份**无源整数电流，将镜面两边的边及重数折到正半盒。令 $B$ 为经折叠边与镜面相通的所有正半盒顶点，$L=H\setminus B$ 限制到该盒。$G_L$ 是 $L$ 上同一 $\beta_c$、自由边界的原 Ising 二点，有端点被删时取零。记原全格二点为 $G$，

$$
 D(v,w)=G(v-w)-G(v-\theta w),\qquad p_v=G(v-\theta v).
$$

下文的 $B$ 可取上述随机点集在盒穷尽时的任一局部弱极限。所有期望等式先在有限盒逐项成立；在那里 $G(v-w)$ 等写法指同盒的相应二点。固定孔集后，原 Ising 和游走始终使用**同一**剩余格图 $L$。[Duminil-Copin–Panis，反射电流换源引理 2.3](https://arxiv.org/html/2404.05700v2#S2.SS2)

## 揭示附着到镜面的全部分量

对不同 $v,w\in H$ 有

$$
 \begin{aligned}
 P(v\in B)&=p_v, & E_B G_L(v,w)&=D(v,w),\\
 P(v,w\in B)&=\langle\sigma_v\sigma_{\theta v}\sigma_w\sigma_{\theta w}\rangle
                    -E_B G_L(v,w)^2. && \tag{1}
 \end{aligned}
$$

第一项是反射换源。为证第二项，将 $vw$ 源电流按折叠源分量是否碰镜面分开。碰到时可将 $w$ 换至 $\theta w$；反向的异侧两源必碰镜面。对未碰的记录，逐一固定一切附着镜面的完整记录，包括所有镜面边，余图中的两种颜色分别为 $vw$ 源与无源。除去同一披露在真空律下的权，即得到 $G_L(v,w)$。

对第三项，固定折叠后的边重数和镜面边。每一分量内保留颜色分配数。给一枚镜像对 $v,\theta v$ 加源，要在相反颜色之间交换一条止于镜面的路径，或在同一未附着分量中与另一枚被标记的镜像对配平。因此给 $v,\theta v,w,\theta w$ 同时加源的可行事件由两种互斥情形组成：$v,w$ 都在 $B$；两者属于同一个未附着分量。可行时沿所选路径换色，半边标签的分配数与无源时相等。无源分配总可行，因为总折叠重数在镜面外为偶。在第二种情形，给定完整镜面记录后，余下恰为 $L$ 中两份独立无源电流，同分量的概率是 $G_L(v,w)^2$。这证明 (1)。由 Jensen 和 Lebowitz，特别得到如下两访上盖，其中没有 $G(v-w)^2$ 的近对角项：

$$
  \operatorname{Cov}({\bf1}_{v\in B},{\bf1}_{w\in B})
                 \le 2G(v-w)G(v-\theta w). \tag{2}
$$

具体地，四点的三个配对是 $p_vp_w+G(v-w)^2+G(v-\theta w)^2$，而需扣去的均方至少为 $[G(v-w)-G(v-\theta w)]^2$。

还存在整个差场的同律表示。给定 $B$，在 $L$ 取两份独立原自由自旋 $s^1,s^2$，均在 $B$ 上延为零。则

$$
 \left(\frac{\sigma_v-\sigma_{\theta v}}{\sqrt2}\right)_{v\in H}
 \ \stackrel{\rm law}=
 \left(\frac{s^1_v-s^2_v}{\sqrt2}\right)_{v\in H}. \tag{3}
$$

在有限盒中展开任何带重复标签的单项式，把每个差的两项作为带符号位置选择。若折叠后的源记录有任一标记属于附着分量，取其中第一枚，在它至镜面的路径上换色并反转其位置选择。权相同而符号相反。其余记录的附着分量带真空权，剩下所有标记按原展开进入 $L$ 中两份独立自旋。故每个矩都等于 (3) 右侧，有限值域给同律。

固定若干顶点时，任意删点域的自由自旋相关都可用大固定盒与该域的交集一致逼近。将远边界夹在正、负边界之间，单点分歧由完整格临界正边界磁化趋零控制。有限组自旋作联合耦合。因此这些自由相关是孔集局部乘积拓扑中的连续函数。先固定端点传至任一 $B$ 的局部弱极限，(1)–(3) 都保留。此处无须假设无穷电流中的非局部接通事件本身对弱收敛连续。[原临界唯一性与有限远边界影响](plane-flip-response.md)

## 原游走沿高度的累积损失

以下假设 $A_c>0$，因此 $G(v)\asymp(1+|v|)^{-1}$。任何从高度一到高度 $n$ 的确定性有限最近邻路径 $\Gamma$，有

$$
             P_B(B\cap\Gamma=\varnothing)
                         \le C/[1+\log\log(3+n)]. \tag{4}
$$

在 $\Gamma$ 上每个高度 $i\le n$ 选一点 $z_i$，取 $X=\sum_i{\bf1}_{z_i\in B}/\log(2+i)$。由 (1)，$EX\asymp1+\log\log(3+n)$；(2) 将其配对协方差上盖于 $C/[(1+|j-i|)(i+j)]$。在 $i\le j<2i$ 处一行的加权和至多 $C/[i\log(2+i)]$。在 $j\ge2i$ 处，两点协方差至多 $C/j^2$，按较大的 $j$ 求和得相同总预算。对角方差至多 $EX$，故 $\operatorname{Var}X\le C EX$。Chebyshev 给 (4)，与路径的水平坐标及长度无关。

记 $K_L$ 为每步以 $1/6$ 沿原六个方向走、离开 $L$ 即杀死的简单随机游走 Green 函数。令 $v=(1,0)$。在没有 $B$ 时，$\sum_z K_H(v,(n,z))=6$，由一维懒惰高度链在零点杀死的 Green 函数得到。逐条固定形状的游走路径应用 (4) 并按其原权相加，有

$$
 E_B\sum_z K_L(v,(n,z))\le C/[1+\log\log(3+n)],\qquad
 E_B\sum_z G_L(v,(n,z))=F_n\longrightarrow4\pi A_c>0. \tag{5}
$$

对 Ising 项，用 (1)、非负求和及原层差公式。于是正振幅分支甚至排除对这一根、这一层、平均后的统一常数比较 $E\sum G_L\le C E\sum K_L$。[同一 $F_n$ 的极限](rotation-spectral-reserve.md)

两端同在高度一并水平相隔 $r$ 时，仍可排除点态平均比较。令 $h=\lfloor r^{1/4}\rfloor$。路径若曾到高度 $h$，先用 (4)。若始终在高度 $h$ 以下，按横向最大范数的 $cr$ 个半径各选一点，命中数期望至少 $cr/h$。两访协方差由 (2) 上盖为 $C(1+|i-j|)^{-2}$，故方差至多 $Cr$。此类路径的避让率至多 $C h^2/r$。因此平均 $K_L(v,(1,z))\le C K_H(v,(1,z))/[1+\log\log(3+|z|)]$。原简单游走的反射与格 Green 近轴二阶差给 $K_H(v,(1,z))=O((1+|z|)^{-3})$，而 $|z|^3 E_B G_L(v,(1,z))\to 2A_c$。[原 Ising 的固定层二阶差](plane-conditional-stiffness.md)

## 两个宏观分离的内部磁源

在开半空间深处预定两个互异小体窗，并在另一固定内窗 $W$ 留出向镜面及向两窗的正宏观距。在 $R$ 倍前两窗内取端点 $x,y$。即使它们离镜面均为 $\asymp R$，同一随机孔集也给

$$
               E_B K_L(x,y)\le(1-c) K_H(x,y). \tag{6}
$$

在 $H$ 按未打孔游走的 $xy$ Green 权抽一条带寿命的路径，每条以 $6^{-|\Gamma|}/K_H(x,y)$ 计。令 $N(v)$ 为其访问次数。由一次、两次按时序分解、半空间反射和简单游走 Green 渐近，在 $v,w\in RW$ 一致有 $E N(v)\ge c/R$，$E N(v)N(w)\le C/[R(1+|v-w|)]$。后者在 $v=w$ 时按两次可能次序上盖。又 $p_v\ge c/R$，(2) 给 $P(v,w\in B)\le C/R^2+C/[R(1+|v-w|)]$，包括重合情形。对独立的孔集及上述游走令 $Y=\sum_{v\in RW}N(v){\bf1}_{v\in B}$。于是 $EY\ge cR$、$EY^2\le CR^2$，第二项用半径 $O(R)$ 内 $\sum (1+|z|)^{-2}\le CR$。故命中有共同正概率，去除碰孔路径即得 (6)。

反向看原磁腿。对两个预定非负光滑体源 $f,g$ 写

$$
 I_R(B)=R^{-5}\sum_{x,y} f(x/R)g(y/R)G_L(x,y),\qquad
 I=A_c\iint f(u)g(v)[|u-v|^{-1}-|u-\theta v|^{-1}]\,d^3u\,d^3v>0 .
$$

在正振幅分支，$I_R(B)\to I$ 于孔集律的 $L^2$。为证先取一个非负源 $f$，记 $V_B(f)$ 为在 $L$ 的 $R^{-5/2}$ 规范下的单源方差。由 (3) 及两份条件独立，反射差场的第四累积量为 $\tfrac12 E_B\kappa_{4,L}(f)+3\operatorname{Var}_B V_B(f)$。全格固定光滑测试的正 Coulomb 极限是 Gaussian，差场的此累积量趋零。对每个 $B$，同一 $f$ 的原负四阶累积量在删去点及其关联键后只会降低，又由非负源的 Lebowitz 界非负。因此 $0\le-\kappa_{4,L}(f)\le-\kappa_{4,\mathrm{full}}(f)\to0$，方差也趋零。用 $f,g,f+g$ 极化并以 (1) 计算均值即得主张。[原钟变量的负四阶耦合单调性，式 (12)–(13)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md) · [原经典极限及矩识别](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

令 $c_{\rm rw}$ 为全空间简单游走 Green 函数的 $|z|^{-1}$ 系数。在 $I_R(B)$ 中用 $(A_c/c_{\rm rw})K_L$ 换核，记为 $J_R(B)$。未打孔时同样的体源积分趋 $I$，故 $0\le J_R(B)\le I+o(1)$ 且 (6) 给 $EJ_R(B)\le(1-c)I+o(1)$。于是存在 $c_f>0$ 使

$$
           \liminf_R P_B(I_R(B)-J_R(B)\ge c_f)>0 . \tag{7}
$$

式 (7) 使用两枚各自固定、彼此分离的体探针。其物理含义是，若原场有正 Coulomb 振幅，那么在同一份实际折叠孔集里，原自由磁腿与独立游走所见的磁腿有固定的宏观差。式 (5) 还给靠镜面时无界的相对差。要由此排除正振幅，需证明原穿孔域的磁腿可由相应游走或其他确实被这些孔杀灭的传播控制。无条件的全格红外上界与删键单调性目前只给未打孔的上盖。

## 从同一份孔集旁的磁点向远源出发

原穿孔 Ising 自身也有靠孔小量。设 $v,y$ 各在一个固定宏观内窗，二窗相距 $\asymp R$ 且均离镜面 $\asymp R$。对 $x$ 满足 $|x-v|=R^{o(1)}$，一致有

$$
 E_B[{\bf1}_{v\in B}G_L(x,y)]
 +E_B[(G(v-x)-G_L(v,x))G_L(v,y)]=o(R^{-2}). \tag{8}
$$

两项非负。特别地，给定 $v\in B$，邻近 $x$ 的真实去远磁腿均值是 $o(1/R)$，而不作这个选择时其均值 $D(x,y)$ 为 $\asymp1/R$。对于 $|x-v|\le R^\alpha$ 的固定正 $\alpha<1$，(8) 左侧的 $\limsup$ 乘 $R^2$ 至多为 $C[1+\log(1/\alpha)]^{-1/2}$。

证明中写 $\tau_v=(\sigma_v-\sigma_{\theta v})/\sqrt2$，$q_v=\sigma_v\sigma_{\theta v}=1-\tau_v^2$。由 (3)，$q_v$ 在孔上等于一，在余域中等于 $s_v^1s_v^2$。条件于 $B$ 展开两份独立自旋，得到精确恒等式

$$
 E[q_v\tau_x\tau_y]
  =E_B[{\bf1}_{v\in B}G_L(x,y)]-E_B[G_L(v,x)G_L(v,y)]. \tag{9}
$$

另一方面，全图镜面对称将左侧写成 $E[\sigma_v\sigma_x\sigma_{\theta v}\sigma_y]-E[\sigma_v\sigma_x\sigma_{\theta v}\sigma_{\theta y}]$。把两项中的近对 $v,x$ 分离，近根真实电流避让界使剩余的两协方差各为 $o(R^{-2})$。原近对磁腿贡献恰为 $-G(v-x)D(v,y)$，再代回 (9) 即得 (8)。$v=x$ 时分离剩余协方差精确为零，$G_L(v,v)$ 在孔外为一、孔上为零，同一公式也成立。幂次版本直接用带速率的近根避让界。[真实磁腿近根接通，式 (2)、(5)](native-ray-recurrence.md)

由于 $G_L(v,x)\le G_H(v,x)$，(8) 第二项还给确定性未穿孔自由半空间的近对边界误差 $G(v-x)-G_H(v,x)=o(1/R)$，用 $E_B G_L(v,y)=D(v,y)\ge c/R$ 即可。同时 $E_B[G(v-x)-G_L(v,x)]=G(v-\theta x)\asymp1/R$。因此平均的这份损失必须主要出现在向 $y$ 的剩余磁腿很弱的记录上。

可用两枚固定体源比较孔迹的不同读取顺序。让 $v$ 在 $f$ 窗、$y$ 在 $g$ 窗，对 (8) 第一项乘 $R^{-4}f(v/R)g(y/R)$ 求和，实际按孔选取的近源至远源响应趋零。把 $v\in B$ 换成另一份独立孔集 $v\in B'$，同一读数则趋

$$
 A_c^2\iint \frac{f(u)g(w)}{2u_1}
       [|u-w|^{-1}-|u-\theta w|^{-1}]\,d^3u\,d^3w>0,
$$

这里 $u_1$ 是正法向坐标。对自身孔迹先用固定小宏观宽度的光滑核平均早端，所得极限也等于相应宽度下的独立孔迹读数。确实，$R^{-2}\sum_{v\in B}f(v/R)$ 的二阶矩由 (2) 一致控制。将光滑二变量早端核以有限个分离函数在紧集上一致逼近，每项用 (7) 前的实际条件磁腿 $L^2$ 收敛及 Cauchy–Schwarz 去掉对 $B$ 的依赖，余项由红外界及同一孔质量上盖。再令宏观光滑宽度趋零，就得到上述正积分。这里的差异已在同一批真实孔集、磁腿与两枚预定内窗中实现。将近端相对孔的位置提升至固定宏观宽，仍需要新的可比性估计。

## 真正穿孔磁势必须拥有的空间能量

将 $f,g$ 取在上述两个内部小窗，选 $a\ge0$ 光滑、在 $f$ 的支撑上取一，其支撑仍远离 $g$ 和镜面。定义

$$
 \mu_R=R^{-2}\sum_v f(v/R){\bf1}_{v\in B}\delta_{v/R},\qquad
 u_R(x)=a(x/R)R^{-2}\sum_y g(y/R)G_L(x,y),\qquad
 \widehat u_R(p)=R^{-3}\sum_x u_R(x)e^{ip\cdot x/R}.
$$

取任意 $r_R\to\infty$ 满足 $\log r_R=o(\log R)$，令 $L_R=R/r_R$。在正 Coulomb 分支，对每个 $s>1/2$ 和所有充分大的先固定 $K$，

$$
 \liminf_R E_B\int_{K<|p|<2L_R}(1+|p|^2)^s
                     |\widehat u_R(p)|^2\,\frac{d^3p}{(2\pi)^3}
                          \ge c_s K^{2s-1}. \tag{10}
$$

若用权 $(1+|p|)[\log(2+|p|)]^{1+\delta}$，$\delta>0$，右侧可取 $c_\delta[\log(2+K)]^\delta$。这里的格点动量上限为 $2/r_R\to0$，所以发散不能完全归到一格边缘的最高频。也可取 $r_R=R^\alpha$、充分小的固定正 $\alpha$，结论仍成立。因而在单枚远处正源、一个内部光滑截断、这个真实孔集的平均下，对任何 $s>1/2$ 的同带空间能量给出一致上界，便足以推出 $A_c=0$。

证明时取径向 $m\in C_c^\infty$，$0\le m\le1$，单位球上为一、半径二外为零。两个 Fourier 的约定均取正号，用复共轭完成配对。在 $R[-\pi,\pi]^3$ 上写

$$
 T_R(k)=E_B\int m(p/k)\widehat\mu_R(p)\overline{\widehat u_R(p)}\,
                                      \frac{d^3p}{(2\pi)^3}.
$$

对每个固定 $k$，这是上一节先作宏观宽度平滑的孔迹配对。故 $\lim_{k\to\infty}\lim_R T_R(k)>0$。对 $k=L_R$，格上核为 $r_R^{-3}\check m((x-v)/r_R)$，绝对行和有界。$|x-v|\le Tr_R$ 部分用 (8)，余下对每个位移可用 $E[\mathbf1_{v\in B}G_L(x,y)]\le p_v G(x-y)\le C/R^2$，因为使用的两个空间窗分离。先固定 $T$ 再撤去绝对行尾，得 $T_R(L_R)\to0$。幂次情形有 $\limsup_R|T_R(L_R)|\le C[1+\log(1/\alpha)]^{-1/2}$，选择充分小的固定 $\alpha$ 即保住差额。

还须上盖孔迹自身的频率费用。对 $1\le k\le cR$，用一枚固定光滑大球截止上盖 $|p|\le k$。其位置逆核绝对值至多 $C_N k^3(1+k|v-w|/R)^{-N}$。在 $f$ 的支撑，(2) 给 $E[\mathbf1_{v\in B}\mathbf1_{w\in B}]\le C/R^2+C/[R(1+|v-w|)]$，重合点亦成立。先对 $w-v$ 逐壳求和，再计 $O(R^3)$ 个 $v$，得到

$$
 E_B\int_{|p|\le k}|\widehat\mu_R(p)|^2\,\frac{d^3p}{(2\pi)^3}
                      \le C(1+k).
$$

因而在 $K<|p|<2L_R$，孔迹 Fourier 平方除以 (10) 的权所得期望积分至多 $C_s K^{1-2s}$，对数权则至多 $C_\delta[\log(2+K)]^{-\delta}$。两个乘子的差只在该带内，绝对值至多一。用概率和动量的联合 Cauchy–Schwarz 上盖 $|T_R(K)-T_R(L_R)|$ 就得到 (10)。这项待控的空间正则性只针对实际的远源磁势；对任意删点域和任意有符号磁源的算子比较更强。
