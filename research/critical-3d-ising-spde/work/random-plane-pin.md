# 稀疏平面上随机硬钉扎的逐样本方差损失

2026-11-30，作者推导。在[预定稀疏平面](spatial-field-screen.md)的原临界 SQ 尺度上，令 \(u=(\chi_R/R^3)^{1/2}\)、\(P=P_R\)、\(n=|P|\asymp u^{-2}\)、\(B=b\sum_{i\in P}\sigma_i\)，其中 \(b=(\operatorname{Var}_\mu\sum_{i\in P}\sigma_i)^{-1/2}\asymp u\)。保持原体探针 \(Y=M_R(\varphi)/\sqrt{V_R}\)。给定 \(h>0\)，记 \(A(h)=1-\operatorname{Var}_{hB}Y\)。在每个网点独立以概率 \(p(h)=\tanh(hb)\) 选点，对选中的集合 \(S\) 将自旋全钉为正。记 \(\mu_S=\mu(\cdot\mid\sigma_i=+\ \forall i\in S)\)，\(a(S)=1-\operatorname{Var}_{\mu_S}Y\)。

在继承下界 \(d_R=R^{-2/5}[\log(2+R)]^{-7/5}\) 的无界尺度上，普通独立选点有
\[
 a(S)=(1+o_{\mathbb P}(1))A(h),\qquad A(h)\ge c_h d_R .
 \tag{1}
\]
也可将 \(S\) 取为在 \(P\) 中**均匀无放回**选取的恰好 \(\lfloor np(h)\rfloor=\Theta_h(u^{-1})\) 个点。以下给出按单个样本的概率界。原先普通 pin 路线已比较同一光滑体源的 iid/Poisson 平均产生率与磁场平均响应；此前稀疏边界面使用整张面的单点场强。本稿比较一个平面源与另一体读数的真实条件方差，保留独立的抽点律和固定计数律。[普通钉扎平均量 OA3–OA5](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md) · [边界面场强 SBP3–SBP4](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md)

## 输入与精确混合

