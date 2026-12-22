# 用有限盒热浴把块磁力分到正的单点摘腿权

固定原临界无限自由态。以边长 $2l+1$ 的格立方 $D$ 取原条件律 $\mu_\eta$，$\eta$ 是外邻边界。下面以明确的读取半径构造原生奇标量 $U_{l,x}=H_{l,x}(\sigma_x-m_x)$，其中 $H_{l,x}\ge0$ 且不读 $x$，$m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)$。其平均接触权为一，读取半径 $O(l)$，平移体方差
$$
 q(U_l)=\mathbb E[(1-m_0^2)H_{l,0}]=1,\qquad
            0\le\Gamma(U_l)=\sum_y\mathbb E U_{l,0}U_{l,y}
                                   \le C/\chi_l.                        \tag{1}
$$
因此连 $\mathbb E H_{l,0}$ 都一致有界，归一摘腿可由正权分配到真实站点。另有一个有号版本可同时令一次 Wick 系数总和严格为零。令 $b=\lfloor R^{27/29}\rfloor$，$l=\lfloor\delta\sqrt{\log R}\rfloor$ 且固定 $\delta>0$ 充分小，$d_{b,x,i}$ 为[四次力稿](quartic-translation-force.md)同一光滑环磁导数，$V_b=\operatorname{Var}d_{b,0,i}\asymp\chi_b/b^5$。同一单点力给每一固定磁阶、重叠磁窗及任意紧支光滑位移的平移 Ward，且
$$
 J_R(h)=R\sum h_i(x/R) U_{l,x}d_{b,x,i},\qquad
         \operatorname{Var}J_R(h)\le C_h R^5 V_b/\chi_l
                      =o\!\left(R^5V_b/(\log R)^{2/3}\right).           \tag{2}
$$
末步用原临界[全半径严格磁化率下界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)。这给[增加磁次数的体白涨落消去](single-site-score-relaxation.md)一个显式格距速度。块内分配使用有界体积中的原条件 Gibbs 律，无辅助自旋留在最终算符中。

## 每个真实边界上的分解

记 $M_D=\sum_{z\in D}\sigma_z$，$s_l=\mathbb E\operatorname{Var}_\eta M_D\asymp l^3\chi_l$。上界由无条件方差，下界由[真实条件磁方差](conditional-block-moment.md)给出。取每个站以速率一更新的热浴，正生成元 $A_D=\sum_{z\in D}(1-\mathbb E_z)$，$P_t^\eta=\exp(-tA_D)$。在给定边界定义
$$
 \phi_D=\int_0^\infty(P_t^\eta M_D-\mathbb E_\eta M_D)dt,
 \qquad U_{D,z}=s_l^{-1}(\sigma_z-m_z)\partial_z\phi_D ,
$$
其中 $\partial_z$ 是固定其余自旋后的符号半差。热浴用同一更新时钟、同一均匀随机变量时保持有序配置，因为单点为正的条件概率随邻居符号单增。$M_D$ 递增，故 $\partial_z\phi_D\ge0$，对混合边界也成立。反转内部与边界的所有自旋使 $\phi_D$ 反号。Poisson 方程给逐配置恒等式
$$
 \sum_{z\in D} U_{D,z}= B_D :=
              (M_D-\mathbb E_\eta M_D)/s_l .                            \tag{3}
$$
各槽的条件权为 $(1-m_z^2)\partial_z\phi_D/s_l$。在给定边界后对 (3) 乘 $M_D$ 再取期望，各槽只摘本站的磁腿，故这些权的条件平均之和为 $\operatorname{Var}_\eta M_D/s_l$。对同形盒的全部中心 $c$，取 $U_{l,x}=\sum_{c:x\in D_c}U_{D_c,x}$。由平移不变，求真实期望恰给 (1) 的单位荷。立方协变与磁奇性也保留。

