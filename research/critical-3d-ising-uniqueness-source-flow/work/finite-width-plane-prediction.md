# 任意实宽和增长预测预算下的磁窗误差

在原三维最近邻临界格上采用[远隔双磁窗的格面实验](bilocal-plane-spectrum.md)中的同一正测试。即 $\widehat\eta(k)=\exp(1-\sqrt{1+|k|^2})$，$0\ne\varphi\ge0$ 光滑紧支于 $(1,2)$，$Y_R(s)$ 为题面归一的 $\eta\otimes\varphi$ 磁窗沿时间正向平移 $4\lfloor R\rfloor+2\lfloor s\lfloor R\rfloor\rfloor$ 格，$0\le s\le1$。另一窗在同一深度横移 $a=\lceil R^{4/3}\rceil e_1$。将乘积在零时格面上的条件期望中心化，记为 $M_R(s)$。以 $q$ 种可随 $R$ 变化的任意非线性面观测及其全部水平平移的共同线性张成预测整段 $M_R(s)$，最小最坏均方误差记为 $D_{R,q}$。

取原格单窗的反射二点
$$
 b_R=E[(\theta Y_R(0))Y_R(0)],\qquad
 L_R=1+\log_+(1/b_R),\qquad e_R=R^{-1/3}\sqrt{\log(2+R)} .
$$
这个 $b_R$ 是可测的反射协方差，本稿以 $b(1/R)$ 表示题面的场归一因子。对所有充分大的实数 $R$、每个整数 $q\ge1$，
$$
 c b_R^2\exp[-C(q+\sqrt{qL_R})]-C e_R
 \ \le D_{R,q}\le \min\{C4^{-q},\, b_R^2+C R^{-2/3}\}.             \tag{1}
$$
特别地，给定 $0<\kappa<1/3$，当 $q_R=o(\log R)$，有
$$
 \log(D_{R,q_R}\vee R^{-\kappa})
    =\log(b_R^2\vee R^{-\kappa})+o(\log R).                         \tag{2}
$$
即使该原宽正朝白噪声切线靠近，也可在同一个原宽读出反射二点的截断幂指数。对两个半径分别用 (2)，各自按 $\log R$ 换算的截断指数差只产生 $o(1)$ 误差。

## 原格二点的有限精度

用原轴谱正测度 $\nu$ 写 $F(u)=\int (u+\tau)^{-1}\nu(d\tau)$。相邻单元的原格角向比较给 $|\widehat G(k)-F(|k|^2)|\le C/|k|$ 在小动量成立。令 $A_R=R^3 b(1/R)^2\asymp1/\chi_R$，用连续参照动量密度 $A_RF(|k|^2/R^2)$，其 Yukawa 测度 $\rho_R$ 为 $R^2 A_R\nu$ 经 $\tau\mapsto R\sqrt\tau$ 的推前。写
$$
 S_R(1)=\int(1+m^2)^{-1}\rho_R(dm)
          = A_RF(R^{-2})\asymp1 .
$$
这保留了原磁测度，容许质量向无穷逃逸。用临界全宽下盖 $\chi_R\gtrsim R^{4/3}$。[角向比较，式 (1)](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md) · [轴谱、归一与全宽下盖](relative-momentum-profile.md)

给 $s_i,s_j\in[0,1]$，记 $c_{ij,R}(v)$ 为横移 $v\in\mathbb Z^2$ 的反射双磁腿中的单腿二点 $E[(\theta Y_R(s_i))\tau_vY_R(s_j)]$，$c^*_{ij,R}(z)$ 为同样测试在上述连续参照中的二点，时间平移准确取 $4+2s_i,4+2s_j$。在所有横移、深度上一致有
$$
 |c_{ij,R}(v)-c^*_{ij,R}(v/R)|\le C R^{-1/3},\qquad
 c_{ij,R}(v)+c^*_{ij,R}(v/R)\le C/(1+|v|/R).
$$
首式可在放大动量写出两窗的 Poisson 求和。主 Fourier 像乘密度差，低动量花 $C A_R R\int |k|^{-1}|\widehat{\eta\otimes\varphi}(k)|^2 dk$。其余像及中心元胞内 $|k|\ge cR$ 的尾，由测试的快速下降和红外界给任意预定逆幂；在小动量处 $|k|^{-2}$ 的奇性可积。参照密度在全动量由 $C\max(1,|k|^{-2})$ 支配，故各时间平移取整、横向误差一格均至多 $C/R$。第二式对真实磁窗由前稿的原格行和；对参照，将水平窗按单位盒分割，其时间支撑与反射相隔固定距离，在 $|x|\ge1$ 用 $\int e^{-m|x|}\rho_R(dm)\le C S_R(1)$ 即得。

