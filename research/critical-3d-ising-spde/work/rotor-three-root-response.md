# 三枚热根的磁臂变化与逐键热费

2026-12-01，作者推导。在一般有限零场铁磁 Ising 图，记 $Y=\sum_x a_x\sigma_x$，$a_x\ge0$，$F_i=\mu(\sigma_iY)>0$，$C_{ij}=\operatorname{Cov}(Y^2,\sigma_i\sigma_j)$，$\theta_{ij}=C_{ij}/(2F_iF_j)$。该比值对磁源的缩放不变。任意两站的原磁臂终点分布具有全变差上界 $\theta_{ij}$。在三维临界近邻模型，这使正平台内每对相距 $r\le cR$ 的站都满足 $\theta_{ij}\ge c r/R$，不需要选二点记录。完整三角不等式在有分隔割点的图、只有四个相关标号的任意图及两条分离边界弧的平面网络上成立。一般磁源和一般带圈图的三角仍无定论。

## 四根切换和实际磁端

写 $G_{ij}=\mu(\sigma_i\sigma_j)$，$M_{ijxy}=\mu(\sigma_i\sigma_j\sigma_x\sigma_y)$，$K^{xy}_{ij}=M_{ijxy}-G_{ij}G_{xy}$。对四枚带标号的根，抽取一份以这些根按奇偶为源的电流与一份独立空源电流。在它们的并图中，定义 $w_{ix|jy}$ 为两根 $i,x$ 同一分量、两根 $j,y$ 在另一个分量的概率乘 $M_{ijxy}$，其余配对类似。重复站上的标号属于同一分量。切换引理给

$$
 K^{xy}_{ij}=w_{ix|jy}+w_{iy|jx},\qquad
 G_{ix}G_{jy}-G_{iy}G_{jx}=w_{ix|jy}-w_{iy|jx} .                     \tag{1}
$$

