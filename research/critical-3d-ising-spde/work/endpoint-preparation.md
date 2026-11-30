# 端点白磁场的完整反向制备

2026-11-30，作者推导。取端点 $p_*=3/2$ 中任一固定 $3/2<p<2$ 的正下密度二点记录。设原零场单位方差磁化的 Binder 缺口 $d_R\to0$。对每个固定 $t>0$，先抽独立白磁场、再抽原自旋的实验，与先给原零场自旋施加显式二次权、再抽场的实验，**完整自旋及磁场的联合律**在总变差中趋同。二次权不需按样本截断，其未归一质量也趋于一。在这两个初态上继续运行相同的原逐点热浴或局域格点 Langevin 扩散，全部后续轨迹仍有同一比较。严格平方泡有界时的制备公式见[原单层反向制备 (1)–(3)](annealed-field.md)。

## 两种制备的归一质量

在有限探针支撑上写 $X_i=\sqrt{w_i}\sigma_i$，$K=\mu XX^{\mathsf T}$，$Ku=u$，$\|K\|=1$，$Y=u\cdot X$，其中 $w_i=a_i/(Ga)_i$、$u_i=\sqrt{a_i(Ga)_i}$。令 $\Gamma=N(0,I)$，$L(g)$、$G_t(g)$ 分别为 $\sqrt t X+g$ 与匹配的 $N(0,I+tK)$ 相对于 $\Gamma$ 的密度。真实实验在 $\Gamma$ 下先抽 $g$，再按普通物理场 $\sqrt t\,g\cdot X$ 抽整份原自旋。其联合律记为 $P_t$。将联合密度的分母 $L(g)$ 换成 $G_t(g)$，记所得未归一测度为 $\widetilde P_t$。设

$$
 B_t=K(I+2tK)^{-1},\quad S_t=(I+tK)(I+2tK)^{-1},\quad
 A_t=\frac{\det(I+tK)}{\sqrt{\det(I+2tK)}},\qquad s=t^2/2 .
$$

平方完成给精确恒等式

$$
 \widetilde P_t(d\sigma,dg)
  =\mu(d\sigma)\,A_t e^{-sX^{\mathsf T}B_tX}\,
                        N(\sqrt t\,S_tX,S_t)(dg),\qquad
 \frac{d\widetilde P_t}{dP_t}=\frac{L(g)}{G_t(g)}=:r_t(g).
 \tag{1}
$$

对 $X_G\sim N(0,K)$，$A_t E_G e^{-sX_G^{\mathsf T}B_tX_G}=1$，因为 $I+t^2KB_t=(I+tK)^2(I+2tK)^{-1}$。在上述端点记录上，$r_t\to1$ 已在真正白噪声 $\Gamma$ 下依概率成立。以下证明

$$
 M_t=\mu\!\left[A_t e^{-sX^{\mathsf T}B_tX}\right]\longrightarrow1,
 \qquad \int|dP_t-d\widetilde P_t|
            =E_\Gamma |r_t-1|\longrightarrow0.                         \tag{2}
$$

第二式由第一式、$r_t\ge0$ 及 $E_\Gamma r_t=M_t$ 得到，例如使用 $E_\Gamma\min(r_t,1)\to1$。任意预定的微观有界读数都可同时比较。[端点真正 iid 场下的似然比](endpoint-white.md) · [有限支撑及原图归一化](annealed-field.md)

## 在核的逐项绝对值下逼近

用 $|B|_{\rm e}$ 表示实矩阵 $B$ 的逐项绝对值。对上述端点记录及每个固定 $t>0$，给定 $\epsilon>0$，可用一张与 $R$ 无关的宏观网格在晶格上取小格均值正交投影 $P$，其秩有仅依赖网格的上界，使

$$
 \limsup_R\big\|\,|B_t-PB_tP|_{\rm e}\,\big\|_{\rm op}<\epsilon .
 \tag{3}
$$

