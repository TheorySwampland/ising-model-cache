# 两段原磁线接合的压强与时间零平面

沿用[整条磁线自由能](magnetic-line-pressure.md)的三维最近邻精确临界无限自由态、\(q(R)=R^{-p}\ell(R)\)、\(1<p<3/2\)、\(h_R=(R\sqrt{q(R)})^{-1}\)、段压强 \(P_R\)、整线每格压强 \(\Phi\) 和二次余项 \(D\)。记

\[
 \Gamma_R(h)=P_{2R}(h)-2P_R(h),\quad
 A_R=\operatorname{Cov}_0(M_{[1,R]},M_{[R+1,2R]})
      \sim a_p R^2q(R),\qquad
 a_p=\frac{2-2^{2-p}}{(p-1)(2-p)}>0.
\]

常数由 \(\int_0^1\int_0^1 (s+t)^{-p}dsdt\) 得到，两个相邻角上的对角邻域因 \(p<2\) 可积。原目标的常数阶四点只须在一个接面的一枚固定正场 \(\lambda h_R\) 上付清一项正差。若原磁化的全部标度子列均高斯，则这个接面二次响应必须一直保有完整的零场系数，包括任意大的固定 \(\lambda\)。

## 接面只需压低一份零场磁腿

任记相邻等长两段为 \(A,B\)，\(C_R(s,t)=\operatorname{Cov}_{sM_A+tM_B}(M_A,M_B)\)。FKG 与 GHS 给 \(0\le C_R(s,t)\le A_R\)，且分别随两个非负场强单调不增。因而

\[
 \Gamma_R(h)=\int_0^h\int_0^h C_R(s,t)\,ds\,dt,qquad
 R\Phi(h)-P_R(h)=\sum_{k\ge0}2^{-k-1}\Gamma_{2^kR}(h).              \tag{1}
\]

第二式逐尺度相减，\(P_L/L\to\Phi\) 即足够。普通二次压强 \(h^2V_R/2\) 也有相同公式，将 \(\Gamma\) 换成 \(h^2 A\)。两式相减后每个和项非负，故

\[
 R D(h)\ \ge\ \delta_R(h)+\tfrac12[h^2 A_R-\Gamma_R(h)]
   \ \ge\ \delta_R(h)+\tfrac{h^2}{8}[A_R-C_R(h/2,h/2)].          \tag{2}
\]

