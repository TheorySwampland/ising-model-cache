# 按零场易感率选择临界外场窗口

在三维最近邻原模型，令 $M(H)=\langle\sigma_0\rangle_{\beta_c,H}$，场 $H>0$ 无量纲。写 $G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c,0}$，以 $U_4$ 表示同一零场的四阶连通函数。用实际的最小树图上界
$$
 e(L)=\sup_{\min_{i<j}|x_i-x_j|_\infty>L}
   \frac{-U_4(x_1,x_2,x_3,x_4)}
        {\sum_z\prod_{i=1}^4G(x_i-z)} .
$$
树图有限且严格正。仓内[三维原电流定性改进 (1)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md) 给 $e(L)\downarrow0$。接用这一仓内推导，存在模型常数 $c,c_0>0$，使全部充分小的正场满足
$$
 M(H)\ \ge\ c H^{1/3}
   \big[H^{1/3}+e(\lfloor c_0 H^{-1/3}\rfloor)\big]^{-1/3},
 \qquad \lim_{H\downarrow0}\frac{M(H)}{H^{1/3}}=\infty .             \tag{1}
$$
该极限覆盖任意场强序列。相比[此前对正则变化等温线的要求](cluster-tail.md)，这里允许修正因子产生不规则的低谷。原临界压强 $P(H)-P(0)=\int_0^H M(t)\,dt$ 同样满足 $(P(H)-P(0))/H^{4/3}\to\infty$，在 $[H/2,H]$ 积分即可。

## 一窗四阶损失

取 $Q_R=[-R,R]^3\cap\mathbb Z^3$，记 $S_R=\sum_{x\in Q_R}\sigma_x$、$V_R=\langle S_R^2\rangle$、$D_R=-\kappa_4(S_R)$、$u_R=\sum_{x\in Q_R}G(x)$。平移重叠、固定倍径比较给 $V_R\asymp R^3u_R$。例如，$x\in Q_{R/2}$ 时可以从该点取遍 $Q_{R/2}$ 的位移，且滑动红外给 $u_{2R}\le C u_{R/2}$。在原无限零场态只给 $Q_R$ 施均匀场 $t$，记 $\psi_R(t)=\log\langle e^{t S_R}\rangle$。对角的实场 Lee–Yang 下界给
$$
 \psi_R'(t)\ge \frac{tV_R}{1+t^2D_R/(6V_R)}.
$$
全空间同场上盖窗内每个站点的局部磁化。上述原电流估计 (5) 给
$$
 \frac{D_R}{V_R}\le C\big[(L+1)^3u_R+e(L)u_R^3\big],
 \qquad 1\le L\le R.
$$
这里可直接用立方窗指示。若一对标签距离至多 $L$，使用避开该对的配对上界，四点总和至多 $C R^3(L+1)^3u_R^2$。其余标签用 $e(L)$ 乘树图，求和至多 $C e(L)R^3u_R^4$。在窗外距离 $r>4R$ 的树根，每一条求和腿由滑动红外及 MMS 上盖于 $C R u_R/r$，四次方的壳和仍是 $O(R^3u_R^4)$。除以 $V_R$ 即得所需式。结合两式便有
$$
 M(t)\ge\psi_R'(t)/|Q_R|\ge
     \frac{c t u_R}{1+C t^2[(L+1)^3u_R+e(L)u_R^3]}.                \tag{2}
