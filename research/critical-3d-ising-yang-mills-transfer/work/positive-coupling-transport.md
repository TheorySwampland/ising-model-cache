# 临界原格上局部加键的磁响应

把总强度相同的正耦合加入同一份临界自由态。将强度分给许多站对时，原宽窗负四阶上盖磁协方差与高斯预言的差。只加固定格距的键时，原两条有源电流从近根接通，整段加键后的宽窗方差仍与临界值相差低阶。两者给出可在单份最近邻模型上比较的相对距离。

## 有限图的四阶输运

设零场有限铁磁 Ising 图的耦合沿 $J+tA$ 增加，$A$ 对称、逐项非负、对角为零，哈密顿量的指数增加 $t\sigma^\top A\sigma/2$。记两点为 $G_t$，四阶逐坐标负累积量为 $D_t$。所有新键端及观测点均在 $D$ 时，以下矩阵只保留 $D\times D$，初值仍取全宿主的磁矩阵与累积量。设
$$
 T_t=(I-tG_0 A)^{-1},\qquad C_t=T_tG_0,\qquad t\,\rho(G_0 A)<1 .
$$
则 $0\le G_t\le C_t$ 逐项成立，且对四个非负磁源有
$$
 0\le D_t(f_1,f_2,f_3,f_4)
 \le D_0(T_t^\top f_1,T_t^\top f_2,T_t^\top f_3,T_t^\top f_4).       \tag{1}
$$
对非负 $f,g$，还有只对原四阶求值的协方差余项
$$
 0\le f^\top(C_t-G_t)g\le
 \frac12\int_0^t\sum_{i,j}(T_s^\top A T_s)_{ij}\,
 D_0(T_t^\top f,T_t^\top g,e_i,e_j)\,ds .                            \tag{2}
$$
有号磁源的绝对误差可用对应的绝对值源上盖。

写 $W=\log Z(J+tA,h)$，则 $\partial_t W=\frac12\sum A_{xy}(W_{xy}+W_xW_y)$，下标为外场导数。在零场取二阶、四阶，得
$$
 \dot G_t=G_t A G_t-\tfrac12 A:D_t,\qquad
 \dot D_t=\sum_{a=1}^4(G_t A)\cdot_a D_t-\tfrac12 A:\kappa_{6,t}.     \tag{3}