这里 \(\delta_R(h)=h^2V_R/2-P_R(h)\)。特别地，只要有固定 \(\lambda,c>0\) 使某列上 \(\Gamma_R(\lambda h_R)\le (a_p-c)\lambda^2\)，或两段同时施 \(\lambda h_R\) 时 \(C_R\le(1-c)A_R\)，便得[原磁线自由能的常数判据](magnetic-line-pressure.md#有限段保留了多少自由能余项)。若能证 \(R\Phi(\lambda h_R)-P_R(\lambda h_R)=o(\lambda^2)\)（先取 \(R\) 上极限，再令 \(\lambda\uparrow\infty\)），也可直接从有限段的方差亏额推出该判据。要取得这个上界，仅须在单一接面证同样的 \(\Gamma_R\) 上界。事实上在 (1) 中，\(2^{-k}h_R^2 A_{2^kR}\le C_e 2^{-k(p-1-e)}\)，\(0<e<p-1\)，尾一致可和；每个固定 \(k\) 由正则变化和 \(\Gamma\) 对场强单调处理。常数判据 (2) 只需严格压低一个固定份额。

一项更直接的原格上界只涉及固定一侧格柱的正自旋。对 \(s\ge0\)，GHS 使 \(E_{sM_A+hM_B}M_A-E_{sM_A}M_A\le E_{hM_B}M_A\)。上盖最后一项时把 \(B\) 的场强送到无穷，用真实正钉点的单调性，得到

\[
       \Gamma_R(h)\le h E[M_A\mid \sigma_b=+\ (b\in B)].          \tag{3}
\]

因此若这些真实相邻线段满足 \(E[M_A\mid B+]\le C R\sqrt{q(R)}\) 于一列无界尺度，取固定的 \(\lambda>2C/a_p\) 即可在 (2)取得常数。反过来，若所有宏观格柱四点缺口趋零，则这个原正钉总磁量除以 \(R\sqrt{q(R)}\) 必趋于无穷。第一段与第二段各只有一条格柱，两个归一段磁化的自身方差都发散，(3) 避开了这笔对角费用。[面上独立稀疏钉点的混合四点估计](sparse-disk-saturation.md)

## 零时真实平面的条件似然

令 \(\mathcal F_0\) 为整张时间零格层，\(M=\sum_{t=1}^R\sigma_{(0,t)}\)，定义实正的条件似然

\[
             W_{R,\lambda}
               =\frac{E[e^{\lambda h_RM}\mid\mathcal F_0]}
                      {E e^{\lambda h_RM}} .
\]

最近邻 Gibbs 的时间层 Markov 性使过去与未来在给定 \(\mathcal F_0\) 后条件独立，反射又使两段的条件律相同。无限横截面时可先把任一固定零层符号并入两侧的确定边界外场。每个半空间里，外盒远表面取正、负造成的单点差，由任意外场的边界影响不等式上盖到撤去零层场的自由半空间，再由 GKS 加回另一半格，至多是全格在远盒正边界下的两倍磁化。临界磁化连续性使此差趋零，有限多点由单调耦合的并集支付；故两个半空间条件核各自唯一，给定零层的两侧取其乘积。因此 \(\log E W_{R,\lambda}^2\) 是 \([-R,-1]\)、\([1,R]\) 的两段接合压强。把格点 \(R\) 搬到 \(0\) 形成无空隙的两段，总指数至多改变 \(2\lambda h_R\)，有

\[
          |\log E W_{R,\lambda}^2-\Gamma_R(\lambda h_R)|
                                                   \le2\lambda h_R . \tag{4}
\]

上述耗尽分别使用任意边界外场的影响最大值和原精确临界自由态的唯一性。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) · [Aizenman–Duminil-Copin–Sidoravicius，临界磁化连续性](https://arxiv.org/abs/1311.1937)

更一般地，若 \(D_4(2R+1)/[(2R+1)^4q(2R+1)^2]\to0\)，则对任意固定 \(\lambda,\mu\ge0\) 有

\[
               E[W_{R,\lambda}W_{R,\mu}]\longrightarrow
                                      \exp(a_p\lambda\mu).          \tag{5}
\]

用相同条件独立式让过去、未来两场强分别为 \(\lambda h_R,\mu h_R\)。任一所用非负源的四阶负累积量均由整个 \(2R+1\) 段的负量逐项支付，故真实 Lee–Yang 的 \(0\le h^2V/2-P(h)\le h^4D_4/24\) 使分子、两分母中的各四阶误差都趋零。相减仅留跨面二次协方差，得 (5)。这在同一原平面得到所有有限组强度的 Gram 矩阵。若对某个固定 \(\lambda\) 能上界真实二阶 Rényi 散度 \(\log E W_{R,\lambda}^2\) 严格低于 \(a_p\lambda^2\)，则 (2) 与 (4) 即给非高斯子列。

## 两半列的有限 Shannon 信息能容许完整二次接面

只用原列二值性、\(\sum_n n q(n)^2<\infty\)、时间反射正性与 Lee–Yang 性质不足以从 (4) 推出所需的折减。一个铁磁对照是在 \(\mathbb Z\) 上取真正的 Ising 自旋，交互 \(J_n=\varepsilon n^{-p}\)，\(1<p<3/2\)，\(\varepsilon>0\) 固定充分小。亚临界长程 FK 两点的锐渐近给 \(q(n)\sim c_\varepsilon n^{-p}\)。模型有铁磁 Lee–Yang 性；\(n^{-p}\) 是 \(e^{-tn}\) 的正混合，跨镜面的相互作用核逐份秩一半正定，所以时间反射正。此对照的键在一维时间上是长程的。[Aoun，亚临界长程随机簇两点函数的锐渐近](https://arxiv.org/abs/2007.00116)

其两半无场列的 Shannon 互信息本身有统一有限上界。在任意有限区间将所有跨两半的键乘 \(t\in[0,1]\)，记 \(H_\times=\sum_{i\le0<j}J_{j-i}\sigma_i\sigma_j\)。完整 Gibbs 律相对切断后乘积律的相对熵为 \(\int_0^1 t\operatorname{Var}_t(H_\times)dt\)，并从上盖住两半的互信息。零场 Lebowitz 不等式把键协方差上盖于两个跨腿配对；插值中的磁腿又由原 \(G\) 上盖。用 \(\|G\|_{2\to2}\le\chi_\parallel\) 及 Hilbert–Schmidt 的矩阵内积即得

\[
            \operatorname{Var}_t(H_\times)
                 \le 2\chi_\parallel^2\!\sum_{n\ge1}nJ_n^2<\infty .
\]

固定有限块的边际在耗尽时收敛，再对两侧块取上确界，整条过去和未来仍有有限互信息。与此同时，该模型的原四点树图给 \(D_4(L)\le C\sum_{v\in\mathbb Z}(\sum_{x\in[1,L]}G(x,v))^4\le C L\chi_\parallel^4\)。最后一步提出三个行和、将余下一个对 \(v\) 求和；树图的根在一维相互作用图上。故其每单位长压强余项和 \(\delta_L/L\) 对所有 \(L\) 都至多 \(C h^4\)，整线结果先固定 \(h\) 再送 \(L\to\infty\)。于 \(h=\lambda h_R\) 有 \(Rh^4\to0\) 对每个固定 \(\lambda\) 成立。由有限段的方差显式式 (3)，这个真实模型满足

\[
  \lim_R [R\Phi(\lambda h_R)-P_R(\lambda h_R)]
       =\left(\frac1{2-p}+\frac1{p-1}\right)\lambda^2,\qquad
  \lim_R\Gamma_R(\lambda h_R)=a_p\lambda^2 .                        \tag{6}
\]

三维最近邻模型的切面是整张二维格层，真正的未来线源可经这张层的许多磁自由度传回。式 (2)–(5) 保留了这种原模型信息。当前未能对其接面协方差、正钉线段的饱和或整张平面的似然取得严格压低。
