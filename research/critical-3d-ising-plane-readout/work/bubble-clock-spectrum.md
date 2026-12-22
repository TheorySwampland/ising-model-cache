# 原平方泡抽宽排除零质量原子

取入口的 $p_*=3/2$、方差一正乘积窗 $X_R$，写 $d_R=3-E X_R^4$，$\delta_R$ 为整面条件均值扣除最佳线性预测后的残差方差。设 $R_n=2^n$、$S_n=1+\sum_{x\in Q_{R_n}}G(x)^2$、$\Lambda_N=\log(S_{N+1}/S_1)$、$J_N=\Lambda_N/\log(N+2)$。在 $1\le n\le N$ 上按 $\omega_N(n)=\log(S_{n+1}/S_n)/\Lambda_N$ 抽宽。任一沿截止的加权场律与协方差切线分布的弱极限，几乎处处满足
\[
       \rho(\{0\})=0,\qquad \rho((0,m))>0\quad\text{对每个 }m>0.       \tag{1}
\]
$\rho$ 是该场律本身的 Yukawa 质量谱，场律先在被抽中的宽上按自身的窗方差归一。特别地，对每个 $0<\epsilon<1$，存在 $a_\epsilon>0$ 及与 $N,\epsilon$ 无关的一档足够大固定噪声 $\eta$，使所有充分大 $N$ 上以至少 $1-\epsilon$ 的原泡权同时有
\[
 \delta_{R_n}\ge a_\epsilon,\quad
 d_{R_n}\ge a_\epsilon\frac{J_N}{n+1},\quad
 G_\eta(R_n)\ge a_\epsilon\left(\frac{J_N}{n+1}\right)^2.             \tag{2}
\]
故存在无界的二幂宽列同时有正常数整面残差和逆对数平方的单窗增益。$J_N$ 在晚截止有统一正下界。式 (2) 仍容许 $d_{R_n}\to0$。

## 离散伸缩及其权重

采用[同宽四阶估计 (3)](aligned-scale.md)的参照 Stieltjes 谱 $F$ 及 $y=\log R$ 下的 $u(y)=R^{-3/2}F(R^{-2})$、$A(y)=1+\int_0^y u(s)^2 ds$、$v=u^2/A$。记 $y_n=n\log2$，下标 $n$ 表示在 $y_n$ 取值。$F(R^{-2})\asymp \chi_R$，$v\le C$、$|\partial_y\log v|\le C$，且 $v_n\le Cd_{R_n}$。由[源流的平面删键定理 (1)](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)，原模型的每个晚宽都有 $q(R)\asymp\chi_R/R^3$ 和 $\chi_{LR}/\chi_R\ge cL^{1+\epsilon_0}$（$L\ge1$）。因此原外壳上的 $G$ 一致可比于 $\chi_R/R^3$。上下盖分别从 $G(x)\le q(\|x\|_\infty)$、$G(x)\ge q(\|x\|_1)$ 及固定倍径比较得到。逐壳求和及 $\log u$ 的 Lipschitz 界给
\[
 S_{n+1}-S_n\asymp u_n^2,\quad S_n\asymp A_n,\quad
 \log(S_{n+1}/S_n)\asymp v_n.                                        \tag{3}
\]
令 $V_N=\sum_{n=1}^N v_n$，则 $V_N\asymp\Lambda_N\to\infty$。所以按 $v_n/V_N$ 或 $\omega_N$ 取切线分布时，后一种的极限总由沿进一步子列的前一种极限乘同一有限常数支配。

把单宽的场律及谱剖面 $f_n(s)=F(sR_n^{-2})/F(R_n^{-2})$ 联合记录。场用固定平滑测试的全部混合矩，剖面用 $(0,\infty)$ 上的局部一致收敛。二者联合预紧。记 $T$ 为倍宽并重新规范的伸缩；在谱上它将 $f(s)$ 送到 $f(s/4)/f(1/4)$。若第 $n_i$ 宽的联合记录趋于 $z$，则其后第 $j$ 宽的记录对每个固定 $j$ 趋于 $T^j z$。场上的结论直接来自同一离散场对伸缩测试的积分及规范因子的方差比。参照谱到真实协方差只差由方差规范确定的正常数。[参照与真实磁谱](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-spectral-turn.md)

