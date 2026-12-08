# 一层原自旋分辨盒外磁场的精度

取有界原磁压的临界格距，$D=[0,n)^3$、$L=n/r\ge1$、$V=L^3$，$t b_r$ 施在 $D$ 内，$s b_r$ 施在 $D$ 外，外场参数 $s$ 在固定正区间 $[a,b]$ 中变化。记 $Y=b_r\sum_D\sigma_x$。原格的一个共同统计量只读取盒内最外一层顶点 $\partial_{\rm in}D$：
$$
 T(\eta)=V^{-1}E_{s,t}[Y\mid\sigma_{\partial_{\rm in}D}=\eta].
$$
给定 $\eta$ 后盒内有确定的 Ising 核及固定内场 $t$，故这个函数无需知道未知的外场 $s$。记 $H=\max(t,b)$、$d=D_{r,n}(H)$，其中
$$
 D_{r,n}(H)=r^3b_r^2\sum_z C_{Hb_r}(z)
  \left[1-\prod_{j=1}^3(1-|z_j|/n)_+\right].
$$
只要 $d>0$，可用 $T$ 估计 $s$。当 $t>0$ 固定时，有
$$
 \sup_{a\le s\le b}P_{s,t}(|\widehat s-s|>x)
 \le 2\exp[-cV\min(d^2x^2,dx)],\qquad
 {\cal I}_{\partial_{\rm in}D}(s)\ge c V d^2 .                       \tag{1}
$$
当 $t=0$，相应概率上界为 $2e^{-cL d^2 x^2}$、信息下界为 $c L d^2$。此处信息指一份所读全边界自旋串关于外部强度 $s$ 的标量 Fisher 信息。对无限外场也可只取局部 Hellinger 距离的下斜率，或以有限自由图耗尽时的信息下极限表述。概率界直接对原无限律成立。

具体令 $q(s)=E_{s,t}T=V^{-1}E_{s,t}Y$。由[内外场矩形积分 (1)](field-pressure-selection.md)及 GHS，对所有 $s_1<s_2$ 有 $q(s_2)-q(s_1)\ge d(s_2-s_1)$。取 $T$ 在 $q([a,b])$ 上的最近值再用 $q^{-1}$。当 $t>0$，对 $D$ 内另一均匀场强度 $u$ 作 $|u|\le t/2$ 的插值，GHS 及恒正包络给 $b_r^2\sum_{x,z\in D} C_{s,t+u}(x,z)\le C V$：对每个 $x$ 把场按比例缩至零，保留内部的 $t b_r/2$ 场，行和乘此强度不超过 $m_x\le C/(r^3 b_r)$。二次积分得 $\log E_{s,t}e^{u(Y-EY)}\le C V u^2$。条件 Jensen 把同一界传到 $V(T-ET)$。优化 $u$ 即给 (1)。零内场使用 DSS 和零场滑动红外的 $CL^5$ 磁化方差上盖，沿任意实 $u$ 都可积分。Fisher 下界可由 $\operatorname{Var}T\le C/V$（零内场时 $\le C/L$）及真实均值斜率的 Cauchy–Schwarz 界得到。若要在无限体积直接微分，固定 $r,n$ 后该态是均匀严格正场态的一份有限实扰动，有限个局部 spin cylinder 概率关于 $s>0$ 解析；也可先在有限图用该图的跨界和证明再取下极限。

## 压差要求的真实观察尺度

若给定的有界联合记录有共同的零场尖点及严格压差，则在每个固定 $H>0$，存在常数 $d_H>0$ 使
$$
 N_r=\min\{n\ge1:D_{r,n}(H)<d_H\}
 \quad\text{满足}\quad N_r/r\longrightarrow\infty,\qquad
                              N_r\le C_H\chi_r .                       \tag{2}
$$
每个固定格距的正场磁化率可和，故首个 $n$ 有限；$D_{r,n}$ 随 $n$ 非增。由[共同尖点下每个正场的统一逃逸 (4)](pressure-escape.md)，在每个足够大的固定 $A$ 上，$\liminf_i D_{r_i,\lfloor Ar_i\rfloor}(H)\ge 2d_H$，给第一结论。[单面第一矩上盖 (1)](field-length.md)及 $1-\prod_j(1-|z_j|/n)_+\le |z|_1/n$ 给 $D_{r,n}(H)\le C_H\chi_r/n$，故有第二结论。

于是在原格上 $r\le n<N_r$ 的**全部**宽度，(1) 的 $d$ 均可换为 $d_H$。当 $n/r\to\infty$，正内场使用一份闭合格面即可把盒外磁场强度的均方根误差压到 $O(L^{-3/2})$；零内场也有 $O(L^{-1/2})$。所用响应曲线 $q(s)$ 由该模型、该盒及内场事先给定。取间隔 $(\log L)/L^{3/2}$ 的候选外场，按近邻解码，正内场上一层闭面可从约 $L^{3/2}/\log L$ 种不同真实场强中辨出所用的一种，最大错误概率趋零。

另一方面在同一实验中，任取 $k$ 枚预先指定的格点（包括在待估外场内的位点），其整份自旋资料的 Fisher 信息在 $s\in[a,b]$ 上至多 $2k/a^2$。这是[逐点相对场扰动界 (1)](sparse-field-information.md)，因 $b_r1_{D^c}\le F/a$；可在任意大的有限图应用再通过有限观测的 Hellinger 距离。特别两种相距 $\delta$ 的强度在此资料上的总变差不超过 $C_a\sqrt k\,|\delta|$，由沿该区间积分似然平方根的 $L^2$ 速度得到。当 $k=o(V)$ 时可选择 $\delta\to0$，$\delta\sqrt{k}\to0$ 而 $\delta\sqrt V\to\infty$。在 (2) 的范围内，这些稀疏位点的两种自旋边缘律趋同，整张格面上两种边缘律的总变差却趋一，由 (1) 的中点检验可知。这里不假设各顶点独立，也没有把部分格面的读数当作整个闭合边界条件。
