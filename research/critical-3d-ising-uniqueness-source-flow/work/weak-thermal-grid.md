# 在稀疏格层上微弱降低逆温可产生白噪声极限

取整数周期 $s\uparrow\infty$。在三组坐标面 $x_i\in s\mathbb Z$ 两侧各 $w=\lfloor\sqrt s\rfloor$ 格组成的层内，把两端都在层集合中的键从 $\beta_c$ 改为 $\beta_s=\beta_c-s^{-1/8}$，其余最近邻键保持 $\beta_c$。对所有充分大 $s$，这是严格正耦合的三维零场铁磁系统。变化的键只占 $O(s^{-1/2})$ 比例，每根的变化也趋零。

在尺度 $R$ 取 $s=s(R)\to\infty$、$s/R\to0$。令 $M_s$ 为一整个周期格胞的自旋和、$V_s=\operatorname{Var}(M_s)$，方差在上述周期环境的无限自由态中测量。则
$$
 V_s\asymp s^3\chi_s^c,\qquad
 \sqrt{\frac{s^3}{R^3 V_s}}\sum_x f(x/R)\sigma_x
       \ \Longrightarrow\ W(f),\qquad
 E[W(f)W(g)]=\int f g .
$$
这里是整个广义场的白噪声极限，所有固定混合矩收敛。若保留完整临界格的原规范 $b_R$，则方差至多为 $C_f\chi_s^c/\chi_R^c\to0$，全场趋零。这个构造说明，即使所有键都趋于原临界耦合，集中在面层上的热扰动也能决定磁场的极限。

## 穿过弱键层的二点上盖

用 $C=\prod_{i=1}^3[m_i s,(m_i+1)s)\cap\mathbb Z^3$ 表示一个格胞，$J$ 表示周期图。对任一由一个格胞或 $3^3$ 个格胞组成的立方体 $B$，$B$ 内与其边界的距离至多 $w-2$ 的格壳全部由弱键构成。设 $x$ 在 $B$ 内距边界至少 $w$，$y$ 在 $B$ 外。Simon–Lieb 不等式先沿 $B$ 出边应用，给出 $G_J(x,y)\le\sum_{uv\in\partial_E B} c_0 G_{J|B}(x,u)G_J(v,y)$，$u\in B$。再从 $u$ 对 $G_{J|B}(u,x)$ 沿厚 $\lfloor w/2\rfloor$ 的内壳应用同一式。内壳自由图中需走到其内表面的二点至多为同距的 $G_{\beta_s}$，另一个因子至多一。两次出边数各为 $O(s^2)$，故
$$
 G_J(x,y)\le q_s\sup_{v\in\partial^{\rm out}B}G_J(v,y),\qquad
 q_s=C s^4\sup_{\|z\|_\infty\ge w/2-3}G_{\beta_s}(z).
