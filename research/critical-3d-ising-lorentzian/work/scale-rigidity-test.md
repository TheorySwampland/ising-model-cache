# 一个高斯化缓于任何幂次的三维正谱场

在同一个固定的三维格场中，多变量 Lee–Yang 性质、三个坐标方向的反射正性、同一哈密顿量的实时间演化以及 $G(x)\asymp(1+|x|)^{-3/2}$ 可以同时成立，而原方差归一化的全部标度极限均为高斯。这个场的一枚固定混合四点缺口在所有大整数 $R$ 至少为 $c[\log(2+R)]^{-8}$。对四个互异横向圆盘组成的 Wick 减除加权延迟交换子，有

$$
 c[\log(2+R)]^{-19}\le {\cal D}_R,\qquad {\cal D}_R\longrightarrow0 .
 \tag{1}
$$

因而从这些性质推出“若标度极限全高斯，则实际归一化四点缺口以某个正幂下降”的论证会在 (1) 失效。以下观察场是四维最近邻临界系统的正线性投影，单点变量可取连续值。原题的三维最近邻二值自旋具有额外的局部 Gibbs 结构。

## 一个固定模型及其可见协方差

取 $z=(x,n)\in\mathbb Z^3\times\mathbb Z$，在同一个乘积概率空间放置精确临界零场四维最近邻 Ising 无限自由态 $\sigma_z$，及独立的四维无质量格 Gaussian free field $\phi_z$，后者协方差为简单随机游走的格林函数。令

$$
 Y_{x,n}=\sigma_{x,n}+\phi_{x,n},\qquad
 w(n)=(1+|n|)^{-3/4},\qquad X_x=\sum_{n\in\mathbb Z}w(n)Y_{x,n}.
 \tag{2}
$$