记 $K_{ij,R}$ 为原预测 $M_R(s_i),M_R(s_j)$ 的水平协方差谱。在固定环带 $\mathcal A=\{1\le |p|\le2\}$ 上，
$$
 \|K_{ij,R}-\widehat{(c^*_{ij,R})^2}\|_{L^2(\mathcal A)}\le C e_R. \tag{3}
$$
逐点四磁换源给前稿式 (3)，使原格协方差与 $c_{ij,R}^2$ 的归一水平 $L^2$ 距离至多 $C\sqrt{\log(2+|a|/R)}/(|a|/R)$。将后者按格方胞作常值插值，与 $(c^*_{ij,R})^2$ 的差在宏观距离 $r$ 处至多 $C\min\{R^{-1/3}/(1+r),(1+r)^{-2}\}$。平方积分到 $r=R^{1/3}$ 再加外尾给 $C e_R$ 的 $L^2$ 范数。由 Plancherel 转回谱；方胞插值的 Fourier 因子在环带离一至多 $C/R$。所有常数对深度对一致。

## 保住接近白噪声时的振幅

写 $b^*=c^*_{00,R}(0)$，此处两个深度均为零。定义
$$
 w(k,m)=|\widehat\eta(k)|^2\,\frac{e^{-8E}}{2E}
             \left(\int\varphi(t)e^{-tE}dt\right)^2,\qquad
 E=(|k|^2+m^2)^{1/2},\qquad
 v(m)=\int w(k,m)\frac{d^2k}{(2\pi)^2}.
$$
则 $b^*=\int v(m)\rho_R(dm)$。有 $v(m)\le C(1+m)^{-1}e^{-8m}(\int\varphi(t)e^{-tm}dt)^2$；$m\le1$ 时在二维单独使用 $|k|^{-1}$ 的局部可积性。由 $S_R(1)\le C$，可取 $1\le M\le C[1+\log_+(1/b^*)]$，使 $m\le M$ 至少保住 $b^*/2$ 的该项积分。

在深度 $s_j=\delta j/q$，$0\le j\le q$，取 $\delta=q/(q+M)$。固定 $p\in\mathcal A$。矩阵 $\widehat{(c^*_{ij,R})^2}(p)$ 的二次型，由两磁腿的水平卷积给出，对 $m_1,m_2,k$ 用正权 $w(k,m_1)w(p-k,m_2)\rho_R(dm_1)\rho_R(dm_2)d^2k/(2\pi)^2$ 积分
$$
       \left|\sum_{j=0}^q d_j e^{-2\delta j (E_1+E_2)/q}\right|^2 .
$$
其中 $E_1=(|k|^2+m_1^2)^{1/2},E_2=(|p-k|^2+m_2^2)^{1/2}$。保留 $m_i\le M$。固定 $k=r\omega$ 的极角，将总能量 $E_1+E_2$ 限在 $[B,B+q]$，$B=m_1+m_2+12q$。在 $r\ge4$ 总能量严格递增、导数至多二，而 $r=4$ 时能量不超过 $m_1+m_2+10$。因此每个目标能量都有唯一解，且 $r\,dr\ge c\,d(E_1+E_2)$。每个 $E_i-m_i\le13q$，所以 $r\le C(q+\sqrt{qM})$。两窗水平 Fourier 权只花 $\exp[-C(q+\sqrt{qM})]$。时间指数与两个 $\varphi$ 积分相较零动量值的损失至多 $\exp(-Cq)$；两个 $1/E_i$ 相较 $(1+m_i)^{-1}$ 各至多花一个 $C(1+q)$ 因子。故径向权至少为
$$
 c v(m_1)v(m_2)\exp[-C(q+\sqrt{qM})]\,d(E_1+E_2).
$$

令 $x=e^{-2\delta(E_1+E_2)/q}=x_0 y$，$x_0=e^{-2\delta B/q}$，则 $y\in[e^{-2\delta},1]$。这个区间长至少 $c\delta$；次数 $q$ 的多项式平方积分至少为 $(c\delta)^{2q+1}e^{-Cq}$ 乘其单项式系数平方和。将区间仿射拉到 $[0,1]$ 后展开移位 Legendre 基即可：第 $j$ 个归一基的单项式系数总和至多 $C^{j+1}\delta^{-j-1/2}$。这里系数为 $d_jx_0^j$，且 $x_0^{2q}=\exp(-4\delta B)\ge e^{-Cq}$。再用 $q\log(1+M/q)\le C\sqrt{qM}$，并对限制的两份质量积分，得环带每点的最小特征值至少为
$$
             c(b^*)^2\exp[-C(q+\sqrt{qM})].
