# 局部投影重叠对紫外方差的约束

设 μ,ν 是本单元零场归一自旋场的实际子列极限，校准测试为 ψ，记
$$
 f_{s,z}(x)=f((x-z)/s),\qquad
 v_\mu(s)=\mathbb E_\mu X(\psi_{s,0})^2,\qquad
 (\mathcal R_s X)(f)=X(f_{s,0})/\sqrt{v_\mu(s)} .
$$
归一化给出 $v_\mu(1)=1$。$\mathcal R_s\mu$ 表示上式的场律。使用单元已有的连续尺度作用、切线族紧性以及零场窗口协方差上界。下文证明：在同一个小球内，两个局部场的投影律只要具有正的共同质量，该球内任意小尺度的振幅比就有一个确定极限，还有收敛速率。对同一切线的两个伸缩应用这个结果，得到真正的幂律选择条件。

## 投影中可恢复的振幅

固定球 $O$ 和支撑紧含于其中的非零非负光滑校准窗 $g$。单窗密度保证 $X(g)\ne0$ 几乎处处。定义 $D=X|_O/X(g)$ 并记其律为 $Q_\mu$。换用另一个这样的窗只对概率一的集合做可逆的坐标变换。以 $d_{\rm TV}=\sup_A|P(A)-Q(A)|$ 为约定，设
$$
 \alpha=1-d_{\rm TV}(Q_\mu,Q_\nu)>0 .
$$
则存在唯一常数 $c>0$，使得当 $s\downarrow0$ 时
$$
 \frac{v_\mu(s)}{c^2v_\nu(s)}=1+O_O(s/\sqrt\alpha). \tag{1}
$$
在 $O$ 上，场律 $\mu$ 与 $c\nu$ 的全变差距离恰等于其投影律的距离。这里 $c\nu$ 表示把场乘以 $c$ 的推前。任取 $c'\ne c,\ c'>0$，$\mu$ 与 $c'\nu$ 的限制在每个更小球中都相互奇异。

**二次统计量。** 在 $O$ 内固定一个闭立方体，内部取 $s\mathbb Z^3$ 的格点作窗心，保留支撑落在 $O$ 内的窗。记窗心集为 $J_s$，$k_s=|J_s|\asymp_O s^{-3}$，并设
$$
 H_s(X)=k_s^{-1}\sum_{z\in J_s} X(\psi_{s,z})^2 .
$$
由平移不变性，$\mathbb E_\mu H_s=v_\mu(s)$。把场缩放回单位窗，使用单元的平移窗协方差界，对 $z,w\in J_s$ 有
$$
 0\le C_{zw}:=\mathbb E_\mu[X(\psi_{s,z})X(\psi_{s,w})]/v_\mu(s)
 \le C(1+|z-w|/s)^{-1}.
$$
该界适用于三维所有方向。具体地，每个 $\mathcal R_s\mu$ 仍是归一切线，其非接触二点核为 $H(r)/(4\pi r)$，$H\ge0$ 单调不增。用 $\mathbb E X(\psi)^2=1$ 在 $0<|x-y|<1$ 的正权测试对上积分，可一致控制 $H(1)$；接触项非负，在不交窗口上消失。因此两固定紧窗相距 $R\gg1$ 时协方差至多为 $C/R$，常数仅依赖测试。有限距离由单窗一致二阶矩控制。这也适用于下文实测试分解所得的任意固定非负窗。Lebowitz 四点不等式在两个非负测试各重复一次时给出协方差上界 $2C_{zw}^2$。对每个窗心按整格距离求和，三维内 $\sum_w (1+|z-w|/s)^{-2}=O_O(s^{-1})$。故
$$
 \|H_s/v_\mu(s)-1\|_{L^2(\mu)}\le C_O s . \tag{2}
$$
特别地，取 $s_n=2^{-n}$，Chebyshev 与 Borel–Cantelli 给出 $H_{s_n}/v_\mu(s_n)\to1$ 几乎处处。所有等式均同样适用于 $\nu$。