$G_Y(z)\asymp(1+|z|)^{-2}$，上界来自两份四维红外界，下界仅需高斯分量。由于 $w\in\ell^2$，$k\mapsto G_Y(0,k)$ 可和，(2) 的尾方差由 Young 不等式趋零。Ising 正权重和满足次高斯矩界，Gaussian 分量亦然，故各有限阶矩都可取此极限。两场沿任一可见轴均具反射正性，乘积极限与 (2) 的截断保留它们。转移可直接取两份原转移的张量积，时间切片上的 (2) 仅使用同一时刻的隐藏空间坐标。在这个固定 Hilbert 空间上，$D_R=RH$、$D_{2R}=2D_R$ 精确成立。可见场平移不变且具有完整立方对称。[四维 Ising 红外界、正转移及局部梯度估计](https://arxiv.org/html/1912.07973v4#S5) · [格林函数的四维渐近](https://www.cambridge.org/core/books/abs/random-walk-a-modern-introduction/greens-function/6745F44829BAD0D3C0E10F5D1C3157DB)

给可见格点施加有限多个实部严格正的复磁场。每个隐藏坐标的源仍有非负实部。在有限截断上，Ising 因子由多变量 Lee–Yang 定理无零，未施场的位置可由统一正实场趋零和 Hurwitz 定理得到。Gaussian 因子是二次型的指数。有限体积和隐藏坐标截断的矩母函数在紧参数集上一致收敛，来自正系数包络的次高斯界和尾部 $L^2$ 收敛。正实源上的极限严格正，Hurwitz 定理遂给 $X$ 同一多变量无零性质。四阶累积量只来自 $\sigma$，故对任意非负实际源有 $-U_4^X\ge0$。[多源 Lee–Yang 与四点混合响应](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

一维卷积 $c_w(k)=\sum_n w(n)w(n+k)\asymp(1+|k|)^{-1/2}$，可将求和按距 $0,-k$ 是否小于 $|k|/2$ 分割，另在长度与 $|k|$ 同阶的区间上取下界。于是

$$
 G_X(x)=\sum_k c_w(k)G_Y(x,k)\asymp (1+|x|)^{-3/2}.
 \tag{3}
$$

在任意可见轴上还有 $|G_X(x+e)-G_X(x)|\le C(1+|x|)^{-5/2}$。Ising 部分用四维加性梯度 $C(1+|(x,k)|)^{-3}$，Gaussian 部分用最近邻格林函数的差分界，再对 $k$ 作同一求和。对题面形式的任一固定非零非负三维方差探针，(3) 给 $b_R^X\asymp R^{-9/4}$。

## 全部标度极限的高斯性

先用 $R^{-9/4}$ 归一化。给定固定紧支撑光滑形状 $f$，(2) 中 $|n|\le2\varepsilon R$ 的部分对 $R^{-9/4}\sum_x f(x/R)X_x$ 的方差至多 $C_f(\varepsilon+1/R)^{1/2}$。确实，两枚空间端点求和的协方差至多 $C_f R^4$，在三维将 $(1+|x-y|)^{-2}$ 求和即可。小段中两份 $w$ 的总质量乘积至多 $C(1+\varepsilon R)^{1/2}$。对 $|n|>MR$ 用 $\|w\mathbf1_{|n|>MR}\|_2^2\le C(MR)^{-1/2}$ 和 $\sum_kG_Y(x-y,k)\le C/(1+|x-y|)$，故该尾方差至多 $C_f M^{-1/2}$。正包络也控制有符号 $f$，光滑截断有相同界。

在 $\varepsilon R\le|n|\le2MR$ 加固定放缩光滑截断后，$R^{3/4}w(n)$ 可由 $|n/R|^{-3/4}$ 一致逼近，误差为 $O_{\varepsilon,M}(R^{-1})$。剩下的是四维固定光滑时空测试乘 $R^{-3}$ 的体磁化。四维临界 Ising 的每个方差归一化标度极限均为高斯，且四维盒方差至多 $CR^6$，故使用 $R^{-3}$ 也只有高斯子极限，允许协方差矩阵退化。独立的四维 Gaussian 分量保留高斯性。对有限组测试同时作截断，用两端统一方差界依次令 $R\to\infty$、$\varepsilon\downarrow0$、$M\uparrow\infty$，由特征函数和协方差矩阵的紧性得原场全部子极限为高斯。最后 $b_R^X R^{9/4}$ 上下有界，可沿任意相关子列再取收敛子列。场的紧性由 (3) 的方差半范数界给出，Ising 与 Gaussian 的次高斯预算保证固定阶混合矩一起传递。[Aizenman–Duminil-Copin，定理 1.2](https://arxiv.org/html/1912.07973v4#S1.SS2)

## 一个混合四点缺口

先在四维取未归一化的两枚非负光滑体磁化 $F,G$，形状支撑各含一个正区域、彼此相距固定倍数的 $R$。选一个四维盒，使 $F$ 有固定倍数 $R$ 的面余量、$G$ 在外。四维临界点态下界 $G_4(z)\ge c/(|z|^2\log(2+|z|))$ 和加号边界磁化 $m_R^+\le C[\log(2+R)]^{5/2}/R$ 给

$$
 \langle FG\rangle\ge cR^6/\log(2+R),\qquad
 \langle F\rangle_{\mathrm{box},+}\le C R^3[\log(2+R)]^{5/2}.
$$

内外两源的 Lee–Yang 边界不等式 $-\kappa(F,G,G,G)\ge 3\langle FG\rangle^3/(2\langle F\rangle_{\mathrm{box},+}^2)$ 不依赖维数。因此四维未归一化混合缺口至少为 $cR^{12}[\log(2+R)]^{-8}$。在 (2) 的三维体测试中，选两枚分离形状并只保留 $R\le n_i\le2R$ 的四维内子形状，取可见方向间距足以放入上述分离盒。四点负核逐点非负，每个隐藏坐标至少给 $cR^{-3/4}$。乘 $(b_R^X)^4\gtrsim R^{-9}$ 和四枚权重，便得题首的对数八次下界。[混合边界估计 AV16](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md) · [Duminil-Copin–Panis，定理 1.4](https://arxiv.org/html/2404.05700v2#S1.SS2) · [van Engelenburg 等，定理 1.4](https://arxiv.org/html/2510.23423v2#S1.SS1)

## 四个不同横向圆盘的下界

在可见第三轴的 $0,R$ 两张欧氏时间层各取两枚两两分离的固定非负横向圆盘。每个隐藏端点只保留 $R\le n\le2R$ 的固定正子区间，暂时去掉隐藏权重和外部 $b_R^X R$。每个四维提升源有 $\asymp R^3$ 个点，任意两个不同源的端点相距 $\asymp R$。记 $l=\log(2+R)$。选一组红蓝配对，两条未归一磁腿 $C_j$ 均在 $[cR^4/l,CR^4]$。任一源的势 $F_i(v)$ 在全格至多 $CR$，由三维切片上 $(1+|z|)^{-2}$ 的壳和得到。

四维亚临界磁化率在温差 $t=\beta_c^{(4)}-\beta$ 满足 $\chi\le C t^{-1}\log(2+1/t)$。一种推导是将 $B_0=\sum_z G_\beta(z)^2$ 在 $\lceil\sqrt\chi\rceil$ 分壳。内区用红外界，外面一个因子用 $C/\chi$，得 $B_0\le C\log(2+\chi)$。再积分 Ising 微分不等式 $\partial_t(1/\chi)\ge c/(1+B_0)$ 即得该界。[Aizenman–Fernández，附录 (A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

在一份红源电流的原生奇边图中记带源分量为 $S$。对每一对固定红端点 $a,b$，取 $N=\lfloor c_0 R^2/l^2\rfloor$，$\tanh\beta(w)=e^{-w}\tanh\beta_c^{(4)}$，$w=1/N$。原奇边热衰减比较及 $|\xi|\le4|S|$ 给

$$
 \Pr_{ab}(|S|<N)\le e^4\frac{G_{\beta(w)}(a,b)}{G_{\beta_c^{(4)}}(a,b)}
 \le C N l^2/R^2\le1/4
$$

于足够小的固定 $c_0$。最后用四维 MMS 的 $G_{\beta(w)}(a,b)\le C\chi_{\beta(w)}/R^4$。令 $Q=\Lambda_{\lceil M R\sqrt l\rceil}\subset\mathbb Z^4$。红分量到达任意一张面的反射像费用至多 $C (MR\sqrt l)^{-2}/(R^{-2}/l)=C/M^2$。固定大 $M$ 后，事件 $E=\{|S|\ge N,\ S\subset Q\}$ 概率至少 $1/2$。这些费用对红端点均匀，亦适用按原磁腿取样的端点混合。[奇边数的逐记录热衰减](../../critical-3d-ising-non-gaussian-tangent/work/native-source-attenuation.md) · [红端点反射估计](separated-retarded-bound.md)

在 $E$ 上取电荷 $\mu=\mathbf1_S/|S|$，其余置零。用增广红电流作二访上界，以 $F_i\le CR$ 并除以 $C_{\mathrm{red}}$，得 $\Pr(v,w\in S)\le C l R^{-2}G_4(v-w)$，这里 $G_4$ 表示四维临界 Ising 二点。于是

$$
 \mathbb E\sum_{v,w}\mu(v)\mu(w)G_4(v-w)
 \le CN^{-2}lR^{-2}|Q|\sum_{z\in Q-Q}G_4(z)^2
 \le C R^{-2}l^8 .
$$

用了 $|Q|\le CR^4l^2$ 与红外界给出的平方核和 $\le Cl$。令 $K$ 是独立蓝色带源电流加一份无源电流后的真实源分量。在 $Q$ 内每枚蓝源的势至少为 $cR/l^2$，因为至其端点至多为 $O(R\sqrt l)$。蓝一访概率因此至少 $cR^{-2}l^{-4}$，蓝二访上界仍为 $C lR^{-2}G_4(v-w)$。对 $Z=\sum_v\mu(v)\mathbf1_{v\in K}$ 有

$$
 \mathbb EZ\ge cR^{-2}l^{-4},\qquad
 \mathbb EZ^2\le C R^{-4}l^9,\qquad
 \Pr(Z>0)\ge c l^{-17}.
$$

随机电流的单侧比较将该概率的一半交回未增广红蓝电流的完整并图接通。组合比较与一访、二访公式均适用于四维有限图，再按固定端点穷尽到无限自由态。具体地，给交点与到端点的路径先限制有限见证盒，取自由极限再扩见证盒。公式中的实际四点仍是四维原最近邻模型。[原单侧比较及两访公式](tetrahedron-contact.md) · [同一无限自由态的见证盒极限](critical-field-alternative.md)

两条磁腿、四枚隐藏权重和外部切片归一化合计至少

$$
 c(R^4/l)^2 R^{-3}(b_R^X R)^4\ge c l^{-2}.
$$

这给固定四个分离圆盘的负累积量以 (1) 的下界。两次使用点态四点负号分别是舍掉隐藏区间外的记录、从截取子盘回到原形状。

## 同一读数的实时间形式和极限

沿用[两对横向分离自旋的实时间读数](separated-retarded-bound.md)，把线性磁化换为 $X$，生成元取 (2) 的乘积转移，保持三维源的 $b_R^X$。两组中心化双块向量均在 $L^2$ 中，切片四阶矩由 (3) 在二维平面的可积性和正源次高斯界控制。它们的有符号交叉谱减去两种单腿谱卷积，得到有限实测度 $\nu_R$。它的 $e^{-E}$ 积分取负恰为刚证明的欧氏缺口。由于可见时间距 $TR$ 的磁腿统一至多 $CT^{-3/2}$，各中心化双块的长时自相关由 Lebowitz 跨时配对上盖为 $CT^{-3}$。谱 Cauchy–Schwarz 给 $|\nu_R|([0,e])\le C e^3$ 于 $0<e\le1$，尤其没有被真空减项漏下的零频原子。故同一正弦变换给

$$
 {\cal D}_R=\frac2\pi\int_0^\infty\frac{s}{1+s^2}
    \operatorname{Im}[W_R(s)-\operatorname{Wick}_R(s)]\,ds ,
$$

其中 $W_R(s)$ 是双块的完整有序实时间四点，积分使用光滑时间截断的极限。

最后核实 $\mathcal D_R\to0$。由 (3) 及梯度估计，把一枚二维切片探针移动 $k\le R$ 个时间格，其欧氏 $L^2$ 距离平方至多 $C(k/R)^{1/2}$。对横向位移 $r\le k$ 求二点绝对值，对 $k<r\le CR$ 求 $Ck(1+r)^{-5/2}$，最后乘 $(b_R^XR)^2 R^2$ 即得。切片各阶矩一致，四枚尖锐时间源可逐枚替换成任意固定小宽度的光滑三维时间层，四点误差随该宽度趋零。已证全部光滑三维场极限高斯，故该尖锐缺口趋零，也就证明了 (1) 的第二式。

## 原最近邻时间层确实多给一个常数级约束

取同一枚非负、非零的横向光滑形状 $a$，在可见欧氏时间 $-R,+R$ 置入 $A_-,A_+$，切片系数为 $b_R^X R$。记 $\mathcal C=\sigma(X_{u,0}:u\in\mathbb Z^2)$ 为整个可见时间零切片。在投影场 (2) 中，存在与 $R$ 无关的 $c_a>0$ 使

$$
 \mathbb E\operatorname{Cov}(A_-,A_+\mid\mathcal C)\ge c_a .
 \tag{4}
$$

对原三维最近邻 Ising 的对应切片与两磁化，左边在每个 $R$ **精确为零**。可以直接固定 $R$，再用条件 Gibbs 律耗尽。在有限大盒中给定平面自旋和盒外自旋，两侧因子化。固定平面而改变远处盒外自旋时，用单调耦合夹在远边界全正和全负之间。Ding–Song–Sun 不等式将任一固定内部自旋的差上盖于撤去共同平面钉扎后的零场边界差，后者至多为至远边界距离相应的 $2m_N^+$，由临界磁化连续性趋零。有限组自旋用单调耦合及并集界，同一误差对平面配置一致。两侧的条件期望因而各自只依赖完整平面，传至无限自由态仍因子化。四维临界 Ising 同理，Gaussian 的整层 Markov 性由最近邻精度算符直接得到。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) · [三维临界磁化连续性](https://arxiv.org/abs/1311.1937)

为证明 (4)，用 $\mathcal B$ 表示两份四维场的完整隐藏时间零层。给定 $\mathcal B$，正负两侧条件独立且互为反射，两份的条件均值之和记为 $M=M_\sigma+M_\phi$。故 (4) 左侧等于 $\mathbb E\operatorname{Var}(M\mid\mathcal C)$。若进一步揭示完整隐藏 Ising 层和投影后的 Gaussian 时间零层，所得信息包含 $\mathcal C$，因而平均剩余方差只能下降。由两份场独立，保留的量恰是 $M_\phi$ 给定其 Gaussian 投影层的条件方差。它可由线性正交投影精确求出。

记 $k\in[-\pi,\pi]^2$ 为可见横动量，$\theta\in[-\pi,\pi]$ 为隐藏动量。格 Gaussian 自由场沿时间作 Fourier 反演，给

$$
 \cosh E(k,\theta)=1+\sum_{i=1}^2(1-\cos k_i)+1-\cos\theta,\qquad
 d\rho_k(\theta)=\frac{|\widehat w(\theta)|^2}{2\sinh E(k,\theta)}\frac{d\theta}{2\pi}.
$$

格林函数的规范只改变共同常数。每个 $k$ 上，可见 Gaussian 切片只有一个线性观测方向。完整切片对未来 $A_+$ 的预测在同一 $\theta$ 方向乘 $e^{-RE(k,\theta)}$。因此保留的条件方差为

$$
 (b_R^X R)^2\int\!|\widehat a_R(k)|^2
 \left[\int e^{-2RE}d\rho_k-
 \frac{(\int e^{-RE}d\rho_k)^2}{\int d\rho_k}\right]\frac{d^2k}{(2\pi)^2},
 \qquad a_R(u)=a(u/R).
 \tag{5}
$$

由于联合场是 Gaussian，条件于该层所有投影值等同于投影到它们的闭线性张成。对 $0<|\theta|\le1$ 有 $\widehat w(\theta)\asymp |\theta|^{-1/4}$，在远离零处有界。具体地，用 Gamma 积分表示 $(1+|n|)^{-3/4}$ 后，$\widehat w$ 正比于 $\int_0^\infty t^{-1/4}e^{-t}\sinh t/(\cosh t-\cos\theta)\,dt$，小 $t$ 时分母与 $t^2+\theta^2$ 可比。固定足够小的 $0<d_1<d_2<1$，考虑 $d_1\le R|k|\le d_2$。这一区域 $\rho_k$ 总质量至多 $C R^{1/2}$，在 $1\le R\theta\le2$ 及 $6\le R\theta\le7$ 两段上分别至少 $cR^{1/2}$。两段上的 $e^{-RE}$ 取值有固定正间隔。方括号是总质量乘该函数的归一化方差，因而至少 $cR^{1/2}$。又因 $\widehat a(0)>0$，可把 $d_2$ 选到足够小，使 $|\widehat a_R(k)|\ge c R^2$ 于该环带，黎曼和在此一致。其面积为常数乘 $R^{-2}$，且 $(b_R^X R)^2\asymp R^{-5/2}$，故 (5) 下界为正常数，证明 (4)。

这给出一个具体的原模型缺口。若希望在标度极限使用时间零层的 Markov 性，可在原格取 $\mathcal C_R$ 为全切片，$\mathcal F_{R,N}\subset\mathcal C_R$ 为有限组宏观光滑平面磁化生成的信息。原格恒等式给

$$
 \mathbb E\operatorname{Cov}(A_-,A_+\mid\mathcal F_{R,N})
 =\|\mathbb E(A_+\mid\mathcal C_R)
       -\mathbb E(A_+\mid\mathcal F_{R,N})\|_2^2 .
$$

要把原格的零传给可见极限，须对越来越丰富的有限组证明右侧在大尺度上一致趋零，并控制对这些随机变量的条件预测向极限传递。若候选协方差另有 (5) 型的正记忆，这会与高斯的可见切片预测冲突。端点幂次本身尚未给原候选协方差这样一份谱展宽，也未给上述预测误差上界。另一条可独立支付原模型常数的输入，仍是同一三维格上两条真实磁腿在内区的相遇率。
