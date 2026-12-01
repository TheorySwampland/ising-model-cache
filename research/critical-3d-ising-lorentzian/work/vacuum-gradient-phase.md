# 无限时间原真空中的反足磁相位与指定真能带

取有限自由横截面 $\Gamma$，原一步正转移 $T=e^{-H}$，严格正归一真空 $\Omega$，$P(n)=\operatorname{Tr}T^n$。时间先延至全整数，期望使用**无限长自由圆柱的原零场真空**。在 $0\to1$ 的单个切口上，$X=(\sigma_{x,1}-\sigma_{x,0})_{x\in\Gamma}$。在 $n\to n+1$ 上取镜像 $Y=-F^-$。定义真正用原自旋读取的复观测量
$$
         A_k(X)=\exp\{\tfrac12\beta\|X\|^2+i k\cdot X\},
                       \qquad k\in\mathbb R^{|\Gamma|}.
$$
反射侧对复数取共轭。对于 $q(r)=r^{-p}\ell(r)$、$1<p<3/2$、固定宽比 $L\asymp Mn$，能选择一张确定的 $k=k_{\Gamma,n}$，使
$$
 \begin{split}
 R_\Omega(k)&=\frac{E_\Omega[A_k(X)\overline{A_k(Y)}]}
                         {|E_\Omega A_k(X)|^2}\ge P(n)/2,\\
 R_{\rm G}(k)&=1+o_M(1).
 \end{split}                                                        \tag{1}
$$
$R_{\rm G}$ 使用与同一无限时间圆柱**完整磁协方差**匹配的中心 Gaussian，自身分母也取该 Gaussian 的单切口均值。分子、分母的原来源均为真空；$n$ 周热迹只在证明中用来选择探针。下面可将第一行的质量进一步安放在指定真实外能带。

## 两枚相位门与真空中间的真实转移

取独立 $k_x\sim N(0,\beta)$ 的乘积律 $\gamma$。方差归一的转移保持 $T\preceq I$，单站 $e^{\beta st}=e^\beta E e^{ik_x(s-t)}$，因此有正秩一分解
$$
    T=\int |v_k\rangle\langle v_k|\,d\gamma(k),\qquad
    v_k(s)=b(s)e^{i k\cdot s},
$$
$b>0$ 为含原横向半层及常数的同一实向量。对一枚切口乘 $A_k$ 后的时间核为 $|v_{-k}\rangle\langle v_{-k}|$，因为其正因子恰消去原时键的 $e^{-\beta\|X\|^2/2}$。$k\mapsto-k$ 保持所有下式，可统一用 $v_k$。记
$$
 a_j(k)=\langle v_k,T^{j-1}v_k\rangle,\qquad
 a_\infty(k)=|\langle \Omega,v_k\rangle|^2 .
$$
单切口真空均值为 $a_\infty(k)\ge0$，两切口真空均值为 $a_\infty(k)a_n(k)$。因此 $R_\Omega(k)=a_n(k)/a_\infty(k)$。$a_\infty$ 几乎处处为正；其平方根的复 Fourier 和为有限三角多项式，在原点严格为正，故零集 Lebesgue 零测。且
$$
        \int a_\infty\,d\gamma=1,\qquad \int a_n\,d\gamma=P(n).
