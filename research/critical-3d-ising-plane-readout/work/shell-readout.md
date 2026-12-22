# 同宽逆对数增益与原格轴二点比的分布

取 $p_*=3/2$。固定正半空间内的一枚非零非负光滑乘积窗，按本身方差归一为 $X_R$。记其整面非线性残差方差为 $\delta_R$，单窗四阶缺口为 $d_R=3-E X_R^4$。从镜像磁窗加独立噪声预测 $X_R$，两档噪声标准差为 $2,3$，记两者较大的非线性增益为 $G_*(R)$。

以下给出一个用原临界两点函数就能检验的充分条件。写 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，对实宽 $r\ge1$ 置
\[
 B(r)=1+\int_1^r s^2 q(\lfloor s\rfloor)^2\,ds .
\]
在 $1\le r\le L$ 按概率 $d\log B(r)/\log B(L)$ 抽宽。若存在趋于无穷的截止，使 $2q(\lfloor 2r\rfloor)/q(\lfloor r\rfloor)$ 的分布未趋于 $[0,1]$ 上密度 $2z\,dz$，则有同一列整数宽度和固定的 $\eta\in\{2,3\}$ 使
\[
             \delta_R\ge c_1>0,\qquad G_\eta(R)\ge c_2/(\log R)^2.       \tag{1}
\]
例如只需这个有界磁比值的加权均值不趋于 $2/3$。若 $q(2n)/q(n)$ 在全尾有统一的正下界，也足以推出 (1)：失败时的极限律在任意靠近零的正区间都有质量。实宽取整使偶数半径至多移动一格，由下文轴参照的相对误差和单步比趋一可忽略。这两项都是关于原格的条件。

若 (1) 失败，则在上述**原轴向平方和的权重**下，有更细的极限。对任意有限组固定 $a>0$，
\[
 \left(\frac{q(\lfloor ar\rfloor)}{q(\lfloor r\rfloor)}\right)_a
   \ \Longrightarrow\ \left(a^{-1}e^{-(a-1)M}\right)_a,\qquad
       \Pr(M>x)=e^{-2x}\quad(x\ge0).                                    \tag{2}
\]
同一抽宽下，$\delta_{\lfloor r\rfloor}\to0$ 而 $(\log r)^2G_*(\lfloor r\rfloor)\to\infty$，二者都是依概率收敛。归一协方差谱的极限分布集中在单一正质量的传播子上，质量的分布即 (2)。每个固定质量均能由一列实际原格场取得，同列全部混合矩收敛。这里的随机质量描述抽取**尺度**的结果；各个场子极限各自是确定质量的自由场。

## 原模型输入与权重

