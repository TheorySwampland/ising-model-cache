# 一次奇偶消元后的临界二次倾斜与热浴漂移

2026-11-30，作者推导。固定[题面](../input/problem.md)中的无限体积临界自由态和紧支撑非负探针。本文给出一次保留奇子格的无条件估计，并构造原模型支撑内的外向漂移构型。非高斯子列所需的尺度一致回返概率仍待证明。

## 归一化

记 \(a_i=\varphi(i/R)/\sqrt{\mathbb E_\mu M_R(\varphi)^2}\)，\(Y=\sum_i a_i\sigma_i\)，\(T=\sum_i a_i\)，\(S=\sum_i a_i^2\)，\(a_*=\max_i a_i\)。所有常数可依赖于固定探针和 \(\beta_c\)。记 \(\chi_N=\sum_{|x|_\infty\le N}\mu(\sigma_0\sigma_x)\)。采用仓库由 Duminil-Copin–Panis 不等式推出的 \(cN^{4/3}\le\chi_N\le CN^2\)。探针在一个边长固定的立方体上有正下界。放大该立方体，在其内半立方体求两点重叠下界，得到 \(V_R=\mathbb E_\mu M_R(\varphi)^2\ge cR^3\chi_{\lfloor c'R\rfloor}\)。对整个支撑求和给出 \(V_R\le CR^3\chi_{\lceil C'R\rceil}\)。由此
\[
 cR^{1/2}\le T\le CR^{5/6},\qquad S\le CR^{-4/3},\qquad a_*\le CR^{-13/6}.
 \tag{1}
\]
这些界只用于固定探针的空间计数和余项。磁化率取无限体积临界自由态的值。[磁化率推导](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) · [原始两点估计](https://arxiv.org/abs/2404.05700)

## 全部保留构型上的消元

记 \(\eta=(\sigma_j)_{j\ {\rm odd}}\)，奇偶按三个坐标之和定义。给定全部奇自旋，原态的偶自旋为独立符号，均值为 \(t_i=\tanh H_i,\ H_i=\beta_c\sum_{j\sim i}\eta_j\)。对于任意有限组偶点，这由 DLR 条件律直接得到。设
\[
 m=\sum_{j\ {\rm odd}}a_j\eta_j+\sum_{i\ {\rm even}}a_it_i,\qquad
 A=\sum_{i\ {\rm even}}a_i^2(1-t_i^2),\qquad
 \xi=Y-m .
 \tag{2}
\]
则 \(m=\mu(Y\mid\eta)\)，\(A=\operatorname{Var}_\mu(Y\mid\eta)\)。取上述局部函数版本，对所有奇自旋记录一致成立下式。
\[
 \left|\log\mu(e^{Y^2/2}\mid\eta)-\frac{m^2}{2}-\frac{Am^2}{2}\right|
 \le C R^{-1}.
 \tag{3}
\]
特别地，即便 \(m\) 达到 \(T\) 的量级，(3) 仍是对数密度的绝对误差。原有奇偶条件乘积和保留条件方差的思路见[条件高斯源实验](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/conditional-gaussian-source-experiment.md)。本次估计直接控制系数为 \(1/2\) 的整个二次指数。

**证明。** 固定 \(\eta\)，写 \(\pi=\mu(\cdot\mid\eta)\)。引入乘积测度 \(d\pi_m=e^{m\xi}d\pi/\pi(e^{m\xi})\)。第 \(i\) 个偶自旋的局部场变为 \(H_i+ma_i\)。逐项展开 \(\log\cosh\)，其三阶导数一致有界，故
\[
 \log\pi(e^{m\xi})=\tfrac12m^2 A+O(|m|^3 a_*S).
\]
(1) 给 \(T^3 a_* S=O(R^{-1})\)。在 \(\pi_m\) 下，\(\xi\) 的均值 \(u\) 满足 \(|u|\le |m|S\le TS\le CR^{-1/2}\)，中心化的 \(\xi-u\) 由独立有界变量的 Hoeffding 界具有次高斯方差参数 \(S\)。使用一个独立标准正态变量积分，对 \(b\in\{1,2\}\) 及充分大的 \(R\) 得
\[
 1\le \pi_m(e^{b\xi^2/2})
 \le(1-bS)^{-1/2}\exp\!\left(\frac{bu^2}{2(1-bS)}\right)
 \le 1+C R^{-1}.
 \tag{4}
\]
将 \(e^{Y^2/2}=e^{m^2/2}e^{m\xi}e^{\xi^2/2}\) 分三项取期望即得 (3)。

设 \(d\nu=e^{Y^2/2}d\mu/Z_R\)。给定奇自旋，\(\nu\) 的条件律为 \(e^{\xi^2/2}d\pi_m/\pi_m(e^{\xi^2/2})\)。用 \(x^2e^{x^2/2}\le 2(e^{x^2}-1)\) 和 (4) 得
\[
 \sup_\eta\mathbb E_\nu[(Y-m)^2\mid\eta]\le CR^{-1}.                 \tag{5}
\]
设 \(\widehat\nu\) 是奇自旋原边际 \(\mu^O\) 乘上 \(\exp((1+A)m^2/2)\) 并归一化得到的测度。(3) 在归一化前后各使用一次，给
\[
  \left\|\log\frac{d\nu^O}{d\widehat\nu}\right\|_\infty\le 2CR^{-1}.
  \tag{6}
\]
例如，固定 \(K,\epsilon>0\) 时，\(\nu(|Y|\le K+\epsilon)\ge e^{-2C/R}\widehat\nu(|m|\le K)-CR^{-1}\epsilon^{-2}\)。交换 \(m,Y\) 并用 (6) 的另一侧也能传回。这把一致正质量的问题转到只依赖奇自旋的显式概率律上。

原边际中 \(\operatorname{Var}(m)=1-\bar A\)，其中 \(\bar A=\mu^O(A)\)。等价地，(3) 中的主指数可以写成
\[
 \frac{m^2}{2(1-\bar A)}+\frac12(A-\bar A)m^2+O(S^2T^2).
 \tag{7}
\]
\(S^2T^2=O(R^{-1})\)，而 (1) 对 \(ST^2\) 只给 \(O(R^{1/3})\)。逐记录消元因此保留了局部条件方差与大磁化的相关性。

## 实际热浴的条件漂移

采用速率一的连续时间单自旋热浴。令 \(p_i=\nu(\sigma_i=+\mid\sigma_{\ne i})\)。它对应的局部场为 \(\beta_c\sum_{j\sim i}\sigma_j+a_i\sum_{j\ne i}a_j\sigma_j\)。由 (1) 知 \(a_*T=O(R^{-4/3})\)，故全部 \(p_i\in[\ell,1-\ell]\)，其中 \(\ell>0\) 可取与大尺度无关。

对于奇点 \(i\)，记 \(q_i=\nu(\sigma_i=+\mid\eta_{\ne i})\)。固定可积的奇自旋局部测试 \(w(\eta)\)。将原热浴生成元 \(L^\nu w\) 在 \(\eta\) 上取条件期望，得到奇边际的单点热浴生成元，但每个奇点的速率乘以
\[
 r_i(\eta_{\ne i})=
 \frac{\mathbb E_\nu[p_i(1-p_i)\mid\eta_{\ne i}]}{q_i(1-q_i)},
 \qquad 4\ell(1-\ell)\le r_i\le 1.                                  \tag{8}
\]
具体地，当 \(\eta_i=+\) 时，条件平均翻转率是 \(\mathbb E_\nu[p_i(1-p_i)\mid\eta_{\ne i}]/q_i=r_i(1-q_i)\)。当 \(\eta_i=-\) 时为 \(r_i q_i\)。第一式在给定 \(\sigma_{\ne i}\) 后对 \(\mathbf 1_{\{\sigma_i=+\}}(1-p_i)\) 取期望即得。上下界分别来自有限能量与条件方差分解。偶点更新对 \(w\) 的瞬时改变量为零。(8) 识别的是平稳条件平均漂移。动态投影能否成为自洽的 Markov 过程还需其它条件。

在生成元判据中可以取只依赖奇自旋的事件和 Lyapunov 函数，直接用 (8) 计算平均漂移，继而用 (5) 转回实际磁化。各点的 \(r_i\) 保留在有符号漂移的求和内部。统一椭圆界只直接比较正的 Dirichlet 型。实际未决的空间问题是奇子格边际在 (3) 的重加权下，能否使 \(m\) 在固定区间内保有尺度一致的正质量。一次消元给出了完整权重与真实平均时钟，尚缺其对大 \(m\) 的恢复估计。

## 一个外向漂移构型

最直接的点态候选 \(W=Y^2\) 在实际支撑上失败。下面的确定性周期构型对任意 \(\beta_c>0\) 均可构造。先在
\[
 x_1+2x_2+3x_3=0\pmod 7
\]
的点取负，其余取正。六个邻居的剩余类遍历除本身外的全部类，故自旋均值为 \(5/7\)，局域条件均值的空间平均为 \((t_6+6t_4)/7\)，其中 \(t_k=\tanh(k\beta_c)\)。在体积分数 \(\theta\) 的厚平板内放此构型，其余放全负自旋，再周期延拓。\(\theta_0=7/12\) 给出零平均磁化，却给出界面误差以外的正平均局域条件均值 \((6t_4-4t_6)/12>0\)。严格正性由 \(\tanh\) 在正半轴的严格凹性推出。选一个略大于 \(\theta_0\) 的有理数 \(\theta\)，并取充分厚、整除周期的平板。每周期的界面邻点比率为 \(O(1/\text{板厚})\)。由此可使最终周期构型同时满足平均自旋 \(s>0\)，平均的 \(\tanh(\beta_c\sum_{j\sim i}\sigma_j)-\sigma_i\) 为 \(d>0\)。

固定上述周期后，紧支撑光滑探针加权的周期平均收敛到每周期平均。因此在该构型下 \(Y/T\to s\)，\(L^\mu Y/T\to d\)。对充分大 \(R\)，\(Y>a_*\)，每个带权点的附加条件场 \(a_i(Y-a_i\sigma_i)\ge0\)，所以 \(L^\nu Y\ge L^\mu Y\ge dT/2\)。实际热浴满足
\[
 L^\nu(Y^2)=2Y L^\nu Y+
        2\sum_i a_i^2\bigl(1-\sigma_i(2p_i-1)\bigr)
 \ge c T^2 .                                                       \tag{9}
\]
只需在有限的探针支撑及其最近邻上指定这个图样。该事件在每个固定尺度具有正 \(\nu\) 概率，由 (1) 它包含任意大的 \(Y\)。在正尾部凸且严格递增的可微标量函数 \(W(Y)\) 也满足 \(L^\nu W(Y)\ge W'(Y)L^\nu Y\) 一旦所有一步邻值都在该尾部。本构型给出的是点态漂移的障碍。其概率可以随尺度衰减，关于大磁化区域条件平均的回返估计仍然开放。