$$
这一步允许任意 $q$ 和每个 $R$ 自己的质量分布；以相对最小能量的窗口积分、按质量缩短采样深度，保住了平方振幅。

每个水平动量的预测空间秩最多为 $q$。因此 $(q+1)D_{R,q}$ 大于等于原 Gram 矩阵最小特征值的环带积分。[格面秩界 (2)](plane-source-spectrum.md) 用 (3) 比较两 Gram，积分特征值差的绝对值至多 $C(q+1)e_R$，由 Frobenius 范数及环带有限面积得到。除掉 $q+1$，使该因子在主项内并入 $\exp(-Cq)$，得到 (1) 的下盖。若 $b_R\ge2C R^{-1/3}$，$|b_R-b^*|\le C R^{-1/3}$ 使 $b^*\ge b_R/2$；其余 $b_R^2$ 已小于误差。上盖第一项由时间转移的统一 Taylor 预测。为得第二项，直接取零预测器：时间转移是收缩，故最大预测范数在 $s=0$，其平方与 $b_R^2$ 的差由前稿四点式在 $v=0$ 控制为 $C(|a|/R)^{-2}$。在 $b_R^2\ge R^{-\kappa}$ 的区间，$q=o(\log R)$ 给 $q+\sqrt{qL_R}=o(\log R)$，足以吸收 $e_R$。更小的 $b_R$ 由上盖和截断直接处理，得到 (2)。

## 哪些真实尺度一定有对数代价

记 $P=\limsup_{R\to\infty}\log\chi_R/\log R$。令 $g(n)=G(ne_1)$。Duminil-Copin–Panis 的三维临界折叠下界、MMS 及 $\chi_R\lesssim_\epsilon R^{P+\epsilon}$ 给 $g(n)\gtrsim_\epsilon n^{-P-\epsilon}$：在折叠式 $1\lesssim g(n)[\chi_{4n}+n\sum_{k\le4n}(k+2)g(k)]$ 右侧使用 $g(k)\lesssim \chi_k/k^3$ 即得，因 $P>1$。只取两枚反射正窗内相距 $C R$ 以内的两个固定小盒，MMS 轴下盖给每根磁腿至少 $g(\lceil CR\rceil)$。故
$$
 b_R\gtrsim_\epsilon (R^3/\chi_R)R^{-P-\epsilon}
                    \gtrsim_\epsilon R^{3-2P-2\epsilon}.
$$
[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [折叠式在原尺度的使用](magnetic-tail-equivalence.md)

* 若 $P=3/2$，则 $|\log b_R|=o(\log R)$。达到 $D_{R,q}\le R^{-\gamma}$ 对每个固定 $\gamma>0$、每个充分大的实宽均需且只需 $\Theta_\gamma(\log R)$ 种面观测。下盖在 (1) 取 $q\le c_\gamma\log R$ 且 $c_\gamma$ 充分小，上盖由 $4^{-q}$。这包括反射二点可能缓慢趋零的宽度。
* 若某宽列用 $q_R=o(\log R)$ 种就达到误差 $R^{-\gamma}$，则由 (2) 对所有 $\kappa<\min(\gamma,1/3)$ 有 $b_R^2\le R^{-\kappa+o(1)}$。结合上式，$P\ge3/2+\min(\gamma,1/3)/4$。并且该宽列趋于白噪声磁场：任何聚点的固定正窗反射二点为零，正质量表示排尽非接触协方差，原场接触分裂给高斯白噪声。该结论限制了能在多项式精度被压缩的原格宽度。
* 不指定 $P$，对每个大 $X$，在 $[\sqrt X,X]$ 内至少占固定正比例对数长度的实宽，所有固定多项式精度同样需要 $\Theta_\gamma(\log R)$ 种。具体地，写 $t=\log R$、$\alpha(t)=\partial_t\log F(e^{-2t})\in[0,2]$。由 $\log F(e^{-2t})\ge4t/3-C$ 及上盖 $2t+C$，在 $t\in[(\log X)/2,\log X]$ 上的平均 $\alpha$ 至少为 $2/3-o(1)$。故 $\alpha\ge1/3$ 占固定正比例。此时正概率测度 $(1+m^2)^{-1}\rho_R(dm)/S_R(1)$ 对 $(1+m^2)^{-1}$ 的期望 $\alpha/2\ge1/6$，因此有固定正份额在 $[0,4]$ 内，$v(m)$ 在其上有正下界。遂有 $b^*,b_R\ge c$。这些是同一实际模型在各个大区间中的宽度。[原轴谱的概率与导数](relative-momentum-profile.md)

这些定量界允许预测预算随格距增长，仍不能判断两个晚尺度的反射二点本身是否已相互靠近。
