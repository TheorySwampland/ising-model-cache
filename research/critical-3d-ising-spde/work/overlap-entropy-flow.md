# 反射平面给出的双副本观测熵

2026-11-30，作者推导。在三维临界零场最近邻自由态的两份独立样本上取 \(O_i=\sigma_i\tau_i\)。在任一有限格点集 \(I\) 读出 \(Q_i=g_i+\sqrt{s}\,O_i\)，各 \(g_i\) 为独立标准高斯。记 \(P_s\) 为全部读数律、\(n=|I|\)、\(\gamma_n\) 为独立标准高斯底律。逐站选取一张与被预测点有间隔的反射平面，有
\[
                 {\rm KL}(P_s\Vert\gamma_n)\le C n s^{5/3},
                    \qquad 0\le s\le1 .                              \tag{1}
\]
该界直接作用于两个真实副本。对 \(n\asymp N=R^3\) 的体窗，写 \(J=\chi_R^2/N,\ t=sJ\)。由红外界 \(J\le CR\)，故 \(t\,{\rm KL}(P_{4s}\Vert\gamma_n)\le C(s\sqrt N)^{8/3}\)。另一项空间估计在 \(s\sqrt n\to0\) 时给出实际未截断熵的首项 \(s^2\operatorname{tr}[(G^{\circ2})^2]/4\)。对严格记录，即使 \(s\sqrt n\) 达到 \(c\sqrt{\log R}\)，全部资料仍依总变差逼近匹配协方差的高斯律。两台独立仪器遂给出 \(D_R\log(e/D_R)\ge c'(J/\sqrt N)\sqrt{\log R}\)。该下界仍容许原 Binder 缺口趋零。[原模型完整资料和截断](overlap-weak-data.md) · [先前给整份伙伴自旋的熵界 (1)–(2)](overlap-noise-degree.md)

## 逐站的条件熵

按第一空间坐标递增排列 \(I\)，坐标相同时任取固定次序。可以给每个站点单独指定精度 \(0\le s_i\le1\)。记 \(a_i=E[O_i\mid (Q_j)_{j\prec i}]\)。设 \(\nu_s\) 是 \(N(\sqrt s,1),N(-\sqrt s,1)\) 的等权混合，\(b_s(y)=\tanh(\sqrt s\,y)\) 和 \(\rho_s=\int b_s^2\,d\nu_s\le s(1+s)\)。在先前读数已知时，\(Q_i\) 相对 \(\nu_{s_i}\) 的密度是 \(1+a_i b_{s_i}\)。以 \(\gamma_1\) 为单点标准高斯，由熵的链式法则得到
\[
 {\rm KL}(P_{\boldsymbol s}\Vert\gamma_n)
 =\sum_{i\in I}\left[
    {\rm KL}(\nu_{s_i}\Vert\gamma_1)
             +E\int (1+a_i b_{s_i})\log(1+a_i b_{s_i})\,d\nu_{s_i}\right].
                                                                    \tag{2}
\]
原因是 \(\log(d\nu_{s_i}/d\gamma_1)\) 为偶函数。方括号第二项位于 \(\tfrac12\rho_{s_i}E a_i^2\) 和 \(\rho_{s_i}E a_i^2\) 之间。下界将 \(b\) 和 \(-b\) 配对，使用偶函数 \([(1+x)\log(1+x)+(1-x)\log(1-x)]/2\ge x^2/2\)。上界用卡方散度。第一项至多 \(\cosh(s_i)-1\le C s_i^2\)，由两个平移高斯密度的乘积积分得到。

固定 \(i\) 和任一整数 \(\ell\ge1\)。把第一坐标平移为 \(i_1=\ell\)，取 \(\Pi=\{x_1=0\}\)，\(\theta(x_1,y)=(-x_1,y)\)。允许观察两份原自旋在 \(\Pi\) 的符号，记信息为 \(\mathcal B\)。近侧只保留
\[
        U_i=\{j\in I:j\prec i,\ 1\le j_1\le\ell\}.
\]
给定 \(\mathcal B\)，负侧的资料和两份正侧自旋条件独立，面上资料只额外包含独立测量噪声。写 \(g(x)=\mu[\sigma_0\sigma_x]\)，则
\[
 E a_i^2 \ \le\
 g(2\ell e_1)^2+
 C\sum_{j\in U_i} s_j\,g(i-j)
                         [g(i-j)-g(i-\theta j)].                     \tag{3}
\]
每站可用自己的 \(\ell\)。由此 (2)–(3) 也可用于空间非均匀精度，或仅在稀疏集合中加入新读数。

先在关于 \(\Pi\) 对称并包含 \(I\) 的有限自由立方盒中证明 (3)，以 \(G_\Lambda\) 表示该盒二点函数。令 \(m=E[\sigma_i\mid\sigma_\Pi]\)、\(m'=E[\tau_i\mid\tau_\Pi]\)。条件独立及镜面对称给 \(E m^2=G_\Lambda(i,\theta i)\)，而两副本的平面独立，故 \(\|mm'\|_2^2=G_\Lambda(i,\theta i)^2\)。对剩余观测只需估计两个原先条件中心化的量，
\[
             O_i-mm'=(\sigma_i-m)\tau_i+m(\tau_i-m').
\]
它们给定 \(\mathcal B\) 的均值为零，对近侧资料作条件投影后，仍与 \(mm'\) 正交。对第一项额外揭出全部 \(\tau\)。近侧读数逐点乘以 \(\tau_j\)，就成为给定第一层平面时关于 \(\sigma_j\) 的独立高斯测量；\(\tau_i^2=1\)。对第二项则额外揭出全部 \(\sigma\)，使用 \(|m|\le1\) 和同样的单层实验。两个原条件投影的和平方用 Cauchy–Schwarz 控制。这一步使整层资料只进入一个**已中心化**的单层创新，而无资料的成本保留两个平面预测的乘积。

具体看条件单层观测。用参数 \(v\in[0,1]\) 给每个 \(j\in U_i\) 打开精度 \(v s_j\) 的独立布朗仪器。记 \(C_v(x,y)\) 为给定第一层平面和当前资料的热协方差。在每个真实背景场中 \(0\le C_v(x,y)\le G_\Lambda(x,y)\)，由 FKG、任意场比较及删面后的自由图比较得到。单层均值的布朗创新公式给
\[
  E C_v(x,y)= E C_0(x,y)
       -\int_0^v\sum_{j\in U_i}s_j E[C_w(x,j)C_w(y,j)]\,dw
       \le E C_0(x,y).
\]
在零精度、给定平面的正侧，\(E C_0(i,j)=G_\Lambda(i,j)-G_\Lambda(i,\theta j)\)，因为负侧镜像与正侧在给定平面后独立同分布。因此 \(E C_v(i,j)^2\le G_\Lambda(i,j)[G_\Lambda(i,j)-G_\Lambda(i,\theta j)]\)。在同一创新公式中积分 \(\sum_j s_j E C_v(i,j)^2\) 就是新资料对 \(\sigma_i-m\) 的预测增益。这给 (3) 的有限盒形式。窗口及 \(\ell\) 固定后，各站可以在各自的镜面对称立方盒中分别穷竭自由态。左侧只依赖 \(I\) 上有限个原自旋的先验，有限状态高斯混合的有界标记后验二阶矩对此先验连续，由密度积分支配收敛即得。右边的有限多个二点函数收敛到 \(g\)。这样处理也覆盖跨出观测窗的全部平面和半空间。[原布朗创新公式](observation-entropy.md) · [Ding–Song–Sun 任意场二点比较](https://arxiv.org/abs/2107.09243)

## 薄层的反射抵消

对所有 \(\ell\ge1\)，完整半无限横截面的和满足
\[
 0\le \sum_{m=0}^{\ell-1}\sum_{y\in\mathbb Z^2}
       g(m,y)[g(m,y)-g(2\ell-m,y)]\le C\ell .                       \tag{4}
\]
每项非负已由给定平面的物理协方差得到，故上式控制任意形状的近侧子集。第二个因子减去镜像值，去掉了单独对 \(g(m,y)^2\) 计费时切向求和可能出现的对数。

用 \(f(q,k)\) 表示原态三维两点函数的 Fourier 密度，\(q\) 为法向动量、\(k\in[-\pi,\pi]^2\) 为切向动量。临界自由态无自发磁化，经典格点红外界给 \(0\le f(q,k)\le C/(q^2+|k|^2)\) 于原点之外。积分均用归一化环面测度。令
\[
        F_m(k)=\int\cos(mq)f(q,k)\,dq .
\]
坐标反射使其为第 \(m\) 层格点二点函数的切向变换，且 \(|F_m(k)|\le C/|k|\)。当 \(0\le m\le\ell\) 时，有 \(|\cos(mq)-\cos((2\ell-m)q)|\le C\min(1,\ell^2q^2)\)，故 \(|F_m-F_{2\ell-m}|\le C\ell\)。在 \(|k|\le1/\ell\) 上，每个 \(m\) 的 \(|F_m(F_m-F_{2\ell-m})|\) 的积分至多固定常数。在 \(|k|\ge1/\ell\) 上先依法向 Plancherel 作和，
\[
    \sum_{m\in\mathbb Z}|F_m(k)|^2
           =\int f(q,k)^2\,dq\le C|k|^{-3}.
\]
由 Cauchy–Schwarz，\(m=0,\ldots,\ell-1\) 的两个因子的绝对乘积和至多 \(C|k|^{-3}\)，对切向 \(k\) 积分至多 \(C\ell\)。

为证明这些 Fourier 配对确实计算 (4)，可在物理切向格点和中先插入二维乘积 Fejér 权 \(\prod_{\alpha=1}^2(1-|y_\alpha|/L)_+\)。频率中它将 \(F_m\) 换成其 Fejér 平滑。由于 \(F_m\in L^1\) 且 \(F_m-F_{2\ell-m}\in L^\infty\)，平滑后配对收敛到上述积分。物理和中的各项非负，权重逐渐趋一，单调收敛完成证明。[格点红外界与轴向空间比较](https://arxiv.org/abs/1912.07973) · [原临界 Fourier 密度](coulomb-rate.md)

在共同精度 \(s\in(0,1]\) 下，用空间红外界 \(g(2\ell e_1)\le C/\ell\) 并将 (4) 代入 (2)–(3)，得到
\[
 {\rm KL}(P_s\Vert\gamma_n)
       \le Cn\big[s^2+s\ell^{-2}+s^2\ell\big].
                                                                    \tag{5}
\]
取 \(\ell=\lceil s^{-1/3}\rceil\) 即得 (1)。这里底律保留标准噪声原协方差。

## 按空间尺度控制真实熵的尾部

对直径至多 \(C R\)、\(n\asymp R^3\) 的体窗，还能得到正确阶的未截断熵。置 \(q=(O_i)_{i\in I}\)，\(A=-\Delta_{\rm lat}\)，\(K=\beta_c^{-1}A^{-1}|_I\)，\(M_q=K^{1/2}\operatorname{diag}(q)K^{1/2}\)，\(W(q)=\operatorname{tr}M_q^2\)。原格点的带符号源高斯支配已经给出
\[
 E_{q'} e^{v q\cdot q'}\le\det(I-v^2M_q^2)^{-1/2}
       \quad(|v|\|M_q\|<1),\qquad EW\le Cn,
\]
其中 \(q'\) 是独立真实重叠。这里采用同单元已有的行列式估计。真实熵在给定植物后先平均仪器噪声，由 Jensen 得到
\[
 {\rm KL}(P_s\Vert\gamma_n)\le E_q\log E_{q'}e^{s q\cdot q'}
 \le C n s^2+n s\,\Pr(s\|M_q\|>1/2).                               \tag{5a}
\]
第一步是将 \(g+\sqrt s\,q\) 代入真实对数似然，再移入对 \(g\) 的平均。良好植物的对数行列式至多 \(Cs^2 W(q)\)，其余植物每份至多支付 \(sn\)。[原格点带符号源及行列式 (2)–(3)](overlap-likelihood-truncation.md)

该坏概率有以下空间估计。令 \(D=A^{-1}(q\mathbf1_I)\) 为全格的格点 Newton 势。对有限支撑实函数 \(f\) 作离散分部积分并用三维格点 Sobolev 不等式，
\[
  \left|\sum_{i\in I}q_i f_i^2\right|
       \le C\|\nabla D\|_{\ell^3}\|f\|_{\ell^6}\|\nabla f\|_{\ell^2}
       \le C\|\nabla D\|_{\ell^3}\|\nabla f\|_{\ell^2}^2 .
\]
将 \(f|_I\) 固定并在外部取最小 Dirichlet 能量，即得 \(\|M_q\|\le C_\beta\|\nabla D\|_{\ell^3}\)。这是限制 Green 矩阵的逆型，由势延拓的 Euler 方程或 Riesz 表示直接得到。

对实系数 \(v\) 及整数 \(k\ge3\)，有
\[
   \|v\cdot q\|_{L^k}
        \le Ck\Big(\sum_{ij}|v_i v_j|\,g(i-j)^2\Big)^{1/2}.
\]
取不小于 \(k\) 的最小偶数阶，把系数换成绝对值，以两层独立高斯的 Wick 配对上盖两层原自旋的偶矩。所得高斯双线性混沌用超收缩，二阶范数恰为右边的平方根。格点 Green 梯度满足 \(|\nabla A^{-1}(z)|\le C(1+|z|)^{-2}\)。对于离窗至多 \(C R\) 的任一格边，应用上式所用的平方和至多 \(C\log(2+R)\)。具体地，以该格边为原点，三枚核为 \(\langle i\rangle^{-2}\langle j\rangle^{-2}\langle i-j\rangle^{-2}\)，\(\langle i\rangle=1+|i|\)。在全格先对 \(j\) 求和，两个二次幂的卷积至多 \(C\langle i\rangle^{-1}\)，由在两个中心的半距球和远区分别求和得到；剩余半径 \(O(R)\) 的三次幂壳和为对数。在距窗 \(d\ge C R\) 的格边，两枚 Green 梯度只付 \(Cd^{-4}\)，其余两点平方和至多 \(C R^4\)。用 Minkowski 将 \(L^k\) 放入空间 \(\ell^3\)，近、远两区一起给
\[
  \big\|\|\nabla D\|_{\ell^3}\big\|_{L^k}\le C k R\sqrt{\log(2+R)} .
\]
若有全尺度 \(g(x)\le C(1+|x|)^{-p}\)、\(p>1\)，可先把 \(p\) 减到 \(1<p<3/2\)。近区 \(j\) 卷积至多 \(C\langle i\rangle^{1-2p}\)，余下的幂次可和，平方根对数因子即可删去。上述 Green 梯度界也可由格点热核的一阶差积分得到。[格点 Green 渐近与差分，Lawler–Limic 第四章](https://www.math.uchicago.edu/~lawler/srwbook.pdf)

优化 \(k\) 的 Markov 界并代入 (5a)，得到
\[
 {\rm KL}(P_s\Vert\gamma_n)
       \le C n s^2+C n s\exp\!\left[-\frac{c}{s R\sqrt{\log(2+R)}}\right].
                                                                    \tag{5b}
\]
在 \(0<s\le c_1/[R\log^{3/2}(2+R)]\) 取固定小 \(c_1\)，右边至多 \(Cns^2\)。对远小于此上限的 \(s\)，指数仍压住所需的 \(s\) 因子，因为 \(s\log(1/s)\) 在此区间递增。若 \(p_*>1\)，上述上限可提高到 \(c_1/[R\log(2+R)]\)。相反，(2) 的单点边际至少支付 \(\frac n2(s-\log(1+s))\)，由同方差高斯的最大熵性质得到。因此实际相对熵在这些窗口内与 \(ns^2\) 同阶，包含 \(s\sqrt n\to0\) 的全部情形。

## 弱强度下未截断对数似然的首项

令 \(H=G^{\circ2}\)，\(B=\operatorname{tr}H^2\asymp n\)，\(b=s\sqrt n>0\)，\(\Gamma_s=N(0,I_n+sH)\)。在 \(b\to0\) 时，
\[
\begin{aligned}
 {\rm KL}(P_s\Vert\gamma_n)&=\tfrac14s^2 B+o(b^2),&
 {\rm KL}(P_s\Vert\Gamma_s)&=o(b^2),\\
 \log (dP_s/d\gamma_n)(g)
       &=\tfrac s2(g^{\mathsf T}H g-\operatorname{tr}H)+o_{\Pr}(b).
\end{aligned}                                                         \tag{5c}
\]
最后一行在白底与真实资料中都成立，以实际仪器向量代入相同二次式。

为证这些相对误差，取 \(E=\{s^2W(q)\le c_2\}\)，其中 \(c_2\) 固定且足够小。因 \(W=q^{\mathsf T}(K\circ K)q\) 的系数逐项非负，其各整数矩可用独立两层高斯的相应矩上盖。对该高斯向量乘以 \((K\circ K)^{1/2}\) 后逐分量用二次混沌超收缩，再用 Minkowski，得 \(\|\sqrt W\|_k\le Ck\sqrt n\)，这里高斯参照的 \(EW\) 也等于真实值。因此 \(\Pr(E^c)\le C e^{-c/b}\)、\(E W^2\le Cn^2\)。

给定 \(q\)，在行列式界取 \(|v|=1/(2\sqrt W)\) 得 \(E_{q'}(q\cdot q')^{2k}/(2k)!\le C(4W)^k\)，用到了分布的反演对称。未归一化的截后似然 \(L_{E,s}\) 的 \(2k\) 层平方范数为 \(s^{2k}E[\mathbf1_E(q)\mathbf1_E(q')(q\cdot q')^{2k}]/(2k)!\)。在 \(E\) 中求 \(k\ge2\) 的几何尾得 \(O(s^4EW^2)=O(b^4)\)。二次 Hermite 系数将 \(H\) 换成 \(E[qq^{\mathsf T}\mathbf1_E]\)。该替换的矩阵平方误差至多 \(E[\mathbf1_{E^c}q^{\mathsf T}Hq]\le E[\mathbf1_{E^c}W]=o(n)\)，第一步是将第二份坏植物的约束放宽，第二步由 \(G\preceq K\) 及 Schur 乘积定理得 \(H\preceq K\circ K\)。因而良好植物归一化的密度减一，在白底 \(L^2\) 中等于 \(\tfrac{s}{2}(g^{\mathsf T}Hg-\operatorname{tr}H)+o(b)\)。后者除以 \(b\) 的四阶矩一致有界，故整个平方误差族在作同样归一后平方一致可积。利用 \([(1+x)\log(1+x)-x]/x^2\) 在 \(x\ge-1\) 上有界、在零处取极限 \(1/2\)，良好植物的相对熵为 \(s^2 B/4+o(b^2)\)。良好密度的白底 \(L^1\) 近似及丢弃质量 \(o(b)\) 也给 (5c) 的概率近似。

再补回坏植物的真实熵。对任一先验事件 \(F\)，用 (5a) 的条件 Jensen 时，第二份植物若也限制在 \(F\)，最多额外支付 \(\log(1/\Pr F)\)。因此 \(\Pr(E^c)\) 乘坏条件资料的相对熵，至多为
\[
 C s^2 E[W\mathbf1_{E^c}]
       +n s\,\Pr(s\|M_q\|>1/2)
       +\Pr(E^c)\log(1/\Pr(E^c))=o(b^2).
\]
第二项由 (5b) 的空间尾界为 \(o(b^2)\)，对任意快慢的 \(b\to0\) 均成立。熵的凸性给上界，匹配高斯给相同的下界，因为 \(P_s,\Gamma_s\) 有相同一二阶矩，且 \({\rm KL}(P_s\Vert\gamma_n)-{\rm KL}(\Gamma_s\Vert\gamma_n)={\rm KL}(P_s\Vert\Gamma_s)\)。这证明 (5c)。对规则体窗 \(B/n\to b_4=\sum_z g(z)^4\)，由 \(\|H\|\le C R=o(\sqrt B)\)，上述白底二次式除以 \(b\) 趋于 \(N(0,b_4/2)\)。同一 \(L^1\) 近似给 \(\|P_s-\gamma_n\|_{\rm TV}\sim b\sqrt{b_4}/(2\sqrt\pi)\)。

若 \(b\) 仅有界，对规则窗也有 \({\rm KL}(P_s\Vert\Gamma_s)\to0\)。沿用已有的 \(W/n\to b_K\) 于 \(L^1\) 及有界窗的匹配 TV 结论。取良好集 \(W\le(b_K+1)n,\ s\|M_q\|\le1/2\)，其概率趋一。在该集，归一化输出密度在白底的二阶矩一致有界，来自同一行列式估计。匹配高斯密度也有此界。因此良好输出与匹配高斯的 TV 收敛使它们的白底相对熵之差趋零，使用 \(x\log x\) 在这两列密度上的一致可积性。坏条件资料的加权相对熵由上一段的三个费用趋零，遂得所称结论。[规则窗中 \(W/n\) 的自平均及有界临界窗 (5)、(8)](overlap-likelihood-truncation.md)

## 完整白底的分辨尺度

在严格记录上，有限阶四份配对估计与真实尾部的较强精度熵截断，选阶条件是 \(s\sqrt N\to0\)、\(m t\to0\)、\(m\to\infty\) 且 \([1+{\rm KL}(P_{4s}\Vert\gamma_n)]/m\to0\)。由 (1) 及 \(J\le CR\)，只要 \(s\sqrt N\to0\)，就有 \(t\to0\) 与 \(t[1+{\rm KL}(P_{4s}\Vert\gamma_n)]\to0\)。可在这两个端点之间选整数 \(m\)，于是完整资料的总变差趋零。这同时表明 \(\log(dP_s/d\gamma_n)\) 在真实资料和白噪声下均依概率趋零，由密度在白底下的 \(L^1\) 收敛及总变差转移得到。[四份原自旋的完整资料截断 (11)–(14)](overlap-weak-data.md)

反向结论直接来自物理仪器模长。给定全部潜在符号，各 \(Q_i^2\) 独立且每个均为单个非中心参数 \(s\) 的卡方律，与符号无关。故其和在真实、白底实验下分别为 \(\chi^2_n(ns)\)、\(\chi^2_n\)。若 \(s\sqrt n\to b\in(0,\infty)\)，以 \(n,\sqrt{2n}\) 统一中心化及缩放后，中心极限定理给 \(N(b/\sqrt2,1)\)、\(N(0,1)\)，可取两均值中点检验。若 \(s\sqrt n\to\infty\)，由两侧方差 \(2n(1+2s)\)、\(2n\) 和均值差 \(ns\)，同一中点阈值的误判概率趋零。因此 \(s\sqrt N\to0\) 是全资料趋近**独立标准高斯**的精确尺度条件。在该门槛以上，只用幅度可以辨别底律；与潜在磁化有关的后验恢复仍是另一项待证估计。

## 可与匹配高斯比较的增长窗口

以下取严格记录上 \(n\asymp N\) 的体窗，记 \(H=G^{\circ2}\)、\(B=\operatorname{tr}H^2\asymp n\)、\(\Gamma_s=N(0,I_n+sH)\)。上界由三维红外给出的 \(g^4\) 可和性，下界只取对角。存在足够小的固定 \(c>0\)，使
\[
       0\le s\sqrt n\le c\sqrt{\log(2+R)}
       \quad\Longrightarrow\quad
       \|P_s-\Gamma_s\|_{\rm TV}\longrightarrow0 .                    \tag{6}
\]
此结论保留各站的实际方差及站间的全部二点协方差。它使先前有界的 \(s\sqrt n\) 增长到一个显式对数尺度。[有界窗口的比较 (15)](overlap-weak-data.md) · [单层有符号源给出的有界窗口似然 (8)–(10)](overlap-likelihood-truncation.md)

先给出随次数的误差。设 \(L_S=dP_S/d\gamma_n,\ L_S^G=d\Gamma_S/d\gamma_n\)，\(\Pi_j\) 为关于白底的总 Hermite 次数投影。写 \(\chi=\chi_R,\ B_3=\max_i\sum_j G_{ij}^3\)，
\[
       \delta=\frac{\max(J,\sqrt{\chi B_3})}{\sqrt B}
                     \le C R^{-1/2}\sqrt{\log(2+R)} .
\]
对 \(k\ge1\)、\(k^4\delta\le c_0\)，有
\[
 \|\Pi_{2k}(L_S-L_S^G)\|_{2,\gamma_n}^2
      \le \frac{(S^2B/2)^k}{k!}\ C k^4\delta .                       \tag{7}
\]
具体地，四份独立单层给 \(U=\sum_i\sigma_i^1\sigma_i^2\sigma_i^3\sigma_i^4\)，以独立 \(X,X'\sim N(0,H)\) 作高斯参照。由生成函数，左边为 \(S^{2k}/(2k)!\) 乘 \(E U^{2k}-2E(O\cdot X)^{2k}+E(X\cdot X')^{2k}\)。中项先积掉 \(X\) 再 Jensen 至少为 \((2k-1)!! B^k\)。最后一项给定 \(X\) 后是同样的高斯矩乘 \(E[(X^{\mathsf T}H X/B)^k]\)。其归一化条件方差均值为一，中心化 \(L^2\) 范数至多 \(\sqrt2\,\|H\|/\sqrt B\le C\delta\)，由二次高斯超收缩，其中心化 \(L^k\) 范数至多 \(Ck\delta\)。

将 \(U\) 的四层都换成独立的协方差 \(G\) 的原点高斯得 \(U_G\)。零场单层 Wick 逐项给 \(E U^{2k}\le E U_G^{2k}\)。给定后三个高斯层，\(U_G\) 恰为一维中心高斯，记其条件方差为 \(V\)。则 \(EV=B\)，且
\[
          \|V/B-1\|_2^2=E U_G^4/(3B^2)-1\le C\delta^2 .             \tag{8}
\]
为证明上界，用 \(v_i=G^{1/2}e_i\)、\(T=\sum_i v_i^{\otimes4}\)，故 \(\|T\|_{\rm HS}^2=B\)。四顶点的四种独立颜色各作一次匹配，相同匹配的三种图贡献 \(3B^2\)。其余图中有两点经恰好 \(j=1,2,3\) 种颜色互连，另外两点也经这同一组颜色互连。将这两对各自先收缩其共同的 \(j\) 腿，再用 Cauchy–Schwarz，上盖为 \(\|T\otimes_j T\|_{\rm HS}^2\le B\|T\|_{j\,|\,4-j}^2\)。将 \(T\) 按该分割视为矩阵就是 \(A_j A_{4-j}^{\mathsf T}\)，其中 \(A_ke_i=v_i^{\otimes k}\)。相应算子范数分别至多 \(C\sqrt{\chi B_3}\)、\(CJ\)、\(C\sqrt{\chi B_3}\)，因为 \(A_k^{\mathsf T}A_k=G^{\circ k}\)。四顶点图数为固定常数，这证明 (8)。条件方差 \(V\) 是其余标准高斯坐标的至多六次多项式，由超收缩对 \(k\ge2\) 有 \(\|V/B-1\|_k\le Ck^3\delta\)。于是两个条件方差的 \(k\) 阶矩除以 \(B^k\) 均至多 \((1+Ck^3\delta)^k\le1+C'k^4\delta\)，代入三项的矩差证明 (7)。\(k=1\) 时两密度的差为零。这里利用的是三份高斯层固定后的完整条件方差。需要的次数可以达到 \(\log R\)。[原四张量的分割范数及 Latała 估计 (11)–(12)](overlap-weak-data.md)

为证 (6) 取 \(b=s\sqrt n,\ S=4s\)。\(s=0\) 直接成立。其余情形取 \(m=\lfloor c_1/t\rfloor\)，其中 \(c_1>0\) 固定且足够小。对 \(k\le m\)，四份原自旋的 Latała 界给
\[
       \|\Pi_{2k}L_S\|_2^2
            \le[C(b/\sqrt k+s\sqrt{\chi B_3}+kt)]^{2k}.
\]
其中 \(s\sqrt{\chi B_3}\to0\)。故这列平方范数之和至多 \(C e^{Cb^2}\)。确实用 \((x+y)^{2k}\le(2x)^{2k}+(2y)^{2k}\)，对 \(b/\sqrt k\) 的幂用指数级数，对其余项用几何级数即可。设 \(k_0=\lceil C_2(b^2+\log(2+R))\rceil\)。当 \(k_0<k\le m\)，取 \(C_2\) 大、\(c_1\) 小使每项至多 \(4^{-k}\)。匹配高斯满足同样的尾界，由其双线性标量积的矩 \(\|X\cdot X'\|_{2k}\le C(\sqrt{kB}+k\|H\|)\) 得到。这一矩界也直接来自将 \(X\cdot X'\) 对角化，其矩母函数为 \(\det(I-z^2H^2)^{-1/2}\)。在 \(k\le k_0\) 处，(7) 的总平方误差至多 \(C\delta (1+b)^8e^{Cb^2}=o(1)\)，因为 (6) 的 \(c\) 可选足够小。这样 \(\|\Pi_{\le m}(L_S-L_S^G)\|_2=o(1)\)，\(\|\Pi_{\le2m}L_S\|_2\le C e^{Cb^2}\)。所有奇次层均为零。

对 \(|f|\le1\) 以强资料上的 \(T_{1/2}f\) 表示弱资料检验，\(T_{1/2}\) 为白高斯噪声算子。令 \(Q=\Pi_{\le m}T_{1/2}f\)，则 \(\|Q\|_4\le1\) 且白底上 \(\Pr(|Q-T_{1/2}f|>2^{-m/2})\le C2^{-m}\)。在 \(P_S\) 下该事件概率至多 \(C[1+{\rm KL}(P_S\Vert\gamma_n)]/m\)，而 \(E_{P_S}Q^2\le C e^{Cb^2}\) 由上面的 \(2m\) 阶界得到。在 \(\Gamma_S\) 下同样处理，\({\rm KL}(\Gamma_S\Vert\gamma_n)\le C b^2\)，其全二阶密度范数也至多 \(e^{Cb^2}\)，因为 \(S\|H\|\to0\)。坏事件上用 Cauchy–Schwarz，两种资料的总误差在
\[
       e^{Cb^2}\,t\,[1+{\rm KL}(P_S\Vert\gamma_n)+b^2]=o(1)         \tag{9}
\]
时趋零。该窗口内 (5b) 给 \({\rm KL}(P_S\Vert\gamma_n)\le C b^2\)。又有 \(t\le C b R^{-1/2}\)，所以 \(b^2\le c^2\log(2+R)\) 且 \(c\) 足够小就有 (9)。若只用反射平面给出的 (1)，在 \(R/J\to\infty\) 下同样论证给 \(b\le c\sqrt{\log(e+R/J)}\)。余下的 \(Q\) 只付前面的低阶密度差。对全部有界检验取上确界得到 (6)。

在两台独立仪器上测同一个重叠，和、差的正交变换将联合律化为 \(P_{2s}\otimes\gamma_n\)。容许在 (6) 中把 \(c\) 再缩小一次，其联合资料也趋近同协方差高斯对。该高斯对的最大相关系数至多 \(s\|H\|\le Ct\to0\)，所以任一有界接收器在两份真实读数上的协方差趋零。对任一中心先验标记 \(F\) 且 \(\sup E F^4<\infty\)，若 \({\rm Var}(E[F\mid Q])\) 有固定正下界，截断此后验均值就得到一个与 \(F\) 有固定正协方差的有界接收器。条件于重叠后两台仪器独立，该协方差平方至多为 \({\rm Var}(F)\) 乘上述两接收器的协方差，矛盾。据此，结合已证的远窗磁化标记恢复，充分大的严格记录满足
\[
        D_R\log(e/D_R)\ \ge\
             c'\frac{J}{\sqrt N}\sqrt{\log(2+R)} .                  \tag{10}
\]
若下界失败且 \(D_R\) 趋零，远窗强迫恢复的精度 \(t=K D_R\log(e/D_R)\) 就落在 (6) 的不可恢复范围内。\(D_R\) 本身有正下界的尺度也满足 (10)，因为右侧趋零。相比只知该比值发散，这个对数因子同样适用于 \(p_*=1\) 的严格记录。这个确定因子仍未产生原单位下尺度一致的 Binder 下界。[双仪器与远窗恢复判据 (9)–(10)、(15)–(16)](overlap-weak-data.md)
