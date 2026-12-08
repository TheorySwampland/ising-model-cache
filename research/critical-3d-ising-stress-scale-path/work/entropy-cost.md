# 两磁窗对应变的熵代价

取[无白接触的实际磁切线与固定的小立方体](magnetic-metric.md)，以及非零紧支光滑位移 \(h\)。任何在同一子列实现全体普通**两磁** Ward 的原格候选，在这一个固定应变上的普通 \(L\log L\) 范数必趋于无穷。还能在原格几何源的有限形变端点，以有限多只普通窗浮现的相对熵定量检测这一代价。磁窗分辨率和原格距按先后顺序取极限。

## 正二次磁观测的指数范数

在 \(Dh\) 的对称部分非零处选一小立方体和窄方向锥，使 \((h(y)-h(z))\cdot(y-z)\) 在锥中的点对上定号，绝对值至少 \(c_h |y-z|^2\)。取[度量判别式](magnetic-metric.md)的尺度 \(r=2^{-n}\downarrow0\)，满足 \(M(r)=\int_{|x|<r}k(|x|)dx\le C n^2r^3 k(r)\)。在立方体以间距 \(Dr\) 放 \(N\asymp r^{-3}\) 对体积积分一的非负光滑窗 \(f_i,g_i\)，每对不同窗的点距至多 \(r\)，方向均在该锥。记
\[
 Z=N^{-1}\sum_i X(f_i)X(g_i),\qquad m=\mathbb E Z\ge k(r),\qquad P=Z/m-1 .
\]
由 \(-s k'(s)\ge k(s)\)，有 \(|W_h(P)|\ge c_h\)。真实中心化方差 \(\mathbb E P^2\le C(n^4r^3+r^2)\le C'r^2\)。同中心的两条跨配对最多付 \(C n^4 k(r)^2\)，不同中心每条跨配对至多 \(C k(r)/|i-j|\)，由三维求和及 Lebowitz 界得此式。令 \(Q=Z^{G}/m\) 在具有**完全相同窗协方差**的 Gaussian 向量上计算。上式估计的恰是这两条跨缩并，故也有 \(\mathbb EQ=1,\ \operatorname{Var}Q\le C r^2\)。

对每个 \(j\)，展开未居中的正系数磁多项式，Wick 上界给 \(\mathbb E(Z/m)^{2j}\le\mathbb E Q^{2j}\)。有限维对称 Gaussian 二次式对角化为 \(Q-1=\sum\lambda_i(G_i^2-1)\)，其中 \(\sum\lambda_i^2\le C r^2\)。在 \(|u|\le c/r\) 用 Gaussian 对数矩母函数及 \(|2u\lambda_i|<1/2\)，得 \(\mathbb E\exp(u(Q-1))\le \exp(Cu^2r^2)\)。取 \(u=c/r\)，按偶次级数比较两边的 cosh，有
\[
   \mathbb E e^{u|P|}\le 2 e^u\mathbb E\cosh(uQ)\le C e^{2u}.
\]
因此 \(\Pr(|P|>s)\le C e^{-u(s-2)}\)。在 \(|P|\le4\) 上用 \(e^{t|P|}-1\le t|P|+t^2e^{4t}|P|^2\)，在余下部分对上述尾界积分。取 \(t=\frac18\log(1/r)\)，得 \(\mathbb E(e^{t|P|}-1)\to0\)。以 \(\Psi(s)=e^s-1\) 定义 Luxemburg 范数，遂有 \(\|P\|_{\Psi}\le C/\log(1/r)\)，共轭 Young 函数 \(\Psi^*(s)\) 在无穷远按 \(s\log(1+s)\) 增长。原格固定 \(r\) 时采用相同有限窗、格上中心化及实际均值归一；固定阶矩收敛保证同样的二、四矩界，Gaussian 比较在格上直接对全部偶矩成立。故只要这一批二磁读数的归一误差小于 \(c_h/2\)，Orlicz–Hölder 就给
\[
             \|T_a(\operatorname{sym}\nabla h)\|_{\Psi^*}
                       \ge c'_h\log(1/r).
\]
先取充分细的格距，再缩小磁窗。该结果仅由候选的二次读数强迫，没有把对多项式的收敛升级为候选对有界非线性观测的收敛。

若有正白接触但 \(\int_0^{r_0}s^2k(s)^2ds=\infty\)，同一论证适用于在观测区有非零应变的无散度剪切。取非负对称截断 \(0\le\chi_\epsilon(y,z)\le1\)，限于小立方体、上述方向锥和 \(\epsilon<|y-z|<r_0\)，令 \(J_\epsilon=\int\chi_\epsilon k^2\to\infty\)。联合源 \(B=\chi_\epsilon k/J_\epsilon\) 均值为一、\(\|B\|_2\le J_\epsilon^{-1/2}\)，绝对 Ward 至少 \(c_h\)。在离对角正距的锥内以非负光滑乘积有限和一致逼近它并重新归一，再在该档送格距趋零。[白接触情形的四点界](white-shear.md)及相同 Gaussian 两个缩并给中心方差至多 \(C/J_\epsilon\)。以 \(J_\epsilon^{-1/2}\) 替换上面的 \(r\)，预算至少为 \(c\log J_\epsilon\)，在 \(k(s)\asymp s^{-3/2}\) 时为 \(c\log\log(1/\epsilon)\)。

## 有限形变的相对熵下界

回到无白接触子列。把流方向选成在上述小锥内收缩。对充分小 \(t>0\)，流 \(\varphi_t\) 在锥中的跨窗点距至少按比例 \(1-c t\) 缩小。于是形变态的 \(\mathbb E_t Z-m\ge c t k(r)\)，且其方差仍至多 \(C r^2 k(r)^2\)（小位移下空间尺度选择、窗包络与中心间隔可统一，如[原计算](magnetic-metric.md)）。在原态，用**未按 \(m\) 归一**的 Gaussian 二次式；其中心谱平方和至多 \(C r^2 k(r)^2\)。取 \(u=c_0/(r k(r))\)，正系数偶矩界给 \(\mathbb E e^{uZ}\le2\mathbb E\cosh(u Z^G)\le C e^{u m}\)。以两个真实均值的中点为阈值，原态上侧概率至多 \(C e^{-c t/r}\)，收缩态该概率在 \(t\ge C' r\) 时至少 \(3/4\)。将联合磁观测推到这个二值事件，数据处理即给
\[
 D_{\rm KL}\bigl(\operatorname{Law}_t((X(f_i),X(g_i))_i)
          \,\|\,\operatorname{Law}_0((X(f_i),X(g_i))_i)\bigr)
                         \ge c t/r-C .
\]
膨胀时可以在逆流或对侧测量收缩。对[有正权的格上几何输运端点](compressible-flow.md)，固定 \(r,t\) 后，端点在该二次统计及其平方上有原格收敛，原态仍有真正有限维 Gaussian 比较。直接在格上使用同一极限中点和这些界（或略调整阈值），沿同一原磁子列得到相同量级的相对熵下界。它约束几何比较路径在实际磁观测上的概率代价，正镜距应力的反射范数还有单独的控制问题。
