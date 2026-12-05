# 正实场下的格距热响应与磁易感率下降

以下先对有限铁磁 Ising 图取有限实场，在无序侧再取平移不变热力学极限。$\Gamma_h$ 为截断磁两点矩阵，$m_i$ 为磁化。普通零场有源流在格距 $z$ 的接通权已有[单位向量表示 (1)–(2)](magnetic-response-bond-range.md)。这里把它传给**实际正场**的热导和易感率损失。

## 实场的矩阵序

Ding–Song–Sun 定理 1.1 对任意非负场向量 $h$、任意有号背景 $g$ 和每个 $i$ 给
$$
        m_i(g+h)-m_i(g-h)\le 2m_i(h).
$$
左侧于 $g=0$ 取最大。沿任意有号方向取二阶导，用翻号对称性，得到整张有号二次型上的不等式
$$
 Q_i=-\partial_{h_i}\Gamma_h
       =[-\kappa_{3,h}(\sigma_i,\sigma_x,\sigma_y)]_{x,y}\succeq0.
                                                                    \tag{1}
$$
这也给 $0\preceq\Gamma_{h'}\preceq\Gamma_h$ 于 $h'\ge h\ge0$。逐站的非负性另由 GHS 给出。由于 $Q_i(i,i)=2m_i(1-m_i^2)$、$Q_i(x,i)=2m_i\Gamma_h(x,i)$，在 $Q_i$ 中投影一枚站向量还给
$$
       \partial_{h_i}\Gamma_h^{-1}
          \succeq \frac{2m_i}{1-m_i^2}\,e_i e_i^\mathsf T .          \tag{2}
$$
$m_i=0$ 时直接用 (1)。例如在齐次正场，各格动量的逆磁两点至少共同增加 $\int_0^h 2m(s)/(1-m(s)^2)\,ds$。不需预挑非负的磁测试。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) [零场的增键逆矩阵序 (12)](magnetic-response-bond-range.md)

在平移不变无序态，取齐次 $h>0$、$m=m_\beta(h)$、$\chi_h=m'_\beta(h)$。两枚真实空间核
$$
 K^{\rm int}_h(z)=\frac{G_{\beta,0}(0,z)-\Gamma_h(0,z)}{m^2},
 \qquad K^{\rm der}_h(z)= -\frac{\partial_h\Gamma_h(0,z)}{2m\chi_h}
                                                                    \tag{3}
$$
均逐点非负、正定、对角等于一。写 $\rho_h^{\rm int},\rho_h^{\rm der}$ 为对应的格动量谱概率。第一份恰是第二份在 $0\le s\le h$ 按 $d[m(s)^2]/m(h)^2$ 的平均。实际同温键能 $e_z(h)=\langle\sigma_0\sigma_z\rangle_{\beta,h}$ 因而满足
$$
 \frac{e_z(h)-e_z(0)}{m^2}
      =\int(1-\cos(k\cdot z))\,d\rho_h^{\rm int},\qquad
 \frac{\partial_h e_z(h)}{2m\chi_h}
      =\int(1-\cos(k\cdot z))\,d\rho_h^{\rm der}.                   \tag{4}
$$
定义于有限环面时先直接求和。固定无序实温时用指数聚类的截断两点及固定场导数传到无限态；也可先在每个固定位移取极限，再由环面谱的紧性传递正定性。两种核的零动量行和分别为 $(\chi_0-\chi_h)/m^2$ 和 $-(\partial_h\chi_h)/(2m\chi_h)$。近邻的第二个符号积分正是 $\partial_\beta m/(6m\chi_h)$，其中 $\beta$ 同时改变三个无向轴键。[真实有场根及物理解释](positive-field-magnetic-connection.md)

对称平移耦合按 $\tfrac12\sum_{x,z}J(z)\sigma_x\sigma_{x+z}$ 计。令 $\lambda_A(k)=\sum_z A(z)(1-\cos(k\cdot z))$。沿一条铁磁路径 $J+tA$，$A$ 允许有号。对均匀目标磁化 $x>0$ 的逆场 $h_t(x)$，以及固定实场的每站磁功 $W_t(h)$，精确有
$$
 \frac{d}{dt}h_t(x)=-x\int\lambda_A\,d\rho^{\rm der}_{t,h_t(x)},
 \qquad
 \partial_t W_t(h)=\frac{m_t(h)^2}{2}
                         \int\lambda_A\,d\rho^{\rm int}_{t,h}.       \tag{5}
$$
由热导 $\partial_t m=\tfrac12\sum_z A(z)\partial_h e_z(h)$、逆函数微分及 (4) 即得。因此若两个平移铁磁核的格 Laplacian 符号逐动量有同一大小次序，其真实匀场的磁化和磁功也有相应的次序。有限环面逐点插值后取极限即可。这把[零场易感率的序 (3)](magnetic-response-bond-range.md)延伸到有限场强。

## 从零场普通接通率下盖同温易感率的实际下降

写 $\chi=\chi_0$。对任意偶的格点概率 $P$，置 $V_P=1/\|P\|_\infty$、$\tau=h^2\chi V_P$。从格距 $z\sim P$ 的两枚近端出发，分别以真实零场磁两点除以 $\chi$ 抽两个远端，再独立抽对应的普通整数源流。在并图接通的概率为 $p(P)=\sum_z P(z)K_0(z)$，$K_0$ 是前篇 (2) 的零场核。对每个无序温度与 $h>0$ 都有
$$
             1-\frac{\chi_h}{\chi}
                  \ \ge\ \frac{\tau}{1+2\tau}\,p(P).                \tag{6}