在一个含探针支撑的固定宏观立方上作矩阵计算，在支撑外把 $X,u,K$ 以零延拓。$P$ 用小格内普通格点计数平均，矩阵非负且范数为一。所选记录令 $N=R^3$、$h_R=\chi_R/N$，有 $u_i^2\le C/N$、$K_{ij}\le C u_i u_j[R/(1+|i-j|)]^p$、$(K^n)_{ij}\le C u_i u_j$ 对 $n\ge3$ 成立，且 $\operatorname{Tr}K^3\le C$。可取固定的半径余量覆盖立方及其所需定倍扩张。[端点记录的二点与三段核 (1)–(4)](endpoint-bubble.md)

先证明 (3) 的单边近似 $\limsup_R\|\,|(I-P)K|_{\rm e}\,\|_{\rm op}$ 可任取小。在缩放坐标上以一枚固定光滑距离截断，将 $K$ 分为支持于 $|i-j|\le2\zeta R$ 的近项和其余远项。近项每行和至多 $C(\zeta+R^{-1})^{3-p}$，在绝对值算子范数中先取均值及取差仅多常数二。远项的归一格胞核 $NK_{ij}$ 对首个空间变量有一致的平移连续性，其常数可依赖固定 $\zeta$。为说明这里的归一，令 $V_R=\operatorname{Var}(M_R(\varphi))$、$\varphi_i=\varphi(i/R)$，写

$$
 C_R(i,j)=N^2G(i-j)/V_R,\qquad
 b_R(i)=\frac{\varphi_i}{N^{-1}\sum_j C_R(i,j)\varphi_j},
 \qquad NK_{ij}=\sqrt{b_R(i)b_R(j)}\,C_R(i,j).
$$

在固定立方上分母有正下界。平移分母时，可把平移放到光滑探针上，$C_R$ 在固定扩张中的归一行和有界，因此 $b_R$ 有一致的格点 Lipschitz 界，其平方根有一致 $1/2$ 次连续模。对距离至少 $\zeta R$ 的 $G(i-j)$，该记录的上、下包络使轴向二点函数在所需固定倍距离间的比值依 $\zeta$ 有界。最近邻二点梯度估计于是给 $C_R$ 的单格变化至多 $C_\zeta/R$。在一个边长 $\delta R$ 的小格内取平均使远项的归一核至多改变 $\omega_\zeta(\delta+R^{-1})$，其中 $\omega_\zeta(v)\to0$。乘回 $1/N$ 后取绝对值，该项的行、列和均有同阶上界。先选 $\zeta$，再选网格宽 $\delta$，即得单边近似。[原核的格胞表示和离对角平移](layer-refresh.md) · [Aizenman–Duminil-Copin，命题 5.9](https://arxiv.org/pdf/1912.07973)

对每个 $m\ge1$，$|(I-P)K^m|_{\rm e}\le |(I-P)K|_{\rm e}K^{m-1}$ 逐项成立。对称性及 $P\ge0$ 又控制 $P K^m(I-P)$，故同一办法逼近任意固定无常数项多项式。最后用

$$
 B_t=K-2tK^2+K^{3/2}\,\frac{4t^2}{I+2tK}\,K^{3/2}.
$$

在 $[0,1]$ 将中间标量函数以固定多项式作一致精度 $\eta'$ 的逼近。余项每个条目的绝对值至多 $\eta'\sqrt{(K^3)_{ii}(K^3)_{jj}}\le C\eta'u_i u_j$，因此余项及其双边均值在绝对值算子范数下都是 $O(\eta')$。对所得无常数项多项式应用上一步，证明 (3)。

## 负指数的一致可积性

