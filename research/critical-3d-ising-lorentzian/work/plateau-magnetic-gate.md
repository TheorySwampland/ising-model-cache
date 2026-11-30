# 易感率平台上一条真实磁腿连续穿过低占据格球

取精确临界三维最近邻 Ising 无限自由态。设 $p_*=\liminf[-\log q(s)]/\log s>1$，并且有固定 $\eta>0,K_0<\infty$ 和无界 $r$ 满足
$$
                  S=\lfloor r^{1+\eta}\rfloor,\qquad
                  \chi_S\le K_0\chi_r.                             \tag{1}
$$
统一多项式衰减的四盘迟滞积分会迫使这种平台。下述结论直接由 (1) 推出，磁源在有限格距，省去向无穷的有源电流极限。[四盘持续幂衰减的必要条件](susceptibility-marked-shell.md#全尺度固定幂上盖会强迫长的易感率平台)

可以选 $1\ll \rho\le r$。从 $0$ 到距离为 $r$ 的固定大幂的磁端 $d$，抽真实有源电流，再加一份独立全图真空；$K$ 是其源分量。在同一条原有序单色骨架上预定 $N\gtrsim S/\rho$ 道由相隔的最大范数半径定义的首次出界，每道的尖端为 $z$、已揭前缀为 $\alpha$。以 $W^+_z$ 表以 $z$ 为心、半宽 $C_\eta\rho$ 的整格盒。对任意固定 $0<c<\eta/6$，在其中布置每站强度 $r^c/\chi_\rho$ 的独立 Poisson 磁占据时钟。令
$$
 H_{\rm far}(\alpha)=E\!\left[1-\exp\left(-\frac{r^c}{\chi_\rho}
                                |K\cap W^+_z|\right)\Bigm|\alpha\right].
$$
均匀选一层再抽原前缀，有
$$
       E H_{\rm far}(\alpha)\le C r^{-2\eta/3+c}.                  \tag{2}
$$
相同的 $\alpha$ 保持 $z$ 与其一侧整张干净半空间不动。仅将其续腿终点改为正侧深处、包含于 $W^+_z$ 的一枚边长 $\rho$ 体窗 $V_z$ 中的端点；先验在窗内均匀，按原余图二点定价。在同样的前缀、同一个盒中以同一强度读占据时钟，此时对**每个**可行前缀有
$$
                         H_{\rm near}(\alpha)\ge c_\eta>0 .         \tag{3}
$$
(3) 在只用 $1/\chi_\rho$ 的时钟强度时已成立。两个条件试验使用相同前缀的几何；改端后对既有前缀的原先验不再重加权。对 (2) 再用 Markov 不等式可选一组占全部层 $1-o(1)$ 的确定半径，其中绝大多数真实前缀满足 $H_{\rm far}(\alpha)\le r^{-c}$。同一次抽样产生的全串前缀中，这样的层所占比例亦依概率趋一。远端真实路径须自每个盒的中心走出该盒。

## 在平台前选可查询的内半径

写 $k_s=\chi_s/s^3$，整数 $B$ 先取到足以覆盖下面两个点同属边长 $\rho$ 体窗时的全部格距，置 $a_i=q(B2^i)/k_{2^i}$。有 $a_i\le C$，在任意二进层区间 $\sum a_i\ge c\log(\chi_{\rm end}/\chi_{\rm start})-C$。这是 MMS 加滑动红外及去掉固定端层的逐壳比较。[真实壳权 (2)](susceptibility-weighted-sewing.md#一个壳族的价格)

置 $0<\epsilon\le\min(\eta/3,1/4)$。从 $\rho_1=2^{\lfloor\log_2r\rfloor}$ 向下找 $\chi_s$ 首次低于 $r^{-\epsilon}\chi_{\rho_1}$ 的二进半径。$\chi_{2s}/\chi_s\le C$，且 $\chi_{\rho_1}\ge c r$，后者由原临界 $G(x)\ge c/(1+|x|)^2$ 得到。因此停下的半径趋无穷，各邻层的常数损失有界。取这枚半径及 $\rho_1$ 之间的壳，其 $\sum a_i\ge c\epsilon\log r$，数目至多 $C\log r$。故其中有二进 $\rho$ 满足
$$
          a_{\log_2\rho}\ge c_\eta,\qquad
          c r^{-\epsilon}\chi_r\le\chi_\rho\le\chi_r .              \tag{4}
$$
在任一边长 $\rho$ 的格盒 $V$ 周围有半宽 $M_\eta\rho$ 的完整邻域时，原六面反射与自由盒比较给
$$
                    \min_{y,w\in V} G_D(y,w)\ge c_\eta k_\rho      \tag{5}
$$
于任何含此邻域全部内部键的自由图 $D$。详细地，$G(y,w)\ge q(B\rho)\ge c_\eta k_\rho$；有限自由盒的六反射损失至多 $Cq(c M_\eta\rho)\le C'k_\rho/M_\eta$，由滑动红外与 MMS 得末式。先用 (4) 固定 $M_\eta$ 再取 $r$ 大。[自由边界镜像损失](free-cylinder-variance.md) · [盒内二点与中继估计](interior-point-correlation.md)

## 同一实际分量支付全部首达盒

选择 $1<p'<p_*$。全格有 $q(t)\le C(1+t)^{-p'}$，及 $q(t)\ge c(1+t)^{-2}$。取 $d=\lfloor r^A\rfloor e_1$，固定 $A$ 大到 $A(p'-1)>2(1+\eta)$。对 $y\in Q_{2S}$，原格加性梯度沿该平移求和得到
$$
              |G(y,d)/G(0,d)-1|\le C S |d|^{1-p'}=o(1).
$$
因此两色的一次访问精确公式给 $E|K\cap Q_{2S}|\le C\chi_{2S}\le C K_0\chi_r$。[有限真实磁腿的一访及远端比](power-root-contact.md#有固定幂保护距离的端点替换)

等距的首次出界半径选在 $[S/4,3S/4]$，层距为 $10C_\eta\rho$。每次首次抵达一枚立方体面的格点 $z$，选择一条达到其最大范数的带符号坐标法向 $n_z$，有多条时依固定顺序。前缀顶点均在旧盒内。在尖端以后完全保留下来的正侧的内部安放边长 $\rho$ 的 $V_z$，其中心取为 $z+3M_\eta\rho\,n_z$；取 $C_\eta>5 M_\eta+10$。所有先前检查的键均碰前缀顶点，其正侧的邻域保有 (5)。所有 $W^+_z$ 由其中心所在的最大范数半径分开，逐同一记录两两不交，并包含在 $Q_{2S}$。所以
$$
 \frac{1}{N}\sum_{j=1}^N E\,|K\cap W^+_{z_j}|
        \le C\chi_r/N
        \le C\chi_\rho\,r^{-\eta+\epsilon}.
$$
用 $1-e^{-x}\le x$ 即得 (2)。这一计数只要求路径确实越过每一层；对中间返回、切向游走及同一盒内的实际重访均未作独立假设。

## 在同一干净半空间改动磁端

固定任一道的实际 $\alpha$，令 $D$ 为删除全部已检查键的同一余图。以 $f(y)=G_D(z,y)$、均匀先验 $V_z(y)=|V_z|^{-1}\mathbf1_{V_z}(y)$ 和 $F=G_D(z,V_z)>0$ 记磁续腿。先在 $D$ 上用 $zV_z+0$，记 $Y$ 为其源分量在 $V_z$ 内的顶点数。一访和两种有序二访给
$$
 \begin{aligned}
 EY&=F^{-1}\sum_{y\in V_z} f(y)G_D(y,V_z)
                         \ge c_\eta k_\rho |V_z|\ge c'_\eta\chi_\rho,\\
 EY^2&\le 2F^{-1}\!\sum_{y,y'\in V_z} f(y)G_D(y,y')G_D(y',V_z)
                         \le C\chi_\rho^2.
 \end{aligned}                                                     \tag{6}
$$
首行用 (5) 与 $\sum_{V_z}f=|V_z|F$；次行用 $G_D(y',V_z)\le C k_\rho$ 与 $\sup_y\sum_{y'\in V_z}G_D(y,y')\le C\chi_\rho$。所以用 $1/\chi_\rho$ 布钟已有常数概率命中。若在原前缀上只改下一条有源续腿而保持全图 $H$ 的独立真空，逐探测集恢复真空图可使命中率更大：对一枚固定探测集，从它揭示全部相接的双电流分量；恢复的每条真空键都碰前缀顶点，避免前缀事件的配分比由 GKS 单调不增。对稀疏钟点平均即得原 $D,H$ 两色的 (3)。[逐前缀恢复完整真空，式 (2)](first-plane-magnetic-mass.md#把真实前缀与真空的两张图放回同一试验)

还可在同一 $D$ 上比较一次真正的随机清除。冻结已采样的 $\alpha$ 后，在 $D$ 的两份无源电流总图中删去触及 $W^+_z$ 内上述独立钟点的全部分量，记留下的图为 $D'$。真实清除等式使 $E[G_{D'}(z,d)/G_D(z,d)]$ 与远端 $D,D$ 续腿的未命中率相等；局部端 $V_z$ 用同图的 $G_{D'}(z,V_z)/G_D(z,V_z)$ 给相同关系。前述逐探测集比较使远端的 $D,D$ 命中率不超过 (2) 的实际 $D,H$ 命中率；局部端 (6) 已在 $D,D$ 上成立。因此对绝大多数被选前缀，用同一份 $D'$ 有
$$
  \mathbb P\left\{\frac{G_{D'}(z,d)}{G_D(z,d)}\ge1-r^{-c/2},
            \quad \frac{G_{D'}(z,V_z)}{G_D(z,V_z)}\le1-c'_\eta
                                      \,\middle|\,\alpha\right\}\ge c'_\eta .
                                                                    \tag{7}
$$
这里先选足够小的 $c'_\eta$，对远端的相对损失用 Markov，不假定两份核比独立。逐门可先把尖端平移到原点、将选定法向转到 $e_1$；查询盒、局部磁端和干净半空间由此成为确定的图形，过去和长磁端仍来自同一次原格记录。[有限图清除与实际磁化核](volume-mask-prediction.md)

式 (7) 将平台的必要作用定位到真实余图。若能证明同一半空间内，磁腿从中心穿出时对这样一族钟有不随长端而消失的反应，则 (2) 会排除平台。现有的近端比较确定了同一前缀可有强响应，但远端在此前缀中的相对磁腿以及附近磁量仍可能很小。