$$
对一枚真实 $z$ 键，GHS 的两有源根热权保留给 $\partial_h e_z(h)\le h\,\partial_{J_z}\chi=2h\chi^2[1-K_0(z)]$。这种按磁端分离取两根、随后乘正场删根保留率的式子适用于任意键端点，包括零初始键强。$z=0$ 时两边均为零。沿场积分给 $e_z(h)-e_z(0)\le h^2\chi^2(1-K_0(z))$。在 $G_0(z)-\Gamma_h(z)=m^2-[e_z(h)-e_z(0)]$ 对 $P$ 求和，左侧至多 $\|P\|_\infty(\chi-\chi_h)$。最后 $m/(h\chi)\ge\chi_h/\chi$，从而 $1-(m/(h\chi))^2\le2(1-\chi_h/\chi)$，即为 (6)。[两源热权的实场保留率](field-work-flow.md)

特别地，在 $h=1/\sqrt{\chi V_P}$ 已损失至少 $p(P)/3$ 的真实截断磁量；任一固定正接通份额就足以使用，未必需要接通率超过一半。若 $V_P\asymp a^3$、$\chi\gtrsim u_a$，则这个场已在临界块磁化标准差倒数的固定倍数内，沿一列有 $p(P)\ge c>0$ 就完成目标。选择近胞内两随机站的差作 $P$ 时，也可只在每个真实远窗保住磁腿的温列由其半接通宽度取得这笔供应；所需剂量的实际体积是 $s_\beta^3$。[近胞取样与实场的两种归一](positive-field-magnetic-connection.md) · [任何固定磁损的回传](warm-magnetic-field-scale.md)

## 实际等磁化线上的谱质量必须在哪个波段

取 $a=\lceil\xi_\beta\rceil$、$\chi\asymp u_a$，$d=d_{Ca}$。以 $P_1$ 表最邻均匀格步，令 $K_s$ 为两个独立的偶宇称均匀格点在宽 $s$ 立方中的位移律；$\widehat K_s\in[0,1]$。每站重新分配一份正耦合 $t$，$J(t)=(6\beta-t)P_1+tP$、$P=K_s*P_1$。令 $D_\beta=-\sum_{i,j,k}U_{4,\beta}(0,i,j,k)$、$g=D_\beta/(a^3\chi^2)$、$Q=\|P\|_\infty D_\beta/(2\chi^2)$、$\epsilon_\beta=\sup b_0(\gamma)$，上确界取 $\beta-1/(6\chi)\le\gamma\le\beta$。固定 $0<\eta<1$ 和 $T>0$。在 $\epsilon_\beta+g+Q$ 充分小时，沿目标磁化 $x=T\sqrt{\chi/a^3}$ 的**真实**逆场，$\sigma\in[0,1-\eta]$ 表剂量 $t=\sigma/\chi$。记 $\nu_\sigma=\rho^{\rm der}_{J(t),h_t(x)}$。有
$$
 \int_0^{1-\eta}\int
     [\,1-\widehat P_1(k)+\widehat K_s(k)\,]\,
                      d\nu_\sigma(k)\,d\sigma
                    \le C_{\eta,T}(\epsilon_\beta+g+Q).             \tag{7}
$$
确实由[有限范围热流 (4)–(6)、固定剂量线性化 (13)](magnetic-response-bond-range.md)，所用每个终点的零场 $\chi/\chi_{J(t)}=1-\sigma+O_\eta(\epsilon_\beta+Q)$，且 $D_{J(t)}\le D_\beta/\eta^4$。前式是在正耦合传播中保留 $1-\sigma\ge\eta$ 的微分余项，再把原热宽的不超过 $t/6$ 部分补回。混合 Lee–Yang 或实轴三阶余项给 $0\le h\chi_{J(t)}-m_{J(t)}(h)\le h^3D_{J(t)}/6$。在 $h$ 为 $x/\chi_{J(t)}$ 的固定倍时，误差占至多 $O_{\eta,T}(g)$；代入两个相邻剂量，用严格单调性反解，得到
$$
           \chi h_t(x)/x=1-\sigma+
                         O_{\eta,T}(\epsilon_\beta+Q+g).
$$
依 (5)，沿整段对 $1-\int\widehat P_1(1-\widehat K_s)d\nu_\sigma$ 积分的值正是两端逆场与 $1-\eta$ 给出的非负余量。又对 $a_1=1-\widehat P_1\in[0,2]$、$b_1=\widehat K_s\in[0,1]$ 有 $1-\widehat P_1(1-\widehat K_s)=a_1(1-b_1)+b_1\ge(a_1+b_1)/3$。这给 (7)。

在全高斯且暖磁量保重的列，$s=\lfloor r a\rfloor$、$r>0$ 固定时右边趋零。故在几乎全部剂量份额上，这份真实正场磁响应的谱既要避开每个离原点的固定格动量区，又要避开 $|k|\le c/s$。若能在一组固定正份额的剂量中证明这两个波段合计保有固定质量，就得到原临界非高斯子列。式 (7) 只使用真实等磁化处的正谱和原两点单位，仍须从三维磁源或单格层预测得到独立的波段供应。
