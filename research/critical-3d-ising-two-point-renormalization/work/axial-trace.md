# 三维确定性稀疏格网的磁场与逆协方差

在三维最近邻临界零场无限自由态取 $H_R=\chi_R=\sum_{[-R,R]^3}G$，
$D=[0,1)^3$。给定整数网距 $m=m_R\to\infty$，设
$\ell=\lfloor R/m\rfloor\to\infty,\ I=\{0,\ldots,\ell-1\}^3,\ \rho_R=H_R/m^3$。
只读原格的 $\ell^3$ 枚自旋，无随机抽样。对 $\bar D$ 上的固定连续测试定义
$$
 Y_R(f)=\ell^{-3/2}\sum_{i\in I}f(i/\ell)\sigma_{mi},\qquad
 M_R(f)=(R^3 H_R)^{-1/2}\sum_{x/R\in D} f(x/R)\sigma_x .
$$
若 $\rho_R\to\rho\in[0,\infty)$，则沿完整磁场的任一子列极限，有
$$
                 (Y_R,M_R)\ \Longrightarrow\ (W+\sqrt\rho\,M,\ M),       \tag{1}
$$
其中 $W$ 是 $D$ 上独立于 $M$ 的标准空间白噪声。单位白噪声来自确定性选中的真实自旋。
若 $\rho_R\to\infty$，则对每个固定 $f$ 有
$$
              E|\,Y_R(f)/\sqrt{\rho_R}-M_R(f)\,|^2\longrightarrow0.      \tag{2}
$$
有界连续窗的任意有限组合可同时取。由仓内临界下界 $R^{3/2}G(\lfloor R\rfloor e_1)\to\infty$
和 $H_R\asymp R^3G(\lfloor R\rfloor e_1)$，在 $m=\lfloor\sqrt R\rfloor$ 已有 (2)。
因此只用约 $R^{3/2}$ 个确定格点便能在均方意义恢复整个盒磁场的固定窗。

## 两种网格上的求和

使用[平面删键估计](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)、MMS 及归一化离点等度连续性：
对 $1\le |z|\le C R$ 有
$$
 G(z)\le C'\,\frac{H_R}{R^3}\left(\frac{|z|}{R}\right)^{-2+\epsilon},
 \qquad
 G(z)\asymp_C H_R/R^3\quad(cR\le |z|\le CR).
                                                                         \tag{3}
