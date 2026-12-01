# 运动重叠的块内快涨落与完整时间观测

2026-11-30，作者推导。两份独立平稳临界模型在同一空间窗 \(I_R\) 中运动。以 \(X_i\) 表示原率一热浴自旋，或固定提升参数的原格点 Langevin 单站后验磁化。记 \(S_i=X_i^1 X_i^2\)、\(n=|I_R|\asymp R^3\)、\(z=s\sqrt n\)。从时刻零到 \(T\) 连续观测 \(dY_i=\sqrt{s/T}\,S_i\,dt+dB_i\)。在项目的 \(p_*=3/2\) 端点输入下，\(T=R\) 时每个固定 \(A>0\) 的 \(z=(\log R)^A\) 都使完整资料对独立布朗噪声的 KL 趋零。在 \(p_*<5/4\) 分支，沿确定尺度，\(T=R,\ z=R^a,\ p_*-3/4<a<1/2\) 已使两种完整资料的 TV 距离趋一。此时任何自适应读取 \(o(R^{1/2-a})\) 个时空线性坐标的接收器，对全部原标记都失去预测力。原磁化乘积可由全路径线性回归解释的方差另有 (16) 的精确表达式。[观测定义与有界精度的整路径定理](overlap-trajectory-noise.md)

## 可由原有限盒估计的上界

取 \(1\le p<3/2\) 使零场二点 \(G(x)\le C_p(1+|x|)^{-p}\)。\(p=1\) 总可用；若 \(p_*>1\) 可取小于 \(p_*\) 的此类幂次。设 \(2\le\ell\le R\)，\(m=m^+(\ell)\) 为纯模型加边界的半径 \(\ell\) 立方中心磁化。设 \(H_\ell\) 上盖边长 \(O(\ell)\) 立方在任意外部自旋下的原热浴逆谱隙，以及相应连续条件盒的逆谱隙。可用 \(C\ell^C e^{C\ell^2}\)，下文还有按有限盒温度积分的更小选择。令

\[
 U_p=m^{4-2/p}+R^{-(2p-1)/2},\qquad
 \delta_R=C_p\exp[-c_p R^{(3-2p)/4}/\sqrt{\log(2+R)}].
\]

窗形取有界长宽比的体盒。对 \(z^2 U_p\le1\)，原观测有

\[
 {\rm KL}(P_{s,T}\Vert W_T)
 \le C_p\left[z^2\frac{\ell^3 H_\ell}{T}
                    +z^2 U_p+(1+s n)\delta_R\right].                    \tag{1}
\]

常数可依赖固定的场提升和窗形。特别地，若前两项趋零，则全资料趋白。对同一运动轨迹独立量两次，正交和差等价于强度 \(2s\) 的运动观测和独立白底。故在上述趋零条件下，所有四阶矩一致有界的先验标记，包括整段轨迹的函数，其可由资料解释的方差都趋零。[双读与标记方差的推导](overlap-weak-data.md)

把空间用边长 \(\ell\) 的格胞铺满，将每胞各方向加厚 \(\ell+1\) 作为大盒。用固定个数的平移颜色使同色大盒之间没有共同顶点或邻边。对一个颜色，给定其所有大盒以外的原变量。热浴情形保留大盒内自旋为自由变量；连续情形保留大盒的站点行及两端都在大盒的内部边行，跨界边行归入外部。给定外部后各大盒独立。在连续模型内，积分掉内部行，得到大盒上的最近邻自旋、原耦合及只施于壁格点的实场，且 \(\mathbb E[X_i\mid\text{外部}]=\mathbb E[\sigma_i\mid\text{外部}]\)。条件于壁自旋并作铁磁比较，胞内每点的条件均值绝对值都至多 \(m\)。

在各格点用其所属颜色与大盒定义

\[
 q_i=\mathbb E[S_i\mid\text{两份块外变量}],\qquad D_i=S_i-q_i .
\]

\(|q_i|\le m^2\)。固定一个颜色，把其余格点的 \(q\) 置零。该 \(q\) 是把同色各胞的等时真实硬自旋重叠同时投影到同一个块外条件核的结果；连续过程可先在该时刻补真实后验自旋得到同一陈述。

## 真实四副本支付块内部分

