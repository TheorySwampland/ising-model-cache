# 一枚深部自旋对弱面场的响应

取三维最近邻单位 Ising，$c=\beta_c$、$q(n)=G_c(ne_3)$、$u_b=\sum_{Q_b}G_c$、$h_b=u_b/b^3$。在普通自由半空间 $\mathbb H=\mathbb Z^2\times\{0,1,\ldots\}$ 中，令 $P_b=[-b,b]^2\times\{0\}$、$v=(0,0,b)$，写 $M_b(s)=\langle\sigma_v\rangle_{\mathbb H,c,s\mathbf1_{P_b}}$。取覆盖下述体窗的固定正平台宽探针，其在原临界全格的方差归一负四阶记为 $d_{Cb}$。固定 $c_0>0$。在每个满足 $q(3b)\ge c_0 h_b$ 的充分大真实半径，有
$$
       M_b(s)\ge c_1 s\exp[-C_1 d_{Cb}s^2/h_b]
                 \qquad(s>0),                                      \tag{1}
$$
其中常数只依 $c_0$、窗形及模型。特别，对于 $s_b=\sqrt{h_b/d_{Cb}}$，有 $M_b(s_b)\ge c_2s_b$。在全高斯的剩余分支，$s_b=b^{-3/4+o(1)}\to0$，而 $s_b/\sqrt{h_b}\to\infty$。实际实验只需一张横宽 $2b+1$ 的自由面。在一列上述好半径，对某个固定 $T>0$ 若有 $M_b(T\sqrt{h_b})/(T\sqrt{h_b})\le c_1/2$，(1) 直接给 $d_{Cb}\ge(\log2)/(C_1T^2)$。若 $\limsup_b M_b(T\sqrt{h_b})/\sqrt{h_b}$ 对所有固定 $T$ 有同一有限上盖，也可先取大 $T$ 闭合。[原有限正片与真实接回孔径](surface-field-matching.md)

## 把源放到孔径下方的一枚体窗

