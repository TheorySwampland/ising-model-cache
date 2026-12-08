# 平面双自旋窄带的最优有符号读数

沿用[跨面两窗](overlap-plane.md)的实际临界双副本。$Y_+,Y_-$ 分别是距平面 $\Pi$ 正比于 $R$ 的非负体窗重叠磁化，两枚窗的形状固定、非零、紧支且 Lipschitz 连续，记 $Y=Y_++Y_-$、$T_R=E Y_+Y_-\asymp R^6q(R)^2$。$q(r)=G(\lfloor r\rfloor e_1)$。在平面上选 $Z=\sum a_{uv}\sigma_u^1\sigma_v^2$，系数有限支撑且 $|u-v|_\infty\le w$。写 $P_{R,w}$ 为 $(EYZ)^2/[(EZ^2)T_R]$ 对所有实系数的上确界，$P^+_{R,w}$ 限制系数非负。对所有 $1\le w\le R$ 的整数宽度与充分大 $R$ 有
$$
 P_{R,w}\asymp P^+_{R,w}\asymp
 \frac{R^2q(R)^2}{\displaystyle\sum_{s=w,2w,\ldots,\,s\le R}s^2q(s)^2}.    \tag{1}
$$
常数不依赖带宽。分母末端添入 $s=R$ 仅改常数。此式使用仓内平面删键和原动量比较，容许中间尺度出现不规则振幅。

因而在 $p_*=3/2$ 分支，任意有符号预测在 $w=\lfloor R^\alpha\rfloor$ 处也只能捕获 $R^{\alpha-1+o(1)}$ 比例，$0\le\alpha\le1$，覆盖上批在有符号情形留下的 $\sqrt R$ 到 $R$ 的宽度。若 $q(r)\asymp r^{-p}$ 且 $1<p<3/2$，则该比例为 $\asymp(w/R)^{2p-2}$；在库仑包络 $q(r)\asymp r^{-1}$ 下为 $\asymp[1+\log(R/w)]^{-1}$。沿某列 $P_{R,\lfloor R^\alpha\rfloor}\ge cR^{-\beta}$ 时，(1) 与实际 $q(w)\gtrsim w^{-3/2}$ 给 $p_*\le 1+(\alpha+\beta)/2$。所需的原模型超端点信号仍待证明。

## 平面协方差的频率下盖

令 $H_s=\sum_{Q_s}G$、$J(s)=H_s/s\asymp s^2q(s)$。平面协方差的 Fourier 密度为 $S(k)=\int\widehat G(k,p)dp/(2\pi)$。对 $|k|\le C/t$、$t\ge1$ 有
$$
             S(k)\ge c J(t)\quad\text{几乎处处}.
$$
在小 $|k|$ 积分 $p\in[1/t,2/t]$，用 $\widehat G(\xi)\asymp H_{1/|\xi|}$ 即得（$C$ 固定）。有界 $t$ 时，用条件于奇或偶子格的单站正方差给平面协方差二次型的统一正下界。在 $1\le t\le s$，滑动红外及平面删键还给
$$
          c(s/t)^\epsilon\le J(s)/J(t)\le C(s/t),\qquad\epsilon>0 .
