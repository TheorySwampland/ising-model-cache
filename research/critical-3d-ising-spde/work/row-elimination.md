# 从原格点 Langevin 扩散中消去站点行

2026-11-30，作者推导。原临界 Ising 的局域随机量子化可在每条边和每个站点上加噪声。边行单独也能实现同一个物理自旋平衡态。下面比较两种实际演化对同一观测的时间谱。每个固定的站点噪声强度只改变有界倍数的积分弛豫时间。让强度趋于零时，即使观测时间也随盒大小改变，磁化与三阶 Hermite 读数的两时刻配对都收敛到仅有边行的过程。对固定正强度，另有一个局域偶观测能严格分辨两种扩散。[原格点联合律及热浴比较](lattice-langevin.md)

## 条件化后的两个生成元

在有限自由盒、零外场、原逆温度 \(\beta=\beta_c\) 取边坐标 \(z_e\)、站点坐标 \(x_i\)、站点强度 \(s\ge0\)。记最大格点度为 \(\Delta\le6\)，并写
\[
 \eta_i=\sqrt\beta\sum_{e\ni i}z_e,\quad
 m_i=\tanh(\eta_i+sx_i),\qquad m_i^0=\tanh\eta_i .
\]
联合连续密度正比于 \(\exp[-(|z|^2+|x|^2)/2]\prod_i\cosh(\eta_i+sx_i)\)。在每个连续坐标运行噪声系数 \(\sqrt2\)、漂移为对数密度梯度的 Langevin 扩散，记其非负生成元为 \(H_s\)。给定 \(z\) 时各 \(x_i\) 独立，其分布为 \(p_i N(s,1)+(1-p_i)N(-s,1)\)，其中 \(2p_i-1=m_i^0\)。特别地 \(\mathbb E[m_i\mid z]=m_i^0\)。积分去掉站点坐标后，边行边际正比于 \(\exp(-|z|^2/2)\prod_i\cosh\eta_i\)，与 \(s\) 无关。在这个边际上定义实际梯度扩散 \(H_0\)，每条边 \(e=\{i,j\}\) 的漂移为 \(-z_e+\sqrt\beta(m_i^0+m_j^0)\)。用 \(\Pi\) 记从完整态条件到所有有符号边坐标的期望，用 \(I\) 将边观测视为完整态上的函数。

对上述双高斯混合，统一于 \(p_i\) 的 Poincaré 常数可取 \(C_s=1+4s^2e^{s^2/2}\)。先对每个高斯分量使用常数一的 Poincaré 界。在两个均值的差上沿高斯中心从 \(-s\) 积分到 \(s\)。中间的密度由两端密度之和乘 \(e^{s^2/2}\) 上盖，再乘 \(p_i(1-p_i)\) 即由 \(e^{s^2/2}\) 倍混合密度上盖。Cauchy–Schwarz 给所述常数。由独立性张量化，条件于边的站点方向能量至少为 \(c_s\|(1-I\Pi)g\|^2\)，其中 \(c_s=C_s^{-1}\)。另有 \({\rm Var}(m_i\mid z)\le v_s=\min(1,s^2(1+s^2))\)，由 \(\tanh\) 的 Lipschitz 界和混合的条件方差得到。

## 所有频率上的比较

在两个边际的 \(L^2\) 内积下，对任意 \(\lambda>0\) 与平方可积的实边观测 \(F\) 有
\[
 \langle F,(\lambda+H_0)^{-1}F\rangle
 \ \le\ \langle IF,(\lambda+H_s)^{-1}IF\rangle
 \ \le\ \langle F,(\lambda+k_s(\lambda)H_0)^{-1}F\rangle,\qquad
 k_s(\lambda)=\frac{\lambda+c_s}{\lambda+c_s+2\Delta\beta v_s}.       \tag{1}
\]
左界从预解式的变分原理把测试函数限制在边坐标即得。右界的梯度公式为
\[
 \partial_{z_e}\Pi g=\Pi(\partial_{z_e}g)
           +\sqrt\beta\sum_{i\in e}\operatorname{Cov}(g,m_i\mid z).
\]
条件于边时，中心化的 \(m_i\) 相互正交，由 Bessel 不等式，所有协方差的平方和至多 \(v_s{\rm Var}(g\mid z)\)。设 \(X=\|\nabla_z g\|\)、\(U=\|(1-I\Pi)g\|\)，于是 \(\|\nabla\Pi g\|\le X+(2\Delta\beta v_s)^{1/2}U\)。完整的 \(\lambda\) 型至少为 \(\lambda\|\Pi g\|^2+X^2+(\lambda+c_s)U^2\)。在给定 \(\|\nabla\Pi g\|\) 后对这两个代价取下界，就得到右侧的 \(k_s(\lambda)\)。先对光滑函数推导，再取型闭包。

任意满足 \(\Pi r=0\) 的完整观测另有
\[
     \langle r,(\lambda+H_s)^{-1}r\rangle
                    \le (\lambda+c_s)^{-1}\|r\|^2.                    \tag{2}
\]
在变分原理中只需用 \(|\langle r,g\rangle|\le \|r\|U\) 和刚才的条件能量界。这个积分估计允许被消去的变量在个别慢频率上有投影。