$$
该格图不等式对不齐次非负键的证明用相同的源流骨架在第一次离开指定集合处分解，只改变各边的权。[Duminil-Copin–Tassion, Lemma 2.7](https://arxiv.org/abs/1502.03050)

亚临界轴向指数质量至少为 $c(\beta_c-\beta)^2$，由[相关质量的热差分界](tilted-thermal-susceptibility.md)。坐标反射给 $G_\beta(z)\le G_\beta(\|z\|_\infty e_1)$，GKS 的轴向超乘性使后者至多为 $\exp(-m_{\rm ax}\|z\|_\infty)$；轴质量至少为指数加权磁化率的收敛区间半宽。于是 $q_s\le C s^4 e^{-c s^{1/4}}$。更一般，只要 $w=o(s)$、$w\to\infty$ 且 $s^k q_s\to0$ 对每个固定 $k$ 成立，相同证明适用。显式幂次的选择仅使用上述同温质量下界。

对任一 $x$，取以其格胞为中央的 $3^3$ 格胞盒；从外邻点可重新用其所在格胞为中央。每次移动的无穷范数距离至多 $4s$。反复应用可知 $\|x-y\|_\infty\ge 8s$ 时 $G_J(x,y)\le q_s^{\lfloor\|x-y\|_\infty/(4s)\rfloor-1}$。近处则 $G_J\le G_c$。因此每站的二点和至多为 $C\chi_s^c$，距该站 $8s$ 以外的二点和至多为 $C s^3 q_s$。若 $x$ 距自己的格胞边界至少 $w$，用单格胞作第一次切割，其与本胞外全部站的二点和也至多为 $C s^3q_s$。每胞至多 $Cws^2$ 个站未获后一估计，故
$$
 \sum_{x\in C,\ y\notin C}G_J(x,y)
    \le C s^3\chi_s^c\left(\frac ws+\frac{s^3 q_s}{\chi_s^c}\right)=o(s^3\chi_s^c).
$$

## 一个格胞校准整场

将逐站上界在格胞求和得 $V_s\le Cs^3\chi_s^c$。格胞中央有边长与 $s$ 同阶且键全取 $\beta_c$ 的立方体。以小固定比例 $r/s$ 在其中央放一枚正参考窗。[有限盒镜像界](finite-square-screen.md)给出该窗在内尺度原规范下的方差至少为 $1-Cr/s\ge1/2$（按参考窗取常数）。由非负性，整胞方差至少为 $c b_r^{-2}\asymp s^3\chi_s^c$，固定倍率比较已吸收在常数里。

对光滑紧支测试 $f$，先把 $f(x/R)$ 换成其在相应格胞中心的值。逐站二点和及 $V_s$ 下界给规范后均方根误差 $O_f(s/R)$。胞和是正关联变量。对不同格胞的线性指数 $\exp(it_C M_C)$，将其乘积期望逐项与独立边缘乘积比较，误差至多为 $C\sum_{C\ne C'}|t_C t_{C'}|\operatorname{Cov}(M_C,M_{C'})$。这由逐坐标 Lipschitz 的协方差比较得到，也可分别处理实虚部。取 $t_C$ 为上述场规范乘胞中心测试值，则跨胞二点和估计使这个误差趋零。胞和因周期平移有相同的边缘律，且零均值与 $E M_C^4\le3V_s^2$ 给独立三角阵列的 Lindeberg 条件；最大归一胞方差为 $O_f((s/R)^3)$，总方差是趋于 $\int f^2$ 的 Riemann 和。因此任意线性组合都收敛到所述白噪声。

对快速衰减测试用逐站和的 Schur 上盖截尾，可得统一的 Schwartz 二矩半范数，推出分布值场的紧性。对有号测试取正包络，铁磁偶矩配对上盖给各阶统一可积性。最后改回纯格规范时，方差多出 $b_R^2 R^3V_s/s^3\asymp\chi_s^c/\chi_R^c$，由滑动磁化率下界趋零。这里保留了每个格胞内原临界自旋的相互作用；独立性只在弱层已经压低跨胞协方差之后用于极限比较。

## 相同的单键分布给不同的临界点

把上面的规则放入一个逆温参数族。普通键取 $\beta$，层内弱键取 $\beta-\delta_s$，其中 $\delta_s=s^{-1/8}$，只需考察纯临界点的邻域。记这种确定周期格子的磁化临界逆温为 $\beta_c^{\rm grid}(s)$，弱键占比为 $p_s\asymp w/s$。有
$$
 \beta_c+\delta_s-C\sqrt{\log s/w}\ \le\ \beta_c^{\rm grid}(s)\
 \le\beta_c+\delta_s .
$$
事实上只要 $\beta-\delta_s\le\beta_c-K\sqrt{\log s/w}$，两次切割给的系数就至多为 $Cs^4\exp(-cK^2\log s)$，取固定大 $K$ 后小于 $1/2$。这个切割只用层内的齐次亚临界质量；层外的二点及接合因子都可用常数上盖。即使周期格胞内部耦合超过 $\beta_c$，也能在正边界大盒中用同一切割估计原点到固定外部正自旋的磁化：将边界接到幽灵站，所有途经的内部格层都不含幽灵边。在到达外盒之前每次切割都乘至多 $1/2$，故耗尽外盒后的正态磁化为零。相反，当 $\beta>\beta_c+\delta_s$，每根键都强于纯临界值，正边界磁化由 GKS 有正下界。由于 $\sqrt{\log s/w}=o(\delta_s)$，周期格子的临界位移与 $\delta_s$ 渐近相等。

从一个周期中均匀、共同地平移整张格网，便得到平移平稳的随机环境。三个方向的单键分布均为 $(1-p_s)\delta_\beta+p_s\delta_{\beta-\delta_s}$；随机平移不改变上面的临界点。如果按**完全相同的单键分布独立取样**，其磁化临界逆温却满足
$$
 \beta_c^{\rm iid}(s)=\beta_c+p_s\delta_s
   +E_c p_s(1-p_s)\delta_s^2+o(p_s\delta_s^2),\qquad E_c=G_c(e_1).
$$
这是[独立键的局部换算式](quenched-critical-surface.md)的直接应用。令式 (3) 的确定耦合等于 $\beta_c$，对 $u=J-\beta_c$ 用 $\tanh u/(1+E_c\tanh u)=u-E_c u^2+O(|u|^3)$。在零点 $|\mathbb E u|=O(\operatorname{Var}J)$、$\sup |u|=O(\delta_s)$，余项为 $o(p_s\delta_s^2)$。对加法平移族，标量换算的 $b(\beta)$ 随 $\beta$ 恰好等量平移；夹逼及零场磁化判据给所写的淬火临界点。两种环境的临界位移之比因此渐近为 $1/p_s$。特别在 $\beta=\beta_c+\delta_s/2$，对每个充分大的周期 $s$，独立键模型已有正自发磁化，随机平移的格网模型仍处于无序相。格网中面层在空间上相接所造成的效应，按单键取样的均值和方差都无法测出。
