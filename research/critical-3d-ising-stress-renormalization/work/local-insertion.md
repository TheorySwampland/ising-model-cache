# 同一子列上的混合应力插入与两磁源检验

固定一条磁场矩收敛、且 $\chi_R/R^2\to0$ 的子列。取 $b=\lfloor\sqrt{\chi_R}\rfloor$，$u_R=\chi_R/A_R$。用同一个径向非负光滑核 $j(t)$，其积分为一，支撑紧含于 $1/2<|t|<1$。将 $j(v/b)$ 的格点采样归一为 $J_b(v)$，设 $k(v)=[J_b(v+e_\nu)-J_b(v-e_\nu)]/2$，$d_x=\sum_v k(v)\sigma_{x+v}$。原律的三次条件算符 $P_*$、其正接触权重均值 $\bar w$ 及非零系数 $q_\Delta$ 见 [scalar-mixing.md](scalar-mixing.md)。以下使用 $\Delta=\sum_{|e|=1}(\tau_e-1)$，后向散度 $\nabla_i^-T_x=T_x-T_{x-e_i}$。原生得分取 $L_x=P_{*,x}d_x/\bar w$。[接触估计](two-cross-contact.md)给出它对任意固定磁阶的归一化，包括源重叠时的项。

## 与体余项使用同一个通量

在原律累积量 Wick 排序下，$P_*=q_\Delta\Delta\sigma+C^{(3)}$。环形核使所有位移槽与固定星形内的槽分离。$P_*d$ 的二次部分由两项组成。一项是 $q_\Delta(\Delta\sigma)d$ 的中心化单项式。另一项来自 $C^{(3)}$ 中的单个槽与 $d$ 收缩。对固定 $s$，
$$
 |\langle d_x\sigma_{x+s}\rangle|\le C b^{-5}\chi_{Cb}\le C b^{-3}.
$$
这是把位移从 $G$ 移到奇核并使用其一阶差分界的直接结果。剩下的每个二次项的两个槽都位于固定星形内。它们的总和在反演下为奇，把一对位置与其反演平移相减即可逐步写为散度，路径长有固定上界。所得短程通量系数绝对值和为 $O(b^{-3})$。下文对所有通量中的每个自旋对都减去其真实均值。平移不变性保证减去常数通量保持散度。总常数项因反演消失。

对主项使用离散 Green 恒等式
$$
 (\Delta\sigma)_x d_x=\sum_i\nabla_i^- U_i(x)+\sigma_x\Delta d_x,
 \qquad U_i(x)=\sigma_{x+e_i}d_x-\sigma_x d_{x+e_i}.
$$
设 $\ell(v)=\Delta k(v)$，$P_v(x)=\sigma_x\sigma_{x+v}-G(0,v)$。末项等于 $\frac12\sum_v\ell(v)[P_v(x)-P_v(x-v)]$。把括号沿坐标格路望远镜展开，得到局部通量 $V_i$；路径净步数为 $v_i$，长 $\le Cb$。路径可对坐标次序和立方对称取平均。合并
$$
 T_{i\nu}(x)=\frac{q_\Delta}{\bar w}(U_i(x)+V_i(x))
                + T^{\rm short}_{i\nu}(x),\qquad
 L_x=\sum_i\nabla_i^-T_{i\nu}(x)+B_x^{(4)} .                        \tag{1}
$$
$U_i$ 在此按上文中心化。$B^{(4)}$ 是同一候选在原律下的纯四次 Wick 多项式。所有格点半径均为 $O(b)$。每个方向 $\nu$ 使用同一组系数。

记 $\mathcal F=\prod_{j=1}^n X_a(f_j)$，$g_i$ 为任意紧支光滑分量测试。混合插入的格点归一化是 $\sum_x g_i(ax)T_{i\nu}(x)$，直接来自 $R\sum h\nabla^-T$ 的分部求和。由[二次插入界 (1)](two-cross-contact.md)，$|\langle P_v(x)\mathcal F\rangle|\le C u_R^2$ 一致成立。对 $U_i$ 的第一项把 $x+e_i$ 移至 $x$，两个核合并为
$$
 g_i(a(x-e_i))k(v+e_i)-g_i(ax)k(v-e_i).
$$
其系数绝对值和为 $C(\|g_i\|_\infty b^{-2}+\|\nabla g_i\|_\infty/(Rb))$。对 $V_i$ 用 $\sum|v||\ell(v)|\le C b^{-2}$。于是对固定紧支集有
$$
 \left|\sum_{x,i}g_i(ax)\langle T_{i\nu}(x)\mathcal F\rangle\right|
 \le C_{n,f,g}\left(\frac{\chi_R}{b^2}+\frac{\chi_R}{Rb}
                        +\frac{\chi_R}{b^3}\right)=O(1).              \tag{2}
$$
$C$ 可取为各 $f_j$ 的 sup 范数之积乘以 $g$ 的 $C^1$ 范数及支撑常数。范围包括冲突和重叠的磁窗。在给定磁场子列上同步再抽取一次，便能使任意固定数目磁源与一次 $T$ 插入的混合 Schwinger 分布同时收敛。可在可数稠密测试及所有阶数上作对角抽取，然后用上述连续半范数延拓；在张量积测试上得到的核给出相应的分布。插入的格点支撑物理半径趋零。这里得到的是一次插入的磁混合分布，两个应力的正时间范数和非零极限仍待确定。

同样的估计也定出一个失败尺度。若 $b/\sqrt{\chi_R}\to\infty$、$b/R\to0$，则这个已消去标量线性系数的通量在所有上述混合检验中趋零。若磁场极限有非零的相对平移接触，此候选在那些窗口上不能给出 Ward 恒等式。匹配尺度避开了这个强制消失界。

