# 完整连续偶极资料的弱强度窗口

2026-12-01，作者推导。在题面的无限体积三维临界自由态中，给边长 \(R\) 的立方窗内每条原键各配一台独立仪器，
\[
 Z_e=\sqrt{s}\,g_e(\sigma)+N_e,\qquad g_e(\sigma)=\sigma_i-\sigma_j,\qquad N_e\sim N(0,1).
\]
每条键只取一次，方向任定。令 \(n\asymp R^3\) 为键数，\(K=\mu(gg^{\mathsf T})\) 为真实梯度协方差。记 \(P_s\) 为整张报告的律，\(\Gamma_s=N(0,I+sK)\) 为同协方差的高斯律。若 \(z=s\sqrt n=o(R^{1/12})\)，则
\[
                         \chi^2(P_s\Vert\Gamma_s)\longrightarrow0 .       \tag{1}
\]
这里 \(\chi^2(P\Vert Q)=\int(dP/dQ-1)^2\,dQ\) 是分布距离，\(\chi_R\) 是原磁化率。给定同一份原自旋后独立作两遍测量，(1) 也适用于两张报告的联合匹配。对任意非局部、无阶数限制的解码器，
\[
 \inf_f E|Y_R-f(Z)|^2=1-o(1),\qquad
 \sup_{\substack{\mu F=0,\ \mu F^2\le1\\ |h|\le1}}
              |E[F(\sigma)h(Z)]|=o(1).                                  \tag{2}
\]
上确界中的读数及标记均可随 \(R\) 变化。连续布朗仪器测量一整段时，条件于终点后余下的是独立布朗桥，故有相同结论。在上述立方窗内选任意子集测量也满足 (2)。当 \(1\ll z\ll R^{1/12}\) 时，数据本身已与独立标准白噪声渐近可辨。本结果取匹配协方差为参照。[原偶极通道、梯度指数支配及白底分辨界](dipole-noise.md) · [固定原磁探针](../input/problem.md)

三次局域 Wick 读数在 \(s^3\chi_R\to\infty\) 恢复 \(Y_R\)。式 (1) 给出 \(s=o(R^{-17/12})\) 上完整资料的反向结论。两条尺度之间仍有空隙。以下两份独立物理自旋用于积分单份梯度观测的似然矩。仪器的信号始终是一张原现场的自旋差。[三枚原梯度的磁化恢复](dipole-wick-magnetization.md)

## 任意局部函数的铁磁集中

设 \(F\) 为有限个自旋的任意实函数，改变 \(\sigma_i\) 使 \(F\) 的振幅至多为 \(2d_i\)，\(d_i\ge0\)。置 \(A=\sum_i d_i\sigma_i\)、\(G_{ij}=\mu(\sigma_i\sigma_j)\)。则
\[
            \log\mu e^{t(F-\mu F)}
                 \le \tfrac32 t^2 d^{\mathsf T}Gd .                     \tag{3}
\]
该式也适用于两张独立原现场，此时 \(G\) 取块对角的两份协方差。

