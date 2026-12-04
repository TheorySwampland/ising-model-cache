# 厚壳清除中两处相近磁端的平方费用

取三维临界自由态，$q(r)\asymp r^{-3/2}\ell(r)$、$\ell>0$ 慢变。记 $n=R^3$、$u=u_R=\sum_{Q_R}G$、$h=u/n$、$J_R=u^2/n$。$\varphi_R$ 是固定非负体磁窗，在工作盒及必要的固定倍数平移所用区域有正平台。其方差 $V_R\asymp nu$，$d_R=D(\varphi_R^4)/V_R^2$，$D=-\kappa_4$。所有半径的 $d$ 用同一形状。对角位置 $i=j$ 也按两枚标签计。控制一次清除在整片厚壳上产生的磁势平方跳，需要同一原图中的正量
$$
  \mathcal N_R=\frac1{n u^3}\sum_{i,j\in Q_{C R}}
                G(i,j)D(\varphi_R,\varphi_R,e_i,e_j).                \tag{1}
$$
每个大 $R$ 有 $\mathcal N_R\le C_\eta d_R^{2/3-\eta}$，每个固定 $\eta>0$ 成立；双侧正对数幂包络可取 $2/3$。还可从真正的原半径中选一列，在其上
$$
                        \mathcal N_R\le C d_R\log(e^2/d_R).                    \tag{2}
$$
选择不需预先给 $d_R$ 收敛速度。由此，全高斯反设要求同一枚大足迹真簇在厚壳里至多占 $C u_R\sqrt{d_R\log(e^2/d_R)}$ 个站，仍有正常数原概率，且保留四张端片及两种不同的本色跨壳配对。

## 将两近槽合在同一枚小磁窗

把 $i,j$ 的距离按二幂 $r$ 分壳。用边长 $r$ 的不交小立方归属 $i$，在其固定倍数扩大盒中计 $j$。正四阶及四个正槽的 Hölder 给每盒
$$
 \sum_{i,j\text{ 在该扩盒}}D(\varphi_R,\varphi_R,e_i,e_j)
             \le C V_R V_r\sqrt{d_R d_r}.
$$
扩大盒可由固定枚平移的 $r$ 平台覆盖，展开再用同一 Hölder 就能使用 $d_r$。以相同理由，任一固定倍数增加对全窗四阶只付常数。每壳 $\sup G(i,j)\le C u_r/r^3$，共有 $O((R/r)^3)$ 枚盒，代入 (1) 给
$$
                \mathcal N_R[r,2r)\le C \frac{J_r}{J_R}\sqrt{d_Rd_r}.
                                                                         \tag{3}
