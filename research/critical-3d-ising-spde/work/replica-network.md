# 四层局域耦合的角度响应

2026-11-30，作者推导。四份原临界自旋分成左右两组，在同一格点把左组的两份自旋分别连到右组的两份。旋转四条竖键的强度，保持其高斯配分函数相同。对真实 Ising 自旋，这组旋转具有确定的符号。在严格二点记录上，即使原单层 Binder 缺口 $d$ 趋零，临界竖键处的平衡角度响应仍有固定正下界。对预定的不对称角测量平均竖边力矩，它超过小的固定阈值时，离临界耦合的最大距离与 $\sqrt d$ 同阶。固定亚临界强度的响应给出检验原单层非高斯性的判据。

## 两份自旋间的角度

取原零场自由态、非负单位方差磁化 $Y=\sum_i a_i\sigma_i$ 及 $d=3-\mu Y^4$。在 $I=\{i:a_i>0\}$ 上令 $F_i=(Ga)_i,\ w_i=a_i/F_i,\ W=\operatorname{diag}w_i,\ X=W^{1/2}\sigma,\ T=\mu XX^{\mathsf T}$。$e_i=\sqrt{a_iF_i}$ 构成单位向量 $e$，$Te=e$，$e\cdot X=Y$。取 $b_\theta=(\cos\theta,\sin\theta)$，$0\le\theta\le\pi/4$。左组的向量记 $X_b=b_1X^1+b_2X^2$，右组独立、相同构造的向量记 $X'_c$。真实配分函数比为

