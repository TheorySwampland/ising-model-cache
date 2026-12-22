# 稀疏胞的边界预测误差及两个起点的联合抽样

对原无限临界自由态，记 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，使用题面的 $b_R=b(1/R)$。在一份真实自旋构形上取确定平移格 $\mathcal C=m\mathbb Z^3+u$，$u\in\mathbb Z^3$，定义
$$
 S_R(f)=b_Rm^3\sum_{c\in\mathcal C} f(c/R)\sigma_c,\qquad
 \lambda_R=b_R^2R^3m^3\asymp m^3/\chi_R .
$$
相邻单元已证明，每条原磁场子列上，凡 $m\to\infty,m/R\to0$，单中心误差 $(S_R-X_R)/\sqrt{\lambda_R}$ 在强 $\mathcal S'$ 中趋于独立白噪声；同一周期内固定微观位移 $v,w$ 的噪声协方差系数为 $G(v-w)$，并已识别对应的全微观磁源倾斜距离。该单元也证明区分给定磁源与零场的最优裸自旋查询量级为 $R^3/\chi_R$。[周期抽样定理](https://github.com/TheorySwampland/ising-model-cache/blob/f981b255ac48a959f571364d16ef18a46fb21818/research/critical-3d-ising-uniqueness-source-flow/work/periodic-sampling-noise.md) · [查询预算定理](https://github.com/TheorySwampland/ising-model-cache/blob/f981b255ac48a959f571364d16ef18a46fb21818/research/critical-3d-ising-uniqueness-source-flow/work/spin-query-budget.md)

这里量化谱包求和及条件中心化的误差，给出**用每胞小立方边界的中心预测数直接恢复原场**的格距范围，包括 $m=\lfloor R^{2/3-\epsilon}\rfloor$。另在同一份原构形上对两个任意实半径选取不同周期和彼此分开的格相位，构造与两个真实原场联合独立、且强度分别预先指定的两份白噪声。单尺度定性白噪声结论可直接引用前项定理；下面保留条件中心化的证明以跟踪预测误差及不同周期的共同条件边界。估计均不要求平方关联参与比有正下界。

## 频率求和给出误差方差的系数

对实 Schwartz 测试 $f$ 及任意固定 $N\ge1$，
$$
 \left|\lambda_R^{-1}E|S_R(f)-X_R(f)|^2-\int f^2\right|
 \le C_{f,N}\left[\frac{\log(2m)}m+(m/R)^N\right]                     \tag{1}