$$
由严格下增长对二倍壳求和，还有 $\sum_{k\le 2r} kq(k)\le C J(r)$。在三维，[Duminil-Copin–Panis 定理 1.3](https://arxiv.org/abs/2404.05700) 给 $q(r)\gtrsim[H_{4r}+r\sum_{k\le2r}kq(k)]^{-1}$（固定倍径差由上述比较吸收）。分母至多 $C rJ(r)\asymp r^3q(r)$，即得阶段推论所用的 $q(r)\gtrsim r^{-3/2}$。

[原动量比较](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md) · [平面删键及增长估计 (1)](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

原信号矩阵写作 $h(u,v)=\sum_x(f_++f_-)(x/R)G(x-u)G(x-v)$。对与 $h$ 在允许带内相同的任一平方可和延拓 $F$，Plancherel 与带权 Cauchy–Schwarz 给
$$
             T_R P_{R,w}\le \int_{(\mathbb T^2)^2}
                        \frac{|\widehat F(k,l)|^2}{S(k)S(l)}
                                      \frac{dk\,dl}{(2\pi)^4}.          \tag{2}
$$
这里 $EZ^2$ 的精确乘子为 $S(k)S(l)$，故 (2) 对任意符号成立。

## 多尺度延拓

取光滑紧支 $\eta$ 在单位最大范数球上等于一，对每个二倍长度 $w\le s\le R$ 令 $F_s(u,v)=h(u,v)\eta((u-v)/s)$。置 $A_R=R^4q(R)^2$。格上有
$$
     \|F_s\|_2\le C A_R s,\qquad
     \|\Delta_{\rm lat}F_s\|_2\le C A_R/s ,                           \tag{3}
$$
$\Delta_{\rm lat}$ 为四个平面变量的格拉普拉斯算符。确实，在截断带内写 $r=R+|u|$，两窗的正法向深度使两条腿的长度都与 $r$ 可比。单条腿至多 $Cq(r)$，一步切向差分至多 $Cq(r)/r$，使用已发表的离点梯度及固定倍径比较。故 $|h|\le C R^3q(r)^2$。同一变量的二阶切向差分可把一阶差分依求和分部转至 $x$ 的窗口及另一条腿；上盖为 $C R^3q(r)^2[(Rr)^{-1}+r^{-2}]$。平移一步不会动到奇点。截断的第 $j$ 阶差分为 $O(s^{-j})$，遂有 $|\Delta_{\rm lat}F_s|\le C R^3 q(r)^2/s^2$，支撑稍扩大。最后对 $v$ 求和付 $O(s^2)$，对 $u$ 求和用 $\sum_{u\in\Pi}q(R+|u|)^4\le C R^2q(R)^4$。后者由 $J$ 的上增长界及 $q(r)\asymp H_r/r^3$ 得到。这就给出 (3)。[格点一阶梯度，§5.5](https://arxiv.org/html/1912.07973v4#S5.SS5)

在四维频率中按 $\max(|k|,|l|)\asymp t^{-1}$ 分二倍环，$1\le t\le R$，最后低频块含全部频率 $\lesssim1/R$。记频率投影为 $E_t$，有界的端点倍数均可并入常数。在每块上 $(S(k)S(l))^{-1/2}\le C/J(t)$。由 (3)，$\|E_t F_s\|_2\le C A_Rs\min(1,t^2/s^2)$（最低频块只用一）。因此
$$
 \|(S\otimes S)^{-1/2}\widehat{E_tF_s}\|_2
 \le C A_R\frac{s}{J(s)}
  \begin{cases}
      t/s,&t\le s,\\
      (s/t)^\epsilon,&t\ge s .
  \end{cases}                                                          \tag{4}
$$
可在 $t$ 和 $s$ 用两列不同起始相位的二倍长度，两指标之差的整数部分只改变固定因子。选 $F=\sum_s b_sF_s$，$\sum b_s=1$。对 (4) 的二倍尺度可和核用 Young 不等式，再对互不交的频率块求平方和，即得 (2) 的右侧至多 $C A_R^2\sum_s b_s^2s^2/J(s)^2$。取 $b_s$ 正比于 $J(s)^2/s^2$，得到 (1) 上盖。

下界用原来的正权构造。在边长 $R$ 的平面方块内布置 $N\asymp(R/w)^2$ 个边长至多 $w/3$、中心间距约 $w$ 的小方块。对每块取两副本平均磁化的乘积，再全部相加。其与 $Y$ 的协方差至少 $cNR^3q(R)^2$。由[窄带方差 (3)](overlap-plane.md)，其方差至多 $CNw^{-2}\sum_{s=w,2w,\ldots,\,s\le R}s^2q(s)^2$，将中心间距按二倍环分组即可。代回 $T_R$ 即给相反方向；$w=1$ 取单站。指数结论直接对真实壳和估价。

## 固定带宽的首项

若 $p_*>1$，则 $G|_\Pi\in\ell^2$。对固定带宽 $w\ge0$ 记平面偏移集合 $D=\{d:|d|_\infty\le w\}$，定义有限正定矩阵
$$
 M_{de}=\sum_{z\in\Pi}G(z)G(z+e-d),\qquad
 C_w=\mathbf1^TM^{-1}\mathbf1 .
$$
写 $b_R(u)=E[Y\sigma_u^1\sigma_u^2]$，则原有符号最优值有真正渐近
$$
              P_{R,w}=(C_w+o(1))\sum_{u\in\Pi}b_R(u)^2/T_R .           \tag{5}
$$
对组变量 $\sigma_u^1\sigma_{u+d}^2$ 作同时平移的二维 Fourier 变换。其协方差矩阵符号 $M(k)$ 的第 $de$ 项为绝对可和核 $G(z)G(z+e-d)$ 的 Fourier 系数和；故 $M(0)=M$ 且在零频连续。平面单副本协方差的统一谱下盖经张量积及限制仍给 $M(k)\succeq cI$。由频率变分，精确最优值乘 $T_R$ 为信号向量 $h(u,u+d)$ 的 $M(k)^{-1}$ 范数平方。有限支撑系数在此变分中稠密，因为固定 $w$ 时 $M(k)$ 上下皆有界。离点梯度使该向量与 $\mathbf1 b_R$ 的相对 $\ell^2$ 误差至多 $C_w'/R$，并给 $\|\nabla b_R\|_2\le C R^{-1}\|b_R\|_2$；这里 $\|b_R\|_2\asymp R^4q(R)^2$，下盖取水平距离至多 $R$ 的原站。其相对 Fourier 质量遂集中到零频，得到 (5)。

特别地，若 $G(x)\sim A|x|^{-p}$ 方向一致、$1<p<3/2$，令 $f=f_++f_-$，则
$$
 \lim_{R\to\infty}R^{2p-2}P_{R,w}
 =A^2 C_w
 \frac{\displaystyle\int_{\mathbb R^2}
       \left[\int_{\mathbb R^3}f(x)|x-(z,0)|^{-2p}\,dx\right]^2dz}
      {\displaystyle\iint f_+(x)f_-(y)|x-y|^{-2p}\,dxdy}.            \tag{6}
$$
正深度排除了分母和内积分的近点奇性，外平面远尾以 $|z|^{-4p}$ 支配。取 $w=0$ 时 $C_0=(\sum_\Pi G^2)^{-1}$ 是可单独测量的原格常数。该式保留绝对振幅。(1) 也适用于尚无空间指数极限的情形。