对 \(t\ge0\)，\(A+F,A-F\) 均单调递增。以 \(e^{tF}\) 倾斜的律夹于两种真实外场律 \(\mu_{-tA},\mu_{tA}\) 之间。在上端 FKG 律下，密度比 \(e^{t(F-A)}\) 递减，在下端 FKG 律下相应比值递增，比较随即成立。故
\[
 \mu_{tF}F-\mu F
 \le 2(\mu_{tA}A-\mu A)+(\mu A-\mu_{-tA}A)
 \le 3t\,d^{\mathsf T}Gd .
\]
第一步分别比较 \(F+A\) 与 \(A\) 的期望，并用 \(A-F\) 递增控制 \(F+A\) 的增量。第二步沿外场积分，零场铁磁二点上盖各非负方向的场内方差。积分给 (3)，对 \(-F\) 再用一次即覆盖负 \(t\)。这些外场均有有限支撑，可用有限盒穷竭证明。[Ding、Song 与 Sun 的外场协方差比较](https://arxiv.org/abs/2107.09243)

## 固定分块边界的原热浴

用间隔 \(\ell\) 的三个方向坐标平面将窗切成小盒，把外盒面一起列入边界点集 \(\mathcal S\)。边缘小盒可较短，每个小盒至多有 \(C\ell^3\) 条边、\(C\ell^2\) 个边界点，\(|\mathcal S|\le Cn/\ell\)。用 \(\tau\) 表示独立于 \(\sigma\) 的另一份原自旋，记 \(b=\tau_{\mathcal S}\)。给定 \(b\) 后，每块内部按其真边界的最近邻 Gibbs 律独立抽样，这也是把各块内部同时作一次条件热浴。将接触内部的一条边分给唯一相应块，两端均在 \(\mathcal S\) 的梯度已由 \(b\) 决定。

设 \(m(b)=E[g(\tau)\mid b]\)。原梯度的实指数不等式为 \(\log\mu e^{u\cdot g}\le\|u\|^2/(2\beta_c)\)，故 \(\|K\|\le1/\beta_c\)。对条件律使用熵变分界，优化实向量 \(u\) 得
\[
                 \|m(b)\|^2\le (2/\beta_c)\log[1/P(b)]
                                \le C|\mathcal S| .
\]
最后一项用逐点有限能量，任意给定部分自旋后指定下一符号仍有统一正概率。设 \(C_B(b)\) 是单个小盒的条件梯度协方差。它仅依赖本盒边界。对每个单位向量 \(v\)，条件于该盒边界把 \(v\cdot g_B\) 的原次高斯尾乘以至多 \(e^{C\ell^2}\)，尾概率还可用一上盖。积分后给 \(\|C_B(b)\|\le C\ell^2\)。逐枚梯度有界还给 \(\operatorname{tr} C_B(b)\le C\ell^3\)。

全协方差分解给
\[
 K=D+H,\quad D=E\operatorname{Cov}(g(\tau)\mid b),\quad
 H=E[m(b)m(b)^{\mathsf T}],\quad
 0\preceq D\preceq K,\quad \operatorname{tr}H\le Cn/\ell .              \tag{4}
\]
\(D\) 在这些小盒上块对角，已确定的边占零行。此处使用梯度的指数红外界及原模型的空间 Markov 性，以指定稀面的信息量控制条件均值。[Fröhlich、Simon 与 Spencer 的高斯支配](https://doi.org/10.1007/BF01608557)

## 两张真实梯度的指数矩

写 \(u=g(\sigma),u'=g(\tau)\)，\(X=u\cdot u'/\sqrt n\)，\(v=\operatorname{tr}(K^2)/n\le C\)。原指数界给 \(E e^{tX}\le e^{Ct^2}\)，只需给定 \(u'\) 及 \(\|u'\|\le2\sqrt n\)。取 \(\ell=\lfloor R^{1/6}\rfloor\)。本节证明在 (1) 的范围内
\[
                         \log E e^{zX}\le \tfrac12 z^2 v+o(1).           \tag{5}
\]

给定 \(\sigma,b\)，\(X\) 的条件均值 \(A_0=u\cdot m(b)/\sqrt n\) 有无条件指数界 \(E e^{tA_0}\le e^{Ct^2/\ell}\)，由 \(\sigma,b\) 独立及 (4) 前的逐边界界得到。余下是各小盒的独立中心项，每项绝对值至多 \(C\ell^3/\sqrt n\)。它们的总条件方差为
\[
 V=n^{-1}\sum_B V_B,\qquad V_B=u_B^{\mathsf T}C_B(b)u_B,\qquad
 EV=v-EA_0^2\le v .
\]
存在常数 \(M,c>0\)，使所有块同时满足 \(V_B\le M\ell^3\) 的事件 \(\mathcal G\) 有 \(P(\mathcal G^c)\le Cn e^{-c\ell}\)。事实上，对任意已定 \(C_B\succeq0\)，令 \(t=c_0/\ell^2\)。引入一枚独立标准高斯向量并应用原梯度指数支配，得到
\[
 E_\sigma e^{t u_B^{\mathsf T}C_Bu_B}
 \le\det(I-2t C_B/\beta_c)^{-1/2}
 \le \exp(Ct\operatorname{tr}C_B)\le e^{C t\ell^3}.
\]
正的小常数 \(c_0\) 对所有允许的边界统一。指数 Markov 和并界即得 \(\mathcal G\)。该事件由 \(\sigma,b\) 决定，在其上仍可使用所有块的条件独立性。

令 \(\widetilde V=n^{-1}\sum_B\min(V_B,M\ell^3)\)。改变 \(\sigma\) 的一个自旋，只改变固定数目的梯度。相应 \(\|\sqrt{C_B}\,\Delta u_B\|\) 等于一个固定支撑有界线性组合的条件标准差，至多为常数。将平方截在 \(M\ell^3\) 后，单个 \(\sigma\) 点对 \(\widetilde V\) 的振幅至多为 \(C\ell^{3/2}/n\)。另一份现场的每个 \(\tau\) 边界点只涉及有界多个小盒，其振幅至多为 \(C\ell^3/n\)。由 (3) 得
\[
         \log E e^{t(\widetilde V-E\widetilde V)}
                          \le C t^2\ell^4/R .                            \tag{6}
\]
这里原站红外界将正权的二次式上盖于立方格 Green 核的相同二次式，其核至多为 \(C/(1+|x-y|)\)。对全部体点其行和至多 \(CR^2\)。对网面点集，半径 \(r\ge1\) 的球含至多 \(C(r^3/\ell+r^2)\) 个网面点，分壳给该核在 \(\mathcal S\) 上的行和至多 \(C(R^2/\ell+R)\)。再乘 \(|\mathcal S|\le C n/\ell\)，得到 (6) 的面点费用。体点贡献至多 \(C\ell^3/R\)。

对绝对值至多 \(D_0=C\ell^3/\sqrt n\) 的中心量 \(W\)，在 \(zD_0=o(1)\) 时，\(\log E e^{zW}\le(1+CzD_0)z^2 E W^2/2\)。在 \(\mathcal G\) 上逐块应用，令 \(q=(1+CzD_0)z^2/2\)，再用 \(E\widetilde V\le v\)，得到
\[
 E[e^{zX}\mathbf1_{\mathcal G}]\le e^{qv}
    (E e^{2z A_0})^{1/2}(E e^{2q(\widetilde V-E\widetilde V)})^{1/2}
 \le\exp\big\{z^2v/2+C(z^2/\ell+z^3\ell^3/\sqrt n+z^4\ell^4/R)\big\}.
\]
三项误差均趋零。坏事件用未经截断的原指数界，\(E[e^{zX}\mathbf1_{\mathcal G^c}]\le e^{Cz^2}(Cn e^{-c\ell})^{1/2}=o(1)\)。这就证明 (5)。上述估计也覆盖有界或趋零的 \(z\)。

## 在匹配高斯律上积分

把两个高斯平移的密度乘积除以 \(\Gamma_s\) 密度并积分，精确得到
\[
 1+\chi^2(P_s\Vert\Gamma_s)=
 \frac{\det(I+sK)}{\sqrt{\det(I+2sK)}}\,
 E\exp\!\left\{
 s\,u^{\mathsf T}(I+sK)(I+2sK)^{-1}u'
 -\tfrac{s^2}{2}[u^{\mathsf T}J_su+u'^{\mathsf T}J_su']\right\},
 \qquad J_s=K(I+2sK)^{-1}.                                              \tag{7}
\]
前因子的对数为 \(z^2v/2+O(ns^3)\)。交叉项为 \(zX+W\)，其中 \(W=-s^2u^{\mathsf T}J_su'\) 满足 \(\log E e^{tW}\le C t^2 z^4/n\)，给定 \(u'\) 后应用梯度指数界即可。

由 (4)，\(J_s\succeq D-CsI\)。置 \(d(u)=u^{\mathsf T}D u/n\)，则 \(v-C/\ell\le E d\le v\)。确实，\(n(v-Ed)=\operatorname{tr}(HK)\le\|K\|\operatorname{tr}H\)。改变一个原自旋只涉及有界多个小盒。每块 \(\|D_B\|\le C\)、\(\|u_B\|\le C\ell^{3/2}\)，所以 \(d(u)\) 的单点振幅至多 \(C\ell^{3/2}/n\)。由 (3)，\(\log E e^{t(d-Ed)}\le C t^2\ell^3/R\)。在 (7) 的指数中，用 \(d(u),d(u')\) 给两个带负号的自能项作上盖，付出 \(O(ns^3)\)。于是余下中心误差
\[
               U=W-\tfrac{z^2}{2}\{d(u)+d(u')-2Ed\}
 \quad\text{满足}\quad
               \log E e^{tU}\le C t^2(z^4/n+z^4\ell^3/R).
\]
此式只需 Hölder，无须假设三项独立。取 \(p=1+1/\ell\)、\(p'=\ell+1\)，(5) 可用于 \(pz\)，给出
\[
 \log E e^{zX+U}\le p^{-1}\log E e^{pzX}+(p')^{-1}\log E e^{p'U}
                   \le z^2v/2+o(1).
\]
这里 \(z^2/\ell\to0\)、\(z^4\ell^4/R\to0\)、\(ns^3=z^3/\sqrt n\to0\)。将前因子及 \(-z^2 Ed\) 放回 (7)，三项 \(z^2v/2+z^2v/2-z^2v\) 相消，即得 (1)。保留这两枚自能以及行列式使 \(z\) 可以按幂增长。

## 全部解码器与磁化误差

给同一份原现场配两张独立白噪声 \(Z,Z'\)，作正交和差后，联合报告为 \(P_{2s}\otimes N(0,I)\)。由 (1)，它与联合匹配高斯的总变差趋零。两路匹配高斯的最大相关系数为
\[
         \rho=\|sK(I+sK)^{-1}\|\le Cs .
\]
可在 \(K\) 的本征基上展开高斯 Hermite 乘积，每一项非恒定混沌的两路相关乘子皆不超过最大的一阶相关。于是对任意随尺度变化的 \(|h|\le1\)，
\[
        \operatorname{Var}_\mu(E[h(Z)\mid\sigma])
           =\operatorname{Cov}(h(Z),h(Z'))\le \rho+o(1).
\]
误差对所有这类 \(h\) 一致。Cauchy 给 (2) 第二式。其对偶给每个中心、方差有界的 \(F\) 以 \(E|E[F\mid Z]|=o(1)\)。对固定真实磁源，\(\mu Y_R^4\le3\)，由条件 Jensen 和插值得 \(E|E[Y_R\mid Z]|^2=o(1)\)，证明完整最优均方误差的断言。任何具有一致 \(2+\epsilon\) 阶矩的原现场标记均有相同的解释方差结论，包括 \(Y_R^2-\mu Y_R^2\)。这一估计控制一个原现场标记与全部报告允许的所有标量检验。若将整张隐藏现场与资料一起交给同一联合判别器，逐边相乘还会读出额外信息。[偶极报告与同一张完整现场的联合距离](dipole-noise.md#能分辨噪声的两个阈值)

式 (1) 的空间范围是直径 \(O(R)\) 的全部观测键。无限远处也独立架设仪器时，固定窗上的似然矩未给远场的统一误差。即使只观测宏观窗，本结果仍缺 \(s^3\chi_R\to0\) 的整个范围。上面的费用来自控制全资料与一个协方差匹配的高斯律，尚未单独提取标记 \(Y_R\) 的磁性传递。

## 四阶报告给匹配高斯法的强度上限

完整数据与匹配高斯的比较还存在一个严格上限。对 \(s=s_R\le1\)，若 \(s^2\sqrt n\to\infty\)，则
\[
                        d_{\rm TV}(P_s,\Gamma_s)\longrightarrow1 .       \tag{8}
\]
可预先选择一个固定整数 \(k\)，使 \(G(ke_1)<1/3\)。这样的距离存在，例如由临界唯一态的聚类性。对窗内每条长度 \(k\) 的平行直路径取报告的有向求和，除以 \(\sqrt k\)，记作 \(W_x\)。给定原现场，
\[
 W_x=\sqrt{s/k}\,D_x+N_x^*,\qquad D_x=\sigma_x-\sigma_{x+ke_1}.
\]
各 \(N_x^*\) 都是标准高斯，路径不交时独立。设 \(m_2=\mu D_x^2\)，\(v_*=1+sm_2/k\)，测量全部此类路径的空间平均 \(T=n_*^{-1}\sum_x(W_x^4-6v_*W_x^2+3v_*^2)\)，其中 \(n_*\asymp n\)。条件均值精确为
\[
 E[T\mid\sigma]=(s/k)^2 n_*^{-1}\sum_x
                    (D_x^4-6m_2D_x^2+3m_2^2).
\]
由于 \(D_x\) 只取 \(0,\pm2\)，置 \(p=(1-G(ke_1))/2>1/3\)，该平均的括号按遍历性趋于 \(16p(1-3p)<0\)。给原现场后的方差至多 \(C_k/n\)，每条路径只同有界多条路径共享噪声，单项条件二阶矩有统一上盖。故 \(T/s^2\) 依真实数据概率趋于严格负的常数 \(16p(1-3p)/k^2\)。

在匹配高斯律中 \(ET=0\)，Wick 公式给 \(\operatorname{Var}(T)=4!n_*^{-2}\sum_{x,y}\operatorname{Cov}(W_x,W_y)^4\le C_k/n\)。确实，路径求和算子具有固定有限支撑及一致有界的算子范数，原报告的协方差 \(I+sK\) 也有范数上盖，所以上式的二次幂和至多 \(C_kn\)，四次幂和有同一上盖。因此 \(T/s^2\) 在匹配高斯律下趋零，于两极限间取阈值便证 (8)。

例如 \(s=R^{-7/10}\) 同时给 \(s^2\sqrt n\to\infty\) 和 \(s^3\chi_R\le CR^{-1/10}\to0\)。即使完整报告在此仍没有带号磁信息，匹配高斯比较已不能证明这一点。上述四阶量自身对整张报告反号严格不变，故在真实仪器中 \(E[Y_R\mid T]=0\) 对每个有限尺度和强度精确成立。宏观磁标记的后验需要直接控制，或者采用保留局部四阶分布的参照。[真实磁源的红外归一](source-geometry.md)

## 保留全部幅度后适应性读取方向

在 (8) 的强度范围也能保留一类全窗非局部资料。先给出每条边的 \(A_e=|Z_e|\)，然后按全部幅度及此前已见的方向适应性挑至多 \(k\le n\) 条不同的边，读取其 \(B_e=\operatorname{sign}Z_e\)。写 \(T_k\) 为所挑下标、方向及选边所用独立随机数的整段记录。若 \(s\le1\) 且
\[
                     s\,k\log(en/k)\longrightarrow0 ,
 \qquad E\big|E[Y_R\mid (A_e)_e,T_k]\big|^2\longrightarrow0 .           \tag{9}
\]
选边和最后解码都可不受空间及次数限制。例如上面的 \(s=R^{-7/10}\) 容许先看全部幅度，再读 \(k=o(R^{7/10}/\log R)\) 个自行选择的方向。

给定 \(A\)，自旋仍是全局反号对称的真实模型，在每条观测键的耦合变成 \(\beta_c+s-\frac12\log\cosh(2\sqrt s A_e)\)。这是两端异号时幅度密度相对同号时的比 \(e^{-2s}\cosh(2\sqrt s A_e)\) 给出的，个别有效耦合可取负值。给定 \(\sigma,A\) 后，各方向独立，偏置为 \(m_e=\tanh(\sqrt{s}\,g_e A_e)\)。构造参照实验，先保留相同的 \((\sigma,A)\) 联合律，再让每次新读到的方向成为公平独立比特。真实的 \((\sigma,A,T_k)\) 相对这个参照的熵由逐步条件熵上盖于
\[
     E\sum_{\text{所读 }e}m_e^2
       \le 4s\,E\max_{|S|\le k}\sum_{e\in S}A_e^2
       \le C s k\log(en/k).
\]
首步用一枚偏置比特对公平比特的相对熵至多为其偏置平方。末步用 \(A_e\le |N_e|+2\) 及标准高斯平方尾，对最大 \(k\) 项积分。两个联合律遂依总变差趋近。在参照律中读方向的整段自适应记录给定 \(A\) 后与原现场独立，而 \(E[Y_R\mid A]=0\)。用有界截断和 \(\mu Y_R^4\le3\)，先得任意有界接收器与 \(Y_R\) 的协方差一致趋零，再如 (2) 插值即得 (9)。全部方向都参与时，(9) 的信息费用不足以给最终磁误差作下界。
