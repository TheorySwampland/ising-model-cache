# 从一条 FK 位移曲线反演固定振幅

取三维最近邻临界零场无限自由态，令
$$
 D(v)=\sum_{y\in\mathbb Z^3}[G(y+v)-G(y)]^2,\qquad
 d(R)=D(\lfloor R\rfloor e_1).
$$
$D(v)$ 也能从两张独立原 FK 图的公共占点量直接读取：[固定格位移的极限 (6)](fixed-intersection.md)先对每个固定 $v$ 送盒长至无穷，保留这一未归一数值。

若 $d$ 以 $b\in(0,1]$ 为指数正则变化，令 $p=(3-b)/2$，则
$$
 \boxed{\quad G(x)\sim \sqrt{\frac{d(|x|)}{I_p |x|^3}},\qquad
 I_p=2\pi^{3/2}\frac{\Gamma((3-p)/2)^2\,|\Gamma(p-3/2)|}
                          {\Gamma(p/2)^2\Gamma(3-p)} .\quad}              \tag{1}
$$
误差对欧氏方向一致。对每个 $1\le p<3/2$，这给出双向固定振幅检验：
$$
 d(R)\sim C R^{3-2p},\quad 0<C<\infty
 \quad\Longleftrightarrow\quad
 G(x)\sim\sqrt{C/I_p}\,|x|^{-p}.                                      \tag{2}
$$
从单轴反演使用 Qiu 关于原协方差每个切向旋转不变的预印本，以及已发表的离点格梯度界。若还掌握向量位移上 $D(\lfloor Rz\rceil)/d(R)\to |z|^b$（每个固定 $z\ne0$），则同一推导不需旋转预印本。正指数范围使原点处的平方质量可一致截去；临界的慢变位移曲线不在此定理内。[旋转输入与离点梯度的来源](ball-inversion.md)

## 原格差分的强极限

写 $B_r=\sum_{|y|_\infty\le r}G(y)^2$、$\chi_r=\sum_{|y|_\infty\le r}G(y)$。[位移的两侧界 (6)](fixed-intersection.md)给 $B_r\asymp d(r)$ 于一切大 $r$。在格胞上延拓
$$
       F_R(x)=\frac{R^{3/2}}{\sqrt{d(R)}}G(\lfloor Rx\rceil).
$$
MMS 给壳 $|y|_\infty\asymp l$ 上 $G(y)\le C\chi_l/l^3\le C\sqrt{B_l/l^3}$，一步格梯度至多 $C\sqrt{B_l/l^5}$。壳中使用有界的固定倍率放缩不影响估计。由正则变化，每一固定分离环上的值有界，分段线性插值等度连续且在那里与阶梯延拓一致至 $O(1/R)$。故任一半径列上可再取子列，在全部紧的分离环上一致收敛到连续函数 $F$。

固定 $0<\epsilon<\min(b,2-b)$。Potter 界使 $F_R$ 在半径 $\delta$ 小球的平方积分上极限至多 $C\delta^{b-\epsilon}$，直接由 $B_{2\delta R}/d(R)$ 得到。因此有强 $L^2_{\rm loc}$ 收敛。对固定 $z$ 和格向量 $v_R/R\to z$，在半径 $l\ge M R$、$M>4(1+|z|)$ 的二幂壳，一步梯度望远镜给
$$
 \frac{1}{d(R)}\sum_{|y|_\infty\asymp l}|G(y+v_R)-G(y)|^2
      \le \frac{C_z R^2 B_{C l}}{l^2d(R)}
      \le C_{z,\epsilon}(l/R)^{b+\epsilon-2}.
$$
对这些壳求和再令 $M\to\infty$，无穷远的差分能量一致趋零。强局部收敛和 $L^2$ 平移连续性遂给
$$
   \lim_{R\to\infty}\frac{D(v_R)}{d(R)}
           =\int_{\mathbb R^3}|F(x+z)-F(x)|^2 dx                       \tag{3}