固定 $L=\lceil Kb\rceil$，两张真半空间只在 $P_L$ 恢复通往下方的原竖键，得零场图 $D_L$。下方取以 $(0,0,-\lfloor b/2\rfloor)$ 为心、半宽 $\lfloor b/8\rfloor$ 的立方，$F$ 为其中自旋和。其各站到 $v$ 的 $\ell^1$ 距离至多 $3b$，离第 $-1$ 层至少 $b/4$。图 $D_L$ 内含一枚半宽 $\lfloor L/2\rfloor$ 的完整三维原自由立方。对 $y\in\operatorname{supp} F$，立方的六面原骨架反射上盖亏损，所以
$$
  G_{D_L}(v,y)\ge q(3b)-Cq(\lfloor c' L\rfloor)
                     \ge q(3b)-C'h_b b/L .
$$
后一步用原滑动红外在 $r\ge b$ 的 $q(r)\le C u_b/(b^2r)$。选依 $c_0$ 的固定 $K$ 即有 $\Phi=G_{D_L}(v,F)\ge c_3 b^3h_b$，孔径不需按正盒磁化选取。[有限自由立方的六面镜误差 (2)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [滑动红外，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

写 $U=-\kappa_{4,D_L}(\sigma_v,F,F,F)$。增域至全格后，全部四槽为正权。对原体窗内的 $\asymp b^3$ 个平移共同移动四槽，每个移后的 $F$ 都由同一固定放大的正平台从上盖住，移动后的 $v$ 每站只计一次。由正核及未归一四阶的增键单调性，
$$
   0\le U\le C b^{-3}d_{Cb}(b^3u_b)^2
           = C d_{Cb} b^9h_b^2 .
$$
原路的平方剂量下盖给 $\langle\sigma_v\rangle_{D_L,tF}\ge t\Phi\exp[-t^2 U/(6\Phi)]$。从而在所有 $t>0$，
$$
      \langle\sigma_v\rangle_{D_L,tF}
          \ge c_3t b^3h_b
                            \exp[-C_2d_{Cb}t^2b^6h_b] .             \tag{2}
$$
三个场槽均为真实三维体窗，因此这里直接保留了 $d_{Cb}$ 的一次幂。[普通两端路的磁功比较 (9)–(10)](nested-face-return.md)

## 将另一半的有号报告换为确定的弱面场

在 $D_L$ 的 $+tF$、$-tF$ 两态中单调耦合下侧壁号 $\tau^+,\tau^-$，令 $E\subseteq P_L$ 为两份下邻站壁号不合的横址集合。逐站有
$$
  p_i=\Pr(i\in E)=\langle\sigma_{(i,-1)}\rangle_{D_L,tF}
                \le tG_{D_L}((i,-1),F)\le C_3 t b^3 h_b .          \tag{3}
$$
第一步用两态翻号对称及有序耦合。后两步用 GHS、增域和原格两点上盖，所有场端到所读下邻站都有固定比例的法向间隔。给定两份下壁号，上侧所受两套场的半差为 $c\mathbf1_E$。Ding–Song–Sun 的有号背景比较将上侧的磁化半差上盖于同一自由半空间中仅施 $c\mathbf1_E$ 的磁化。下侧体场本身不在上半空间。[有号背景与非负场差，定理 1.1](https://arxiv.org/html/2107.09243v3#S1.Thmtheorem1)

记 $M(a)$ 为这枚深部站在半空间非负场向量 $a$ 下的磁化。不论 $E$ 的站间如何依赖，均有
$$
       E M(c\mathbf1_E)\le (1-e^{-1})^{-1} M(cp).                   \tag{4}
$$
事实上令 $f(z)=M(zcp)$，$0\le z\le1$。对每个 $E$ 先增入 $zcp$，再把 $c\mathbf1_E$ 的增量用起点的一阶场导数上盖，GHS 保证这一方向的凹性。取期望得到 $E M(c\mathbf1_E)\le f(z)+f'(z)$。乘以 $e^z$ 积分即证。各步可先在有限自由宿主建立，保留有限的 $P_L,F$ 后逐一耗尽。

由 (3)–(4)，(2) 左侧至多为常数乘 $M(C_4tb^3h_b\mathbf1_{P_L})$。把 $P_L$ 铺成固定数目的边长至多 $2b+1$ 的方片，GHS 使对它们同时施相同正场的磁化至多为各片单开之和。平移单片时，给定深度的最大磁化在该片中心正上方。对此在各横轴的中垂镜折叠，居中方片的近侧场不小于像侧场，和、差自旋两种变量的线性场系数皆非负，展开给所需的近侧比较。故每片可用居中的 $P_b$ 支付。[有限盒中的横向折叠及单站比较](free-film-face-flow.md#从两枚面心自旋中消去常量磁源)

设 $s=C_4tb^3h_b$，合并即为 (1)。同样铺片还给 $M_b(s)\le C(b/l)^2\langle\sigma_v\rangle_{\mathbb H,c,s\mathbf1_{P_l}}$，$1\le l\le b$，硬钉时也成立。若 $d_{Cb}\to0$，取 $l=\lfloor b d_{Cb}^{\xi}\rfloor$，任何固定 $0<\xi<1/4$ 均给
$$
 \frac{\langle\sigma_v\rangle_{\mathbb H,c,s_b\mathbf1_{P_l}}}
      {\sqrt{h_b}}\ge c_4 d_{Cb}^{-1/2+2\xi}\longrightarrow\infty . \tag{5}
$$
反泡图在剩余分支有 $d_{Cb}\ge b^{-o(1)}$，可吸收格点取整。原好半径在二幂前缀中占正下比例；也可按原平方泡选取。后一选择中，对任意给定的 $1-\eta$ 份额可固定一个 $c_0(\eta)>0$ 保住 $q(3b)\ge c_0h_b$。这是因为每个泡权切核的 $q(b)$ 归一轴值在三倍距离为正，$u_b/(b^3q(b))$ 在泡权下紧。因而全高斯还要求 $M_b(s_b)/\sqrt{h_b}$ 在泡权下依概率趋于无穷。[好二幂的热壳配准](surface-field-matching.md#同一张有限面片只加真实的有限正场) · [原泡权磁核及体归一的紧性](marginal-kinetic-matching.md#原平方泡抽取的磁质量)

还可放弃均匀面场，在 $P_b$ 各站以独立概率 $p=2\tanh(s_b)/(1+\tanh(s_b))$ 钉正，其余真实格站均自由。以 $I$ 表所钉站集。对于任何非负场背景，给一站 $i$ 加场 $s$ 的磁化增量，恰为 $\tanh s\operatorname{Cov}(\sigma_v,\sigma_i)/(1+\tanh(s)m_i)$。将该站硬钉时，系数改成 $1/(1+m_i)$，$0\le m_i\le1$。逐站把确定的 $s_b$ 场换成上述独立硬钉，故 $E_I m_v(I)\ge M_b(s_b)$。一枚硬钉的边际改变又至多是未加场的自由两点，即 $C h_b$。对独立的钉位逐个揭示，其鞅差绝对值至多 $Ch_b$，条件方差之和至多 $C b^2 p h_b^2$。Bernstein 鞅界给
$$
 \Pr_I\{m_v(I)<c_2 s_b/2\}
   \le \exp\!\left[-\frac{c_5}{\sqrt{d_{Cb}}
                    (b^2h_b^{3/2}+\sqrt{h_b})}\right]               \tag{5a}
$$
于全高斯的充分大好半径。右边小于 $\exp[-b^{1/4-o(1)}]$，钉数以趋一概率为 $O(b^2s_b)=b^{5/4+o(1)}$。同一张钉表还可同时用于 $|v_\parallel|_\infty\le b/8$、$b\le v_3\le9b/8$ 的全部站。让源窗在 $v$ 正下方的同一小横距内移动，全部磁腿的 $\ell^1$ 距仍小于 $3b$，公共体窗可固定覆盖所有平移。每个新中心正下方的一枚宽 $\asymp b$ 小片仍容于 $P_b$，再对 $O(b^3)$ 个站作并合即可。

## 只量全格一枚面站的磁功上盖

在整个原格施均匀场 $H\ge0$，在整张 $\Pi=\{x_3=0\}$ 再施均匀面场 $s\ge0$，记深度 $k$ 的磁化为 $m_k(s,H)$、体均匀磁化为 $m_c(H)$。置 $W(H)=p_c(H)-p_c(0)$，并以同一枚面站的两个实场读数定义
$$
  B_s(H)=\int_0^s[m_0(\lambda,H)-m_0(\lambda,0)]\,d\lambda .
$$
对任意有限正钉片 $P_L$，$m_b(L)=\langle\sigma_v\rangle_{\mathbb H,c,P_L=+}$ 满足
$$
   m_b(L)\le\inf_{H>0}
        \left[\frac{W(H)}{H}+\frac{B_c(H)}{(2b-1)H}\right] .         \tag{6}
$$
对有限场读数 $M_b(s)$，相应上盖为 $W(H)/H+B_s(H)/[(2b+1)H]$。因此在一列好半径，只要取 $m_c(H_b)=\sqrt{h_b}$ 的真实体场有 $B_c(H_b)\le C b H_b\sqrt{h_b}$，(6) 与 (1) 就推出非高斯子列。这只是一个面站从零面场到 $c$ 的实际磁功差。

为证，把硬片扩大至整个第零层并将其移除。其对第一内层的场恰为 $c$，所以增域至全格后 $m_b(L)\le m_{b-1}(c,0)$。直接施有限场时 $M_b(s)\le m_b(s,0)$，这里 $m_b(s,0)$ 指上述全格剖面。横向平移保持该原态，法向沿两站的中垂镜比较场强，给 $m_k(s,0)$ 随 $|k|$ 非增。均匀场增至 $H$ 时，各站磁化只增。另一方面，有限柱上对面场磁功再作匀体场积分，按横面积除后，深度 $k$ 的被积项为 $m_k(s,H')-m_c(H')\ge0$。只保留任意固定个层，再取自由极限，就得
$$
  B_s(H)\ge\sum_{|k|\le n}\int_0^H
          [m_k(s,H')-m_c(H')]\,dH'
       \ge(2n+1)[H m_n(s,0)-W(H)] .
$$
面场积分的有限面积平均收敛至定义中同一面站的读数。可先固定法向厚度取横向极限，再耗尽上下两端，保留下来的格层始终在内部。选 $n=b-1$ 或 $b$ 即得所述上盖。

## 让弱面场与真实体磁化同步

在均匀原格 $\beta,H$ 取体磁化 $\mu>0$，另给第零层场 $s$，记其磁化剖面为 $m_k^{\beta,H}(s)$。每面积超额磁化为 $\mathcal A_s(\beta,H)=\sum_{k\in\mathbb Z}[m_k^{\beta,H}(s)-\mu]$。对于 $\beta\ge c,H\ge0$ 取正相（包括 $\beta=c,H>0$），以下结论都适用。在 $\beta<c$ 的实场楔 $H\ge6(c-\beta)$ 也适用，因为这时每一站在其余格点有序耦合下的条件场支配 $c,0$ 并保留同一正面场。

令 $\mathcal R$ 是 $q(3b)\ge c_0h_b$ 的好二幂集合。所有这些半径可对同一真实 $(\beta,H,s)$ 一起计费：
$$
    \mathcal A_s(\beta,H)\ge
       c_6\sum_{b\in\mathcal R} b
            [c_1s e^{-C_1 d_{Cb}s^2/h_b}-\mu]_+ .                   \tag{6a}
$$
每个尺度只用 $b/2<|k|\le b$ 的格层，深端在该场的磁化至少是 (1) 中原半空间的值。故尺度之间没有重复收费。(6a) 在振荡历程中也可直接用观察到的 $h_b$ 与 $q(3b)$ 配准。

若 $q(b)\asymp b^{-3/2}[\log(2+b)]^\alpha$、$\alpha>0$，以实际的 $\mu$ 选二幂 $r$ 使 $\sqrt{h_r}\asymp\mu$，例如取首次从上越过 $\mu$ 的半径。置 $D_r=\max\{d_{Cj}:r\le j\le r^2,\ j\text{ 为二幂}\}$。若原场所有子列高斯，则存在固定 $K,c_6>0$，对上述所有趋向 $\mu=0$ 的实温场都有
$$
    \mathcal A_{K\mu}(\beta,H)\ge c_6 r\mu D_r^{-2/3}
      \ge c_7\mu^{-1/3}[\log(1/\mu)]^{2\alpha/3}D_r^{-2/3}.         \tag{7}
$$
由于 $D_r\to0$，在这些状态中的任意一列，若同一读数有 $O(\mu^{-1/3}[\log(1/\mu)]^{2\alpha/3})$ 上盖，就可闭合。面场本身同时降到零。

事实上该分支的每个大 $b$ 都有 $q(3b)\ge c_0 h_b$。取 $K$ 足够大，再取足够小的固定 $a>0$，使二幂 $b\asymp a r D_r^{-2/3}$ 有 $K\mu\le\sqrt{h_b/d_{Cb}}$。验证时用 $\sqrt{h_b}\asymp b^{-3/4}(\log b)^{\alpha/2}$。$D_r^{-1}=r^{o(1)}$，故 $r\le b\le r^2$ 于充分大 $r$ 成立。由 (1)，$M_b(K\mu)\ge 2\mu$。在所选均匀状态再加同一整面场，深度 $|k|\le b$ 的每站磁化均至少为 $M_b(K\mu)$，其余超额皆非负。合计即证 (7)。

这项上盖检验也可以完全只读一枚面站。对于 $H>0$ 或 $\beta>c,H=0+$，有
$$
      \mathcal A_s(\beta,H)=
          \int_0^s\partial_H m_0^{\beta,H}(\lambda)\,d\lambda .       \tag{8}
$$
在有限柱中先对面场积分，再沿面平移，深度 $k$ 的各切向腿与面站对整个第 $k$ 层的匀体场响应相同。GHS 用未加面场时的同温截断磁腿支配，故在 $H>0$ 或严格有序正相可对可和的协方差作耗尽；零均匀场的导数取正侧。于是 (7) 考验的是固定一枚面站在 $0\le\lambda\le K\mu$ 的真实匀体场易感率积分。临界固定正片的磁化是否由 (6) 压到 $O(\sqrt{h_b})$，或这段弱场积分能否满足上述等幂上盖，仍待判定。[有序侧纯相截断磁腿的指数聚类](https://link.springer.com/article/10.1007/s00220-019-03633-y)