例如，若 \(F\) 已中心化，令 \(\lambda\downarrow0\)，由 (1) 得两种积分自协方差之比介于 \(1\) 与 \(1+2\Delta\beta v_s/c_s\)；有无发散亦可由单调极限判别。对所有频率都有更精确的算子界
\[
 0\le \lambda\Pi(\lambda+H_s)^{-1}I-\lambda(\lambda+H_0)^{-1}
 \le \frac{1-\sqrt{k_s(\lambda)}}{1+\sqrt{k_s(\lambda)}}\,{\bf1}.    \tag{3}
\]
对 (1) 上下端同一 \(H_0\) 的标量谱函数取最大差即得。因而当 \(s\downarrow0\)，上界统一于 \(\lambda\) 和体积为 \(O_\beta(s^2)\)。对固定 \(s>0\)，这个结论给出速率比较，单个时滞的自协方差不直接具有同样的排序。

## 三阶 Hermite 观测与任意真实时钟

对方差一的原磁化 \(Y=a\cdot\sigma\)，取 \(A=Y\) 或 \(Y^3-3Y\)。写 \(A_s=\mathbb E[A\mid x,z]\)，\(A_0=\mathbb E[A\mid z]\)，则 \(\Pi A_s=A_0\)。给定边坐标的原自旋独立，均值为 \(m_i^0\)。张量化一次自旋的方差后再平均，每个求和项至多 \(C a_i^2\mathbb E[1+|Y|^4+|a_i|^4]\)。原铁磁偶矩有 Wick 上界；在题面归一化下 \(\sum_i a_i^2=O(1/\chi_R)\)。故
\[
 \|A_s-IA_0\|^2\le \mathbb E{\rm Var}(A\mid z)\le C/\chi_R .
\]
将 (2) 用在这个差上，可得原平稳轨迹的实时间估计
\[
  \mathbb E\left|\int_0^t (A_s(x_u,z_u)-A_0(z_u))\,du\right|^2
               \le 2t\,C_s C/\chi_R ,\qquad t\ge0.                  \tag{4}
\]
这里用非负自伴半群给出的积分自协方差界；被积的两项取自同一条完整 Langevin 路径。

对任意 \(s_R\downarrow0\) 及任意预定 \(t_R\ge0\)，\(A,B\) 分别取上述磁化或三阶观测，则
\[
 \langle A_{s_R},e^{-t_RH_{s_R}} B_{s_R}\rangle-
 \langle A_0,e^{-t_RH_0}B_0\rangle\ \longrightarrow\ 0 .            \tag{5}
\]
先以静态 \(L^2\) 界替换成 \(IA_0,IB_0\)，其范数由原矩界一致控制。在紧化的 \([0,\infty]\) 上，\(e^{-x}\) 可由 \((1+b x)^{-1}\)、\(b>0\) 的有限线性组合一致逼近。不同参数的乘积可作部分分式分解，相同参数可用极限，并用 Stone–Weierstrass；在无穷远两边都取零。对 \(x=t_RH\) 的每一项使用 (3)，最后去掉逼近误差即得，\(t_R=0\) 时直接用静态界。因此调小站点行噪声不能改变任何放大时钟上这组磁化观测的两时极限。这里 \(A_s\) 是给定所读连续坐标的真实自旋观测条件期望，避免了使用 \(x_i/s\) 在 \(s\downarrow0\) 时放大的独立噪声。

## 固定强度的一枚可分辨偶源

取固定 \(s>0\)、有限支撑实边系数 \(h_e\)，令 \(D=\sum_e h_e(z_e^2-\mathbb E z_e^2)\)、\(F=(\lambda+H_0)D\)。这个 \(F\) 是显式的局域边观测。若原模型的 \(\beta>0\)，则常数 \(c(s,\beta)>0\) 与盒及 \(h\) 无关，并有
\[
 \langle IF,(\lambda+H_s)^{-1}IF\rangle
        -\langle F,(\lambda+H_0)^{-1}F\rangle
                   \ge \frac{c(s,\beta)}{1+\lambda}\sum_e h_e^2 .    \tag{6}
\]
置 \(S_i=\sum_{e\ni i} h_e z_e\)、\(g=\sum_i (x_i-sm_i)S_i\)。完整平衡律在站点行积分分部给 \(\Pi g=0\) 及 \(\langle q,g\rangle=\sum_i\mathbb E[S_i\partial_{x_i}q]\)。因 \(H_s\) 采用非负号，\(\langle-H_s ID,g\rangle=2s\sqrt\beta\sum_i\mathbb E[S_i^2(1-m_i^2)]\)。此和至少为 \(c\sum_e h_e^2\)。确实，给定全部物理自旋时，所有边行与站点行是独立的单位方差高斯，均值在固定紧区间。在每个 \(i\) 的邻接坐标小立方体中，密度和 \(1-m_i^2\) 都有统一正下界；只在那里对线性函数 \(S_i\) 的平方积分即可。另一方面，用同一分部公式得 \(\|g\|^2=\sum_i\mathbb E[(1-s^2(1-m_i^2))S_i^2]\le C\sum_e h_e^2\)。直接求导，每条边至多涉及两个端点，给 \(\|\nabla g\|^2\le C\sum_e h_e^2\)。在完整预解式的变分原理中取 \(ID+t g\)，以 \(t=0\) 时精确等于边行预解式的值为起点，对 \(t\in\mathbb R\) 优化即得 (6)。

式 (6) 的偶源来自真实局域漂移，可用于分辨固定辅助强度；式 (4)–(5) 则给出了它对磁化检验的限制。原单层目标还需要在实际方差归一化下，从等时磁化与三阶读数中提取一个与尺度无关的负配对。
