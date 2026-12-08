# 有臂探针对原簇质量和条件磁场律的直接重建

固定紧支非负光滑窗 $h$。在每个实尺度 $R$，令 $\eta_C=b_R\sum_{x\in C}h(x/R)\delta_{x/R}$，$u_C=\eta_C(1)$，$Q=\sum_Cu_C^2$。$Q$ 有对 $R$ 一致的小正指数矩。给每站放置均值 $t b_R h(x/R)$ 的独立 Poisson 标记。先在每个标记自己的 $B_\ell(x)$ 内读它是否连到内顶点边界，只对通过的标记查询其所属原 FK 簇。按原簇分组，丢去所有单点组，位置重合的标记按编号计重。以下统计量只读这份**无色**记录。记 $\eta_C^a$ 为 $\eta_C$ 限制在通过单臂检查的站，$u_C^a=\eta_C^a(1)$，$e=\chi_{2\ell}/\chi_R$。

一枚簇只要含一个未通过的站，就在那一站的半径 $\ell$ 盒内，直径至多 $2\ell$。按位移求和并用 $b_R^2 R^3\asymp1/\chi_R$，得到
\[
 \mathbb E\sum_{C:\,u_C^a<u_C}u_C^2\le C_h e.                                      \tag{1}
\]
同一标记云筛选前后的非单点组记录不同，必有一对同簇不同编号，至少一个未通过。由 Poisson 阶乘二矩，此概率至多 $C_h t^2e$。因此固定 $t>0$ 的有臂记录保留[固定率原簇和尘的反演](poisson-cluster-inversion.md)的全部信息，只要 $e\to0$。需要查原簇分组的标记数期望恰为 $t b_R\pi(\ell)\sum_x h(x/R)$，是未筛选数的 $\pi(\ell)$ 倍。可令 $\ell\to\infty$ 且 $e\to0$，因为临界磁化率发散。下述单次重建容许 $t\to\infty$ 的任意速度。

## 条件磁场特征函数

取确定实测试 $|f|\le L$，记 $s_C=\eta_C(f)$。真键给定后，源 $hf$ 的条件颜色特征函数为 $\Phi_R(f)=\prod_C\cos s_C$。在每个公布的组 $\gamma$ 上做如下计算：
\[
 P_t(f)=\prod_{\gamma}\operatorname{Re}\prod_{j\in\gamma}
                              (1+i f(x_j/R)/t).
\]
每个空组或单点组的因子都恰为一。给定原键，各簇内的通过标记独立按 $t\eta_C^a$ 生成，因此
\[
 \mathbb E_{\rm mark}(P_t(f)\mid\omega)=\Phi_R^a(f)
       :=\prod_C\cos\eta_C^a(f),\qquad
 \mathbb E|P_t(f)-\Phi_R(f)|^2\le C_{h,L}(t^{-1}+e),\quad t\ge t_0(h,L).       \tag{2}
\]
此界允许测试随 $R$ 变化。取有限源的每个实线性组合，即可在同一份记录上估计其真实联合条件律的特征函数。尤其小质量簇携带非零协方差时也保留这部分响应。

为证 (2)，写 $s=\eta_C^a(f)$、$d=\eta_C^a(f^2)/t$、$v=u_C^a$。对单簇输出 $Y_C$，Poisson 乘积期望给 $\mathbb E Y_C=\cos s$、$\mathbb EY_C^2=(e^d+e^{-d}\cos(2s))/2$。故其方差为 $(\cosh d-1)\cos^2s+\sinh d\sin^2s$。$t\ge1$ 时有
\[
 \operatorname{Var}_{\rm mark} Y_C\le \exp(K_L v^2/t)-1.
\]
在 $v\le1$ 用 $d\le L^2 v/t$ 与 $|\sin s|\le Lv$；在 $v>1$ 用 $\operatorname{Var}Y_C\le(\cosh d-1)+\sinh d=e^d-1$。展开独立乘积的二矩并用每枚均值的平方至多一，得 $\operatorname{Var}_{\rm mark}P_t\le\exp(K_L Q/t)-1$。取 $t_0$ 足够大，指数矩使其期望至多 $C_{h,L}/t$。原色与筛后色取同一组簇符号，以 $|e^{iz}-e^{iw}|\le|z-w|$ 及颜色正交性，得 $|\Phi_R-\Phi_R^a|^2\le L^2\sum_{u_C^a<u_C}u_C^2$，代入 (1)。若省略单臂筛选，(2) 中 $e$ 项可直接去掉，此时估计量在每份原键上对完整的条件特征函数无偏。