在最大耦合下令投影相同的事件为 $E$，其概率为 $\alpha$。按各边的正则条件分布补全原场 $X,Y$。在 $E$ 上，所有测试窗同时满足 $H_s(X)/X(g)^2=H_s(Y)/Y(g)^2$。沿二进尺度，确定数列 $v_\mu(s_n)/v_\nu(s_n)$ 因此收敛到 $|X(g)/Y(g)|^2$。正概率事件上的同一个确定数列只能有一个极限，记为 $c^2\in(0,\infty)$。于是在 $E$ 上对一切 $s$ 有 $H_s(X)=c^2 H_s(Y)$。令 $b=c^2v_\nu(s)/v_\mu(s)$，取带 $\mathbf1_E$ 的期望并用 (2) 得
$$
 \alpha |1-b|\le C_O s\sqrt\alpha(1+b).
$$
当 $C_Os\le\sqrt\alpha/2$ 时得到 (1)，同时给出全尺度的一致速率。

在投影数据上取可测函数
$$
 A(D)=\left[\lim_n H_{s_n}(D)/v_\mu(s_n)\right]^{-1/2}.
$$
在例外集合上任取正值。由 (1)、(2)，对 $Q_\mu$ 有 $A(D)=|X(g)|$，对 $Q_\nu$ 有 $A(D)=c|Y(g)|$。零场自旋翻转保证给定投影及绝对振幅后，全局符号是公平独立符号。因此同一个核 $D\mapsto\pm A(D)D$ 恢复两边的局部场律；反向核就是投影。两次用数据处理即得全变差距离相等，若 $Q_\mu\ll Q_\nu$，则相应局部场律的 Radon–Nikodym 导数正是投影密度比在 $D$ 处的取值。常数 $c$ 比较的是同一物理尺度的局部振幅。只有校准测试 $\psi$ 也能放进该球且两边局部场律经乘 $c$ 后完全相同时，归一方差才直接迫使 $c=1$。若 $c'\ne c$，则以 $v_\mu$ 为分母的二次统计量在两律下分别趋于 $1$ 和 $(c'/c)^2$，在任意小球内重复 (2) 即得奇异性。

## 一次伸缩产生的周期轮廓

设 $\nu=\mathcal R_\lambda\mu$，其中 $\lambda>1$。假设存在一个球上的投影重叠 $\alpha_\lambda>0$，记对应的振幅常数为 $c_\lambda$。尺度作用给出 $v_\nu(s)=v_\mu(\lambda s)/v_\mu(\lambda)$。取
$$
 b_\lambda=v_\mu(\lambda)/c_\lambda^2,\qquad
 \beta=\frac{\log b_\lambda}{\log\lambda}.
$$
则存在正的连续乘法周期函数 $P(\lambda t)=P(t)$，使得
$$
 v_\mu(s)=s^\beta P(s)\big(1+O_{O,\lambda,\alpha_\lambda}(s)\big). \tag{3}
$$
事实上 (1) 给出 $\log v_\mu(\lambda s)-\log v_\mu(s)-\log b_\lambda=O(s)$。沿 $s=t\lambda^{-n}$ 求和，几何尾和为 $O(t\lambda^{-n})$，在 $1\le t\le\lambda$ 上一致；因此 $v_\mu(t\lambda^{-n})/(t\lambda^{-n})^\beta$ 一致收敛到连续正函数 $P(t)$，周期端点相合。

相同重叠也控制场形状。对任意固定的实光滑紧支撑测试 $f$，写 $F_f(\rho)=\mathbb E_\rho\cos X(f)$，则
$$
 |F_f(\mathcal R_s\mu)-F_f(\mathcal R_s\nu)|
 \le C_{O,f}\sqrt{s/\alpha_\lambda}\quad(s\downarrow0). \tag{4}
$$
证明时在上述格点上平均 $\cos[X(f_{s,z})/\sqrt{v_\mu(s)}]$，记所得随机量为 $T_s^\mu$，缩小 $s$ 以让全部支撑落入 $O$。期望为 $F_f(\mathcal R_s\mu)$。其方差为 $O_{O,f}(s)$：把 $f$ 写成两个非负光滑窗之差，使用关联场的 Lipschitz 协方差不等式，每对不同窗的协方差绝对值至多为相应非负窗协方差之和。这里也可直接用 FKG 证明此步：原函数的正负分别加上两非负窗变量之和都是坐标非降的，分别组合四个非负协方差便得到所需上下界。平移窗协方差界和 $\sum_w(1+|z-w|/s)^{-1}=O_O(s^{-2})$ 给出方差结论。