这是因为每个二点乘积的权等于匹配的两个标号在同一分量中的权，从两种配对相减时全连通项抵消。特别地 $K^{xy}_{ij}\ge|G_{ix}G_{jy}-G_{iy}G_{jx}|$。[Aizenman–Duminil-Copin 的切换引理与四点表示，§3](https://arxiv.org/html/1912.07973v4#S3)

给定起点 $i$，以原单源磁腿抽另一端 $P_i(x)=a_x G_{ix}/F_i$。逐 $x,y$ 将 (1) 用 $a_xa_y$ 相加，得到

$$
 \|P_i-P_j\|_{\rm TV}
 \le \|P_i\otimes P_j-P_j\otimes P_i\|_{\rm TV}
 \le\theta_{ij}.                                                       \tag{2}
$$

第一个不等式只需投影到头一枚端点。第二个不等式的余项精确等于 $\sum_{x,y}a_xa_y\min(w_{ix|jy},w_{iy|jx})/(F_iF_j)$。因此对任意正子源 $0\le b_x\le a_x$ 和任意物理格路 $v_0,\ldots,v_m$，

$$
 \left|\frac{(Gb)_{v_0}}{F_{v_0}}-\frac{(Gb)_{v_m}}{F_{v_m}}\right|
        \le\|P_{v_0}-P_{v_m}\|_{\rm TV}
        \le\sum_{r=1}^m\theta_{v_{r-1}v_r}.                            \tag{3}
$$

这个热费没有额外的路径长度因子。还可以先给两个独立根电流的总和乘同一绝对值至多一的测试，再在 (1) 的两种配对间取差。特别地，若每条边取 $|z_e|\le1$，以 $G_{ix}(z)=Z_\varnothing^{-1}\sum_{\partial n=i\triangle x}w(n)\prod_e z_e^{n_e}$ 替代 (1) 第二式中的 $G_{ix}$ 等四条磁腿，所得行列式的绝对值仍至多 $K^{xy}_{ij}$。因为两份电流产生的乘积因子只依赖总流，切换时全连通部分照旧消失。取 $z_e=0$ 可检测原臂是否避开预定的边，分母始终是原无源配分函数。

## 原三维正平台上每个格距的代价

令 $N=R^3,\ h=\chi_R/N$，$a_x=\varphi(x/R)/\sqrt{\mu M_R(\varphi)^2}$。在一只固定小立方及其固定缩放余量内取 $\varphi\ge c>0$。此处 $a_i\asymp(N\chi_R)^{-1/2}$、$F_i\asymp\sqrt h$。用到的均是原格点估计

$$
 G(z)\le C\chi_{|z|_\infty}/(1+|z|_\infty)^3,\qquad
 \chi_s/\chi_R\ge c(s/R)^2\quad(1\le s\le R).
$$

下式在这个平台再缩一个固定比例后，对每个充分大的 $R$ 及所有 $1\le |w|_\infty\le c_0R$ 一致成立：

$$
 \theta_{i,i+w}\ge c_\varphi\frac{|w|_\infty}{R},\qquad
 C_{i,i+w}\ge c_\varphi\frac{\chi_R |w|_\infty}{R^4}.                \tag{4}
$$

证明。选固定小 $b>0$，取整数 $m\asymp bR/|w|_\infty$，使 $|mw|_\infty\asymp bR$，缩小 $c_0$ 保证可取。小立方 $B=\{|z|_\infty\le\delta R\}$ 与 $B+mw$ 的质量差至少为 $c\delta^2\chi_R-C_b\delta^3\chi_R$，由上面的两个不等式得到。固定足够小的 $\delta$。沿 $m$ 个 $w$ 作差，小盒及其各次平移都落在半径 $2bR$ 内，故

$$
 \sum_{|z|_\infty\le2bR}|G(z)-G(z-w)|
     \ge c_\varphi\chi_R/m\ge c'_\varphi\chi_R |w|_\infty/R .
$$

现在在 (2) 第一项取 $x=i+z$，并同时取关于两根的点反演 $x'=2i+w-x$。两处仍在正平台，二点的两个值互换。对任意 $A,B\ge0,\ f,f'>0$ 有 $|A/f-B/f'|+|B/f-A/f'|\ge(1/f+1/f')|A-B|$。用 $f=F_i,f'=F_{i+w}$ 并支付重复求和的固定因子，即得 (4)。在每个固定 $R$ 后充分耗尽的自由盒中，有限个磁相关逼近无限态，所有下界可同时保留固定比例。[原归一化、滑动红外与轴向二点比较](spatial-field-screen.md)

特别地，每个原最近邻至少支付 $c_\varphi\chi_R/R^4$。在该立方内只取一个格轴方向的键族 $E_R$，原态中将这些耦合同时增加 $s$，有

$$
 \left.\partial_s\right|_0 E_s Y^2
        =\sum_{e\in E_R}\operatorname{Cov}(Y^2,\sigma_e)
        \ge c_\varphi\chi_R/R .                                       \tag{5}
$$

这是同一份临界格点磁化的真热导。在任一严格记录，如已有上盖 $C\chi_R d_R\log^2(e/d_R)$ 也适用于该温导，则 $d_R\log^2(e/d_R)\ge c/R$。式 (5) 本身无需该上盖。[原键总热费所用的上盖](rotor-ghost-merger.md)

## 与两枚磁源均分离的真实动力热费

在 $p_*<3/2$ 的严格记录上，可固定两枚非负光滑磁源的形状 $A,B$ 及一条轴向长方走廊，只取走廊中一个方向的原近邻键 $E_R$。两源与所有这些热键均隔至少 $cR$。各磁源以 $(N\chi_R)^{-1/2}$ 归一，以 $Y_A,Y_B$ 记物理磁化，则

$$
 \operatorname{Cov}\!\left(Y_A Y_B,\sum_{e\in E_R}\sigma_e\right)
                       \ge c\chi_R/R .                                  \tag{5a}
$$

构造如下。走廊沿 $e_1$ 延伸，两个端面的中心相距一个固定宏观长度。给左端中心的左侧放一小磁窗，对 $\eta R\le-z_1\le\delta R,\ |z|_\infty=-z_1$ 的帽区域取系数至少 $c/\sqrt{N\chi_R}$，光滑支撑可置于 $-2\delta R\le z_1\le-\eta R/2$ 以及 $|z|_\infty\le2\delta R$。先取固定小 $\delta$，再取足够小的固定 $\eta$。严格记录上近区有 $\chi_{\eta R}\le C\eta^{3-p}\chi_R$，其中 $p<3/2$；原滑动红外给 $\chi_{\delta R}\ge c\delta^2\chi_R$。六个坐标帽对称，这一帽的二点质量至少为 $c'\delta^2\chi_R$。扩宽磁源的正平台一小步，使这个下界也适用于左端面中心的 $c\eta R$ 横向邻域。右端面及其右侧的源 $B$ 作反射构造。远端对该源的磁腿至多 $C\delta^3\sqrt h$，故两端的 $p_z=(GA)_z/(G(A+B))_z$ 分别大于 $3/4$、小于 $1/4$。这里 $A,B$ 包含上述格点归一。严格记录在所需固定宏观范围有 $G(z)\ge c h$，因而整条走廊均有 $G(A+B)\ge c_{\delta}\sqrt h$。这些几何可一并缩放置于原固定正平台中。[严格记录的二点包络](vertical-response.md)

将 (1) 的行列式先乘 $A_x B_y$ 再求和，得到每个走廊键 $uv$ 的

$$
 \operatorname{Cov}(Y_A Y_B,\sigma_u\sigma_v)
    \ge (G(A+B))_u (G(A+B))_v |p_u-p_v|.
$$

每条同方向直线上的 $p$ 变化总量至少为 $1/2$。在两端面间取至少 $c_\eta R^2$ 条互不共边的直线，得到 (5a)。

在平稳的原速率一热浴，(5a) 把磁性乘积改在未来时刻 $t$ 测量后，对 $0\le t\le cR$ 仍有同阶下界。事实上 $\operatorname{Cov}(B_E,F)-\operatorname{Cov}(B_E,P_tF)=\int_0^t\mathcal E(B_E,P_sF)ds$，其中 $B_E=\sum_e\sigma_e,\ F=Y_A Y_B$。$B_E$ 的差分只在走廊，幅度有界。若从走廊起点的单站变号已在时刻 $s$ 影响源窗，则图形热浴中有长度至少 $c_0R$ 的有序提议链。其概率至多 $\sum_{n\ge c_0R}(6s)^n/n!$，对 $s\le cR$ 且 $c$ 充分小为指数小。乘以 $\|F\|_\infty\le CR^3/\chi_R$ 和走廊的格点数再积分，误差仍为 $o(\chi_R/R)$。这个估计对足够大的外自由盒一致。

在单标量最近邻 Langevin 的相同平衡实验中，可把时段延至 $0\le t\le c'R^2/\log(2+R)$。用四个不同的平滑标号分别构成热键的两端及两枚磁源，零时协方差精确为 (5a)。走廊能量 $\mathcal B_E$ 的梯度 $L^2$ 范数至多 $C\sqrt N$，磁化乘积 $\mathcal F$ 的梯度至多 $C/\sqrt\chi_R$。后者用磁化的统一二阶矩及每站的有界导数。两组梯度的空间支撑相距 $c_0 R$。原扩散一形式半群的离区上界和 Dirichlet 积分因此给

$$
 \left|\operatorname{Cov}_\rho(\mathcal B_E(0),\mathcal F(t))
       -\operatorname{Cov}_\rho(\mathcal B_E(0),\mathcal F(0))\right|
             \le Ct\sqrt{N/\chi_R}\exp(-cR^2/t).                      \tag{5b}
$$

在所述时段取充分小的固定 $c'$ 即可。在两种动力中都先固定原空间尺度再耗尽外自由盒。[标量读数的条件矩 (5)](scalar-spin-diffusion.md) · [实际梯度半群与时移式 (3)、(6)](scalar-spin-propagation.md)

## 分隔三个根的割点

设 $o$ 的三个互不相连的删点分量分别含 $i,j,k$，允许其中一根等于 $o$。只在这一节才要求这种图结构。固定 $\sigma_o=+$ 后各分量独立，给定后的期望记为 $E_+$。记 $m=F_o=E_+Y$，$Y_p$ 为 $p$ 所在分量内的原磁源，$m_p=E_+Y_p$，并设

$$
 r_p=\operatorname{Cov}_+(Y,\sigma_p),\quad
 u_p=r_p/F_p=1-mG_{op}/F_p,\quad
 t_p=\theta_{po},\quad \alpha_p=u_p-t_p .
$$

$0\le u_p\le1$。对 $p=o$ 令 $u_p=t_p=\alpha_p=0$，该根不占分量。对其余根有

$$
 0\le\alpha_p\le u_p m_p/m .                                          \tag{6}
$$

左端来自 $C_{po}=\operatorname{Cov}_+(Y^2,\sigma_p)=2mr_p+\kappa_{3,+}(Y,Y,\sigma_p)$ 及钉正后非负外场的 GHS。右端来自 $C_{po}=\operatorname{Cov}_+(Y_p^2,\sigma_p)+2(m-m_p)r_p$。第一项等于原零场的 $\operatorname{Cov}(Y_p^2,\sigma_p\sigma_o)\ge0$，由 GKS。若某根或割点 $F=0$，对应不除分母的式子可由微弱正源取极限。[Griffiths–Hurst–Sherman 的非负外场三阶不等式](https://doi.org/10.1063/1.1665211)

在两个不同的根分量展开 $Y^2$，把中心化跨项保留，得 $C_{pq}=G_{oq} C_{po}+G_{op} C_{qo}+2r_pr_q$。故 $\theta_{pq}=(1-u_q)t_p+(1-u_p)t_q+u_pu_q$，也允许一根为 $o$。于是

$$
 \theta_{ik}+\theta_{kj}-\theta_{ij}
  =(2-u_i-u_j)t_k+u_k(\alpha_i+\alpha_j)
        +u_i u_j-u_j\alpha_i-u_i\alpha_j\ \ge0,                        \tag{7}
$$

最后用 $m_i+m_j\le m$ 及 (6)。任意树上取三个根的中位点，即证其所有三角。图块内部仍可有任意多真实回路及磁源。一个无内部磁源、只有三个边界站的零场网络还可替换成正星而不改变外部边际。其三站联合律只含三个二点矩，取 $t_i=(G_{ij}G_{ik}/G_{jk})^{1/2}\le1$ 作星的三条传递率即可，零二点由极限处理。特别地，所有二连通块都是边或三角形的图，可把每个三角形换成这样一颗无源星，故对任意正磁源及三根也满足 (7)。

## 任意图上四个标号的完整结论

固定热根 $i,j,k$。若 $Y$ 支持于 $\{i,j,k,l\}$，则即使整张图没有割点，也有 $F_j C_{ik}+F_i C_{jk}-F_k C_{ij}\ge0$。下面给出其三次多项式的非负系数证明。记

$$
 H_x(p,q)=G_{jx}K^{pq}_{ik}+G_{ix}K^{pq}_{jk}-G_{kx}K^{pq}_{ij}.
$$

所需多项式正是 $2\sum_{p<q,x}a_p a_q a_x H_x(p,q)$。有两类通用比较。若一枚热插入的标签是 $k$，则 $H_x(k,l)\ge0$ 对任意 $x,l$ 成立。确实，钉 $k=+$ 后，$K^{kl}_{ij}=\operatorname{Cov}_+(\sigma_i\sigma_j,\sigma_l)\le G_{ik}K^{kl}_{jk}+G_{jk}K^{kl}_{ik}$ 正是 GHS。又 $G_{ix}\ge G_{ik}G_{kx}$ 且 $G_{jx}\ge G_{jk}G_{kx}$，各个 $K\ge0$。第二类令

$$
 D_l=M_{ijkl}+G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk}
       =2w_{ij|kl}\ge0 .
$$

这直接来自 (1) 的配对。代数展开有 $H_i(i,l)=H_j(j,l)=D_l$ 及 $H_l(i,l)=G_{il}D_l,\ H_l(j,l)=G_{jl}D_l$。而 $H_i(i,j)=H_j(i,j)=0$。这样已覆盖含重复源标签的所有非零系数。

三个源标签都不同，若其中含 $i,j$，把源写为 $c\sigma_i+d\sigma_j+\epsilon\sigma_l$，允许 $l=k$。记 $p=(1+G_{ij})/2,\ q=1-p$，$P_\pm=\operatorname{Cov}(\sigma_l,\sigma_k\mid\sigma_i=+,\sigma_j=\pm)$。对回到原多项式的一次 $\epsilon$ 系数，精确有

$$
 4(c^2+d^2)(p^2P_+-q^2P_-)+8cd(p^3P_++q^3P_-).
$$

可直接代入 $E(\sigma_l\mid +,\pm)=(G_{il}\pm G_{jl})/(1\pm G_{ij})$ 及 $E(\sigma_l\sigma_k\mid +,\pm)=(G_{kl}\pm M_{ijkl})/(1\pm G_{ij})$ 验证。第一括号等于 $D_l/2$，第二个括号由两种固定边界下的 FKG 非负。最后，对源标签 $i,k,l$，有 $H_i(k,l)+H_k(i,l)=2G_{il}(G_{ij}-G_{ik}G_{jk})\ge0$，而余项 $H_l(i,k)\ge0$ 已由上面的钉 $k$ 比较得到。标签 $j,k,l$ 交换 $i,j$ 即可。这证明四标号结论，不要求图只含四个站。

## 分离平面边界弧上的三角

取平面自由图，三个热根按所用次序位于一条外边界弧，全部源在另一条不交外边界弧。将源弧从反方向编号，使两弧的端点次序相容。对任意两个源标签，(1) 中两种分开的配对有一个因交叉而不能出现。因此 (2) 的第二个不等式成为等式。由边界二点矩阵的二阶全非负子式，若根 $i$ 先于 $j$，则

$$
 \theta_{ij}=E\operatorname{sgn}(X_j-X_i),
 \qquad X_i\sim P_i,\ X_j\sim P_j\text{ 独立}.                         \tag{8}
$$

若 $i,k,j$ 为依次三个根，独立抽三个端点。三个次序符号之和 $\operatorname{sgn}(X_k-X_i)+\operatorname{sgn}(X_j-X_k)-\operatorname{sgn}(X_j-X_i)$ 在端点有重合时等于零，否则是相应排列的符号。因而

$$
 \theta_{ik}+\theta_{kj}-\theta_{ij}
       =\sum_{x<y<z}\det[P_v(w)]_{v=i,k,j\ ;\ w=x,y,z}\ge0.           \tag{9}
$$

该三阶子式是原二点矩阵乘以正的行列因子。Lis 的边界矩阵定理给其非负。二阶全非负还说明 $P_i,P_k,P_j$ 随根序随机递增，故端根间的 $\theta_{ij}$ 最大，其余两个三角也成立。这个结论容许带任意多个回路的平面区域和任意多枚源。[Lis，推论 2.2](https://arxiv.org/pdf/1606.06068)

## 一般情形剩余的四点正场不等式

在所有零场图和所有正源上证明原三角，等价于在任意非负外场 Ising 图上对四个标号证明

$$
 m_j\operatorname{Cov}(\sigma_i\sigma_k,\sigma_y)
  +m_i\operatorname{Cov}(\sigma_j\sigma_k,\sigma_y)
  \ge m_k\operatorname{Cov}(\sigma_i\sigma_j,\sigma_y),
      \qquad m_p=E\sigma_p .                                           \tag{10}
$$

一向把非负场变成钉正一个共同幽灵 $x$ 的铁磁边。在未钉的零场图上取 $Y=\sigma_x+\epsilon\sigma_y$，则 $C_{uv}=2\epsilon K^{xy}_{uv}$ 精确成立。让 $\epsilon\downarrow0$ 得 (10)。反向给任意原磁源加两个不同幽灵 $x,y$，每个都以 $\epsilon a_v$ 连接原格点 $v$。钉 $x=+$ 并应用 (10)。原来未钉的增广图上 $G_{px}=\epsilon F_p+O(\epsilon^3)$，$K^{xy}_{uv}=\epsilon^2 C_{uv}+O(\epsilon^4)$。这是给定真实自旋后两个幽灵独立、均值均为 $\tanh(\epsilon Y)$，且自旋边际正比于 $\cosh^2(\epsilon Y)$ 乘原律的结果。除以 $\epsilon^3$ 取极限即得原三角。

在一般有圈、正场的四个不同标号上，(10) 的符号仍待决定。(2)–(5) 对原最近邻磁臂和热导的结论均不以 (10) 为前提。
