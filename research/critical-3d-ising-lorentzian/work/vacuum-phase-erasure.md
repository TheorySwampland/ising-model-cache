# 只保留部分切口相位时真空能谱的损失

沿用[无限时间真空相位实验](vacuum-gradient-phase.md)。横截面有限，$T=e^{-H}$ 的最大本征值归一为一，真空为严格正的 $\Omega$。从该真空的同一相位概率 $d\nu=a_\infty(k)d\gamma(k)$ 产生切口数据。设只留预选的 $S\subset\Gamma$ 上的连续相位，$m=|S|$。以下允许用这些完整数值作任意非线性后验。把未留的相位按真实条件律平均，得到原来归一制备向量 $\psi_k$ 的条件期望 $\psi_S(k_S)=E_\nu[\psi_k\mid k_S]$。若 $Q_-$ 表整个翻号奇空间，则对任意 $0<s<1/2$ 及 $n\ge2$，
$$
       \int\|Q_- T^{(n-1)/2}\psi_S(k_S)\|^2\,d\nu
                          \le C_{\beta,s}^{m}\,n^{-s}.               \tag{1}
$$
常数与所选点的位置、相互距离及截面边界无关。任意奇能窗都适用。因而保留 $o(\log n)$ 个任意位置的完整相位时，整份奇热质量趋零。若每个横点各自以概率 $\rho$ 留下，另提供独立掩码，(1) 的常数项改为 $(1-\rho+\rho C_{\beta,s})^{|\Gamma|}$。这些结论不要求临界幂律。只在每格作任意单变量读取再线性组合，即使可用全截面，也有下文更强的上界。

## 两时间格层上的反对称流

记 $v_k$ 为原 Fourier 向量，$M_S=E_{\gamma_{S^c}}|v_k\rangle\langle v_k|$，$a_S=\langle\Omega,M_S\Omega\rangle$。按真实测量律作条件期望正好给
$$
 \psi_S=M_S\Omega/a_S,\qquad d\nu_S=a_S d\gamma_S.
$$
在原转移的自旋表象中，$M_S(s_0,t_0)=T(s_0,t_0)A_{k,S}(F)$，其中 $F=t_0-s_0$，$A_{k,S}(F)=\exp[\beta\|F_S\|^2/2+i k_S\cdot F_S]$，相位正负可按 Fourier 约定同时更换。全局翻号送 $F$ 到 $-F$。因此 $M_S\Omega$ 的翻号奇部只由一个实反对称函数 $g(s_0,t_0)=-g(t_0,s_0)$ 乘 $iT(s_0,t_0)$ 给出，$|g|\le e^{2\beta m}$。

取真实真空相邻切片律 $d\mu(s_0,t_0)=\Omega(s_0)T(s_0,t_0)\Omega(t_0)$。对实本征态 $l$ 写 $f_l=l/\Omega$、$Tl=\lambda_l l$。对任意反对称 $g$，矩阵 $K_g(s_0,t_0)=T(s_0,t_0)g(s_0,t_0)$ 满足
$$
  \langle l,K_g\Omega\rangle
               =\tfrac12 E_\mu[(f_l(s_0)-f_l(t_0))g(s_0,t_0)] .
$$
$\{(f_l(s_0)-f_l(t_0))/\sqrt{2(1-\lambda_l)}:\lambda_l<1\}$ 在 $L^2(\mu)$ 正交归一。故 Bessel 不等式及
$\sup_{0\le\lambda\le1}\lambda^{n-1}(1-\lambda)\le C/n$ 给出
$$
                \|Q_-T^{(n-1)/2}M_S\Omega\|^2\le C e^{4\beta m}/n. \tag{2}
$$
这一步只用两层方向相反。后验正规化另有小分母，不能直接在 (2) 后作除法。

## 实际局部相位密度可积的逆幂

物理转移有 $T=D K_0^{\otimes|\Gamma|} D$ 的分解，$D>0$ 为半层对角阵，含归一常数，$K_0(s,t)=e^{\beta st}$。令 $U=T^{-1/2}D(K_0^{1/2})^{\otimes|\Gamma|}$；$UU^*=I$，在有限等维空间为酉。于是 $T^{-1/2}M_S T^{-1/2}$ 由 $U$ 共轭后，是 $S$ 上各单格相位效应 $E(k_x)=|w_{k_x}\rangle\langle w_{k_x}|$ 与其余单位的张量积，$\int E(k)d\gamma_1(k)=I$。在局部自旋翻号的和、差基中，相位向量是
$$
   w_k=\left(\frac{\sqrt2\cos k}{\sqrt{1+e^{-2\beta}}},
           \frac{i\sqrt2\sin k}{\sqrt{1-e^{-2\beta}}}\right)
$$
至相同 Fourier 符号。故 $\|M_S\|\le C_\beta^m$，而 $M_S\succeq0$，从而 (2) 左边另有 $C_\beta^m a_S$ 上盖。

任给其它已读相位，下一格的条件密度相对于 $N(0,\beta)$ 为 $p(k)=\operatorname{Tr}(\rho E(k))$，其中 $\rho$ 是一枚正的迹一二态密度阵。$p$ 是 $(\cos k,\sin k)$ 的实正二次型，且 $\int p\,d\gamma_1=1$。其较大本征值至少为一，所以有某个 $\theta$ 使 $p(k)\ge\cos^2(k-\theta)$。Gaussian 折回一周期后密度有界，故任意 $0<s<1/2$ 有 $\int p^{-s}d\gamma_1\le C_{\beta,s}$ 一致于实际条件态。依次写联合密度为条件密度之积，从末格向前积分得到
$$
                       \int a_S(k_S)^{-s}d\gamma_S\le C_{\beta,s}^m. \tag{3}
$$
零集不妨忽略。把 (2) 和 $C_\beta^m a_S$ 两上盖取 $s,1-s$ 次乘积，再除以 $a_S$ 并以 $\gamma_S$ 积分，便得 (1)。逆密度的处理允许剩余未观测相位同已读值高度相关。

## 全横截面上逐点任意处理后的线性包络

仍用连续相位。令 $\mathcal A$ 为 $L^2(\nu)$ 中所有 $\sum_x h_x(k_x)$ 的闭线性包络，仅保留全局反相 $k\mapsto-k$ 的奇部分。每个 $h_x$ 可任意，不限于线性或有界次数。设 $l$ 遍历实翻号奇本征态，$Tl=\lambda_l l$，$g_l(k)=\langle l,\psi_k\rangle/\sqrt{\lambda_l}$ 是原相位的单位谱得分。若 $\Gamma$ 连通且至少含两个点，有
$$
            \sum_{l\ {\rm 奇}}\lambda_l^n\|P_{\mathcal A}g_l\|_\nu^2
             \le C_\beta\sum_{x,l}\lambda_l^{n-1}(1-\lambda_l)^2
                                      |\langle l,Z_x\Omega\rangle|^2
             \le C_\beta |\Gamma|q(n)/n^2.                            \tag{4}
$$
后式用临界原轴磁腿，或直接保留中间的准确反足二阶差。即便单点函数各自随尺度变化并联合选最优的线性回归，正则 $p>1$ 的固定宽比仍给 $o_M(1)$。

