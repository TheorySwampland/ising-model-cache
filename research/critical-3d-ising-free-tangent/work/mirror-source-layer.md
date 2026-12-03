# 移动反射面与先积分近面磁腿

取三维最近邻临界 Ising 的无限自由态，设 $q(n)=G(ne_1)$、$p_*=\liminf[-\log q(n)]/\log n$、$\ell(j)=-\log[1-q(2j)]$。在自由立方 $S_n=[-n,n]^3\cap\mathbb Z^3$ 取根 $0$ 以及面 $F_n=\{(n,k): |k|_\infty\le n\}$。令 $Z_n=\sum_{x\in F_n}G_{S_n}(0,x)$，先以这些磁权抽端点，再取该对源的原有序奇边骨架 $\gamma$。临界锐性给 $Z_n\ge[6\tanh\beta_c]^{-1}$。这里给出一项原尺度幂改进。在面旁厚度为 $h$ 的层上，原先使用确定直链传递时要付 $(\tanh\beta_c)^h$；改用外移镜面只付 $1/h$，保留自由骨架的全权。任意严格小于 $n^{1/5}$ 的固定幂厚度都可在非高斯指数判据预算中处理。[临界锐性与折叠磁骨架比较](mirror-flux-intersection.md)

## 完整磁源外的镜面

给每个正整数 $h$，在 $y_1=n+h$ 取格点镜面，从同一侧观察。令 $B_h$ 是一张空源整数电流折后附着镜面的全部严格近侧格点，与 $\gamma$ 独立。置
$$
  T_h(\gamma)=\sum_{a\in{\rm range}\,\gamma}\ell(n+h-a_1).
$$
对一切 $n\ge2$、$h\ge1$ 有
$$
  n q(\lfloor n/2\rfloor)
     \ \ge\ \frac{c Z_n}{h}\,
           \mathbb P(\gamma\cap B_h=\varnothing)
     \ \ge\ \frac{c Z_n}{h}\,\mathbb E_\gamma e^{-T_h(\gamma)} .    \tag{1}