在任一充分大周期盒上，所有站的 $U_{l,x}$ 之和精确等于所有中心的 $B_{D_c}$ 之和。固定 $l$ 时两种中心化得分的二点协方差皆有限程，由临界唯一性下周期局部矩穷尽，故体方差相同。$\mathbb E B_D^2=1/s_l$，重叠或相邻中心最多 $Cl^3$ 个，较远者条件中心化给零，得到 (1)。这也说明原标量块力的低体方差能用单点条件得分族支付。

## 各边界共用的局部上界

有 $\|\phi_D\|_\infty\le\exp[C(l+1)^2]$。给出所用粗估计。按字典序在两份独立条件配置间逐站替换，任一前缀割开至多 $C(l+1)^2$ 条最近邻键。混合配置与互补混合配置的权之积同原两份的权之积相比至多相差面积指数，外边界线性场在两份之间总和不变。沿替换路径用 Schwarz，且在同一步将两配置改写为混合配置及其互补，这是双射。得到对任意 $F$ 有
$$
 \operatorname{Var}_\eta F\le C |D|e^{C(l+1)^2}
                                  \sum_{z\in D}\mathbb E_\eta|\partial_z F|^2 .
$$
单点条件方差系数一致远离零，右边可用同阶常数乘 $\langle F,A_D F\rangle_\eta$。故谱隙 $\lambda_\eta\ge e^{-C'(l+1)^2}$，且最小配置概率 $\pi_{\min}\ge e^{-C|D|}$。在 Poisson 时间积分内取 $2|D|\min(1,\pi_{\min}^{-1/2}e^{-t\lambda_\eta})$ 上界，只需付 $C|D|(1+\log(1/\pi_{\min}))/\lambda_\eta$。于是单盒乘子、相对位移数及全部相加后的乘子都由 $e^{C(l+1)^2}$ 控制，并有明确定义的原自旋多重线性展开（至多 $C(l+1)^3$ 次）。

## 将介观磁导数移到块中心

先把 $J_R/R$ 中每个 $U_{D_c,x}$ 的系数 $h_i(x/R)d_{b,x,i}$ 换为 $h_i(c/R)d_{b,c,i}$。固定偏移 $x-c$ 与分量，差是一条远磁腿，环形系数逐点至多 $C_h l b^{-5}$，因 $b\ll R$，空间测试差的 $Cl/R$ 也已计入。在每个固定 $L^p$，这条腿按非负配对上界至多 $C_h(l/b)\sqrt{V_b}$。给定 $D_c$ 及其边界的乘子可能带符号，但 $U_{D_c,x}$ 在 $x$ 条件中心化。距离 $O(l)$ 内的两个锚用上述二矩与乘子上界。其余锚 $y$ 不在对方乘子的支撑内且不与 $x$ 相邻。给定两根以外自旋，两个条件中心都须由对方的远腿恰好命中，才能留下期望，每对至多花 $e^{C(l+1)^2}(l b^{-5})^2$，且只有 $O(b^3)$ 个相对位移。对所有 $O(l^3)$ 个固定偏移先分别估计再用二范数三角不等式，全部 $l$ 的固定幂吸收到面积指数内，得到换锚误差
$$
 \|J_R-R\sum_{c,i} h_i(c/R)B_{D_c}d_{b,c,i}\|_2
                  \le C_h R^{5/2}\sqrt{V_b}\, e^{C(l+1)^2}/b.          \tag{4}
$$
这里仅用光滑环核、局部乘子的一致上界、(3)，所以也适用于具有同样三项条件的其它单点分解。

换锚后不再需要面积指数。重合或相邻的块最多 $Cl^3$ 个相对中心。$\|B_D\|_4\le C/\sqrt{s_l}$，由 $M_D$ 的原磁矩和条件 Jensen；$\|d\|_4\le C\sqrt{V_b}$。故每中心的近块方差至多 $C V_b/\chi_l$。对其余块给定两块以外全部自旋后，块条件独立且 $B_D$ 条件中心，两条远腿必须分别进入对方块。在一个给定边界的块内，
$$
 |\mathbb E_\eta[B_D\sum_{z\in D}k(z)\sigma_z]|
 \le\|k\|_\infty\operatorname{Var}_\eta M_D/s_l
 \le C b^{-4}.
$$
第一步用块内有外场的 FKG；第二步用任意实外场协方差由相同图零场协方差上盖，再用删边后的零场单调比较，故 $\operatorname{Var}_\eta M_D\le C l^3\chi_l$。[临界自由盒比较所用的外场定理](https://github.com/TheorySwampland/ising-model-cache/blob/61482e710e344f02c590ca5069ced398b5c2c7b1/research/critical-3d-ising-uniqueness-scale-path/work/finite-box-comparison.md) 两块合计至多 $Cb^{-8}$，对相对位移求和至多 $C b^{-5}\le C V_b/\chi_l$。乘 $R^2$ 及锚数，结合 (4) 即得 (2) 的方差界，只须 $\delta$ 足够小。

## 同一增长半径上的所有磁接触

按[固定槽的单点 Ward 展开](cubic-score.md)，重复命中本站及恢复本站至全磁窗的总误差至多 $C_P e^{C(l+1)^2}R/(b\chi_R)$（此处 $\chi_R$ 用入口规范，与盒规范固定倍可比）。主要项须将 $w_x=(1-m_x^2)H_{l,x}$ 换成其均值一。这个替换可以在本节的增长半径上定量支付。取边长 $a=\lfloor b^{2/3}\rfloor$ 的格盒，对盒内 $h_i f_j$ 及 $d_{b,x,i}$ 冻结在盒中一点。与该点的远腿之差在每个固定磁矩中至多 $C(a/b)\sqrt{V_b}$，测试差为 $O(a/R)$。$w_x$ 依赖 $O(l^3)$ 个自旋，其逐点振幅不超过面积指数。以 $e^{C(l+1)^2}$ 倍这些自旋之和作递增包络，两种符号均可用 FKG；对 $w_x-1$ 的盒平均得二范数至多 $e^{C'(l+1)^2}a^{-1/2}$，因为原二点在 $O(a)$ 盒内每行质量至多 $Ca^2$。原单点展开中逐锚求和的共同因子为 $R^4\sqrt{V_b}/A_R\le C(R/b)^{5/2}$。用 Hölder 配远腿和其它固定磁窗的统一高矩，对冻结、盒平均两误差合计上盖
$$
 C_{P,h}e^{C(l+1)^2}(R/b)^{5/2}(a/b+a/R+a^{-1/2})
            \le C_{P,h} e^{C(l+1)^2}R^{-4/29}.
$$
面积指数来自乘子的上确界及其递增包络，与外磁阶无关。其余中心差分和平滑误差 $O((b/R)^2+R^{-2})$ 由 $q=1$ 给出。在 (4) 及本式取共同足够小的固定 $\delta$，误差在全部固定阶均趋零。

若还要 $\lambda(U)=\sum[U^{[1]}]_z=0$，以[两荷单点调节](single-site-score-relaxation.md)的固定槽 $V_0$ 作减项 $\lambda(U_l)V_0$。由 $\lambda(U_l)=\Gamma(U_l,E)$ 和 (1) 得 $|\lambda(U_l)|\le C/\sqrt{\chi_l}$。$V_0$ 的单位摘腿荷为零，固定槽 $R\sum h V_{0,x}d_{b,x}$ 的方差至多 $C_h R^5V_b$（近锚有界、远锚双命中）。相同有界乘子估计使其有号接触趋零。这个有号版本仍满足 (1)–(2) 的预算和完整平移读数。以上削弱的是同一平移力在普通单位下的体噪声。对应变外刚体区的有号接触，仍需在局部对称张量中实现。
