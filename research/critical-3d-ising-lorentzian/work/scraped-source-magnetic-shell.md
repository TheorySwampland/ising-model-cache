# 刮去折叠源近邻子簇后的原磁谱壳

设精确临界原轴向指数 $p_*=3/2$，$q(k)=G(ke_1)$，$M=2+\max_{k\le R^2}k^{3/2}q(k)=R^{o(1)}$ 且 $M\to\infty$。按[原单侧折叠有源试验 (6)–(7)](endpoint-axial-window.md#真正要抑制的余图磁腿)取 $x,y,S$。本稿用的能量是原最近邻模型的洁净转移 $H_L$；由于原格置换对称，选 DCP 镜面的法向作时间即可。下式将 DCP 正常数通量留在真实奇磁能壳，并可检验其与**未穿孔的原单磁态**的重叠。另有一份作用于完整剩余图的随机动力学读数。[完整有源余图的实际热浴响应](folded-source-response-time.md)

## 被保留的近邻源孔

取 $b=\lfloor R/M^8\rfloor$，$\rho=\lfloor R/M^{17}\rfloor$，$j=R-y_1$。先在反射对称的自由外盒 $\Lambda$ 作原抽样，$D=\Lambda\setminus S$；$S_-$ 是含 $x,0$ 的未附面折叠源分量在源侧的顶点集。取 $K$ 为 $S_-$ 在 $x+Q_\rho$ 中从 $x$ 用真实所占最近邻边可到的部分。以下保留的一组记录 $\mathcal G$ 满足 $|x|_\infty,j\ge2b$、$|K|\le M^{10}\rho^{3/2}$、$y\notin S$。它们仍有

$$
            D_R E[\mathbf1_{\mathcal G}H_R]\ge c>0.                \tag{1}
$$

涉及 $D_R$、$q(2j)$ 的式子均按固定 $R$ 的自由耗尽读取，也可给足够大有限外盒使用任意小的绝对误差。$x$ 至 $0$ 的真实有源正边路径必离开 $x+Q_\rho$，故 $K$ 有一条从相邻磁根 $x$ 至盒边的真实最近邻路径；保留了该盒内折叠源分量从 $x$ 可见的全部枝条。

为证 (1)，在各预定 $x$ 的有源折叠中，先揭无源图的全体附面分量 $B$。记 $L$ 为剩余半图，$a_x=G_\Lambda(0,x)-G_\Lambda(0,\theta x)$。在 $L$ 中两层是一份 $0x$ 源加一份真空，并按 $G_L(0,x)$ 倾斜。完整源分量的一访公式因此给

$$
          a_x\Pr(w\in S_-\mid x,\text{避面})
                    =E_B[G_L(0,w)G_L(w,x)].                        \tag{2}
$$

根的 $2b$ 内盒及镜面 $2b+O(1)$ 领圈的原差腿通量上盖至多 $C M^2\sqrt{b/R}=O(M^{-2})$。在其余区域，$w\in x+Q_\rho$ 时 $G(0,w)\le CM(1+|x|)^{-3/2}$，$\sum_{w\in x+Q_\rho}G(w,x)\le CM\rho^{3/2}$。DCP 权有 $a_xG_\Lambda(y,\theta y)$，其中 $a_x$ 与 (2) 完全抵消。对 $x_1\le R/2$ 的部分求和，剩余两条长腿给 $CM^2$。靠镜半盒再付 $(R/b)^{1/2}$：这里 $|x|\ge R/2$，每层有 $O(R^2)$ 个点，轴向末腿按 $j\ge b$ 积分 $Mj^{-3/2}$。故

$$
 D_R E[\mathbf1_{|x|_\infty,j\ge2b}|K|]\le C M^7\rho^{3/2} .      \tag{3}
$$

过大子簇损失至多 $O(M^{-3})$ 的未归一通量，端点被删本来贡献零，从原下盖得到 (1)。端点的点态上下界与反射和上盖还给 $q(2j)\ge c M^{-1}j^{-3/2}$、$D_R\le CM^2$；前者直接在 DCP 的 $q(2j)[\chi_{8j}+2j\sum_{k\le8j}(k+2)q(k)]\ge c$ 使用 $M$。此处的 $M_{R^2}$ 方便后面把两个孔的镜距再加大。[原 DCP 定理及镜面领圈估计](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 近真空的无磁制备与带标记的反射态

对每份保留记录取 $n=\lfloor j/4\rfloor$，在 $c_*=R-n$ 作原整格时间切片，其反射记为 $\theta_0$。$K$ 及其所有关联键均在此切片的严格过去，离切片 $\asymp j$。在横向边长 $L$、时间无穷的完整原周期圆柱上写

$$
      F_K=\exp\!\left(-\beta_c\sum_{e:\ e\cap K\ne\varnothing}\sigma_e\right),
      \qquad b_K=\frac{\Phi(F_K)}{\langle F_K\rangle},\quad
      a_K=\frac{\Phi(F_K\sigma_y)}{\langle F_K\rangle},\quad
      a_0=\Phi(\sigma_y).                                          \tag{4}
$$

$\Phi$ 为这张切片的原热转移向量，内积用 $\theta_0$ 反射。乘 $F_K$ 恰删除原 $K$ 的全部关联键；孤立自旋保留在和式中。$\langle\Omega_L,b_K\rangle=1$。若 $\theta_m$ 表示关于 $c_*+m$ 的反射，对所有整数 $m\ge0$ 有

$$
 \begin{aligned}
  \langle b_K,e^{-2mH_L} b_K\rangle&=
      \frac{\langle F_K\theta_m F_K\rangle}{\langle F_K\rangle^2}=B_m,\\
  \langle a_K,e^{-2mH_L} a_K\rangle&=B_m G_{\mathrm{cyl}-K-\theta_m K}(y,\theta_m y),\\
  \langle a_K,e^{-2mH_L} a_0\rangle&=G_{\mathrm{cyl}-K}(y,\theta_m y).             \tag{5}
 \end{aligned}
$$

在 $m=n$ 时原镜面就是 $R$。最后两个磁腿均从下盖住完整 DCP 余图 $G_D(y,\theta y)$；对第二行还用 $B_m\ge1$。这是固定 $\Lambda$ 后用大 $L$ 将 $D$ 自由嵌入补孔圆柱的 GKS 比较；不会把红孔之外的另一份随机障碍加入判据。

对相距 $\asymp j+m$ 的两批待删键，各用一个 $[0,1]$ 参数从原耦合连续降至零。两孔对数配分比是两个参数的混合导数积分，每项为 $\beta_c^2\operatorname{Cov}(\sigma_e,\sigma_f)$。它非负，且由 Lebowitz 和 GKS 至多为两组完整格的跨孔二点乘积。每一孔至多 $6|K|$ 根键。因此对所用的 $m=0,n,\lceil jM^4\rceil$，固定 $R$ 后在充分大的圆柱有

$$
   1\le B_m\le\exp\{C |K|^2 M^2(j+m)^{-3}\}\le 1+O(M^{-5}).      \tag{6}
$$

因为 $|K|^2\le M^{20}\rho^3$ 且 $\rho/j\le C M^{-9}$，上式最后一步成立。固定 $R$ 所涉距离远小于 $R^2$；原周期圆柱二点可先取到无限自由态的相应点值，再用 MMS 和 $M$ 上盖，有限多个键对可一致选择 $L$。由此 $\|b_K-\Omega_L\|=O(M^{-5/2})$，而 $\|a_K\|^2\le CMj^{-3/2}\le CM^2 q(2j)$，$a_0$ 的范数有同样上盖。

## 真实单磁能壳

置 $m_*=\lceil jM^4\rceil$，取 $E_-=1/m_*$、$E_+=C_0\log M/n$，$C_0$ 为固定大数。两态在 $H_L\le E_-$ 上的平方质量各至多

$$
  e^2\langle a,e^{-2m_*H_L}a\rangle\le C M(j+m_*)^{-3/2}
                    \le C M^{-4}q(2j),\qquad a=a_K,a_0,           \tag{7}
$$

这里用 (5)–(6) 及删键单调。在高端 $H_L>E_+$，加热 $e^{-nH_L}$ 后的平方质量至多 $e^{-2nE_+}\|a\|^2\le CM^{-4}q(2j)$。在 (5) 的交叉项两端使用这些界和 Cauchy–Schwarz。记 $\Pi=\mathbf1_{[E_-,E_+]}(H_L)$，可同时保留

$$
 \begin{aligned}
  D_R E\!\left[\mathbf1_{\mathcal G}
   \frac{\|\Pi e^{-nH_L}a_K\|^2}{q(2j)}\right]&\ge c,\\
  D_R E\!\left[\mathbf1_{\mathcal G}
   \frac{\operatorname{Re}\langle \Pi e^{-nH_L}a_K,\Pi e^{-nH_L}a_0\rangle}
                                   {q(2j)}\right]&\ge c.            \tag{8}
 \end{aligned}
$$

两端总尾损失至多 $CM^{-4}D_R=o(1)$，而 (1) 在该批保留记录上仍有常数。$q(2j)$ 与最初自由外盒中的镜腿可在每个固定 $R$ 下逐个换回。精确量词可取先固定 $R,\Lambda$，再对含它的横向圆柱令 $L\to\infty$ 取下极限，随后耗尽 $\Lambda$，最后才令 $R\to\infty$。此时局部 $K$ 的所有可能值在每个固定 $R$ 只是有限集合，无需替无穷单电流先指定一种非局部抽样。若对谱端点有疑虑，也可换成覆盖此壳、支撑在加宽一倍壳上的连续截止，交叉项仍由同样的两端绝对尾界控制。

在这些图中 $2b\le j\le2R+O(1)$，所以整个壳位于真实格能量 $R^{-1+o(1)}$，排除了更小幂次的超低频和更大幂次的高频。第二式检验的 $a_0$ 在原单磁循环空间中。因为真实 $x\in K$，孤立 $x$ 的自旋在过去求和给 $\Phi(F_K\sigma_x)=0$，故 (8) 的 $a_K$ 也准确等于归一的 $\Phi(F_K(\sigma_y-\sigma_x))$。无磁制备在 (6) 中已接近真空；同一孔旁的微观一步磁梯度却能在真实低能单磁部分享有 (8) 的权重。对照在无孔无限原格，同一步差分对该壳的单磁态只添 $O(E_+)$ 的乘子：时间步用 $1-e^{-H}$，横移用全格的能动量谱锥。[无限原转移的硬能动量锥](local-transfer-cone.md)

若还需要原实时间读数，对每个记录取 $T_*=2m_*$ 并在 $0\le t\le T_*$ 上作算术积分平均。每个 $E\ge E_-$ 都有 $1-\sin(T_*E)/(T_*E)\ge1/2$。因此将 (8) 第一行的分子换为 $\frac1{T_*}\int_0^{T_*}\|(e^{itH_L}-1)e^{-nH_L}a_K\|^2dt$ 仍保留正的 DCP 通量。这里的形状依赖所抽的真孔和 $R$，$RE_+$ 也可次幂发散；没有把它认作题面所需的固定平滑磁源交换子。谱结论不含对原条件磁腿 $E[\mathbf1_{\mathcal I_R}H_R]$ 的固定负幂上盖。