$$
此式本身仅用固定倍径的原磁腿比较，即使两点振幅不规则也成立。相比单独上盖 $D(\varphi_R^2,i,j)$，(3) 保留了短尺度原四点。[正磁槽的 Hölder 与单对靠近的盒计数](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

另有两端范围的界。对 $\rho R\ge1$、$0<\rho<1/2$，每个充分小的固定 $\eta>0$ 有
$$
 \begin{split}
 \mathcal N_R[|i-j|\le\rho R]&\le C_\eta\sqrt{d_R}\,
                                      (\rho+1/R)^{3/4-\eta},\\
 \mathcal N_R[|i-j|>\rho R]&\le C_\eta d_R\,\rho^{-3/2-\eta}.
 \end{split}                                                          \tag{4}
$$
第一项用 $D(\varphi_R^2,i,j)/u^2\le C\sqrt{d_R\,G(i,j)/h}$，来自原四阶末两槽的半正定性及平台上的平移比较；按半径对 $G^{3/2}$ 求和。第二项用全窗近对权总额 $\sum_{i,j}D(\varphi_R^2,i,j)\le C d_R(nu)^2$，只把额外的 $G$ 上盖为此范围内的最大值。Potter 界及 MMS 给 (4) 的几何幂。取 $\rho=d_R^{2/9}$ 即给全尺度的 $2/3-\eta$，按所需的最终损失先减小 (4) 中的 $\eta$。正对数幂在所有短半径有 $G(z)/h\le C[R/(1+|z|)]^{3/2}$，可在 (4) 取 $\eta=0$。原反泡下盖使 $d_R^{-1}=R^{o(1)}$，无需在微观截止附加误差。$d_R$ 有正下界时可统一放大常数。[真实删根报告的两尖端费用 (4)](thermal-root-information.md#体温差和真实接缝的不同尺度)

现给 (2) 的取列。写 $R=2^j$，令 $a_j=J_{2^j}$、$d_j^\circ=d_{2^j}$。在半径 $2^N$ 刷新 $H_R=u_R/R^{3/2}$ 的纪录时，$a_k\le a_N$ 于 $k\le N$，且 $B_{C2^N}\le C N a_N$，故 $d_N^\circ\ge c/N$。只需剩余分支中 $H_R$ 的无界纪录；若 $H_R$ 有界，已有振幅峰定理排除全高斯。选使 $(1+j)^2a_j\sqrt{d_j^\circ}$ 在 $j\le N$ 达到最大的一步。由 $d_j^\circ\le2$ 和上述两项，
$$
 j\ge c N^{3/4},\qquad d_j^\circ\ge c/N,\qquad
 \frac{a_k}{a_j}\sqrt{d_k^\circ}
       \le \left(\frac{1+j}{1+k}\right)^2\sqrt{d_j^\circ}
                                    \quad(k\le j).                    \tag{5}
$$
若取严格意义上的剩余反设，$d_j^\circ\to0$。在 $R(d_R)^2\le r\le R$ 的二幂，$j-k=O(\log N)=o(j)$，(3) 每壳至多为 $C d_R$，壳数至多 $C\log(e^2/d_R)$。固定倍数 $R\le r\le C R$ 的末层，可用 (4) 的第二式及固定比例划分。比 $R d_R^2$ 更细的部分由 (4) 第一式一次上盖，取 $\eta<1/4$ 即为 $O(d_R)$。证得 (2)。在双侧正对数幂分支也可直接取 $d_{2^j}(1+j)^2$ 的向后纪录，因 $d_{2^j}\gtrsim1/j$ 且 $J_r/J_R\le C$ 于 $r\le R$。[振幅纪录及单格原四点下盖 (2)](bubble-four-point-bound.md#从原临界格点到场子列)

## 在同一个壳容许多大的清除剂量

在壳 $P$ 的原站各以 $1/u$ 响钟，移去普通双真空里所有碰钟分量。令 $\mathcal A_T$ 为留到时刻 $T$ 的平均余图磁核，使用格胞内积与 $G/u$ 的无量纲算子。取已有的两枚有号有限体源 $w^\#,v^\#$，其真实 $L^2$ 格胞范数一致有界，且在同格从属参照下壳上两磁势恰为零。$E_T$ 是原协方差的确定岭回归与 $\mathcal A_T$ 的差。平方跳正公式及平移平均给
$$
     E_T(w^\#,w^\#)+E_T(v^\#,v^\#)
                  \le C T^2 \mathcal N_R[1+T^2 R^{-2\zeta}],
                    \qquad T\ge1.                                    \tag{6}
$$
为见具体费用，对任一确定有限源先取覆盖其支撑的同形正平台。在原根的平方跳上盖中，未利用 $G^{3/2}$ 估计以前，核正是 (1) 的正被积项。给有号权取绝对值，用所有共同平移的 $L^2$ 计数把系数移到外面，得到至 $T$ 的磁势跳平方总和至多 $C T \mathcal N_R \|w^\#\|_{2,n}^2$。在确定终端回归中再付 $T$；另一项先付 $T^3$，其终端系数在壳上的平方范数至多 $C R^{-2\zeta}$。两源都如此。这里 $\mathcal N_R$ 的 $C$ 和原平台可以在开始选大固定倍，以纳入所需的平移。中间余域各按自己的磁核计费，右端的原核仅作上盖。[终端回归及同站平方跳的精确恒等式](../../critical-3d-ising-free-tangent/work/bulk-mask-increment.md#冻结终端线性系数的正误差) · [平移平方平均](separator-dose-rate.md#终端系数只付空间平方平均) · [两枚壳上零势的有限源](graded-separator-absorption.md#让精度源在固定立方内实现)

因此对于 $T=R^{o(1)}$，混合磁量的替换只付 $C T\sqrt{\mathcal N_R}+o(1)$。在 (5) 的半径取 $T=c_0[d_R\log(e^2/d_R)]^{-1/2}$，或在任意正对数幂半径取 $T=c_0d_R^{-1/3}$，$c_0$ 小固定。一般慢变包络的每个大半径可用 $c_\eta d_R^{-1/3+\eta}$。若 $d_R\to0$，原厚壳清除后内核与外磁窗仍保有定比例两点。对该余图施四个原磁端的跨壳四圈、擦掉时钟，同一枚普通无源分量在预先定出的两内两外面片上各占至少 $c u_R/R$ 站，而
$$
                     |K\cap P|\le C u_R/T                            \tag{7}
$$
以正常数概率实现。两份同带四端的真电流还能在该簇上分别实现不同的本色跨壳配对。全程使用真实壳站，时钟不观察源流的颜色。[厚壳实际余域到同一枚四标簇 (2)–(5)](vacuum-shell-crossing.md#厚壳清除后留下的实际磁量)

同一个 $T$ 使确定单盒的真实自由出口 $m_R=\beta_c\sum_{x\in \mathcal N_R,y\notin \mathcal N_R,\ x\sim y}G^{\rm f}_{\mathcal N_R}(0,x)$ 至少为 $c\sqrt T$。在分撒内小盒的版本，置 $A=1+J_R$、$\lambda\asymp A^{-1}$ 为小盒覆盖的磁量份额，(6) 及旧小盒的同温出口给
$$
                c\lambda\le C A/\sqrt T+C T\sqrt{\mathcal N_R}+R^{-\zeta+o(1)}.
$$
取 $T=C_0(A/\lambda)^2$ 可知 $\mathcal N_R\ge c(1+J_R)^{-10}$。选 (5) 的原半径，遂有
$$
 d_R\log(e^2/d_R)\ \ge\
        c\,\max\{m_R^{-4},(1+J_R)^{-10}\}.                            \tag{8}
$$
固定正对数幂的所有半径另有 $d_R\gtrsim\max\{m_R^{-6},(1+J_R)^{-15}\}$；一般慢变时幂次可作任意小的相应损失。这里的 $J_R$ 仍可无界。[同一真实出口与分撒内盒 (7)–(10)](graded-separator-absorption.md#把内源铺在互相分离的自由小盒)

式 (7) 减少了真实四端穿越可以占用的壳站数。若用改变壳键强度来反推，完整分量的未归一热比较还要保住同一批磁端的权；上面的平方费用也可代入该比较。现有下盖仍允许这些薄分量在三维出现。