$$
于所取子列。特别对 $z=t e_1$ 取 $v_R=\lfloor tR\rfloor e_1$，右端为 $|t|^b$，故 $F$ 非零。此外，Potter 及壳上盖给 $F(x)\le C_\epsilon |x|^{-(3-b-\epsilon)/2}$ 于 $|x|\ge1$，而 $F\ge0$。

用 Qiu 定理时须先调回其归一化。常数 $\chi_R/(R^{3/2}\sqrt{d(R)})$ 有界，沿更细子列收敛，等于 $F$ 在单位立方的积分（格胞边误差由壳上盖控制）。此常数为正：若趋零，则固定倍率的 MMS 比较 $\chi_{L R}\le C_L\chi_R$ 会使 $F$ 在每个有限盒上均为零，与 (3) 冲突。因此 $F$ 是盒易感率规范下的协方差切向乘一个正标量，继承旋转不变性。(3) 的右端遂对所有 $z$ 都为 $|z|^b$。若已给向量位移假设，则直接由 (3) 得到。

## 由全向差分能量唯一选出二点

$F$ 仍为正定的温和分布。具体地，格上归一协方差的原子测度在 Fourier 侧非负：紧支测试自相关限制到格点仍是正定序列，与格上正定的 $G$ 配对非负（也可用格上谱测度积分）。原子格胞与阶梯延拓在紧支测试上有相同极限，故 $F$ 的 Fourier 变换是正的温和测度。对每个 $z$，已证 $F(\cdot+z)-F\in L^2$。因 $e^{ik\cdot z}-1$ 在任意给定的非零频率附近可取为离零有距，Plancherel 使 $\widehat F$ 在原点外有 $L^2_{\rm loc}$ 密度 $g\ge0$。原点最多有一个非负原子。于是
$$
 |z|^b=(2\pi)^{-3}\int 2(1-\cos(k\cdot z))g(k)^2\,dk .
$$
对单位球内的 $z$ 取平均即知 $\int(1\wedge |k|^2)g(k)^2dk<\infty$。右端唯一确定原点以外的偶测度 $g^2dk$。例如，对任意支撑远离零的光滑偶 Fourier 测试取逆变换，乘上式对 $z$ 积分；常数项因测试在零取零而消失，余项准确读取该测试对 $g^2dk$ 的积分。交换次序由上面的加权可积性和逆变换的快速衰减保证。

令 $K_p(x)=|x|^{-p}/\sqrt{I_p}$，其中 $I_p=\int (|x+e_1|^{-p}-|x|^{-p})^2dx$。它也是正定核，可用正 Gaussian 混合表示；齐次性和旋转给出同一个 $|z|^b$。故两者 Fourier 密度的平方相同，取非负平方根后密度即相同。唯一剩余项是零频原子，其逆变换是常数；两核都在无穷远趋零，故 $F=K_p$。每个子列聚点都已选定，离点一致收敛给 (1)。反向 (2) 可由[差分常数的正向极限 (7)](fixed-intersection.md)得到，亦可直接在原格差分平方和中作同一小球与远尾截断。

为核对常数，约定 $\widehat f(k)=\int e^{-ik\cdot x}f(x)dx$。Gaussian 积分给 $\widehat{|x|^{-p}}=c_p|k|^{p-3}$，其中 $c_p=2^{3-p}\pi^{3/2}\Gamma((3-p)/2)/\Gamma(p/2)$。再将 $|k|^{-3-b}$ 写成 Gaussian 积分可得
$$
 \int (1-\cos k_1)|k|^{-3-b}dk
      =\frac{\pi^{3/2}2^{-b}|\Gamma(-b/2)|}{\Gamma((3+b)/2)} .
$$
以 $2c_p^2/(2\pi)^3$ 乘右边即为 (1) 的 $I_p$，例如 $I_1=4\pi$。尚待对原 FK 位移曲线证明所需正则变化或选定固定前因子。

## 去掉对数累积的热位移读数

