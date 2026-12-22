# 真实切片磁化的非线性振子强度

对切片磁化取正弦、余弦或一般有限带宽的光滑函数，原最近邻转移仍有可逐点计算的振子和规则。其领先系数是微观时间键的真实强度 $\gamma=2\coth(2\beta_c)-2G(e_1)$。若经典 Coulomb 振幅 $A_c>0$，同一试验在全部有界宏观能量中只保留系数 $4\pi A_c$。下面给出二者之差的精确权重，它对固定偶探针也适用。

## 两个相邻时间层

在有限横截面的无限时间圆柱上，$T=DKD/\lambda_0$ 是最大的本征值已归一的转移，$\Omega$ 为正单位真空，$K=\bigotimes_x k$，$k(s,s')=e^{\beta ss'}=\kappa_0(e^{\kappa X})_{ss'}$。这里 $X$ 翻转一个自旋，$Z$ 读其正负，$v=\sinh(2\kappa)=1/\sinh(2\beta)$，$D$ 对角。对两组实系数 $\theta,\psi$ 定义
$$
 F_\theta=e^{i\sum_x\theta_x Z_x},\qquad
 \mathcal E(F_\theta,F_\psi)
     =\langle F_\theta\Omega,(T^{-1}-T)F_\psi\Omega\rangle .
$$
设 $(s,s')$ 的律为真正相邻两层的 $\pi(s,s')=\Omega_sT_{ss'}\Omega_{s'}$。则精确有
$$
\begin{split}
 \mathcal E(F_\theta,F_\psi)=E_\pi\Big[
 &\prod_x\big\{e^{i(\psi_xs_x-\theta_xs'_x)}
         +2v e^{-2\beta s_xs'_x}\sin\theta_x\sin\psi_x\big\}\\
 &-e^{i\sum_x(\psi_xs_x-\theta_xs'_x)}\Big].
\end{split} \tag{1}
$$
事实上，单点矩阵恒等式是
$$
 k e^{-i\theta Z}k^{-1}e^{i\psi Z}k
   =e^{i\psi Z}k e^{-i\theta Z}+2v\sin\theta\sin\psi\,kX .
$$
只需展开两个指数。唯一不同的项为 $kZk^{-1}Zk-ZkZ=\kappa_0(e^{3\kappa X}-e^{-\kappa X})=2v kX$。在 $T^{-1}$ 内积两侧插入 $T\Omega=\Omega$，中间的对角 $D$ 消去，逐站应用此式，再用 $(kX)_{ss'}/k_{ss'}=e^{-2\beta ss'}$。最后一项用 $\pi$ 的时间反射对称性识别。这也给全尺寸的界
$$
        |\mathcal E(F_\theta,F_\psi)|
       \le \exp\!\left(2v e^{2\beta}\sum_x|\theta_x\psi_x|\right)-1 . \tag{2}
$$
对固定支撑先耗尽圆柱，每个右侧都是局部原自旋期望。左侧可用转移谱识别，因固定支撑的 $T^{-1}F_\psi T=D^{-1}K^{-1}F_\psi K D$ 是范数与圆柱宽度无关的局部算符，故 $T^{-1}F_\psi\Omega$ 的一致平方可积性控制 $T^{-1}$ 型的谱尾。先取亚临界耗尽再升至 $\beta_c$ 也给同一式。[有限截面的时间键与临界自由态](rotation-spectral-reserve.md) · [任意切片函数的转移二次型](temporal-rotation-variational.md)

## 固定磁化形状

沿 SQ 记录任选与原单元归一相容的 $h_R>0$，即 $h_R\asymp G(16Re_1)$。下述公式也可在任意满足 $R^2h_R\to\infty$ 的半径与归一下计算。对实光滑紧支撑平面源置
$$
 X_R(f)=\frac1{R^2\sqrt{h_R}}\sum_x f(x/R)s_x,\qquad
 \delta_R=(R^2h_R)^{-1},\qquad F_R(f)=e^{i X_R(f)} .
$$
写 $\theta_x=f(x/R)/(R^2\sqrt{h_R})$，以 $g,\psi$ 作同样定义。真实相邻层式给
$$
 \frac{\mathcal E(F_R(f),F_R(g))}{\delta_R}
   =\gamma \left[\frac1{R^2}\sum_x f(x/R)g(x/R)\right]
        E e^{i(X_R(g)-X_R(f))}+o(1). \tag{3}
$$
在一组固定的形状上乘以有界实系数时，误差一致。为看出误差，用 $\sum|\theta_x\psi_x|=O(\delta_R)$ 展开 (1)，含两个或更多改动因子的绝对和为 $O(\delta_R^2)$。每个一次项中用 $\theta_x\psi_x$ 替换正弦的乘积，恢复该站删去的模一相位；两次操作的总误差都是 $o(\delta_R)$，因为单站最大系数为 $O(\sqrt{\delta_R}/R)$。

两层相位可改在同一时间。取 (1) 在零点的混合项得 $\mathcal E(Z_x,Z_y)=\gamma\mathbf1_{x=y}$，其中 $2vE_\pi e^{-2\beta s_xs'_x}=\gamma$。由 $2(1-T)\le T^{-1}-T$，
$$
 E_\pi\left|\sum_x\theta_x(s_x-s'_x)\right|^2
             \le\gamma\sum_x\theta_x^2=O(\delta_R).
$$
一次项前因子绝对值逐样本为 $O(\delta_R)$，故换相位至多付 $O(\delta_R^{3/2})$。最后令 $b_x=e^{-2\beta s_xs'_x}$，它是常数加一项真实竖键能。Lebowitz 四点不等式和三维红外点值上界给 $|\operatorname{Cov}(b_x,b_y)|\le C/(1+|x-y|)^2$。在半径 $O(R)$ 的平面求和得到
$$
 \left\|\sum_x\theta_x\psi_x(b_x-E b_x)\right\|_2
              \le C\delta_R\,\frac{\sqrt{\log(2+R)}}R .
$$
可将该平均在任何模不超过一的相位前换成常数。以此证明 (3)，整个推导允许磁化的极限非高斯。[平面磁化、尖锐时间和测试函数](sharp-time-trace.md) · [单自旋时间强度的直接计算](rotation-spectral-reserve.md)

设 $\phi,\psi$ 是有限维函数，各自为有限 Fourier 测度的反变换，并且这两个测度有紧支撑；含有限个三角函数的线性组合。把它们分别作用于固定实形状的向量 $\mathbf X_f=(X_R(f_i))_i,\ \mathbf X_g=(X_R(g_j))_j$。沿任一磁化切片律收敛子列，(3) 的极限为
$$
 \lim_R\frac{\mathcal E(\phi(\mathbf X_f),\psi(\mathbf X_g))}{\delta_R}
 =\gamma\sum_{ij}\int_{\mathbb R^2} f_i(x)g_j(x)\,d^2x\
       E\!\left[\overline{\partial_i\phi(\mathbf X_f^\infty)}
                         \partial_j\psi(\mathbf X_g^\infty)\right]. \tag{4}
$$
证明是在 Fourier 变量上对 (3) 积分。有限带宽保证同一误差界可积。

## 正 Coulomb 振幅的偶、奇能谱余量

设 $q(R)=G(Re_1)$ 满足 $Rq(R)\to A_c>0$，选 $h_R=q(R)$。此时原磁化的经典 GFF 极限和尖锐时间传递给切片协方差 $C(t,x)=(t^2+|x|^2)^{-1/2}$，包括同层。令 $U_R=\phi(\mathbf X_f)$，函数类如上，$\rho_R$ 是 $U_R\Omega$ 的正谱测度，其变量为真实宏观能量 $E=RH$。定义
$$
 d\Xi_R(E)=R^2 q(R)\,2\sinh(E/R)\,d\rho_R(E),\qquad
 I_\phi=\int_{\mathbb R^2} E\left|\sum_i f_i(x)\,
                    \partial_i\phi(\mathbf X_f^\infty)\right|^2\,d^2x .
$$
全部能量上的总质量趋 $\gamma I_\phi$。在每个固定紧能窗内，$\Xi_R$ 弱作用于紧支撑连续函数的极限是 $2A_c E\,d\rho_\phi^{\rm GFF}(E)$。事实上，对 $t\ge0$，$U_R$ 在零与 $\lfloor tR\rfloor$ 的两层期望由固定有限组磁化的联合切片收敛确定，包括 $t=0$；Laplace 变换唯一性给 $\rho_R$ 的弱极限。紧窗内的振子权一致趋于 $2A_c E$。[经典规范极限](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md) · [尖锐时间传递](sharp-time-trace.md)

这项有限宏观能量谱的总振子质量可直接求和。平面空间 Fourier 变换为 $2\pi e^{-|k|t}/|k|$。两组 GFF 磁化随 $t$ 的交叉协方差在 $0+$ 的导数为 $-2\pi\int f_i f_j$。对 Fourier 指数先求导，继而对两组紧支撑 Fourier 测度积分，得
$$
  \int E\,d\rho_\phi^{\rm GFF}(E)
    =-\left.\frac{d}{dt}E[\overline{\phi(\mathbf X(0))}
                             \phi(\mathbf X(t))]\right|_{0+}
    =2\pi I_\phi .
$$
因此沿极限谱的连续截点有
$$
      \lim_{B\to\infty}\lim_{R\to\infty}\Xi_R((B,\infty))
                       =(\gamma-4\pi A_c)I_\phi . \tag{5}
$$
对 $I_\phi>0$ 右边严格为正，由原转移的正能谱余量 $\gamma-4\pi A_c\ge\delta_*>0$。例如取 $\phi(u)=\cos(su)$、$s\ne0$ 和一枚非零磁源，就只在偶态上得到这个严格余量。式 (5) 计算的是带 $2\sinh H$ 权的谱，允许该能区内的未加权磁化谱质量趋零。将此余量与四枚固定分离的线性磁探针的矩阵元联系起来，仍待新的估计。[微观余量的严格正性](rotation-spectral-reserve.md) · [高奇态返回低偶窗的另一和规则](compact-energy-ward.md)