可先取实奇 $h_x$，复系数再作复化；整体奇投影使每个单点函数只留其奇部。记 $\alpha=e^{-2\beta}$、$a_x=(2\alpha)^{-1}\int h_x(k)\sin(2k)\,d\gamma_1$。由于 $F_x$ 只有 $0,\pm2$，将其余相位求和后 $h_x$ 的未归一转移是 $\pm i a_x[Z_x,T]$。故奇态的分析系数满足
$$
   |\langle g_l,\sum h_x\rangle_\nu|
     =\frac{1-\lambda_l}{\sqrt{\lambda_l}}
                            \left|\sum_x a_x\langle l,Z_x\Omega\rangle\right|.
$$
还需控制单点函数联合后的真输出范数，以免逆协方差放大。

在上节酉坐标中，$\sigma=U^*|\Omega\rangle\langle\Omega|U$ 是实际测量输入。各单格约化态 $\sigma_x$ 在和、差基中对角，因 $U$ 对易全局翻号。写 $\kappa_x=\Pr_\mu(|F_x|=2)=(1-G_\Gamma((x,0),(x,1)))/2$。其一格相位密度为 $1-\kappa_x+\kappa_x\cos(2k)/\alpha$。在 $k=\pi/2$ 读相位密度得
$$
   (\sigma_x)_{--}=\tfrac{1-\alpha}{2}
                           (1-\kappa_x-\kappa_x/\alpha).
$$
本站有横向邻点时，除直接时间键以外还有绕邻近方格的三键路。仅保留这两条并行路径，由 GKS 得纵向近邻关联至少 $(t+t^3)/(1+t^4)>t$，$t=\tanh\beta$。这使 $\kappa_x\le \alpha/(1+\alpha)-c_\beta$。在 $k=0$ 的密度也有固定正下界，因此 $\sigma_x\succeq c_\beta I$，边缘点同样成立。

设 $A_x=\int h_x E\,d\gamma_1$、$B_x=\int h_x^2 E\,d\gamma_1$。$A_x$ 在局部和、差基中为固定非零实常数乘 $a_x$ 与 Pauli $Y$ 阵，因奇性仅留虚的非对角项。产品测量给精确二次范数
$$
    \|\textstyle\sum h_x\|_\nu^2
       =\operatorname{Tr}\,\sigma(\textstyle\sum A_x)^2
                         +\sum_x\operatorname{Tr}\sigma_x(B_x-A_x^2).
