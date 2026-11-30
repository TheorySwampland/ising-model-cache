# 正场磁腿的终止概率与原自旋低能谱

令 $t=\beta_c-\beta\ge0$，$h>0$ 为无量纲均匀磁场，$m=m(t,h)$。记 $\Delta_\sigma(t,h)$ 为无限自由态在该磁场下、原时间转移的中心化点自旋谱的支撑下端，能量以一格为单位。记 $G^T_{\beta,h}(x)=\langle\sigma_0;\sigma_x\rangle_{\beta,h}$。取

$$
 p=\frac{\tanh h}{m(1+m\tanh h)} .
$$

对真实最近邻模型有

$$
  \Delta_\sigma(t,h)\ge-\log(1-p),\qquad
  \sum_x e^{p|x|_1/4}G^T_{\beta,h}(x)\le C/p .                         \tag{1}
$$

特别在精确临界沿实轴 $h\downarrow0$，$\Delta_\sigma(0,h)/h\to\infty$。这是由真实磁化给出的改进。已有 Lee–Yang 区质量下界在实轴给 $ch$。在 $p_*=3/2$ 分支，式 (5) 还在亚临界实际半响应场强给出单自旋谱边的幂次。式 (8) 用一个低频窗内的实际**谱权**给临界四点作证，允许正场谱边趋近零。[此前的谱边与临界四点判据](centered-ghost-window.md) · [Fröhlich–Rodríguez，推论 4](https://arxiv.org/pdf/1512.05707)

## 单源骨架在一个新格点的下一步

先取有限自由图。Aizenman–Fernández 的正场骨架规定在每个格点首先检查它自己的 ghost 键。给定根 $x$，抽取一份从 $x$ 通向 ghost 的完整骨架，按 $\rho(\omega)/m_\Lambda(x)$ 取权。给定一个尚未终止的确定前缀，令 $D$ 为删去该前缀已经检查的键所得的图，$y$ 为当前格点。链式分解把剩余权因子写为 $m_D(y)$。在首次抵达的物理格点 $y$，其 ghost 键尚未被检查。下一步立即沿该键终止的权因子恰为

$$
  \rho_D(y\to g_y)=
     \frac{\tanh h}{1+m_{D\setminus\{y,g_y\}}(y)\tanh h}.              \tag{2}
$$

分母是只放回一条 ghost 键的配分比。GKS 给 $m_D(y)\le m$，删去该 ghost 键后的磁化也至多 $m$。所以**条件于全部已检查前缀**，在每个首次抵达点立即终止的概率至少为 $p$。这一步保留余图自己的磁化分母。先前检查可能删掉很多别处的正场键。[Aizenman–Fernández，§4.1，式 (4.7)、(4.20)、(4.25)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

记 $N$ 为整条骨架访问的不同物理顶点数，$Y$ 是最后的物理顶点。每多访问一个不同点都须在上一个首次抵达点继续，故 $\mathbb P(N\ge k+1)\le(1-p)^k$，同时 $|Y-x|_1\le N-1$。现在令 $K_\Lambda(x,y)$ 为文献中先到 $y$ 的物理骨架权和。每条这样的骨架可立即加上 $y$ 的 ghost 步，其余图因子由 (2) 下盖。反之，以 $g_y$ 为终点的完整骨架也只能在首次抵达 $y$ 时踏上那条键。因此

$$
      p\,G^T_{\Lambda,\beta,h}(x,y)
      \le p\,K_\Lambda(x,y)\le\mathbb P(Y=y).                            \tag{3}
$$

第一个不等式是原正场骨架核对截断二点的比较。由几何尾有 $E\exp\{p(N-1)/4\}\le C$，也有 $G^T_{\Lambda,\beta,h}(x,y)\le p^{-1}(1-p)^{|x-y|_1}$。固定参数和格点后取自由耗尽，非负求和用 Fatou。沿一轴作正谱表示即可得到 (1)。同一计算给真实二阶矩长度 $\xi_2^2=\sum_x |x|_2^2 G^T_{\beta,h}(x)/(6\chi(t,h))\le C/[p^3\chi(t,h)]$。[原核的定义及截断比较，式 (4.16)–(4.22)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

## Lee–Yang 区内的延拓

设 $z$ 是均匀复场，$0<|z|\le1/4$、$\Re z>0$。把 $\Delta_{\mathbb C}(\beta,z)$ 定义为沿一轴的截断二点绝对值的负对数指数下极限。则

$$
       \Delta_{\mathbb C}(\beta,z)
         \ \ge\ c\,\frac{\Re z}{m(t,2|z|)} .                             \tag{4}
$$

证明用到无限体积截断二点在右半平面的解析性，及其在该半平面每个紧集上一致于两点位置的上界。Fröhlich–Rodríguez 引理 2 的论证由带有限磁源的热力学解析性及 Cauchy 估计给出这一上界。取 $r=|z|$，先设 $\Im z>0$。在矩形 $\epsilon<\Re(w/r)<3,\ 0<\Im(w/r)<3$，把底边的 $w/r\in[1/2,2]$ 单列。在这一段，(1) 的证明给一致空间上界 $C_{\beta,r}\exp[-c nr/m(t,2r)]$，其中 $n$ 是轴上格距。在其余边界用紧集上界。对 $\log|G^T_{\beta,w}(n e_1)|$ 用两常数定理，先令 $n\to\infty$，然后 $\epsilon\downarrow0$。在标准正方形 $(0,3)^2$，底边区间 $[1/2,2]$ 对第一象限单位圆弧上点 $\zeta$ 的调和测度至少为 $c\Re\zeta$。在 $\zeta\to i$ 处用左边界正的向内法导数，在 $\zeta\to1$ 处边界值为一，中间为正的紧集。代入 $\zeta=z/r$ 得 (4)。下半平面用共轭，实轴已有 (1)。这一步在每个固定复场先取格距极限，前因子可以依赖 $z$ 和 $\epsilon$。[Fröhlich–Rodríguez，引理 2 及式 (2.8)–(2.9)](https://arxiv.org/pdf/1512.05707)

## 在真正的半响应外场求质量

设 $p_*=3/2$，令 $u=\max(t,h^{2/3})$。该分支已知 $m(t,h)/h=u^{-1+o(1)}$、$\chi(t,h)=u^{-1+o(1)}$，零场锐长度 $L(t)=t^{-2/3+o(1)}$。于是

$$
 \Delta_\sigma(t,h)\ge c/L(t),\quad
 \Delta_\sigma(t,h)\ge u^{1+o(1)},\quad
 \Delta_\sigma(t,h)\le u^{2/3+o(1)}.                                    \tag{5}
$$

首项在 $t=0$ 取零，由 GHS 和零场的 Simon–Lieb 指数迭代给出。第二项用 (1)。对第三项，先由正谱和 GHS 在 $r=\max(1,\lceil1/\Delta_\sigma\rceil)$ 得 $\chi(t,h)\le C s_r$，其中 $s_r=\sum_{|x|_\infty\le r}G_c(x)$。内盒直接求和，外部每层用 $G^T_{\beta,h}(n e_1)\le e^{-\Delta_\sigma(n-r)}G_c(r e_1)$，并用 $r^3G_c(r e_1)\le C s_r$。端点 $s_r=r^{3/2+o(1)}$ 给 (5)。[联合等温线与锐长度](ghost-crossover-scale.md) · [原正场轴向谱的空间上界](centered-ghost-window.md)

在 $h=t^{3/2+o(1)}$ 上，(5) 两端给 $\Delta_\sigma(t,h)=t^{2/3+o(1)}$。这包括真实 $m(t,h_{1/2})=h_{1/2}\chi(t,0)/2$ 的场，也包括下述温磁联动。记 $B_R=\sum_{Q_R}G_c^2$、$d_R=\sqrt{R^3 B_R}$、$v_R=\sqrt{s_R/R^3}$。取 $t_R=1/d_R$，调正实场使 $m(t_R,h_R)=v_R$。在本分支 $t_R=R^{-3/2+o(1)}$、$v_R=R^{-3/4+o(1)}$。分别考虑 $h_R^{2/3}\le t_R$ 及反向情形，代入 $m/h=u^{-1+o(1)}$ 都给 $h_R=t_R^{3/2+o(1)}$。因而在**全部整数尺度**有 $\Delta_\sigma(t_R,h_R)=R^{-1+o(1)}$。这个结论允许 $R\Delta_\sigma$ 缓慢趋零。[真实半响应场的幂次](ghost-crossover-scale.md) · [齐次降温窗](thermal-operator-weight.md)

## 一枚固定体源的低能谱权

以下不假设 $p_*=3/2$。取已无条件选出的高振幅记录 $R$，使 $s_{2^jR}\ge c_*2^{3j/2}s_R$ 在一个随记录趋于无穷的前向二幂窗内成立。仍取 $0\le t_Rd_R\le T$ 固定有界。磁源用 $Y_R(f)=(R^3v_R)^{-1}\sum f(x/R)\sigma_x$ 定标，与题面规范相差有界且离零的正因子。取非负光滑 $f$，格点和除以 $R^3$ 趋于一，空间支撑固定，整个时间支撑在固定正时间区间内，远离反射面。在真实均匀场下将每个点自旋减去 $m$。用此 $f$ 在原转移半空间制备 $A_{\beta,h,R}$，记 $d\nu_{\beta,h,R}$ 为其 $RH$ 正谱测度。对正整数 $k$，Laplace 矩就是两份反射体源再隔 $kR$ 格时的截断二点；其零阶矩一致有界，由 GHS 及固定磁化的二矩上界给出。

写 $q(n)=G_c(ne_1)$。沿该组记录，对任意先固定的 $k\ge1$ 都有

$$
 \liminf_R q(\lceil kR\rceil)/v_R^2\ge c(1+k)^{-2},\qquad
 \liminf_R \int e^{-kE}\,d\nu_{\beta_c,0,R}(E)\ge c_f(1+k)^{-2}.       \tag{6}
$$

取二幂 $M\asymp (1+k)^{4/3}$，常数足够大。前向增长给 $s_{MR}\ge c_* M^{3/2}s_R$，滑动红外给 $s_{\lceil kR\rceil}\le C(1+k)^2s_R$。因此两盒之间的质量至少 $cM^{3/2}s_R$，MMS 从上把它盖于 $C(MR)^3 q(\lceil kR\rceil)$，即得首式。两份体源中的任一点对，其 $\ell^1$ 距离至多 $C_f(1+k)R$，MMS 从下和打包后的正权给第二式。常数独立于每个先固定的 $k$，所需记录起点可以依赖 $k$。由齐次温窗，固定 $k$ 的第二式还在 $\beta_c-t_R$ 的零场成立。[高振幅记录的存在，式 (4)](centered-ghost-window.md) · [固定热滤波及温度比较](thermal-operator-weight.md)

给 $0<\lambda\le1/2$，取整数 $k=\lceil C\lambda^{-1}\log(2/\lambda)\rceil$，$C$ 足够大，使 $e^{-k\lambda}\sup\|\nu\|$ 至多为 (6) 下界的四分之一。由 (6) 有

$$
 \liminf_R \nu_{\beta_c,0,R}([0,\lambda])
        \ge c_f\frac{\lambda^2}{[\log(2/\lambda)]^2}.                    \tag{7}
$$

亚临界零场同样成立。真实正场满足 $m(t_R,h_R)\le K_0 v_R$，$0<K_0<\infty$ 固定。若在一条子列上

$$
 \nu_{\beta_c-t_R,h_R,R}([0,\lambda])
    \le c_1\frac{\lambda^2}{[\log(2/\lambda)]^2}                         \tag{8}
$$

且 $c_1>0$ 足够小，则在**原尺度 $R$** 上，精确临界一枚固定光滑体源有至少 $c_f K_0^{-2}[\lambda/\log(2/\lambda)]^6$ 的归一化负四点。取上方的 $k$，(8) 使正场的 $k$ 时 Laplace 矩比冷侧零场少 $c_f k^{-2}$。把两枚反射且平移后的正测试相加成 $S$。零场方差在固定正常数间，正场归一均值至多 $C_f K_0$；相加前两方差各自也只能由 GHS 降低。因此 $S$ 的零场到正场方差至少损失 $c_f k^{-2}$。在同一温度用真实均值、方差、负四点的不等式，再用零场负四点的耦合单调回到临界，即得结论。这里 $\lambda$、$k$ 和体源均先固定，只以原场紧性传递这一个四点。[正场方差损失与原负四点，式 (1)](centered-ghost-window.md)

## 单位块均值处仍存的谱权

在同一批记录、同一温度窗，只假设 $m(t_R,h_R)\le K_0 v_R$。存在仅依赖 $K_0,c_*$ 及原模型常数的固定非负光滑正时间源 $f_*$、有限 $\Lambda_*>0$ 及 $c_{\rm wt}>0$，使

$$
    \liminf_R\nu_{\beta_c-t_R,h_R,R}^{\,f_*}([0,\Lambda_*])
       \ \ge\ c_{\rm wt}>0.                                              \tag{9}
$$

为说明小距离上的代价，先取临界 $Y_R$ 的任一协方差切点。它在离开原点时有径向正质量表示
$C(r)=(4\pi r)^{-1}\int_0^\infty e^{-r\sqrt a}\,d\alpha(a)$。可能的接触项只在原点。长距离常数项由滑动红外的 $q(kR)/v_R^2\le C/k$ 排除。(6) 和局部正测试给每个切点在 $1\le r\le2$ 上 $C(r)\ge c>0$，常数一致。因 $rC(r)$ 不增，在 $0<r\le1$ 更有 $C(r)\ge c/r$。[任意切点的径向性与正质量表示](positive-shell-jump.md)

令 $f_*$ 为空间和时间半径均小于 $\epsilon/4$、中心时间 $2\epsilon$、积分为一的光滑体源。反射后再平移 $\lfloor\epsilon R\rfloor$ 格时，两个支撑间距离在 $[c\epsilon,C\epsilon]$。对每个临界切点，上述核给相应的两点热矩以 $c'/\epsilon$ 的下界。所有切点的下界相同，且齐次冷态零场的矩差趋零。GKS 给 $G^T_{\beta,h}\ge G_{\beta,0}-m^2$，两枚正测试的磁化扣项至多 $K_0^2(1+o(1))$。先取 $\epsilon$ 足够小，正场下该正时间热矩仍有正常数下界。$\nu^{f_*}$ 总质量由相同固定体源的零场二点一致上盖。这时取 $\Lambda_*$ 足够大就能将 $E>\Lambda_*$ 的热矩压低到已得下界的一半，证明 (9)。特别地，真实单位块场 $m=v_R$ 也满足 $\limsup_R R\Delta_\sigma(t_R,h_R)<\infty$。这里的正权位于一个有限宏观能窗，式 (8) 询问的是更低能带中的**相对亏额**。

在精确临界 $m(0,h_R)=v_R$ 时，已得逆等温线界 $h_R/m(0,h_R)\le C v_R^2/\log\log(1/v_R)$。三维红外给 $R v_R^2\le C$，所以单独将 (1) 右端放大 $R$ 仍只能给一个趋零的下界。联合温窗的端点结果 (5) 和真实低能权 (9) 均未强制 (8) 中的亏额或 $R\Delta_\sigma$ 的正下极限。尺度无关的零场四点尚待证明。[临界实场与温磁交叉](ghost-crossover-scale.md)
