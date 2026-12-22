# 四端真实接通权的相对分离与单自旋下界

固定三维临界无限自由态，写 $B=-\kappa_4$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$M_R=\sum_{i\in Q_R}\sigma_i$，$A_R=B(M_R^4)$，$V_R=E M_R^2\asymp R^3\chi_R$。以下对半径取实数；只在选择记录时限制到二幂。$A_R/V_R^2$ 与题面 $d_R=3-E X_{1/R}(\psi)^4$ 两侧可比。因为两个固定形状的非负窗互相由有限个整数平移窗支配，$B$ 逐元非负、满足四槽 Hölder，方差亦可比较。[四槽 Hölder](scale-averaged-fourth-response.md) · [参考窗比较](uniform-fourth-deficit.md)

## 单自旋磁化的非微扰上界

给定有限和 $Y=\sum_i w_i\sigma_i$，$w_i\ge0$，置 $a_i=E\sigma_iY$。在真正的带场态 $hY$ 下，$m_i=E_{hY}\sigma_i$ 满足
$$
 m_i\le\tanh(ha_i),\qquad
 \log E e^{hY}\le\sum_i(w_i/a_i)\log\cosh(ha_i),\qquad h\ge0 .       \tag{1}
$$
零权项可略去。更一般地，在任意实背景 $H$ 下，$\partial_{H_j}\operatorname{arctanh} m_i(H)$ 等于固定 $\sigma_i=+,-$ 两个条件态在 $j$ 的磁化差之半。FKG 给其非负；在 Ding–Song–Sun 定理 1.1 中用仅在 $i$ 为无限的钉场，给它的上界 $G(i-j)$。这个式子在 $j=i$ 也成立。再沿 $hw$ 积分得到第一界，乘各 $w_i$ 相加并再积分得第二界。有限自由图每步成立，取自由热力学极限即可；可和且有指数矩的正源也可截断获得。[Ding–Song–Sun，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

第一界在零点的线性项相同，比较三次项给
$$
 B(\sigma_i,Y,Y,Y)\ge2a_i^3,\qquad
 B(Y^4)\ge 2\sum_i w_i a_i^3 .                                    \tag{2}
$$
也可由零场局部自旋恒等式直接得到。对 $s=\sigma_i$，$s^2=1$ 给 $B(s,s,s,Y)=2a_i,\ B(s,s,Y,Y)=2a_i^2$，而正二次型 Cauchy–Schwarz 给 $B(s,s,Y,Y)^2\le B(s,s,s,Y)B(s,Y,Y,Y)$。对 $Y=M_R$，在 $Q_{R/2}$ 内有 $a_i\ge c\chi_R$。于是每个充分大的实半径满足
$$
 A_R\ge c R^3\chi_R^3,\qquad
 d_R\ge c\,\chi_R/R^3\gtrsim R^{-5/3}.                              \tag{3}
$$
末项用已列原易感率下界 $\chi_R\gtrsim R^{4/3}$。单保留两槽重合的求和项只给 $A_R\gtrsim R^3\chi_R^2$。对于格点磁化的局部非线性，(1) 还给任意正磁强下的显式缺口 $1-m_i/(ha_i)\ge 1-\tanh(ha_i)/(ha_i)$。[易感率下界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

## 以四端接通质量自身归一的碰撞界

在 $Q_R^4$ 对有序端点 $(x_1,x_2,x_3,x_4)$ 取概率 $B(\sigma_{x_1},\ldots,\sigma_{x_4})/A_R$。它等于按指定两对的真实二点权抽端点并对两份有源电流并图四端接通作条件化所得的端点律。重复标签按四点换源的重复端约定处理。任取 $1\le r\le R$，置 $L_R(r)=(R/r)^3 A_{Cr}/A_R$，其中 $C$ 是固定几何常数。下列概率分别对应任一对、任意指定三点和任意指定两对：
$$
 \begin{split}
 P_R(|x_i-x_j|\le r)&\le C L_R(r)^{1/3},\\
 P_R(\operatorname{diam}\{x_i,x_j,x_k\}\le r)&\le C L_R(r)^{2/3},\\
 P_R(|x_1-x_2|\le r,\ |x_3-x_4|\le s)&\le C[L_R(r)L_R(s)]^{1/3}.
 \end{split}                                                        \tag{4}
$$

用 $O((R/r)^3)$ 个小盒的定倍扩大 $I$ 覆盖所有近对，盒有界重叠；各 $I$ 与 $Q_R$ 先取交，写 $X=M_I,\ F=M_R$。令 $a=B(X^4), b=B(X^3F),c=B(X^2F^2), e=B(XF^3)$。所有量非负。对固定的两个正槽，另两个槽的有符号形式半正定（原零场二点对任意实场方向取极大）。故 $b^2\le ac$，$c^2\le be$，合起来给
$$
                  c\le a^{1/3}e^{2/3},\qquad b\le a^{2/3}e^{1/3}.
$$
零量按连续性处理。求和时 $\sum_I a\le C(R/r)^3 A_{Cr}$，而 $\sum_I e\le C A_R$ 由有限重叠。对上两式再作一次 Hölder 即给前两界。对两对同时碰撞，按两尺度小盒 $I,J$ 用 $B(M_I^2 M_J^2)^2\le B(M_I^3 M_J)B(M_I M_J^3)$。求和时用有限重叠支付单独出现的槽，再用前面三槽界。此证明给的是相对于 $A_R$ 的误差；先前[四个热窗的分离估计](separated-four-point-flow.md)支付的是相对于晚尺度方差平方的误差。

将 (3) 及 $A_{Cr}\le C r^6\chi_{Cr}^2$ 代入 (4)，得所有充分晚实半径都有 $P_R(\min_{i<j}|x_i-x_j|\le r)\le C r\chi_{Cr}^{2/3}/\chi_R\le C r^{7/3}/\chi_R$。末界用通常红外上盖。因此在每个原半径，接通条件下四个自旋端点以 $1-o(1)$ 的概率相互相距超过 $r$，凡 $r=o(\chi_R^{3/7})$ 皆可，特别可取任意 $r=o(R^{4/7})$。此处不需四阶缺口有统一正下界。

## 在原来的对数尺度上选取

设 $P=\limsup_{R\to\infty}\log\chi_R/\log R$，$\gamma=\limsup_{R\to\infty}\log A_R/\log R$。原界给 $3/2\le P\le2$。由 (3) 与 $A_R\le 2V_R^2$，
$$
        3+3P\le\gamma\le 6+2P,\qquad
        \liminf\log A_R/\log R\ge 7 .
$$
任选 $3<\omega<7$，置 $F_n=\log_2 A_{2^n}-\omega n$。在每个足够长的前缀 $[0,N]$ 上，至少固定正比例的 $n$ 是 $F_n$ 的前缀记录，指 $F_n=\max_{j\le n}F_j$。事实上 $F_N\ge(7-\omega)N-C$，而 $F_n-F_{n-1}$ 的上盖为常数，由把大盒用固定数量真实小盒平移覆盖并用四槽 Hölder 得到。因此运行最大值每次最多增长一个常数。即便只看 $[\alpha N,N]$ 仍有 $c_{\omega,\alpha} N$ 枚，只要 $\alpha<(7-\omega)/(10-\omega)$，因为 $F_j\le(10-\omega)j+C$。若取趋于 $\gamma$ 的增长前缀 $N_i$，同样可用任意 $3<\omega<\gamma$。

在每个这些记录 $R=2^n$ 上，所有 $1\le r\le R$ 同时有
$$
       A_{Cr}/A_R\le C_\omega (r/R)^\omega .
$$
由记录、$A_R$ 随盒单调以及 $A_{2R}/A_R\le C$ 即得。相邻实倍率的盒同时继承此界（改变常数），因此相应占比也可按 $dR/R$ 取。在 (4) 上令 $\kappa=(\omega-3)/3$。近对界成为 $C_\omega(r/R)^\kappa$，三端界为 $C_\omega(r/R)^{2\kappa}$。特别地，任何 $\kappa<4/3$ 均可在每个长前缀的正比例尺度上采用；对实现 $\gamma$ 的前缀，任何 $\kappa<(\gamma-3)/3$ 都可用，包括所有 $\kappa<P$。

选足够小的固定 $\varepsilon$，在每一枚所选尺度上，以真正的 $B$ 权计至少一半四端同时满足所有六个距离 $>\varepsilon R$。将盒细分成有限枚直径 $<\varepsilon R/4$ 的小立方；有限鸽巢再给同一组相互分离的宏观小盒，在一批正上对数密度的实际尺度上，它们的四端接通贡献至少 $c_\varepsilon A_R$。亦可用稍大的分离光滑非负窗上盖这组盒指标。即使场本身在所选列趋高斯，除以 $d_R$ 的首阶四点在这些原尺度仍保留分离端口的正量。具体地，任一此类记录列都可抽出无碰撞面的非零相对四点测度：在 $Q_R^4$ 上直接用 (4)；在更大的固定倍率盒，分母与 $A_R$ 一致可比，以上小盒计数证明原样给出局部管界。局部紧性及单位固定紧集上的非零质量随之成立。这里选中的是实际连通四点自身的相对形状。不同记录的形状及对应的实际场律仍可能不同。

## 从实际接通的四端抽出半径分布

保留四端原权，把第一个端点固定在原点，设三个位移合成 $z=(x_2,x_3,x_4)\in\mathbb R^9$。记
$$
 \rho=\sum_{z} B(\sigma_0,\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\delta_z,
 \quad H(R)=\int e^{-|z|^2/(2R^2)}\rho(dz),\quad \zeta=\gamma-3 .
$$
有 $H(R)\asymp A_R/R^3$。确实，$A_R$ 的首端有 $O(R^3)$ 个，余端距首端不超过 $CR$；另一方面，对 $|z|\le R$ 的全部位移可容纳 $\gtrsim R^3$ 个首端于固定倍数立方内，故 $\rho(B_R)\le C A_{CR}/R^3$。覆盖加四槽 Hölder 还给任意 $s\ge1$ 有 $A_{sR}\le C s^{12} A_R$。因此外部高斯壳可和，且 $\rho(R B_s)/H(R)\le C(1+s)^9$。特别 $\limsup (\log H(R))/\log R=\zeta\ge3P$。

取 $\epsilon_i\downarrow0$，选 $T_i\to\infty$ 使 $H(e^{T_i})e^{-\zeta T_i}\ge e^{-\epsilon_iT_i/10}$，$\epsilon_i T_i\to\infty$。在真实 $t\ge0$ 上取概率
$$
 dW_i(t)=Z_i^{-1}e^{-\epsilon_i|t-T_i|}e^{-\zeta t}H(e^t)\,dt .
$$
各 $Z_i$ 有限，由增长上极限可见。以 $[T_i,T_i+1]$ 下盖 $Z_i$，可知任一固定初段的概率趋零。对所抽 $R=e^t$ 取相对四点测度 $\nu_R=\rho(R\,\cdot)/H(R)$，以及同一格距的题面场律，可共同取弱抽样极限。多项式体积上盖保证测度局部紧，且 $\int e^{-|z|^2/2}\,d\nu_R=1$ 保持至极限。设这份抽样的平均测度为 $\bar\nu$，则对一切 $s>0$，
$$
                          \bar\nu(s\,\cdot)=s^\zeta\bar\nu(\cdot).  \tag{5}
$$
在非负紧支连续测试上，变换 $t'=t+\log s$ 后，$\nu_R$ 的分母 $H(R)$ 消去，指数因子提出 $s^\zeta$，局部化权的比值介于 $e^{\pm\epsilon_i|\log s|}$。两段固定起点的误差趋零，证得 (5)。此处的筛选法与[从原二点增长抽取质量谱](weighted-mass-spectrum.md)共用，所抽几何量为原模型自身的连通四端。

条件于抽出的半径，再按 $e^{-|z|^2/(2R^2)}\rho(dz)/H(R)$ 抽原格端点。此法等价于先以固定配对的两条二点权及三个高斯权抽端点，再对四端接通作条件化。将 $z$ 除以 $R$ 后，其无条件抽样极限是 $e^{-|z|^2/2}\bar\nu(dz)$。由 (5) 的极坐标分解，$|z|^2/(2R^2)$ 的极限为 $\operatorname{Gamma}(\zeta/2,1)$，且与方向 $z/|z|$ 独立。

该极限的角测度不给部分碰撞面质量。为见此，给 $\bar\nu$ 恢复可自由平移的首端，形成 $dx_1\,\bar\nu(d(x_2-x_1),d(x_3-x_1),d(x_4-x_1))$。这是原尺度全四点测度除以 $R^3 H(R)$ 的均值极限，因为对每一组固定相对位移，首端的 $R^{-3}$ 格和在紧支光滑测试上趋于 Lebesgue 积分，且对紧位移一致。故它继承二次型正性、槽对称，并有全空间质量齐次指数 $\gamma$。在固定盒上重复 (4) 的有限重叠证明，小盒自身的四槽质量至多 $C r^\gamma$，近对管的质量就至多 $C r^{(\gamma-3)/3}$。因此几乎每一枚所选相对四点测度也全无对角原子或对角面质量。若题面的场切线全高斯，这仍是原四端接通在除去实际微小概率后得到的非零几何分布。抽样结论的齐次性属于其均值，尚未将各实际切线的相对四点选为同一测度。

## 边际协方差的两条直接回接

考虑协方差沿全实尺度唯一、磁化率指数 $p=3/2$ 的分支。盒质量的紧支缩放和边界零质量给 $\chi_R$ 的正则变化。若再采用仓内尚待独立复核的反泡估计 $d_R\gtrsim\chi_R^2/(R^3\sum_{Q_R}G^2)$，便有
$$
 \sum_{Q_R}G^2=R^{o(1)},\quad d_R=R^{o(1)},\quad A_R=R^{9+o(1)} .
$$
前式由 $\chi_r=r^{3/2+o(1)}$、MMS 与平方壳和得到；$d_R$ 上盖为二。这给 $\gamma=9,\zeta=6$，(5) 的径向律为 $\operatorname{Gamma}(3,1)$。这里的反泡只用于排除缺口按负幂消失，若已知 $d_R=R^{o(1)}$ 可直接进入以下步骤。[反泡假设及状态](susceptibility-power-bound.md)

在每个足够长的二幂前缀可用任意 $\omega<9$ 的正比例记录；因全序列已有上式指数，不必只取某批增长前缀。在这些尺度上，把四端约束到任一固定倍数大盒，仍除以 $A_R$。原磁边按单位窗平均自旋方差归一，$C_R(x,y)=R^3 G(x-y)/\chi_R$。MMS 及正则变化的 Potter 界给每个 $\eta>0$ 及固定 $K$ 上的
$$
 C_R(x,y)\le C_{\eta,K}[(1+|x-y|)/R]^{-(3/2+\eta)}
 \qquad(|x-y|\le KR).
$$
固定任意 $0<\tau<1/2$，选择 $\kappa=(\omega-3)/3<2$ 与足够小的 $\eta$ 使 $\kappa-3/2-\eta>\tau$。单近对管的相对质量至多 $C s^\kappa$；对 $s$ 自 $R^{-1}$ 到 $e$ 作二幂分壳，一条直接连接这两个端点的 $C_R$ 在该管内的加权积分至多 $C e^\tau$。最内格层用 (4) 的 $r=1$ 与相同离散磁边上盖。对两组不交端点由双近对管界 $C(st)^\kappa$ 作两次独立分壳，两条磁边的加权积分至多 $C(e e')^\tau$。二式适于 $1/R\le e,e'\le1$，对放在其它槽的有界紧支窗统一。

[四叶补偿所需的局部估计](../../critical-3d-ising-lorentzian/work/four-leaf-trace-compensation.md)此前用 $b<3/2$ 的磁核历史及 $e^{3-2b}$ 付直接回接。这里以四端原质量的相对记录代替这一步，在 $p=3/2$ 的正比例实际尺度获得最高逼近 $1/2$ 的幂余量。未与首阶四点端点相连的纯磁平方行或闭圈仍有独立费用；恰在 $p=3/2$，齐次极限 $|x|^{-3/2}$ 的局部平方积分对数发散。因此以上两个有端回接估计不能直接代替四叶补偿的全部前提。

相邻单元已在独立高斯真空配分函数中精确除去二阶发散。仍需控制的是两个宏观平方多项式之间的跨因子收缩：一行 $C_R^2$ 与依赖所余两个位置的权同时出现。上述有端管界不覆盖这项，直接减去它还须保留原平方的正性。[临界平方的真空接触项](../../critical-3d-ising-lorentzian/work/critical-square-vacuum-contact.md)
