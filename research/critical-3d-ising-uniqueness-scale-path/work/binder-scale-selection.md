# 小 Binder 缺口的伸缩范围、整场中偏差与齐次磁压

在原三维临界零场自由态上，写 $X_r(f)=b_r\sum_x f(x/r)\sigma_x$，$E X_r(\psi)^2=1$，$B_r=3-E X_r(\psi)^4$，$D(r)=r^3b_r$，$K_r=r^3P(b_r)$。$P$ 为临界齐次场的每站相对压强。取 $R=Lr\ge r\gg1$，$S=\chi_R/\chi_r$，则 $D(R)/D(r)\asymp L^{3/2}/\sqrt S$。下列估计均对真实原格态成立。

## 四阶缺口在两侧尺度上的传递

有常数 $c,C>0$ 使
$$
 cL^{-3}S^{-2}B_r\ \le B_R\ \le C L^{6}S^{-2}B_r .                 \tag{1}
$$
令 $F(P,Q,H,J)=-\kappa_4(P,Q,H,J)$ 对非负格源取值。Lebowitz 逐项正性和已有的四槽 Hölder 不等式给
$0\le F(P_1,P_2,P_3,P_4)\le\prod_i F(P_i^4)^{1/4}$，这里的四次幂表示四槽填同一探针。此界来自丁–宋–孙的协方差比较：对非负 $H,J$，$F(v,v,H,J)\ge0$ 对任何实方向 $v$ 成立，逐对使用 Cauchy–Schwarz 即得。于是未归一四阶缺口的四次根在正源上既单调又次可加。[四槽 Hölder 的完整证明，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/scale-averaged-fourth-response.md)

用 $O(L^3)$ 个小参考窗的整格平移及固定倍率从上支配大窗。各窗各有一块严格正的内部，故可如此覆盖，重叠数一致有界。反向在大窗的正内部放 $cL^3$ 个小窗的互不相交平移，缩小共同系数使其总和由大窗支配。后一构造在 $L$ 超过固定常数时直接适用；对紧倍率区间可用有限个大窗平移覆盖小窗取得同阶下界。前向用四次根次可加性，反向保留四槽都在同一小窗的项，再恢复 $b_r,b_R$，得到 (1)。因此 $B_r$ 趋零时，在 $R\ge r$ 且 $[D(R)/D(r)]^4 B_r\to0$ 的一整段扩张宽度上，任一进一步场极限均为高斯场。向内缩时用 (1) 的另一侧；例如 $r/L\to\infty$ 且 $L^7B_r\to0$ 即保证 $B_{r/L}\to0$。

## 有符号原场的中偏差与条件剖面

取趋于无穷的实际宽度 $R_i$，使 $B_{R_i}\to0$，并指定一条实现的协方差切线 $C_\mu$。给定任意
$$
       u_i\longrightarrow\infty,\qquad u_i^2 B_{R_i}\longrightarrow0 ,
$$
原随机分布 $X_{R_i}/u_i$ 在 $\mathcal S'(\mathbb R^3)$ 上满足速度 $u_i^2$ 的大偏差原理，速率函数为
$$
 I_\mu(z)=\sup_{f\in\mathcal S_{\mathbb R}}\{z(f)-C_\mu(f,f)/2\}.
 \tag{2}
$$
即在 $C_\mu$ 的 Cameron–Martin 空间上取范数平方的一半，其余取 $+\infty$。这允许协方差有零方向。可直接令 $R_i=L_i r_i$，以 $u_i^2[D(R_i)/D(r_i)]^4B_{r_i}\to0$ 替代小缺口条件。

