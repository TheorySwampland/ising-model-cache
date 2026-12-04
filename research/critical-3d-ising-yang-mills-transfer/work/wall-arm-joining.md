# 一张正片的深部磁化与两枚真实平衡臂

记 $c=\beta_c$，$q(j)=G(0,je_3)$，$h_b=u_b/b^3$。在 $\{z_3\ge0\}$ 自由半空间只给底面 $P_L=[-L,L]^2\times\{0\}$ 大小 $c$ 的正场，在 $v=(0,0,b)$ 测 $M_b(L)$。原体窗的匹配给一列具体半径上的 $M_b(L_b)^2/h_b\gtrsim_\epsilon d_{Cb}^{-1/3+\epsilon}$，这些半径有 $q(3b)\gtrsim h_b$。把磁源放回三维体窗后，同一批好半径实际上有 $M_b(b)^2/h_b\ge c_1/d_{Cb}$，只需真实弱面场 $s_b=\sqrt{h_b/d_{Cb}}$；在全高斯分支 $s_b<c$，故也适用于这里的固定 $c$ 场。[实际弱面场 (1)](half-space-field-scale.md)[原有限片与原场四点 (1)、(6)–(7)](surface-field-matching.md)

## 同一张原 FK 图上的两枚臂

以下先在全格临界自由 FK 上工作。取 $v_\pm=\pm b e_3$，$A_\pm$ 表从 $v_\pm$ 有开路到第零面，止于首触，$p_b=P(A_+)$。两端真实连通必使两个事件都发生，令 $\pi_b=P(v_+\leftrightarrow v_-\mid A_+\cap A_-)$。令 $a_b$ 为一站的全格自由 FK 簇碰到其半宽 $b$ 立方边界的概率，$B_b^+$ 为该立方全正边界中心磁化，$m_b^\infty$ 为深 $b$ 的整正面磁化。则
$$
 \begin{gathered}
 a_b/(2d)\le p_b\le a_b,\qquad
    M_b(L)\asymp m_b^\infty\asymp B_b^+\quad (L\ge b),\\
 p_b^2\le P(A_+\cap A_-)
     \le\min\{p_bm_b^\infty,\ p_b^2+q(2b)\},\qquad
 q(2b)=\pi_b P(A_+\cap A_-).                                       \tag{1}
 \end{gathered}
$$
为比较自由臂，立方有 $2d$ 个等价的指定出口面，达底面的盒内见证也是全格首触臂。为比较接线臂，先把有限自由立方的一张面钉正，六面场的 GHS 次可加给全正壁磁化的 $1/(2d)$；增域到半空间并保留该面。反向在探针的立方边界给全正上盖整面磁化。硬钉与有限场也只差常数。移除 $P_L$ 内部键，将其每站按与补集相接的各实边拆成独立叶，每叶给 $c/(2d)$ 的场。去叶后每枚实边在补图留下 $a=\operatorname{atanh}(\tanh c\tanh(c/(2d)))$ 的正场，硬钉则给 $c$。GHS 比较这两个剂量；恢复认同、片内键与剩余原场只增磁化。边界立方取边站钉正，若改用边站外邻，只须挪动一层，GKS 沿单键给常数比较。[六面和有限正场的通用比较 (3)、(9)](boundary-field-saturation.md)

FKG 给 (1) 的联合下盖。给定上半的实边及中面边，下半诱导的分割至多是整面接线；这给第一项上盖。第二项可直接揭完 $v_+$ 的普通开簇。若 $v_-$ 在别簇，余图是删域上的自由 FK，到中面的概率至多为 $p_b$。这项上盖不按逐站猜测两枚门在哪里相逢。

实际的 $q(3b)\gtrsim h_b$ 好半径上，有更精确的自由臂标定
$$
   p_b\ge c_1\sqrt{h_b},\qquad
   \pi_b\asymp h_b/p_b^2,\qquad
   M_b(L)^2/q(2b)\asymp (M_b(L)/p_b)^2/\pi_b .                     \tag{2}
