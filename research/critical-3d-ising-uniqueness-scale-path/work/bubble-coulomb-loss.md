# 原球平方和的增长必须支付 Coulomb 振幅损失

固定三维临界最近邻无限自由态，球一律取欧氏球。记
\[
 H_r=\sum_{|x|\le r}G(x),\qquad B_r=\sum_{|x|\le r}G(x)^2,\qquad
 c_r=\frac{H_r^2}{\omega r^3 B_r},\qquad \omega=4\pi/3 .
\]
若采用本仓库原格点 Yukawa 展开、原四点反泡图下界及 Coulomb 端点刚性，则存在模型常数 \(\theta>0,C<\infty\)，对所有充分大的实起点 \(R\) 及所有实终点 \(S\ge R\)，有
\[
 \frac{H_S B_S^\theta}{S^2}
     \ \le\ (1+C R^{-1/3})\frac{H_R B_R^\theta}{R^2}.                 \tag{1}
\]
特别地，取 \(\eta=\theta/(1+2\theta)>0\)，有
\[
 \frac{H_S}{H_R}\le (1+C R^{-1/3})
       \left(\frac SR\right)^{2-\eta}c_R^{-\eta}.                    \tag{2}
\]
因此，两起点之间只要 \(B_S/B_R\) 很大，原相对经典振幅就至少失去该倍数的固定正幂。式 (2) 中，增长指数的损失和入口 \(c_R\) 所付的负幂恰是同一个 \(\eta\)。它进一步给出如下时长界：若实际区间上 \(H_S/H_R\ge(1-\varepsilon)(S/R)^2\)，\(0<\varepsilon<1\)，则 \(S/R\le [(1+C R^{-1/3})/(1-\varepsilon)]^{1/\eta}/c_R\)。只需两个端点的总增长达到条件，毋须假设每一步都增长得足够快。已有的[相对增长幂界](../../critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)用 \(c_R^{-1/2}\) 支付入口，沿用该稿的研究状态。这里使用的反泡图下界也属于仓内研究稿。[格点 Yukawa 展开](pointwise-difference.md) · [同球参与比、反泡图输入与逐步增长带](participation-ratio.md) · [Coulomb 位移亲和度](displacement-affinity.md)

## 单个起点的谱亏损

