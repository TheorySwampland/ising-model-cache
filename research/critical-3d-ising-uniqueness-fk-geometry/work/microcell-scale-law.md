# 从一个有界窗估计全部小尺度的磁场律

设 $P$ 是三维最近邻临界零场 Ising 在固定光滑窗方差归一化下的任一全空间磁场子列极限。固定归一化所用的非零非负光滑紧支探针 $\psi$，使 $\mathbb E_P X(\psi)^2=1$。记
\[
 f_{x,h}(y)=f((y-x)/h),\qquad v_h(P)=\mathbb E_P X(\psi_{0,h})^2,
 \qquad (T_hX)(f)=X(f_{0,h})/\sqrt{v_h(P)}.
\]
$T_hP$ 指 $T_hX$ 的律。$h<1$ 是观测小尺度，$h>1$ 是观测大尺度。$T_hT_kP=T_{hk}P$，而且 $T_h$ 将所有磁场切线组成的集合双射到自身：沿生成 $P$ 的原半径 $R_j$ 改取 $hR_j$，两套归一化的方差比由二阶矩收敛给出。本文全部源均为实光滑紧支函数。

给定任意非空开窗 $U$，从**单个** $X|_U$ 可以同时估计全部充分小的实尺度 $h$ 的方差 $v_h(P)$，并估计 $T_hP$ 在每个固定探针 $f$ 上的特征函数 $\Phi_{T_hP}(f)$。算法与未知的 $P$ 无关。若 $h$ 固定，估计方差的相对均方误差及特征函数的均方误差均为 $O_f(h^2)$，常数对全部 $P$ 一致。沿所有实数 $h\downarrow0$，对任一 $\gamma<1$，上述相对误差和绝对误差在一份样本上同时为 $o(h^\gamma)$；可同时取可数个预定探针。

特别地，若 $P|_U,Q|_U$ 有正的概率质量重叠 $\theta=1-d_{\rm TV}(P|_U,Q|_U)>0$，则对于充分小的每个实 $h$，
\[
 \left|\log\frac{v_h(P)}{v_h(Q)}\right|
 +\left|\Phi_{T_hP}(f)-\Phi_{T_hQ}(f)\right|
       \le C_{U,f}h/\sqrt{\theta}.                                         \tag{1}
\]
任意两枚不同的尺度不变磁场切线在每一非空开窗内都互相奇异。即使不知是否存在尺度不变切线，仍有对整个切线集的唯一性判据，见文末。

## 用平移的微小探针估计方差和特征函数

取固定小立方 $K$，其闭包在 $U$ 内。对于 $2^{-j}\le h<2^{-j+1}$，令 $x_i$ 遍历 $2^{-j}\mathbb Z^3\cap K$，$1\le i\le N$，其中 $N\asymp h^{-3}$。同一壳内不改变中心。固定 $f$ 时，所有测试窗在充分小的 $h$ 下均落入 $U$。计算
\[
 \widehat v_h=N^{-1}\sum_i X(\psi_{x_i,h})^2,\qquad
 \widehat\Phi_h(f)=N^{-1}\sum_i
           \cos\big(X(f_{x_i,h})/\sqrt{\widehat v_h}\big).                  \tag{2}
\]
若分母为零，可给第二个估计任取一个固定的 $[-1,1]$ 中的值。临界零场的自旋翻转对称性使期望余弦就是完整特征函数。$f$ 可取若干探针的任意固定实线性组合。

对切线均匀地有
\[
        c h^5\le v_h(P)\le C h^3,\qquad
         \mathbb E_P X(f_{x,h})^2\le C_f v_h(P),\qquad 0<h\le1.              \tag{3}
\]
由原窗方差与 $s^3\chi_s$ 可比，$h$ 窗和单位窗的实际方差比与 $h^3\chi_{hR}/\chi_R$ 可比。原模型的磁化率单调界和 $\chi_R/\chi_r\le C(R/r)^2$ 给第一式（先固定 $h$ 再令 $R\to\infty$）。对有符号探针用紧支正的光滑上盖，把其支撑由固定多个 $\psi$ 平移后严格为正之处覆盖；正相关和 Cauchy–Schwarz 给第二式。所有固定光滑探针按 $\sqrt{v_h(P)}$ 归一化后的各阶矩均一致有界，由 Ising 配对上界即得。[原磁化率的滑动尺度估计](fk-response-law.md)