$$
可取 $0<\epsilon<1$。归一化核 $R^3G(\lfloor Rv\rfloor)/H_R$ 在每个离零紧环上相对紧，并且每个局部一致聚点 $K(v)$ 径向对称；可直接使用 [Qiu 预印本定理 B(ii)、推论及离点差分界](https://arxiv.org/html/2611.35889v1#S1.SS4)。这里不要求其径向形状或极限唯一。记 $T_K$ 为 $D$ 上核 $K(z-w)$ 的积分算子。

在间距 $m$ 的网格，每行中 $0<|i-j|\le b\ell$ 的未归一协方差总和至多
$C\rho_R b^{1+\epsilon}$（若 $b\ell<1$ 该和为空）。这是
$\sum_{1\le|k|\le b\ell}|k|^{-2+\epsilon}\le C(b\ell)^{1+\epsilon}$ 与 (3) 的直接结果。
在完整格中，对 $|x-y|\le bR$ 的行和除以 $H_R$ 则至多 $C b^{1+\epsilon}+O(H_R^{-1})$。
对一稀疏站和一完整站的交叉求和，先在每个稀疏站对完整站求和，可用后一估计。
对角以外的 $b$ 截断固定后，各归一化网格和由紧环上一致收敛及 Riemann 求和得到；最后送 $b\downarrow0$。
$|mi/R-i/\ell|\le C/\ell$ 不影响各连续测试。
从而沿任何核切向、对任意固定 $f,g$ 有
$$
 \begin{split}
 E[M_R(f)M_R(g)]&\longrightarrow \langle f,T_K g\rangle,\\
 E[Y_R(f)M_R(g)]/\sqrt{\rho_R}&\longrightarrow\langle f,T_K g\rangle,\\
 \big[E[Y_R(f)Y_R(g)]-\ell^{-3}\sum_{i\in I}f(i/\ell)g(i/\ell)\big]/\rho_R
   &\longrightarrow\langle f,T_K g\rangle.                             \tag{4}
 \end{split}
$$
三行分别使用 $R^6,\ R^3\ell^3,\ \ell^6$ 对点的格点体积权重，$\ell m/R\to1$。
特别地 $T_K$ 为半正定算子。若 $\rho_R\to\infty$，在 (4) 中配方，网格上的对角贡献被 $1/\rho_R$ 消去。
任一半径列都可再抽出核切向，故得到全序列的 (2)。

## 条件独立的真实自旋给出单位白噪声

取 $b_R\to\infty,\ b_R/m\to0$，以各 $mi$ 为中心放置半边长 $b_R$ 的格盒，令 $\mathcal E_R$ 为这些盒并集外自旋生成的 $\sigma$ 代数。充分大时不同盒之间没有最近邻边。
由最近邻 Gibbs 条件律，所有中心自旋在给定 $\mathcal E_R$ 后独立。其条件均值
$a_i=E[\sigma_{mi}\mid\mathcal E_R]$ 满足确定性的 $\sup_i|a_i|\le
\langle\sigma_0\rangle_{[-b_R,b_R]^3}^{+}\to0$；这里使用边界条件的铁磁随机序以及[三维临界自发磁化为零](https://arxiv.org/abs/1311.1937)。
所以条件中心化的和
$$
 N_R(f)=\ell^{-3/2}\sum_i f(i/\ell)(\sigma_{mi}-a_i)
$$
的条件特征函数趋于 $\exp(-t^2\int_D f^2/2)$，收敛对所有外界自旋一致。
确实，条件方差为 $\ell^{-3}\sum f(i/\ell)^2(1-a_i^2)$，三阶 Taylor 余项之和为 $O_{t,f}(\ell^{-3/2})$；有限多窗用同一计算。删掉所有小盒内站点后所得 $M_R^{\rm out}$ 可由外界决定。被删站数至多 $C\ell^3 b_R^3$，每行完整格协方差和至多 $CH_R$，故
$E|M_R-M_R^{\rm out}|^2\le C_f(b_R/m)^3$。
于是 $N_R$ 沿任何完整磁场子列趋于与该磁场独立的 $W$。

还须识别稀疏数据中外界决定的部分 $C_R=E[Y_R\mid\mathcal E_R]$。
$N_R\perp C_R$，且 $E[N_R M_R]\to0$，因为 $M_R^{\rm out}$ 与 $N_R$ 正交。
若 $\rho_R$ 有界，(4) 与 $E N_R(f)^2\to\int_D f^2$ 给
$$
      E|C_R(f)-\sqrt{\rho_R}\,M_R(f)|^2\longrightarrow0.
$$
故 (1) 成立。每个场在固定紧域上对测试均有一致的二阶矩上界 $C\|f\|_\infty^2$（(2) 中取归一之后的场）；用有界 Fourier 基与局部负 Sobolev 紧性也可识别联合分布极限，而不限于单窗的标量律。

## 真实三维逆矩阵

写 $Q_R(i,j)=G(m(i-j))$，这是同一三维原模型在全部所选站点上的协方差。
用 $\ell^{3/2}$ 倍网格小立方指标作等距基，把 $Q_R-I$ 嵌入 $L^2(D)$ 并在正交补上置零，记其为 $A_R$。对角精确为零。
若 $\rho_R\to\rho<\infty$，则沿每个核切向有
$$
 \|A_R-\rho T_K\|_{2\to2}\to0,\qquad
 \|(I+A_R)^{-1}-(I+\rho T_K)^{-1}\|_{2\to2}\to0.                        \tag{5}
$$
确切地，嵌入后的核在第 $i,j$ 两小立方上为 $\ell^3 G(m(i-j))\mathbf1_{i\ne j}$。
离对角固定距离时核一致收敛；对角带用 (3) 的稀疏行和及对称性做 Schur 估计，付 $C(\sup\rho_R)b^{1+\epsilon}$。连续极限核的同段亦如此。由 $T_K\ge0$、逆矩阵扰动公式得第二式。真实矩阵的逆在补空间延拓为恒等算子。

在 $\rho_R\to0$ 时，所有采样点对还满足逐元相对估计
$$
       -(Q_R^{-1})(i,j)=G(m(i-j))[1+O(\rho_R)]\qquad(i\ne j),          \tag{6}
$$
常数对方位、点对及半径统一。特别地，这些有限三维逆矩阵最终非对角严格为负。
令 $A=Q_R-I,\ \delta=\max_i\sum_j A_{ij}\le C\rho_R$。由平面删键的 $G(x)\asymp q(|x|)$ 及固定倍径比较，若 $|x|\ge|y|/2,\ y\ne0$，则 $G(x)\le C G(y)$。对每个中间点 $k$，两段距离必有一段至少为 $|i-j|/2$，故
$(A^2)_{ij}\le C\delta A_{ij}$ 对 $i\ne j$，而 $(A^2)_{ii}\le\delta^2$。
因 $A$ 逐元非负，归纳得 $A^k\le C_1^{k-1}(\delta^{k-1}A+\delta^k I)$ 逐元成立。
当 $C_1\delta<1/2$ 时，Neumann 级数从二阶起的全部非对角费用至多 $C\delta A_{ij}$，即得 (6)。
若把协方差全部取自半宽 $W\gg R^2$ 的临界自由盒，且采样区域距盒面至少 $W/2$，[自由盒镜像误差](cylinder-resolvent.md)逐项为 $O(W^{-1})$。
由统一下界 $G(x)\ge c R^{-2}$ 对 $|x|\le CR$ 成立，采样协方差的全部非对角元素与原值相差相对 $O(R^2/W)$；同一行和及两步比较证明 (6) 的自由盒版本，其相对费用为 $O(\rho_R+R^2/W)$。

## 全部稀疏自旋能提供的磁信息

沿 (5) 的序列，所有实线性预测量的最优误差有确定极限
$$
 \min_{a\in\mathbb R^{I}}E\left|M_R(f)-\sum_{i\in I}a_i\sigma_{mi}\right|^2
       \longrightarrow \langle f,T_K(I+\rho T_K)^{-1}f\rangle.          \tag{7}
$$
确实，交叉向量 $v_i=E[M_R(f)\sigma_{mi}]$ 等距嵌入后除以 $\sqrt{\rho_R}$ 强趋于 $T_K f$。
每行在距 $mi$ 小于 $bR$ 的部分由 (3) 统一控制，远处的完整格 Riemann 和在 $i$ 上一致，所以该向量收敛比 (4) 的弱配对更强。有限矩阵正规方程给误差 $E M_R(f)^2-v^\top Q_R^{-1}v$，由 (5) 即得 (7)。正窗非零时，(3) 给 $\langle f,T_K f\rangle\ge c_f>0$，且 $\|T_K\|\le C$。故只要 $\rho_R$ 有界，即使优化所有权重仍有正误差；$\rho_R\to\infty$ 时 (2) 达到零误差。

在更稀疏的情形，可同时控制整份自旋配置以及任意非线性解码。令 $\mathcal S_R$ 为 $(\sigma_{mi})_{i\in I}$ 生成的代数，$U_I$ 为这些站点独立公平取正负的乘积律。在原模型施加固定宏观磁源 $L=M_R(g)$，$g$ 允许带符号，记所得采样名单的律为 $P_L^I$。令
$$
             \zeta_R=R^3B_R/m^6 .
$$
当 $\rho_R$ 小于固定模型常数且 $\zeta_R+\rho_R\to0$ 时，
$$
 \|P_0^I-U_I\|_{\rm TV}\le C\sqrt{\zeta_R},\qquad
 \|P_L^I-U_I\|_{\rm TV}
 + E_0\left|\frac{E_0[e^L\mid\mathcal S_R]}{E_0e^L}-1\right|
 \le C_g\sqrt{\zeta_R+\rho_R}.                                         \tag{8}
$$
不同 $g$ 可取任一固定有限线性组合。特别地，连给定整份采样后的条件磁化均值也有 $E|E[M_R(f)\mid\mathcal S_R]|^2\to0$。

为证 (8)，仍写 $A=Q_R-I$，则 $\|A\|\le C\rho_R,\ \operatorname{Tr}A^2\le C\zeta_R$。
后式因每个非零位移 $mk$ 周围取边长 $m/4$ 的格立方，箱内点与 $mk$ 的距离原点之比有固定上下界，故各 $G^2$ 与 $G(mk)^2$ 可比。这些箱互不相交，均在 $Q_{CR}$，每行的非对角平方和至多 $C B_R/m^3$。乘以 $\ell^3$ 即得。
令 $V=E[M_R(|g|)^2]\le C_g,\ v_i=E[\sigma_{mi}M_R(|g|)]\ge0$，则 $\|v\|_2^2\le C_g\rho_R$。
对任一非空子集 $S\subset I$，在零场展开发生函数并用[偶矩配对上界](root-intersection.md)，得到
$$
 \left|E_0[e^L\prod_{i\in S}\sigma_{mi}]\right|
 \le e^{V/2}\,[z_S]\exp\!\left(\tfrac12 z^\top A z+v^\top z\right),\quad z_S=\prod_{i\in S}z_i .
$$
这是零场 Wick 上盖的直接配对计数：每个采样指标或者与另一个采样指标配对，或者与一个磁源配对，余下的磁源两两配对给 $e^{V/2}$。同一磁源站点重复出现亦可用原偶矩上盖；不同采样指标只出现一次，所以没有对角 $A_{ii}$。分母 $E_0 e^L\ge1$。

各非空子集的真实期望正是 $P_L^I/U_I$ 的非平凡 Walsh 系数。
取标准复高斯向量 $Z=(X+iY)/\sqrt2$，其中 $X,Y$ 为独立标准实高斯。
复单项式正交、平方范数为多指标阶乘，所有方幂均至多一次的系数平方和因而至多
$$
 E\left|\exp(\tfrac12 Z^\top A Z+v^\top Z)\right|^2
 =\det(I-A^2)^{-1/2}\exp\!\left(v^\top(I-A)^{-1}v\right).
$$
等号由对 $X,Y$ 完成高斯平方得到；积分存在因 $\|A\|<1$。删去空集项，再乘 $e^V$，所得即为 $\chi^2(P_L^I\,\|\,U_I)$ 上界。
当 $\|A\|\le1/2$ 且 $\zeta_R+\rho_R$ 小时，该上界至多 $C_g(\zeta_R+\rho_R)$；零源时 $v=0$，上界只含 $C\zeta_R$。由总变差与卡方界，以及
$E_0|E_0[e^L\mid\mathcal S_R]/E_0 e^L-1|=2\|P_L^I-P_0^I\|_{\rm TV}$，证得 (8)。
在 $L=tM_R(f)$ 中先固定 $0<t\le1$，用 $e^{tM}=1+tM+O(t^2 M^2e^{|M|})$；配对上盖给此余项一致可积，于是
$\limsup E|E[M_R(f)\mid\mathcal S_R]|\le C_f t$。送 $t\downarrow0$，再以一致四阶矩插值得所述均方结论。故任意采样名单函数都不能比条件均值更准确地预测中心化的完整磁化。

在端点 $p_*=3/2$，真实泡 $B_R=R^{o(1)}$、$H_R\le R^{3/2+o(1)}$，分别由轴向下指数上盖、MMS 及逐壳求和。对任意固定 $0<\delta<3/2$，取
$m\sim R^{1/2+\delta/3}$，名单中有约 $R^{3/2-\delta}$ 枚自旋。
(8) 给无磁源时与独立公平硬币的总变差至多 $R^{-\delta+o(1)}$，施加固定宏观磁源后至多 $R^{-\delta/2+o(1)}$。
结合 (2)，端点处约 $R^{3/2}$ 枚自旋能恢复完整磁场，少任意固定幂后整份名单与公平硬币都无法区分，任意非线性预测的解释方差趋零。
反之若 $p_*<3/2$，选 $0<\delta<3/2-p_*$。因 $\limsup\log H_R/\log R=3-p_*$，同样的稀疏名单沿某列有 $\rho_R\to\infty$，(2) 给均方恢复。对非零正窗 $f$，(3) 与四点上盖给原磁窗方差下界和四阶矩上界，由 Paley–Zygmund，存在固定正阈值被 $|M_R(f)|$ 以一致正概率超过。在硬币律下 $Y_R(f)/\sqrt{\rho_R}$ 却均方趋零，故真实名单与硬币律的总变差有正上极限。这样得到严格阶段目标的一个原自旋判别，并保留端点分支上的定量误差。

若实际 $G(x)\sim A|x|^{-p}$，取 $m\sim cR^{(3-p)/3}$，则 (5) 中的 $\rho T_K$ 恰为核 $(A/c^3)|z-w|^{-p}$ 的算子；(1) 中除白噪声以外的协方差亦有同一系数。反过来，固定此采样律，若所有分离正窗的稀疏交叉协方差沿全序列收敛到上述核的配对，$A>0$，则 (3) 给任一固定分离非零正窗的交叉协方差与 $\rho_R$ 双侧可比，故 $\rho_R$ 有正的上下界。对任一子列再取 $\rho_R,K$ 聚点，(4) 的测试识别令 $\rho K(v)=(A/c^3)|v|^{-p}$ 对每个 $0\ne v\in D-D$ 成立。由 $R^pG(\lfloor Rv\rfloor)\to c^3\rho K(v)$ 的局部一致性，取紧球面 $|v|=1/2$ 即得原格各方向的固定振幅。当前未证明该稀疏交叉协方差的全尺度幂核极限。