写 $R=e^y,\ t=R^{-2}$。采用同格参照 $F$，其格 Laplacian 主符号为 $|\xi|^2$；置 $p=1/F$，定义
\[
 u(y)=F(t)/R^{3/2},\quad e=tp'(t)/p(t),\quad K=-t^2p''(t)/p(t),
 \quad Q(y)=B(e^y),\quad v=u^2/Q,\quad w=yv,\quad
 z_R=R^3 q(\lfloor R\rfloor)/F(t).
\]
$z_R$ 一致有界。MMS、壳求和及固定倍径比较给 $Q(y)\asymp\sum_{|x|_\infty\le R}G(x)^2$。具体地，上界方向逐壳用轴值；反向在 $r/8\le |x|_\infty\le r/4$ 取 $G(x)\ge q(r)$ 再按二幂求和。原临界平方泡的下界给 $Q(y)/y\to\infty$。原窗反泡式及 $F(t)\asymp\chi_R$ 给 $d_{\lfloor R\rfloor}\gtrsim v$。这些比较也给 $z_R\lesssim1$，由 $R^3q(\lfloor R\rfloor)\lesssim\chi_{\lfloor R\rfloor}$ 即可。[原模型反泡式 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [平方泡的增长](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

以下假设 (1) 失败。[同宽估计的末节](aligned-scale.md)给 $d_R\to0$，否则同一实际子列的残差与增益都有正常数下界。正磁窗检测及场紧性因而保证所有场子极限均高斯。于是 $v\to0$。每个固定 $a>0$ 都有
\[
        \sup_{y\ge Y,\ w(y)\ge a}K(y)\longrightarrow0.                   \tag{3}
\]
否则取一列 $K\ge k>0$、$yv\ge a$，曲率给 $\delta_{\lfloor R\rfloor}\ge c_k$，镜像三次观测给 $\sqrt{G_*}\gtrsim c_R d_R$，其中 $c_R=E[X_R\theta X_R]\ge\delta_R$，这就实现 (1)。实宽取整损失 $o(1)$ 的曲率，$d$ 的上式直接对应取整宽度。[原谱曲率与整数宽](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-spectral-turn.md) · [两档镜像下界](mirror-regression.md)

## 辅助抽宽下的谱斜率

在 $1\le y\le Y$ 先按 $v(y)dy/I(Y)$ 抽宽，$I(Y)=\int_1^Y v$。由于 $(\log Q)'=v z_R^2$，有 $I(Y)\gtrsim\log Q(Y)\gtrsim\log Y$。对每个 $k>0$，在 $K\ge k$ 的晚宽由 (3) 有 $v=o(1/y)$，故该集合所占权重趋零。用 $0\le K\le1/2$ 得加权均值 $\langle K\rangle\to0$。

归一逆谱 $P_R(s)=p(ts)/p(t)$ 具有紧的 Bernstein 概率表示，$0\le e\le1$，$e'=2[K-e(1-e)]$。对 $v f(e)$ 关于 $y$ 积分其导数，用
\[
   v'/v=4e-3-vz_R^2 .
\]
端点对 $I(Y)$ 的贡献趋零，因为 $v$ 有界，而 $v z_R^2=o(1)$。于是任一斜率极限律满足
\[
     \int [-2e(1-e)f'(e)+(4e-3)f(e)]\,d\mu(e)=0 .
\]
取 $f(e)=e^n$，矩递推为 $(2n+4)\int e^{n+1}=(2n+3)\int e^n$。紧区间上的矩确定概率，故 $e\Rightarrow\mathrm{Beta}(3/2,1/2)$。在任一 $e\to e_0$、$K\to0$ 的宽列，Bernstein 测度中的 $2\int z(1-z)=K$ 迫使其极限只支撑在 $0,1$，其一阶矩为 $e_0$。于是 $P_R(s)\to1-e_0+e_0s$。对 $0<e_0<1$，归一传播子是 $(1+m^2)/(s+m^2)$，$m^2=(1-e_0)/e_0$。在辅助抽宽下，$m$ 的概率密度因此为 $4/[\pi(1+m^2)^2]$。

## 换回原轴二点

同格参照使上面的谱极限直接控制任一跳过原点的轴值。更具体地，以 $m=R\sqrt\tau$ 推送原 Stieltjes 权 $\nu_0(d\tau)/[(t+\tau)F(t)]$ 得紧化半轴上的概率 $\pi_R$。则
\[
 \frac{F(ts)}{F(t)}=\int\frac{1+m^2}{s+m^2}\,d\pi_R(m),\qquad
 \frac{R^3q(\lfloor aR\rfloor)}{F(t)}
   =\frac1{4\pi a}\int(1+m^2)e^{-am}\,d\pi_R(m)+o(1).
\]
第二式由原格轴值与连续 Yukawa 核的绝对误差 $O_\epsilon(R^{-2+\epsilon})$，以及 $F(t)=R^{3/2+o(1)}$ 给出。取整将 $a$ 改动 $O(R^{-1})$，对任意固定 $a>0$ 核在紧化半轴上一致连续。单质量传播子由 Stieltjes 唯一性确定为 $\pi=\delta_m$。$e=0,1$ 在辅助极限中均无原子。[同格参照及逐点误差 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

实际抽宽与辅助抽宽的密度比正比于 $z_R^2$。取 $a=1$，有界权重 $z_R^2$ 在联合极限中趋向 $[(1+m^2)e^{-m}/(4\pi)]^2$。将它乘入辅助的质量密度再归一，恰得 $2e^{-2m}dm$。对一般 $a$ 再除以 $a=1$ 的结果，即是 (2)。用原窗方差归一只是再除以单质量协方差在同一固定窗上的正值。紧性、协方差识别以及所有子极限均高斯，将这些谱的选择传给实际场律与全部混合矩。

## 磁比值均值的固定门槛

在所有四阶缺口趋零的分支，$2/3$ 本身还是原格加权均值的渐近下界。令 $L(r)=\int e^{-r\sqrt\tau}d\nu_0(\tau)$。原参照的逐点相对误差给 $4\pi r q(\lfloor r\rfloor)/L(r)\to1$。取整在此也只花 $o(1)$ 的相对误差：$-(\log L)'$ 为递减的倾斜质量均值，其极限是质量支撑的下端点零（否则轴值将与临界幂下盖冲突）。固定倍径 $a>1$ 时有
\[
 L(r)L(ar)\ge L((1+a)r/2)^2 .
\]
这是同一正质量测度的 Cauchy–Schwarz。以 $dr/B(r)$ 积分，$B(br)/B(r)\to1$ 对每个固定 $b>0$ 成立，因为 $(\log Q)'\to0$。换元 $s=(1+a)r/2$ 后，积分端点多出的固定倍率区间至多贡献 $o(1)$ 的 $\log B$ 增量。用 $dB(r)=(1+o(1))L(r)^2dr/(4\pi)^2$ 即得
\[
 \liminf_{L_0\to\infty} E_{d\log B/\log B(L_0)}
         \left[\frac{a q(\lfloor ar\rfloor)}{q(\lfloor r\rfloor)}\right]
              \ge \frac{2}{1+a}.
\]
两边之差正是上述 Cauchy–Schwarz 差额经 $dr/B(r)$ 积分、再除以 $(4\pi)^2\log B(L_0)$，误差为 $o(1)$。取 $a=2$ 后，(1) 失败将强制这项非负的质量谱方差在原磁权重下消失。若它沿某批截止保有正份额，(1) 就成立。

## 这些宽上的增益与残差

实际及辅助两种抽宽下均有 $w\to\infty$ 于概率。为证，先在 $[1,Y]$ 取另一概率 $dy/(y\log Y)$。归一谱 $A_R(s)=F(ts)/F(t)$ 的紧状态空间上，连同取值于 $[0,\infty]$ 的 $w$ 记录联合律。任一极限对下列一步映射不变：
\[
    (A,w)\longmapsto
    \left(\frac{A(e^{-2}s)}{A(e^{-2})},
                      w\,e^{-3}A(e^{-2})^2\right).
\]
这是 $y\mapsto y+1$：对数平均平移的总变差趋零，且 $Q(y+1)/Q(y)\to1$，因为 $(\log Q)'\to0$。映射中的正乘数一致上下有界，故它在紧化端点也连续。若 $0<w<\infty$，(3) 使极限谱的逆为仿射函数。在纯白谱上迭代后 $w\to0$，在纯 Coulomb 谱上 $w\to\infty$；在任一正质量谱上第 $n$ 步的 $w$ 为 $w e^{-3n} A(e^{-2n})^2\to0$。故这些有限正 $w$ 的状态均不反复回到自身的邻域。有限不变测度的几乎处处常返性说明，任一这样的极限律只在 $w=0,\infty$ 两端取质量。特别对 $0<a<M<\infty$，
\[
    \int_{a\le w\le M}\frac{dy}{y}=o(\log Y)\qquad(1\le y\le Y).
\]
在 $w\le a$ 上 $v\le a/y$，在 $a\le w\le M$ 上 $v\le M/y$。除以 $I(Y)\gtrsim\log Y$ 后令 $a\downarrow0$，得到辅助律的断言。实际律由有界重加权得到同一断言。

现在 $d_{\lfloor R\rfloor} y\gtrsim w$，而 $u^2=wQ(y)/y$ 也依概率趋于无穷。质量落在固定的紧区间 $[m_1,m_2]\subset(0,\infty)$ 并且谱趋近对应单极点时，镜像协方差 $c_R$ 具有统一正下界，因为两只正窗在每个这样的 Yukawa 核上严格正相关。因此 $y^2G_*\to\infty$ 依概率成立，先用紧区间捕获任意接近一的概率。若在 $w\ge1$ 的任一无界子列上 $\delta_R$ 有正常数下界，就由 $c_R\ge\delta_R$ 及两档下界实现 (1)，故这里残差确实趋零。在 (2) 中 $m$ 的每个正开区间都有正概率，可依次收紧区间取得任一给定质量的实际场子列。

## 每次强峰的质量与前后两段原宽

为使峰顶可直接微分，本节改用光滑分母 $A(y)=1+\int_0^y u(s)^2ds$，记 $v=u^2/A,\ w=yv$。它与正文的 $Q(y)$ 一致可比。正文已有 $Q\lesssim A$，由 $R^3q(R)\lesssim\chi_R$ 得到。反向，若 $a_j=2^{3j/2}q(2^j)$，MMS 按壳给 $u(j\log2)\le C\sum_{i=0}^j2^{-3(j-i)/2}a_i+C2^{-3j/2}$（壳内可前移一个固定指标）。截断卷积的 $\ell^2$ 范数上界及 $|(\log u)'|\le3/2$ 给 $A\lesssim Q$。因此正文的 $d\gtrsim v$、(3) 以及在辅助抽宽下 $w\to\infty$ 都能用于本节的 $v,w$。假设同一列上 $\delta_R\ge\delta>0$ 和 $\max(G_2,G_3)\gtrsim(\log R)^{-2}$ 的结论失败。本节使用上面的结论：$d_R\to0$，$v(y)\to0$，每个固定 $a>0$ 上 $\sup_{y\ge Y,\,w(y)\ge a}K(y)\to0$，且按 $v\,dy$ 取样时 $w$ 依概率趋于无穷。所以 $\limsup w=\infty$。又 $\liminf w=0$，否则所有晚宽都有 $K\to0$，与每个晚幂窗中出现 $K\ge k$ 矛盾。

取 $\{w>1\}$ 中趋于无穷的一列有界区间 $(l_n,b_n)$，其上最大值 $P_n=w(y_n)\to\infty$。写 $R_n=\lfloor e^{y_n}\rfloor$。微分给
\[
  (\log w)'=4e-3-v+1/y,\qquad e'=2[K-e(1-e)] .
\]
在内最大点，$e(y_n)=(3+v(y_n)-1/y_n)/4\to3/4$。同点 $K\to0$，故对每个固定 $s>0$，归一逆谱满足
\[
 p(sR_n^{-2})/p(R_n^{-2})\longrightarrow (1+3s)/4.
\]
这里用了归一 Bernstein 测度表示：$K\to0$ 迫使测度只保留两个端点，而线性项端点的权正是 $\lim e$。所有场切线均高斯，于是这些宽的实际磁场，在参照频率 $|\xi|^2$ 约定下收敛到质量 $1/\sqrt3$ 的自由场；换真实参考窗方差只改变整体正因子。[参照到真实磁谱及其斜率](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-spectral-turn.md)

对固定 $\lambda>0$，因 $v\to0$，有 $A(y_n+\log\lambda)/A(y_n)\to1$，从而直接算出峰形
\[
 \frac{w(y_n+\log\lambda)}{P_n}
       \longrightarrow \frac{16\lambda}{(3+\lambda^2)^2}.
\]
在这些倍宽上，$d_{\lfloor\lambda R_n\rfloor}\log R_n\gtrsim_\lambda P_n$，镜像协方差趋于由质量 $\lambda/\sqrt3$ 的 Yukawa 核给出的正数。两档镜像读数因此满足 $\max(G_2,G_3)(\log R_n)^2\gtrsim_\lambda P_n^2\to\infty$，而 $\delta_{\lfloor\lambda R_n\rfloor}\to0$。这里 $d\gtrsim v$ 及取整前后的比较用[原格同宽估计 (3)](aligned-scale.md)；$\log v$ 一致 Lipschitz，取整对有限倍宽的比值无影响。

这段峰区还包含可以用 $P_n$ 定位的两种极限：
\[
 y_n-l_n=(1+o(1))\log P_n,\qquad
 b_n-y_n=(1/3+o(1))\log P_n .
\]
确实，对固定小 $\epsilon>0$，在整个区间内，只要 $e\in[\epsilon,1-\epsilon]$，便有 $e'\le-\epsilon(1-\epsilon)$。通过这段带至多一次，时间 $O_\epsilon(1)$，中途含最大点。由于 $|(\log w)'|$ 一致有界而峰两侧均需改变 $\log P_n\to\infty$，上升端到峰和峰到下降端的距离均趋无穷。因此除峰旁 $O_\epsilon(1)$ 的一段外，峰左 $e\ge1-\epsilon$，峰右 $e\le\epsilon$。分别积分 $(\log w)'=1+O(\epsilon)+o(1)$ 和 $-3+O(\epsilon)+o(1)$，再令 $\epsilon\downarrow0$ 即得两式。

具体地，预先给定 $0<a<1$ 与 $0<b<1/3$。在 $\lfloor R_n/P_n^a\rfloor$，$e\to1$，原磁场趋于无质量 GFF；在 $\lfloor R_nP_n^b\rfloor$，$e\to0$，原磁场趋于白噪声。两列均处在 $w>1$ 的区间，$\chi_R/R^{3/2}\to\infty$，因为 $u^2=w A(y)/y$ 且 $A(y)/y\to\infty$。同理在整段区间 $\delta_{\lfloor e^y\rfloor}$ 一致趋零：否则取残差有正下界的宽，$d\gtrsim1/y$ 和两档镜像下界正给被否定的同宽结论。这里的坐标伸缩在真实原格上进行；两端点的谱给出全部固定混合矩的高斯场极限。

## 单质量宽上的真实平面迹

仍在同宽结论失败的情形。取任一列已得到 $\delta_R\to0$、参照归一体谱趋于 $(1+m^2)/(|\xi|^2+m^2)$ 的宽度，$0<m<\infty$。在这些宽上，真实格点平面迹与体场联合收敛到同一质量 $m$ 的高斯自由场的平面迹，保留固定光滑紧支测试的混合矩。特别是对每个固定 $s>0$，
\[
 \frac{\sum_{x'\in\mathbb Z^2:\, |x'|_2\le sR}G(x',0)}
      {R^2q(R)}
     \longrightarrow 2\pi\,\frac{e^m(1-e^{-ms})}{m}.                 \tag{T}
\]
这是在**一张格点平面**计数，涉及从一格到宏观半径的全部切向距离。

写 $F_R=F(R^{-2})$，使用[整面投影的 Fourier 公式 (3)–(4)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)的等时谱 $b_R(k)=R\widehat G_\Pi(k/R)/F_R$、体面互谱 $u_R(k)$ 和两体窗反射谱 $v_R(k)$，这里的 $v_R(k)$ 是该投影公式中的记号。在正切向象限的任意紧矩形上，$u_R,v_R$ 几乎处处趋于相应单质量的 $u_m,v_m$，且 $\liminf b_R(k)\ge B_m(k)=(1+m^2)/(2\sqrt{|k|^2+m^2})$。单质量给 $v_m=u_m^2/B_m$ 且 $u_m>0$。原投影差 $v_R-u_R^2/b_R$ 非负，其与横向测试 Fourier 模平方的积分趋零。该 Fourier 变换是非零实解析函数，零集为零测。因此在每一矩形，先沿任一子列再抽使差几乎处处趋零的子列，便得 $b_R\to B_m$ 依测度收敛。各 $b_R$ 对正象限每个坐标递减，连续极限可用稍大矩形上的单调网格夹逼，得内矩形上一致收敛。

取非负非零的光滑频窗 $J$，支撑在上述矩形及其中心反射内，$J(k)=J(-k)$。令 $j=\mathcal F^{-1}J$，则 $j(0)>0$。由 Fourier 配对，
\[
  \frac R{F_R}\sum_{x'\in\mathbb Z^2}G(x',0)j(x'/R)
  \longrightarrow\int_{\mathbb R^2}j(z)C_m(z,0)\,dz ,
\]
其中 $C_m(x)=(1+m^2)e^{-m|x|}/(4\pi |x|)$。三维原两点的穿孔紧集收敛给 $R^3G(\lfloor Rz\rfloor,0)/F_R\to C_m(z,0)$（用方差归一的同列格点二点收敛，亦可由格梯度和弱极限得到）。在 $|x'|\ge R$，MMS 单调性和 $\chi_R\asymp F_R$ 给 $R^3G(x',0)/F_R\le C$，故 $j$ 的快降控制其远尾。由上式减去 $|x'|>\epsilon R$ 的部分，余下极限是 $\int_{|z|\le\epsilon}j(z)C_m(z,0)\,dz=O_m(\epsilon)$。在原点邻域 $j\ge c>0$，所以等时协方差在原点的可能接触质量为零。这就给 (T)，其分母用的是 $R^3q(R)/F_R\to C_m(e_1)$。

对固定切向源 $g\in C_c^\infty(\mathbb R^2)$，平面磁化的原系数是 $R\,g(x'/R)/(R^3F_R)^{1/2}$。刚才的真实等时测度收敛给其方差及两枚此类窗的协方差收敛。为了在同一列传递场律，可将平面窗用距平面 $[\epsilon,2\epsilon]$ 的光滑归一层平均代替。固定 $\epsilon>0$ 时，互协方差由有正物理间距的二点收敛得到，平滑层自身属于原三维体窗；令 $\epsilon\downarrow0$，Yukawa 核的等时奇性 $O(|x'|^{-1})$ 在二维局部可积，故两者的均方误差依次趋零。这给与任意固定体窗的联合分布收敛。以正紧支光滑函数覆盖各切向测试的系数绝对值，(T) 给该包络的统一二阶矩；磁窗的 Wick 上盖遂保证每个固定混合矩均可传递。[同列体窗和矩收敛](../input/foundation.md)

原模型是否满足 (1) 仍待判定；即使得到 (1)，证明非高斯子列仍需把镜像增益提高到正常数。
