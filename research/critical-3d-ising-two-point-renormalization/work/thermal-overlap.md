# 暖泡的两温重叠与原热增量的平方预算

沿用真实易感率温钟 $g_v(x)=G_{\beta(v)}(0,x)$、$D_v=g_{2v}-g_v$，定义 $B(v)=\sum_x g_v(x)^2$、$B_c(r)=\sum_{|x|_\infty\le r}g_c(x)^2$。各种内积都在原格 $\ell^2$ 中进行。下面先把同一暖泡展开成不同温度的正增量，再比较该展开与临界平方磁腿在空间中的分布。[两温正增量和热钟逆](thermal-secant.md)

## 全部真温度的预算

设 $1\le U<V$，$V/U=2^n$，$w_j=2^jU$、$0\le j<n$。存在原模型常数 $C$，使
$$
 \sum_j\|D_{w_j}\|_2^2
 \ \le\ \|g_V-g_U\|_2^2
 \ \le\ C\log(2+B(V))\sum_j\|D_{w_j}\|_2^2+C.                      \tag{1}
$$
更明确地，间隔超过 $k$ 个倍增的交叉项总和至多 $C n B(V)^2\,2^{-k}$。这使不同温度的平方费用可加到整个磁泡，只付随实际暖泡增长的对数。

为证，同温 Lebowitz 两腿上盖和 Cauchy–Schwarz 给 $\sup_x\partial_\beta G_\beta(x)\le C B(\chi_\beta)$。Aizenman–Fernández 给近临界 $\chi'(\beta)\ge c\chi^2/B(\chi)$；有界初段可增大常数。因此
$$
 \|D_w\|_\infty\le C B(2w)^2/w,\qquad
 0\le\langle D_v,D_w\rangle\le C(v/w)B(2w)^2\quad(1\le v\le w).    \tag{2}
$$
近间距处用 $2\langle D_i,D_j\rangle\le\|D_i\|_2^2+\|D_j\|_2^2$，每个 $i$ 至多收 $2k+1$ 笔。远间距处固定较晚的指标，对几何比求和得上述交叉上盖。由暖内区比较，$B(V)\ge c B_c(V^{1/16})\ge c'\log V$ 于充分大的 $V$；小 $V$ 并入常数。取 $k=\lceil 4\log_2(2+B(V))\rceil$ 足使远项有界，正性给另一方向。[内区逐点比较 (6)](thermal-drift.md) · [平方泡下盖与暖热微分](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

令 $\mathcal A(W)=(\log W)^{-1}\int_1^W\|D_w\|_2^2\,dw/w$。对每个充分大的 $V$，
$$
   \int_1^{2V}\|D_w\|_2^2\,\frac{dw}{w}
          \ge c\frac{B(V)}{\log(2+B(V))}.
                                                                         \tag{3}
$$
对起点 $u\in[1,2]$ 取最大整数 $n$ 使 $2^nu\le V$，再多取一段使末温钟在 $[V,2V]$。此时 $\|g_{2^{n+1}u}-g_u\|_2^2\ge (\sqrt{B(V)}-2)^2$ 当 $B(V)\ge4$。应用 (1) 时，若 $B(2V)$ 远大于 $B(V)$，也可直接使用**该格实际末温钟** $Y=2^{n+1}u$ 的 $(\sqrt{B(Y)}-2)^2/\log(2+B(Y))$ 下盖；它对各起点一致至少为 $cB(V)/\log(2+B(V))$。以 $du/u$ 积分，右端的温格区间逐一拼接，所有增量起温钟均在 $[1,2V]$，即得 (3)。同样由 $D_w=\int_w^{2w}\partial_tg_t\,dt$ 的平方 Jensen，(3) 的下界也适用于常数倍的 $\int_1^{4V}\|w\partial_wg_w\|_2^2\,dw/w$。这里 $\partial_wg_w$ 正是两磁根在真流中分离时的位移概率律。

该预算有不依赖正则变化的原模型历史后果。对每个充分大的截止 $Y$，$s=\log\log Y$，
$$
   \log\!\left(2+\sup_{2\le W\le Y}\mathcal A(W)\right)
                          \ge c\sqrt{s\log s}.                        \tag{4}