令 $X_t$ 为从零出发、生成元 $\Delta f(x)=\sum_{|e|=1}[f(x+e)-f(x)]$ 的连续时间格游走。由同一真实 FK 位移曲线定义
$$
 \Theta(R)=\left.t\frac{d}{dt}E_X D(X_t)\right|_{t=R^2}.
$$
这里只对独立的已知游走取平均。它为正，且有不需指数存在的全部大尺度估计
$$
                     \Theta(R)\asymp \chi_R^2/R^3 .                    \tag{4}
$$
若 $\Theta$ 以 $b\in[0,1]$ 正则变化，则在同一旋转预印本下，$p=(3-b)/2$ 时
$$
 G(x)\sim\sqrt{\frac{\Theta(|x|)}{J_p |x|^3}},\qquad
 J_p=\frac{c_p^2\Gamma(p-1/2)}{2\pi^2},\qquad
 J_{3/2}=4\pi .                                                         \tag{5}
$$
特别地，正慢变的热位移读数也恢复端点 $p=3/2$ 的慢变振幅，包括其绝对常数。反向，若 $G(x)\sim A|x|^{-p}L(|x|)$ 各方向一致、$L$ 正慢变，则 $\Theta(R)\sim J_p A^2 R^{3-2p}L(R)^2$。这条轨迹用格点梯度和定性旋转，不需要把格核近似成正 Yukawa 混合。

**热能与任意半径的易感率。** 写 $U(x)=G(\lfloor x\rceil)$，令 $P_R=U*\phi_R$，$\phi_R$ 是协方差矩阵为 $R^2 I$ 的连续 Gaussian 密度。先估计 $T(R)=2R^2\int|\nabla P_R|^2$。任意中心半径 $a\ge1$ 的球中 $U$ 的积分至多 $C\chi_{\lceil a\rceil}$：近原点时扩大固定倍数，远离原点时用 MMS 壳上盖。[滑动红外界](cylinder-resolvent.md)给 $\chi_l\le C(l/R)^2\chi_R$ 及 $G(y)\le C\chi_R/(R^2l)$ 于 $l\asymp|y|\ge R$。在 $|x|\le R$，有 $P_R(x)\ge c\chi_R/R^3$。在 $KR\le |x|\le 2KR$，卷积位移 $|z|\le |x|/2$ 的部分用上述滑动点态上盖，其余部分用 Gaussian 尾和以 $x$ 为中心的球质量上盖，得到 $P_R(x)\le C(K^{-1}+e^{-cK^2})\chi_R/R^3$。取固定大 $K$，在 $B(0,2KR)$ 应用 Poincaré；两个正体积分数区间的定差给 $T(R)\ge c\chi_R^2/R^3$。