在 $E$ 上有 $X|_O=\pm c_\lambda Y|_O$，余弦消去符号。由 (1)、余弦的 Lipschitz 性及归一切线的有界二阶矩，$\mathbb E[\mathbf1_E |T_s^\mu-T_s^\nu|]\le C_{O,f}s$：确切地，归一振幅差为 $O(s/\sqrt\alpha_\lambda)$，乘上 $\mathbb E[\mathbf1_E k_s^{-1}\sum_z |Y(f_{s,z})|/\sqrt{v_\nu(s)}]\le C_f\sqrt\alpha_\lambda$。另有 $\mathbb E[\mathbf1_E|T_s^\mu-\mathbb ET_s^\mu|]\le C_{O,f}\sqrt{s\alpha_\lambda}$，同理适用于另一边。除以 $\alpha_\lambda$，得 $C_{O,f}(\sqrt{s/\alpha_\lambda}+s/\alpha_\lambda)$，在 $s\le\alpha_\lambda$ 时化为 (4)。

因 $\mathcal R_s\nu=\mathcal R_{\lambda s}\mu$，(4) 的几何尾和收敛。紧性及实偶场的特征泛函唯一性给出单一切线 $\mu_0=\lim_n\mathcal R_{\lambda^{-n}}\mu$，且 $\mathcal R_\lambda\mu_0=\mu_0$。整个紫外极限集恰为 $\{\mathcal R_t\mu_0:1\le t\le\lambda\}$：沿每个固定相位由连续性收敛到相应元素，任意相位列由紧区间抽取收敛子列即可。

## 两个伸缩的选择定理

若另有 $\tau>1$ 满足 $\log\tau/\log\lambda\notin\mathbb Q$，且 $\mu$ 与 $\mathcal R_\tau\mu$ 在某球上的投影重叠也为正，则
$$
 \mathcal R_s\mu\longrightarrow\mu_0,\qquad
 v_\mu(s)=C s^\beta(1+O(s)),\qquad s\downarrow0. \tag{5}
$$
这里 $C>0$，且 $\mathcal R_t\mu_0=\mu_0$ 对每个 $t>0$ 成立。证明中，将 (4) 对 $\tau$ 应用于 $s=\lambda^{-n}$，得到 $F_f(\mu_0)=F_f(\mathcal R_\tau\mu_0)$。故 $\mu_0$ 固定于两个伸缩所生成的稠密乘法群，由连续性固定于全群，上一节的周期轨道于是成为一点。对方差，由 (1)、(3) 沿同一几何列及其各相位得到
$$
 P(\tau t)=(b_\tau/\tau^\beta)P(t).
$$
$P$ 在全正轴上有正下界及有限上界；迭代迫使乘数为一。连续函数具有两个对数不可公度的周期只能是常数，证明 (5)。相应未归一场 $s^{-\beta/2}X(f_{s,0})$ 联合收敛到 $\sqrt C\,X_0(f)$，任意固定阶矩也由已有的归一矩界收敛。

例如，若一个实际切线的方差已知正则变化，则一次局部投影重叠已迫使 $P$ 为常数：将正则变化的任意倍率极限代入 (3)，先由倍率 $\lambda$ 识别指数，再得 $P(at)=P(t)$ 对每个 $a,t>0$ 成立。因此，与纯幂的相对误差若确实大于 $O(s)$，该切线与其每个非平凡伸缩的局部投影律在每一球内都相互奇异。一般地，取具体倍率 $2,3$，若 (5) 的场收敛或方差余项失败，则至少一个倍率在每一球内都产生这种投影奇异性。该二择结论作用于每个实际连续切线；对原生临界晶格沿所有尺度的唯一性，仍需连接不同原生子列，或独立验证相应重叠及其跨子列一致性。