$$
$B_x-A_x^2=\int (h_x I-A_x)E(k)(h_x I-A_x)\,d\gamma_1\succeq0$。对固定 $A_x=a'Y$，其迹逐 $k$ 以所有实标量 $h_x(k)$ 取最小，得下界
$(a')^2\int\|w_k\|^2[1-(\langle w_k,Yw_k\rangle/\|w_k\|^2)^2]d\gamma_1$；该积分严格正，因为一开段的相位向量不是 $Y$ 本征态。结合 $\sigma_x$ 的下界，有 $\|\sum h_x\|_\nu^2\ge c_\beta\sum_x a_x^2$。对上述分析系数取投影范数再按 $l$ 加和即得 (4)。此处完整保留局部读数的真实测量噪声。

## 压缩相位的角频门槛

对任意列正交实阵 $W$，$W^\mathsf T W=I_j$，只读取 $Y=W^\mathsf T k$。$W$ 可以每个尺度重新选择并覆盖整个横截面。给一个实或复读取函数 $h(Y)$，其制备向量为 $M_h\Omega=\int h(Y)\psi_k\,d\nu$，其中 $M_h=\int h(W^\mathsf T k)|v_k\rangle\langle v_k|d\gamma$。对单角频 $h(Y)=e^{i t\cdot Y}$，
$$
       \|Q_-T^{(n-1)/2} M_h\Omega\|^2
                                       \le C n^{-1}e^{\beta\|t\|^2}. \tag{5}
$$
实为两枚普通磁源的真转移。Gaussian Fourier 移动给其切口乘数 $e^{-\beta\|t\|^2/2}e^{\pm\beta(Wt)\cdot F}$。其翻号奇部分是两个相邻时间层的反对称流；在 $L^2(\mu)$ 的平方范数至多 $e^{\beta\|t\|^2}$，用原完整时间差的 Gaussian 母函数上盖即可。再用 (2) 的散度谱估计给 (5)。若 $h$ 为总变差至多 $B_0$、支在 $\|t\|\le b$ 的 Fourier 测度的逆变换，对 $t$ 积分即给 $C B_0^2e^{\beta b^2}/n$。固定 Fourier 预算保留正奇热质量，至少要允许平方角频达 $c\log n$。

## 一枚真实切口消除局部范数的非零饱和点

对上面的产品相位测量，记 $\widehat E(v)=\int e^{iv\cdot k}\,T^{-1/2}|v_k\rangle\langle v_k|T^{-1/2}\,d\gamma$。在真实真空有一条全幅严格界
$$
             \|\widehat E(v)\Omega\|\le e^{-c_\beta\|v\|^2}
                              \qquad(v\in\mathbb R^{|\Gamma|}).      \tag{6}
$$
单格精确算子范数在 $v_i=\pm2$ 可以取一；需要使用真实相邻切片律得到 (6)。

在局部极分解的坐标中，为单格定义 $a_s=e^{-\beta/2}K_0^{1/2}|s\rangle$，$s=\pm1$。它们为单位向量，$\langle a_s,a_{s'}\rangle=1$ 或 $e^{-2\beta}>0$。令局部分析等距嵌入 $J$ 满足 $J a_{\pm}=e^{\pm ik}$，可由单格 Fourier 分解直接定义。单格相位乘子 $B(t)=J^*e^{itk}J$，全局 $\widehat E(v)$ 与 $\bigotimes_i B(v_i)$ 酉等价。其单格范数恰为 $e^{-\phi(\beta t)}$，$\phi(b)=b^2/(2\beta)-\operatorname{arsinh}(\sinh^2 b/\sinh(2\beta))$，由平移 Gaussian 核及单步范数公式得到。已知 $\phi(\beta t)\ge c_\beta\operatorname{dist}(t,\{0,\pm2\})^2$。故在 $\pm2$ 固定小邻域之外，$\|B(t)\|\le e^{-c' t^2}$。[单格范数的三个等号点](antipodal-gradient-pulse.md#任意有限秩线性梯度耦合在完整端点的上盖)

当 $t=2$，$e^{itk}$ 把 $e^{-ik}$ 移入等距嵌入的值域，故 $B^*B a_-=a_-$；它把 $e^{ik}$ 移成 $e^{3ik}$，后者不在 $\operatorname{span}\{e^{-ik},e^{ik}\}$，所以 $\|B a_+\|<1$。在 $t=-2$ 交换两号。因此
$$
        r_{ss'}(t)=\langle a_s,B(t)^*B(t)a_{s'}\rangle/
                                          \langle a_s,a_{s'}\rangle
$$
在饱和点有三项恰为一，余下一枚对角项至多 $1-\eta_\beta$。由连续性，在足够小的固定饱和邻域全部 $|r_{ss'}|\le1+\epsilon$，而指定的对角项仍至多 $1-\eta_\beta/2$。

证明 (6) 时，先用正算子序将所有不在上述邻域的因子 $B^*B$ 换为其范数平方乘单位阵。在余下站点上把 $U^*\Omega=(K_0^{1/2})^{\otimes|\Gamma|}D\Omega$ 展为 $\bigotimes_i a_{s_i}$ 的正线性组合。两个展开系数乘局部 Gram 的乘积，正好给真空相邻层律 $\mu(s,s')$。故余下乘积的真期望在绝对值上至多为 $E_\mu\prod_i|r_{s_i s'_i}(v_i)|$。每个指定站在给定其余所有站的两层自旋后，对角坏号所需的两个确定自旋值有统一正条件概率 $\delta_\beta$。可先条件原无限柱的其它全部自旋用两站有限能，再减少条件集合。取 $\epsilon<\delta_\beta\eta_\beta/4$；逐个条件积分，每个近饱和站均至多付 $1-c''_\beta$。这些站的 $|v_i|$ 落在固定有界区间，合并先前的范数界即得 (6)。挪换求积顺序不要求各真实自旋独立。

对一枚单切口的全幅实磁差母函数，这还给
$$
       E_\Omega e^{b\cdot F}
              \le\exp\left[(1/(2\beta)-c'_\beta)\|b\|^2\right].
                                                                    \tag{7}
$$
事实上 $\langle\Omega,\widehat E(v)\Omega\rangle=e^{-\beta\|v\|^2/2}E_\Omega e^{\pm\beta v\cdot F}$。若把真空换成任一周期 $j\ge3$ 的热膜，同一论证用 $U^*T^jU/P(j)=(K_0^{1/2})^{\otimes|\Gamma|}D T^{j-1}D(K_0^{1/2})^{\otimes|\Gamma|}/P(j)$；其两层展开仍为真实热膜相邻层 Gibbs 律。因此该单切口严格上盖对周期同样一致。它仅使用这一枚时间切口的场。

## 任意有界的少方向联合解码

对每个固定 $j$，包括允许 $W$、$h$ 都随 $n$ 改变时，
$$
 \sup_{W^\mathsf T W=I_j}\,
  \sup_{|h|\le1}\|Q_- T^{(n-1)/2}M_{h(W^\mathsf Tk)}\Omega\|^2
                                      \longrightarrow0.              \tag{8}
$$
式中 $M_{h(W^\mathsf Tk)}=\int h(W^\mathsf Tk)|v_k\rangle\langle v_k|d\gamma$。$h$ 可为任意可测的复值读取。因而任意固定数量、方差规范的线性相位压缩都不能用一次有界输出保住正份额的真空奇热质量。这个结论不要求 $W$ 空间光滑或各站小权。

在 $\mathbb R^j$ 上定义 Hilbert 值有限测度
$$
   d\mathcal B(y)=Q_-T^{(n-1)/2}
               \int_{W^\mathsf Tk\in dy}|v_k\rangle\langle v_k|\Omega\,d\gamma .
$$
其特征函数低角频由 (5) 控制，所有角频还由 (6) 给
$\|\widehat{\mathcal B}(t)\|\le e^{-c_\beta\|t\|^2}$，因为 $\int e^{itW^\mathsf Tk}|v_k\rangle\langle v_k|d\gamma=T^{1/2}\widehat E(Wt)T^{1/2}$。向量 Plancherel 给一致于 $W$ 的 Lebesgue 平方密度；先约束 $\|t\|^2\le c\log n$、取 $c<1/\beta$，再对其外的 Gaussian 尾积分，得密度 $L^2$ 范数 $O_j(n^{-\epsilon_\beta})$，可减小 $\epsilon_\beta$ 吸收对数幂。对 $\|y\|\le\sqrt{A\log n}$ 中的任意 $|h|\le1$ 使用 Cauchy–Schwarz。这一区域外，原相位得分 $g_l$ 在 $L^2(\nu)$ 正交归一，所以由 Bessel，测试 $h\mathbf1_{\rm 外}$ 的热范数平方至多 $\nu(\|W^\mathsf T k\|>\sqrt{A\log n})$。真空相位线性形式次高斯且 $j$ 固定，这个量为 $O_{j,A}(n^{-c_\beta A/j})$。取适当固定 $A$ 即得 (8)，亦得到固定 $j$ 的某个幂衰减。上述上盖是一枚实际有界解码的响应；若对所有条件得分先分别放大至任意幅度再取迹，则需要另行控制小的真空测量密度。

还可容许 $j\le c_\beta\log n$，其中 $c_\beta>0$ 为足够小的固定常数，此时 (8) 仍以 $n$ 的某个固定负幂成立。给出维数代价。频率及输出的半径均取 $\sqrt{A\log n}$ 的固定倍数，体积至多 $(C A\log n/j)^{j/2}$。当 $j\le c\log n$ 时，对数不超过 $O(c\log(CA/c))\log n$。频率先取 $A<1/\beta$ 保住 (5) 的负幂，远频平方积分可用 $C_\beta^j n^{-c'_\beta A}$。输出尾则用独立辅助 Gaussian 线性化及真空相位次高斯性，得到 $E_\nu\exp(\|W^\mathsf T k\|^2/(4\beta))\le2^{j/2}$，所以在输出半径 $\sqrt{A'\log n}$ 外付 $2^{j/2} n^{-A'/(4\beta)}$。固定两个半径系数后取 $c$ 足够小，Plancherel 常数给的 $C^j$ 和两份球体积都可吸收。

## 完整连续后验也失去有界奇能带的份额

设 $Q$ 投在 $nH\le A$ 内的任一非空奇能带，$A$ 在每个宽比固定，$P_Q(n)=\operatorname{Tr}QT^n\ge e^{-A}$。对 $Y=W^\mathsf T k$ 保留**完整连续数值**，令
$$
       \mathcal T_Q(W)=E_\nu\|Q T^{(n-1)/2}E_\nu[\psi_k\mid Y]\|^2 .
$$
有 $c_\beta>0$，使
$$
      \sup_{j\le c_\beta\sqrt{\log n},\ W^\mathsf T W=I_j}
                    \frac{\mathcal T_Q(W)}{P_Q(n)}\longrightarrow0. \tag{9}
$$
这里已经按每一份实际的真空报告密度归一，容许无界的最优可积得分及在所有方向上加总。单个低能奇态的热权本身有正下界，因此其相位得分的最优条件投影也趋零。

写 $M(y)dy=\int_{W^\mathsf Tk\in dy}|v_k\rangle\langle v_k|d\gamma$，
$w(y)=\langle\Omega,M(y)\Omega\rangle$，
$b(y)=QT^{(n-1)/2}M(y)\Omega$。实际所求为 $\int\|b(y)\|^2/w(y)\,dy$。三条互补的上盖分别用于通常、小概率和大幅度的输出。

首先 (5)、(6) 的向量 Plancherel 给 $\int\|b\|^2\le n^{-\delta_\beta}$ 对以上维数一致成立；上一节的体积估计还允许更大维数。其次 $\|b\|^2/w\le\|M(y)\|\le C_\beta^j$。后式用完整 POVM 的 Fourier 算子范数 $\exp[-\sum_i\phi(\beta(Wt)_i)]$；其 $\mathbb R^j$ 积分至多 $C_\beta^j$，由三井上盖与紧架 Brascamp–Lieb，Fourier 反演即可。[三井的紧架积分](antipodal-gradient-pulse.md#任意有限秩线性梯度耦合在完整端点的上盖)

最后，由 $M(y)\succeq0$，逐谱态的 Cauchy–Schwarz 使
$\|b(y)\|^2/w(y)\le\sum_{l\in Q}\lambda_l^{n-1}\langle l,M(y)l\rangle$。后者是 $P_Q(n)$ 乘这枚能带**自身**的报告概率密度。对其任一态，原 Gaussian Fourier 移位给
$$
  \frac{\int e^{h\cdot k}|\langle l,v_k\rangle|^2\,d\gamma}{\lambda_l}
     =e^{\beta\|h\|^2/2}
       \frac{\langle l,e^{i\beta h\cdot Z}T e^{-i\beta h\cdot Z}l\rangle}
            {\lambda_l}
     \le e^{A/n+\beta\|h\|^2/2}.
$$
中间是真正的酉共轭，故无须用该能带占全部热态的比例。对 $W^\mathsf Tk$ 线性化平方得在 $\|y\|>R$ 上所占 $P_Q(n)$ 的比例至多 $e^{A/n}2^{j/2}e^{-R^2/(4\beta)}$。这条移位式亦可直接用于选择指定能带的完整相位表。

在 $\|y\|\le R$ 且 $w(y)\ge n^{-\delta_\beta/2}$ 上用第一条上盖，积分趋零。剩余次水平集需估计 Lebesgue 体积，而非仅估计其真空概率。由 (6) 标量 Fourier 反演及配平方，$w$ 有整延拓 $|w(z)|\le C_\beta^j e^{C_\beta\|\operatorname{Im}z\|^2}$；在 $y=0$ 明算有
$$
      w(0)=(2\pi\beta)^{-j/2}E_\Omega e^{\beta\|W^\mathsf TF\|^2/2}
                    \ge(2\pi\beta)^{-j/2}.
$$
在单位方向 $e$ 上取一变量 $f(z)=w(Rze)$、$|z|\le4$。Jensen 公式给 $|z|<2$ 内零点数含重数至多 $N_*=C_\beta(1+j+R^2)$。将这些零点用半径四的 Blaschke 因子除掉。余函数在半径四内的模仍被原来的 $e^{C_\beta(j+R^2)}$ 上盖，在零点处的初值模至少 $w(0)$，并在半径二内无零点。在其对数模上应用 Harnack，半径一内的下界是 $e^{-C_\beta(1+j+R^2)}$。各 Blaschke 因子在半径一内的模至少为对应零点距离乘绝对常数。因此若 $w(Rre)\le n^{-\delta_\beta/2}$、$0\le r\le1$，则 $r$ 必距其中一个零点不超过 $C\exp[-c_\beta\log n/N_*]$；若无零点，在下面的参数内没有这样的 $r$。至多 $N_*$ 个小区间给全部坏半径。乘球面面积及 $R^j$ 后，坏部分的 Lebesgue 量至多
$$
    \exp\left[C_\beta(1+j+R^2)
                 -\frac{c'_\beta\log n}{1+j+R^2}\right].
$$
这里用了 $j$ 维球体积的上盖；例如
$\log_+[(C R/\sqrt j)^j]\le C'(j+R^2)$。取 $R^2=B_\beta(j+\log\log(3+n))$ 使输出尾趋零，然后选 (9) 的 $c_\beta$ 足够小。在此坏集用 $C_\beta^j$ 的第二条上盖，所得积分仍趋零。两枚紧区的绝对误差除以 $P_Q(n)\ge e^{-A}$ 亦趋零，证明 (9)。

## 真实站点抹除及单点可加读数的偶扇区

对保留 $m$ 个真实坐标的 (1)，还能联合控制**整个非真空谱**。写 $Q_{+,*}$ 为除真空以外的翻号偶投影。对正则临界磁腿、$n$ 充分大，有
$$
 \begin{split}
  E_\nu\|Q_{+,*}T^{(n-1)/2}\psi_S\|^2&\le C_{\beta,s}^m q(n)^{2s},\\
  E_\nu\|Q_-T^{(n-1)/2}\psi_S\|^2&\le C_{\beta,s}^m q(n)^s,
                        \qquad 0<s<1/2 .                              \tag{10}
 \end{split}
$$
若 $m=0$ 两式左侧均为零。单站的 $A_{k,S}$ 只是两枚 Ising 自旋的函数，Walsh 系数绝对和由 $C_\beta$ 上盖。各物理站相乘，整个 Walsh 总和至多 $C_\beta^m$；取实偶或虚奇部分保持相应宇称。偶部的非真空反射平方是两枚同温近邻层观测的截断关联。若每边为偶单项式 $\sigma_I,\sigma_J$，其正的截断关联只在源流的并图有某个分量带奇数个 $J$ 源时发生，因而可先抽一条 $i\leftrightarrow j$ 跨组连接并换源。余组在两边均为奇，再抽跨组连接并换源；余下磁矩至多一。于是每对单项式至多贡献 $C(2m)^4 q(n)^2$。对两边均奇的乘积，只做一次跨组换源便得 $C(2m)^2q(n)$。与前述宇称流分解不同，这里只用普通两点的正上盖 $G_\Gamma(z,w)\le C q(n)$，因时间分离至少 $n-1$，横距可任意。将多项式系数的绝对值加回（多项式因子可吸入 $C^m$），就能把 (2) 的逐相位界换成上述 $q(n)^2$ 或 $q(n)$；其余正核及逆密度的证明不变。[跨组磁单项式的实际换源](parity-gap-order.md#逐个接通所有奇数端点分量)

(4) 也能加上所有可加读取的非真空偶分量。对偶的单格 $h_x$，因 $F_x=0,\pm2$，其 Fourier 商恰为实的 $c_x+d_x F_x^2$。在原一步时键上，$F_x^2T$ 即 $2T-2Z_xTZ_x$。因此扣掉真空后它只制备 $d_x$ 乘同一物理纵键积的中心化向量及固定因子。产品 POVM 的附加测量噪声仍给中心化的输出范数平方至少 $c_\beta\sum d_x^2$。确实本地 $A_x-\tfrac12\operatorname{Tr}(A_x)I$ 此时为和、差基中固定对角 Pauli 阵乘 $d_x$ 的非零常系数，可由两种 $F_x$ 取值写出；减去标量不改 $B_x-A_x^2$ 的噪声表达。局部 $\sigma_x\succeq c_\beta I$，而 $w_k$ 在正测度的区间内不在该 Pauli 阵的本征方向上。与 (4) 相同地取投影和迹；两枚中心化原纵键的反射关联由 Lebowitz 至多 $Cq(n)^2$。故全部可加报告（含任意单点无界平方可积函数）的非真空迹至多 $C_\beta|\Gamma|[q(n)^2+q(n)/n^2]$，在固定宽比 $1<p<3/2$ 上趋零。

## 普通磁态的得分与接近完整读取的必要条件

在原横向切片取任意实磁权 $f$，$Z_f=\sum_x f_x Z_x$。把切片 Hilbert 空间等距送入相位得分空间：本征态 $l$ 送到前述 $g_l$，真空送到常数一。$T^{1/2}Z_f\Omega$ 的完整相位得分，至 Fourier 方向的共同符号，是
$$
       s_f(k)=-\tfrac i2\partial_f\log a_\infty(k),\qquad
       \|s_f\|_\nu^2=\langle Z_f\Omega,T Z_f\Omega\rangle.          \tag{11}
$$
确实 $F_0(k)=\langle\Omega,v_k\rangle$ 因全局翻号为实，$a_\infty=F_0^2$，对相位求导恰插入 $Z_f$。在零集上一律用等距的 $L^2(\nu)$ 代表。下面均控制对完整保留信息的最优条件投影。

若 $W$ 有 $j$ 个正交列、$Y=W^\mathsf T k$，则
$$
                   \|E_\nu[s_f\mid Y]\|_\nu^2
                              \le C_\beta^{j+1}\|f\|_2^2 .           \tag{12}
$$
分解 $f=WW^\mathsf T f+f_\perp$。写 $a_W(y)=w(y)/\gamma_{\beta,j}(y)$，此处分母指 $j$ 维 $N(0,\beta I)$ 密度。沿被保留方向求导，及在垂直补空间对 Gaussian 作分部积分，得到
$$
 E_\nu[s_f\mid Y]
     =-\tfrac i2\left(\partial_{W^\mathsf T f}\log a_W(Y)
                  +\beta^{-1}E_\nu[f_\perp\cdot k\mid Y]\right).
                                                                    \tag{13}
$$
直接对有限 Fourier 和积分，零集处依密度加权解释即可。第二项的平方范数至多 $\|f_\perp\|^2/\beta$，因为 $\operatorname{Cov}_\nu(k)\preceq\beta I$。第一项用
$a_W(y)=E_\Omega e^{\beta\|W^\mathsf TF\|^2/2}\cos(y\cdot W^\mathsf TF)\ge0$。
由单切口的严格余量 (7)，对某个 $\delta_\beta>0$ 有 $E e^{(1+\delta_\beta)\beta\|W^\mathsf TF\|^2/2}\le C_\beta^j$，以辅助 Gaussian 线性化并取行列式即可。因此全体 $y$ 上 $|\partial_v^2 a_W(y)|\le C_\beta^{j+1}\|v\|^2$。任一非负二次可微实函数满足 $|\partial_v a|^2\le2a\sup|\partial_v^2a|$，沿直线用二阶上界并优化步长即得。故 $\int |\partial_v\log a_W|^2a_Wd\gamma_{\beta,j}\le C_\beta^{j+1}\|v\|^2$。合并 (13) 即得 (12)。

独立随机丢失相位时有更强的结论。令 $\varepsilon_x\in(0,1]$ 为每个横点的独立丢失率，$S$ 是所留点，掩码也交给读取者。则
$$
       E_S\|E_\nu[s_f\mid k_S,S]\|_\nu^2
                          \le C_\beta\sum_x\frac{f_x^2}{\varepsilon_x}.
                                                                    \tag{14}
$$
掩码与全体原数据独立。设 $g_x=f_x\mathbf1_{x\notin S}/\varepsilon_x$。对每一掩码，$g$ 全支在已丢位置，故 (13) 的平行项为空，条件得分平方范数至多 $\|g\|^2/(4\beta)$。而 $E_S g=f$，各误差 $f_x-g_x$ 独立且均值零，因此
$$
   E_S\|s_{f-g}\|_\nu^2
        =\sum_x f_x^2(1-\varepsilon_x)\varepsilon_x^{-1}
                              \langle Z_x\Omega,T Z_x\Omega\rangle
        \le\sum_x f_x^2(1-\varepsilon_x)/\varepsilon_x .
$$
条件期望收缩，合并两项的平方范数即得 (14)。这里抹去的是原相位输出，余下所有测量可作任意联合处理。

对方差归一且有固定光滑横向形状的普通临界磁脉冲，$\|f\|^2\asymp1/[n^2q(n)]$。一阶热缓冲也可撤去，因为
$\|(I-T^{1/2})Z_f\Omega\|^2\le\langle Z_f\Omega,(I-T)Z_f\Omega\rangle=E_\Omega(f\cdot F)^2/2\le C_\beta\|f\|^2$。所以 (12) 说明任意 $o(\log n)$ 个全截面压缩都丢失这一普通磁方向。由 (14)，若丢失率相同，欲在完整最优后验中保住这一态的固定正份额，还**必须**
$$
                         \varepsilon=O((n^2q(n))^{-1}).            \tag{15}
$$
即便绝大多数相位已按原精度读取，只要 $\varepsilon n^2q(n)\to\infty$，这个原脉冲在剩余数据中的条件范数也趋零。

若改以互不交的小块 $D$ 为丢失单位，同一块内所有位置一起以概率 $\varepsilon$ 丢失，不同块独立。上述误差和改为
$(1-\varepsilon)\varepsilon^{-1}\sum_D\langle Z_{f\mathbf1_D}\Omega,T Z_{f\mathbf1_D}\Omega\rangle$。若各块横向直径至多 $\ell\ge1$，由全格普通磁腿行和上盖得到总费用 $C\varepsilon^{-1}(1+\ell^2q(\ell))\|f\|^2$。因此在正则 $1<p<3/2$ 时，任何固定丢失率、$\ell=o(n)$ 的这种抹除也使原归一磁脉冲完全消失于最优相位后验。此处没有假定保留阵列或相位测量的各个原输出彼此独立。

## 有限强度的普通奇磁脉冲

(14) 可直接用于真正的有界、有限幅度磁相位，而不只是一阶导数。对实数 $t$，
$$
  E_S\left\|E_\nu\left[
       g_{T^{1/2}\sin(tZ_f)\Omega}\mid k_S,S\right]\right\|^2
                 \le C_\beta t^2\sum_x f_x^2/\varepsilon_x .        \tag{16}
$$
这里 $g_v$ 指切片向量 $v$ 在完整相位等距中的得分。若实向量 $h$ 全支在未读坐标上，其正弦振幅至符号为 $[F_0(k+h)-F_0(k-h)]/(2i)$。未读坐标条件积分中，将后项改变量 $k\mapsto k+h$；两项之差成为
$$
  \frac1{2i}\int F_0(k)F_0(k+h)
       [1-\exp(-k\cdot h/\beta-\|h\|^2/(2\beta))]\,d\gamma_{S^c}(k).
$$
条件得分再除以 $a_S$。在其平方的积分中用 Cauchy–Schwarz，第一因子 $\int F_0(k)^2d\gamma_{S^c}$ 恰为 $a_S$，并和分母抵消。求和剩余坐标、再取 $l=k+h$，于是平方范数至多
$$
  \tfrac14 E_\nu[e^z+e^{-z}-2]
       \le \tfrac14(e^{\|h\|^2/\beta}-1),\qquad
      z=l\cdot h/\beta-\|h\|^2/(2\beta).
$$
这里用真空相位反相对称和次高斯性。平方范数本来也不超过一，故对所有 $h$ 可用 $C_\beta\min(1,\|h\|^2)$。对各掩码取 $h=t f\mathbf1_{S^c}/\varepsilon$ 或逐点不同的 $\varepsilon_x$。$\sin$ 是 Lipschitz 常数一的函数，$Z_f$ 在同一时间层彼此对易，所以用 $T^{1/2}$ 收缩及无偏掩码误差的对角方差就得 (16)。同理，一步缓冲与 $\sin(tZ_f)\Omega$ 之差的平方范数不超过 $t^2 E_\Omega(f\cdot F)^2/2$。

因此对同层固定有限枚普通归一平面磁化，若每枚的 $\sum_x f_x^2/\varepsilon_x\to0$，它们的任意固定有界连续翻号奇函数所制备的态也消失于掩码后验。先将真实磁向量截到一枚固定大盒，再把奇函数一致逼近为有限个 $\sin(\sum_j t_j Z_{f_j})$；可在更大盒内作有界连续奇周期延拓后用 Fejér 多项式保持统一幅界，然后使用原磁态紧性控制盒外。对固定奇多项式，绝对磁权的 Wick 偶矩界给统一高矩，允许撤去其幅度截断。这个结论用于同层彼此对易的普通磁化函数。

## Gaussian 噪声及有限角度分箱所需的分辨率

给上述真实相位任意多枚线性报告 $Y=Bk+\xi$，独立 Gaussian 噪声的协方差 $N\succ0$。参考 Gaussian 下 $k\mid Y\sim N(m(Y),V)$，其中
$V=(\beta^{-1}I+B^\mathsf T N^{-1}B)^{-1}$。对所有实际联合解码，
$$
  \|E[s_f\mid Y]\|^2\le\tfrac14 f^\mathsf T V^{-1} f,\qquad
  \|E[g_{T^{1/2}\sin Z_f\Omega}\mid Y]\|^2
             \le\min\{1,(e^{f^\mathsf T V^{-1} f}-1)/4\}.           \tag{17}
$$
在参考条件 Gaussian 内对 (11) 分部，有 $E[s_f\mid Y]=-\tfrac i2E[f^\mathsf T V^{-1}(k-m(Y))\mid Y]$。在真正的数据生成中，$k$ 的线性形式有次高斯代理 $\beta I$，$\xi$ 独立；线性残差 $k-m(Y)$ 的次高斯代理因而为参考残差协方差 $V$。这给第一式。对正弦作 (16) 中同一平移，$k\cdot f/\beta$ 改为 $f^\mathsf T V^{-1}(k-m(Y))$，$\|f\|^2/\beta$ 改为 $f^\mathsf T V^{-1}f$。对 $Y$ 和改变量后的 $k$ 积分时仍为真实的 $k\sim\nu$、$Y=Bk+\xi$，于是第二式由同一残差界得到。即便 $B=I$ 且所有相位都报告，逐格噪声方差 $\tau\gg1/[n^2q(n)]$ 时，归一平面磁化及上节的固定奇函数仍完全消失于最优后验。

将每个 $k_i$ 折到 $\mathbb R/\pi\mathbb Z$ 再读等宽区间标签，宽度为 $\Delta=\pi/b$，$b\ge2$。折回不丢任何相关数据，因为相位效应以 $\pi$ 为周期。对磁化和正弦有
$$
 \|E[s_f\mid\text{全部分箱}]\|^2, \|E[g_{T^{1/2}\sin Z_f\Omega}\mid\text{全部分箱}]\|^2
                                  \le C_\beta\|f\|^2/\Delta^2 .       \tag{18}
$$
因此给所有站点读出不依尺度的有限精度，亦无法恢复原归一磁脉冲。四值**秩一测量本身**和此处从连续物理测量取得的四个区间标签是不同实验；后一种在每箱对原局部相位效应求和。

证明取单箱效应 $E_b=\int_{I_b}E(k)d\gamma_1$，$p_b$ 为折回 Gaussian 的箱概率。该参考密度在一周期有正的上下界。$w_k$ 为固定可逆伸缩的 $(\cos k,i\sin k)$，均匀积分在长 $\Delta$ 的区间上形成的二阶 Gram 矩阵最低本征值为 $(\Delta-\sin\Delta)/2\ge c\Delta^3$。故 $E_b\succeq\varepsilon p_b I$，$\varepsilon=c_\beta\Delta^2$ 可统一取。于是先以概率 $\varepsilon$ 独立标本站为已抹除，并按 $p_b$ 给一枚独立标签；余点取局部 POVM $E'_b=(E_b-\varepsilon p_b I)/(1-\varepsilon)$，最后隐藏掩码。其实际产出恰为分箱实验。

(14)、(16) 的掩码上盖同样适用这张较强的精细实验。说明保留点仪器改变之处。局部复共轭乘和、差基中的 $\operatorname{diag}(1,-1)$ 为反幺正实结构，所有 $w_k$、$E(k)$ 及 $E'_b$ 均受其固定。每个 $E'_b$ 可细分为在该结构下实的秩一向量；揭示细分标签只会增加最优投影。产品极分解坐标中的真空 $U^*\Omega$ 在全局同一实结构下为实，因为 $U$ 为实且对易翻号。给定保留点的这些精细结果后，在全部抹除点先补测原连续相位，随后忘掉这批数值。相应完整真空振幅是实函数；$Z_h$ 若全支在抹除站，在振幅上仍由 $-i\partial_h$ 给出，$\sin Z_h$ 仍由同一相位的反向平移差给出。确实 $U^*T^{1/2}= (K_0^{1/2})^{\otimes|\Gamma|}D$，各 $Z_x$ 与 $D$ 对易；在抹除点的局部 Fourier 行上作用 $Z_x$ 正是求导，保留点的行不涉及该导数。于是 (13) 的垂直项和 (16) 的平移估计逐保留标签不变。最后对所有保留标签求和，抹除点的完整相位边际是原 $\nu$ 在这些坐标上的边际（未条件化的其它 POVM 之和为单位）。其实际二阶矩与次高斯代理仍可用 $\beta I$。对随机掩码作无偏磁权替代即得 (18)。

## 充分精细的有限相位表能保留整份真实能带

微观分箱亦有不依任何谱态的充分条件。若每格角宽为 $\Delta_i\le1$，记 $\mathcal H$ 为全部输出区间；若同位置改成连续相位加独立方差 $\tau_i\le1$ 的 Gaussian 噪声，记为相应输出。对任一归一切片态 $v$ 有
$$
  1-\|E_\nu[g_v\mid\mathcal H]\|^2
       \le C_\beta\sum_i\Delta_i
       \quad\hbox{或}\quad C_\beta\sum_i\sqrt{\tau_i}.               \tag{19}
$$
自恢复完整测量的等距式，左侧是标准 Hilbert 得分的平方损失。按任意正热权对能带内的本征态加总，说明 $\sum\Delta_i=o(1)$ 或 $\sum\sqrt{\tau_i}=o(1)$ 足以在整个真实指定能带保住 $1-o(1)$ 份额。对固定宽比的均匀网格，这给每格 $o(|\Gamma|^{-1})$ 角宽的一套有限字母读取。与 (18) 的必要条件之间尚有尺度差距。

逐个处理位置。先固定其它位置当前的输出；其中已有噪或已分箱者按参考律积分其未见原值。令 $k$ 为待处理的一格。真空振幅 $F_0$ 及目标态的原相位振幅 $F_v$ 在此格都是 $e^{\pm i k}$ 的线性组合；后者按等距约定为 $\sum_l v_l\langle l,v_k\rangle/\sqrt{\lambda_l}$，全空间的 $\int|F_v|^2d\gamma=1$。写 $p=E|F_0|^2$、$q=E[\overline{F_0}F_v]$、$r=E|F_v|^2$，期望只积掉前述其它站的未见量。$p,r$ 在 $k$ 上为非负、仅含 $0,\pm2$ 角频的三角多项式，$q$ 同频且 $|q|^2\le pr$。当前的最优得分正是 $q/p$。令 $U_p=\sup p$、$U_r=\sup r$，若 $p$ 恒零则无须支付。存在 $0\le l\le1$、$\theta$ 使 $p/U_p=l+(1-l)\sin^2(k-\theta)$。因此 $|p'|\le C\sqrt{U_p p}$，$|q'|\le C\sqrt{U_pU_r}$，且 $U_r\le C_\beta\int r\,d\gamma_1$。

取 $0<v\le1$，以 $h_v=q/(p+vU_p)$ 稳定分母。代入这枚二阶三角式并以折回 Gaussian 的有界密度求积，得到
$$
 \int p|q/p-h_v|^2d\gamma_1\le C_\beta U_r\sqrt v,\qquad
 |h_v'(k)|\le\frac{C\sqrt{U_r/U_p}}{v+p(k)/U_p}.
$$
首式利用 $|q|^2\le pr$ 及一周期上 $\int v^2/[v+l+(1-l)\sin^2 k]^2\,dk\le C\sqrt v$。对实移位 $s$，$p(k)\le2p(k+s)+C U_p s^2$；所以
$$
 \int p(k)|h_v'(k+s)|^2d\gamma_1(k)
                     \le C_\beta U_r(v^{-1/2}+s^2v^{-3/2}).
$$
给 $k$ 加独立方差 $\tau$ 的误差时，把 $h_v$ 在测量值上评估，取 $v=\tau$。沿两点间线段积分导数并用 Cauchy–Schwarz，平移误差平方至多 $C_\beta U_r(\tau v^{-1/2}+\tau^2 v^{-3/2})$。若输出为间距 $\Delta$ 的分箱，取 $v=\Delta^2$ 并在格间中心评估；沿 $[-\Delta,\Delta]$ 上盖每份真实格间所需的积分，得 $C_\beta U_r\Delta$。真实后验是最佳均方读数，所以单站减小的信息至多相应的 $C_\beta U_r\sqrt\tau$ 或 $C_\beta U_r\Delta$。对其它报告按参考概率汇总，$U_r$ 的积分最多是总原目标质量 $\int|F_v|^2$ 乘固定常数。每次替换损失的是条件期望平方，逐站迭代并用正交分解即得 (19)。

## 原磁腿精确给出整份相位概率的 Fisher 矩阵

写 $G_0(i,j)=\langle Z_i\Omega,Z_j\Omega\rangle$、
$G_1(i,j)=\langle Z_i\Omega,T Z_j\Omega\rangle$，$C=(G_0+G_1)/2$。令
$$
            t_i=-\tfrac i2\partial_i\log(d\nu/dk)
                          =s_{e_i}+i k_i/(2\beta).
$$
此时求的是相对于 Lebesgue 测度的实际相位概率得分。真实 Gram 完全明确：
$$
       \langle s_f,t_i\rangle_\nu=(C f)_i,\qquad
       \langle t_i,t_j\rangle_\nu=C_{ij}+\delta_{ij}/(4\beta).       \tag{20}
$$
确实 $\langle s_f,s_{e_i}\rangle=(G_1 f)_i$，
$H_0=\operatorname{Cov}_\Omega(F,F)=2(G_0-G_1)$，
$\operatorname{Cov}_\nu k=\beta I-\beta^2H_0$。Gaussian 分部给
$\int k_i\partial_f a_\infty\,d\gamma=(\operatorname{Cov}_\nu(k) f)_i/\beta-f_i=-\beta(H_0f)_i$。代入两个内积得 (20)。每枚 $t_i$ 均在 $L^2(\nu)$，因此无须给密度的零集正下界。

若缺失坐标集为 $D$，则对 $i\in D$ 有 $E_\nu[t_i\mid k_{D^c}]=0$，因 Lebesgue 密度导数在这一完整坐标上积分为零。对任一线性压缩 $W^\mathsf T k$，以相同分部可将 $t_i$ 改为所有 $t_g=\sum g_i t_i$、$W^\mathsf Tg=0$。向这些与读取正交的实际向量投影便得确定的矩阵上界
$$
 \|E_\nu[s_f\mid k_{D^c}]\|^2
       \le f^\mathsf T G_1 f
         -(Cf)_D^\mathsf T(C_{DD}+I/(4\beta))^{-1}(Cf)_D .           \tag{21}
$$
一般线性压缩取相应的压缩 Gram 和向量即可。它可直接就指定孔阵使用，不需随机稀释。

特别地，记 $L_f(\varepsilon)$ 为每格独立以概率 $\varepsilon$ 丢失后 $s_f$ 的总平均平方损失。有限图上对掩码求和，在真正的全报告端点给
$$
          L_f'(0)=\sum_i\|(I-P_{-i})s_f\|^2
                  \ge c_\beta\|Cf\|^2
                  \ge c_\beta\frac{(f^\mathsf T C f)^2}{\|f\|^2}.   \tag{22}
$$
$P_{-i}$ 表只缺第 $i$ 枚时的最优条件投影；各 $C_{ii}\le1$。对方差有正下界的题面归一平面磁脉冲，$f^\mathsf T C f$ 也有正下界，因为 $G_1$ 与 $G_0$ 的差在该方向至多 $C_\beta\|f\|^2$。所以 (22) 的原端点导数至少为 $c n^2 q(n)$。这是整份微观相位记录对真正一枚普通磁态的失敏速率。

## 真实真空相位的参与比与零集

在每个固定有限非空截面以及固定 $n$，只要 $Q$ 含有非真空谱态，完整相位的能带权
$R_Q(k)=a_{n,Q}(k)/a_\infty(k)$ 满足
$$
       E_\nu R_Q^p<\infty\quad (1\le p<3/2),\qquad
       E_\nu R_Q^p=\infty\quad(p\ge3/2).                            \tag{23}
$$
所以用真空相位分布计算的二阶逆参与比在有限图已无穷。归一原热迹是第一矩。若只取真空态，则 $R_Q=1$，需剔除这一例外。相应地，每个非真空本征态的完整等距得分 $g_l$ 可积到所有严格小于三的正阶，三阶起发散。

低阶一侧，$a_{n,Q}(k)$ 在有限图有上界，而 (3) 对全体坐标允许全部 $s<1/2$，故 $\int a_{n,Q}^p a_\infty^{1-p}d\gamma<\infty$。对另一侧，取非真空实谱态 $l$ 并写 $F_l(k)=\langle l,v_k\rangle$。在其自旋翻号扇区 $F_l$ 为实或纯虚，后者可先乘固定相位变实。如果给定 $i$ 之外的全部 $k$，两振幅都是一阶谐波
$$
  F_0=A_0\cos k_i+B_0\sin k_i,\qquad F_l=A_l\cos k_i+B_l\sin k_i .
$$
必有一个 $i$ 和一组其余相位使 $A_0B_l-B_0A_l\ne0$。否则 $F_l/F_0$ 在 $F_0(0)>0$ 的一块开邻域中对每坐标的导数为零。实解析性推出 $F_l$ 全域正比于 $F_0$，而自旋表中 $b(s)>0$ 且所有不同的 $e^{ik\cdot s}$ 线性无关，迫使 $l$ 正比于真空，矛盾。于是存在 $F_0$ 在 $k_i$ 方向的简单零点，且同处 $F_l\ne0$。在周围一片相位的乘积开集内，$a_{n,Q}$ 有正下界，而 $a_\infty$ 与到这张光滑零点壁的平方距离可比。积分 $|u|^{2-2p}$ 即得 (23)，并给 $\nu\{R_Q>x\}\ge c_{\Gamma,n,Q}x^{-3/2}$ 于充分大的 $x$。该尾常数不保证在格极限一致。

(19) 的单站损失指数也由同一张零点壁给出。对上述 $l,i$，先固定一小片其余相位使两组谐波系数行列式远离零。若只给 $k_i$ 加方差 $\tau$ 的噪声，参考条件原角度的方差为 $v=(\beta^{-1}+\tau^{-1})^{-1}$，其均值 $m$ 在该参考中为 $N(0,\beta-v)$。$(\cos k_i,\sin k_i)$ 的条件二阶 Gram 阵 $G_m$ 有本征值 $(1\pm e^{-2v})/2$，方向随 $m$ 旋转。记两组系数行为 $a,b$。该站被噪声损失的得分平方在积分中严格等于
$$
             bG_m b^*-
              \frac{|aG_m b^*|^2}{aG_m a^*}
              =\frac{|\det(a,b)|^2\det G_m}{aG_m a^*},
$$
再乘固定本征值的归一常数。$m$ 在简单零点的 $O(\sqrt v)$ 邻域时，分子及分母都为 $v$ 阶，故这片的总下界 $c_{\Gamma,l}\sqrt\tau$。若只在该站作等宽分箱，取包含该简单零点的一箱（在箱边时取紧邻的一箱）。其条件参考密度在箱内与均匀密度一致可比，Gram 最小本征值与 $\Delta^2$ 可比，$aG_m a^*$ 也是 $O(\Delta^2)$，此处 $G_m$ 改取该箱的条件 Gram 即可。该箱总权至少 $c_\beta\Delta$。结合 (19) 的上界，这枚格点的损失在固定图上分别为 $\Theta_{\Gamma,l}(\sqrt\tau)$、$\Theta_{\Gamma,l}(\Delta)$。它揭示了单边真空振幅附近必须保留的微观角度精度。

## 缺失相位上补测真正的半步磁自旋

单格 $K_0^{1/2}$ 仍是正的 Ising 时间核。具体可用 $\beta'=\operatorname{arctanh}\sqrt{\tanh\beta}$ 的两段时键及共同常数，把原时键拆成 $s\to\eta\to t$，中间自旋 $\eta_x\in\{\pm1\}$。该辅助横层不加横向键。记 $c=\coth(2\beta')$。在真实原柱上给定两端，$\eta_x$ 条件独立并满足 $E[c\eta_x\mid s,t]=(s_x+t_x)/2$。这张普通过渡层正是前述相位产品测量的极分解坐标。

确实，令 $A=(K_0^{1/2})^{\otimes|\Gamma|}D$，则 $T=A^*A$、$U^*T^{1/2}=A$、$\Xi=U^*\Omega=A\Omega$。全体 $s,\eta,t$ 的原真空联合权为
$\Omega(s)A(\eta,s)A(\eta,t)\Omega(t)$。因此对任意单层真实磁函数 $\Phi$，
$$
       (U^*T^{1/2}\Phi\Omega)(\eta)=\Xi(\eta)E[\Phi(s)\mid\eta].
$$
给定原相位保留集 $S$、缺失集 $D=S^c$，可在同一份真空上同时测 $S$ 的相位及 $D$ 的普通 $\eta$ 自旋。其正联合概率为
$\langle\Xi,(E_{k_S}\otimes|\eta_D\rangle\langle\eta_D|)\Xi\rangle d\gamma_S$，两套局部测量对易。对每份相位结果，$\eta_D$ 的条件律精确全局翻号对称，因为实际相位效应与 $\Xi$ 受上面的反幺正实结构固定，普通 $\eta_D$ 测量的正、负格局互换。

设 $f$ 为一枚普通磁源，各站独立缺失率为 $\varepsilon_x$。用这次实际补测定义
$$
       X_D=c\sum_{x\in D} f_x\eta_x/\varepsilon_x .
$$
对任何固定 Lipschitz 函数 $\phi$ 可在同一相位、掩码概率空间比较
$$
 E_S\left\| E_\nu[g_{T^{1/2}\phi(Z_f)\Omega}\mid k_S,S]
              -E[\phi(X_D)\mid k_S,S]\right\|^2
             \le C_\beta\operatorname{Lip}(\phi)^2
                                      \sum_x f_x^2/\varepsilon_x.   \tag{24}
$$
第二个期望是在刚定义的真实、相容的两种测量上。证明先在半步坐标中比较 $A\phi(Z_f)\Omega$ 与 $\phi(X_D)\Xi$。给定 $\eta$ 用上式与 Jensen；给定 $s,t$ 后，$c\sum f_x\eta_x$ 的均值是 $(Z_f(s)+Z_f(t))/2$，条件方差至多 $c^2\|f\|^2$。原两端的磁差方差亦至多 $C_\beta\|f\|^2$。再给定 $\eta$ 对独立掩码求方差，至多补入 $c^2\sum f_x^2(1-\varepsilon_x)/\varepsilon_x$。由此得到 (24) 右侧作为两个向量的均方差。任何 POVM 在真空输入上的得分映射都是收缩，且对只看 $D$ 的对角函数因其与相位测量对易，实际得分就是普通联合律的条件均值，故得 (24)。多枚磁源及其固定联合 Lipschitz 函数将右端各方向的费用相加即可。固定普通磁化规范及前述丢失率下，所有可能残留的**偶**宏观读数由这份真正缺口磁样本的条件幅度兑现；奇部分则由条件翻号对称性消失。(24) 没有宣称条件幅度非平凡，也不要求假定原磁化高斯。

对任意真实翻号奇态还能不选磁函数。给极分解坐标中的实奇向量 $w$，以 $P_D^{\rm spin}$ 表投至全部 $h(\eta_D)\Xi$ 的正交投影，$h$ 可取实奇。设 $\mathcal I_S(w)$ 是测得 $S$ 上全部相位后目标 $w$ 的实际得分平方范数。则
$$
                  \mathcal I_S(w)+\|P_D^{\rm spin}w\|^2\le\|w\|^2.  \tag{25}
$$
确实，给定每份相位，任意 $h(\eta_D)\Xi$ 的边际得分为真实奇函数的条件均值，逐份恰为零。相位输出映射的范数又至多一，因此其质量只能源于 $w-P_D^{\rm spin}w$。这里 $D$ 可以预先为任意几何形状，不需独立掩码。对真实未来磁源，只要有由普通缺口半层自旋作均方预测的界，(25) 就可直接判定剩余相位能读取的奇响应。