$$
在中面另一侧取边长 $c_0 b$、各站距 $v_+$ 的 $\ell^1$ 距离至多 $3b$ 的立方 $W$。置 $F=\sum_{x\in W}\sigma_x$，$X=|C_{v_+}\cap W|$。由 Edwards–Sokal 及 Lebowitz，$E X^3\le\langle\sigma_{v_+}F^3\rangle\le3E X\operatorname{Var}F$。Hölder 给 $p_b\ge EX/\sqrt{3\operatorname{Var}F}\gtrsim q(3b)/\sqrt{h_b}$。此为普通自由 FK 的三阶矩方法，用本半径真实磁腿与方差付费。[已有自由 FK 一臂矩方法，§4.6.3](https://arxiv.org/html/2510.23423v1#S4.SS6.SSS3) 由 MMS 有 $q(2b)\lesssim h_b$，结合 (1) 即得 (2)。故原振幅检验要求**同一列**的自由到接线增幅 $M_b(L)/p_b$ 有界，且两枚已经首触实中面的自由臂有正常数合流率。三维全高斯还要求在所有大 $b$ 有 $p_b=b^{-3/4+o(1)}$、$\pi_b=b^{-o(1)}$，由 $q(2b)=b^{-3/2+o(1)}$、$B_b^+\le b^{-3/4+o(1)}$ 代 (1) 即得。

若第二项损失，固定宏观盒里会有许多不同的普通 FK 簇真正穿到一个预定有限片。取上半体窗 $V$，横半宽 $b/4$、各站深度 $r\in[b/2,b]$。对 $x\in V$ 只计确有开放路在 $x+Q_r$ 内通至其底面的站，总数 $Y$；所用不同全格簇数为 $N$。全部见证在同一固定倍径盒内，底端均在 $P_{2b}$。每站概率至少 $a_r/(2d)\ge p_b/(2d)$。揭完一站的簇以后，对另一站的成功，属别簇的部分按自由余域上盖。于是
$$
  E Y\gtrsim b^3p_b,\qquad \operatorname{Var}Y\le C b^3u_b,
      \qquad E N\ge c p_b^2/h_b.                                     \tag{3}
$$
确实各簇在 $V$ 的总占站平方和 $W_2$ 有 $EW_2\le Cb^3u_b$，逐图 $Y^2\le N W_2$。若 $p_b^2/h_b\to\infty$，Chebyshev 和 Markov 对任意 $a'_b\to\infty$ 给 $N\ge c p_b^2/(h_b a'_b)$ 的概率趋一。在这批尺度测得 $N$ 紧即可排除 $\pi_b\to0$，其余仍须上盖接线增幅。这两个障碍即使在同一族真实立方格也可分开。在固定无序温度 $0<\beta<\beta_c(3)$，精确 OZ 及其 FK 出盒推论给 $p_b\asymp_\beta e^{-\mu b}$、$q_\beta(2b)\asymp_\beta b^{-1}e^{-2\mu b}$。此时正立方的一臂也至多 $C_\beta e^{-\mu b}$：将正外邻写成面场，用 GHS 上盖为 $C\sum_{x\in\partial Q_b}G_\beta(0,x)$；OZ 的严格横向曲率给二维横面高斯格和 $O(b)$，抵去其 $b^{-1}$ 前因子。硬边站的约定向内挪一层即可。(1) 因而给 $M_b(L)/p_b\asymp_\beta1$ 而 $\pi_b\asymp_\beta b^{-1}$。这项校准属于固定无序温度。[Campanino、Ioffe 与 Velenik，定理 A、推论 1.1](https://www.unige.ch/~velenik/papers/CIV08.pdf)

## 不焊整簇，只保留两枚实际有场磁腿

取两份镜像自由半格，各自的第 0 层在中面两侧一格。两侧深端分别为 $v,\bar v$，相隔 $2b+2$。在中面只留一个 $P_L$ 自由方片，面内水平耦合取 $\lambda\ge c$，其各站以原键 $c$ 各接两侧同位端。两份半格本身完整。以 $C_\lambda$ 表这张真实零场图的 $G(v,\bar v)$；$C_c\le q(2b+2)$。条件于中面号 $\eta$，两侧独立并在相邻层的正片位置受场 $c\eta$。记 $Z_l(h)/Z_l(0)=M_l(h)$，$l$ 为单侧实际均配路的访表，$\nu_\lambda$ 为中面方片孤立时的自由自旋律。写
$$
 L_\lambda(l,m)=E_{\nu_\lambda} M_l(c\eta)M_m(c\eta),\qquad
 \Phi_l=\log[M_0(c{\bf1})/M_l(c{\bf1})].
$$
两边独立按**真实正片场**从深端抽抵达一枚场腿的配线路。若该腿在横址 $x$，路径 $\gamma:v\to x$ 的概率是 $cW_0(\gamma)e^{-\Phi_l}/M_b(L)$，由先开深端与真实伙伴场腿得到。两条路在中面对应的格站记为 $x,y$。令 $G_{\lambda;l,m}^{\rm mid}(x,y)$ 为两侧各保留此次访表后的真实中面两点；中面站始终是硬自旋。有
$$
 \frac{C_\lambda}{M_b(L)^2}
  = E_{+, +}\big[e^{J_\lambda(l,m)}G_{\lambda;l,m}^{\rm mid}(x,y)\big],
 \quad J_\lambda=\Phi_l+\Phi_m+
           \log\frac{L_\lambda(l,m)}{L_\lambda(0,0)}\ \ge0.          \tag{4}
$$
在给定的 $\eta$ 上，各侧的磁化乘以 $M_0(c\eta)$ 等于按全部路求和 $c\eta_x W_0(\gamma)M_l(c\eta)$。相乘后原壁边际的 $M_0(c\eta)^2$ 准确抵消分母；所余壁号均值恰为 (4) 的中面磁腿。混号可先通过有限图场变量解析延拓。有号磁场的磁功损满足 $M_l(c\eta)/M_0(c\eta)\ge e^{-\Phi_l}$：先固定每个软站幅值，将完整耦合及窗弱化到幅值指定的普通硬图；沿减耦合路径，混号场的键能不超过相同绝对值场的键能，沿减场路径，有号磁化的绝对值亦由全正值上盖。这两项用和、差自旋的正系数展开即可。最后对零场幅值分布平均，得到逐个 $\eta$ 的比较及 $J_\lambda\ge0$。所有运算可先取有限半格再自由耗尽。[两种壁号的真实磁功比较 (4)](film-surface-field.md#同温接缝与有限正壁场) · [有场路与剩余真实磁配分 (9)](nested-face-return.md#同一次首返对另一枚真实壁磁源的方差损失)

## 一组有界强度的真实水平键就能测出全部增幅

取固定 $\lambda_*$ 足够大，使孤立二维自由方片上任两站的 FK 连通率均至少 $p_*>0$，包括角点，统一于 $L$。可只用各边条件开率 $\ge\tanh\lambda_*$，直接计数对偶闭圈及通至方片边缘的闭弧。给定两侧幅值，GKS 给 $G_{\lambda_*;l,m}^{\rm mid}(x,y)\ge p_*$。反向给原中面号后，深端条件磁化的绝对值均至多为 $M_b(L)$。更大 $\lambda$ 的中面下盖可取 $1-Ce^{-c_0\lambda}$。因而
$$
 p_* M_b(L)^2\le C_{\lambda_*}\le M_b(L)^2=C_\infty,
 \qquad 0\le\log(C_\infty/C_\lambda)\le Ce^{-c_0\lambda}
                 \quad(\lambda\ge\lambda_*).                         \tag{5}
$$
这次强增强以一对镜像磁点的比例计价，强端以上的**绝对对数差**一致于面面积。其余半格键、接片竖键和探针都保持不动。[有限二维自由方片的均匀 Peierls 估计](ordered-plate-interaction.md#两个有序端各能收回多少总压力)

在 $C_\lambda$ 的同图单色 $v\bar v$ 源补一份独立同温真空，数 $P_L$ **面内切向格键**中仅有一枚单位且剪去它就断开 $v,\bar v$ 的总数 $N_\lambda^{\rm br}$。全局单位桥与热导的逐键恒等式给
$$
  \log\frac{M_b(L)^2}{C_c}=\int_c^\infty E N_\lambda^{\rm br}
                          \frac{d\lambda}{\lambda} .                  \tag{6}
$$
确实移去该唯一源色单位后，余两色中该键端互不连通，换源给其概率为 $\lambda\,\partial_{J_e}\log G(v,\bar v)$。这些键可以全在同一份跨中面源上读，所有竖向穿面键均不在 $N_\lambda^{\rm br}$ 中。[双流的准确全局桥式 (13)](marked-shell-thermal-response.md#与同温原热导相配的全局单位桥)

弱端也可扣掉固定常数的对数费用。在 $\lambda=c$ 的拼合图记 $K=(G(x,y))_{x,y\in P_L}$，$g_x=G(v,x)$，$\kappa=\|K\|_{2\to2}$。给定硬中面号的 $f(\eta)=E(\sigma_v\mid\eta)$ 满足 $g_x=E f\eta_x$、$E f^2=C_c$，故 $\|g\|_2^2\le\kappa C_c$。取 $s=1/(8d\kappa)$。在 $c\le\lambda\le c+s$，Lebowitz 对所增切向键给逐项的 $\partial_\lambda K_\lambda\le K_\lambda A K_\lambda$、$\partial_\lambda g_\lambda\le K_\lambda A g_\lambda$，$A$ 为方片邻接矩阵；$\partial_\lambda C_\lambda\le g_\lambda^t A g_\lambda$。由 $\|A\|\le2d$，积分首两式得 $\|K_\lambda\|\le2\kappa$、$\|g_\lambda\|_2\le2\|g\|_2$，再积分末式即有 $C_{c+s}\le C_d C_c$。联用 (5)–(6)，在 (2) 的好半径对**任意 $L\ge b$**，全高斯均要求
$$
 \int_{c+s}^{\lambda_*} E N_\lambda^{\rm br}\frac{d\lambda}{\lambda}
           \ \ge\ \log(1/d_{Cb})-C_{c_0} .          \tag{7}
$$
(1) 上方的体窗匹配在 $L=b$ 给 $M_b(b)^2/h_b\gtrsim 1/d_{Cb}$。扩大正片只增磁化，而 $C_c\le q(2b)\lesssim h_b$。若取 $L=L_b$ 或略增常数倍，原局部域与正壁比较也给 $C_c\asymp q(2b)$；(7) 的反向应用只用 $C_c\le q(2b)$。控制尚余有限强度段上同一枚跨面源须用的实际切向桥，或分别控制 (2) 的两个无场臂幅度，都能返回原非高斯子列。上述推导仍未给这段温积分的统一上盖。

## 同一笔费用的单侧整数读数

单侧添一份 $P_L$ 中面站，全部钉正，片内每条横键先取 $\lambda/2$。竖键仍为 $c$。令 $\rho_0^\lambda,\rho_v^\lambda$ 分别为普通无源以及在深处插一枚 $v$ 磁腿时，片上全部整数奇度站集合的概率律。其它体站满足通常的奇偶约束；钉正的片站允许任意度。这两批报告的总权之比恰为 $M_b(L)$，与 $\lambda$ 无关。在两半逐站拼接时，两套奇度表必须相同，因而严格有
$$
 \frac{C_\lambda}{M_b(L)^2}
       =\frac{\|\rho_v^\lambda\|_2^2}{\|\rho_0^\lambda\|_2^2},\qquad
 \log\frac{M_b(L)^2}{C_c}
       = H_2(\rho_v^c)-H_2(\rho_0^c),\quad H_2(\rho)=-\log\sum_S\rho(S)^2 .    \tag{8}
$$
两边合并后，半强度片键的两个整数相加，阶乘二项式恰重建完整 $\lambda$。两种单侧表随 $\lambda$ 的演化也相同。由于已钉正，片内各键的额外整数独立 Poisson。增加 $d\lambda$ 时，每条片边 $e$ 以速率 $1/2$ 翻动其两个端点的奇偶，独立于所有体报告。记 $(T_e\rho)(S)=\rho(S\triangle\partial e)$，则
$$
 \frac{E N_\lambda^{\rm br}}{\lambda}
   =\frac12\sum_{e\text{ 在片内}}\left[
    \frac{\|\rho_0^\lambda-T_e\rho_0^\lambda\|_2^2}{\|\rho_0^\lambda\|_2^2}
   -\frac{\|\rho_v^\lambda-T_e\rho_v^\lambda\|_2^2}{\|\rho_v^\lambda\|_2^2}
   \right].                                                          \tag{9}
$$
这是对 (8) 微分，单键版本也逐项等于该切向键的原全局单位桥概率除以其耦合。到 $\lambda=\infty$ 时，两张表分别在整片偶数、奇数子集上均匀，两碰撞规范完全相等。有限强度处比较的是深端带来的一枚奇缺陷如何改变真实片地址分布；若只是将无源律平移一个确定的奇地址，这一熵差精确为零。
