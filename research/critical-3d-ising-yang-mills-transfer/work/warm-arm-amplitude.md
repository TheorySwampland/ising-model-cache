# 在原无序侧的指数相关长度比较两种边界磁量

取三维最近邻 Ising，$c=\beta_c$，$c/2\le\beta<c$，全格轴向指数相关长度为 $\xi=\xi_{\rm ax}(\beta)$。记 $V_\beta(r)$ 为自由半盒底面中心到其侧面和顶面的出口磁通，$p_\beta^+(l)$ 为全正外围立方的中心磁化。$u_a=\sum_{Q_a}G_c$、$h_a=u_a/a^3$ 取原临界全格的读数。在有限格尺度 $a$ 上以 $\lambda$ 表示[远体层估计 (1)](thermal-aperture-length.md)中临界体胞的首 Lee–Yang 零点方差份额上盖。特别可用 $\lambda=C\sqrt{d_{Ca}}\le1$，其中 $d_{Ca}$ 是原光滑宽窗的方差归一负四阶。这里只在该上盖足够小时采用这个选择。

对每个充分大的 $a$，每个整数 $r,l\ge1$，有
$$
 a^2\sqrt{h_a}\, V_\beta(r)p_\beta^+(l)
 \ \ge\
 \frac{c_1}{\sqrt\lambda}
 \left(\frac{a}{a+\xi\log(e/\lambda)}\right)^2
 e^{-(r+l+3)/\xi}
 \frac{1-e^{-a/\xi}}{a(1-e^{-1/\xi})}.                              \tag{1}
$$
此处 $\beta$ 无需落在任何临界窗的半方差温带内；$\beta$、$r$、$l$ 也可完全由无序侧的实际读数选择。令 $a=\lceil\xi\rceil$，便得到
$$
 a^2\sqrt{h_a}
 \left(\inf_{r\ge1} e^{r/\xi}V_\beta(r)\right)
 \left(\inf_{l\ge1} e^{l/\xi}p_\beta^+(l)\right)
 \ \ge\ \frac{c_2}{\sqrt\lambda[\log(e/\lambda)]^2}.                 \tag{2}
$$
这里两个下确界可分别选尺度，使用同一个温度。若所有磁场子列高斯，沿**每列** $\beta\uparrow c$，(2) 右侧均至少按 $d_{Ca}^{-1/4}/[\log(e/d_{Ca})]^2$ 发散。若首零点份额上盖可取 $C d_{Ca}$，则此幂为 $-1/2$。结论容许临界两点振幅振荡。

## 正壁前留一层真实磁传递

设 $p^{\rm pl}_\beta(t)$ 为自由半空间硬正底壁在深度 $t$ 的磁化，$T_\beta(j)$ 是同一半空间零场中从一枚底站到第 $j$ 整层的磁两点和。对 $N\ge l+1$，
$$
 p^+_\beta(N)\le6p^{\rm pl}_\beta(N+1)
        \le 6\beta\,p^+_\beta(l)\,T_\beta(N-l-1).                    \tag{3}
$$
先将立方的真实正外围写成六面的非负邻场。GHS 逐面上盖总磁化，将每个单面的其余自由方向增域到半空间，再补齐钉正平面，得第一界。对真正的硬正平面，从深度 $N+1$ 的站向下切一次，只保留深度至少 $l+2$ 的自由半空间作切割的内域。每枚出边后端均在深度 $l+1$，其磁化至多为 $p^+_\beta(l)$，由该站周围不含硬壁的立方及正外围比较。其前端至探针的自由行和恰为 $T_\beta(N-l-1)$，用到了切向平移。Simon–Lieb 给第二界。可先在大有限自由宿主中给外正源接鬼点再耗尽；固定无序温度的平面磁核可和。[正壁移层与有限正面场](positive-wall-displacement.md) · [同温半空间的平面磁核 (5)–(6)](thermal-aperture-length.md)

将 (3) 用于远体层下盖中的 $N=n-r-2$。$r,l,a,\beta$ 已经固定，远带高度 $n$ 还可任意选择。写 $j=n-r-l-3$。真实半空间满足 $\lim_{j\to\infty} j^{-1}\log T_\beta(j)=-1/\xi$。任给 $\eta>0$，序列 $e^{(1/\xi+\eta)j}T_\beta(j)$ 在无穷远趋于无穷。因此在任意远尾上都有一个达到该尾最小值的 $j$，且
$$
 T_\beta(j+k)\ge e^{-(1/\xi+\eta)k}T_\beta(j)
           \qquad(k\ge0).                                           \tag{4}
$$
选 $n=j+r+l+3$。在该温度与该高度，(3) 上盖所用的 $T_\beta(j)$，与远带 $[n,n+a)$ 逐层下盖所用的 $T_\beta(n+i)$ 均为**同一份暖自由磁核**。用 (4) 对 $0\le i<a$ 求和并约去 $T_\beta(j)>0$，让 $\eta\downarrow0$，几何和即为 (1)。$\eta$ 变化时可以重选 $j$，其大小不会出现在 (1) 中。整个消去不要求不同边界磁源的传递振幅相同，也无需 $T_\beta$ 自身有正谱。