$$
 Z_{uv}(\gamma)=\mathbb E\exp(\gamma X_b\cdot X'_c),\qquad
 u=\sin^2(2\theta),\quad v=\sin^2(2\theta'),\quad b=b_\theta,\quad c=b_{\theta'} .
 \tag{1}
$$

每条物理竖键的耦合为 $\gamma w_i b_\alpha c_\beta$，四份空间最近邻耦合均取 $\beta_c$。$u=v=0$ 留下一对相互作用的层，$u=1,v=0$ 有三层参与，$u=v=1$ 的每条竖键为 $\gamma w_i/2$。副本邻接矩阵的谱总是 $\{\gamma,-\gamma,0,0\}$。把独立自旋换成同协方差高斯向量会在 $\gamma<1$ 得到同一个 $Z_{\rm G}=\det(I-\gamma^2T^2)^{-1/2}$。在 $\gamma=1$ 这个高斯积分发散。对每个固定 $R$，(1) 是有限支撑的有界重加权，适用于先穷竭自由盒的原态。[竖键的归一化](vertical-response.md)

对一串 $2n$ 个带标号的格点 $S$ 写 $M_S=\mu\prod_{j\in S}\sigma_j$，重合位置按重数计。令 $M_S(u)$ 为将每枚自旋换成 $b_1\sigma^1_j+b_2\sigma^2_j$ 后的矩。以 $\mathbb P^{S,\varnothing}$ 抽两份独立整数电流，第一份的源为 $S$ 按点取奇偶后的顶点集。在并图的每个带标记分量 $C$ 中有 $2m_C$ 个标记，孤立的带标记顶点亦计入。则

$$
 \frac{M_S(u)}{M_S}
  =\mathbb E^{S,\varnothing}\prod_C p_{m_C}(u),\qquad
 p_m(u)=\frac{(1+\sqrt u)^m+(1-\sqrt u)^m}{2}
       =\sum_{j\ge0}{m\choose 2j}u^j .                              \tag{2}
$$

将任一子集 $A\subset S$ 的标记送进第二份自旋。切换公式把 $M_A M_{S\setminus A}/M_S$ 写成每个并图分量内 $A$ 有偶数个标记的概率。固定分量后按偶数枚求和，得到 $[(b_1+b_2)^{2m_C}+(b_1-b_2)^{2m_C}]/2$。这就证明 (2)，并允许同一点反复出现。以下也可每次先在有限自由盒用 (2)，再对有限矩取极限。$p_m(0)=1$，$p_m(1)=2^{m-1}$，所以每一阶展开对 $u,v$ 的幂级数系数非负。有角度响应的分量至少承担四枚标记。[Aizenman–Duminil-Copin，切换引理 3.3 及式 (3.7)](https://arxiv.org/html/1912.07973v4#S3.SS1)

## 四个真实配分函数的差

取 $\mathcal B=Z_{11}-2Z_{10}+Z_{00}$，其中 $Z_{10}=Z_{01}$。记 $L_k(u)=\mathbb E X_b^{\otimes k}$。独立性及相同的单层律给出

$$
 \mathcal B
 =\sum_{k\ge0}\frac{\gamma^k}{k!}\|L_k(1)-L_k(0)\|^2
 \ \ge\sum_{k\ge0}\frac{\gamma^k}{k!}
 \left[\mathbb E\left(\frac{Y+Y'}{\sqrt2}\right)^k-\mathbb E Y^k\right]^2 .
 \tag{3}
$$

这里 $Y'$ 独立同律，末步是逐阶投影到 $e^{\otimes k}$。四阶矩在均分后增大 $d/2$，单取这一项即有 $\mathcal B\ge\gamma^4d^2/96$，无需空间假设。由 (2) 还知 $Z_{11}-Z_{10}\ge\mathcal B\ge0$。在四枚标记上 $M_S(1)-M_S(0)=-\kappa_4(\sigma_S)/2$，故单边差 $Z_{10}-Z_{00}$ 的四阶系数为 $\sum_{i,j,k,l}w_iw_jw_kw_l M_{ijkl}[-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)]/48$。

在 $1/2\le\gamma\le1$，令 $r=1-\gamma$。对任一原正磁化和有限支撑都有

$$
             \mathcal B(\gamma)\ \ge\ c\,
                       \frac{d^2}{(r+\sqrt d)^{9/2}} .                 \tag{4}
$$

为证此式，令 $M(t)=\mu e^{tY}$，$g(t)=M(t/\sqrt2)^2-M(t)$，以 $N_\gamma$ 记 (3) 右侧。对单位向量 $k_t=e^{-t^2/(2\gamma)}(t^j/\sqrt{j!\gamma^j})_{j\ge0}$ 有 $\langle k_s,k_t\rangle=e^{-(t-s)^2/(2\gamma)}$。从 $\ell^2$ 到 $L^2(dt)$ 的算子 $x\mapsto\langle k_t,x\rangle$ 的范数平方至多 $\sqrt{2\pi\gamma}$，因为它与其伴随的乘积是这一高斯核的卷积，可先限制到有限区间。因此

$$
       N_\gamma\ge(2\pi\gamma)^{-1/2}
               \int_{\mathbb R}e^{-t^2/\gamma}\,g(t)^2\,dt .          \tag{5}
$$

写 $\Delta(t)=t^2/2-\log M(t)=\sum_j\psi(c_jt^2)$，$\psi(s)=s-\log(1+s)$，其中 $12\sum c_j^2=d$。令 $B=(r+\sqrt d)^{-1/2}$。在 $B\le t\le 2B$，所有 $s_j=c_jt^2$ 都有绝对上界，$\Delta(t)\le dt^4/24\le C$，且

$$
 \Delta(t)-2\Delta(t/\sqrt2)
   =\sum_j\log\left(1+\frac{s_j^2}{4(1+s_j)}\right)\ge c d B^4 .
$$

故 $e^{-t^2/2}g(t)=e^{-2\Delta(t/\sqrt2)}-e^{-\Delta(t)}\ge c d B^4$。又有 $(\gamma^{-1}-1)t^2\le C$，在这个长度为 $B$ 的区间积分即得 (4)。[原磁化的 Lee–Yang 乘积](magnetic-tail.md)

## 临界竖键的配分函数上界

现在用 $p_*<3/2$ 的严格记录。这里只用 $T$ 的两个界 $\operatorname{tr}(T^2)\le C_0$ 及 $K=T-ee^{\mathsf T}\succeq0,\ \|K\|\le q<1$。第二个界来自严格记录上的二点下包络。存在只依记录常数的 $\eta>0$，沿 $d\to0$ 有

$$
 Z_{uv}(1+\eta\sqrt d)\le C d^{-1/4},\qquad
 Z_{uv}(\gamma)\asymp(1-\gamma+\sqrt d)^{-1/2}
                 \quad (1/2\le\gamma\le1),                            \tag{6}
$$

对 $u,v\in[0,1]$ 一致。尤其在物理双层、三层星和均分四层上，$Z(1)\asymp d^{-1/4}$。[严格记录上的谱隙与平方迹](vertical-response.md)

证明。每个坐标偶矩非负，且用 Wick 矩替换右组单层时逐项只会增大。将这两份高斯积分掉，得所有 $\gamma\ge0$ 上的

$$
 Z_{uv}(\gamma)\le\mathbb E\exp[\gamma^2 X_b^{\mathsf T}T X_b/2].
$$

令 $f(x)=\log\mathbb E e^{x\cdot X_b}$。$C(x)=\nabla^2f(x)$ 是两个真实单层在普通带符号外场中的协方差加权和。由 FKG 及任意外场的零场逐项上界，$C(x)\succeq0$ 且 $0\le C(x)_{ij}\le T_{ij}$。对带符号方向先逐坐标取绝对值，可知 $C(x)\preceq I$。此外 $\operatorname{tr}(KC(x))\le\operatorname{tr}(TC(x))\le C_0$。这个迹估计避免支付可能增长的 $\operatorname{tr}T$。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

记 $K'=\gamma^2K$，并取 $\eta$ 使 $\|K'\|\le q'<1$ 对 $1\le\gamma\le1+\eta\sqrt d$ 一致。给定实数 $h$，置 $l(z)=f(he+(K')^{1/2}z)$。在 $e^\perp$ 的标准高斯测度中

$$
 \log\mathbb E_z e^{l(z)}
       \le\sup_y[l(y)-|y|^2/2]+\frac{\gamma^2 C_0}{2(1-q')}.          \tag{7}
$$

事实上 $0\preceq\nabla^2l\preceq q'I$ 且 $\operatorname{tr}\nabla^2l\le\gamma^2 C_0$，故右边的极大点 $y_*$ 存在且唯一，$\nabla l(y_*)=y_*$。平移至 $y_*$ 后剩余指数为非负凸函数 $k(z)=l(y_*+z)-l(y_*)-y_*\cdot z$。热半群积分给 $\mathbb E k(z)\le\gamma^2 C_0/2$，$q'$ 光滑性给 $|\nabla k|^2\le 2q'k$。对 $L(s)=\log\mathbb E e^{sk}$，高斯对数 Sobolev 不等式给 $s L'(s)-L(s)\le q' s^2L'(s)$，故 $(1-q's)L(s)/s$ 在 $0<s\le1$ 递减。由其零点极限 $\mathbb E k$ 得 (7)。$k(z)\le q'|z|^2/2$ 保证积分可微。[Gross 的高斯对数 Sobolev 不等式](https://doi.org/10.2307/2373688)

为控制极大值，令 $H(x)=|x|^2/2-f(x)$。这是非负凸函数，$H(0)=0$ 且 $0\preceq\nabla^2H\preceq I$，故 $|\nabla H|^2\le2H$，$\sqrt H$ 的 Lipschitz 常数至多 $1/\sqrt2$。从 $e\perp\operatorname{ran}K'$ 与 Cauchy 不等式得

$$
 H(he+(K')^{1/2}y)+(1-q')|y|^2/2\ \ge (1-q')H(he),\qquad
 \sup_y[l(y)-|y|^2/2]\le h^2/2-(1-q')H(he).
$$

对 $h\sim N(0,\gamma^2)$ 积分。标量 $e\cdot X_b=b_1Y^1+b_2Y^2$ 仍有 Lee–Yang 乘积，四阶缺口 $d_b=(b_1^4+b_2^4)d\in[d/2,d]$。故 $H(he)\ge\psi(h^2\sqrt{d_b/12})$。取 $\eta$ 充分小，$\gamma=1+\eta\sqrt d$ 产生的正项 $(1-\gamma^{-2})h^2/2$ 在变量 $d^{1/4}h$ 中可由 $-(1-q')\psi$ 的二次尾吸收，高斯积分给 $C d^{-1/4}$。对 $\gamma\le1$ 用非负系数单调性和 $Z_{\rm G}(\gamma)\le C(1-\gamma)^{-1/2}$。下界用 $Z_{uv}\ge Z_{00}\ge\mathbb E e^{\gamma YY'}\ge c(1-\gamma+\sqrt d)^{-1/2}$。这就证明 (6)。[标量双线性倾斜的双边界](vertical-response.md)

配分函数的凸性还给每个角度在 $\gamma=1$ 时 $\langle X_b\cdot X'_c\rangle\asymp d^{-1/2}$。上界比较 $1+\eta\sqrt d$ 和 $1$，下界比较 $1$ 和 $1-L\sqrt d$，其中 $L$ 是足够大的固定常数。特别地，取临界竖键本身也可控制物理双层的总能量上界。

对原双层在 $\gamma=1$ 的单层读数还有 $\langle e^{c\sqrt d\,Y_1^2}\rangle_1\le C$。在分子添加这一因子后仍可逐项用 Gaussian Wick 矩替换右层。积分左层时只将 $T$ 换为 $T+2c\sqrt d\,ee^{\mathsf T}$，稳定部分 $K$ 保持原值。选小的 $c$ 即可沿前面的标量吸收估计得到分子 $\le C d^{-1/4}$。结合临界竖键处的已知下界，物理单层在该双层平衡态中的方差也与 $d^{-1/2}$ 同阶。[双层磁化下界 (6)](vertical-response.md)

## 用固定角度的竖边力矩测出窗口

固定左组角度 $\theta=\pi/8$、右组角度 $\pi/4$，即 $u=1/2,\ v=1$。在这一份四层平衡态测量普通的竖边磁相关

$$
 \mathcal T(\gamma)=\partial_\theta\log Z_{u1}(\gamma)
  =\gamma\left\langle(-\sin\theta\,X^1+\cos\theta\,X^2)
                    \cdot (X'^1+X'^2)/\sqrt2\right\rangle .
$$

在严格记录及 $1/2\le\gamma\le1$ 上有

$$
 c\frac{d^2}{(r+\sqrt d)^4}\ \le\mathcal T(\gamma)\le C,\qquad
 \mathcal T(\gamma)\le C\min\left(1,
     d^{(3-p')/(3+p')}+\frac{d^{1-p'/3}}{r}+\frac d{r^2}\right)
      \quad (r=1-\gamma>0).                                          \tag{7a}
$$

因而在 $r=\lambda\sqrt d$ 上，包含 $\lambda=0$，这枚单独的真实平均力矩介于两个固定正常数之间。对具有相同二点函数的高斯副本，所有 $0<\gamma<1$ 都得到零力矩。

证明。把 (3) 的比较角从 $(0,1)$ 换成 $(0,u)$，对应四图差为 $\mathcal B_u=Z_{uu}-2Z_{u0}+Z_{00}$。标量投影的母函数 $M_u(t)=M(b_1t)M(b_2t)$ 满足

$$
 \log\frac{M_u(t)}{M(t)}
   =\sum_j\log\left(1+\frac{u s_j^2}{4(1+s_j)}\right),
          \qquad s_j=c_jt^2 .
$$

沿 (5) 的同一区间，$e^{-t^2/2}[M_u(t)-M(t)]\ge c u d B^4$，故 $\mathcal B_u\ge c u^2 d^2B^9$。由 (2) 的非负系数，

$$
 u\partial_u Z_{u1}\ge Z_{u1}-Z_{01}\ge Z_{uu}-Z_{0u}\ge\mathcal B_u,
 \qquad (1-u)\partial_u Z_{u1}\le Z_{11}-Z_{u1}.
$$

在 $\pi/8$ 有 $du/d\theta=2$，用 (6) 即得第一个双边界。若 $r>0$，最后的差至多 $Z_{\rm G}-Z_{00}$。原双层的 Wick 余项足够小时，$(Z_{\rm G}-Z_{00})/Z_{u1}$ 至多是这一余项的常数倍。余项较大时使用前面的常数上界，即得 (7a)。[双层 Wick 余项 (1)、(6)](vertical-gaussian.md)

这个测量允许事先未知 $d$。在 $0\le r\le1/2$ 取真实读数 $\mathcal T(1-r)\ge\epsilon$ 的最大 $r$，记作 $r_*(\epsilon)$。选取固定小的 $\epsilon>0$，则沿上述记录的 $d\to0$ 有 $\sqrt d\le r_*(\epsilon)\le C_\epsilon\sqrt d$。下界用 (7a) 的 $r=\sqrt d$。上界在 $r\ge L\sqrt d$ 用 $p'<3/2$ 和足够大的固定 $L$。这项阈值结论容许真实力矩多次越过给定值。测量所用四条同位竖键全部由二点数据与可调的普通耦合强度指定。

## 一份平衡态中的角度弛豫

令 $X_+=(X^1+X^2)/\sqrt2,\ X_-=(X^2-X^1)/\sqrt2$，$O_{++}=X_+\cdot X'_+$，$O_{-+}=X_-\cdot X'_+$。在均分四层平衡态 $Z_{11}$ 中，仅令左组角度从 $\pi/4$ 变化。交换两个左层使 $\langle O_{-+}\rangle=0$。配分函数关于左角度的负二阶导数取在其对数上，给出真实竖边能量及其横向涨落

$$
 \mathcal K_\gamma=\gamma\langle O_{++}\rangle-\gamma^2\langle O_{-+}^2\rangle
  =8\,\frac{\partial_u Z_{u1}(\gamma)|_{u=1}}{Z_{11}(\gamma)}
  \ge8\,\frac{\mathcal B(\gamma)}{Z_{11}(\gamma)}.                     \tag{8}
$$

末步由 (2) 的非负系数及 $Z_{11}-Z_{01}\ge\mathcal B$ 得到。由 (4)、(6)，对任一固定 $\lambda\ge0$，沿上述严格记录且 $d\to0$，

$$
 \mathcal K_{1-\lambda\sqrt d}\ge c_\lambda>0 .
 \tag{9}
$$

这也包括完全用单层二点函数指定的 $\gamma=1$。在 $\gamma<1$ 的同协方差高斯实验中，(8) 左边严格为零。另一方面，对固定 $0<\gamma<1$，(8) 的真实自旋值满足

$$
              c_\gamma d^2\le\mathcal K_\gamma
                      \le C_\gamma d^{(3-p')/(3+p')},
              \qquad p'<3/2\text{ 为严格记录的内区包络指数}.             \tag{10}
$$

下界取 (3) 的四阶项并用 $Z_{11}\le Z_{\rm G}\le C_\gamma$。上界选固定 $\gamma<\gamma'<1$，在 $2n$ 次竖键项上，$u$ 多项式的次数至多 $n$，故其在一处的导数至多 $n$ 倍该项从零到一的增量。用 $\sup_n n(\gamma/\gamma')^{2n}<\infty$，上盖 $\partial_u Z_{u1}(\gamma)|_{u=1}$ 于 $C_{\gamma,\gamma'}[Z_{11}(\gamma')-Z_{01}(\gamma')]$。后者的差至多 $Z_{\rm G}(\gamma')-Z_{00}(\gamma')$，应用原双层的四标记估计。[双层 Wick 误差 (5)–(6)](vertical-gaussian.md)

局域动力可在固定的连续坐标中实施。取每层原格点 Langevin 提升，记连续坐标作用在自旋 $s_i^\alpha$ 上的线性场为 $\ell_i\cdot z^\alpha$。在每个格点把四枚自旋联合求和，局域因子为

$$
 W_{i,\theta}(z)=\sum_{s\in\{\pm1\}^4}\exp\left[
   \sum_\alpha (\ell_i\cdot z^\alpha)s^\alpha
   +\gamma w_i(b_\theta\cdot s_{\rm L})(b_{\pi/4}\cdot s_{\rm R})\right].
$$

真实连续边际 $\rho_\theta$ 正比于 $e^{-|z|^2/2}\prod_i W_{i,\theta}(z)$，对应梯度扩散只用空间近邻及同位副本。从均分平衡态 $\rho$ 开始，突然将角度改为 $\pi/4+\epsilon$，令 $P_t^\epsilon$ 为相应的真实扩散半群。以 $B_\theta(z)=\partial_\theta\sum_i\log W_{i,\theta}(z)$ 测量响应。$B=B_{\pi/4}=\gamma\mathbb E[O_{-+}\mid z]$ 均值为零。所有 $t\ge0$ 满足

$$
 -\left.\partial_\epsilon\right|_{0}
       \rho P_t^\epsilon B_{\pi/4+\epsilon}
       =\mathcal K_\gamma+\langle B,P_t^0 B\rangle_\rho
       =\mathcal K_\gamma+\|P_{t/2}^0 B\|_{L^2(\rho)}^2.             \tag{11}
$$

证明在固定有限盒进行。对 $\rho_{\pi/4+\epsilon}P_t^\epsilon=\rho_{\pi/4+\epsilon}$ 求导，得到 $\rho(\partial_\epsilon P_t^\epsilon)B=\rho[B(I-P_t^0)B]$。另外 $\rho(\partial_\theta B_\theta)=-\gamma\langle O_{++}\rangle+\gamma^2\mathbb E\operatorname{Var}(O_{-+}\mid z)$，由总方差公式和可逆性即得 (11)。有限盒的光滑漂移改变量及角度导数有界，亦可用平衡密度之差与固定时间的半群连续性完成求导。逐点物理自旋热浴有同式，此时 $B=\gamma O_{-+}$。在每个固定 $R$ 取够大的自由盒可保留无限态 (8) 的下界，(11) 在这些盒中对所有时间同时成立。其长时极限恰为 $\mathcal K_\gamma$。[原模型的格点 Langevin 提升与热浴](lattice-langevin.md)

## 两时刻的径向和角度能量

回到 $\theta=\pi/8,\theta'=\pi/4$，用 $V=X_{b_\theta}\cdot X'_{+}$ 记径向竖边能量，$U=\partial_\theta V$ 记角度竖边能量。沿上述记录，若 $d\to0$，可以选择 $1-L\sqrt d\le\gamma_R\le1-\sqrt d$，使同一份四层平衡态满足

$$
  \operatorname{Cov}_{\gamma_R}(U,V)\ge c/\sqrt d .                   \tag{12}
$$

确实，取固定大 $L$，(7a) 使区间右端的力矩比左端至少大一个固定正量。在区间某处有 $\mathcal T'(\gamma)=\langle U\rangle+\gamma\operatorname{Cov}(U,V)\ge c/\sqrt d$，而 $\langle U\rangle=\mathcal T(\gamma)/\gamma$ 有界。

在这个 $\gamma_R$ 的原格点 Langevin 平衡态令 $\widehat U(z)=\mathbb E[U\mid z],\ \widehat V(z)=\mathbb E[V\mid z]$。在有限自由盒中，对同一条平稳局域扩散有

$$
 \operatorname{Cov}_{\rho_{\gamma_R}}\big(\widehat U(z_0),\widehat V(z_t)\big)
 \ge \frac{c'}{\sqrt d},\qquad
     0\le t\le c''_s\frac{\chi_R^2}{R^3\sqrt d}.                      \tag{13}
$$

这里先定 $R$ 再取够大的自由盒，$s$ 是固定的格点提升系数。给定 $z$ 后，各地点的四自旋彼此独立，故 $|\mathbb E\operatorname{Cov}(U,V\mid z)|\le C\sum_iw_i^2\le C\operatorname{tr}T^2$。投影使 (12) 最多损失一个固定常数。局域因子 $W_{i,\theta}$ 求导时，各自旋协方差有绝对上界，每个地点只接触固定个连续坐标。因此 $\widehat U$ 与 $\widehat V$ 的 Dirichlet 能量各至多 $C_s\sum_i w_i^2\le C_sR^3/\chi_R^2$。对正的自伴生成元用 $1-e^{-t\lambda}\le t\lambda$ 和能量 Schwarz 不等式，即得 (13)。逐点物理热浴直接用 $U,V$ 也满足同一界。

由 (9)，在临界竖键上即使让真实动力充分弛豫，角度响应也保留固定正量。若要推出原场结论，可以在预定的 $\gamma<1$ 和无界的严格记录上证明 (10) 中的长时响应有固定正下界。另一条直接的途径是上盖 (12) 所用四层的径向和角度交叉磁响应，阻止它在 $\gamma\uparrow1$ 时达到 $d^{-1/2}$。原三维单层所需的尺度一致估计仍待证明。