再独立抽取第二份双副本，相关读数加撇。对某个大盒 \(j\) 中的胞内测点 \(I_j\)，令 \(V_j=\sum_{i\in I_j}D_i D_i'\)。给定该盒外的四份原变量，\(\mathbb E[V_j\mid{\rm out}_j]=0\)，且 \(|V_j|\le4|I_j|\)。对于实试探 \(f\)，令 \(f_j=\mathbb E[f\mid{\rm out}_j]\)，用 \(f^2-f_j^2=(f-f_j)(f+f_j)\) 得

\[
 |\langle V_j,f^2\rangle|\le8|I_j|\|f\|_2
            \sqrt{\mathbb E\operatorname{Var}(f\mid{\rm out}_j)}.
\]

在该真实四副本的独立条件盒中，最后一个条件方差由 \(H_\ell\) 倍的盒内 Dirichlet 型上盖。对同色盒求和，型的和至多是四副本总型 \(\mathcal E_4\)，且 \(\sum_j|I_j|^2\le C n\ell^3\)。所以对任意实 \(\theta\)，

\[
 \sup_{\|f\|_2=1}\left\{\theta\left\langle\sum_j V_j,f^2\right\rangle
                     -\mathcal E_4(f)\right\}
       \le C\theta^2 n\ell^3 H_\ell .
\]

从平衡启动的真实热浴或梯度扩散对有界乘法势的 Feynman–Kac 公式遂给

\[
 \log\mathbb E\exp\!\left[\theta\int_0^T\sum_j V_j(v)\,dv\right]
              \le C T\theta^2n\ell^3 H_\ell .                         \tag{2}
\]

此处四份坐标各按原完整生成元运行。条件盒的型只在上述变分上界中出现。(2) 可先在充分大的自由盒证明，所有常数统一，再对每个固定 \(R,T\) 穷竭。下文的无质量行列式用于所得无限格的等时边际。

## 块外重叠的带符号行列式

取 \(K=\beta_c^{-1}(-\Delta)^{-1}\) 限于观测窗，\(M_q=K^{1/2}\operatorname{diag}(q)K^{1/2}\)，迹为 \(\operatorname{tr}M_q^2=q^{\mathsf T}(K\circ K)q\)。用全格上的正分解 \(K=K_<+K_>\) 再压缩，其中 \(K_<=\beta_c^{-1}(-\Delta+r^{-2})^{-1}\)。两个矩阵都是半正定并且逐项非负，后者的非负性也由热核积分得到。Schur 平方的近部为 \(K_<\circ K_<+2K_<\circ K_>\)，远部为 \(B_>=K_>\circ K_>\)。近部行和至多 \(C r\)，因为全格的 \(\sum K_< K\) 在格点 Fourier 端是 \([\hat L(\hat L+r^{-2})]^{-1}\) 的积分乘常数，\(\hat L\asymp |k|^2\) 于原点附近。\(K_>(0)\le C/r\) 由同一积分乘 \(r^{-2}\) 得到，故各项满足 \(0\le K_>(x)\le C\min(r^{-1},(1+|x|)^{-1})\)。由 \(|q_i|\le m^2\) 及三维壳和，

\[
 q^{\mathsf T}[(K\circ K)-B_>]q\le C n r m^4,\qquad
 \sum_{ij}(B_>)_{ij}G(i-j)^2\le C_p n r^{1-2p}.                       \tag{3}
\]

在第二式中，以 \(r\) 为界，内壳和用 \(r^{-2}\sum_{h\le r}(1+h)^{2-2p}\)，外壳用 \(\sum_{h>r}h^{-2p}\)。

在共同条件投影上对 \((q^{\mathsf T}B_>q)^k\) 使用凸性，再用真实静态重叠的高矩论证，有

\[
 \big[\mathbb E(q^{\mathsf T}B_>q)^k\big]^{1/(2k)}
       \le C_p\left[\sqrt{n r^{1-2p}}+k R\sqrt{\log(2+R)}\right].
 \tag{4}
\]

具体地，将各格点硬重叠的零场偶矩按两层独立的 \(G\)-Wick 矩上盖，然后加入协方差 \(B_>\) 的独立高斯。所得三线性高斯混沌的张量平方范数由 (3) 给出。分成两块或三块的算子范数均至多为 \(C R\sqrt{\log(2+R)}\)。分出第三腿时使用 \(\sqrt{\|B_>\|\|G^{\circ2}\|}\)，分出一枚 \(G\) 腿时使用 \(\sqrt{\|G\|\|B_>\circ G\|}\)，两式均由原非负核行和控制。代入 Latała 矩估计及高斯双阶乘归一化即得 (4)。同一条件 Jensen 对 \(\|M_q\|^{4k}\) 有效，所以 \(\|\|M_q\|\|_{4k}\le C k R\sqrt{\log(2+R)}\) 保持。[原静态行列式与算子尾 (3)–(7)](overlap-matched-noise.md) · [Latała，定理 1](https://arxiv.org/pdf/math/0505313#page=3)

上述高矩也可限制在单一颜色。对算子先用 Schatten 四范数上盖，再展开 \((\operatorname{tr}M_O^4)^k\)。限制格点只删去乘以非负循环核和非负硬重叠偶矩的项。迹二次型的高矩也有这个性质。

取 \(r=\lceil\min(\sqrt R,m^{-2/p})\rceil\)，则 \(r m^4+r^{1-2p}\le C U_p\)。对 (4) 取 \(k=\lfloor c\sqrt{R U_p/\log(2+R)}\rfloor\)，对算子高矩取 \(k=\lfloor c\sqrt R/[(1+z)\sqrt{\log(2+R)}]\rfloor\)。在 \(z^2U_p\le1\) 下，二者都至少为 \(c_p R^{(3-2p)/4}/\sqrt{\log(2+R)}\)（充分大的 \(R\)），因为 \(U_p\ge R^{-(2p-1)/2}\)。给任意事先规定的有限常数 \(A_0\)，存在 \(C_p,c_p\) 使单个时刻同色现场满足

\[
 \mathcal H(q)=\{\operatorname{tr}M_q^2\le C_p nU_p,\
                             A_0 s\|M_q\|\le1/2\}
 \quad\text{的例外概率至多 }\delta_R .                                \tag{5}
\]

对某个好 \(q\) 和独立的另一份同色慢重叠 \(q'\)，先对其共同外部条件用 Jensen，再用原硬重叠的有符号源行列式，得到
\(\mathbb E_{q'}e^{A_0s q\cdot q'}\le\det(I-A_0^2s^2 M_q^2)^{-1/2}\le e^{C_pz^2U_p}\)。这里的 \(U_p\) 同时保留了真实条件磁化的硬壁上界及三维远核的平方可和性。

## 合并仪器

把原仪器实现为三台独立噪声仪器的和除以 \(\sqrt3\)。每台总精度为 \(3s\)，三份信号依次是 \(D_i,\ q_i\mathbf1_{\mathcal H},\ q_i\mathbf1_{\mathcal H^c}\)，好坏事件按每点所属颜色在该时刻判定。前两台联合似然的白底二阶矩等于

\[
 \mathbb E\exp\!\left[\frac{3s}{T}\int_0^T\sum_i
  \big(D_iD_i'+q_iq_i'\mathbf1_{\mathcal H}\mathbf1_{\mathcal H'}\big)dv\right].
\]

对两种项及固定个数的颜色一次使用 Hölder，每份指数系数只乘一个固定数，(5) 的 \(A_0\) 据此取。快项用 (2)。对好慢项先作时间 Jensen，再在此单个时刻用 (5) 及其行列式；任一现场坏时该项指数为零，其概率至多 \(2\delta_R\)。所以联合二阶矩的对数至多 \(C_p[z^2\ell^3H_\ell/T+z^2U_p+\delta_R]\)。条件于前两台的全部数据，末台的平均条件 KL 再给出原轨迹后至多 \(Csn\delta_R\)，由漂移平方及平稳性即得。链式熵和加回三台的数据处理证明 (1)。所用等时 Wick 上界只作用在原硬自旋的单一时间切片。

## 原有限盒时钟与端点的有效精度

两份时钟均可取 \(H_\ell=C\exp[C I(C\ell)]\)，其中 \(I(u)=1+\int_0^{\beta_c}\sup_{D,x}\sum_{y\in D}G^{\rm f}_{D,b}(x,y)\,db\)，上确界限于直径不超过 \(u\) 的有限格子子图。原热浴在任意实壁场下的估计由温度插值和条件熵张量化给出；其常数针对真正的条件重抽。连续条件盒仍具有同一有限图联合 Ising–Gaussian 提升，外部坐标只加壁场。给定自旋的平移高斯 Poincaré 及两高斯中心连线的 Dirichlet 比较将热浴的逆隙传给真实扩散，所需常数与这些壁场无关。[任意现场的真实热浴条件熵比较 (3)–(4)](endpoint-clock-length.md) · [两个局部生成元的能量转移 (4)–(5)](lattice-langevin.md)

一般地，设 \(1\le p<3/2\) 如前。对 \(\chi=\chi(b)\)，在半径 \(r\) 以内求 \(G_b^2\) 用临界上界，在其外只上盖一个因子，得泡图 \(B_b\le C_p(r^{3-2p}+\chi r^{-p})\le C_p\chi^{(3-2p)/(3-p)}\)，末步取 \(r=\lceil\chi^{1/(3-p)}\rceil\)。Aizenman–Fernández 微分式给 \(\chi'\ge c\chi^2/(1+B_b)\)。记 \(\theta=(3-2p)/(3-p)>0\)，则 \(\int_0^{\beta_c}\min(\chi(b),X)\,db\le C_p X^\theta\)：换元后在 \(\chi\le X\) 积分 \(\chi^{-1+\theta}\)，其余部分为 \(X\int_X^\infty v^{-2+\theta}dv\)。有限盒行和至多 \(X=C_p(1+\ell)^{3-p}\)，故 \(I(C\ell)\le C_p(1+\ell)^{3-2p}\)。此处使用了齐次热侧的温度微分式；有限盒任意场仍由上一段的真实热浴估计处理。[温度微分式与格点泡图](thermal-window.md) · [Aizenman–Fernández，附录 A](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

若采用本项目 \(p_*=3/2\) 分支的 \(m^+(\ell)=\ell^{-3/4+o(1)}\) 与 \(G(x)=|x|^{-3/2+o(1)}\) 输入，则任意 \(b>0\) 均有 \(H_\ell\le C_b e^{C_b\ell^b}\)。对每个固定 \(A>0\) 取

\[
           T_R=R,\qquad z_R=(\log R)^A .
 \tag{6}
\]

在 (1) 先选足够大的固定 \(B\) 并置 \(\ell=\lfloor(\log R)^B\rfloor\)，使 \(z_R^2m^2\to0\)。可在慢项使用 \(p=1\)。快项用端点的 \(b<1/B\)，使 \(\ell^3H_\ell=R^{o(1)}\)。于是全部 KL 趋零。相同推导适用于任意固定正幂 \(T=R^\gamma\)。这类时钟可短于原宏观磁化或平滑宏观重叠变化的扩散时钟。在冻结自旋实验中，(6) 的终点平方和已经能够以趋一概率识别实际资料。端点临界幂取自项目研究稿，尚待独立复核。[端点的纯模型输入](endpoint-clock-length.md) · [宏观重叠的物理时钟](overlap-posterior-clock.md) · [冻结与运动实验的终点区别](overlap-trajectory-noise.md)

## 真实时空二点给出的检测下界

令 \(\mathcal K\) 为 \(L^2(I_R\times[0,T])\) 上实际重叠路径的协方差算子，核为 \(C_{|v-u|}(i-j)^2\)，其中 \(C_t(x)=\mathbb E[X_0(0)X_x(t)]\)。写

\[
 b_I(T)=\frac{2}{n T^2}\int_0^T (T-v)\sum_{i,j\in I_R} C_v(i-j)^4\,dv,
 \qquad B_R=\max_{i\in I_R}\sum_{j\in I_R}G(i-j)^2 .
\]

有 \(\|\mathcal K\|\le T B_R\) 及 \(\operatorname{tr}\mathcal K^2=nT^2 b_I(T)\)。每个有限维仪器投影在同协方差分布中以高斯的白底 KL 最小，这由高斯对数密度是二次式及 KL 链式恒等式得到。沿协方差特征方向增加投影维数，用 \(x-\log(1+x)\ge x^2/[2(1+x)]\)，得

\[
            {\rm KL}(P_{s,T}\Vert W_T)
             \ \ge\ \frac{z^2 b_I(T)}{4(1+sB_R)}.                    \tag{7}
\]

两过程的同站二点均在零时连续且为正，故 \(T\ge1\) 时 \(b_I(T)\ge c/T\)。下面进一步给出一个完整路径上可实现的分辨率，允许利用不同时刻与不同格点。

取固定有限立方 \(D\)、固定时长 \(U>0\) 及该时段内固定有限个实正交归一时间函数。在 \(D\times[0,U]\) 上用它们线性观测，\(K_0\) 是**未乘仪器精度**的真实重叠投影协方差矩阵。用互不相交的时空平移块铺 \(I_R\times[0,T]\)，不满一块的边缘略去。设 \(N\) 是所用块数，各块的仪器投影向量记为 \(Z_j\)，定义

\[
  U_{R,T}=\frac{\sum_{j=1}^N[Z_j^{\mathsf T}K_0 Z_j-\operatorname{tr}K_0]}
                  {\sqrt{2N\operatorname{tr}K_0^2}} .
\]

取 \(\operatorname{tr}K_0^2>0\)。若 \(R,T_R\to\infty,\ z_R/\sqrt{T_R}\to c\in(0,\infty)\)，则

\[
 U_{R,T}\Longrightarrow
 \begin{cases}
 N(0,1),& W_T,\\[2pt]
 N\!\left(c\sqrt{\operatorname{tr}K_0^2/(2|D|U)},\,1\right),&P_{s,T}.
 \end{cases}                                                        \tag{8}
\]

白底下各个固定维度的二次型独立同分布。真实资料满足 \(Z_j=g_j+\sqrt{s/T}\,V_j\)，仪器噪声独立于全部有界向量 \(V_j\)。噪声与信号交叉项的归一化方差为 \(O_{D,U}(s/T)=o(1)\)。在任一固定时段，空间块上 \(V_j^\mathsf T K_0V_j\) 的样本平均趋于 \(\operatorname{tr}K_0^2\) 于 \(L^2\)。零场自由态尾平凡给平移混合，独立的平移驱动和可由局部极限生成的有限时过程保留各固定格距子群的遍历性。对全部时段平均再用 \(L^2\) 三角不等式，误差至多一段的同一个误差，即使 \(T_R\) 增长极快也成立。矩形窗的 \(N\sim nT/(|D|U)\)，代入即得 (8)。同一展开表明 \(z/\sqrt T\to\infty\) 时可用任一非零固定块使误判趋零；把二次型除以其均值位移后，仪器交叉项的相对方差为 \(O_{D,U}(1/(sn))\)。

增加时间投影至完备，再增加 \(D,U\)，有

\[
 \sup_{D,U,\ {\rm projection}}
       \frac{\operatorname{tr}K_0^2}{|D|U}
       ={\cal B}_{\rm time}:=2\int_0^\infty\sum_x C_v(x)^4\,dv .
 \tag{9}
\]

这是时空盒重叠体积分数从下趋一的单调收敛。用 (8) 的两个正态分布的中点阈值，完整仪器在 \(z/\sqrt T\to c>0\) 的 TV 下极限至少是 \(2\Phi(c\sqrt{{\cal B}_{\rm time}/8})-1\)。若右端为一，即使 \(c>0\) 很小，整条运动资料也可与白底渐近完全区分。还可对 \(c\downarrow0\) 逐项选择固定滤波块再作对角，得到某些 \(z=o(\sqrt T)\) 的完全区分序列。这里只给可达到的时间统计；一般 \({\cal B}_{\rm time}<\infty\) 时的全实验最优曲线仍待估计。

例如 \(p_*<5/4\) 的分支已有 \({\cal B}_{\rm time}=\infty\)。在原严格二点记录上，某个半径 \(r\asymp L\) 的体积阶壳窗有 \(G(x)\ge L^{-p_*-o(1)}\)，可等价地对每个 \(p'>p_*\) 取相应记录与 \(cL^{-p'}\) 下界。热浴及后验 Langevin 自旋在距离 \(\asymp L\) 时，静态二点到真实时滞的损失至多 \(C\exp[-c\min(L,L^2/(1+v))]\)。在 \(0\le v\le c'L^2/\log L\) 选小的 \(c'\) 后，至少保留一半静态下界。所以 (9) 的右侧至少为 \(c L^{5-4p'}/\log L\) 于这串尺度上，取 \(p'<5/4\) 即得。[原严格记录中的内窗二点下界](vertical-response.md) · [两个原时钟的距离–时间误差 (8)](response-distance.md)

## 随尺度增长的时空滤波块

在 \(p_*<5/4\) 分支，对任意 \(p_*-3/4<a<1/2\) 有一串确定尺度使

\[
  R=T=L^2,\qquad z=R^a,\qquad
                 \|P_{s,T}-W_T\|_{\rm TV}\longrightarrow1 .              \tag{10}
\]

实际检验只读各个长时段内的空间块平均，再将其平方求和。其尺度可由原单层的等时二点选择。取 \(p_*<p'<\min(5/4,a+3/4)\) 的严格记录 \(L\)。将相应固定内窗取成边长 \(\asymp L\) 的立方 \(D\)，记 \(v_L=|D|\)、\(A_L=\sum_{i,j\in D}G(i-j)^2\)、\(\eta_L^2=A_L/v_L^2\)。记录给 \(\eta_L\ge cL^{-p'}\)。同一记录的内区包络给

\[
 \sum_{\substack{i,j\in D\\ |i-j|_\infty\le\epsilon L}}G(i-j)^2
       \le C A_L(\epsilon+L^{-1})^{3-2p'},\qquad 0<\epsilon\le1 .
\]

确实该包络为 \(G(x)\le C\eta_L[L/(1+|x|_\infty)]^{p'}\)，而半径为 \(L\) 的固定比例内壳给出 \(A_L\) 的同阶下界。取 \(U=L^2/(\log L)^2\)。在边长为 \(L\) 量级的空间块与长度为 \(U\) 的时段组成的每一块 \(j\)，取唯一的单位常数模。设 \(V_j=(v_LU)^{-1/2}\int_{\text{时段}}\sum_{i\in D_j}S_i(t)\,dt\) 是其未乘精度的信号。在该时段开始时，用原硬自旋重叠 \(O_i\) 定义 \(V_j^0=\sqrt{U/v_L}\sum_{i\in D_j}O_i\)。连续模型在该时刻条件于完整连续坐标，给两层分别补抽原后验硬自旋。同一时刻各空间块共用这两份完整自旋。写 \(\kappa_L^0=E(V_j^0)^2=U A_L/v_L\)。有

\[
                    E|V_j-V_j^0|^2=o(\kappa_L^0).                      \tag{11}
\]

先把 \(O_i\) 换成起始时刻的 \(S_i\)。后验硬重叠条件独立，这个替换的平方误差至多为 \(U\)。由 \(\kappa_L^0/U=v_L\eta_L^2\to\infty\) 足够。然后对时间平均用 Jensen。空间和在时差 \(w\le U\) 的平方改变量为 \(2\sum_{i,j}[C_0(i-j)^2-C_w(i-j)^2]\)。内壳用上式，外壳在固定 \(\epsilon>0\) 时用距离–时间界上盖总和为 \(C v_L^2\exp[-c\epsilon^2(\log L)^2]\)。先取大 \(L\)，再令 \(\epsilon\downarrow0\) 即得 (11)。这里只比较运动前后同一线性读数的平方改变量。

下一个估计说明许多空间块能同时保留典型信号能量。写 \(H_j=(\sum_{i\in D_j}O_i)^2/A_L\)，均值为一。对一个固定起始时刻的两个块，单层的等时四点满足

\[
 0\le\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle-G_{ij}G_{kl}
                \le G_{ik}G_{jl}+G_{il}G_{jk}.
\]

单层四点的平方正是两层重叠的等时四点。对于相距 \(r\ge C L\) 的两块，三维红外上界把每个交叉二点上盖为 \(C/r\)。对块内两两求和时有 \(\sum_{i,j\in D}G_{ij}\le v_L\sqrt{A_L}\)，得到下式。[Lebowitz 的零场四阶 Ursell 不等式](https://www-fourier.ujf-grenoble.fr/~coquilll/files/Lebowitz_GHS74.pdf#page=5)

\[
 0\le\operatorname{Cov}(H_j,H_k)
   \le C\min\{1,(r\eta_L)^{-2}+(r\eta_L)^{-4}\}.                       \tag{12}
\]

这里的常数上界也对相邻或相同块成立，因为将三种配对之和的平方上盖为三个平方和的三倍后，\(E H_j^2\le9\)。在 \(R=L^2\) 选固定 \(p'<b<2\)。相距少于 \(L^b\) 的空间块对占比 \(O((L^b/R)^3)\)，更远块对的协方差都趋零。故每个固定时段的 \(H_j\) 空间平均趋一于 \(L^2\)。由 (11) 及 Cauchy–Schwarz，改回 \(V_j^2/\kappa_L^0\) 后的平均趋一于 \(L^1\)。每段同分布，三角不等式使所用全部时空块的平均也在 \(L^1\) 趋一。这个结论容许连续时段共用同一条未重启的真实轨迹。[严格记录上的平方泡与内壳包络](response-intersection.md) · [原时滞的距离误差](response-distance.md)

设完整块数 \(N\sim nT/(v_LU)\)，观察到的常数模为 \(Z_j=g_j+\sqrt{s/T}\,V_j\)。各 \(g_j\) 独立标准正态，独立于全部真实信号。令

\[
 Q=\frac1{\sqrt{2N}}\sum_{j=1}^N(Z_j^2-1),\qquad
 d_L=\frac{s}{T}\sqrt{\frac N2}\,\kappa_L^0
      \sim\frac z{\sqrt{2T}}\sqrt{v_LU}\,\eta_L^2 .                    \tag{13}
\]

给定轨迹，\(\sum_j Z_j^2\) 是非中心参数 \(\lambda=(s/T)\sum_j V_j^2\) 的 \(N\) 自由度卡方。\(\lambda/(\sqrt{2N}\,d_L)\to1\) 于概率。若 \(d_L\to\infty\)，条件方差 \(\operatorname{Var}(Q\mid V)=1+2\lambda/N\) 除以 \(d_L^2\) 趋零于概率，故阈值 \(d_L/2\) 使两侧误判都趋零。式 (10) 的选择给 \(d_L\ge c L^{2a+3/2-2p'}/\log L\to\infty\)。同时 (7) 定量给 \({\rm KL}\ge c z^2 L^{5-4p'}/(T\log L)\)，因为半径 \(L\) 量级的固定内壳一直到 \(cL^2/\log L\) 保留其二点下界，且此处 \(sB_R=o(1)\)。

若按实际等时泡取精度使 \(d_L\to d\in(0,\infty)\)，则在白底上 \(Q\Rightarrow N(0,1)\)，在真实信号下甚至有

\[
 E\!\left\|\mathcal L(Q\mid\text{整个真实轨迹})-N(d,1)\right\|_{\rm TV}
                         \longrightarrow0 .                             \tag{14}
\]

条件于信号旋转仪器噪声坐标，把非中心参数置于第一轴。其余 \(N-1\) 轴给中心化卡方除以 \(\sqrt{2N}\)，该密度由 Stirling 公式和密度收敛定理在 TV 上趋于标准正态。它是单峰密度，峰高一致有界，因此平移 \(u\) 的 TV 代价至多 \(C|u|\)。第一轴在确定平移 \(\lambda/\sqrt{2N}\) 外的波动独立于其余轴，其条件绝对一阶矩至多 \(C(1+\sqrt\lambda)/\sqrt N=o_{\mathbb P}(1)\)。这证明 (14)。尤其 \(z\asymp\sqrt T/(\sqrt{v_LU}\,\eta_L^2)=o(\sqrt T)\) 时已有非平凡的可校准检测优势。此时这个标量的任何读法和任何先验轨迹标记的联合律，均趋近于标记原律与上述平移正态的乘积。故本检验读出的确定方差位移本身不解释有界四阶矩的随机标记。[双读的标记比较](overlap-weak-data.md)

## 自适应读取的起码数量

即使完整资料满足 (10)，只读少量时空坐标的接收器仍会失去所有原标记。允许在整条资料记录完毕后，读第一枚任意单位实滤波器 \(f_1\)，再按照已有答复选 \(f_j=f_j(Z_1,\ldots,Z_{j-1})\)，读 \(Z_j=\int f_j\,dY\)。可另用独立随机种子。各步将新方向对已有方向正交化，原方向平行于已知空间的分量已经可重建。令 \(\mu\) 表示整条真实信号和附加物理标记的原联合律，\(\gamma_k\) 为 \(k\) 维标准正态。以 \(\mathcal K\) 的特征值降序排列，有

\[
 \begin{aligned}
 {\rm KL}\big(\mu\otimes\gamma_k\,\Vert\,
                 \mathcal L(\text{物理路径及标记},Z_1,\ldots,Z_k)\big)
 &\le\frac{s}{2T}\sum_{j=1}^k\lambda_j(\mathcal K)\\
 &\le\frac12\min\{ksB_R,\ z\sqrt{k b_I(T)}\}.
 \end{aligned}                                                          \tag{15}
\]

给定物理路径及已有答复，新的正交噪声坐标仍是标准正态，其均值平移 \(\sqrt{s/T}\langle f_j,S\rangle\)。这可先对按可数简单函数选方向的规则逐步对剩余正交高斯空间分解，一般正交规则按同一高斯条件核成立。在反向 KL 的参考侧，前面的答复全为独立白噪声，故它们选择的每个 \(f_j\) 与真实 \(S\) 独立。链式熵恰好求和 \((s/2T)E_{\gamma_k}\sum_j\langle f_j,\mathcal K f_j\rangle\)。对每串答复应用正交族的特征值变分原理，再用 (7) 前的两个谱界，即得 (15)。随机规则可先给出独立种子再积分。

因此在 (10) 的同一串尺度上，凡 \(k=o(R^{1/2-a})\)，所有自适应答复连同原样本联合趋近于先验乘白底于 TV。此处只用了 \(B_R\le CR\)。如有全尺度 \(G(x)\le C_p(1+|x|)^{-p}\)，则 \(k=o(R^{2p-3/2-a})\) 也足够。结论容许对答复作任意非线性运算。式 (13) 给出的检测器在同一尺度读取 \(N\asymp R^{3/2}(\log R)^2\) 个正交坐标。

## 原磁化乘积的线性时间读数

取归一化的非负紧支体探针 \(Y=\sum_j a_j\sigma_j(0)\)，\(EY^2=1\)，目标为两份初始磁化的实际乘积 \(M=Y^1Y^2\)。连续钟在时刻零按原后验补抽硬自旋，在给定连续初态后独立于未来驱动。令 \(A_i(v)=E[Y X_i(v)]=\sum_j a_j C_v(i-j)\)。在时空 \(L^2\) 中写 \(h(i,v)=A_i(v)^2\)。对整个仪器路径的任意确定线性函数作均方回归，记最优可解释方差为 \(V_{\rm lin}\)。有精确式

\[
 V_{\rm lin}=\frac{s}{T}
      \left\langle h,(I+(s/T)\mathcal K)^{-1}h\right\rangle .            \tag{16}
\]

这是由于仪器的协方差是 \(I+(s/T)\mathcal K\)，而与目标的协方差向量恰为 \(\sqrt{s/T}\,h\)。翻转一层连同全部仪器噪声将 \((M,Y_{\rm data})\) 变成 \((-M,-Y_{\rm data})\)。全路径总次数至多二的任意多项式读数在这个目标上的最优可解释方差因而亦恰为 (16)。

取 \(\chi_R=\sum_{|x|_\infty\le R}G(x)\)、\(J_R=\chi_R^2/R^3\)。对每个物理时间，\(0\le A_i(v)\le (Ga)_i\le C\sqrt{\chi_R/R^3}\)，所以 \(V_{\rm lin}\le C\min(1,sJ_R)\)。这里探针在一处固定内窗为正，归一系数为 \(O((R^3\chi_R)^{-1/2})\)。固定倍半径的 \(\chi\) 相互可比，可用大立方磁化的方差上盖 \(cR^3\chi_{CR}\)，再以有限枚小立方的 \(L^2\) 范数上盖大立方范数得到。特别在 (10) 中，原磁化乘积对任何全时空二次以下读数的可解释方差至多 \(C R^{a-1/2}\to0\)。

反过来，在 \(R\) 本身为严格记录、磁化探针与仪器一处固定内窗 \(Q\) 相距 \(\asymp R\) 且有原两点下界时，存在固定 \(c,c_0,C>0\)，使

\[
 c\min(1,sJ_R)\ \le V_{\rm lin}\le C\min(1,sJ_R),
                    \qquad 0<T\le c_0R^2 .                              \tag{17}
\]

在 \(v=0\) 用支撑于 \(Q\) 的另一枚非负归一磁源与 \(Y\) 配对，静态下界给正常数。真实可逆半群的分窗传播界，将其在 \(v\le c_0R^2\) 的损失上盖为 \(R^{O(1)}e^{-cR}+C e^{-cR^2/(1+v)}\)，其中两端 \(L^2\) 范数均有界。对连续过程应用于后验磁化，源与窗相离保证起始配对和硬自旋相同。故 \(\sum_{i\in Q}A_i(v)\ge c\sqrt{R^3\chi_R}\)，Hölder 给 \(\sum_{i\in Q}A_i(v)^4\ge cJ_R\)。严格记录的 \(B_R\le C J_R\) 使 (16) 中的逆算子下界为 \((1+CsJ_R)^{-1}I\)，代入即得 (17)。这个阈值适用于原随机磁化乘积，包含真物理弛豫前的整段连续资料。[分开磁源在真实时钟上的保持量 (4)、(16)](overlap-posterior-clock.md) · [单层可逆传播的证明](low-frequency-response.md)

全路径非线性预测原磁化乘积的确切门槛，以及原场四阶缺口的固定正下界，仍待确定。
