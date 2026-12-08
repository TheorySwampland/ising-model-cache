# 从球外磁化场预测原格边界的条件磁化

取三维最近邻临界零场 Ising 无限自由态。沿原方差归一化磁化场收敛到高斯场 $\Phi$ 的一列尺度，固定一个球 $A$ 与 $f\in C_c^\infty(A)$。给定 $A_R=RA\cap\mathbb Z^3$ 外全部原格自旋，令 $M_{A,R}(f)$ 为球内窗磁化 $X_R(f)$ 的条件期望。由最近邻 Gibbs 条件分布，$M_{A,R}(f)$ 仅依赖与 $A_R$ 邻接的一层球外自旋。记
$$
 \mathcal E_A=\sigma\{\Phi(h):h\in C_c^\infty(\mathbb R^3\setminus\bar A)\}.
$$
该观测允许球外任意位置、任意精细的连续磁化场测试及其任意可测函数。

若切线协方差的 Fourier 乘子为 $g(|k|^2)=c|k|^{-3/2}$，则每个联合聚点 $(\Phi,M_A)$ 均满足
$$
 \inf_{F\in L^2(\mathcal E_A)}
     E|M_A(f)-F|^2
   = E|M_A(f)-E[\Phi(f)\mid\mathcal E_A]|^2>0
      \qquad (0\ne f\in C_c^\infty(A)).                            \tag{1}
$$
因此带号源的每个有限维子空间均在原边界条件磁化中留下同维数的、与整份球外连续场正交的残差。以下正源结论还适用于一类一般的高斯切线。只知道轴上两点函数的下衰减指数为 $3/2$ 时，纯幂高斯协方差仍是额外假设。

## 两个球的条件协方差

取与 $A$ 相距正距离的另一球 $B$ 及 $g_B\in C_c^\infty(B)$，简记 $X=\Phi(f),Y=\Phi(g_B)$。同时加入 $M_{A,R}(f)$ 与 $M_{B,R}(g_B)$ 取联合子列；原四矩界与条件 Jensen 保证二阶乘积一致可积。若原来已选定 $(\Phi,M_A)$ 的极限，只须沿这列进一步抽取。原层在另一球外，故给定两球并集的格外部时，两个条件均值仍为 $M_{A,R},M_{B,R}$，两球内部条件独立。传到极限后有
$$
 E[M_A M_B]=E[XY],\qquad E[M_i\mid\mathcal E_i]=p_i,
 \qquad p_A=E[X\mid\mathcal E_A],\quad p_B=E[Y\mid\mathcal E_B].       \tag{2}
$$
第二式先以固定有限个球外光滑试探的有界连续函数作乘子，再用单调类定理。定义 $D=A\cup B$，$\mathcal E_D$ 为并集闭包外的同类观测，$P_D$ 为相应条件期望。塔性质及 (2) 给出精确的双线性式
$$
 E[(M_A-P_D X)(M_B-P_D Y)]
     = E[(X-P_D X)(Y-P_D Y)].                                     \tag{3}
$$
所有误差均指联合极限实验中相对连续外场的最小均方误差。式 (2) 保留了随 $R$ 移动的一层原自旋所携带的信息。

令 $Q$ 为全空间精度算子，乘子 $\psi(|k|^2)=1/g(|k|^2)$。以 $Q_U$ 表示将全空间二次型限制到支撑在 $\bar U$ 中的 Cameron–Martin 平移、再取其在 $L^2(U)$ 上的算子。由高斯正交投影，(3) 的右端是
$$
                 \langle f,Q_D^{-1}g_B\rangle.                    \tag{4}