对任意实对称 $A$，两份独立原自旋给
$X^{\mathsf T}AX-(X')^{\mathsf T}AX'=(X+X')^{\mathsf T}A(X-X')$。给定其逐点重叠，和与差处在两个独立的互补域，各自的条件偶矩随正域扩张分别递增、递减。因此混合偶矩非负，且由两份独立 $N(0,2K)$ 各自的 Wick 矩之积上盖。指数系数中可先将 $A$ 的符号取绝对值再求和。于是对 $2|z|\|K^{1/2}|A|_{\rm e}K^{1/2}\|_{\rm op}<1$，

$$
 \mu e^{z(X^{\mathsf T}AX-\operatorname{Tr}KA)}
 \le \det\!\left[I-4z^2(K^{1/2}|A|_{\rm e}K^{1/2})^2\right]^{-1/2}.
 \tag{4}
$$

中心化用独立副本的 Jensen 不等式。$A$ 和 $|A|_{\rm e}$ 均可有负特征值，高斯双线性积分只用所示平方。[互补域与逐项 Wick 控制 (10)](endpoint-disorder.md)

给定任意固定 $z>0$，按 (3) 取 $P$ 使 $A=B_t-PB_tP$ 的绝对值算子范数小于 $1/(4z)$。还须控制 (4) 的行列式。上述精确分解给

$$
 |B_t|_{\rm e}\le K+2tK^2+C_t uu^{\mathsf T}
 \quad\text{逐项},\qquad
        \big\|\,|A|_{\rm e}\,\big\|_{S^4}\le C_{t,P}.
$$

第一式仍用 $(K^3)_{ii}\le C u_i^2$。四次 Schatten 范数界可将对称非负矩阵的四次迹逐项展开，再用 $\operatorname{Tr}K^4\le C$。另外 $\|\,|PB_tP|_{\rm e}\,\|_{S^4}\le\|PB_tP\|_{\rm HS}\le\sqrt{\operatorname{rank}P}$。由 Schatten Hölder，$\|K^{1/2}|A|_{\rm e}K^{1/2}\|_{\rm HS}\le\|K\|_{S^4}\|\,|A|_{\rm e}\,\|_{S^4}$ 一致有界。故 (4) 右端一致有界。被取出的 $PB_tP$ 正半定，而 $\operatorname{Tr}(KPB_tP)\le\operatorname{rank}P$，从而对于所有固定 $t,z>0$ 均有

$$
 \sup_R\mu\exp[-z(X^{\mathsf T}B_tX-\operatorname{Tr}KB_t)]
                  <\infty .                                           \tag{5}
$$

此处可忽略有限个小尺度并以各自的有限常数吸收。即使 $s=t^2/2$ 很大，也可以在 (5) 取大于 $s$ 的任意固定指数。粗核本身的正指数矩无需控制。

## 保留有限个磁化模

令 $P_\eta=\mathbf1_{[\eta,1]}(K)$、$B_h=(I-P_\eta)B_t$，其中 $0<\eta<1$。在高斯参考中，$X_G^{\mathsf T}B_h X_G$ 的方差至多 $2\operatorname{Tr}[(I-P_\eta)K^4]\le C\eta$。原自旋下，其方差为高斯方差再减去 $\sum T_{ijkl}(B_h)_{ij}(B_h)_{kl}$，其中 $T_{ijkl}=-\kappa(X_i,X_j,X_k,X_l)\ge0$。有

$$
 |B_h|_{\rm e}\le K+2tK^2+C_{t,\eta}uu^{\mathsf T},\qquad
 \limsup_R\operatorname{Var}_\mu(X^{\mathsf T}B_h X)\le C\eta .
 \tag{6}
$$

确实 $0\preceq P_\eta B_t\preceq\eta^{-2}K^3$，故其条目绝对值至多 $C_\eta u_i u_j$。为处理上界中的 $K^2$，对 $a,b\in\{1,2\}$ 在四点收缩 $\sum T_{ijkl}(K^a)_{ij}(K^b)_{kl}$ 中将 $i,j$ 或 $k,l$ 距离不超过 $\xi R$ 的部分分别提出。在 $i,j$ 近区用换源交叉上界 $T_{ijkl}\le2K_{ik}K_{jl}$，得到至多

$$
  2\sum_{i,j\ {\rm 近}}(K^a)_{ij}(K^{b+2})_{ji}
       \le C\sum_{i,j\ {\rm 近}}(K^a)_{ij}u_i u_j
       \le C(\xi+R^{-1})^{3-p}.
$$

最后一步对 $a=1$ 是直接壳和。对 $a=2$，在归一核中卷积两份 $(|x|+R^{-1})^{-p}$，得到上界 $C(|x|+R^{-1})^{3-2p}$ 于固定立方内。可按距两个端点小于端点间距一半的两区及其余二进壳求和，使用 $3/2<p<2$。另一对接近时交换指标。当两对都远，归一后的两个矩阵条目至多 $C_\xi$，剩下的四点总质量为 $d_R$。若其中一个核为 $uu^{\mathsf T}$，其条目归一后恒一，而交叉上界中的 $Kuu^{\mathsf T}K=uu^{\mathsf T}$，同一近远论证仍成立。两个核均为 $uu^{\mathsf T}$ 的结果即为 $d_R$。先取 $R$ 极限再令 $\xi\downarrow0$，所有这些收缩都消失，得到 (6)。[三段核上界及四点换源 (3)–(4)](endpoint-bubble.md)

保留部分的秩至多 $C\eta^{-3}$，所用单位特征向量满足 $|v_i|\le C_\eta u_i$。因此这些磁化模沿任一固定秩及特征值收敛的子列，与同协方差的高斯模联合趋同。这可用正源高斯化及极化，或用已有的固定方向观测定理在终端作有限维高斯去卷积。[固定原磁源及特征模](layer-refresh.md) · [端点资料的固定方向比较](endpoint-white.md)

令 $T_R(X)=X^{\mathsf T}B_tX-\operatorname{Tr}KB_t$。由 (6)，在真实和高斯两种先验中，它都能在均方下用上述有限模的中心化二次多项式逼近，先取尺度极限再令 $\eta\downarrow0$。对任何固定有界 Lipschitz 函数 $f$ 遂有 $\mu f(T_R(X))-E_G f(T_R(X_G))\to0$。由 (5) 和高斯中心化负二次积分，可将 $f$ 取为 $e^{-s x}$，先截断再去尾。高斯侧 $\mathbb E_G e^{-sT_R}\ge1$，其倒数恰为 $A_t e^{-s\operatorname{Tr}KB_t}$。因此 (2) 的 $M_t\to1$ 成立。

## 完整自旋及随后的轨迹

将 (1) 除以 $M_t$ 后就是先从 $\mu$ 以 $e^{-sX^{\mathsf T}B_tX}$ 加权抽整份自旋，再抽 $N(\sqrt t S_t X,S_t)$ 的反向实验。它到真正 iid 场实验的联合总变差趋零。任何由这份 $(\sigma,g)$ 出发、两套实验共同使用的概率核都压缩总变差，包括补抽探针外的自旋、施加或撤去外场的率一最近邻热浴、按原条件核抽取连续坐标再运行格点 Langevin 扩散，以及读取整个给定时窗或停止时的轨迹。固定 $R$ 时可先耗尽自由盒；因 (1) 的密度只依赖有限探针，对完整自旋边际也成立。式 (5) 还给 $\sup_R\mu[(A_t e^{-sX^{\mathsf T}B_tX})^q]<\infty$ 对每个固定 $q>1$ 成立，故从零场独立样本用此权估计有界微观量，二阶矩费用与尺度一致。

真实制备的自旋边际记为 $\nu_t$。它与原零场 $\mu$ 本身的全微观距离可以另行识别。置 $\widehat K_t=K(I+t^2KB_t)^{-1}$，则

$$
 d_{\rm TV}(\nu_t,\mu)
       = d_{\rm TV}\big(N(0,\widehat K_t),N(0,K)\big)+o(1).           \tag{7}
$$

事实上 (2) 先将左侧距离换成 $\tfrac12\mu|A_t e^{-sX^{\mathsf T}B_tX}-1|+o(1)$。对这个绝对值函数用 (5)–(6) 的同一截断，得到对应的高斯期望。有限维高斯负二次倾斜正是 $N(0,\widehat K_t)$，给 (7)。沿 $u$ 的方差分别为 $(1+2t)/(1+t)^2$ 与一，故每个固定 $t>0$ 的右端有固定正下界。其余谱的四次和受控，使两高斯亲和度有正下界，因而 (7) 也与一保持固定距离。这里没有要求非主谱先收敛。端点原临界磁化是否存在题面的非高斯子列，仍须在无界尺度上检出真实制备偏离这些高斯化预测。