取光滑 $g\ge|f|$、$g\ge0$。令 $K_{ik}(g)=\mathbb E_P X(g_{x_i,h})X(g_{x_k,h})$。这些数非负，且 $K_{ik}(g)\le C_g v_h(P)$。均匀的空间估计是
\[
           K_{ik}(g)/v_h(P)\le C_g\min(1,h/|x_i-x_k|).                        \tag{4}
\]
说明远端这半条不等式。原模型切线的二点分布在原点外有非负、径向递减的核 $G_P(d)$，由已有的径向 Yukawa 表示给出；允许原点有任意接触质量。$g_{x_i,h},g_{x_k,h}$ 的支撑间距若至少为 $d/2$，$d=|x_i-x_k|$，则 $K_{ik}(g)\le C_g h^6G_P(d/2)$。取 $t=c_\psi d$，使同一 $\psi_{0,t}$ 支撑内任意两点距离不超过 $d/2$，于是 $v_t(P)\ge(\int\psi)^2t^6 G_P(d/2)$。当 $d/h$ 大于固定常数时可使 $t\ge h$；原模型的同一方差比较给 $v_t(P)/v_h(P)\le C(t/h)^5$，这就导出 (4)。有限比值使用 Cauchy–Schwarz 即可。纯接触协方差在两源分离时直接为零。也可在原格上使用 MMS 两点界 $G(z)\le C\chi_{|z|}/|z|^3$ 和滑动磁化率界得同一估计。[原两点核的径向谱表示](fk-spectral-transition.md)

在格点上，任意四枚自旋满足
\[
 0\le\langle\sigma_a\sigma_b;\sigma_c\sigma_d\rangle
  \le G(a-c)G(b-d)+G(a-d)G(b-c).
\]
两端分别是 Griffiths 和 Lebowitz 不等式，也允许格点相同。用测试函数求和，再传子列矩，即得
$|\operatorname{Cov}(X(f_{x_i,h})^2,X(f_{x_k,h})^2)|\le2K_{ik}(g)^2$。因此
\[
 \operatorname{Var}\!\left(\frac{1}{Nv_h(P)}
                 \sum_i X(f_{x_i,h})^2\right)
       \le \frac{C_f}{N^2}\sum_{i,k}\min(1,h^2/|x_i-x_k|^2)
       \le C'_f h^2.                                                           \tag{5}
\]
对每个 $i$，以格距 $2^{-j}\asymp h$ 为单位，距离在 $[b,b+1)$ 中的中心数至多 $C(1+b)^2$，所以内和至多 $C/h$，而 $N\asymp h^{-3}$。取 $f=\psi$ 即得 $\widehat v_h/v_h(P)$ 的均方误差。

对以真方差归一化的 $F_i=\cos(X(f_{x_i,h})/\sqrt{v_h(P)})$，使用[光滑偶磁观测的平方窗协方差界](even-window-correlation.md)。余弦的二阶导数模至多一，两个有符号探针分别由非负源 $g_{x_i,h},g_{x_k,h}$ 上盖；该结果将 $|\operatorname{Cov}(F_i,F_k)|$ 控制为 $C v_h(P)^{-2}\operatorname{Cov}(X(g_{x_i,h})^2,X(g_{x_k,h})^2)$。由上面的 Lebowitz 界及 (4)，右边至多 $C_g\min(1,h^2/|x_i-x_k|^2)$。故 $N^{-1}\sum F_i$ 的方差同为 $O_f(h^2)$，其均值恰为 $\Phi_{T_hP}(f)$。
用经验方差替代真方差时，先限于 $|\widehat v_h/v_h-1|\le1/2$，且 $N^{-1}\sum_i X(f_{x_i,h})^2/v_h\le C_f+1$ 的事件。在此事件上，余弦 Lipschitz 界及 Cauchy–Schwarz 将两种样本均值的差控制为 $C'_f|\widehat v_h/v_h-1|$。由 (3)、(5)，事件补集概率至多 $C''_f h^2$，其上两种余弦均值相差至多二。因此
\[
 \mathbb E_P|\widehat v_h/v_h(P)-1|^2+
 \mathbb E_P|\widehat\Phi_h(f)-\Phi_{T_hP}(f)|^2\le C_{U,f}h^2 .              \tag{6}
\]

## 控制一份样本上的所有实尺度