$$
具体地，在 Cameron–Martin 空间中 $\Phi(h)$ 对应 $Q^{-1}h$，与球外试探正交的平移恰在球外作为分布为零。在其上投影 $Q^{-1}h$ 得 $Q_U^{-1}(h|_U)$ 的零延拓。以下用到的乘子 $g$ 在零动量局部可积、在大动量有界，故紧支撑的平移局部属于 $L^2$（将 Fourier 空间分成低、高频即可）。固定有界 $U$ 时限制二次型有正下界。事实上 $|\hat u|\le |U|^{1/2}\|u\|_2$，足够小的零频球只占 $\|u\|_2^2$ 的一半，其余频率上单调的 $\psi$ 有正下界。

对幂律例，$Q=c^{-1}(-\Delta)^{3/4}$。在 $A\oplus B$ 的分块形式下，
$$
 Q_D=\begin{pmatrix}Q_A&-T\\-T^*&Q_B\end{pmatrix},\qquad
 T(x,y)=\kappa|x-y|^{-9/2},\quad x\in A,\ y\in B,                \tag{5}
$$
其中 $\kappa>0$ 含 $c^{-1}$。这来自全空间分数 Laplace 型的零延拓；其限制仍保留直接跨过球间空隙的核。若两球半径固定、中心距离为 $L\to\infty$，则 $T(x,y)=\kappa L^{-9/2}(1+O(L^{-1}))$ 一致成立。两个单球的逆算子保正，由 Dirichlet 型的截断性质或最小化能量时取绝对值得出。对两枚随球平移的固定非负非零窗，写 $u_A=Q_A^{-1}f$、$u_B=Q_B^{-1}g_B$，均作零延拓。以 $T$ 作 Neumann 展开得到
$$
 \langle f,Q_D^{-1}g_B\rangle
   =\kappa L^{-9/2}\left(\int_Au_A\right)\left(\int_Bu_B\right)
                  (1+O(L^{-1})).                                   \tag{6}
$$
第一项为 $\langle u_A,Tu_B\rangle$，下一跨球项至少含三个 $T$，其范数为 $O(L^{-27/2})$。两积分严格为正。

