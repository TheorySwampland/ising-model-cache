# 每个温差的首次转折与临界等温线

写 $t=\beta_c-\beta$、$f_\gamma(h)=m_\gamma(h)/h$、$d_\beta(h)=f_\beta(h)-f_\beta(2h)$。在平方边际分支，用精确临界的场定义 $b(t)$，使 $f_c(b(t))=(72t)^{-1}$。对任意固定 $\kappa>1/11$，可选 $0<q<1$，使每个充分小的 $t>0$ 都有
$$
 R_t=\frac{b(t)}{b(qt)},\qquad
 \frac{b(qt)}2\le w\le C_\kappa b(t) R_t^\kappa,\qquad
 d_\beta(w)-d_\beta(2w)\ge\frac{c_\kappa}{t(1+\log R_t)^2},
 \qquad H_1(\beta)\le w.                                               \tag{1}
$$
因此若临界实场的固定温差比读数 $b(t)/b(qt)$ 有界，前稿的近全密度结论便对每个这样的温差都成立。例如 $f_c$ 在零处正则变化、指数为 $-2/3$ 时，$b$ 的比值在所有充分小的温差上一致有界。更弱的两侧可比 $m_c(h)\asymp h^{1/3}(1+\log(1/h))^b$ 也足够，因为在固定大 $\lambda$ 下有 $f_c(h/\lambda)\ge q^{-1} f_c(h)$。[前稿的定比场窗与热见证](zero-window.md)

## 留给大场的差分预算

置 $h=b(t)$、$F=f_c(h)$、$N=\lceil\log_2 R_t\rceil\ge1$、$v=2^{-N}h$，所以 $b(qt)/2\le v\le b(qt)$。热 GHS 积分给
$$
 f_\beta(v)\ge [1/f_c(v)+6t]^{-1}\ge F/(q+1/12),\qquad
 f_\beta(h)\le F.
$$
记 $a_q=(q+1/12)^{-1}-1$。取 $q$ 足够小，使 $a_q>0$。从 $v$ 到 $h$ 的 $N$ 个二幂步中，有一个 $d_i=d_\beta(2^iv)\ge a_q F/N$，$0\le i<N$。过了 $h$ 的全部差分总和至多为 $F$。给定 $0<\delta<1$，在从 $h$ 起的 $J=\lfloor N/((1-\delta)a_q)\rfloor+1$ 个差分中，至少有一个 $d_j\le (1-\delta)d_i$，否则总和超过 $F$。从 $i$ 到 $j$ 的望远镜和给某个 $i\le k<j$ 满足
$$
 d_k-d_{k+1}\ge\frac{\delta d_i}{N+J}\ge c_{q,\delta}F/N^2 .
$$
因 $a_q\to 11$ 于 $q\downarrow0$，可以固定 $q,\delta$ 使 $[(1-\delta)a_q]^{-1}<\kappa$。取 $w=2^k v$，用 $2^N\le 2R_t$ 及上面的 $J$ 即得 (1)。这只需比较同温的三个连续场读数所生成的相邻差分；首次下降可以更早。

这份逐温差预算还有强平均控制。令 $T=\log(1/t)$、$X(T)=\log(1/b(e^{-T}))$、$A_q=\log(1/q)$，由临界磁化幂次有 $X(T)=3T/2+o(T)$。在固定起点 $T_0$ 以后，
$$
 \frac1{Y-T_0}\int_{T_0}^Y \log R_{e^{-T}}\,dT
 =\frac{\int_Y^{Y+A_q}X(T)dT-\int_{T_0}^{T_0+A_q}X(T)dT}{Y-T_0}
 \longrightarrow \tfrac32 A_q .                                      \tag{2}
$$
于是 $\log_+(H_1/b(t))$ 的一阶平均有界。若取上述有限网格中第一个满足所证余量的见证 $w$，则 $[t(d_\beta(w)-d_\beta(2w))]^{-1/2}$ 的一阶平均也有界。正则对数分支给 $X(T)=3T/2+O(\log(2+T))$，同一积分式在任意右端为 $Y$、长度远大于 $\log(2+Y)$ 的滑动温差区间也给这两项的统一平均上界。[临界等温线的上下盖](critical-zero-density.md)

## 用等温线的实测上盖换回匹配场

现在设 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$、$a\ge0$，置 $\ell=1+\log r$、$z=\chi/u_r$、$g=D/(r^3\chi^2)$、$A=gz^2$。若 $m_c(h)\le C h^{1/3}(1+\log(1/h))^b$ 于所有充分小的 $h$ 成立，则盒方差下盖要求 $b\ge 2a/3$。同温对一切充分近临界的热态有
$$
 g\gtrsim z^2\ell^{2a-3b},\qquad
 \frac{H_1}{h_0}\lesssim z^{-2}\ell^{3b/2-a}
      \left[1+\log_+\big(\ell^{3b/2-a}/z\big)\right]^{3/2}.           \tag{3}
$$
这仅用临界等温线的单侧上盖。取最小幂 $b=2a/3$ 时，右侧为 $Cz^{-2}[1+\log_+(1/z)]^{3/2}$，且 $A\gtrsim z^4$。因本来就有 $g\le C$，此条件下沿列得到入口 $A$ 正下界当且仅当 $z$ 有正下界。