为证上盖，Gaussian 导数及同一球质量界给 $|\nabla P_R|\le C\chi_R/R^4$ 于 $|x|\le CR$。若 $|x|\asymp l\ge CR$，将导数写为 $\int \nabla\phi_R(z)[U(x-z)-U(x)]dz$。在 $|z|\le l/2$，一次格梯度把方括号上盖为 $C(1+|z|)\chi_l/l^4$。在其余位移，对两项分别按 $R$ 的倍数分壳，得到
$$
 |\nabla P_R(x)|\le C\left[\chi_{C'l}/l^4+
                               (\chi_R/R^4)e^{-c(l/R)^2}\right].
$$
由滑动红外，$|x|>MR$ 对 $T(R)$ 的贡献不超过 $C\chi_R^2/(MR^3)$，$M\ge C$。这同时证明全局上盖及后文所用的远尾界。

**回到格游走。** 采用前述 Fourier 规范。格上 $G$ 的正谱测度在第一 Brillouin 区原点外有非负密度 $g_0$，且 $\int \omega(k)g_0(k)^2dk<\infty$，其中 $\omega(k)=2\sum_i(1-\cos k_i)$。这是因为 $\Delta_{e_i}G\in\ell^2$。$g_0$ 可积；零频原子由 $G(y)\to0$ 排除。格游走特征函数 $e^{-t\omega}$ 给
$$
 \Theta(R)=\frac{2}{(2\pi)^3}\int_{[-\pi,\pi]^3}
           R^2\omega(k)e^{-R^2\omega(k)}g_0(k)^2dk .
$$
在 $T(R)$ 的相应连续频率积分中，$\omega$ 换为 $|k|^2$，而 $\widehat U$ 等于周期延拓的 $g_0$ 乘单位居中格胞的 Fourier 变换 $w(k)=\prod_i\operatorname{sinc}(k_i/2)$。在 $|k|\le R^{-1+1/8}$ 有 $|w(k)|^2=1+O(|k|^2)$、$\omega=|k|^2+O(|k|^4)$，两非负被积权之比一致趋一（零点取极限）。中心频区的其余部分绝对贡献快于任意负幂衰减，由 $\int\omega g_0^2<\infty$ 及 Gaussian 权可见。非零倒格点 $2\pi n$ 附近，$|w(2\pi n+k)|\le C|k|$ 于 $|k|\le1$，一致消去周期延拓带回的奇点，余处 $g_0^2$ 局部可积；这些区块的 Gaussian 尾对 $n$ 可求和。因此 $\Theta(R)\sim T(R)$，比较时可用刚证的 $T(R)\ge c R^{-3}$ 吸收绝对小项。(4) 得证。

**边际尺度的反演。** 改以 $K_R(x)=R^{3/2}U(Rx)/\sqrt{\Theta(R)}$ 作规范。(4) 给 $\chi_R\asymp R^{3/2}\sqrt{\Theta(R)}$。MMS、一次梯度给分离环上的局部一致紧性；原点小球的 $L^1$ 质量上极限由 $C\delta^{(3+b-\epsilon)/2}$ 控制（对 $\Theta$ 用 Potter 界）。故在切向上有局部强 $L^1$ 收敛到非负函数 $K$，且 $K(x)\to0$ 于无穷远。单位盒的质量由 (4) 离零有距，故 $K$ 继承 Qiu 旋转不变性及原协方差的正定性。对固定 $a>0$，Gaussian 卷积导数 $\nabla(K_R*\phi_a)$ 在紧区间一致收敛到 $\nabla(K*\phi_a)$：其远处卷积误差由 Gaussian 尾与固定倍数球质量的多项式增长一致控制。上面 $T(aR)$ 的远尾估计、(4) 及 $\Theta(aR)/\Theta(R)\to a^b$ 还给
$$
                    2a^2\int |\nabla(K*\phi_a)|^2=a^b
                      \qquad(a>0).                                     \tag{6}
$$
此处卷积已平滑原点，可覆盖 $b=0$。

在非零频率上，$\widehat K$ 由径向非负密度 $g$ 给出，因为 $ik_i e^{-a^2|k|^2/2}\widehat K$ 均在 $L^2$ 中。(6) 提供 $\int_0^\infty e^{-a^2 k^2} k^4 g(k)^2 dk$ 的全部带宽值。正测度在变量 $k^2$ 下由这些 Laplace 值唯一确定。比较核 $|x|^{-p}/\sqrt{J_p}$ 的 Fourier 密度为 $c_p |k|^{p-3}/\sqrt{J_p}$；由 $\int_0^\infty e^{-k^2} k^{2p-2}dk=\Gamma(p-1/2)/2$ 得其 (6) 恰为 $a^b$。取正平方根、再由衰减排除零频常数，便有 $K=|x|^{-p}/\sqrt{J_p}$。全部子列的这个识别给 (5)。反向在已给的二点渐近下，按 $R^{-p}L(R)$ 归一的原格核在环上趋于 $A|x|^{-p}$；小球 $L^1$ 截断与上述 Gaussian 梯度远尾仍成立，此时 $\chi_R\asymp R^{3-p}L(R)$。代入 $T(R)\sim\Theta(R)$ 即得所述反向常数。