式 (4) 对端点还给出无限秩结论。若对某个 $f$ 和 $B$ 的任一给定非空开子集 $W$ 中的全部 $g_B$ 都为零，令 $u=Q_D^{-1}f$。则 $u=0$ 于 $W$；测试限制方程，又有 $(-\Delta)^{3/4}u=0$ 于 $W$。分数 Laplace 的唯一延拓定理推出 $u=0$，故 $f=0$。所以给定 $A$ 内任意 $n$ 枚线性无关的带号源，可在 $W$ 内选 $n$ 枚源，使 (3) 的交叉矩阵可逆。[Ghosh–Salo–Uhlmann，定理 1.2](https://arxiv.org/abs/1609.09248)

## 允许观测第二个球的内部

现取两球与两枚窗关于坐标中垂面镜像。可令两个球的离散中心相距整数 $N_R$，$N_R/R\to L$，取精确的格镜像。球形边界的取整只用于定义格区域，球内紧支窗及球外紧支测试与极限边界均有正距离。对固定的原球 $A$，直接反射其格区域即可。由镜像对称，两项 $H_A=M_A-p_A,\ H_B=M_B-p_B$ 的均方范数相同，记为 $h$。$H_i$ 与整份 $L^2(\mathcal E_i)$ 正交。

设 $d_A=X-p_A$，$d_B=Y-p_B$。在高斯一阶空间的 Cameron–Martin 表示中它们分别对应 $u_A,u_B$。因为 $d_A\perp Y$、$d_B\perp X$，由 (5) 有
$$
 E[XY]-E[p_Ap_B]=-E[d_A d_B]=K,\qquad K=\langle u_A,Tu_B\rangle.
$$
$Y$ 可在 $A$ 外观测。为计算 $p_B=Y-d_B$ 在 $A$ 外观测后的残差，只须投影对应于 $d_B$ 的平移 $u_B$。对支撑在 $\bar A$ 内的 $v$，有 $\langle v,Q u_B\rangle=-\langle v,Tu_B\rangle$，故该残差的范数为 $k=\|Q_A^{-1/2}Tu_B\|_2$。由 (2) 展开 $E[M_A M_B]-E[p_A p_B]$，两项混合积的绝对值各至多为 $hk$，末项至多为 $h^2$。因而
$$
           K\le h^2+2kh,\qquad
           h\ge\sqrt{k^2+K}-k\quad(K>0).                           \tag{7}
$$
正源给 $K\sim \kappa L^{-9/2}(\int_Au_A)^2$、$k=O(L^{-9/2})$；取任一充分大的固定 $L$ 已给与格尺度无关的正常数误差下界。这里 $L$ 是用来估计单球误差的辅助距离。

对任意非零带号 $f$，仍有 $K>0$。令反射面为 $z=0$，$u_A$ 支撑在 $z>0$。记 $s=3/4$。由 $\lambda^s=c_s\int_0^\infty [\lambda/(\lambda+t)]t^{s-1}dt$，(5) 的跨球核是 Yukawa 核 $(-\Delta+t)^{-1}$ 对 $c'_s t^s dt$ 的正混合。沿平面 Fourier 变换后，
$$
 K=c'_s\int_{\mathbb R^2}\frac{d^2p}{(2\pi)^2}
    \int_0^\infty\frac{t^s\,dt}{2\sqrt{|p|^2+t}}
    \left|\int_0^\infty e^{-z\sqrt{|p|^2+t}}\hat u_A(p,z)\,dz\right|^2 .
$$
若 $K=0$，则几乎每个 $p$ 上的 Laplace 变换在 $\omega>|p|$ 几乎处处为零。由解析性与唯一性，$u_A=0$，与 $f\ne0$ 矛盾。于是 (7) 给 (1)。在一组可数源的联合子列上，$M_A(f)$ 继承其对源的线性，从而得到 (1) 后的维数结论。

## 一般高斯谱的正源判别

再取无接触项、无零动量原子、非零的高斯切线，其协方差有 Stieltjes 乘子 $g(\lambda)=\int_{[0,\infty)}(\lambda+t)^{-1}\rho(dt)$，$\int(1+t)^{-1}\rho(dt)<\infty$。其倒数为完全 Bernstein 函数，有表示
$$
 \psi(\lambda)=a+b\lambda+\int_{(0,\infty)}
                 \frac{\lambda}{\lambda+t}\,\nu(dt).
$$
这里 $a,b\ge0$，$\int(1+t)^{-1}\nu(dt)<\infty$。两球之间的精度核因此为
$$
               T(x,y)=\int_{(0,\infty)}
         \frac{t\,e^{-\sqrt t|x-y|}}{4\pi|x-y|}\,\nu(dt).
$$
固定正距离时该核有界。若 $\psi$ 非仿射，则 $\nu\ne0$，核处处为正。单球逆算子保正可逐项从上述 Yukawa 表示对应的跳跃 Dirichlet 型及局部梯度项得到。任一非负非零窗遂给 $u_A\ge0$ 且非零、镜像 $K>0$，由 (7) 得严格的单球外部预测误差。反过来，若一枚非负非零条件磁化可从自己球外的连续磁化场恢复，则该高斯切线的精度必为仿射。此时在无接触的条件下 $b>0$，对应单质量自由场；若切线的谱触及零质量，必有 $a=0$。仿射情形下双球的连续条件协方差为零，单球原边界条件磁化是否可恢复仍需格点估计。[Schilling–Song–Vondraček，第 6–7 章](https://doi.org/10.1515/9783110269338) · [本单元的谱与无质量隙](separator-scale-rigidity.md)

短程性在 (2) 中从微观条件独立一直传到了磁化场与两枚条件均值的联合极限。式 (1) 量出了若要仅靠球外磁化场继续传递该条件独立，在纯幂高斯端点会损失多少信息。排除此分支仍须对真实临界格模型建立球外重建，或独立约束这些边界残差。[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md)