为证 (2)，把任意固定实 Schwartz 测试的绝对值用宽 $R_i$ 的入口正窗平移和（有限或系数绝对可和）在格点上支配。因参考窗有正内部，覆盖单位立方只需有限次平移；按立方取测试上确界，快速衰减使总系数与 $R_i$ 无关。用 (1) 证明中的 Hölder，正包络在 $b_{R_i}$ 单位下的四阶缺口至多 $C_f B_{R_i}$。任意带号格点场的压强线性响应误差由相应正包络的误差控制；后者由 Lee–Yang 乘积在任意实强度 $u$ 下界为二次项减去 $u^4 F/24$。具体得到
$$
 \left|\log E_0e^{u X_R(f)}-u^2 E_0 X_R(f)^2/2\right|
       \le C_f u^4 B_R .
 \tag{3}
$$
有限正包络先用仓内的逐项外场比较，再以绝对可和的覆盖尾和撤去截断。任一 Schwartz 有限组的实线性组合均可取作 $f$。除以 $u_i^2$ 即得可微的二次极限，有限维 Gärtner–Ellis 定理给出其 Legendre 速率。[带号外场误差的取等极值，式 (1)、(4)](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/signed-source-extremum.md)

这里也可在强分布拓扑取得指数紧性。零场正窗高斯矩上盖给出一个固定 Schwartz 半范数 $p$ 及常数 $c,C>0$，使得 $E_0\exp[c\,X_R(f)^2/p(f)^2]\le C$ 对所有晚宽一致；实测试用绝对值包络，或在偶矩展开中逐项取绝对值。对三维 Hermite 基 $\phi_\ell$，$p(\phi_\ell)\le C(1+|\ell|)^k$。选 $m>k+3$，令 $\|X\|_{-m}^2=\sum_{\ell\in\mathbb N^3}(1+|\ell|)^{-2m}|X(\phi_\ell)|^2$。用概率权正比于 $(1+|\ell|)^{-2m+2k}$ 作 Jensen，得 $\sup_R E e^{c'\|X_R\|_{-m}^2}<\infty$。该 Hilbert 空间的有界球在权再减一阶的空间中有紧闭包，后者连续嵌入强 $\mathcal S'$。因此 $X_R/u_i$ 的指数紧性与有限维投影原理一道给 (2)：先在可数 Hermite 坐标的乘积拓扑取投影极限，再在这些指数紧集上提升拓扑。Hermite 展开在 Schwartz 空间中收敛，故对有限 Hermite 线性组合的速率上确界等于 (2)。

例如在同一原自旋构型上仅条件于 $X_R(\psi)\ge y u_i$，$y>0$。此事件的代价为
$$
       \log P_0(X_R(\psi)\ge y u_i)=-\tfrac12y^2 u_i^2+o(u_i^2).
$$
条件下 $X_R/u_i$ 趋于确定分布 $y C_\mu(\cdot,\psi)$；在这个剖面的任意固定开邻域外，条件概率至多 $e^{-c u_i^2}$。的确，(2) 的唯一约束极小元正是这个分布，严格外侧可用 $y+\epsilon$ 再令 $\epsilon\downarrow0$。特别地，若 $B_{r_i}\to0$，取 $R_i/r_i\to\infty$ 并使 $B_{r_i}[D(R_i)/D(r_i)]^6\to0$，可用 $u_i=D(R_i)/D(r_i)$。这是原格大窗的平均磁化被推至 $r_i$ 窗典型密度的事件。其每个 $r_i$ 物理体积的代价为 $\asymp \chi_{r_i}/\chi_{R_i}$，在磁化率比发散时趋零。

## 任一高斯子列的原宽低场代价

固定一个原模型实际满足的滑动下指数 $s>0$，即 $\chi_{Lr}/\chi_r\ge c_s L^s$ 对所有 $L\ge1$、$r\gg1$ 一致；滑动红外界保证 $s\le2$。例如相邻源流单元的平面删键估计允许固定某个 $s>1$。置
$$
 \kappa=\frac{s}{9-s},\qquad \gamma=\frac{\kappa}{1-2\kappa}
                                      =\frac{s}{9-3s}.
$$
当 $t>0$ 且 $t^2B_r$ 足够小时，同一原宽的真实齐次场满足
$$
 r^3P(tb_r)\ \ge c_s B_r^{-\kappa} t^{\,2-2\kappa},
 \qquad
 D(r)m(tb_r)\ \ge c_s B_r^{-\kappa} t^{\,1-2\kappa}.              \tag{4}
$$
这里的 $m=P'$。尤其 $K_r\gtrsim_s B_r^{-\kappa}$ 于小缺口尺度。因此任何趋向高斯场的原生半径列本身都满足 $K_r\to\infty$。即使施加的均匀场只有 $b_r B_r^\alpha$，只要 $0<\alpha<\gamma$，该列的原宽正窗均值亦趋于无穷；正场截断二点受零场支配，故正窗读数依概率趋于无穷。

证明。FKG 平铺在原态上给 $r^3P(tb_r)\ge c L^{-3}\log E_0 \exp[h X_R(\psi)]$，其中 $h=t b_r/(\|\psi\|_\infty b_R)$。零场方差一的 Lee–Yang 乘积给 $\log E e^{hX_R(\psi)}\ge h^2/2-B_R h^4/24$。由 (1) 有 $B_R h^2\le C t^2B_r L^9/S$。取 $L=c'(t^2B_r)^{-1/(9-s)}$，固定 $c'>0$ 够小使后一量至多一。于是 $r^3P(tb_r)\ge cL^{-3} h^2\ge c t^2 S\ge c_s t^2 L^s$，给出首式。$P(h)\le h m(h)$ 给第二式。这里允许任意大的有限 $R/r$，平铺所用的热力学极限在各次选定 $R,r,t$ 后取。

还有对偶的定量说法。记 $I(z)=\sup_h(hz-P(h))$ 为原格的磁化密度速率函数。对固定 $Y<\infty$、$0<y\le Y$，在 $B_r$ 充分小时有
$$
       r^3 I\big(y/D(r)\big)\le C_s B_r^{\,\gamma}
                                  y^{(2-2\kappa)/(1-2\kappa)}.     \tag{5}
$$
对 $t=h/b_r$ 使用 (4) 的压力下界再取 Legendre 上确界。对 $t>c/\sqrt{B_r}$，凸性使 $r^3P(tb_r)/t$ 至少为在 $t=c/\sqrt{B_r}$ 处的值；由 (4) 该值至少为 $c'B_r^{-1/2}>Y$，所以这部分不贡献正上确界。目标为正，负 $t$ 同样无需考虑。这在弱源不稳定的同一条高斯实现列上测出了实际代价的衰减速度。是否存在这种实现列仍由原零场的四阶响应决定。

[原格压强、平铺与磁化率比较](magnetic-pressure-scale.md) · [平面删键给出的滑动下指数](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

## 一次稀有超阈值事件选择整个高斯中偏差

可去掉充分条件 $u_i^2B_{R_i}\to0$，以一个原格概率得到充要条件。固定处处严格为正的高斯窗 $g(x)=e^{-|x|^2/2}$，令 $Y_R=X_R(g)/\sqrt{v_R}$，$v_R=E X_R(g)^2$。固定任一协方差收敛到 $C_\mu$ 的原格列，$v_R$ 的极限严格为正（入口窗可由固定倍数的 $g$ 支配），且有一致上界。对于**任意指定** $u_i\to\infty$，设 $A_i=\{Y_{R_i}\ge u_i\}$。则
$$
             u_i^{-2}\log P_0(A_i)\longrightarrow -1/2              \tag{6}
$$
等价于原整场 $X_{R_i}/u_i$ 具有 (2) 的高斯速率。仅 (6) 还强制在通常的方差一单位下，该列的原场律及混合矩收敛到协方差 $C_\mu$ 的高斯场。

确切地，写 $d_R(t)=t^2/2-\log E e^{tY_R}$。方差一的 Lee–Yang 乘积给 $d_R(t)\ge0$ 以及
$$
 d_R(t)/t^2\ \asymp\ \sum_j w_{j,R}\min(1,t^2w_{j,R}),
$$
因为 $x-\log(1+x)\asymp x\min(1,x)$，取 $x=t^2w_{j,R}$。Chernoff 在场强 $u_i$ 给 $\log P(A_i)\le-u_i^2/2-d_R(u_i)$，所以 (6) 强制右边根权和趋零。将 $u_i$ 乘任意固定常数，根权和仍趋零。任一固定实紧支源由固定倍数的 $g$ 支配；任意有符号源的准确正源极值于是使其在剂量 $u_i$ 处的对数矩母函数与零场二次型之差为 $o(u_i^2)$。对固定剂量直接用同一根权和上盖，也得绝对误差 $o(1)$。紧支源的有限实线性组合仍可如此比较。以上述指数紧性和稠密性提升到整场，分别得到 (2) 与普通高斯收敛。反向取投影 $g$，用 $v_{R_i}\to C_\mu(g,g)>0$ 和阈值的微小上下夹逼，由闭半空间、开半空间及高斯速率推回 (6)。

还可以在**全实半径**只增加一枚有界权的非负读数。令 $g_1(x)=-x\cdot\nabla g(x)=|x|^2g(x)$。在 (6) 满足时，条件均值的比
$$
 T_R=\frac{E_0[X_R(g_1)\mid A_R]}{E_0[X_R(g)\mid A_R]}
     =\frac{E X_R(g_1)X_R(g)}{E X_R(g)^2}+o(1).                      \tag{7}
$$
这是前述高斯条件剖面取 $g$ 作约束。由 (6) 及无条件次高斯尾界，条件下 $X_R(f)/u_R$ 的尾概率在足够大的 $M$ 以上受 $2e^{-c_fM^2u_R^2}$ 控制，故条件均值也收敛。无需在所有尺度先选同一协方差，沿每条进一步协方差收敛列应用即可。比值只需知道 $A_R$ 中两项未归一磁化的条件均值。

右端的二阶量本身是一个协方差选择判据。令 $W(r)=\operatorname{Var}_0\sum_x g(x/r)\sigma_x$，则
$$
          \frac{d\log W(r)}{d\log r}=2\,\frac{E X_r(g_1)X_r(g)}
                                                    {E X_r(g)^2}.
$$
若该比值有全尺度极限 $y$，沿固定对数区间积分得 $W(sr)/W(r)\to s^{2y}$ 对每个 $s>0$ 成立。在任一协方差切线，用其旋转不变谱测度 $\nu_\mu$ 表示高斯窗方差，则
$$
       \int e^{-s^2|k|^2}\,\nu_\mu(dk)
        = s^{2y-6}\int e^{-|k|^2}\,\nu_\mu(dk)\qquad(s>0).
$$
这是 $(|k|^2)_*\nu_\mu$ 的拉普拉斯变换，故决定径向谱直至一个正乘数。各向同性以及入口探针 $\psi$ 的方差一消去该自由度。反向，若全尺度协方差唯一，则它在归一伸缩下固定，因而齐次；$g_1,g$ 两个固定 Schwartz 测试的各二阶量均收敛，给出同一比值的极限。这里不预设原场高斯。

综上，原模型全实尺度收敛到唯一高斯场，当且仅当**存在**一个 $u_r\to\infty$，使同一窗的 (6) 成立且单一条件读数 $T_R$ 收敛。若已给定 $u_r$，(6) 和 (7) 的比值收敛足以得到通常单位下的全场唯一性，以及对这一指定速度的整场中偏差。存在性反向取 $u_r$ 足够慢（如 $B_r^{-1/4}$）即可。此判据把原格上待估计的概率与条件均值明确固定下来，尚未验证原模型实际满足 (6)。
