# 同一温度的稀疏钉扎与磁化率损失

取平方边际分支，固定 $\lambda>0$，令 $h=\lambda h_0$、$p=\tanh h$。在有限壳
$$
 E=Q_{\lceil r(\log r)^2\rceil}\setminus Q_{\lfloor r^{3/4}\rfloor}
$$
内以概率 $p$ 独立抽取各点，记所得集合为 $P$。删去 $P$ 及其关联键。在留下的同一张图上，分别取零场和邻点场 $h_y^P=\beta\#\{x\in P:x\sim y\}$，记两态的截断协方差为 $C^0_{xy}(P), C^+_{xy}(P)$。后者正是把原格 $P$ 上的自旋钉成正后的协方差。定义
$$
   S(P)=\sum_{x\in E\setminus P}\big[C^0_{0x}(P)-C^+_{0x}(P)\big]\ge0.
$$
每项的符号来自 GHS。在同一匹配密度的一次抽样上，有
$$
   S(P)=\chi-m'_\beta(h)+o_{\mathbb P}(\chi A),
   \qquad \mathbb E_p S(P)=\chi-m'_\beta(h)+o(\chi A).                \tag{1}
$$
概率与期望只涉及点集的抽取。特别是存在常数 $0<c_\lambda<C_\lambda$ 使 $c_\lambda A\le S(P)/\chi\le C_\lambda A$ 的概率趋于一。这里 $A$ 可以趋于零。对 $S(P)/\chi$ 在某列温度上给出固定概率的固定正下界，就足以得到所求临界四点见证。

以下使用原稿在端点的 $\chi=r^{3/2+o(1)}$、$h_0=r^{-9/4+o(1)}$、$B=1+\sum_xG_\beta(0,x)^2=r^{o(1)}$、$A\le C$ 及每个 $\eta>0$ 下最终 $A\ge r^{-\eta}$。记 $v=\sum_{x\in E}G_\beta(0,x)$。临界二点上界和同温指数加权磁化率分别控制内外两段，给出 $(\chi-v)/\chi\le r^{-3/8+o(1)}$。[端点幂次与反泡下界](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md) · [同温指数尾](cluster-mass.md)

## 独立钉扎与真实正场

记 $b(P)$ 为钉正 $P$ 后原点的磁化，$m_x(P)$ 为同态的点磁化。$x\notin P$ 时用 $1+\sigma_x$ 条件化，给出
$$
 d_x(P)=b(P\cup\{x\})-b(P)=C^+_{0x}(P)/(1+m_x(P)).
$$
置 $d_x(P)=0$ 于 $x\in P$。GHS 表明 $d_x(P)$ 随 $P$ 增加而减小，且 $0\le d_x(P)\le G_\beta(0,x)$。确实在全格把其他钉正点看作趋于无穷的正场，截断协方差减少，点磁化增加。同理 $0\le m_x(P)\le\sum_{y\in P}G_\beta(x,y)$，允许 $x\in P$。

先用任意 $0<q<1/2$，写 $h(q)=\operatorname{arctanh}q$。对 Bernoulli$(q)$ 的点集按 $W(P)=\langle\prod_{x\in P}(1+\sigma_x)\rangle_{\beta,0}$ 重加权。把 $P$ 先求和，自旋边缘按 $\prod_{x\in E}(1+q\sigma_x)$ 重加权，正是壳内的真实场 $h(q)$。由于 $W(P+x)/W(P)=1+m_x(P)\ge1$，乘积律的正关联给重加权点集随机支配原独立点集，可作嵌套耦合。在上述联合律中，给定自旋，$x$ 在 $\sigma_x=+$ 时以 $2q/(1+q)$ 入选，在 $\sigma_x=-$ 时不入选。故入选概率比 $q$ 多 $q(m_{x,E}(h(q))-q)/(1+q)$，其中 $m_{x,E}$ 表示只在 $E$ 施场的磁化。用嵌套耦合逐点加针，每步至多 $G_\beta(0,x)$。再用 GHS 给出的 $m_{x,E}(h(q))\le h(q)\chi$，得
$$
 0\le m_{0,E}(h(q))-\mathbb E_q b(P)\le C q^2\chi v.
$$
补上 $E$ 外的场给 $0\le m_\beta(h(q))-m_{0,E}(h(q))\le h(q)(\chi-v)$。Efron–Stein 不等式给 $\operatorname{Var}_q b(P)\le q(1-q)\sum_{x\in E}G_\beta(0,x)^2$。因此在 $p/2\le q\le 2p$ 上一致有
$$
 \mathbb E_q |b(P)-m_\beta(h(q))|
 \le C[\sqrt{pB}+p^2\chi^2+p(\chi-v)]\le p\chi\,r^{-3/8+o(1)}.        \tag{2}