$$
在 $m\ge2,m/R$ 足够小时对格相位一致。关键系数是 $G(0)=1$。在 Brillouin 环面用归一化 Lebesgue 测度。原格 $(2\pi)$ 周期谱密度 $g=\widehat G$ 满足 $g(p)\le C/|p|_{\mathbb T}^2$，在各坐标正半轴上分别非增。在次临界参数后一个性质是 [Aizenman–Duminil-Copin 命题 5.4(i)](https://arxiv.org/html/1912.07973v4#S5.SS3)，前一个是同文红外界。可直接先在次临界证明下列积分误差，常数在 $\beta_c$ 邻域一致，再由固定格距的磁二点收敛取 $\beta\uparrow\beta_c$。因此无需在临界傅里叶密度恰好不连续的格点频率处分配特殊值。

设 $\mathcal P_m=(2\pi/m)\mathbb Z^3\bmod 2\pi$。对 $|v|_\infty\le 1/(10m)$，次临界谱密度有
$$
 \left|m^{-3}\sum_{p\in\mathcal P_m\setminus\{0\}}g(p+v)-1\right|
      \le C\log(2m)/m.                                                \tag{2}
$$
事实上环面积分为一。原点边长 $O(1/m)$ 的邻域积分为 $O(1/m)$，排除零频格点后附近有限个剩余样点由红外界也付同阶。把其余环面按到原点的上确界距离分成二幂环 $a\le|p|_\infty<2a$。各环在各单调卦限中分为固定个边长 $O(a)$ 的矩形，$g\le C a^{-2}$。切到矩形边界的格胞总体积至多 $Ca^2/m$。对剩余的完整网格盒，用相邻角点夹住移后样值与积分均值（或直接以移后样点为格胞角）；逐坐标望远镜求和，其上下 Darboux 和之差至多 $C a^2\sup g/m$。每环总误差至多 $C/m$，共有 $O(\log(2m))$ 环。这证明 (2)。

先取 Fourier 支持在 $|\xi|_\infty\le R/(10m)$ 的 $f$。掩码 $m^3\mathbf1_{\mathcal C}-1$ 把格点 Fourier 源变成非零 $p\in\mathcal P_m$ 的平移和，各项只带模一相位。Poisson 求和给每个谱包的形状为 $R^3\widehat f(Rv)$ 及其周期延拓；不同谱包支集互不相交。误差方差除以 $\lambda_R$ 后是 $|\widehat f(\xi)|^2 d\xi/(2\pi)^3$ 对 (2) 中 $v=\xi/R$ 的格和所作积分。用 Plancherel 即得所需界。一般 $f$ 在该频宽作光滑截断，损失任意个固定 Schwartz 半范数至多 $C_{f,N}(m/R)^N$。前引[稀疏中心稿的全中心 Fourier 上界](../../critical-3d-ising-uniqueness-fk-geometry/work/sparse-center.md)给任意测试 $e$ 的误差标准差除以 $\sqrt{\lambda_R}$ 至多固定 Schwartz 半范数的常数倍。截断余项据此付清，得到 (1)。

## 由独立的条件中心涨落消去误差

取整数 $2\le l\le m/4$，以各中心为心取轴平行格立方体的严格内部 $D_c=\{x:|x-c|_\infty<l\}$，以所有内部外的自旋生成 $\mathcal F$。给定 $\mathcal F$ 后，有限各胞内部独立，服从其边界条件给定的有限体积 Gibbs 律。可先只取有限个胞作 DLR 条件运算，再用局部核和柱函数逼近。令 $a_c=E(\sigma_c\mid\mathcal F)=E(\sigma_c\mid\sigma_{\partial_{\rm ext}D_c})$；这是同一个确定的有限格盒函数。定义
$$
 P_R(f)=b_R m^3\sum_c f(c/R)a_c,\qquad I_R(f)=S_R(f)-P_R(f).
$$
[六面反射的单点预测估计 (18)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/reflected-current-screen.md)给 $E a_c^2\le C G(2l e_1)\le C/l$；这一估计已用于[共同格胞条件比较](grid-band.md)。利用条件独立，
$$
 \lambda_R^{-1}E I_R(f)^2=(m/R)^3\sum_c f(c/R)^2(1-E a_c^2)
    =\int f^2+O_{f,N}(l^{-1}+(m/R)^N).
$$
平移格上光滑源的 Riemann 和误差来自 Poisson 求和。又因 $E(I_R\mid\mathcal F)=0$，有 $E(S_R I_R)=E I_R^2$。与 $X_R$ 的协方差只来自同一小立方体中的条件协方差。Ding–Song–Sun 的任意实场上盖把它逐项控制为原无限体积 $G(x-c)$；随机边界只给有限盒内部施加真实外场。因此
$$
 |E X_R(f)I_R(f)|/\lambda_R\le C_f\chi_{2l}/m^3 .
$$
对 Schwartz 测试，可先用共同的快降包络控制各胞内 $|f(x/R)|$，格和一致有界。展开 $E|S_R-X_R-I_R|^2$ 并用 (1) 得
$$
 E|P_R(f)-X_R(f)|^2\le C_{f,N}\lambda_R
   \left[\frac{\log(2m)}m+\frac1l+\frac{\chi_{2l}}{m^3}+(m/R)^N\right]. \tag{3}
$$
取 $l=\lfloor m/4\rfloor$，原红外上盖 $\chi_{2l}\le C l^2$ 给右侧至多 $C_{f,N}\lambda_R[\log(2m)/m+(m/R)^N]$。对固定 $0<\epsilon<2/3$ 可直接取 $m=\lfloor R^{2/3-\epsilon}\rfloor$：用原临界下界 $\chi_R\ge c R^{4/3}$，再选足够大固定 $N$，右侧趋零。这种稀疏化每格输出一个预先指定的局部中心预测数，计算时读取该格内小立方体的边界。在固定紧支上，其裸自旋读数为 $O((R/m)^3l^2)$；本估计控制预测的均方误差，查询数量的最优性由上引查询预算稿另行处理。

为证白噪声极限，另可取 $l\asymp m^{1/3}$。归一化 $I_R/\sqrt{\lambda_R}$ 是给定 $\mathcal F$ 后独立且中心化的自旋加权和，每项绝对值至多 $2\|f\|_\infty(m/R)^{3/2}$。其条件方差与 $\int f^2$ 的 $L^1$ 距离至多 $C_{f,N}[1/l+(m/R)^N]$，因为条件减项是非负的 $\sum (m/R)^3 f(c/R)^2 a_c^2$。特征函数逐项作三阶 Taylor 展开，三次余量总和至多 $C_{f,t}(m/R)^{3/2}$；故条件特征函数在 $L^1$ 趋于 $e^{-t^2\int f^2/2}$。由 (3)，归一化残差 $(S_R-X_R)/\sqrt{\lambda_R}$ 与这个条件涨落 $L^2$ 距离趋零。最后 $E|X_R-E(X_R\mid\mathcal F)|^2\le C_f b_R^2(R/m)^3l^6=o(1)$，直接用条件独立及每胞格点数的平方，$b_R^2 R^3\le C/\chi_R$。因此可以在任何固定有限组原场测试的特征函数旁同时取极限，得到上述独立白噪声及所有固定线性组合的结论。

## 在同一份原构形上比较任意两个起点

给任意两个 $R,S\to\infty$ 及预定常数 $a_R=a>0,a_S=b>0$，它们是要求加入的两份白噪声强度。对 $i=R,S$ 先选理想周期 $M_i=(a_i/(b_i^2 i^3))^{1/3}$。它们均趋于无穷，且 $M_i/i\to0$。取共同偶整数 $d\asymp \min_i M_i^{1/2}$，将各 $M_i$ 就近取到 $d$ 的整数倍 $m_i$，所以 $b_i^2 i^3m_i^3\to a_i$。第一格取零相位，第二格取 $(d/2)e_1$ 相位。两个确定采样格的任何不同中心均相距至少 $d/2$。因此即使 $R/S$ 无界，所有中心都能同时取互不相接的 $l=\lfloor d^{1/3}\rfloor$ 小立方体。单格误差估计 (3) 仍有效，因为给所有胞外后其内部条件核只取决于本胞边界。

对固定实 Schwartz $f,g$，可用**一份原始临界自旋**作两端的测量。沿上述任意起点对，
$$
 E e^{iS_R(f)+iS_S(g)}
  =e^{-\frac12(a\int f^2+b\int g^2)}\,
       E e^{iX_R(f)+iX_S(g)}+o(1).                                    \tag{4}
$$
还可在等式两边乘入任意固定有限组原磁测试的联合特征因子（放在各自期望之内）；单边结论取另一测试为零。这一步保持原磁场对之间真实的依赖。共同的 $\mathcal F$ 给两种格上独立的中心涨落，故两个白噪声彼此独立。各端原磁场在共同 $\mathcal F$ 上的预测均方误差至多 $C_f b_i^2 (i/d)^3 l^6\to0$：用中心在互相间距 $d/2$ 的格上这一计数上界，对每个物理壳的快降包络求和。该估计中 $d=o(\min(R,S))$。对原磁因子各自改用条件预测，再使用条件特征函数比较及 (3)，即证 (4)。两个真实尺度即使相同，选取两个相位也产生这两份彼此独立的白噪声。

尤其取 $a=b$ 时，每个有限频率下，两个稀疏中心特征函数之差等于两个原场特征函数之差乘同一严格正的高斯因子，再加趋零项。故两条任意尺度路径的原磁场选到同一律，当且仅当这些只保留确定中心裸自旋的校准场在所有固定测试上选到同一律。用边界预测代替中心值时则直接去掉白噪声。这里已在零场原构形上求出离散误差的联合律；稀疏记录本身在不同格距的非高斯磁漂移仍待估计。
