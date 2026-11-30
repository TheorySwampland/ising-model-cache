# 两种重叠传感强度下有界判别器的低次近似

2026-11-30，作者推导。在严格二点记录的宏观窗内，给两个真实临界 Ising 副本的逐点重叠通过独立二元对称通道。把稍强记录独立退化后，任何有界弱记录判别器都能由强记录的低次多项式近似，误差在真实资料律下计算。证明分别控制罕见误判的真实概率，以及截断多项式在该事件上可能过大的值。磁化乘积标记还给显式的奇阶谱界。由此在超过 \(h=\chi_R/R^3\) 一个正幂因子的强度前，整窗符号读数对这两种平方标记的辨认优势仍可任意小。

## 真实资料相对公平符号的熵

在 \(n\asymp R^3\) 个点的体窗 \(I\) 取 \(G=(G_{ij})_{i,j\in I}\)，\(J=\chi_R^2/R^3\asymp n h^2\)。原两独立副本为 \(\sigma,\tau\)，\(O_i=\sigma_i\tau_i\)。强记录 \(D_i\in\{-1,1\}\) 给定两副本条件独立，均值为 \(r O_i\)，记 \(t=Jr^2\)、\(u=t/h\)。普通高斯测量只保留符号就实现这个通道，取 \(s\ge0\) 使 \(r=2\Phi_{\rm N}(\sqrt s)-1\)，当 \(r\le1/2\) 时 \(s\le C r^2\)。记 \(p_r\) 为 \(D\) 的密度，相对独立公平律 \(\omega\)。