$$
于是概率 $a_n d\gamma/P(n)$ 给 $a_n/a_\infty<P(n)/2$ 的份额至多 $1/2$。[单切口的正秩一分解](gradient-film-weak-precision.md#原零场同一覆盖边际的反足梯度母函数下界)

这个门也可以只用每次两个相邻格层上的普通线性磁源作退火测量。在该侧独立抽 $w_x\sim N(0,\beta)$，使用 $\exp[(w+i k)\cdot X]$，两次测量用独立 $w$。因为 $E_w e^{w\cdot X}=e^{\beta\|X\|^2/2}$ 对任意实 $X$ 成立，Ising 和匹配 Gaussian 两模型使用完全相同的操作。时间位置与相位 $k$ 确定，实磁场的空间系数仍需局部随机化。也可在同一零场构形上直接计算 $A_k$。

## 相同真空协方差的 Gaussian 读数

令 $H_0=\operatorname{Cov}_\Omega(X,X)$、$D=\operatorname{Cov}_\Omega(X,Y)\succeq0$。由真空正谱，
$$
   \operatorname{Tr}D\le C |\Gamma|q(n)/n^2=o_M(1).
$$
逐站的谱积分含 $e^{-(n-1)E}(1-e^{-E})^2$，上盖 $C n^{-2} e^{-nE/2}$ 后用自由圆柱 GKS 即得。有限热圈的切口协方差上界在固定 $\Gamma$ 送时间周长到无穷，给两个切口的和、差协方差 $H_0\pm D\preceq c_\beta I$，$c_\beta=2/\sinh(2\beta)<1/\beta$。写 $S(A)=A(I-\beta A)^{-1}$，有
$$
  \log R_{\rm G}(k)=\log R_{\rm G}(0)+k^\mathsf T B k,\qquad
    B=S(H_0)-S(H_0-D)\succeq0,\quad \operatorname{Tr}B\le C_\beta\operatorname{Tr}D .
                                                                    \tag{2}
$$
确实在以两侧 $\exp(\beta\|X\|^2/2)$ 倾斜后，原归一差通道是 $S(H_0-D)$，独立边际相应为 $S(H_0)$。对正定逆函数差在 $H_0-sD$ 上积分即得 $B$ 的符号及迹上盖。$\log R_{\rm G}(0)$ 是 $-\log\det(I-\beta A)$ 在 $A=H_0$ 向 $\pm D$ 两侧的中心二阶差的一半，故
$0\le\log R_{\rm G}(0)\le C_\beta\|D\|_{\rm HS}^2$，以 Hessian 中两个逆的统一范数支付。[严格的原单步梯度红外常数](gradient-film-weak-precision.md#用相同覆盖边际检查完整的负耦合终点)

在 $a_n d\gamma/P(n)$ 下，$k$ 的二阶矩阵为 $\beta I-\beta^2\operatorname{Cov}_{B_n}(F,F)\preceq\beta I$。这是 Gaussian Fourier 核的两次导数
$E[k_i k_j e^{ik\cdot F}]=(\beta\delta_{ij}-\beta^2 F_iF_j)e^{-\beta\|F\|^2/2}$，再接回原 $n$ 周的迹。故除去 $o_M(1)$ 的概率后，$k^\mathsf T B k=o_M(1)$。与上节的概率份额相交即得 (1)。

## 指定外能带仍保留真实响应

给定宏观能带 $I\subset[0,A]$、$A=A_M<\infty$，可同时限定全局自旋翻号奇偶。$Q$ 为指定能带 $nH\in I$ 及所需对称扇区的联合正交投影，假设 $P_I(n)=\operatorname{Tr}(Q T^n)>0$。即使 $Q$ 的矩阵元有符号，下述结论仍成立。有一张 $k$ 满足 (2) 的 Gaussian 小性，且
$$
 \frac{\|Q T^{(n-1)/2} |v_k\rangle\langle v_k|\Omega\|^2}
      {|\langle\Omega,|v_k\rangle\langle v_k|\Omega\rangle|^2}
       =\frac{a_{n,I}(k)}{a_\infty(k)}\ge\tfrac12 P_I(n),\qquad
             a_{n,I}(k)=\langle v_k,Q T^{n-1}v_k\rangle .            \tag{3}
$$
证明取新概率 $a_{n,I}d\gamma/P_I(n)$。仍有至少 $1/2$ 的份额满足所需比值。对任意单位横向向量 $z$，置 $Z_z=\sum z_i Z_i$。Fourier 二次导数在 $T$ 的本征态 $r$ 中给
$$
 \frac{\int (z\cdot k)^2 |\langle r,v_k\rangle|^2\,d\gamma(k)}
      {e^{-E_r}}
  =\beta-2\beta^2\sum_l(1-e^{E_r-E_l})\,|\langle r,Z_z l\rangle|^2 .
$$
这是将 $[Z_z,[Z_z,T]]$ 放在态 $r$ 所得的恒等式。若 $r$ 在 $Q$ 中，右侧至多 $\beta+2\beta^2(e^{A/n}-1)\langle r,Z_z^2r\rangle$。按 $B$ 的谱方向乘权求和；$\sum_{ij} B_{ij}Z_iZ_j\preceq |\Gamma|\|B\|I$ 因为所有 $Z_i$ 可共同对角化。故新概率给
$$
 E(k^\mathsf T B k)\le\beta\operatorname{Tr}B+
               2\beta^2(e^{A/n}-1)|\Gamma|\|B\|=o_M(1).
$$
这里 $\|B\|\le\operatorname{Tr}B=O_M(q(n))$，附项最多 $O_M(nq(n))\to0$，正好用到 $p>1$。删去坏集后仍可选择 (3) 的表。

若 $0\notin I$，Gaussian 在热缓冲后的**全部**非真空能带中的对应归一质量至多 $R_{\rm G}(k)-1=o_M(1)$。时间平移的反射正重建给这个质量正谱；单边期望提供单位真空份额。对指数权可先截到有界幅度，随后在这一正分离的反射半范数中取极限。两切口 Gaussian 的正积分由 $1-\beta c_\beta>0$ 保证，占优收敛许可撤去截断。因此可给实际 $nH$ 的谱乘一枚平滑紧支撑截止，取在 $I$ 上为一并避开零。该截止乘热缓冲可由真正实时间的 Fourier 脉冲作用在这个切口观测上实现。若用 $nH$ 的宏观单位，热段乘子为 $e^{-(n-1)\omega/(2n)}$；对 $I$ 固定时相应 Schwartz 时间测试一致可控。

在 Riesz 磁化取高斯的候选切向，已有构造在 $nH\asymp M^2\log M$ 的一枚真实能窗给 $P_I(n)\ge\exp(c M^2\log M)$ 的尺度下极限。取固定奇数占据阶的子集列可选奇扇区；这里阶数按 $M^2\log M$ 取最近奇数，在每个预先固定的 $M$ 有限。于是原无限时间真空、独立两层相同边际的 Gaussian 和真实外能窗可同时识别。尚需把切口的逐格二次因子或等价的退火磁场改成题面方差归一下的固定普通磁脉冲，并在横向热力学耗尽中控制这张空间表。[真实广延能窗内的磁热迹](finite-magnetic-entropy.md)

也可让每个 $k_x$ 只取四个依赖原温度的固定值。选 $0<\theta_1<\tfrac12\arccos(e^{-2\beta})<\theta_2<\pi/4$，在 $\pm\theta_1,\pm\theta_2$ 上取对称概率使 $E\cos(2k)=e^{-2\beta}$。对 $F=0,\pm2$ 它与原 Gaussian Fourier 权精确给同一个 $T$。还可一次选择两角避免所有所用有限截面和相位表的真空均值为零。每个固定表的 $\langle\Omega,v_k\rangle$ 对这两个变量实解析，且在两角同为零处严格为正，故在所给开矩形内的零集是零测；有限格截面与表的可数并仍零测。对这种局部律，$E[k e^{ikF}]/E e^{ikF}=i aF$，$E[k^2 e^{ikF}]/E e^{ikF}=b_0+b_1F^2$，常数有限。对 $i\ne j$ 分解局部平均，平方矩的额外对角算子仅为 $(b_1+a^2)\sum_i z_i^2[Z_i,[Z_i,T]]$。在能量 $E_r\le A/n$ 的归一本征态中，除以 $e^{-E_r}$ 后每个本站双交换子绝对值至多 $2(1+e^{A/n})$，因为 $Z_i^2=I$。其余项保留上面的 $-a^2[Z_z,[Z_z,T]]$。因此 (3) 使用的相位二阶界只改常数。这给同一个 Gaussian 对照、同一能带的一张逐站取值有界的确定相位表。

## 以一次真空相位采样恢复整份外能谱

用原连续 Gaussian Fourier 参考 $\gamma$，取真正的真空输出 $d\nu_\Omega(k)=a_\infty(k)d\gamma(k)$。它是正算子值测量 $T^{-1/2}|v_k\rangle\langle v_k|T^{-1/2}d\gamma(k)$ 在 $\Omega$ 的输出。给相位门所制备的向量 $\psi_k=|v_k\rangle\langle v_k|\Omega/a_\infty(k)$；其真空分量为一。于是有算子恒等式和任一真实能带的精确谱式
$$
   \int |\psi_k\rangle\langle\psi_k|\,d\nu_\Omega(k)=T,\qquad
   \int\|Q T^{(n-1)/2}\psi_k\|^2\,d\nu_\Omega(k)
                                   =\operatorname{Tr}(Q T^n).        \tag{4}
$$
这是有限截面、无限时间原真空的陈述。亦即以同一相位分布平均 $\psi_k$ 的实时间自相关，其谱测度是原态密度乘 $e^{-E}$。先前 (1)、(3) 另给预先固定一张表的选取方法。

对匹配 Gaussian 也使用**同一份** $\nu_\Omega$。则在热缓冲 $(n-1)/2$ 后，对各个 $k$ 用该模型自己的单边均值归一，全部非真空谱质量之和满足
$$
               \int(R_{\rm G}(k)-1)\,d\nu_\Omega(k)=o_M(1).           \tag{5}
$$
在任一有限长 $j$ 的相位律 $a_j d\gamma/P(j)$，移动原 Gaussian Fourier 变量给
$E e^{h\cdot k}=e^{\beta\|h\|^2/2} E_{B_j}e^{i\beta h\cdot F}\le e^{\beta\|h\|^2/2}$；送周期至无穷即得 $\nu_\Omega$ 的同一上盖。将 (2) 的 $k^\mathsf T B k$ 以独立标准 Gaussian 线性化，得 $E_{\nu_\Omega}e^{k^\mathsf T B k}\le\det(I-2\beta B)^{-1/2}=1+O(\operatorname{Tr}B)$ 于充分大 $n$。结合 $R_{\rm G}(0)$ 的上盖给 (5)。原 (4) 与匹配 (5) 因而在同一真实采样率、同一指定谱窗、相同的原线性脉冲或二次因子下具有不同的热谱预算。式 (4) 中的单边归一可很小，平均恒等式本身没有给出相位响应在 $\nu_\Omega$ 下的典型下界。