## 同一份记录中的质量与双点测度

把公布组的经验测度除以 $t$，在证明中按其原簇配对为 $\widehat\eta_C$，无组时为零。实际输出只需保留无序族。对任意实测试 $|f|\le1$，
\[
 \mathbb E_{\rm mark}\sum_C|\widehat\eta_C(f)-\eta_C^a(f)|^4
                 \le C Q/t^2 .                                                    \tag{3}
\]
具体地，在一簇令 $z=t u_C^a$。$z\le1$ 时 $\mathbb E[N^4;N\ge2]\le C z^2$，而目标乘 $t$ 的四次方也至多 $z^4$。$z\ge1$ 时完整标记和的中心四矩至多 $z+3z^2$，丢掉单点造成的四次误差至多 $\mathbb P(N=1)$。求和即得 (3)。联合 (1)，对任何 $a>0$，
\[
 \mathbb P\!\left(\sup_C|\widehat\eta_C(f)-\eta_C(f)|>a\right)
          \le C_h(a^{-4}t^{-2}+a^{-2}e).
\]
这在原配置上同时控制每一个头部簇的质量。取 $f=1$ 及紧窗上可数稠密的连续测试，就能在任意远离零且极限无质量原子的阈值处恢复整个无序测度族；同质量的不同簇仍按重数保留。这里紧性直接来自 $Q$ 紧和窗紧，任何固定头部的数目至多为 $Q$ 除以门槛平方。

对确定 $|k|\le1$，另读 $\widehat T(k)=t^{-2}\sum_\gamma\sum_{j\ne l\in\gamma} k(x_j/R,x_l/R)$。记 $T(k)=\sum_C\eta_C^{\otimes2}(k)$。阶乘矩给其条件均值 $\sum_C(\eta_C^a)^{\otimes2}(k)$。二矩展开时，无共有编号的两对抵去；共有一个或两个编号的余项给条件方差至多 $4t^{-1}\sum_C(u_C^a)^3+2t^{-2}Q$。用 (1)、$\sum u_C^3\le Q^{3/2}$ 及指数矩，得到
\[
                \mathbb E|\widehat T(k)-T(k)|\le C_h(t^{-1/2}+e),\quad t\ge1.    \tag{4}
\]
沿任一已有的[联合切线](deterministic-fk-dust.md)，令 $t\to\infty$、$e\to0$，(4) 恢复同一几何上的总双点测度。扣去 (3) 所恢复的阈值以上簇的张量平方，再沿连续阈值下降至零，便得到该切线的确定尘双点测度。阈值以上的有限测度族弱收敛足以对连续 $k$ 传此极限。此论证给出了从一次原几何抽样重建头部与尘的统计量；不同半径是否给出同一个条件磁场分布仍需研究。

## 条件颜色律反向识别整份极限几何

在一份窗内切线几何上，给定几何的磁场特征泛函是
\[
 \Phi(f)=\exp[-D(f\otimes f)/2]\prod_i\cos(\eta_i(f)).
\]
作为 $f$ 的函数，$\Phi$ 逐样本唯一决定全部正质量簇测度及其重数、以及 $D$。具体地，在 $z=0$ 附近展开 $\log\Phi(zf)$，偶次 $2n\ge4$ 系数除以 $\log\cos z$ 相应系数便得 $\sum_i\eta_i(f)^{2n}$。这些系数均非零，由 $(\log\cos z)'=-\tan z$ 和 $\tan'=1+\tan^2$ 的幂级数递推得到。$\sum_i u_i^2<\infty$ 保证各有界测试的展开在原点附近一致绝对收敛。极化遂给出每个偶数总次数至少四的混合幂和。

固定有限个实连续 $f_j$，令 $v_i=(u_i,\eta_i(f_1),\ldots,\eta_i(f_m))$。紧支有限测度
$\tfrac12\sum_i u_i^4(\delta_{v_i}+\delta_{-v_i})$ 的奇次矩全零，任一偶次矩正是上述混合幂和（四个槽取常数一）。由紧支矩确定性恢复这份测度，限制在首坐标为正的半空间并除以 $u^4/2$，就得到所有未加权投影及其重数。对可数稠密的测试族取全部联合投影，按 $u^4$ 加权的有限测度由其柱集决定，从而得到原簇测度族。二阶条件累积量去掉这些簇的张量平方即给 $D$，对积测试极化决定整个对称双点测度。这个反演使用同一几何上的整份条件律；对原键平均一次得到的普通磁场律少了这些条件信息。
