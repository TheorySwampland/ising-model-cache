# 磁幽灵消元的逐构形错号律

2026-11-30，作者推导。在[实磁标记的保方差星消元](rotor-ghost-star.md)中，令 $Y=\sum_i a_iq_i$、$a_i\ge0$、$\mu Y^2=1$，$A=\sum_i a_i$，$H=hA$，$M(h)=\mu e^{hY}$。对**任何**合法选边政策，最后站点 $I$ 的错误率满足

$$
 p=\Pr(q_I\ne s)\le \frac{e^{-H}}{2M(h)} .                         \tag{1}
$$

三维固定光滑探针有 $A\asymp\sqrt{R^3/\chi_R}\to\infty$，故每个固定 $h>0$ 时，所有政策的错误率均趋零。实际上，在整个星根判据中只保留错误率的下界项，对任意 $h>0$ 均至多为 $C/A^2$。小 $H$ 可以读到该量级。下文的证明直接计算给定实际输入 $q,s$ 的全部报告概率，也适用于依过去报告选边的空间策略。

## 无场的参考树

原扩展平衡律为 $\pi_h(s,q)=\mu(q)e^{shY(q)}/[2M(h)]$。一次比较的两个站点记为 $i,j$，取当前保方差系数 $c,c'$，$c+c'=1$。先前报告确定两个可能分支的无偏混合系数 $p_z$ 和实参数 $t_z$，满足 $\sum_zp_z=1$、$\sum_z p_z t_z=0$。给定真构形，分支概率是 $p_z[1+s t_z(cq_i-c'q_j)]$。以下允许所有量依赖过去历史，独立政策随机数可预先抽取。令 $\mathsf Q$ 为只按这些 $p_z$ 走的参考历史律。该律可使用实际政策需要的热导；每一步给定历史后，下一枚参考币与真 $q,s$ 无关。[基本报告与三键更新 (1)–(2)](rotor-forest-step.md)

对一条固定历史记 $D(q)=c q_i-c'q_j$、$\Delta=c-c'$。分支更新有精确分解

$$
 1+s tD(q)=\sqrt{1-t^2D(q)^2}\,
                  \exp\{s[u(t)q_i+w(t)q_j]\},\qquad
 \frac{\sqrt{1-t^2D(q)^2}}{\sqrt{1-t^2\Delta^2}}
     =e^{-2k\,\mathbf1_{q_i\ne q_j}}.
 \tag{2}
$$

第一式来自 $\operatorname{atanh}(tD(q))=u(t)q_i+w(t)q_j$，这是一个二符号的奇函数，其两个系数恰是报告给幽灵两键的改变量。第二式中 $k=\frac14\log[(1-t^2\Delta^2)/(1-t^2)]\ge0$ 是这一步新增的物理站间耦合。令 $J_*$ 为末根键强度。逐步更新幽灵键后，

$$
 hY(q)+\sum_{\rm step}(u q_i+w q_j)=J_*q_I .
$$

所有新增物理键构成一棵树 $\mathcal T$。每次比较连接两个仍活跃的站点，再令其中一个退出。等价地，各活跃站各自代表一个先前已经连成的树分量，这次新边合并两个不同分量。原物理图中若该边本来已有耦合，$\mathcal T$ 只记录本次正增量。记

$$
 K_{\mathcal T}(q)=\sum_{ij\in\mathcal T} k_{ij}\mathbf1_{\{q_i\ne q_j\}},
 \quad W_{\mathcal T}=\mu e^{-2K_{\mathcal T}(q)},\quad
 B_0=\prod_{\rm step}\sqrt{1-t^2\Delta^2}.
$$

定义 $\mathsf Q_-,\mathsf Q_+$ 为物理输入固定全正、幽灵标记分别为负或正时，使用原政策所产生的报告律。每份都有质量一，因为 $\sum_z p_z(1\pm t_z\Delta)=1$。对比 (2) 在全正物理构形的指数项，得到

$$
 \frac{d\mathsf Q_\pm}{d\mathsf Q}
      =\prod_{\rm step}(1\pm t\Delta)=B_0 e^{\pm(J_*-H)} .
 \tag{3}
$$

公式均先对严格正、有限的分支写出。若局部热导退化，取既有协议所用的有限图有限树逼近；未归一概率和指数割边因子均在 $[0,1]$ 内，以下概率恒等式可按有限构形与历史求和取极限。

## 对任何确定的真输入的判决

固定 $s,q$，写 $B=\{i:q_i=s\}$、$a(B)=\sum_{i\in B}a_i$，$\partial_{\mathcal T}B$ 是树上跨 $B$ 的边。只过实际报告币，错误的精确概率是

$$
 \Pr(q_I\ne s\mid q,s)=
 e^{-2h a(B)}\,
 E_{\mathsf Q_-}\!\left[
     \mathbf1_{\{I\notin B\}}\exp\left(-2\sum_{e\in\partial_{\mathcal T}B}k_e\right)
 \right]\le e^{-2h a(B)} .                                            \tag{4}
$$

确实，相对 $\mathsf Q$ 的历史概率为 $\prod(1+s tD(q))=B_0 e^{-2K_{\mathcal T}(q)}e^{sJ_*q_I-shY(q)}$。在错误事件上 $sJ_*q_I=-J_*$，且 $shY=2h a(B)-H$，用 (3) 得 (4)。该式也有只用独立币的表示。先抽 $\mathsf Q_-$ 的带根树，各树边独立以 $1-e^{-2k_e}$ 开通，另在物理位置上独立以 $1-e^{-2ha_i}$ 做标记。右端恰是 $B$ 无标记、无开边跨其边界且 $I\notin B$ 的联合概率。即使实际输入刻意使 $Y(q)=0$，只要 $H$ 大，(4) 仍把错误率上盖于 $e^{-H}$。

再按 $\pi_h$ 求平均。给定任何 $q$ 与参考历史，两个 $s$ 中恰好一个使 $q_I\ne s$。故有

$$
 p=\frac{e^{-H}}{2M(h)}E_{\mathsf Q_-}W_{\mathcal T}.                 \tag{5}
$$

这证明了 (1)。在原最近邻图，树代价还可和一项只依赖参考历史的量比较。令 $\epsilon_\beta=(1+e^{12\beta_c})^{-1}$。给定其它物理自旋，任一单站符号的概率都在 $[\epsilon_\beta,1-\epsilon_\beta]$，给定其它站的一部分也有同样的界。对确定的 $\mathcal T$ 逐个积分叶站，该叶只出现在一个尚未积分的树因子中，于是

$$
 \prod_{e\in\mathcal T}\big[1-(1-\epsilon_\beta)(1-e^{-2k_e})\big]
 \le W_{\mathcal T}\le
 \prod_{e\in\mathcal T}\big[1-\epsilon_\beta(1-e^{-2k_e})\big].        \tag{6}
$$

特别地，$-\log W_{\mathcal T}\asymp_{\beta_c}\sum_e\min(k_e,1)$。这里只需原单层的有限能量，原物理图自身可以含任意格圈。

## 每个空间切割与根的分布

再取参考律 $\mathsf Q_c$。仍以全正物理构形产生报告，先按权 $e^{\pm H}/(2\cosh H)$ 抽幽灵符号。则 $d\mathsf Q_c/d\mathsf Q=B_0\cosh J_*/\cosh H$。对任一确定物理符号构形 $q$，有两条精确割边公式

$$
 \begin{aligned}
 E_{\mathsf Q_c}e^{-2K_{\mathcal T}(q)}&=\frac{\cosh(hY(q))}{\cosh H},\\
 E_{\mathsf Q_c}\big[q_I\tanh J_*\,e^{-2K_{\mathcal T}(q)}\big]
        &=\frac{\sinh(hY(q))}{\cosh H}.
 \end{aligned}                                                        \tag{7}
$$

证明是在 (2) 的固定历史恒等式中乘 $e^{shY(q)}$，在 $\mathsf Q$ 上积分。左端变换以前，$\prod(1+s tD(q))$ 的平均对任一 $q,s$ 都为一。再分别沿 $s$ 取偶部、奇部即得 (7)。取 $q_i=1-2\mathbf1_{i\in B}$，可见每个空间切割的新物理键热量满足

$$
 E_{\mathsf Q_c}\sum_{e\in\partial_{\mathcal T}B}k_e
 \ \ge\ \tfrac12\{\log\cosh H-\log\cosh[H-2h a(B)]\},
$$

这是直接的 Jensen 下界。对加权后验，真实历史律相对 $\mathsf Q_c$ 的密度也已确定，等于 $(\cosh H/M(h))W_{\mathcal T}$。

弱总质量 $0<H\le1/4$ 时，上述结果还给政策一致的渐近

$$
 E_{\mathsf Q_-}W_{\mathcal T}=1-O(H^2),\qquad
 1-2p=H+O(H^2),\qquad
 \sup_B\left|E_{\pi_h}[\tanh J_*\,\mathbf1_{I\in B}]
                        -h a(B)\right|\le C H^2.                       \tag{8}
$$

第一式由 (7) 给 $E_{\mathsf Q_c}(1-W)=1-M(h)/\cosh H=O(H^2)$，而 $\mathsf Q_c\ge e^{-H}\mathsf Q_-/(2\cosh H)$。用 (5) 及 $1\le M(h)\le\cosh H$ 得第二式。第三式先在 $\mathsf Q_c$ 下取 $q\equiv+$，得到 $E_{\mathsf Q_c}\tanh J_*=\tanh H$。再取 $q_i=1-2\mathbf1_{i\in B}$，由 (7) 第一式，去掉奇部公式中的割边因子至多付 $O(H^2)$，对所有 $B$ 一致。两个奇部相减、展开 $\sinh$ 即得。上述真实历史密度与一的 $L^1(\mathsf Q_c)$ 距离为 $O(H^2)$，故可换回实际律。因此按末键传递率加权后，幸存站的空间分布与 $a_i/A$ 的总变差为 $O(H)$。

## 原 Binder 判据中错号项能有多大

令 $m(h)=(\log M)'(h)$。由原态 GHS 有 $m(h)\le h$。从 (1) 得 $1-2p\ge1-e^{-H}$，于是对任何 $h>0$ 及任何政策，

$$
 \frac{2m(h)^3}{h}\left[(1-2p)^{-2}-1\right]
 \le\frac{2}{A^2}\sup_{x>0}x^2[(1-e^{-x})^{-2}-1]\le \frac C{A^2}.    \tag{9}
$$

上确界有限，因为被积表达式在零有有限极限而在无穷趋零。反过来在任一固定有限图令 $h\downarrow0$，$m(h)/h\to1$，(8) 使 (9) 左端趋于 $2/A^2$。故在所有 $h$ 间优化后的这部分判据恰为 $A^{-2}$ 量级。它也直接证出 $d\ge2/A^2$。同一不等式可由单点 GHS $-\kappa(q_i,Y,Y,Y)\ge2(Ga)_i^3$ 求和并应用 Jensen 得到。[原星根不等式 (1)](rotor-ghost-star.md)

在题面的固定光滑源下，$A^2\asymp R^3/\chi_R$、$\chi_R\le CR^2$，因而 (1) 对固定 $h$ 至多为 $\tfrac12e^{-c_{\varphi}h\sqrt R}$。在 $h_R^2/d_R\to\infty$ 的候选窗口，$A^2d_R\ge2$ 同样强迫 $h_R A\to\infty$。原磁化还有严格强于这一错号量级的全尺度下界。记 $a_*=\max a_i$、$q_R=m_+(Aa_*)$，临界均匀加场的磁化连续性及 $Aa_*=O(1/\chi_R)$ 给 $q_R\to0$，此前的真实磁场估计给 $d_R\ge 3/(4A^2q_R^2)$。于是 (9) 实际只占原四阶缺口的 $o(1)$，即使允许随尺度选择场强和消元顺序。单星协议的其它有符号响应、或其后续物理链的热位置仍可携带四点信息。[真实外场的全尺度磁化界 (3)](path-entropy.md)

## 在独立物理自旋上运行同一政策

保持整套已定的报告核，包括它们从原三维热导计算的设计参数。在初始物理零场先验改为独立公平自旋的对照实验上，仍给幽灵加入相同的 $ha_i$ 正键。令 $\mathsf Q_0$ 为其完整报告历史律，$\mathsf P_\mu$ 为原实验的完整历史律。记 $\alpha_i=\tanh(ha_i)$、$M_0=\prod_i\cosh(ha_i)$、$u_e=\tanh k_e$。对同一棵最终增量树，令 $T_S$ 为奇边界等于偶集 $S$ 的唯一子边集，$u(T_S)=\prod_{e\in T_S}u_e$，空边集取一。则

$$
 \begin{aligned}
 E_{\mathsf Q_0}u(T_S)&=\prod_{i\in S}\alpha_i\quad (|S|\text{ 偶}),\\
 E_{\mathsf Q_0}[\tanh J_*\,u(T_{S\triangle\{I\}})]&=\prod_{i\in S}\alpha_i
                                        \quad (|S|\text{ 奇}),\\
 \frac{d\mathsf P_\mu}{d\mathsf Q_0}
     &=\frac{M_0}{M(h)}\,
          \mu\prod_{e=ij\in\mathcal T}(1+u_e q_iq_j)
       \ \ge\ \frac{M_0}{M(h)}\ \ge e^{-h^2/2}.
 \end{aligned}                                                        \tag{10}
$$

在独立先验的扩展星上，$s q_i$ 是互相独立、均值为 $\alpha_i$ 的符号。给定任一报告历史，对照的物理后验是单纯的增量树铁磁模型，幽灵仍为末端叶。将各树边的独立自旋增量相乘，得到头两式。对于最后一式，用 (2) 对原先验与独立先验计算同一历史的概率。公平物理自旋下，$\prod_e(1+u_eq_iq_j)$ 的均值为一，因为树上只有空边集有空奇边界。原态下它至少为一，因为零场偶矩非负。$M_0\ge1$，而原正源的次高斯性给 $M(h)\le e^{h^2/2}$。因此两份完整历史的总变差至多为 $1-e^{-h^2/2}$，可以把末根是否猜对的位也加入，两种制备给定历史的该位律相同。

实际换律可以按偶源数分解。展开 (10) 末式的乘积，$S$ 项为 $\mu(q_S)u(T_S)$，$q_S=\prod_{i\in S}q_i$。由第一式，它在整份混合中的概率为 $M_0\mu(q_S)\prod_{i\in S}\alpha_i/M(h)$，给定该项后按 $u(T_S)$ 重加权参考历史。所有 $|S|=2j$ 项在去掉共同因子 $M_0/M(h)\le1$ 后的质量至多 $(h^2/2)^j/j!$。具体地，用 $\alpha_i\le ha_i$ 及零场 Wick 偶矩上界，对互异位置的所有配对求和后，再放宽为包括重复位置的配对，每对的总重为 $\sum a_iG_{il}a_l=1$。故即使 $H=hA$ 很大，小 $h$ 时真实历史超出独立参考的首项仍只由一个原物理二点源支付，多于两个端点的总量为 $O(h^4)$。

## 新增物理树的空间开通

给定同一份历史，在增量树上独立以 $u_e$ 开边，另以 $\tanh J_*$ 开幽灵叶键。写 $D$ 为开边中连到幽灵的物理站集合，$\alpha(B)=\sum_{i\in B}\alpha_i$。在 $\mathsf Q_0$ 下，对任一确定的有限 $B$，

$$
 \Pr(B\subset D)\le\prod_{i\in B}\alpha_i,\qquad
 \Pr(B\cap D=\varnothing)\le\prod_{i\in B}(1-\alpha_i),\qquad
 E|D\cap B|=\alpha(B).                                                 \tag{11}
$$

事实上，树上以传递率独立开边并对各分量独立赋公平符号，恰好采到给定历史的两体树后验。给定开边后 $\prod_{i\in B}s q_i$ 的条件均值，是各个非幽灵分量与 $B$ 的交均为偶数的指标，若 $B\subset D$ 必为一。对照原星的独立 $s q_i$ 均值给第一式。若 $D$ 不碰 $B$，全部 $s q_i$ 在 $B$ 上取负的条件概率至少 $2^{-|B|}$；若 $D$ 碰到 $B$ 则该概率为零。与原星独立符号的全负概率比较，给第二式。单点连接率就是 $\alpha_i$。

由 (11) 分别对占据与空缺指标展开正系数乘积，$|D\cap B|$ 的正、负实参数矩母函数都由同一组独立 Bernoulli$(\alpha_i)$ 的计数上盖。因此对固定 $0<\eta<1$，偏离 $\alpha(B)$ 超过 $\eta\alpha(B)$ 的概率至多 $2e^{-c_\eta\alpha(B)}$。这个结论容许同时检验若干确定的空间区域。

在三维原态中仍可用相同的参考删边币，直接加在真实比较历史上。固定 $h>0$，取磁源正平台内的固定比例体盒 $B$。有 $\alpha(B)\asymp h\sum_{i\in B}a_i\asymp_h\sqrt{R^3/\chi_R}\gtrsim_h\sqrt R$。上述偏离事件在**实际历史**下也只有 $O_{h,\eta}(e^{-c_{h,\eta}\sqrt R})$ 的概率。为证，按 (10) 的偶源展开分大小两段。$|S|\le2k$ 时，未归一的重加权因子 $\mu(q_S)u(T_S)\le1$，总费用至多 $(n+1)^{2k+1}$ 倍的 $\mathsf Q_0$ 事件概率，$n=|\operatorname{supp}a|=O(R^3)$。余项至多 $\sum_{j>k}(h^2/2)^j/j!$。取 $k$ 为充分小常数乘 $\sqrt R/\log(2+R)$ 的整数部分，两项均指数小于 $\sqrt R$ 的固定倍速率。对 $h\to0$ 的情形，只需 $\alpha(B)\to\infty$，直接用 (10) 的全变差界也能转移概率趋一。若用真实后验的完整 FK 图，给各新增键单列一条并行边，任一边给定其余 FK 边的开率至少为该边传递率。逐边用同一均匀数可将以上独立开树包含在完整 FK 图内。于是这组分散的原站可以只靠比较报告新增的边就接到末根，结论不要求原 Binder 高斯化。

还有直接适用于空间分块政策的读法。将源站分成确定块，每块先只在内部消至一枚幸存站，然后才作跨块归并。固定 $s,q$，式 (4) 可单独用于任一块及任意先前的外部报告，因为内部归并开始时，该块的幽灵键仍是初始的 $ha_i$，逐步比较核可依此前报告。对给定块 $B$ 的中间幸存站 $I_B$，先用 (4) 的上界，再对原联合律积分，得

$$
 \Pr(q_{I_B}\ne s)
 \le E_{\pi_h}e^{-h a(B)-s h Y_B}
 =e^{-ha(B)}\frac{\mu e^{h(Y-Y_B)}}{M(h)}
 \le e^{-ha(B)},\qquad Y_B=\sum_{i\in B}a_i q_i .                      \tag{12}
$$

故一整批块同时正确的概率至少为 $1-\sum_B e^{-ha(B)}$。例如固定 $h>0$，在三维正平台用边长 $R^{5/6+\epsilon}$ 的完整立方块，$0<\epsilon<1/6$。因 $\sqrt{V_R}\lesssim R^{5/2}$，每块带 $a(B)\gtrsim R^{3\epsilon}$，多项式个空间分离块的中间幸存站已同时正确，随后才会彼此比较。这些方向是协议使用 $s q_i$ 的实际效果；要证明题面的非高斯性，还需从两点之外的响应取得独立下界。