把整份 \(\tau\) 给出，再把每一符号乘 \(\tau_i\)，测量就变成单层 \(\sigma\) 的同一通道。公平底律在这些翻转下保持，熵的凸性和取符号的数据处理给
\[
 H(p_r\mid\omega)\le D(\mathcal L(g+\sqrt s\,\sigma_I)\Vert\gamma_I)
 \le \tfrac12\operatorname{tr}\Theta(sG),\qquad
          \Theta(x)=(1+x)\log(1+x)-x.                                      \tag{1}
\]
证明第二步时以 \(C_v\) 表示单层真实布朗测量在精度 \(v\) 的后验协方差。高斯信道的创新恒等式给右侧热熵的二阶导数 \(\tfrac12 E\operatorname{tr}C_v^2\)，零时的熵及一阶导数都为零。DSS 和 FKG 逐项给 \(0\le(C_v)_{ij}\le G_{ij}\)，故 \(E\operatorname{tr}C_v^2\le\operatorname{tr}(G E C_v)\)。以最优线性估计代替条件均值，\(E C_v\preceq G(I+vG)^{-1}\)。每个特征值的上界从零积分两次就是 \(\Theta(s\lambda)/2\)。以上比较也适用于完整高斯重叠终点相对纯白的熵。[任意外场的单层协方差比较](https://arxiv.org/abs/2107.09243) · [高斯信道的信息微分](https://arxiv.org/abs/cs/0412108)

固定 \(p_*<p<3/2\)、\(p>1\) 的严格记录，取 \(\alpha=3-p\)、\(a=3/\alpha\)。在此记录上
\[
 H(p_r\mid\omega)\le C_p\begin{cases}u^2,&u\le1,\\u^a,&u\ge1.\end{cases}     \tag{2}
\]
小 \(u\) 用 \(\operatorname{tr}(G/\chi_R)^2\le C\)。大 \(u\) 从无限临界自由态的傅里叶密度 \(g_c(k)\) 得到。以 \(K=G/\chi_R\) 表示限窗压缩，在 \(\|k\|_\infty\le c/R\) 内的正核 \(K_0\) 满足 \(\operatorname{tr}K_0\le C\)。确实，边长 \(R\) 的立方对应的 Fejér 核在该区至少为 \(c R^3\)，其对 \(g_c\) 的积分至多 \(C\chi_R\)。在较高频率 \(c/R\le\|k\|_\infty\le\pi\)，严格记录的二点和上包络及已有的轴向动量比较给
\[
 g_c(k)/\chi_R\le C(R\|k\|_\infty)^{-\alpha}.
\]
靠近零点用 \(g_c(k)\le C(1+\chi_{\lceil1/\|k\|_\infty\rceil})\)；离开零点用格点红外界与记录给出的 \(\chi_R\gtrsim R^{3-p}\)。写 \(K=K_0+K_1\)。由 \(\Theta\) 凸性，\(\operatorname{tr}\Theta(Cu K)\) 至多是 \(\operatorname{tr}\Theta(2Cu K_j)\) 两项的平均。在压缩算子的每个特征向量上对其傅里叶标量谱作 Jensen，较高频的迹就至多是原乘法算子相应函数的压缩迹。低频部分付 \(\Theta(C'u)\)，在高频以 \(v=R\|k\|_\infty\) 积分，付
\[
 C\int_c^\infty v^2\Theta(Cu v^{-\alpha})\,dv\le C_\alpha u^{3/\alpha}.
\]
积分在大尺度因 \(2\alpha>3\) 收敛，在小尺度因 \(\alpha<3\) 收敛，低频的 \(u\log(e+u)\) 也受此上盖。上述推导可先对固定 \(R\) 穷竭自由外盒，再用无限态的平移不变协方差；(1) 的有限窗连续量在此极限下收敛。[真实临界动量密度的全方向上界](coulomb-rate.md) · [严格记录的格点包络](response-intersection.md)

## 磁化标记和未标记资料的 Walsh 层

取 \(Y_\sigma=\sum_i b_i\sigma_i\)，\(b_i\ge0\) 且 \(\mu Y_\sigma^2=1\)，\(F_i=\mu(Y_\sigma\sigma_i)\le C\sqrt h\)，令 \(M=Y_\sigma Y_\tau\)。两份共同、差磁化平方加权律的弱符号输出之总变差恰是 \(E|E(M\mid D_{\rm weak})|\)。定义
\[
             B_q=\sup_{i\in I}\sum_{j\in I}G_{ij}^q,\qquad 2<q\le4.
\]
令 \(p_{r,M}\) 是相对 \(\omega\) 的有符号带标记分子，即 \(E[M f(D)]=\int f p_{r,M}\,d\omega\)。对每个子集 \(S\)，\(\hat p_r(S)=r^{|S|}(\mu\sigma_S)^2\)。未标记的奇层为零。\(\hat p_{r,M}(S)=r^{|S|}[\mu(Y_\sigma\sigma_S)]^2\)，偶层为零。

在 \(|S|=2k\) 时，\(0\le\mu\sigma_S\le1\)，故其四次幂至多为 \(q\) 次幂。Wick 上界有 \(m_k=(2k-1)!!\) 个配对，以 Jensen 将和的 \(q\) 次幂上盖为 \(m_k^{q-1}\) 乘各项 \(q\) 次幂的和。把无重根的无序位置求和放宽为所有有序位置除以 \((2k)!\)，每种配对都付 \((nB_q)^k\)。对 \(|S|=2k+1\)，先在 \(Y_\sigma\) 腿做一次切换，给
\(0\le m_S=\mu(Y_\sigma\sigma_S)\le\sum_{i\in S}F_i\mu\sigma_{S\setminus\{i\}}\le C(2k+1)\sqrt h\)。
从而 \(m_S^4\le[C(2k+1)\sqrt h]^{4-q}m_S^q\)。完整 Wick 上界有 \((2k+1)!!\) 个带一枚 \(F\) 端点的配对，Jensen 后各付 \((\sum F_i^q)(nB_q)^k\)。端点同前面额外的 \(h^{(4-q)/2}\) 合起来至多为 \(C J\)。记 \(\mathcal P_j\) 是公平 Walsh 的 \(j\) 次正交投影，则
\[
\begin{split}
 \|\mathcal P_{2k}p_r\|_2^2
   &\le \frac{m_k^q}{(2k)!}(r^4 nB_q)^k,\qquad k\ge1,\\
 \|\mathcal P_{2k+1}p_{r,M}\|_2^2
   &\le C t(2k+1)^{4-q}
       \frac{[(2k+1)!!]^q}{(2k+1)!}(r^4 n B_q)^k,\qquad k\ge0 .             \tag{3}
\end{split}
\]
特别在 \(q=4\) 时，第一式也就是对四个完整匹配分别作 Hölder 后的 \(r^{4k}[(2k-1)!!]^4(\sum_{ij}G_{ij}^4)^k/(2k)!\) 上界；标记式把其中一组自由二点和换成了 \(\sum_iF_i^4\le CJ\)。阶乘比至多花 \((C k^{q-2})^k\) 和标记端点的固定多项式因子。因此若整数 \(m\ge1\) 满足
\[
           m^{q-2} u^2 B_q/J\le c,                                        \tag{4}
\]
就有 \(\|\mathcal P_{\le2m}p_r\|_2\le C\)，及 \(\|\mathcal P_{\le m}p_{r,M}\|_2\le C\sqrt t\)。常数 \(c\) 取小后固定，无须把全部资料密度放入有界的 \(L^2\) 球。

单份自旋的平方标记 \(M_0=Y_\sigma^2-1\) 在相同截断中有更小的费用，
\[
                   \|\mathcal P_{\le m}p_{r,M_0}\|_2\le Ct .            \tag{4a}
\]
奇层消失。偶层 \(|S|=2k\) 的原始系数是 \(r^{2k}(\mu\sigma_S)b_S\)，其中 \(b_S=\operatorname{Cov}(Y_\sigma^2,\sigma_S)\ge0\)。对两枚磁化腿与 \(S\) 作一次跨组切换，余下那枚磁化腿再向其余格点作 Wick 递推，故 \(b_S\le C k^2h\)，且 \(b_S\) 有至多 \(C k m_k\) 个带两枚 \(F\) 单腿及 \(k-1\) 条 \(G\) 边的配对上盖。把 \([(\mu\sigma_S)b_S]^2\) 放宽为 \((Ck^2h)^{2-q/2}[(\mu\sigma_S)b_S]^{q/2}\)。对后者的两项用 Cauchy，再分别按 (3) 的 Jensen。带两端点的配对在全部有序标签上给 \((\sum F_i^q)^2(n B_q)^{k-1}\)，另一种完整配对给 \((nB_q)^k\)。因此设 \(v=J/\sqrt{nB_q}\)，有
\[
 \|\mathcal P_{2k}p_{r,M_0}\|_2^2
       \le C v\,(k+1)^C[ C k^{q-2}(t/v)^2]^k .
\]
三维红外给 \(J\le CR\)，故 \(v\le C\)。将 (4) 中 \(c\) 取小，次数大于 \(L=C_0\log(e/t)\) 的上述原始层几何尾，在 \(C_0\) 足够大时至多付 \(O(t^2)\) 的平方范数。

对于次数 \(k\le L\)，用有限多标号的矩–累积恒等式。令 \(A_j(S)=r^j\kappa(M_0,O_S)\) 于 \(|S|=j\)，则 \(\mathcal P_kp_{r,M_0}\) 的系数是所有 \(j\ge1\) 的 \(A_j\) 与 \(\mathcal P_{k-j}p_r\) 在不交子集上的卷积。卷积的欧氏范数至多为 \(\sqrt{\binom{k}{j}}\|A_j\|_2\|\mathcal P_{k-j}p_r\|_2\)，逐集合 Cauchy 即得。\(A_1=0\)，真正的开链计数给 \(\|A_j\|_2\le C^j t^{j/2} (j!)^{3/2}(j+2)^2\)，适用于 \(M_0\) 的单层二次组。对 \(j\le L\) 可用比值将 \(\sum_{j=2}^L 2^{j/2}\|A_j\|_2\) 上盖为 \(Ct\)。由 (3)、(4)，\(\sum_{b=0}^{m}2^{b/2}\|\mathcal P_bp_r\|_2\le C\)。以 \(\sqrt{\binom{k}{j}}\le2^{j/2}2^{(k-j)/2}\) 求和，得 (4a)。[真实单层二次标记的连通分割](overlap-marked-chaos.md)

## 有界接收器在真实尾上的截断

取固定 \(0<\rho<1/\sqrt3\)，强记录的各符号再独立通过可靠度 \(\rho\) 的对称通道，得弱记录。它给定双副本的可靠度恰为 \(\rho r\)，对应强度 \(t'=\rho^2t\)。对弱记录上的 \(|f|\le1\)，强记录上相同随机决策的条件平均是公平布尔噪声算子 \(T_\rho f\)。置 \(Q=\mathcal P_{\le m}T_\rho f\)。每个弱记录检验使用相同的次数选择。公平 Fourier 正交性给 \(\|T_\rho f-Q\|_2\le\rho^{m+1}\)。取 \(E=\{|T_\rho f-Q|>e^{-c_\rho m}\}\)，有 \(\omega(E)\le e^{-c'_\rho m}\)。对 \(E,E^c\) 作二元熵的数据处理，得实际概率
\[
       P_r(E)\le C_\rho[1+H(p_r\mid\omega)]/m .                            \tag{5}
\]
高概率逼近后还需处理 \(Q\) 的无界取值。由于 \(Q^2\) 在布尔立方上的次数至多 \(2m\)，由 (4) 及公平超收缩，
\[
 E_{P_r}Q^2
   =\langle\mathcal P_{\le2m}p_r,Q^2\rangle_\omega
   \le C\|Q\|_{4,\omega}^2\le C .
\]
最后一步用 \(\|Q\|_4\le\|\sum_{j\le m}(\sqrt3\rho)^j\mathcal P_j f\|_2\le1\) 的 Bonami 不等式。取 \(\rho\) 再小一些且 (4) 的 \(c\) 相应缩小，同理可控任意预设的固定偶次矩。[Bonami 的超收缩定理](https://numdam.org/item/AIF_1970__20_2_335_0/)

原 \(M\) 有一致四阶矩，故在坏集用 Cauchy，把 \(M\mathbf1_E\) 的二阶范数以上盖 \(C P_r(E)^{1/4}\)。在好集直接用截断误差，在 \(Q\) 项用 (3) 的原始标记谱，得到
\[
 \sup_{|f|\le1}|E[M f(D_{\rm weak})]|
 \le C\left[\sqrt t+e^{-c_\rho m}
    +\left(\frac{1+H(p_r\mid\omega)}m\right)^{1/4}\right].                 \tag{6}
\]
对 \(M_0\) 由 (4a) 可将第一项改成 \(Ct\)。同一截断对强记录下任意具有一致四阶矩的标记均给最后两笔的逼近误差；\(O(\sqrt t)\) 的第一笔利用了这两份磁化平方的特定结构。对其他具有已证全阶开链界的标记，若另有 \(m\le c t^{-1/3}\)，条件于原副本的偏币正交分解也给该笔上界。具体地，任一多重仿射多项式 \(P\) 的协方差精确为 \(\sum_{S\ne\varnothing}r^{|S|}\kappa(M,O_S)E\partial_SP(D)\)，由相异标号的矩–累积分割得到。对条件独立、方差均为 \(1-r^2\) 的偏币分解，\(\sum_{S\ne\varnothing}(1-r^2)^{|S|}(E\partial_SP(D))^2\le\operatorname{Var}_{P_r}P\)；再与原标记累积张量作 Cauchy。[原模型全阶开链及其阶数常数](overlap-marked-chaos.md)

取 \(q=3\)，令 \(T_R=h(J/B_3)^{1/(2+a)}\)。在严格记录上，三维红外二点上界给 \(B_3\le C\log(2+R)\)，\(J\) 至少按 \(R\) 的正幂增长，故 \(T_R/h\to\infty\) 如一正幂，\(T_R\to0\)。若 \(t=o(T_R)\)，可选 \(1+u^a\ll m\ll J/(u^2B_3)\)，右侧趋零。若只要求固定小的辨认优势，可取 \(t=c_0T_R\) 且 \(m\) 为 (4) 允许上限的一小固定倍数，再令 \(c_0\) 足够小；(2)、(6) 给任意指定的小上界。在真正强迫辨认的方向，原正关联与噪声叶的逐次揭示已经给出当 \(t'\ge K d_R\log(e/d_R)\) 时 \(\operatorname{Var}E[M\mid D_{\rm weak}]\ge c\)，其中 \(K\) 充分大。原一致四阶矩与插值随即给 \(E|E(M\mid D_{\rm weak})|\ge c'\)。合并得严格记录上的纯数值后果
\[
 d_R\log(e/d_R)\ge c h\left(\frac{J}{B_3}\right)^{1/(2+3/(3-p))}.          \tag{7}
\]
更一般地，若 \(p_*>1\)，全尺度轴向 \(\liminf\) 定义及 MMS 给任意 \(q>3/p_*\) 的 \(B_q\le C_q\)；\(p_*=1\) 时可取略大于三的 \(q\)。直接在 (4) 中与 (2) 平衡，给 \(d_R\log(e/d_R)\ge c h J^\theta\)，其中对充分贴近 \(p_*\) 的严格记录可取任意固定
\[
                  \theta<\frac{p_*(3-p_*)}{9-2p_*^2}.
\]
该量趋零；它定量约束固定长度三维原 Ising 探针的衰减。式 (3)–(6) 另在完整的带噪二元输出上给出了统一的真实近似，足以跨过只在公平参考律上截断所遗留的尾部问题。[真实两副本磁化乘积的强迫预测，式 (14)](complementary-susceptibility.md) · [三维临界的红外二点上盖](coulomb-rate.md)

## 用四副本矩放大标记的可控范围

取四份独立原自旋及 \(U_4=\sum_{i\in I}\prod_{\ell=1}^4\sigma_i^\ell\)。使用配套全阵列估计中的矩界
\[
    \|U_4\|_{2k}\le C[\sqrt{kn}+k\sqrt{\chi_R B_3}+k^2J].                 \tag{8}
\]
其中无标记的偶矩按 Wick 上盖为四份独立高斯的同一混沌，再用 Latała 的分割范数估计。这里保留其两种有标记分子。除了上述二元通道，还可直接用强高斯资料 \(g+\sqrt{t/J}O\)，以标准高斯为底；弱资料加独立高斯退化，使信号强度乘 \(\rho^2\)。对连续资料，\(\mathcal P_k\) 指 Hermite 层。[完整观测的四副本估计](overlap-weak-data.md) · [Latała 的解耦高斯混沌定理](https://arxiv.org/abs/math/0505313)

用 \(p_{M,k}\) 表示两种通道中相应的 \(k\) 阶标记层。奇标记 \(M=Y_\sigma Y_\tau\) 有
\[
  \|p_{M,k}\|_2^2\le\frac{(t/J)^k}{k!}
          E\!\left[\Big(\prod_{\ell=1}^4Y_\ell\Big) U_4^k\right]
       \le \frac{(t/J)^k}{k!}\|U_4\|_{2k}^k.                              \tag{9}
\]
每个有序位置项是 \([\mu(Y\sigma_S)]^4\ge0\)。高斯测量的 Hermite 范数在第一步取等号，二元测量只取位置全异的项，故为上界。偶标记 \(M_0=Y_\sigma^2-1\) 的层平方逐项为 \((\mu\sigma_S)^2\operatorname{Cov}(Y^2,\sigma_S)^2\)，也包括连续记录的重合位置。非负系数及 GKS 给 \(0\le\operatorname{Cov}(Y^2,\sigma_S)\le\mu(Y^2\sigma_S)\) 于偶层，奇层为零。故 (9) 中的四枚标记可换为 \(Y_1^2Y_2^2\)，上界只多付固定常数，因 \(\mu Y^4\le3\)。无标记层也有相同上界。

记 \(z=u/\sqrt J=t/(h\sqrt J)\)、\(b=u\sqrt{B_3/\chi_R}\)。由 (8)、(9)，上述三个 \(k\) 阶平方范数都至多为
\[
                 C\,[C(z/\sqrt k+b+kt)]^k .                              \tag{10}
\]
取 \(b\le c\)、\(m=\lfloor c/t\rfloor\)，常数充分小。在 \(C_2(1+z^2)\le k\le2m\) 时，(10) 可上盖于 \(C16^{-k}\)；在此前累计的带权无标记范数 \(\sum_{k\le2m} 2^{k/2}\|\mathcal P_kp\|_2\) 至多为 \(e^{C(1+z^2)}\)，因为 \(k\log_+(z/\sqrt k)\le C z^2\)。取 \(L=C_0[1+z^2+\log(e/t)]\)，其常数使此后的几何尾至多为 \(t^2\)。若 \(L\le c't^{-1/3}\)，在 \(k\le L\) 用 (4a) 证明中的无交卷积；高斯版本为对称张量的 Wick 积，取 Hermite 范数时也是同一 \(\sqrt{\binom{k}{j}}\) 系数。奇、偶标记的初始连通系数分别从一阶、二阶开始。因此
\[
 \|\mathcal P_{\le m}p_M\|_2\le C e^{Cz^2}\sqrt t,\qquad
 \|\mathcal P_{\le m}p_{M_0}\|_2\le C e^{Cz^2}t.                         \tag{11}
\]
真实强记录上的截断平方范数现至多为 \(C e^{Cz^2}\)，仍使用 \(\mathcal P_{\le2m}p\) 与 \(\|Q\|_4\)。公平底与标准高斯两种噪声都有所用的超收缩。用 (2)、(5) 和 \(m\asymp1/t\)，对于强度 \(\rho^2t\) 的**整套二元或连续**记录有
\[
 \sup_{|f|\le1}|E[M f(D_{\rm weak})]|
    \le C e^{Cz^2}\big[\sqrt t+\{t(1+u^a)\}^{1/4}\big]+C e^{-c/t}.       \tag{12}
\]
\(M_0\) 对应式中 \(\sqrt t\) 可改成 \(t\)。任意 \(z^2=O(\log(e/t))\) 都满足上述关于 \(L\) 的要求。在足够小的固定比例、\(u\le\sqrt J\) 时，(12) 至少给 \(d_R\log(e/d_R)\ge c\min\{h\sqrt J,h^{a/(a+1)}\}\)；这也由完整无标记资料的两次独立重读比较得到。[两份同一重叠的实际测量](overlap-weak-data.md)

特别在 \(\Delta_R=h J^{(1+a)/2}\to0\) 时，可跨过未标记记录相对纯白的可辨认强度。取
\[
            t=c_0 h\sqrt{J\log(1/\Delta_R)} .                             \tag{13}
\]
有 \(z^2=c_0^2\log(1/\Delta_R)\)，\(t u^a=\Delta_R z^{1+a}\)，故选小的固定 \(c_0\) 后，(12) 的右侧趋零。\(b=z\sqrt{h B_3}\to0\)，由三维红外、\(B_3\le C\log(2+R)\) 以及严格记录的多项式下界可见。\(L=O(\log(e/t))\) 也由同一组幂界得到。在这个范围，原两种平方标记的完整弱记录互相在总变差上趋同；单份原磁化平方的有界测试响应同样趋零。因此
\[
                  d_R\log(e/d_R)\ge c h\sqrt{J\log(1/\Delta_R)}.         \tag{14}
\]

然而 (13) 下，未标记资料与独立公平符号的总变差趋一。在弱记录中选 \(\asymp n\) 条不共端点的最近邻键，取其两端符号乘积的算术平均。公平底的均值为零、方差为 \(O(1/n)\)。原资料给定双副本后各键噪声独立，方差也为 \(O(1/n)\)；条件均值是 \((\rho r)^2\) 乘原重叠键值的平均，后者趋向 \(G(0,e_1)^2>0\)。可用固定周期平移选择这些键，真实近邻键的远处相关趋零由一次电流切换及 \(G(x)\to0\) 保证。此时 \(r^2\sqrt n\asymp z\to\infty\)。在连续高斯资料上可先只保留符号，其可靠度与 \(\sqrt{t/J}\) 同阶，也有同一结论。从而可在同一份原格点实验中检出局域非白性，且对来自两枚磁化平方的标记保有趋零的区分率。

若 \(p_*>(21-\sqrt{153})/8\)，可取固定 \(p>p_*\) 足够近，使 \(\Delta_R\le R^{-\delta}\) 于该严格记录，某个 \(\delta>0\)。确实，全尺度 \(h\le C_\epsilon R^{-p_*+\epsilon}\)，从而 \(J\le C_\epsilon R^{3-2p_*+2\epsilon}\)；所给门槛正是 \((3-2p_*)(1+3/(3-p_*))/2<p_*\)。此时 (13) 的对数增益可直接写成 \(\sqrt{\log R}\)。对其余记录，(12) 和实际的 \(\Delta_R\) 仍可分别使用。全部结论保留 \(d_R\to0\) 的可能性。

## 复超收缩给出具有高阶真矩的多项式

还可将 (14) 中的对数指数从 \(1/2\) 提高至 \(3/2\)。这一改进使用可随尺度增加的真实矩，固定观测退化率 \(\rho\in(0,1/2)\)。取四的倍数 \(P\ge8\)。复噪声算子 \(T_\zeta\) 在公平布尔立方及标准高斯上都是 \(L^P\) 压缩，只要
\[
 (P-2)|1-\zeta^2|\le P(1-|\zeta|^2).
\]
用 \(|1-\zeta^2|^2=(1-|\zeta|^2)^2+4(\Im\zeta)^2\) 可见，\(|\zeta|\le 3/4\)、\(|\Im\zeta|\le c/\sqrt P\) 的点全在压缩域内。定义
\[
 \varphi(w)=\tfrac12\tanh\!\left(\epsilon\operatorname{arctanh}(w)/\sqrt P\right)
       \quad (|w|<1),\qquad \varphi(\beta)=\rho .
\]
由于 \(|\Im\operatorname{arctanh}w|<\pi/4\)，固定小的 \(\epsilon>0\) 可把整个单位圆盘映入前述区域。实点 \(0<\beta<1\) 满足 \(1-\beta\ge c_\rho e^{-C_\rho\sqrt P}\)。对任意实 \(|f|\le1\)，在 \(\beta\) 处把 \(T_{\varphi(w)}f\) 的零点 Taylor 展开截到 \(l\) 阶，所得实多项式记作 \(Q_l\)。因 \(\varphi(0)=0\)，\(w^j\) 的系数只含次数 \(\le j\) 的空间混沌，所以 \(\deg Q_l\le l\)。解析函数在圆盘上 \(L^P\) 范数至多一，各 Taylor 系数范数也至多一，故
\[
      \|T_\rho f-Q_l\|_{L^P(\omega)}
         \le E_l:=C\exp(C\sqrt P-c l e^{-C\sqrt P}).                    \tag{15}
\]
连续情形把 \(\omega\) 换成 \(\gamma\)；有限维高斯空间可先对多项式用混沌展开，再由 \(L^P\) 中的多项式稠密性及算子压缩取极限。[布尔复超收缩的透镜区域](https://arxiv.org/abs/1907.11359) · [高斯复超收缩的判据](https://doi.org/10.1090/proc/17596)

取 \(m=\lfloor c_0/(Pt)\rfloor\)、\(d=\lfloor c_1t^{-1/3}\rfloor\le m\)，并令 \(E_d\le1\)。\(Q_l^{P/2}\) 在 \(l=d,m\) 两种情况下都是非负多项式，且次数至多 \(c_0/t\)。因此由 (10) 的截断密度范数及 \(\|Q_l\|_{L^P(\omega)}\le2\)，得到
\[
                \|Q_l\|_{L^{P/2}(P_r)}\le C e^{C z^2/P} .               \tag{16}
\]
这里 \(P_r\) 也可表示相应的强高斯资料。用真实低次接收器估计处理 \(Q_d\)，奇标记付 \(C\sqrt t\,e^{C z^2/P}\)，偶标记付 \(Ct\,e^{C z^2/P}\)。虽然 \(Q_m-Q_d\) 的次数可能超过 \(c_1t^{-1/3}\)，其公平 \(L^2\) 范数至多 \(2E_d\)，与真实标记分子作积时只用到 (10) 给出的 \(m\) 阶以内范数 \(Ce^{Cz^2}\)，故这笔误差至多 \(C e^{Cz^2}E_d\)。

最后将 \(Q_m\) 换回 \(T_\rho f\)。若 \(m e^{-C\sqrt P}\gg\sqrt P\)，由 (15) 的 \(P\) 次 Markov 不等式，以阈值 \(e^{-c m e^{-C\sqrt P}}\) 划出的坏集具有至多 \(e^{-c Pm e^{-C\sqrt P}}\) 的公平概率。真实概率至多 \(C t[1+H(p_r\mid\omega)]e^{C\sqrt P}\)，由二元熵数据处理得到。\(M,M_0\) 的四阶矩有界，(16) 也控制 \(Q_m\) 的四阶矩，因此坏集给至多实际概率平方根乘 \(C e^{Cz^2/P}\)。事实上这也给 \(Q_m\to T_\rho f\) 在真 \(L^2\) 中的一致近似：将同一坏集概率的四次方根乘 \(C e^{Cz^2/P}\) 即得 \(L^2\) 误差的坏集项。因而可以用真实低次接收器逼近未知的有界弱资料决策。

现设 \(\Delta_R\to0\)，令 \(L_R=\log(1/\Delta_R)\)，取 \(P\asymp c_2 L_R^2\)、\(z=c_3 L_R^{3/2}\)，即
\[
 t=c_3 h\sqrt J\, [\log(1/\Delta_R)]^{3/2}.                              \tag{17}
\]
先取小的 \(c_2\) 使 \(e^{C\sqrt P}\le\Delta_R^{-1/12}\)，再取小的 \(c_3\) 使 \(e^{Cz^2/P}\le\Delta_R^{-1/12}\)。有 \(tu^a=\Delta_R z^{1+a}\)，\(t\le\Delta_R z\)，故坏集费用、真实低次响应均趋零。\(d e^{-C\sqrt P}\ge c \Delta_R^{-1/4}z^{-1/3}\)，从而 \(e^{Cz^2}E_d\to0\)；\(m\ge d\)、\(E_m\) 的要求及 \(b\le c\) 也满足。必要时进一步减小 \(c_3\)，真实 \(L^2\) 误差的四次方根版本也趋零。由固定 \(K\) 的原强迫预测下界，在这批严格记录有
\[
           \boxed{\displaystyle d_R\log(e/d_R)\ge
                    c h\sqrt J\,[\log(1/\Delta_R)]^{3/2}.}                \tag{18}
\]
式 (17) 仍有 \(z\to\infty\)，所以原数据及白底可由近邻键检验可靠区分。若要将一个取值于 \([-1,1]\) 的随机化判别器化为二元阈值，只须用独立均匀阈值作用于 \(T_\rho f\) 和 \(Q_m\)。两次决策的不同比率至多为 \(E_{P_r}|T_\rho f-Q_m|/2\)，同一逼近仍有效。

## 对全部严格记录取同一对数增益

典型先验的定量截断使 (17) 的强度范围适用于每个严格分支。令 \(s\) 是强高斯资料的逐点精度，取 \(z=s\sqrt n\)、\(t=sJ\)。若强资料取符号，仍使用同一高斯的逐点符号，\(Jr^2\asymp t\)。固定适当大的常数 \(B\)，存在双副本原先验的事件 \(H\)，使
\[
 P(H^c)\le C_B(1+z^4)R^{-1/2}\sqrt{\log(2+R)},\qquad
         \|p_{H,s}\|_{L^2(\gamma)}\le \exp[C_B(1+z^2)].              \tag{19}
\]
\(p_{H,s}\) 是只保留 \(H\) 后未再归一的真实资料密度。该截断控制 \(\operatorname{tr}(K^{1/2}D_OK^{1/2})^2\) 和 \(s\|K^{1/2}D_OK^{1/2}\|\)；\(K\) 是三维格点 Green 上盖、\(D_O\) 是真实重叠的对角乘法。对逐点符号取条件期望保留这个 \(L^2\) 上界，参考律换成公平符号。下文只用 (19) 的非归一版本。[真实典型先验的截断与二阶密度矩](overlap-likelihood-truncation.md)

固定 \(0<\rho<1/2\)，取
\[
         z=c_0[\log(2+R)]^{3/2},\quad
     P\asymp c_2[\log(2+R)]^2,\quad d=\lfloor c_1t^{-1/3}\rfloor .       \tag{20}
\]
\(P\) 仍是四的倍数。对任意弱报告的有界检验 \(|f|\le1\)，只须构造 (15) 的同一枚真低次多项式 \(Q_d\)。三维点态红外给 \(J\le CR\)，故 \(t\le C R^{-1/2}z\) 及 \(d\ge R^{1/6-o(1)}\)。先固定小的 \(c_2\)，使 \(e^{C\sqrt P}\le R^{1/16}\)，则 \(E_d\le\exp(-R^{1/12})\) 于所有充分大的 \(R\)。而 \(dP\le c/t\)、\(b=O(z\sqrt{hB_3})=o(1)\)，因此 (10)、(16) 继续给 \(\|Q_d\|_{L^{P/2}(P_s)}\le C e^{Cz^2/P}\)。再取小的 \(c_0\)，可使此项至多 \(R^\eta\)，其中 \(\eta>0\) 可预先指定。

好集上的真平方误差直接按 (19) 支付，
\[
    E[\mathbf1_H |T_\rho f-Q_d|^2]\le \|p_{H,s}\|_2 E_d^2=o(R^{-A})
                      \quad\text{对每个固定 }A.
\]
坏集的真 \(L^2\) 误差由 Hölder 上盖为 \((1+\|Q_d\|_{P/2})P(H^c)^{1/2-2/P}\)。因此对弱资料上的全部有界决策都一致有
\[
       \|T_\rho f-Q_d\|_{L^2(P_s)}\le R^{-1/4+\eta+o(1)} .               \tag{21}
\]
特别地，\(Q_d\) 的真实二阶范数至多 \(1+o(1)\)，与其在个别坏构形上可能很大相容。配对 \(M,M_0\) 时两个原标记还有一致的次指数尾，即 \(\|M\|_P+\|M_0\|_P\le CP\)。因此坏集配对可直接上盖为 \(CP(1+\|Q_d\|_{P/2})P(H^c)^{1-3/P}\)。好集配对仍用 (21) 前的平方估计和标记的二阶矩。最后按 (4a) 后的多重仿射累积公式或相应的高斯低次公式处理 \(Q_d\)，有
\[
 \sup_{|f|\le1}|E[M f(D_{\rm weak})]|\le C\sqrt t+R^{-1/2+\eta+o(1)},\qquad
 \sup_{|f|\le1}|E[M_0 f(D_{\rm weak})]|\le Ct+R^{-1/2+\eta+o(1)}.          \tag{22}
\]
两个结论都覆盖完整连续高斯及每个站点只有一枚二元符号的实验，强弱强度比固定。由实际两副本乘积在 \(t'\ge Kd_R\log(e/d_R)\) 时的强迫可预测性，得到
\[
 \boxed{\displaystyle d_R\log(e/d_R)\ \ge          c\,\frac{J}{\sqrt n}[\log(2+R)]^{3/2}
           \ \asymp\ h\sqrt J\,[\log(2+R)]^{3/2}.}                       \tag{23}
\]
此式现在覆盖所有 \(p_*<3/2\) 的严格记录，无需检验 \(\Delta_R\)。在这些强度，近邻键对独立公平符号的检验仍有趋一的正确率。带标记的两种真实概率律互相趋同。对数增益来自保留整套微观资料，并且在删除少数原双副本构形后仍对有界弱判别器给出真 \(L^2\) 低次近似。