$$
各步可先做自由有限体积计算，再固定有限 $E$ 耗尽。

## 由缩短的场区间读出单个点集的响应

给每个 $x\in E$ 抽独立均匀数 $U_x$，令 $P(q)=\{x:U_x\le q\}$、$T(P)=\sum_{x\in E}d_x(P)$。在只揭示截至 $q$ 的入选时间的过滤下，未入选点的瞬时入选率为 $1/(1-q)$。因此
$$
 M(q)=b(P(q))-\int_0^q \frac{T(P(s))}{1-s}\,ds
$$
是从零开始的鞅，$\mathbb E M(q)^2\le[-\log(1-q)]\sum_E G_\beta(0,x)^2$，由每次跳跃的平方与入选率积分得到。$T(P(q))$ 沿每条轨迹单调下降。

令 $\epsilon=r^{-1/8}$、$q_\pm=p(1\pm\epsilon)$。分别在 $[q_-,p]$ 和 $[p,q_+]$ 取 $b(P(q))-M(q)$ 的差商，分母用对应的 $\int ds/(1-s)$。由单调性，两差商一上一下夹住 $T(P(p))$。每段分母均与 $p\epsilon$ 可比；由 (2) 和鞅平方界，用真实 $m_\beta(h(q))$ 代替各端点的 $b-M$ 后，两差商的 $L^1$ 误差均至多 $\chi r^{-1/4+o(1)}$。

真实磁化关于积分变量 $-\log(1-q)$ 的导数是 $m'_\beta(h(q))/(1+q)$。在这两个短区间内，它与 $m'_\beta(h)$ 相差至多 $C\chi(\epsilon+p)$。具体地，均匀场 Lee–Yang 表示将 $m_\beta(s)/\chi$ 写成 $s/(1+s^2 a)$ 在 $a\ge0$ 上的概率平均；该核满足 $|s\partial_s^2[s/(1+s^2a)]|\le C$。此外 $0\le m'_\beta\le\chi$。由两个差商的夹逼得到
$$
  \mathbb E_p |T(P)-m'_\beta(h)|\le C\chi(\epsilon+p)+\chi r^{-1/4+o(1)}
                   =o(\chi A).                                      \tag{3}
$$
缩短区间只用于证明 (3)，其中被测的 $T(P)$ 只用密度 $p$ 的点集。

## 删点的损失与邻点场的损失

$\chi-T(P)-S(P)$ 是下列非负量的和：
$$
 (\chi-v)+\sum_{x\in P}G_\beta(0,x)
  +\sum_{x\in E\setminus P}\left[G_\beta(0,x)-C^0_{0x}(P)
           +C^+_{0x}(P)\frac{m_x(P)}{1+m_x(P)}\right].                \tag{4}
$$
被钉点的总和期望为 $pv$。最后的分母修正用 $C^+_{0x}\le G_\beta(0,x)$ 和 $\mathbb E_p m_x(P)\le p\chi$ 上盖为 $p\chi v$。

对纯删点项，把 $P$ 的顶点保留为孤立点，插值恢复所有与其相邻的键。零场 Lebowitz 不等式把每条键 $ij$ 上的二点导数上盖为 $G_\beta(0,i)G_\beta(x,j)+G_\beta(0,j)G_\beta(x,i)$，这里已用 GKS 换成原图二点。键被删的概率至多 $2p$，恢复的耦合为 $\beta$。先在 $x\in\mathbb Z^3$ 上求和，再按每点六个邻居求和，得到该项期望至多 $C p\chi^2$。这也适用于限制 $x\notin P$ 的非负和。因此 (4) 的整个期望至多 $\chi-v+pv+C p\chi^2=o(\chi A)$。与 (3) 合用即得 (1)，事实上其第一式在除以 $\chi A$ 后也在 $L^1$ 中收敛。

为确定 (1) 的单位，写 $t=h^2a$。同一 Lee–Yang 表示下 $1-m'_\beta(h)/\chi$ 是 $t(3+t)/(1+t)^2$ 的平均，而 $1-m_\beta(h)/(h\chi)$ 是 $t/(1+t)$ 的平均。前者在后者的一至三倍之间，原稿的六点估计已给后者 $\asymp_\lambda A$。所以 (4) 的各项合起来也比要求的四阶读数低一个量级。余下的是在同温穿孔图上，证明钉正邻点场沿一列温度能消去固定比例的截断协方差和。[匹配场真实损失，式 (2)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md)