事实上在 $h_b=\sqrt{6\chi/D}$，Lee–Yang Jensen 与增键单调性给 $m_c(h_b)\ge\chi h_b/2$。从而未使用等温线上盖前已有
$$
 \left[\frac{m_c(h_b)}{h_b^{1/3}(u_r/r^{3/2})^{2/3}}\right]^3
          \ge c\frac{z^2}{g}.                                        \tag{4}
$$
$\log(1/h_b)\asymp\ell$ 由端点幂次得到。(4) 即给 (3) 首项；若 $g/z^2\to0$，临界等温线在相应实际 $h_b$ 上必超过盒方差磁化尺度一个发散因子。

令 $U=C_1\chi^{-3/2}\ell^{3b/2}$，取 $C_1$ 大到使 $f_\beta(U)\le f_c(U)\le\chi/4$，而 $f_\beta(h_b)\ge\chi/2$。在二者间取二幂步，得到一个差分至少为 $c\chi/[1+\log(U/h_b)]$。如果首降尚未发生，此后的同网格差分必须维持该下界，但在 $y\ge U$ 又有 $d_\beta(y)\le f_c(y)\le C\ell^b y^{-2/3}$，直至固定的小场上端。于是 $H_1\le C U[1+\log(U/h_b)]^{3/2}$，恰如原预算。所需场上端趋零，因为 $U$ 仅在 $\chi^{-3/2}$ 上带对数幂。最后 $D\le C r^3\chi^2$ 给 $U/h_b\le C\ell^{3b/2-a}/z$，且 $U/h_0\asymp \ell^{3b/2-a}/z^2$。[全温度差分预算与场强定义](first-turn.md)

## 盒方差尺度的临界磁化与分离四点

同一临界实场读数还有一个直接的空间后果，无须先比较热磁化率比。对 $Q_k$ 的精确临界零场边缘分布，置 $S_k=\sum_{x\in Q_k}\sigma_x$、$n_k=|Q_k|$、$V_k=\langle S_k^2\rangle_c\asymp n_k u_k$、$B_k=-\kappa_4(S_k)/V_k^2$。若上述单侧上盖的幂为 $b$，则每个大 $k$ 有
$$
                      B_k\gtrsim (1+\log k)^{2a-3b}.                  \tag{5}
$$
更一般地，只需存在 $h_j\downarrow0$ 使 $m_c(h_j)/(h_j^{1/3}(1+\log(1/h_j))^{2a/3})$ 有界，就有一列 $k_j$ 在精确临界温度给出正的归一分离四点质量。因此若所有尺度的临界盒四阶亏损 $B_k\to0$，上述等温线比值必沿整个 $h\downarrow0$ 趋于无穷。

为证，给盒内施加均匀场 $h$、盒外保持零场。多元 Lee–Yang 定理及 Jensen 对该总磁化响应给
$$
 \frac{R}{1+R^2B_k/6}
 \le \frac{\langle S_k\rangle_{h1_{Q_k}}}{\sqrt{V_k}}
 \le \frac{n_k m_c(h)}{\sqrt{V_k}},\qquad R=h\sqrt{V_k}.             \tag{6}
$$
可在较大自由图中先用多元圆定理，盒外场取零由正场趋零得到，然后对固定 $k$ 耗尽取极限。盒内加场等于以 $e^{hS_k}$ 重加权；右界由恢复盒外的正场和 GKS 得到。$V_k\asymp k^{9/2}(1+\log k)^a$ 来自临界二点求和。

在 (6) 取 $R=K(1+\log k)^{(3b-2a)/2}$，此时 $\log(1/h)\asymp\log k$，右端至多为 $C R^{1/3}(1+\log k)^{b-2a/3}$。固定 $K$ 充分大使它小于 $R/2$，即得 $B_k\ge6/R^2$，证明 (5)。若仅沿 $h_j$ 有最小幂的上盖，选最小 $k_j$ 使 $h_j\sqrt{V_{k_j}}\ge K$。相邻方差之比有统一上界，故 $K\le R_j\le C K$，再次应用 (6) 得 $B_{k_j}\ge c_K$。反过来，若每个大 $k$ 有 $B_k\le C(1+\log k)^{-\gamma}$、$\gamma\ge0$，给定小 $h$ 取最小 $k$ 使 $h\sqrt{V_k}\ge(1+\log k)^{\gamma/2}$。仍有 $R\asymp(1+\log k)^{\gamma/2}$、$R^2 B_k\le C'$；(6) 遂给全部小场的 $m_c(h)\gtrsim h^{1/3}(1+\log(1/h))^{(2a+\gamma)/3}$。

最后，在 $B_{k_j}\ge c_K$ 的盒中舍去有两个端点距离至多 $\delta k_j$ 的四元组。以第一、二端点接近为例，GKS 给 $-u_4(x_1,x_2,x_3,x_4)\le G_{13}G_{24}+G_{14}G_{23}$。固定前两端后的和至多 $C u_{k_j}^2$，而近端对数为 $O(n_{k_j}(1+\delta k_j)^3)$。六种端对的总费用至多 $C(\delta+k_j^{-1})^3 V_{k_j}^2$。先固定小 $\delta$，后沿列取大 $k_j$，可保留至少 $c_K V_{k_j}^2/2$ 的分离四点质量。将缩放后的单位盒按远小于 $\delta$ 的固定网格划分，鸽巢及取子列给四个两两分离的固定子窗，归一质量有正下界。这是精确临界原自旋场的结论；它本身尚不能反推出热侧匹配场 $H_1/h_0$ 的一致上界。