## 可直接测量的连续核

定义带符号的局部测度
$$
 M_R(dx\,dt;\mathcal F)=
 \frac1{R^3 b^3}\sum_{x,v}
 \frac{\langle P_v(x)\mathcal F\rangle}{u_R^2}
       \delta_{(ax,v/b)}(dx\,dt).
$$
其权重一致有界，故每个局部弱极限对 $dx\,dt$ 有有界密度（对给定磁窗及紧集而言）。在 $V_i$ 中把测试函数从路径各点移回锚点，误差 $O((\chi_R/b^2)b/R)$。$U_i$ 中把 $g_i(a(x-e_i))$ 替换为 $g_i(ax)$ 的误差同阶。两项的主要核分别是 $k(v+e_i)-k(v-e_i)$ 和 $v_i\ell(v)/2$。泰勒展开或一致的有限差分收敛给出
$$
 K_{i\nu}(t)=2\partial_i\partial_\nu j(t)
                 +\tfrac12 t_i\partial_\nu\Delta_{\mathbb R^3}j(t).
$$
更具体地，两个格点系数乘以 $b^5$ 后的和一致趋于 $K_{i\nu}(v/b)$，支撑于固定紧集，正规化的误差由格点 Riemann 和给出。由 (1)、(2)、$\chi_R/b^2\to1$，对任意这类测试，
$$
 \sum_{i,x} g_i(ax)\langle T_{i\nu}(x)\mathcal F\rangle
 =\frac{q_\Delta}{\bar w}\sum_i\int g_i(x)K_{i\nu}(t)\,
                   M_R(dx\,dt;\mathcal F)+o(1).                         \tag{3}
$$
径向 $j$ 使 $K_{i\nu}=K_{\nu i}$，所以同一构造的极限混合张量对称，格路选择的差异也消失。其零阶矩为零：第二项分部积分到 $\int\Delta j=0$，第一项同样积分为零。式 (3) 也解释了为何仅有正性或不含方向的粗界不足以支付 Ward 响应。

## 两磁源只剩原生四点连通函数

令 $\mathcal F=FG$，并在 $M_R$ 中以 $\kappa_4(\sigma_x,\sigma_{x+v},F,G)$ 代替分子，所得记为 $M_R^c$。跨源两点乘积除以 $u_R^2$ 后一致有界。将其中位于 $x+v$ 的二点磁腿替换为位于 $x$ 的腿，误差为 $O(b/R)$，因为可将平移移到光滑磁窗上。替换后的表达式与 $t$ 无关，测试 $K$ 的 Riemann 和趋零。因此 (3) 对两个磁源可精确到 $o(1)$ 地改用 $M_R^c$。由 Lebowitz 及 (1) 的证明，它在非负磁窗上的密度权重非正，且绝对值一致有界。对应的点态表达式由原随机电流 switching 给出；对互异点为
$$
 \kappa_4(\sigma_x,\sigma_{x+v},\sigma_y,\sigma_z)
 =-2G(x,y)G(x+v,z)\,
  \mathbf P^{xy,(x+v)z}(x\leftrightarrow x+v\text{ in }n_1+n_2).
$$
这里每一路都是带指定原始源的临界电流。检验中使用磁窗原权重；对互不相交的磁窗和避开它们的应变区，所有点均可取为互异。

对紧支向量场 $h=(h_\nu)$，这个候选满足两源平移 Ward 的充要检验现在是
$$
 -\frac{q_\Delta}{\bar w}\sum_{i,\nu}\int
   (\partial_i h_\nu)(x)K_{i\nu}(t)\,M_R^c(dx\,dt;FG)
 \longrightarrow
 \sum_\nu\left[
 \langle\Phi(\partial_\nu(h_\nu f))\Phi(g)\rangle+
 \langle\Phi(f)\Phi(\partial_\nu(h_\nu g))\rangle\right].           \tag{4}
$$
有限差分测试趋于导数的替换由 (2) 支付。体余项在此归一化下一致 $O(1)$，来自已付接触和 (2)；尚缺式 (4) 所要求的值。这样把原来的六次、四次局部 cumulant 之和改成一个有界的介观四点分布，并同时保持了同一张量的混合紧性。

例如取 $f,g$ 为分离的非负光滑磁窗，其二点极限对相对平移有非零响应。取无散度紧支 $h$ 在 $f$ 附近等于 $e_1$、在 $g$ 附近等于零，可令 $h=\nabla\times[\zeta(x)(e_1\times x)/2]$，其中 $\zeta$ 在第一窗附近为一、第二窗附近为零。对非零正 Yukawa 混合的协方差，沿 $e_1$ 前后分开的两窗就有这样的响应。写 $r=|t|$，$j(t)=J(r)$，$L=J''+2J'/r$，则
$$
 K_{i\nu}=2(J'/r)\delta_{i\nu}
  +[2(J''-J'/r)+(r/2)L']\,\widehat t_i\widehat t_\nu .
$$
无散度检验严格消掉标量，剩下的只有 $\widehat t_i\widehat t_\nu-\delta_{i\nu}/3$ 的二阶球谐分量。若它的加权极限为零，这个测试的误差就等于上式非零接触（按对应符号）。要推到完整目标，须给出这一分量及一般应变的标量分量在原权重下的正确值，并将相同归一化推广到高阶磁源。这个匹配窗口的论证目前仅覆盖 $\chi_R/R^2\to0$ 的子列。