$$
所有常数独立于窗口及两种截止。[实场下界 MR2](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [滑动红外与 MMS](https://arxiv.org/html/1912.07973v4#S5) · [求和树图 (5)](../../critical-3d-ising-lorentzian/work/marginal-current-tree.md)

任意大的 $s$ 都可选首次 $u_R\ge s$ 的整数半径。临界易感率发散，固定倍径比较给 $s\le u_R\le C s$。由红外 $u_R\le C R^2$，可取固定小 $c_0>0$，使 $L=\lfloor c_0\sqrt s\rfloor\le R$。因此 (2) 的分母至多
$$
 1+C t^2 s^3\big[s^{-1/2}+e(\lfloor c_0\sqrt s\rfloor)\big].
$$
令 $h=H^{-2/3}$，$\theta(h)=h^{-1/2}+e(\lfloor c_0\sqrt h\rfloor)$，取 $s=h\theta(h)^{-1/3}$。当 $H$ 充分小时，$s\ge h$。由 $e$ 单调，对所有 $0\le t\le H$ 分母一致有界。于是 $\psi_R'(t)/|Q_R|\ge c t s$。取 $t=H$ 给出 (1)。在同一施场窗口内积分还得到
$$
 \frac{\psi_R(H)}{|Q_R|}\ge c H^2 s
       = c H^{4/3}\theta(H^{-2/3})^{-1/3}.                           \tag{3}
$$

## 端点要求的四点衰减速度

若存在 $L_j\to\infty$、$\gamma>0$ 使 $e(L_j)\le C L_j^{-\gamma}$，取 $H_j=(c_0/(L_j+1/2))^3$，由 (1) 得
$$
 M(H_j)\ge c_\gamma H_j^{1/3-\min(1,\gamma)/9}.
$$
由[根簇与实际等温线的指数比较 (1)](cluster-tail.md) 遂有 $p_*<3/2$。因此 $p_*=3/2$ 时，对每个 $\eta>0$，全部充分大的 $L$ 均有 $e(L)>L^{-\eta}$。在每个这样的尺度以上都存在一个分离的四点配置，其连通四点的绝对值与同端点树图之比至少为 $L^{-\eta}/2$。若实际等温线满足 $M(H)\le C H^{1/3}[\log(1/H)]^b$、$b>0$，反解 (1) 得 $e(L)\ge c_b(\log L)^{-3b}$。[三维混合定理 2.5](https://arxiv.org/html/2406.15243v2#S2)

## 施场对原簇几何的倾斜

写 $N=|C(0)|$、$T(m)=E_0(N\wedge m)$，均在原零场 FK 律下取值。在同一窗 $Q_R$ 中记 $n_C=|C\cap Q_R|$。设 $\mu_0$ 为零场 FK 几何的概率律，$\mu_{H,R}$ 为只在该窗加场后的 FK 几何律。Edwards–Sokal 着色给出精确密度
$$
 \Phi_R=\sum_C\log\cosh(Hn_C),\qquad
 \frac{d\mu_{H,R}}{d\mu_0}=e^{\Phi_R-\psi_R(H)},\qquad
 D_{\rm KL}(\mu_0\Vert\mu_{H,R})=\psi_R(H)-E_0\Phi_R.
$$
有限窗的倾斜可积，也可从有限自由宿主耗尽。用 $\log\cosh v\le v\min(v,1)$，把每个簇的 $n_C$ 分派到窗内各站，有
$$
 |Q_R|^{-1} E_0\Phi_R
 \le H E_0[\min(HN,1)]=H^2 T(1/H).
$$
由 (3)，对上面按原易感率选出的窗口，
$$
 \frac{D_{\rm KL}(\mu_0\Vert\mu_{H,R})}{|Q_R|H^{4/3}}
 \ge c\,\theta(H^{-2/3})^{-1/3}-H^{2/3}T(1/H).                       \tag{4}
$$
特别地，在任意满足 $T(m_j)\le A m_j^{2/3}$ 的序列上，取 $H_j=1/m_j$，归一几何相对熵必趋于无穷。对任意大体积 $m$，(4) 的根簇截断一矩和同尺度的实际施场几何费用之和至少达到发散因子。它容许零场根簇与退火磁化不同步。根簇尾本身在每个门槛的匹配下界及主目标中的固定振幅仍待证明。[零场颜色压强](../../critical-3d-ising-uniqueness-fk-geometry/work/root-volume-isotherm.md) · [FK 体积尾检验](cluster-tail.md)