$$
冒号缩并最后两槽，$\cdot_a$ 将所写矩阵作用于第 $a$ 个坐标。混合六阶非负，四阶的负号及 GKS 同样在任意有限铁磁图成立。若先用互异指标的符号定理，可在同一站接铁磁叶子复制重复指标，再令复制耦合趋于无穷。[Sylvester，二、四、六阶混合 Ursell 的符号](https://link.springer.com/article/10.1007/BF01608973)

令 $\Phi_G(t,s)$、$\Phi_C(t,s)$ 分别以 $G_tA,C_tA$ 作左生成元、初值为单位矩阵。两者均逐项非负。$E=C-G$ 满足 $\dot E=C A E+E A G+(A:D)/2$、$E_0=0$，故其 Duhamel 积分的左右因子分别为 $\Phi_C(t,s),\Phi_G(t,s)^\top$，立即给出 $E\ge0$。由正矩阵演化比较得 $\Phi_G\le\Phi_C$，$\Phi_C(t,s)T_s=T_t$。再在四阶方程用四条 $\Phi_G$ 略去非负六阶扣项，得 (1)。将该四阶上盖放回 $E$ 的积分，仅两枚微观槽仍在时刻 $s$，两条外腿连到 $t$，即为 (2)。稳定区外仍可直接用 $\Phi_G(t,0)^{\otimes4}D_0$ 上盖 $D_t$。

## 将同一剂量分摊给许多站对

取三维原临界无限自由态、$D=Q_{2R}$、$u_R=\sum_{Q_R}G_c(0,x)$。以固定非负光滑窗 $\varphi_R$ 覆盖 $D$，在 $D$ 上至少为一，写 $V_R=G_c(\varphi_R,\varphi_R)\asymp R^3u_R$、$d_R=D_0(\varphi_R^{\otimes4})/V_R^2$。考虑仅在 $D$ 增加的正耦合，其强度核满足
$$
 \sup_x\sum_y A_{xy}\le C_A/u_R,\qquad
 \max_{xy} A_{xy}\le C_A/(u_R s^3),\qquad 1\le s\le R .              \tag{4}
$$
对 $0\le f,g\le\mathbf1_D$ 及一个只依 $C_A$ 的固定小 $t_0>0$，有
$$
 \frac{|f^\top(C_t-G_t)g|}{V_R}\le C t\,d_R(R/s)^3,\qquad
 D_t(f^{\otimes4})/V_R^2\le C d_R,\qquad 0\le t\le t_0 .             \tag{5}
$$
事实上 $G_0|_{D}$ 的行和至多为 $C u_R$，可用 MMS 的固定倍径比较。$G_0 A$ 及其转置的行和均有界，$T_t$ 及转置在此区间也如此。因此 $(T_s^\top A T_s)_{ij}\le C\max A$（此处矩阵下标是时间）。以 $\varphi_R$ 上盖 (1)、(2) 的全部槽即得。先作自由盒耗尽再取尺度。每个固定 $R$ 只有有限处改耦合，改后态也可由极限态乘同一有界的局部 Gibbs 权得到。

具体取 $f=\mathbf1_D$，在 $Q_R$ 的每站与距离至多 $s$ 的站对间平均分给正键，可取 $A_{xy}=\mathbf1_{\{x,y\in Q_R,\,0<|x-y|_\infty\le s\}}/(u_R |Q_s|)$。它有总质量 $\asymp R^3/u_R$，两端的未扰磁势都至少 $u_R$。故 $f^\top(C_t-G_0)f\ge t f^\top G_0 A G_0 f\ge c_0t V_R$。若这个真实加键试验有 $f^\top(G_t-G_0)f\le c_0t V_R/2$，则
$$
                          d_R\ge c(s/R)^3.                            \tag{6}
$$
这适用于同一原格的有限剂量及其零剂量右导数。若 $d_R\to0$，可取 $R d_R^{1/3}\ll s\ll R$。这时加在次宏观距离的键已产生正比例的磁响应，且 (5) 给出它与高斯二次扰动的误差。[在亚临界原态比较平滑步的无穷小响应 (8)–(10)](kinetic-remainder.md#在相关长度与观测窗可比时支付平滑的内部相对动量)

## 固定格距的增强跨过有限剂量

对仅满足 (4) 行和条件的核定义 $\varepsilon_R=u_R^{-1}\|\dot G_0|_D\|_\infty$，矩阵无穷范数为最大绝对行和。对每个固定 $k$，若所有增键的长度至多为 $k$，有
$$
 \sup_{A:\,{\rm range}(A)\le k}\varepsilon_R\longrightarrow0.        \tag{7}
$$
上确界受同一个 $C_A$ 约束。对 $i\in D$ 展开初始导数，第 $i$ 行求和得到 $\frac12\sum_{xy}A_{xy}\sum_{j\in D}\operatorname{Cov}_0(\sigma_i\sigma_j,\sigma_x\sigma_y)$。固定近根 $x,y$ 时，若 $i,j$ 均距近根至少 $L$，该协方差由两种交叉的二点乘积之和乘 $\eta_k(L)\downarrow0$ 上盖。这是原临界双源在固定近根的实际接通定理，对两远端相对距离一致。余项只需 Lebowitz 的交叉乘积上盖。$i$ 落在近区的 $x,y$ 行和只跨 $O_k(L^3)$ 个站，每站的长腿和至多 $C u_R$。对近区的 $j$ 求和亦至多 $O_k(L^3)$，余下一条长腿的和由 $C u_R$ 上盖。连同 $\sum_y A_{xy}\le C_A/u_R$，得到 $\|\dot G_0|_D\|_\infty\le C\eta_k(L)u_R+C_k(1+L)^3$。先送 $R$，后送 $L$，即证 (7)。[原双源近根定理 (2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md#有限远端冷侧及固定磁源)

对任意正核，沿直线加键有
$$
 0\le \dot G_t,\qquad
 \ddot G_t\le \dot G_t A G_t+G_t A\dot G_t .                          \tag{8}
$$
第一式是 GKS，第二式由 (3) 与负四阶的铁磁耦合单调性。写 $M(t)=\|G_t|_D\|_\infty/u_R$、$N(t)=\|\dot G_t|_D\|_\infty/u_R$。则 $M(t)\le M(0)+\int_0^tN(v)\,dv$，以及 $N(t)\le\varepsilon_R+2C_A\int_0^t M(v)N(v)\,dv$。$M(0)\le C_0$，先在 $M(t)\le2C_0$ 区间估计 $N(t)\le\varepsilon_R e^{4C_A C_0t}$，再用连续性延长这一区间。因而当 $\varepsilon_R\to0$，取充分小的常数 $c>0$，有
$$
 \sup_{0\le t\le c\log(1/\varepsilon_R)}
 \|G_t|_D-G_0|_D\|_\infty/u_R\le C\sqrt{\varepsilon_R}.             \tag{9}
$$
初导数为零时由同一积分不等式对所有有限 $t$ 成立。这个真加键估计可超过 $t\rho(G_0 A)=1$。在 (9) 的时段 $\Phi_G(t,0)$ 及其转置的行和至多 $e^{Ct}$，故在 $D$ 内的四阶输运费用至多 $e^{4Ct}d_R V_R^2$。若沿原列 $d_R\to0$，可同时取 $t_R\to\infty$，使真增强图的宏观方差与原态相差 $o(V_R)$，其同窗四点仍为 $o(V_R^2)$。四阶结论的观测窗支撑于 $D$ 且有界，比较用的 $\varphi_R$ 覆盖 $D$。[Camia–Jiang–Newman 的有号 Ursell 单调性](https://arxiv.org/abs/2207.12247) · [原作者订正后的证明](https://arxiv.org/html/2611.09151v1)

(7) 可对角选到某个 $k_R\to\infty$，对不超过这个格距的任意正核仍有 (9)。若沿一列能把原热响应的这份屏蔽推进到 $s\ge\eta R$ 的均摊核，任何固定 $\eta>0$ 由 (6) 即足以给原磁窗的非高斯子列。固定近根接通定理尚未给出随格距增大的速率。三维所余平方边际上，需要原有源图决定两端逐渐拉开时，屏蔽在 $R$ 的什么比例上消失。

## 一枚指定位移能否产生同样的磁响应

两枚微观端也可各取一个指定站。对 $x,y\in D$ 和 $0\le f\le\mathbf1_D$ 有
$$
       D_0(f,f,e_x,e_y)/u_R^2
                \le C\sqrt{d_R\,G_c(x,y)/h_R},\qquad h_R=u_R/R^3 .    \tag{10}
$$
事实上，对固定 $f,e_y$，末两槽在任意有号磁源上半正定。这由 Ding–Song–Sun 的任意场协方差上盖在零场取二阶导数得到。故左端未平方前的原四阶满足 $D_0(f,f,e_x,e_y)^2\le D_0(f,f,f,e_y)D_0(f,e_x,e_x,e_y)$。第二因子由 $\sigma_x^2=1$ 精确等于 $2(G_cf)(x)G_c(x,y)$。在第一因子上，将全部槽一起平移所有 $Q_R$ 位移，前三槽用更宽的固定形状上盖，最后一槽随位移求和。更宽四阶由原窗有限枚平移覆盖及四槽 Hölder 上盖，得到 $D_0(f,f,f,e_y)\le C d_R V_R^2/R^3$。这就给出 (10)。它在 $G_c(x,y)$ 小的部位避免了两枚尖磁端各自平滑的体积费用。[正四槽及对有号源的半正定性](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

令 $f=\mathbf1_D$，$x,y\in Q_R$，记一枚新键在原态的归一热响应为 $\tau_{xy}=\operatorname{Cov}_c(M_f^2,\sigma_x\sigma_y)/(2g_xg_y)$，$g=G_cf$。由累积量定义及 $g_x,g_y\ge u_R$，逐对有
$$
              d_R\ \ge\ c\,\frac{h_R}{G_c(x,y)}(1-\tau_{xy})^2 .     \tag{11}
$$
$\tau_{xy}$ 是两枚磁端按各自的磁势抽取后，源电流在并图中分属不同分量的概率。故只要有一对相距 $\ge\epsilon R$ 的根保住正的接通率，就能把这项尖端信息传给固定宽窗四点。尺度分数 $\epsilon$ 可任意小而固定。此处 $G_c(x,y)\le C_\epsilon h_R$ 由 MMS 和求和得出。

在三维 $H_R=u_R/R^{3/2}$ 的二幂前缀新高列，(10) 还能沿整个小固定剂量段输运。只要求 $A$ 满足 (4) 的行和条件，置 $n=|D|$、$\mathcal A=u_R A$。则对于 $0\le f,g\le\mathbf1_D$，
$$
 \frac{|f^\top(C_t-G_t)g|}{t V_R}
 \le C\sqrt{d_R}
 \left[\frac1n\sum_{x,y\in D}\mathcal A_{xy}
                   \sqrt{G_c(x,y)/h_R}+Ct\right],
                           \qquad 0<t\le t_0 .                        \tag{12}
$$
在 (2) 用宽源上盖两条已传回的外腿，并用 (10)。为估计内部链，给 $D$ 以均匀概率 $\mu$，置 $P=G_c|_D/u_R$、$B(x,y)=\sqrt{G_c(x,y)/h_R}$。前缀新高和 MMS 给 $G_c(x,y)/h_R\le C[R/(1+|x-y|_\infty)]^{3/2}$，故 $\|nP\|_{L^{3/2}(\mu^2)}+\|B\|_{L^3(\mu^2)}\le C$。$P,\mathcal A$ 均同时有有界的行和与列和，左乘或右乘它们在该 $L^{3/2}$ 上的范数有共同上界。将 $T_v^\top\mathcal A T_v$ 展开。零次链正是 (12) 显示的实键项。每条含至少一个 $P$ 的链，先把 $n$ 乘在其中一个 $P$ 上，两侧其余因子用上述行列和。最后与 $B$ 配对只需 Hölder。总次数 $l$ 有 $l+1$ 种摆法和因子 $v^l$，取 $t_0$ 充分小使所有正次数的和为 $O(t)$，代回时间积分即得。该估计也适用于只要求 $u_s/u_R\le C(s/R)^b$、某个固定 $b>1$ 的向后历史，幂包络改为 $3-b<2$。

例如在内窗安放统一方向、长度 $s$ 的平移键，取总强度 $\asymp R^3/u_R$。在高 $H_R$ 纪录上，若 $d_R[1+q(s)/h_R]\to0$，$q(s)=G_c(se_1)$，其真实有限剂量磁响应就与高斯预言相差 $o(t V_R)$。使用幂包络时，$s\gg R d_R^{2/3}$ 已足够。这里整个核可以只使用一对相反位移。与 (7)–(9) 的近根屏蔽同时使用时，仍须由原格决定哪些发散的两根间距保持一个正常数的接通率。