除 \(v_i=\mu(Y\sigma_i)\le Cu\) 外，稀疏面的各行满足
\[
 \sup_{i\in P}\sum_{j\in P\setminus\{i\}}G_{ij}\le C,\qquad
 \sup_{i\in P}\sum_{j\in P\setminus\{i\}}G_{ij}^2\le C u .          \tag{2}
\]
第一项是已用的表面行和。第二项利用 SQ 记录 \(g_R\asymp u^2\) 及平面间距 \(L\asymp Ru\)。网格距离 \(k\ge1\) 有 \(O(k)\) 个点，\(G_{ij}^2\le Cg_R^2(R/(kL))^3\)。求和给 \(C g_R^2 R^3/L^3=O(u)\)。越出记录半径的定倍余段由 \(G_{ij}\le Cg_R\) 贡献 \(O(ng_R^2)=O(u^2)\)。这一步保留了严格排除 \(i=j\) 的平方和。[SQ 输入 WC4](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

写 \(\pi_p\) 为独立 Bernoulli 选点律。令
\[
 Z(S)=\mu\!\prod_{i\in S}(1+\sigma_i)=2^{|S|}\mu(\sigma_S=+),\qquad
 Q_p(S)=\frac{Z(S)}{\mathbb E_{\pi_p}Z}\pi_p(S),\qquad m(S)=\mu_SY .
\]
因 \(1+p\sigma_i=e^{hb\sigma_i}/\cosh(hb)\)，混合 \(\sum_S Q_p(S)\mu_S\) 精确等于 \(\mu_{hB}\)，且
\[
 \mathbb E_{Q_p}a(S)=A(h)+\operatorname{Var}_{Q_p}m(S).             \tag{3}
\]
GHS 及其正硬场极限给 \(0\le a(S)\le1\) 且 \(a\) 随集合增大而增加。加一枚此前未钉的 \(j\) 将 \(\mu_S F\) 改变 \(\operatorname{Cov}_S(F,\sigma_j)/(1+\mu_S\sigma_j)\)。由非负场下二点支配，对 \(F=Y\) 这个增量介于 \(0\) 与 \(Cu\)；对 \(F=\sigma_i\) 它至多为 \(G_{ij}\)。特别是
\[
 0\le m(S)\le Cu|S|,\qquad
 0\le \mu_S\sigma_i\le\sum_{j\in S}G_{ij}\quad(i\notin S).
 \tag{4}
\]
正场 GKS 也给 \(a(S)\le m(S)^2\)。因此仅使用 \(o(u^{-1})\) 枚硬钉时，即使允许任意挑取位置，也无法在这张面上获得常数损失。

## 从加权掩码回到普通选点

以下常数在 \(h\) 遍历固定正紧区间时一致。对 \(Z\) 使用独立 Bernoulli 的 Efron–Stein 不等式。把 \(i\) 暂时删去，余集写为 \(S_-\)；\(Z(S_-+i)-Z(S_-)=Z(S_-)\mu_{S_-}\sigma_i\)。以全局 \(\mathbb E_\pi Z^2\) 归一，因 \(Z\) 单调，有
\[
 \frac{\operatorname{Var}_\pi Z}{\mathbb E_\pi Z^2}
 \le p\sum_i \mathbb E_{Q_{2,-i}}\!\left(\sum_{j\in S_-}G_{ij}\right)^2 ,
 \tag{5}
\]
其中 \(Q_{2,-i}\) 以 \(Z(S_-)^2\) 重加权余点。加入新点的该权重比为 \((1+\mu_{S_-}\sigma_j)^2\le4\)。所以各点给定其余点的条件占用率至多为 \(4p/(1+3p)\)，逐点用相同均匀随机数暴露即可由独立占用率 \(4p\) 的掩码上界。由 (2)，右边至多 \(Cnp(p^2+pu)=O(u)\)。这推出
\[
 \chi^2(Q_p\Vert\pi_p)=\frac{\operatorname{Var}_\pi Z}{(\mathbb E_\pi Z)^2}
 \le Cu.                                                              \tag{6}
\]
由于 \(1\le\mathbb E_\pi Z=\mu(e^{hB})/\cosh(hb)^n\le e^{h^2/2}\)（下界用 GKS），典型 \(S\) 的原态全正概率等于 \(2^{-|S|}(\mathbb E_\pi Z)(1+o_{\mathbb P}(1))\)。普通样本的结论涉及主动钉扎；在不施场的原自旋构型中，恰好这些自旋同时取正仍是稀有事件。

由 (4) 与同一乘积方差不等式，\(\operatorname{Var}_\pi m\le Cnpu^2=O(u)\)。令 \(X=m-\mathbb E_\pi m\)，再对 \(X^2\) 用一次不等式。固定其它坐标时，\(|X_+^2-X_-^2|\le Cu(2|X_-|+Cu)\)，且 \(\mathbb E X_-^2\le \mathbb E_\pi X^2/(1-p)\)。故 \(\mathbb E_\pi X^4=O(u^2)\)。由 (6) 和 Cauchy–Schwarz 得 \(\operatorname{Var}_{Q_p}m\le\mathbb E_{Q_p}X^2=O(u)\)。写 \(a_0(h)=\mathbb E_{\pi_{p(h)}}a\)。由 (3)、(6) 及 \(a^2\le a\)，
\[
 |a_0(h)-A(h)|\le C\big(\sqrt{u\,a_0(h)}+u\big)
              \le C'\big(\sqrt{u\,A(h)}+u\big).                       \tag{7}
\]
末步由前一不等式解二次式。不同钉扎掩码间的磁化均值波动和掩码重加权均已计入。

## 相对集中与固定钉数

令 \(J=-\kappa(Y,Y,B,B)\)。已有逐根比较给 \(cJ\le A(t)\le CJ\)，一致于上述正紧区间。还需要相对 Lipschitz 界 \(0\le A'(t)\le C J\)。在[逐根删域公式 (2)–(4)](source-geometry.md)中取源 \(B\)，每个删域记录 \(D\) 的因子为 \(1-(M_D/M)^2\)，其导数是 \(2(M_D/M)^2[(\log M)'-(\log M_D)']\)。GKS 给两图的磁化有序；因 \(M\ge M_D\ge1\) 且 \(M_D'\ge0\)，差至多 \(M'-M_D'\)。偶阶矩的有序 Wick 增量上界允许逐项求导，得到
\[
 M'-M_D'\le t[e^{t^2/2}-v_D e^{v_Dt^2/2}]
           \le C(1-v_D),\qquad v_D=\operatorname{Var}_{D}B .
\]
对根对权重求和，删域损失 \((1-v_D)\) 的平均即 \(J/2\)，证毕。该论证可先在有限自由盒进行，用不含体积的差商界取极限；这已足以取得下文的 Lipschitz 控制。

令 \(f(p)=\mathbb E_{\pi_p}a\)。加点时原条件二次矩 \(\mu_S Y^2\) 单调增加，故
\[
 0\le \Delta_i a(S_-)\le 2m(S_-)\Delta_i m+(\Delta_i m)^2 .
\]
在 \(|S_-|\le C_0/u\) 内，右端至多 \(C u\)；选择足够大的固定 \(C_0\)，余事件的普通概率至多 \(e^{-c/u}\)。再用 \(0\le a\le1\) 和 Russo 微分式 \(f'(p)=\sum_i\mathbb E_{\pi_{p,-i}}\Delta_i a\)，得到
\[
 \operatorname{Var}_{\pi_p}a
 \le Cu\,p f'(p)+O(e^{-c'/u})
 \le C'u\,a_0'(t)+O(e^{-c'/u}),\qquad p=\tanh(tb).                  \tag{8}
\]
其中 \(p/p'(t)\) 在固定 \(t\) 区间有界。这个估计保留了真实掩码响应的导数，避免每个位置都付最坏跳幅。

在 \(J/u\to\infty\) 的尺度上，令 \(x=u/J\)、\(\delta=x^{1/4}\)。分别对 \([h-\delta,h]\) 与 \([h,h+\delta]\) 积分 (8)；由 (7) 和上面的 Lipschitz 界，每个区间的 \(a_0\) 总增量至多 \(C J(\delta+\sqrt{x}+x)\)。故各有一个确定强度 \(t_\pm\)，其样本方差至多 \(C u J+O(e^{-c'/u})\)。用相同独立均匀数耦合所有强度的掩码；由单调性，\(a(S(h))\) 夹在两端的样本值之间。Chebyshev 界、(7) 与 \(A(h)\asymp J\) 于是给
\[
 \mathbb P_\pi\!\left(|a(S(h))/A(h)-1|>C\delta\right)\le C\sqrt{x}.
 \tag{9}
\]
取紧区间内步长 \(\delta\) 的强度网格，按点应用 (9)，再用两端样本的单调性与 \(A\) 的 Lipschitz 界插值，可将结论推广到整段强度同时成立，例外概率为 \(O(x^{1/4})\)。证明时在略大的固定正紧区间上选取 \(t_\pm\)。在 (1) 的尺度上 \(J\ge c d_R\)，\(u\le C R^{-1/2}=o(d_R)\)，故满足前提。

对于预先固定的钉数 \(m=\lfloor np(h)\rfloor\)，按上述均匀数由小到大依次选点，取前 \(m\) 个。用 \(h-\delta,h+\delta\) 的 Bernoulli 掩码夹住前 \(m\) 个：两边期望钉数与 \(m\) 的差均至少 \(c\delta/u\)，而 \(\delta^2/u\to\infty\)。二项式浓缩给夹住失败的概率至多 \(2e^{-c\delta^2/u}\)。在两端使用 (9) 及 \(A\) 的 Lipschitz 界，即得相同的相对传递。该结果已经在普通随机位置上保留 \(A(h)\) 的真实大小。它仍随 \(d_R\) 衰减时，钉扎结论本身也允许原磁化场趋向高斯。

## 单钉回归与集体响应

对同一个 \(S\) 任选加点次序，令 \(T_j\) 为加入 \(j\) 前已钉集合。单点条件方差公式精确给
\[
 a(S)=\sum_{j\in S}\left\{
 \left[\frac{\operatorname{Cov}_{T_j}(Y,\sigma_j)}{1+\mu_{T_j}\sigma_j}\right]^2
 +\frac{-\kappa_{3,\mu_{T_j}}(Y,Y,\sigma_j)}{1+\mu_{T_j}\sigma_j}
 \right\}.                                                            \tag{10}
\]
平方项之和至多 \(C u^2 |S|=O(u)\)，对典型钉数及所有排列同时有效；三阶项由 GHS 非负。此外 (2) 给 \(\max_{i\ne j\in P}G_{ij}\le C\sqrt{u}\)。独立掩码的每行 \(\sum_{j\ne i}G_{ij}1_{\{j\in S\}}\) 期望为 \(O(u)\)，方差为 \(O(u^2)\)。在 \(O(u^{-2})\) 行上用 Bernstein 不等式与并集界，对任何固定 \(M\) 可取常数 \(C_M\)，使最大行和至多 \(C_M\sqrt u\log(1/u)\)，例外概率至多 \(u^M\)。固定计数情形由上方的 Bernoulli 掩码传递。由 (4)，每个次序中每次加点前的分母都在 \(1\) 与 \(1+o(1)\) 之间。因此当 \(J/u\to\infty\) 时，普通掩码以趋一概率满足
\[
 \sum_{j\in S}-\kappa_{3,\mu_{T_j}}(Y,Y,\sigma_j)
                 =(1+o_{\mathbb P}(1))A(h)
\]
且相对误差可同时用于所有加点次序。由此排除了平方回归项单独负担原有衰减信号的可能。