$$
取 $X=\lfloor (Y/2)^{1/16}\rfloor$，在 $r\le X$ 上选取已知标记平方泡给出的纪录 $\log(2+B_c(r)/\log(2+r))\ge c_0\sqrt{s\log s}$。在 $V=r^{16}$ 用暖内区比较得 $B(V)\ge c B_c(r)$；如内区的范数约定需固定倍率，将 $V$ 换为 $(C r)^{16}$，同比缩小 $X$。设 $z=B(V)/\log V$。把 (3) 除以 $\log(2V)$ 给出 $c z/\log(2+B(V))$；分母至多 $C[1+\log(2+z)+s]$。在所选纪录 $z$ 至少为 $\exp(c_1\sqrt{s\log s})$，缩小常数即得 (4)。这里增长的是从温钟起点到 $W$ 的对数平均。[标记平方泡的原历史界](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

还可用两个分开的温区直接排除空间端点。固定 $0<a<s<t<b$，写 $Z_V=\langle g_{V^s}-g_{V^a},g_{V^b}-g_{V^t}\rangle$。对所有大 $V$ 有
$$
    0\le Z_V\le V^{s-kt+o(1)},\qquad k=(p_*/(3-p_*))^2 .             \tag{4a}
$$
第一段增量的 $\ell^1$ 范数小于 $V^s$，第二段增量的 $\ell^\infty$ 范数由真实全格温差 (2) 上盖为 $V^{-kt+o(1)}$。因此只要这个正交叉项在一列上有固定正下界，就有 $p_*\le 3\sqrt{s/t}/(1+\sqrt{s/t})<3/2$。当 $p_*=3/2$ 时两段交叉项至多为 $V^{-(t-s)+o(1)}$，这里无需用总泡归一。[全格原温差 (2)](thermal-secant.md)

## 空间边际对两温暖泡的约束

若 $p_*=3/2$，取 $s>0$、$0<\epsilon<s$。对全部 $w\ge V^s$ 一致地有
$$
 B_c(V^{2(s-\epsilon)/3})-o(1)
 \ \le\ \langle g_{V^s},g_w\rangle\
 \le\ B_c(V^{2(s+\epsilon)/3})+o(1).                                \tag{5}
$$
内区逐点损失 $\sup_x(g_c-g_{V^s})\le V^{-s+o(1)}$ 来自全格温差估计；半径 $V^{2(s-\epsilon)/3}$ 的临界磁量至多 $V^{s-\epsilon+o(1)}$。相乘即付内区两条腿换暖的绝对损失。外区 $\xi_{\beta(V^s)}\le V^{2s/3+o(1)}$；正轴谱与 MMS 给 $g_{V^s}(x)\le e^{-c|x|_\infty/\xi}q_c(\lfloor|x|_\infty/2\rfloor)$ 于充分大距离，故外阈值以后即便另一腿取一，绝对总量也为 $o(1)$。最后用 $g_{V^s}\le g_w\le g_c$。[全格温差与端点长度 (2)、(4)](thermal-secant.md) · [正轴谱的同温指数尾 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

具体地，归一临界壳函数 $B_c(V^{2s/3})/B_c(V^{2T/3})$，固定 $0<s<T$。沿任何使此单调函数弱收敛的子列，记极限为 $F(s)$。在其连续点 $s$，(5) 使 $\langle g_{V^s},g_{V^t}\rangle/B_c(V^{2T/3})\to F(s)$ 对 $t\ge s$ 成立。由加减，端点为连续点的不交温区，其两个增量的内积除以同一泡后趋零，每个增量的平方范数给出相应的 $F$ 增量。特别若 $B_c(e^u)$ 对 $u$ 正则变化且指数为 $\gamma>0$，则 $F(s)=(s/T)^\gamma$。这个结论允许归一的平方磁腿在对数空间发生集中；对带原子的子列仅在所述连续点取值。

## 窄温区的绝对误差

若只假设 $q_c(r)\le C(1+r)^{-3/2}[\log(2+r)]^h$、$h\ge0$，置 $L=\log v$、$r_0=v^{2/3}$。则对全部充分大的 $v$ 及任意 $w\ge v$，
$$
   |\langle g_v,g_w\rangle-B_c(r_0)|
                       \le C_h L^{2h}\log L.                          \tag{6}
$$
先证明一个加权绝对误差 $\sum_xg_c(x)|g_v(x)-g_c(x){\bf1}_{|x|_\infty\le r_0}|\le C_h L^{2h}\log L$。暖泡与自由宿主估计给 $\|g_c-g_v\|_\infty\le C v^{-1}L^{4h+2}$，该上盖只用对空间磁腿的一侧假设。取 $r_-=r_0 L^{-2h-2}$，这里的总代价至多 $C v^{-1}L^{4h+2} r_-^{3/2} L^h\le C L^{2h}$。另一方面近临界轴向长度的原界给
$$
 \xi_{\beta(v)}\le C[v^{2/3}+
                 (v\sqrt R P_R+v^2/R)^{1/2}],
 \qquad P_R=R^{-1/2}\sum_{j\le R}(j+2)q_c(j).
$$
由 $P_R\le C[\log(2+R)]^h$，取 $R=v^{2/3}L^{-2h/3}$ 得 $\xi_{\beta(v)}\le C v^{2/3}L^{h/3}$。令 $r_+=r_0 L^{h/3+1}$，在 $r_+$ 以外逐二幂壳将一根暖磁腿作上述指数削减，再用两根临界磁腿上盖；所得总量至多 $C L^{2h}\sum_{j\ge0}(1+j)^{2h} e^{-c2^jL}$。在 $[r_-,r_+]$ 上用 $g_c^2$ 求和，只需 $C_h L^{2h}\log L$。这证明了加权误差。对 $g_v^2$ 和 $g_vg_c$ 各自求和，二者与 $B_c(r_0)$ 的差分别至多两倍、一次该误差，夹住任意 $w\ge v$ 即得 (6)。[全格绝对温差的对数上盖](thermal-secant.md#同一温度对上的四份位移重合) · [按任意 $R$ 优化轴向长度 (3)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

再假设临界轴向有同阶下盖，即 $q_c(r)\asymp r^{-3/2}(\log r)^h$。取充分大的固定 $K$，对每个充分大 $v$，令 $n=\lceil K\log_2 L\rceil$、$w=2^n v$。MMS 下盖和壳计数给 $B_c(w^{2/3})-B_c(v^{2/3})\asymp n L^{2h}$，下界常数独立于固定 $K$（容许起始温钟依赖 $K$）。由 (6) 展开平方，端点和交叉项的总误差为 $C_h L^{2h}\log L$；选大 $K$ 得
$$
  \|g_w-g_v\|_2^2\asymp n L^{2h},\qquad
  \frac1n\sum_{j=0}^{n-1}\|D_{2^jv}\|_2^2
                      \ge c_h\frac{L^{2h}}{\log L}.                  \tag{7}
$$
第二式使用 $\|\sum_j D_{2^jv}\|_2^2\le n\sum_j\|D_{2^jv}\|_2^2$。因此每一个 $[v,2v(\log v)^K]$ 都有常倍温钟的平方增量满足 $\|D_u\|_2\ge c_h(\log v)^h/\sqrt{\log\log v}$。对每个 $h>0$，这个候选轨迹要求相应增长在各窄温区重现。当前下盖仍为温钟的次幂，原模型 $\lambda(2)>0$ 与固定振幅尚未由此确定。[严格空间幂的平方增量门槛 (1)](thermal-secant.md)

若进一步在所有方向有 $g_c(x)\sim A|x|_2^{-3/2}(\log |x|_2)^h$，则两枚真温度还能读取该候选渐近的系数。取 $w=v\exp[(\log\log v)^2]$，有
$$
 \lim_{v\to\infty}\frac{\|g_w-g_v\|_2^2}
                   {(\log v)^{2h}(\log\log v)^2}
            =4\pi(2/3)^{2h+1}A^2.                                    \tag{8}
$$
在 (6) 的泡差中，把两端立方换成欧氏球只付 $O((\log v)^{2h})$。欧氏壳体的临界平方质量渐近于 $4\pi A^2\int_{v^{2/3}}^{w^{2/3}}(\log r)^{2h}dr/r$。可按单位格胞积分误差估计，光滑径向上盖的格胞相对误差为 $O(v^{-2/3})$，两端厚常数边层也可忽略。由于 $\log w/\log v\to1$，这个积分给出 (8) 所写主项，而 (6) 的绝对误差比主项小 $O(1/\log\log v)$。轴向若有同一正则变化渐近，方向一致的输入可由既有旋转极限与梯度反演取得。[正则轴向二点的空间积分与旋转极限](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)