只在二进点使用 (6) 和 Borel–Cantelli 已给 $o(h^\gamma)$，$\gamma<1$。传到整段实半径时，先将 $h=2^{-j}e^t$ 写在固定区间 $0\le t\le\log2$。考虑以确定方差 $v_h$ 归一化的三个居中样本均值，即 $\psi$ 读数平方、$f$ 读数平方和 $f$ 读数余弦，分别减去各自的真实均值。记其中任何一个为 $G_j(t)$。每个固定 $m\ge1$ 有
\[
    \mathbb E\|G_j\|_{L^2(dt)}^2\le C2^{-2j},
    \qquad \mathbb E\|G_j\|_{H^m(dt)}^2\le C_{m,f}.                          \tag{7}
\]
第一式来自前节的固定半径界。第二式中，$\partial_t^kX(f_{x_i,h})$ 是用固定光滑源 $(-y\cdot\nabla)^k f(y)$ 在同一尺度的读数。其高阶矩在除以 $\sqrt{v_h}$ 后统一有界。$|\partial_t^k v_h|/v_h\le C_k$ 由乘积求导、(3) 与 Cauchy–Schwarz 得到。有限乘积的各阶矩遂能控制所需的全部导数，先逐样本微分光滑探针，再由矩界交换期望。中心在此壳内保持固定，(7) 无格网端点跳跃。

一维区间上的插值给 $\|G\|_\infty^2\le C_m\|G\|_2^{2-1/m}\|G\|_{H^m}^{1/m}$（常数项已由非齐次范数包含）。用 Hölder 与 (7)，得到 $\mathbb E\sup_t |G_j(t)|^2\le C_m2^{-2j(1-1/(2m))}$。对于 $\gamma<1-1/(2m)$，按壳求和并在任意小的固定倍数 $2^{-j\gamma}$ 处应用 Borel–Cantelli，得 $\sup_t|G_j(t)|=o(2^{-j\gamma})$ 几乎必然。$m$ 可任大。特别地，前节替换经验方差所需的两个好事件最终在每个整壳同时成立。对 (2) 即得所称全部实尺度的样本结论。

## 局部重叠对切线选择的约束

在 $P,Q$ 下使用同一个只读 $X|_U$ 的估计 (2)。若 $a=\min(1,|\log(v_h(P)/v_h(Q))|)$ 非零，两份真实方差的相对半径为 $a/8$ 的邻域互不相交。由 (6)，两律在 $U$ 的共同质量至多 $Ch^2/a^2$。同理，若 $b=|\Phi_{T_hP}(f)-\Phi_{T_hQ}(f)|$ 非零，则以两者中点为界对 $\widehat\Phi_h(f)$ 作判决，有 $\theta\le C_f h^2/b^2$。合并两式并取 $h$ 充分小即得 (1)。这里用到的是有限尺度的概率估计，且 (1) 对每个实尺度同时成立。

若切线 $P,Q$ 不同，取一个实探针 $f$ 使 $\Delta=|\Phi_P(f)-\Phi_Q(f)|>0$。对任意 $L$ 充分大，在 $T_LP,T_LQ$ 下以 (2) 的 $h=1/L$ 微窗探测。它们在这个分辨率的真实规范律分别就是 $P,Q$。因此
\[
  1-d_{\rm TV}((T_LP)|_U,(T_LQ)|_U)\le C_{U,f} L^{-2}\Delta^{-2}.            \tag{8}
\]
两个 $T_L$ 所用的方差可完全不同，(2) 自动估计并消去它们。如果 $P,Q$ 都是尺度不变的，(8) 左边不随 $L$ 变，故在 $U$ 上奇异。若只预知二者在同一固定倍率 $b>1$ 下各自不变，取 $L=b^j$ 亦得相同结论。

令 $\mathcal T$ 为原模型所有磁场切线。若对某个有界非空开窗 $U$，$\inf_{P,Q\in\mathcal T}[1-d_{\rm TV}(P|_U,Q|_U)]>0$，则 (8) 与 $T_L\mathcal T=\mathcal T$ 排除任何不同的两枚切线，结合原模型紧性即得全实格距场极限唯一及既有的混合矩收敛。更一般地，在每一对固定的候选切线 $P,Q$ 上，只要存在 $L_j\to\infty$ 使其大尺度重叠乘以 $L_j^2$ 无界，也可排除这对切线不同。当前尚未在真实三维临界模型上建立这些局部重叠下界。