设 $\mu$ 是 $v_n/V_N$ 的任一联合记录弱极限。对固定正整数 $j$，精确比值及 $\log v$ 的单位区间控制给
\[
 \frac{v_{n+j}}{v_n}=2^{-3j} f_n(4^{-j})^2\frac{A_n}{A_{n+j}}
 \ \ge\ 2^{-3j} f_n(4^{-j})^2
       \exp\!\left[-C\sum_{l=0}^{j-1}d_{R_{n+l}}\right].             \tag{4}
\]
这里 $C$ 与 $j$ 无关，因为 $\log(A_{n+j}/A_n)=\int_{y_n}^{y_{n+j}}v(y)dy\le C\sum_{l<j}v_{n+l}$。以 $v_n$ 乘 (4)，再对 $n\le N$ 求和。将界面两端至多 $j$ 项除以 $V_N$，误差为 $O(j/V_N)$。联合记录的弱收敛和固定伸缩上的矩收敛给
\[
 \int 2^{-3j} f_z(4^{-j})^2\exp\!\left[-C\sum_{l=0}^{j-1}d(T^l z)\right]\,d\mu(z)\ \le 1 .                                                    \tag{5}
\]
固定 $j$ 的每个被积因子连续且有界，故此处只作固定倍径极限。

## 正零质量留数与累计权的矛盾

对 $z$ 写归一谱 $f_z(s)=c_z+\int(s+m^2)^{-1}\rho_z(dm)$，故 $a_z=\lim_{s\downarrow0}s f_z(s)=\rho_z(\{0\})$。若 $a_z>0$，则 $f_z(4^{-j})\ge a_z4^j$，且
\[
   f_z(4^{-j}s)/f_z(4^{-j})\longrightarrow 1/s
\]
于每个 $s>0$。留数极限由 Stieltjes 表示的支配收敛得到。$T^j z$ 的任一聚点于是有纯无质量协方差，[有限质量谱刚性](../../critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)给该聚点的整场为入口规范的无质量高斯自由场。因四阶矩连续，$d(T^jz)\to0$。式 (5) 的被积量在每个 $a_z>0$ 的点至少为 $a_z^2 2^j e^{-o(j)}$。Fatou 引理迫使 $\mu\{a_z>0\}=0$，(3) 将此结论传给原平方泡抽宽。另一方面，全程 $\chi_{LR}/\chi_R\gtrsim L^{1+\epsilon_0}$ 给 $f_z(L^{-2})\gtrsim L^{1+\epsilon_0}$，而与零分离的 Stieltjes 谱在 $s\downarrow0$ 有界。因此只要零点没有原子，每个 $(0,m)$ 内就有严格正的质量。这证明 (1)，包括非高斯的切线。

最后令 $p_z=1/f_z$，用 $K(z)=-p_z''(1)/p_z(1)$ 检测逆谱曲率。在归一 Stieltjes 剖面族上，此量连续非负；其为零时 Bernstein 积分强制 $p_z$ 仿射。$f_z(L^{-2})\gtrsim L^{1+\epsilon_0}$ 此时只容许 $p_z(s)=s$，即纯无质量极点，与 (1) 矛盾。紧性和 (1) 给 $\lim_{k\downarrow0}\limsup_{N\to\infty}\omega_N\{K(n)\le k\}=0$。固定 $K\ge k$ 的宽有 $\delta_R\ge c_k>0$，见[整面投影的曲率下界](aligned-scale.md)。[原平方泡抽宽的四阶估计](bubble-weighted-pairing.md)给 $(n+1)d_{R_n}\gtrsim_\epsilon J_N$，可与该事件同取。平面删键结论还给镜像协方差在全部晚宽上一致有正下界；故[单档噪声与原四阶比较 (6)](record-scale-pairing.md)适用同一预定 $\eta$，其选择与所保留泡权比例无关。这给出 (2)。

## 原轴向二点对正常数增益的检验

再用[原轴向抽宽](shell-readout.md)的 $B(R)=1+\int_1^R r^2q(\lfloor r\rfloor)^2dr$，在 $1\le R\le L$ 以 $d\log B(R)/\log B(L)$ 取期望 $E_L$。若预定单档的正常数增益子列不存在，则对每个固定 $a>1$ 有
\[
 Z_a(R)=a\,q(\lfloor aR\rfloor)/q(\lfloor R\rfloor),\qquad
 E_L Z_a^2\longrightarrow 1/a,\qquad
 \liminf_{L\to\infty}E_L Z_a>2/(1+a).                              \tag{6}
\]
因此超出任一平方矩条件、或均值有子极限至多为 $2/(1+a)$，就推出原单窗固定噪声正常数增益子列。例如 $a=2$ 时的均值门槛为 $2/3$。