## 未改临界场的判据

若在一列实际无序温度 $\beta\uparrow c$，取 $a=\lceil\xi_{\rm ax}(\beta)\rceil$ 和一对任意实测半径 $r,l$，使
$$
    a^2\sqrt{h_a}\ e^{(r+l)/\xi}V_\beta(r)p_\beta^+(l)\le K,         \tag{5}
$$
则原精确临界场有非高斯子列。可直接令 $r=l=a$。确实 $a\to\infty$，若 $d_{Ca}\to0$，(2) 与固定 $K$ 矛盾。定量地，(5) 给 $\liminf d_{Ca}>0$ 于该温列，用已有的紧性和四阶一致可积性即可取得原场子列。[场极限与四阶辨认](bubble-four-point-bound.md)

在每个半值温带的好半径上，原有的下界给出更强的 $d_{Cb}^{-1/2}$。式 (2) 的作用是让原指数长度决定温度与空间的配准，并让两个真实边界量可以分开取其最小振幅。在此配准中，单有指数衰减会在 (4) 被约去；需要独立上盖的是 (5) 中实际留下的振幅。[半方差温带与振荡半径](bubble-wall-amplitude.md)

## 用真正的体至壁磁两点取代半盒出口

改从全格的一枚普通格站读取同一个远体层。定义 $A_\beta(j)=\sum_{v\in\mathbb Z^2}G_{\mathbb Z^3,\beta}(0,(v,j))$ 以及
$$
 Z_\beta=\lim_{j\to\infty}e^{j/\xi}A_\beta(j),\qquad
 w_\beta=\inf_{j\ge0}e^{j/\xi}T_\beta(j)/Z_\beta .
$$
$A_\beta(j)$ 的正转移表示支持在 $[0,e^{-1/\xi}]$，所以 $e^{j/\xi}A_\beta(j)$ 非增。全格两源分量必碰中间层，给 $A_\beta(j+k)\le A_\beta(j)A_\beta(k)$，从而 $1\le Z_\beta\le A_\beta(0)$。$Z_\beta$ 正是零横动量转移谱在谱顶的质量，这里只辨认该原子。[实际整层磁两点的两侧乘法界 (5)–(6)](thermal-aperture-length.md)

式 (2) 还能改用一枚仅由未加场**两点**确定的壁因子。在 $a=\lceil\xi\rceil$ 有
$$
 a^2\sqrt{h_a}
       \left(\inf_{l\ge1} e^{l/\xi}p_\beta^+(l)\right) w_\beta
 \ \ge\ \frac{c_3}{\sqrt\lambda [\log(e/\lambda)]^2}.                \tag{6}
$$
证明中，远体带只铺真温度的稀疏体胞，换成全格接收站后，同胞混合 Lee–Yang 上盖、跨胞的三种配对与指数求和均逐项成立。特别给这些胞施场所得磁化，在横移平均后至少为
$$
 \frac{c_4}{a^2\sqrt{h_a}\sqrt\lambda}
      \left(\frac{a}{a+\xi\log(e/\lambda)}\right)^2
      \frac1a\sum_{i=0}^{a-1} A_\beta(n+i).                          \tag{7}
$$
在原点四周取半宽 $n-1$ 的立方，里面没有场，故每个磁化均至多为 $p_\beta^+(n-1)$。对任意 $l\ge1,j\ge0$，取 $n=j+l+2$，用 (3) 将此上盖换成 $6\beta\,p_\beta^+(l)T_\beta(j)$。在 (7) 中每一项用 $A_\beta(n+i)\ge Z_\beta e^{-(n+i)/\xi}$。于是带内全部传播长度都可显式抵消；所有 $l,j$ 共用同一常数。取 $a=\lceil\xi\rceil$，对两项独立取下确界即证 (6)。

新因子也可直接同出口比较。从壁站切一枚半宽 $r$ 的真自由半盒，去往任一第 $n>r+1$ 层的磁腿。出边后端高度至多 $r+1$，余程的整层行和至多是全格 $A_\beta(n-r-1)$。固定 $r$ 让 $n\to\infty$ 遂有
$$
 w_\beta \le \liminf_{n\to\infty}\frac{T_\beta(n)}{A_\beta(n)}
       \le \limsup_{n\to\infty}\frac{T_\beta(n)}{A_\beta(n)}
       \le e^{(r+1)/\xi} V_\beta(r).                                \tag{8}
$$
因此 (6) 本身足以推出 (2) 在物理指数长度上的量级。沿某列暖温可选任一 $l$ 以及任一深度 $j$，用实测 $e^{j/\xi}T_\beta(j)/Z_\beta$ 上盖 $w_\beta$；也可独立估计 (8) 的远层比。若自由面易感率 $X_\beta=T_\beta(0)$ 有界，式 (6) 尤其给 $a^2\sqrt{h_a}\,p_\beta^+(a)X_\beta/Z_\beta\gtrsim \lambda^{-1/2}/[\log(e/\lambda)]^2$。分子和分母的相对振幅在原三维模型上仍待估计。