用原轴向 Stieltjes 测度在 \(m=\sqrt y\) 下的推前 \(\nu\)。取 \(k(x)=2\int_0^1v e^{-xv}\,dv\)，\(H^Y_r=C_0r^2\int k(mr)\nu(dm)\) 为连续 Yukawa 核在半径 \(r\) 球内的质量，\(C_0>0\) 为固定 Fourier 约定常数。令 \(\pi_r(dm)= k(mr)\nu(dm)/\int k(mr)\nu(dm)\)，
\[
       w_r=\int\min(1,mr)\pi_r(dm).
\]
球内积分和格胞求和由原格点展开给 \(|H_r-H^Y_r|\le Cr\)。原有限尺度下界 \(H_r\gtrsim r^{4/3}\) 使该误差相对于 \(H_r\) 至多为 \(Cr^{-1/3}\)。亲和度稿 (5)–(7) 给 \(w_r\asymp A_*-A^Y(r)\)，且原亲和度亏损 \(e_r=(A_*-A_r)_+\) 与其只差固定倍数及 \(O(r^{-1/6})\)。现在证明线性单尺度估计
\[
                    c_r\le Cw_r\le C'(e_r+r^{-1/6}).                 \tag{3}
\]
用到的四点信息只有定性阈值：给定任意固定 \(\varepsilon_0>0\)，存在 \(\delta_0>0,r_0<\infty\)，当 \(r\ge r_0\)、\(w_r\le\delta_0\) 时 \(c_r\le\varepsilon_0\)。否则存在 \(r_n\to\infty,\ w_{r_n}\to0,\ c_{r_n}>\varepsilon_0\)。由亲和度稿的原场单尺度刚性，原窗在该列趋于无质量高斯自由场，四阶缺口趋零，而反泡图 (7) 给该缺口 \(\ge c_\psi c_{r_n}\)。两者矛盾。这里未设定四阶缺口趋零的速率。[原格反泡图下界 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

当 \(s\ge1\)，有
\[
  0\le 1-\frac{k(sx)}{k(x)}\le \min(1,sx),\qquad
  \min(1,sx)\le s\min(1,x).
\]
第一式由把 \(e^{-(s-1)xv}\) 在 \(2v e^{-xv}dv/k(x)\) 下取平均得到。故对 \(s w_r\le\kappa\le1/2\)，精确的测度重加权给
\[
 1-\kappa\le\frac{H^Y_{sr}}{s^2 H^Y_r}\le1,\qquad
 w_{sr}=
 \frac{\int[k(smr)/k(mr)]\min(1,smr)\pi_r(dm)}
      {\int[k(smr)/k(mr)]\pi_r(dm)}
 \le 2\kappa .                                                       \tag{4}
\]
于是 \(H_{sr}\asymp s^2 H_r\) 一致适用于 \(1\le s\le\kappa/w_r\)、\(r\) 充分大。这里的比较常数对所有 \(\kappa\le1/2\) 通用。

设 \(s=2^n\) 是 \(\kappa/w_r\) 以下的最大二幂，\(T=sr\)，并先取 \(w_r\le\kappa/2\)。写 \(M_u=H_u^2/u^3\)。由 (4)，在 \(u=2^j r\le T\) 上有 \(M_u\le C(u/T)M_T\)，且 \(M_r/M_T\le C/s\)。原 MMS 环带上界给 \(B_{2u}-B_u\le CM_u\)。几何求和到 \(T\) 得 \(B_T\le B_r+C'M_T\)，因而
\[
                   \frac1{c_T}\le C_1+\frac{C_2}{s c_r}.            \tag{5}
\]
\(C_1,C_2\) 与 \(\kappa,r,n\) 无关。此时才固定阈值 \(\varepsilon_0<1/(2C_1)\)，再取 \(\kappa\le\min(1/2,\delta_0/2)\)。(4) 与定性阈值保证 \(c_T\le\varepsilon_0\)，从 (5) 得 \(c_r\le 2C_2 c_T/s\le Cw_r\)。若 \(w_r>\kappa/2\)，由 \(c_r\le |B(0,r)\cap\mathbb Z^3|/(\omega r^3)\le C\) 即得。若 \(w_r=0\)，(4) 对任意二幂成立，(5) 与同一阈值令 \(s\to\infty\) 将给 \(c_r=0\)，违反原有限球中 \(G(0)=1\)。至此证明 (3)。可同样取 (4) 的 \(s=2\) 并使用 \(1-k(2x)/k(x)\asymp\min(1,x)\)，得到原单步亏损
\[
                 \log(4H_r/H_{2r})\ \ge c c_r-Cr/H_r.               \tag{6}
\]

## 把连续振幅的损失逐段交给原平方和

连续球质量可直接求导，
\[
 -\frac{d\log(H^Y_r/r^2)}{d\log r}
       =\int D(mr)\pi_r(dm),\qquad D(x)=-x k'(x)/k(x)\asymp\min(1,x).
\]
确切地，\(D(x)\) 在小 \(x\) 为 \((2/3)x+O(x^2)\)，在大 \(x\) 趋于 \(2\)，在正轴严格为正；它有界，故可在谱积分中求导。若 \(1\le s\le2\)，则 \(k(sx)/k(x)\ge s^{-2}\)（变元替换后扩大正积分），分母不超过一。因此 \(w_{sr}\ge w_r/4\)，并由 (3) 有
\[
   \log\frac{H^Y_r/r^2}{H^Y_t/t^2}
       \ge c w_r\log(t/r)\ge c' c_r\log(t/r),\qquad r\le t\le2r.
\]
原格点薄壳至多含 \(C r^2(t-r+1)\) 个站。MMS 及固定倍率比较使各站 \(G(x)\le C H_r/r^3\)。故
\[
  \log(B_t/B_r)\le\frac{B_t-B_r}{B_r}
             \le C c_r[\log(t/r)+r^{-1}].
\]
选择固定正 \(\theta\) 足够小，利用 \(c_r\le C\)，得
\[
       \theta\log(B_t/B_r)
          \le \log\frac{H^Y_r/r^2}{H^Y_t/t^2}+C/r .
\]
把 \([R,S]\) 分成若干完整二倍步和最后一个不完整步。连续振幅的项望远镜相消，所有格点薄壳误差至多 \(C/R\)。最后只在两个端点用 \(|H-H^Y|\le Cr\) 及 \(H_r\gtrsim r^{4/3}\) 换回原球，即得 (1)，常数与 \(S/R\) 无关。最后 \(B_S\ge H_S^2/[\omega S^3(1+O(1/S))]\) 由球格点计数及 Cauchy–Schwarz 得到。将此下界及 \(B_R=H_R^2/(\omega R^3c_R)\) 代入 (1)，取 \(1/(1+2\theta)\) 次幂，就得到 (2)。

(1) 对任何真实区间成立；当 \(B_S/B_R\) 始终有界时，它仍允许任意长的近 Coulomb 时段。该估计约束两个起点间的原二点漂移，尚未给出固定倍率的唯一极限或同尺度四阶缺口关于 \(e_r\) 的显式上界。

若总损失本身很小，持续时间还有随损失一同消失的前因子。设 \(t=S/R\ge2\)，\(q=H_S/(t^2 H_R)\ge1/2\)。对球壳 \(R<|z|\le S\) 作 Cauchy–Schwarz，因 \(qt^2\ge2\)，有
\[
 \frac{B_S-B_R}{B_R}
 \ \ge\ \frac{(H_S-H_R)^2}{C S^3 B_R}
 \ \ge\ c\, t c_R q^2.
\]
由 (1) 又有 \(q(1+c\,t c_R q^2)^\theta\le1+C R^{-1/3}\)。在 \(q\ge1/2\) 的范围反解可得
\[
                 t c_R\le C_\theta[(1-q)_++R^{-1/3}].                \tag{7}
\]
所以一列区间若在两端间损失趋零，则 \(c_R S/R\to0\)。这里仍然不须观察任何中间半径。
