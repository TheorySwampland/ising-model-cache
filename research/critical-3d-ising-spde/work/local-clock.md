# 用局域可逆时钟识别倾斜态的外场恢复力

2026-11-30，作者推导。目标是从独立的空间或动力学信息给 \(D_R=3-\mu(Y_R^4)\) 建立非消失下界。本稿改变每个自旋的更新速度，保持真实临界二次倾斜平衡态。对同一个生成元，从普通外场条件分布起步时，其磁化初始漂移在整个正场范围内严格向内，并以相对精度识别物理磁化响应。所得幅度仍依赖于 \(D_R\)。

## 单个局域时钟

沿用[真实翻转率与辅助场](path-entropy.md)的记号。\(Y=\sum a_x\sigma_x\)，\(\mu_h\propto e^{hY}\mu\)，\(\nu\propto e^{Y^2/2}\mu\)，\(S=\sum a_x^2,\ A=\sum a_x,\ a_*=\max a_x,\ \epsilon=(D_R/3)^{1/4}\)。辅助量 \(H\) 的边际密度为 \(\pi(h)=e^{-h^2/2}M(h)/(\sqrt{2\pi}Z_R)\)，记 \(m(h)=\mu_h(Y)\)、\(d(h)=h-m(h)\)，则 \(-\partial_h\log\pi(h)=d(h)\)。

对所有待比较的热浴，在点 \(x\) 使用同一时钟速度
\[
 k_x=\cosh^2 u_x,\qquad u_x=\beta_c\sum_{z\sim x}\sigma_z .
\]
该速度仅取决于原来六个邻居，位于 \([1,\cosh^2(6\beta_c)]\)。在更新点自身翻转前后速度相同，所以任一相应的 Gibbs 态仍满足详细平衡。记 \(L_*^\nu\) 为以此速度按真实倾斜条件律重抽的生成元，与速率一的 \(L^\nu\) 区分。

任意固定 \(h_0>0\)，充分大 \(R\) 在 \(h_0\le h\le A\) 上一致地有
\[
 \boxed{\quad -\frac{\mu_h(L_*^\nu Y)}{S}
       =d(h)\,[1+O_{\varphi,h_0}(R^{-1/2})] .\quad}              \tag{1}
\]
特别地，即使在可能的 \(D_R\to0\) 序列上，在固定 \(h>0\) 处也保留实际响应的相对量级。这里有两种测度：生成元 \(L_*^\nu\) 保留 \(\nu\)，初始期望取自 \(\mu_h\)。给定 \(H=h\) 的真实联合平衡态恰有自旋条件律 \(\mu_h\)。这与给定自旋磁化数值 \(Y=h\) 的条件律有别。

## 证明

令 \(W_x=Y-a_x\sigma_x\)，它在更新 \(x\) 时不变。在 \(\mu_h\) 下相同速度更新但使用普通外场 \(h a_x\) 时，生成元作用在 \(Y\) 的期望为零。相减可得
\[
 \mu_h(L_*^\nu Y)
  =\sum_x a_x\,\mu_h\left[
      \frac{\tanh(u_x+a_xW_x)-\tanh(u_x+h a_x)}
           {1-\tanh^2u_x}\right].                                  \tag{2}
\]
因此在比较的第一次 Taylor 系数中，局部易磁化率已经由时钟消去。对 \(|u|\le6\beta_c\)、\(|s|,|z|\le1\)，中值定理给出
\[
 \left|\frac{\tanh(u+z)-\tanh(u+s)}{1-\tanh^2u}-(z-s)\right|
 \le C(|z|+|s|)|z-s|.
\]
这里 \(|a_x W_x|,h a_x\le Aa_*=o(1)\)。从 (2) 中取线性项得到 \(S(m(h)-h)-\sum_x a_x^3\mu_h\sigma_x\)，后一项绝对值至多 \(Sa_*\)。沿同号场射线 GHS 给 \(\operatorname{Var}_{\mu_h}Y\le1\) 和 \(0\le m(h)\le h\)。所以 Cauchy–Schwarz 给 \(\mu_h[(|W_x|+h)|W_x-h|]\le C(1+h)(1+d(h))\)。总误差在除以 \(S\) 后至多
\[
 C a_*[1+(1+h)(1+d(h))].                                          \tag{3}
\]

要得到相对估计，使用正探针的 Lee–Yang 乘积。若零点参数为 \(p_j\)，有 \(\sum p_j^2=\epsilon^4,\ \max p_j\le\epsilon^2\)，故
\[
 d(h)=\tfrac12 h^3\sum_j\frac{p_j^2}{1+p_j h^2/2}
 \ge\frac{\epsilon^4 h^3}{2(1+\epsilon^2h^2/2)} .
\]
对所有 \(h\ge h_0\) 这给 \((1+h)/d(h)\le C_{h_0}/D_R\)。再由[路径熵原稿 (3)](path-entropy.md)的 \(D_R^{-1}\le C A^2 q_R^2\)，以及 \(A\le CR^{5/6}\)、\(a_*\le CR^{-13/6}\)，有 \(a_*/D_R\le C R^{-1/2}q_R^2\)。余下 \(a_*(1+h)\le C R^{-4/3}\)，代入 (3) 即得 (1)。在固定 \(h\) 时 \(d(h)\) 与 \(D_R\) 可用仅依赖 \(h\) 的常数双向比较；在 \(h=u/\epsilon\)、\(0<c\le u\le C\) 时 \(d(h)\asymp\epsilon\)。后一范围在大尺度包含于 \((0,A]\)，因为 \(A\gtrsim R^{1/2},\ \epsilon^{-2}\le2Aq_R\)。[原态有限场 CA9](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)

也可针对单个给定 \(h\) 选取连续延拓的割线速度
\[
 k_{x,h}=\frac{a_x(W_x-h)}
                  {\tanh(u_x+a_xW_x)-\tanh(u_x+a_xh)} .
\]
此速度取决于其余自旋和指定的外场参数，对两个 Gibbs 态分别满足详细平衡。它使 (2) 的右端精确等于 \(S(m(h)-h)-\sum_xa_x^3\mu_h\sigma_x\)。该接触项在正场非负，因此在此 \(h\) 专用的时钟下，内向读数从下方控制 \(d(h)\)。式 (1) 的长处是使用一个局域时钟，所有 \(h\) 共用它。

## 普通外场下的向内漂移与回返

若把 \(\mu_h\) 下的带符号读数沿辅助场积分，固定 \(K>0\) 时有严格恒等式
\[
 \int_K^A d(h)\,\pi(h)\,dh=\pi(K)-\pi(A).
\]
在 \(D_R\to0\) 的假设下 \(\pi(K)\asymp\epsilon,\ \pi(A)=o(\epsilon)\)，由辅助场包络及 \(A\epsilon\to\infty\) 得到。于是积分式 (1) 的向内信号是 \(S\epsilon\) 量级。这定量展示了为何各磁场条件下都看见正确符号，整体仍可只给趋零的恢复系数。要推进静态目标，必须用原三维空间结构独立提高该幅度，或证明对线性反馈过程的有界区间占用估计。这两项均未由调节时钟得到。