这项损失可以进一步限制在远离任何钉的点对上。例如取 $k=\lfloor r^{1/3}\rfloor$。壳中两个不同钉相距 $\le 2k$ 的概率至多 $C |E|k^3 p^2=r^{-1/2+o(1)}$。原点到所有钉的距离超过 $r^{3/4}$。若从 $S(P)$ 再去掉距某个钉 $\le k$ 的观测点 $x$，由于各差值在 $[0,G_\beta(0,x)]$ 内，期望费用至多 $Ck^3p\chi=o(\chi A)$。于是以趋一概率，所有钉两两相距超过 $2k$，而仅用离钉超过 $k$ 的观测点仍有 (1) 的精度。在正则对数分支，[已有下界](first-turn.md)因此给这部分穿孔格子上的损失至少 $c_\lambda\chi(\log r)^{-6a-1}$，概率趋于一。

## 再加两个远钉的实际屏蔽量

还能把零场三次响应从稀疏背景中的三点函数读出，并排除三个测点之间的近距离贡献。此段取 $p=h_0/\log r$。在 $[p/2,3p/2]$ 抽密度 $q$，概率密度为 $4k_p(q)/p^2$，其中 $k_p(q)=(p/2-|q-p|)_+$。对 $i\ne j\in E$，在 $E\setminus\{i,j\}$ 上以 $q$ 独立抽 $P$。记 $m_i,C_{ij},u_3(0,i,j)$ 均为钉正这一 $P$ 后的实际磁化、协方差及三阶累积量，$s_i=1+m_i$。对每个固定 $0<\delta<1$，有
$$
  E_q\!\sum_{\substack{i,j\in E\\
        \min(|i|,|j|,|i-j|)>r^{1-\delta}}}
    E_{P\mid q}\frac{-u_3(0,i,j)}{s_i s_j+C_{ij}}
     =(1+o(1))pD .                                                     \tag{5}
$$
外层平均只对给定的小密度区间，内层取对应的真实钉扎态。分母为 $\langle(1+\sigma_i)(1+\sigma_j)\rangle_P\in[1,4]$。

设 $F(q)=E_q b(P)$。同时再钉 $i,j$ 时，重加权因子为 $(1+\sigma_i)(1+\sigma_j)$。将条件原点均值展开，准确的双点差分为
$$
 b(P+i)+b(P+j)-b(P+i+j)-b(P)
 =\frac{C_{ij}(C_{0i}/s_i+C_{0j}/s_j)-u_3(0,i,j)}
         {s_i s_j+C_{ij}} .
$$
两项都非负。Bernoulli 乘积律的二次微分把 $-F''(q)$ 写为上述差分对有序不同 $i,j$ 的总期望。三角核积分恰为 $2F(p)-F(p/2)-F(3p/2)$。由 (2) 前的期望比较，在三个端点有 $F(q)=m_\beta(q)+o(Dp^3)$。确实遗漏的磁化率比例为 $r^{-3/8+o(1)}$，其他相对费用至多 $O(p\chi+p^2)$，都小于 $Dp^2/\chi=A/(\log r)^2$ 的阶；将 $\operatorname{arctanh}q$ 换成 $q$ 只用 $m'_\beta\le\chi$。

Lee–Yang 核展开给 $0\le m_\beta(q)-\chi q+Dq^3/6\le D_6 q^5/120$，$D_6=m^{(5)}_\beta(0)$。原六点上界给 $h_0^2 D_6/D\le C$，所以三角核积分为 $(1+o(1))Dp^3/4$。其中两个协方差的乘积对全空间求和至多 $2\chi^2$，密度积分只贡献 $O(p^2\chi^2)=o(Dp^3)$。当 $P$ 为空时，三点函数为零，保留下来的只有这个较小的乘积项。

为去掉近对，用 GKS 于 $\operatorname{Cov}_P(\sigma_0,\sigma_i\sigma_j)$ 和 GHS，得到
$$
 0\le -u_3(0,i,j)\le m_jG_\beta(0,i)+m_iG_\beta(0,j).
$$
这个式子可轮换三个标号。每个 $E_{P\mid q}m_y\le q\chi$。例如 $|i-j|\le k$ 只支付 $C(1+k)^3q\chi^2$；若 $|i|\le k$，选用 $m_0 G_\beta(i,j)+m_i G_\beta(0,j)$ 后同样成立。取 $k=r^{1-\delta}$，与 $pD$ 的比至多 $C r^{-3\delta}/g=o(1)$。最后以 $4/p^2$ 归一化即证 (5)。在端点未得固定振幅时，这里给出的是指数意义上的远距；$r^{1-\delta}/r$ 仍趋于零。
