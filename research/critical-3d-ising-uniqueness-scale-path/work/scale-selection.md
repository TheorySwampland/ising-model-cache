# 弱磁场的压力积分与库仑振幅

设一条实际磁切线的均匀体积压力为 $p$，$p(1)<\infty$，其 Källén–Lehmann 质量谱在零处有权重 $z>0$。采用[原格四点缺口的相对尺度和 (5)](../../critical-3d-ising-spde/work/quartic-window.md)，得到
$$
 \int_0^1\left({h^{6/5}\over p(h)}\right)^{5/2}{dh\over h}<\infty .       \tag{1}
$$
在原窗归一化下，只要 $z$ 有共同正下界，积分就有共同上界。若切线还无接触项且质量谱总重有限，则 (1) 的上限可改为 $+\infty$。这包括[饱和区间内部选出的有限压双向自由场轨道](recurrent-spectrum.md)。这里沿用所引原格四点和估计的研究地位，不使用反泡图下界。

于是对每条这样的切线，
$$
 \limsup_{h\downarrow0}\frac{p(h)}{h^{6/5}(\log(1/h))^{2/5}}=\infty .
$$
更精确地，只要正函数 $b(v)$ 满足 $\int^\infty b(v)^{-5/2}dv=\infty$，就不能在全部充分小的 $h$ 有 $p(h)\le C h^{6/5}b(\log(1/h))$。对上述双向分支，在强场端同样成立，变量换为 $v=\log h$。这些结果约束实际场切线，却未断言带正零质量原子的有限压切线一定存在。

## 用真实磁化窗作强度换元

在该切线取固定非零正平台光滑紧支窗 $0\le f\le1$，用 $Y_s=X(f(\cdot/s))$、$V_s=E Y_s^2$、$D(s)=-\kappa_4(Y_s)/V_s^2$ 记其磁化、方差及归一化缺口。把 $f$ 的支撑放入一枚边长 $C_f$ 的立方，正源单调性和[正盒磁压的上确界公式](bulk-magnetic-profile.md)给
$$
 \log Ee^{hY_s}\le C_f^3 s^3 p(h),\qquad
 V_s\ge c_f z s^5 .
$$
第二式只留库仑原子在该窗的方差，所有尺度有效。另一方面，[正源 Lee–Yang 乘积](crossover-zero-window.md)给全实轴下界 $\log Ee^{hY_s}\ge h^2V_s/2-D(s)h^4V_s^2/24$。

记 $j(s)=s^{-2}\widehat C(e_1/s)$，其中 $C$ 是该切线的完整位移协方差。由正谱公式 $j(s)=d/s^2+\int(1+s^2m^2)^{-1}\rho(dm)$ 非增，且 $V_s\asymp_f s^5 j(s)$。相对尺度和传给切线后，在任意 $A>0$ 都有
$$
 \int_A^\infty j(s)^2 D(s)\,{ds\over s}\le C_f j(A)^2 .               \tag{2}
$$
具体在实现切线的半径 $r_i$ 上考察原区间 $[Ar_i,B r_i]$。原轴谱 $s^{-2}S(s^{-2})$ 与 $s^{-2}\chi_s$ 共同可比；在固定倍率窗内将前者除以 $r_i^{-2}S(r_i^{-2})$ 后，依[归一轴谱公式](recurrent-spectrum.md)局部一致趋于 $j(s)/j(1)$（此处 $s$ 为倍率）。原四点和允许在固定可比的窗与半径之间迁移：用有限个平移的正平台盖住目标窗，由正四次缺口的四槽 Hölder 不等式求和，再用磁化率倍增比较各窗方差。这同时把原估计所用的固定平台换成 $f$，并将原二幂点的上盖传到各相邻实半径。于每个固定倍率场律和四阶矩均收敛，故可先对 $A\le s\le B$ 取极限（或用 Fatou），再取 $B\to\infty$ 得 (2)。[正窗覆盖及累积量界](../../critical-3d-ising-spde/work/separated-deficit.md)

在 $s\ge1$ 范围，题设的窗校准使 $j(1)\asymp_\psi1$，因而 $0<z\le j(s)\le C_\psi$。于是 $V_s\le C_f s^5$ 且 $\int_1^\infty D(s)ds/s\le C_f/z^2$。无接触且总谱重有限时，这两种上盖均延至所有 $s>0$，用 $j(0+)=\rho([0,\infty))$ 代替 $j(1)$。由此可用真实 Binder 缺口支付一整段外场的费用。