确实，单档下界及全程镜像协方差下界使本分支 $d_R\to0$。写 $y=\log R$、$H(y)=B(e^y)$、$b(y)=(\log H(y))'=R^3q(\lfloor R\rfloor)^2/B(R)$（几乎处处）。由 (3) 的同壳比较及反泡估计，$b(y)\asymp v(y)\le C d_{\lfloor R\rfloor}$，故 $b\to0$。对于 $h=\log a$ 有
\[
 b(y+h)/b(y)=a Z_a(R)^2 H(y)/H(y+h).
\]
固定 $h$ 下，$H(y+h)/H(y)\to1$ 一致于晚半轴。$Z_a$ 有界，把上一式乘 $b(y)$ 后积分，移位的边端项为 $O_h(1)$，而 $\log B(L)\to\infty$。得到 (6) 的平方矩等式。

按此实宽抽取的任一切线分布也满足 (1)。在每个 $[y_n,y_{n+1}]$ 上 $b(y)\asymp v_n$，故它的子极限由二幂 $v_n/V_N$ 切线分布与均匀相位 $0\le h\le\log2$ 的联合伸缩推前的常数倍支配。两个端点不满的区间权趋零。从二幂切线到相位 $h$ 的固定倍伸缩保持质量谱在零点有无原子及其在每个正邻域中有无质量。轴向真实格核在分离点的收敛给 $Z_a$ 在任一场切线 $z$ 上的值为 $\int e^{-(a-1)m}\pi_z(dm)$，其中 $\pi_z(dm)=e^{-m}\rho_z(dm)/\int e^{-m}\rho_z(dm)$。此处整体规范在比值中消去。

先按任一实宽极限分布取场律 $z$，再从 $\pi_z$ 独立抽取两枚质量 $M_1,M_2$。平方矩式在全部 $a>1$ 上识别出 $M_1+M_2$ 的 Laplace 变换为 $1/(1+t)$，$t=a-1$。故两质量之和精确服从率一指数律。(1) 使几乎每个 $\pi_z$ 都非退化。对每个 $t>0$，严格条件方差给 $E[e^{-2tM_1}]>E[e^{-t(M_1+M_2)}]=1/(1+t)$；取 $t=(a-1)/2$ 即得 (6) 的均值下界。若下极限等于门槛，可以就该截止子列取实宽切线分布，严格不等式再次排除相等。

## 同宽弱场压强的定量检验

写 $b_r=(\operatorname{Var}\sum_x f(x/r)\sigma_x)^{-1/2}$，$P(h)$ 为原格均匀外场相对零场的每站压强，$K_r^{\rm mag}=r^3P(b_r)$。取平面删键定理中任一可用的下增长指数 $\gamma=1+\epsilon_0\le2$。有同宽界
\[
 d_r\ \ge c(1+K_r^{\rm mag})^{-(9-\gamma)/\gamma},\qquad
 G_\eta(r)\ \ge c(1+K_r^{\rm mag})^{-2(9-\gamma)/\gamma}.             \tag{7}
\]
因此只需 $\liminf_{r\to\infty} K_r^{\rm mag}<\infty$ 就有固定精度的正常数增益子列。缺口趋零的每一条宽列都需要按 (7) 支付发散的同宽压强。

为证，取边长 $Lr$ 的格点立方，$L\ge1$ 为整数，用均匀场 $b_r$ 读立方总磁化 $S=b_r\sum_{x\in Q}\sigma_x$。盒中内半部逐壳求和给 $E S^2\ge cL^3\chi_{Lr}/\chi_r$。用至多 $CL^3$ 枚入口窗的格平移盖住立方，每个站至少处在一枚平移窗的正平台上。由四点截断核定号、[四个非负磁源的 Hölder 界](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md)和平移不变，$-\kappa_4(S)\le C L^{12}d_r$。具体地，展开平移之和的四次型，其每一项至多是四枚单窗缺口的几何平均。Lee–Yang 乘积及 $\log(1+x)\ge x-x^2/2$ 给 $\log E e^S\ge E S^2/2+\kappa_4(S)/24$；可能的纯高斯指数因子只贡献二次项。将同样立方平铺后用 FKG 和热力学极限，得 $\log E e^S\le |Q|P(b_r)$。[均匀场的平铺比较 (3) 与磁窗乘积](../../critical-3d-ising-uniqueness-scale-path/work/magnetic-pressure-scale.md)

所以每个整数 $L$ 同时满足
\[
 K_r^{\rm mag}\ge c\,\chi_{Lr}/\chi_r-C L^9d_r\ge c'L^\gamma-C L^9d_r.
\]
在 $d_r$ 小时取 $L$ 为小常数乘 $d_r^{-1/(9-\gamma)}$ 的整数近似，代回即得 (7) 第一式；其余 $d_r$ 由调整常数吸收。第二式用所有晚宽均适用的同一档镜像噪声。何种实际宽列具有有界同宽压强仍待判定。