$$
确实，对每个 $x=(n,k)$，折叠磁差是 $G(n,k)-G(n+2h,k)$。在转移谱上 $e^{-nE}(1-e^{-2hE})\le C(h/n)e^{-\lfloor n/2\rfloor E}$，故对全方窗求和至多为 $C h n q(\lfloor n/2\rfloor)$。另一方面，披露附面全部分量后，将近侧自由磁腿限制到 $S_n\setminus B_h$。保留的每条骨架原权不减。再按一次一枚不同顶点的次序揭示所有碰到前述顶点的未附面分量，下一点的条件入孔率由 GKS 上盖于 $q(2(n+h-a_1))$。相乘即得。式 (1) 中的第一项也可直接用实际避让概率，其下界仅需计算第二项。[反射电流换源](https://arxiv.org/html/2404.05700v2#S2.SS2) · [骨架删边的性质 P3](https://arxiv.org/pdf/1502.03050)

取 $h=\lceil n^a\rceil$，$0<a<1/5$。从起始深度到任意访问点，所有孔费现在都用至少 $n^a$ 的高度。若
$$
 \liminf_n\frac{\mathbb E_\gamma T_{\lceil n^a\rceil}
                         -\log Z_n}{\log n}<\frac15-a ,
$$
则 (1) 和 Jensen 给 $p_*<6/5$，无需指定增长记录。也可让整条骨架决定最划算的镜面距离。例如选 $\mathcal H_n=\{2^j:0\le j\le\lfloor\log_2 n\rfloor\}$。对 (1) 求和得
$$
 n q(\lfloor n/2\rfloor)\ge
   \frac{c Z_n}{1+\log n}\,
   \mathbb E_\gamma\exp\big[-\min_{h\in\mathcal H_n}
                                  \{T_h(\gamma)+\log h\}\big].       \tag{2}
$$
选择随路径变化的 $h$ 已由有限倍径求和处理。外移 $h$ 使用总宽 $2h$ 的磁差。沿有非零径向磁核的增长记录，若 $1\ll h\ll n$ 且在中面窗内，离根格差的一致收敛给这个差确为 $h q(n)/n$ 量级，所以单靠这一磁差的一阶投影确有 $h$ 这个因子。[原磁核与中面单步差](ym-kinetic-transfer.md#经过中面窗口的有向桥流)

## 有源的近面分量先积分

另一种处理保留原来的镜面 $y_1=n+1$，并使内外磁腿在完整近侧余图中相接。它还适用于将来在近面腿上插入非负几何测试的情形。对任一有限对称外图与镜面 $\theta$，令 $L=H\setminus B$；删点的磁腿取零。对不同的近侧 $a,b$ 及确定近侧有限标记 $K$，有
$$
 \mathbb E\!\left[G_L(a,b)\,\mathbf1_{\{B\cap K=\varnothing\}}\right]
  \ \ge\ [G_\Lambda(a,b)-G_\Lambda(a,\theta b)]
                       \prod_{u\in K}[1-q(2d(u))].                  \tag{3}
$$
此处 $d(u)$ 为到位镜的深度，右侧最后一项始终使用无限原格的轴核。证明先将真空按 $G_L(a,b)$ 倾斜。折叠换源表明其归一是镜差；倾斜后的 $B$ 与 $ab$ 同侧有源电流在其折叠源分量不碰镜面条件下的附面集同律。具体地，对给定完整附面记录，两份原半图的空源权中，源所在一半的权改为双源，权比就是 $G_L(a,b)$。揭示这个完整未附面的折叠源分量及两色电流后，它的原像和镜像把 $a,b$ 的源全部包入，余图再次为**无源**的对称删点图。落在已揭示分量的标记必安全，其余标记按 [真空的逐点披露](mirror-flux-intersection.md#披露未附面分量后逐段相乘) 依次处理。于是每次附面率仍至多 $q(2d(u))$，即得 (3)。这保留了近面腿即使与 $K$ 相交仍可发生的记录。

取 $1\le h<n/2$、$x=(n,k)$、$y=(n-h,k)$，横向取 $|k|_\infty\le n-h$。在每张近侧余图将两段磁腿以 GKS 接于 $y$，内段限制到 $S_{n-h}\setminus B$，再展开为独立原骨架。对每条保留骨架用 (3) 完整积分外段 $y,x$，给
$$
 n q(\lfloor n/2\rfloor)\ \ge\
   c Z_{n-h}\,[q(h)-q(h+2)]\,
   \mathbb E_{\gamma_{n-h}}
       \exp\!\left[-\sum_{a\in{\rm range}\,\gamma_{n-h}}
                                      \ell(n+1-a_1)\right].          \tag{4}
$$
因此前法的直链热因子还可在**固定外镜**时换为原格真磁差。该因子无条件至少为 $c h^{-4}$。临界 Duminil-Copin–Panis 的点态下界配合红外上盖给 $q(h)\ge c h^{-2}$、$q(K)\le C/K$。取 $K\asymp h^2$ 使 $q(K)\le q(h)/2$，由轴谱的凸性，两步差 $q(j)-q(j+2)$ 随 $j$ 不增，将同奇偶格点从 $h$ 到 $K+O(1)$ 连加即可。在有非零宏观磁幅度的内尺度上，两步差可直接按 $q(h)/h$ 支付。[点态定理 1.3](https://arxiv.org/html/2404.05700v2#S1) · [记录上一阶格差](ym-kinetic-transfer.md#经过中面窗口的有向桥流)

## 将终点移到无穷远，停在首次抵面

对每个 $n$，从原格的一份 $0b$ 双源电流抽有序奇边骨架，停在它第一次触到 $\partial S_n$。令远端沿坐标轴趋于无穷，先在其立方对称轨道均匀抽方向；边序也以立方群对称随机化。对这条有界盒内的前缀取任一子列极限，记作 $\Gamma_n$。首次触壁只可能落在一个面的相对内部，因为最后一步只改变一个坐标。因此六个面的退出概率各为 $1/6$。设 $F$ 为出正第一面的事件，前缀和折叠真空独立。现在有全尺度估计
$$
 \begin{split}
 n q(\lfloor n/2\rfloor)
  &\ge \frac{c}{h}\,\mathbb E[e^{-T_h(\Gamma_n)}\mid F],\\
 \mathbb P(a\in\Gamma_n\mid F)&\le6G_{S_n}(0,a),\\
 n q(\lfloor n/2\rfloor)
  &\ge \frac{c}{h}\exp\!\left[-6\sum_{a\in S_n}
                  G_{S_n}(0,a)\,\ell(n+h-a_1)\right].               \tag{5}
 \end{split}
$$
第二行消掉了 [终点预先给定时费用上盖 (12)](mirror-flux-intersection.md#披露未附面分量后逐段相乘) 中完整的第二条表面至体磁腿。新前缀的总质量取自它必首次离开有限立方。

为证这些断言，取定有限前缀 $\xi$ 的末点 $y$。在首次抵壁处切开，骨架分解 P2 使所有尾部权至多为全图 $G(y,b)$；前缀权经 P3 上盖于原自由 $S_n$ 中的 $\rho_{S_n}(\xi)$。可先用有限外盒的同图 $0b$ 作分母、令该盒耗尽，其后才令 $b$ 远去。轴谱给 $q(k+1)/q(k)\to1$，MMS 在任何固定 $a$ 上给 $G(a,b)/G(0,b)\to1$。故极限中每条前缀的概率至多为 $\rho_{S_n}(\xi)$。若求访问 $a$ 的概率，改在首次到 $a$ 处切开，在未先出壁的所有前缀上求和，至多为 $G_{S_n}(0,a)$。除以 $1/6$ 得 (5) 第二行。将第一项前缀比较应用于 (1) 证明里的全脸原骨架权，并对这一个面求和，就得第一行；Jensen 及逐点上盖给最后一行。无需假设无限磁腿有唯一极限律。[真实远端骨架与边序](../../critical-3d-ising-lorentzian/work/wire-tortuosity.md) · [骨架分解 P1–P3](https://arxiv.org/pdf/1502.03050)

这在原始磁前缀上得到两项无条件改进。写 $p=p_*$，取 $1<p\le3/2$ 的任何分支，对任意固定 $\varepsilon>0$ 使用 $q(s)\le C_\varepsilon(1+s)^{-p+\varepsilon}$。对 $1\le m\le n/2$，在指定出面条件下，即使恢复镜至 $h=1$，内根球发生接触的总损失满足
$$
 \begin{split}
 \mathbb P(B_1\cap \Gamma_n\cap S_m\ne\varnothing\mid F)
     &\le C q(\lfloor c n\rfloor)\chi_m,\\
 \mathbb E[T_h(\Gamma_n\cap S_m)\mid F]
     &\le C q(\lfloor c n\rfloor)\chi_m.                             \tag{6}
 \end{split}
$$
第一行由独立性和 (5) 第二行，第二行还用 $\ell(j)\asymp q(2j)$。若 $m=\lfloor n^b\rfloor$，右侧至多为 $C_\varepsilon n^{-p+b(3-p)+2\varepsilon}$。故在全部 $p\ge6/5$ 分支，可允许骨架在任何 $b<5/9$ 的根球内任意运动，恢复目标避让事件时的损失严格小于 $n^{-1/5}$ 一个固定幂。若 $p=3/2$，可取任何 $b<13/15$。这使用真实路径的首次访问预算，前稿对整个根球无孔的几何论证只允许硬分支中的 $b<1/2$。

取 $m=\lfloor n/2\rfloor$ 时，整个宏观内部的费用上盖为 $n^{3-2p+o(1)}$；在 $p=3/2$ 处已降至次幂。自由面的窗尚留下不同的项。在 $a_1\ge n/2$ 区对每层用 $G_{S_n}(0,a)\le C_\varepsilon n^{-p+\varepsilon}$，对 $1\le h\le n$ 得
$$
 \sum_{a\in S_n}G_{S_n}(0,a)\ell(n+h-a_1)
     \le C_\varepsilon
       [\,n^{3-2p+2\varepsilon}
          +n^{2-p+\varepsilon}h^{1-p+\varepsilon}\,] ,               \tag{7}
$$
其中 $0<\varepsilon<p-1$，其余位置的深度均为 $\gtrsim n$。即使在 $p=3/2$，只代体二点并把 $h$ 取为目标允许的 $n^a$、$a<1/5$，第二项仍容许 $n^{(1-a)/2+o(1)}$。要将 (5) 变成闭合的幂改进，需要真实自由面附近首次访问或其低费用尾部；(6) 已把其中一个正幂范围从未决项中移除。

## 用骨架上一枚已揭示邻点消去两枚真键

前述乘积还可以在每一枚深处标记上取得显式的严格折扣。设 $v=\tanh\beta_c$、$s=q(1)$。在完整的既往未入孔披露之后，若下一枚标记 $y$ 邻接一枚已经标记的 $u$，则
$$
  \mathbb P(y\in B\mid\hbox{以前各标记皆未入孔})
       \le [\kappa_{\beta_c}+o_{d(y)\to\infty}(1)]q(2d(y)),\qquad
       \kappa_{\beta_c}:=\left(\frac{1-v}{1-vs}\right)^2<1.        \tag{8}
$$
误差与之前的集合及次序无关。在揭示的未附面分量内则概率为零。其余条件图已经删去了 $u$ 及 $\theta u$。用 GKS 扩大至只从全格删除 $e=yu$ 和 $e^*=(\theta y)(\theta u)$ 的图；深处时两键互不相交。这两键可以用原态乘 $(1-v\sigma_y\sigma_u)(1-v\sigma_{\theta y}\sigma_{\theta u})$ 精确去除。删键后的磁腿为
$$
 \frac{G(y,\theta y)-2v G(u,\theta y)+v^2G(u,\theta u)}
      {1-2v s+v^2
       \langle\sigma_y\sigma_u\sigma_{\theta y}\sigma_{\theta u}\rangle}.
$$
各条远磁腿除以 $q(2d(y))$ 均趋于一，直接用 MMS 夹在固定有限位移的轴读数间。短键对协方差由 Lebowitz 上盖于两条趋零磁腿的乘积和。故分子、分母分别给出 $(1-v)^2q(2d(y))(1+o(1))$ 和 $(1-vs)^2+o(1)$，证毕。有限外图先由 GKS 扩大到同一无限删键图即可，无需对已揭示图形求任何混合速率。

将一条连通磁骨架的顶点按首次到达次序处理，每一枚新顶点都邻接此前的某一枚顶点。若 $h=h(n)\to\infty$，所有点的深度同时趋于无穷。其首点在深度 $n+h$ 只需原始费用 $o(1)$，而余下**每一点**均可用 (8)。因此 (1)、(5) 中的 $T_h$ 可统一替换为
$$
 o(1)+[\kappa_{\beta_c}+o(1)]\sum_{a\in{\rm range}\,\gamma}
                                     q(2(n+h-a_1)).                 \tag{9}
$$
进一步令镜面朝向随 $\Gamma_n$ 首出面取值。立方对称使其均值正好是指定出面下的均值。对每个被访问点，以六种朝向中最大的 $q$ 取上盖，能将 (5) 末式指数中的整个 $6\sum$ 改成
$$
 \big[\kappa_{\beta_c}+o(1)\big]
  \sum_{a\in S_n}G_{S_n}(0,a)q(2(n+h-|a|_\infty))+o(1).            \tag{10}
$$
这项根居中的上盖无需选出六面中的一面再除以其概率，且严格折扣已逐点支付。它给真实一步系数，把 (7) 中末端正幂降至对数以下仍须另外的面层或历史屏蔽估计。

反过来，可在首次出指定面的真正原磁前缀上定位未付部分。假定 $p=p_*>1$，取 $0<a<p-1$、$h=\lceil n^a\rceil$。记 $W_h=\sum_{y\in{\rm range}\,\Gamma_n}q(2(n+h-y_1))$。对固定 $0<t<(p-1-a)/\kappa_{\beta_c}$，(5)、(8) 保留低费用事件给
$$
 \mathbb P(W_h\le t\log n\mid F)
       \le C_\varepsilon n^{-(p-1-a-\kappa_{\beta_c}t)+\varepsilon}.
                                                                        \tag{11}
$$
因此除上述固定负幂概率外，从 $h$ 到 $3n$ 的某个深度倍径块 $[s,2s)$ 中，必有至少 $c_t/q(2s)$ 枚不同的真实前缀点。确实只有 $O(\log n)$ 块，且每点贡献至多 $q(2s)$。这个壳的深度至少为原尺度的固定正幂，靠近面的一层大量横向访问已不能单独承担 (11) 的对数费用。该结论可用于直接研究在哪一层已揭示的骨架对后续折叠磁腿产生额外屏蔽。