置 $u(h)=K\sqrt{p(h)}/h$，$K$ 固定且足够大，使 $C_f^3 u^3p(h)\le h^2 V_u/4$。此处 $K$ 只需依赖 $f,z$ 的下界。在弱场证明里也要求 $u(1)\ge1$，可以统一做到，因为 $p(1)$ 由单位立方磁化的正方差下界及零场对称性给共同正下界。GHS 给 $1\le h p'(h)/p(h)\le2$，故 $u$ 非增且在 $h>0$ 可微。在相应范围内，Lee–Yang 上述下界和 $V_u\le C u^5$ 得
$$
 B(h):={h^3\over p(h)^{5/2}}\le C D(u(h)).
$$
即使 $u$ 在某段几乎不变，也无需除以它的导数。直接微分得
$$
 B(h)(-d\log u)=\tfrac25 B(h)d\log h+\tfrac15 dB(h).
$$
将左侧用 $CD(u)(-d\log u)$ 盖住并换元，以 (2) 控制。端点的 $B$ 也由 $D\le 2$ 的统一上盖控制。在任一紧强度区间先积分，再扩大区间，即得 (1) 及双端版本。

(1) 对同一条场的体积大偏差率还有直接含义。对 $p^*(m)=\sup_h(hm-p(h))$，有
$$
 \int_0^{p'(1)}\sqrt{p^*(m)/m^6}\,{dm\over m}<\infty .               \tag{3}
$$
双端版本可积至无穷远。零场尖点以下的对偶率恒零。其余区间换元 $m=p'(h)$，由严格凸性、超线性与 GHS 磁化凹性，有 $0\le d\log m\le d\log h$、$m\ge p(h)/h$。在 $p^*(m)\le mh$ 中代入，得 $\sqrt{p^*(m)}/m^3\le h^3/p(h)^{5/2}$，遂得所述。特别地，在零附近不可能始终有 $p^*(m)\ge c m^6/(\log(1/m))^2$。

## 原均匀压力的对数上盖如何限制原二点振幅

不用预选任何场切线。令 $P(h)$ 为真实格点均匀磁压增量，$J_R=R^{-2}S(R^{-2})\asymp\chi_R/R^2$。若有 $\lambda\in\mathbb R$、$C<\infty$ 使所有小正场均满足
$$
                       P(h)\le C h^{6/5}(\log(1/h))^\lambda ,
$$
则在全部大半径，
$$
 J_R\le C'\left[1+\int_2^{\log R}v^{-5\lambda/2}dv\right]^{-2/3}.
                                                                        \tag{4}
$$
尤其在 $\lambda=0$ 得 $(\log R)^{-2/3}$，在 $\lambda=2/5$ 得 $(\log\log R)^{-2/3}$。这项推论只在上述原磁压条件下使用。它与 (1) 中沿一条切线定义的 $p$ 有不同极限顺序。

证明取 $R=2^j$、原未归一化窗 $Y=\sum f(x/R)\sigma_x$，$V\asymp R^3\chi_R$。正源单调及原盒的棋盘或平铺 FKG 上盖给 $\log E e^{hY}\le C_f R^3 P(h)$。取 $h_j=L (1+j)^{5\lambda/4}\chi_R^{-5/4}$，$L$ 为充分大的固定数。$cR^{4/3}\le\chi_R\le CR^2$ 保证 $\log(1/h_j)\asymp j$。所设磁压上盖于是给 $\log E e^{h_jY}\le h_j^2V/4$，因为 $h_j^{4/5}\chi_R=L^{4/5}(1+j)^\lambda$。同一 Lee–Yang 下盖给原格距 Binder 缺口
$$
        D_{2^j}\ge c/(h_j^2 V)\ge c J_{2^j}^{3/2}(1+j)^{-5\lambda/2}.
$$
原四点尺度和 (5) 从每个晚 $a$ 起便给
$\sum_{j\ge a}J_{2^j}^{7/2}(1+j)^{-5\lambda/2}\le C J_{2^a}^2$。从固定晚起点把非增的 $J$ 按值划入 $2^{-l-1}J_{2^{a_0}}<J\le2^{-l}J_{2^{a_0}}$。从每段首个实测二幂点应用此和，该段中 $\sum(1+j)^{-5\lambda/2}\le C (2^{-l}J_{2^{a_0}})^{-3/2}$。加到终点所在段是以最后一项控制的几何和，从而得到 (4)。用 $J$ 的单调性补充二幂之间的全部实半径。
