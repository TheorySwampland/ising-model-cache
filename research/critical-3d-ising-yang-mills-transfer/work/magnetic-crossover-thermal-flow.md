# 穿过真实半值场的热流与一张平衡格面

三维最近邻单位 Ising 中，$\beta(v)<\beta_c$ 由真实零场易感率 $v$ 指定，$H=h_\chi(\beta(v))$ 是正场截断易感率首次减半的场，$a=\lceil\xi_{\rm ax}(\beta(v))\rceil$，$M_a=\sqrt{a^3u_a}$，$u_a$ 在精确临界零场测量。一列上 $HM_a$ 有界就能返回临界非高斯子列。这只需 GHS 给 $m_{\beta(v)}(2H)/(2H)\le3v/4$，再取一个固定倍 $a$ 的磁窗，捕获这份损失所需的暖两点质量。本文从另一侧上盖 $H$。[真实温度、磁量分位与临界宽窗 (1)–(3)](warm-magnetic-field-scale.md)

## 给一张真实平面后的两份半空间

法向取 $e_1$，$S_x=\sigma_x$，$E_x=\sigma_x\sigma_{x+e_2}$ 是切向键。在无序温度 $\gamma$ 及匀场 $h>0$，设 $P_n,A_n,D_n$ 分别为 $S_0$ 与 $S_z$、$E_0$ 与 $E_z$、$E_0$ 与 $S_z$ 的截断相关在 $z_1=n$ 上的整层和。置
$$
 W_M=P_0/4+\sum_{n\ge1}nP_n,\quad
 W_E=A_0/4+\sum_{n\ge1}nA_n,\quad
 W_X=D_0/4+\sum_{n\ge1}nD_n,\qquad k=W_X/W_M .
$$
全体求和在每个固定 $\gamma<\beta_c,h>0$ 收敛。先在反射对称有限自由宿主给定第零层真实号，正负两侧条件独立且互为镜像。对一个磁或热插入，把正半空间各层相加，第零层只取一半；负半取其镜像。两半协方差等于给定中心层后的两个条件均值的协方差。每单位面积的这张协方差矩阵就是 $(W_E,W_X;W_X,W_M)$：两层皆正位移时，对总距离 $n$ 有 $n-1$ 组，加上带半权的两项恰为 $n$；两项皆在第零层时系数为 $1/4$。先固定有限测量方片、半深 $J$ 耗尽宿主，把 Gram 不等式传给原无限态；再固定 $J$ 耗尽测量方片，最后令 $J\to\infty$。两种可观测量各自的完整相关非负，故有号线性组合的极限也存在。

用第零层的磁化和测试这个矩阵，给定该层后它本身可测。与热半空间的协方差每面积为 $\partial_\gamma m/6$，与磁半空间的协方差为 $\chi_{\gamma,h}/2$；前者用原点处的立方对称把均匀热导数分到三种键向。于是一切实数 $\lambda$ 均有
$$
 |\partial_\gamma m-3\lambda\chi_{\gamma,h}|
    \le 6\sqrt{P_0[\,W_E-W_X^2/W_M+W_M(\lambda-k)^2\,]}.             \tag{1}
$$
这对整个半空间只作一次 Cauchy–Schwarz，已消去同岸的体热涨落。$D_n\le2mP_n$ 来自逐站 GHS，故 $0\le k\le2m$。[同向热键的反射正性与逐层 GHS (1)](field-thermal-shell.md)

还可在测试的面磁化中扣掉同一半空间磁预测。记 $s^2=1-\chi_{\gamma,h}^2/(4P_0W_M)$。残余热向量已与半空间磁向量正交，所以
$$
 |\partial_\gamma m-3k\chi_{\gamma,h}|
             \le 6s\sqrt{P_0(W_E-W_X^2/W_M)}.                         \tag{1a}
$$
这里 $s$ 只用实际正场的磁两点。法向正转移给 $P_n=\int_0^1 t^n\,d\nu(t)$；可先取有限横向片上的磁和，再用每面积方差的有界性取极限。在概率律 $\nu/P_0$ 下写 $\Lambda(t)=(1+t)/(1-t)$，则 $\chi_{\gamma,h}=P_0 E\Lambda$、$4W_M=P_0 E\Lambda^2$，故 $s^2=\operatorname{Var}(\Lambda)/E\Lambda^2$。单一传播质量的层核有 $s=0$。这里的谱取在这次实温实场；零场临界切核的单质量自身没有给它同样的性质。

## 用同一根的两个真实邻站算掉磁预测

以 $w_0=1/4$、$w_n=n$（$n\ge1$）及 $w_{z_1}\Gamma_{\gamma,h}(0,z)/W_M$ 在 $z_1\ge0$ 抽一枚磁端，$\Gamma_{\gamma,h}$ 是真实正场截断两点。在 $0z$ 有源流加一份无源流的并图中取完整有源根 $K$，条件为它避开真实场端 $g$。两端各独立公平选一个 $\pm e_2$ 邻站 $i',j'$。给定同一根以后，在删去 $K$ 的自由余图保留原来的 $\gamma,h$，以 $L,R$ 表两邻站的真实磁化，以 $\Gamma'$ 表二者的截断两点；被删站作零延拓。端反射给 $E L=E R$，且
$$
 W_X=2W_M E L,\qquad
 W_E-W_X^2/W_M=4W_M\operatorname{Cov}(L,R)+2W_M E\Gamma' + O(1).
                                                                        \tag{2}
$$
固定的 $O(1)$ 只为同向两键共享站的有限个零层相对位移保留。

具体地，令两枚键为 $e,f$，四站各异。两键的协方差只保留四源加真空中两种交叉的分离配对。在一枚这样的报告，若某条配对根接到 $g$，只能先选另一枚避鬼根；两条都避鬼则可任选一条先揭。先选 $i\in e,j\in f$ 的避鬼根 $K$ 后，余两端 $\bar i,\bar j$ 在余图中接鬼的未归一磁权为 $m_{-K}(\bar i)m_{-K}(\bar j)$，避鬼的磁权为 $\Gamma_{-K}(\bar i,\bar j)$。所以精确贡献是四种选择的
$$
 \Gamma_{\gamma,h}(i,j)\,
 E\!\left[m_{-K}(\bar i)m_{-K}(\bar j)
                  +\tfrac12\Gamma_{-K}(\bar i,\bar j)\right]
$$
之和。系数 $1/2$ 只除双避鬼的重复。将每一层横向平移，使 $i$ 为原点，$\bar i,\bar j$ 正好成为上面的两枚公平邻站。若第二观测本身是一枚自旋，只剩两种揭根选择，分别留下 $m_{-K}(\bar i)$，这给 (2) 首式，重复的磁标签用同站真空根处理。给定同一根后的两个磁化都在 $[0,m]$ 内。[避鬼根的精确单磁端分解 (2)](field-work-flow.md#从一对相邻磁根读取场费用) · [正场两键的原四源分离 (16)](critical-energy-correlation.md)

去掉余图的场、再恢复其格键，用 GHS、GKS 给 $\Gamma'\le G_{\gamma,0}(i',j')$。初始截断腿也在同温零场腿以下。因此
$$
 2W_M E\Gamma'+O(1)\ \le C\mathcal J_\gamma,\qquad
 \mathcal J_\gamma=1+\sum_z(1+|z_1|)
       \max_{|y-z|_\infty\le2}G_{\gamma,0}(0,y)^2 .                  \tag{3}
$$
在 $q_c(n)\asymp n^{-3/2}(\log n)^\alpha$、$\alpha>0$ 时，对所有 $\gamma\le\beta(v)$ 有 $\mathcal J_\gamma\le C_\alpha a J_a$，$J_a=u_a^2/a^3$。在 $a$ 内每个半径的上盖为 $C[\log(2+n)]^{2\alpha}$；外部用 MMS 和 $q_{\beta(v)}(n)\le q_{\beta(v)}(\lfloor n/2\rfloor)e^{-n/(2a)+O(1/a)}$ 求和。与标量热宽估计中 $B_{\beta(v)}$ 的 $J_a\log a$ 量级相比，(3) 除以层厚 $a$ 后只付 $J_a$。余下的磁项仍有明确的两端同根相关。[真实倍程的整泡上盖 (1)–(3)](bulk-field-temperature-match.md)

仅凭端距不能把这个相关上盖成 $E\Gamma'$。在三维格的一个有限子图，取相隔 $n\ge3$ 格的两端，沿法向用两条等长、互不相交的平行轨道连接它们，两轨分别经端点的 $+e_2$、$+e_3$ 邻站进出，再在两端各添 $-e_2$ 的叶。固定 $h>0$，令全部物理键强趋零。条件于连接两端且避鬼的根，最低物理阶只用两条轨中的一条，二者等权；同根其余物理边趋于关闭。给定所选轨，在删除根后独立取两端 $\pm e_2$ 邻站，其磁化的条件均值均趋于 $\tanh(h)/2$ 或均趋于 $\tanh(h)$，未删站的磁化在极限中各由自身的场给出。因此 $\operatorname{Cov}(L,R)\to\tanh^2(h)/16$，而 $E\Gamma'\to0$。这只检验逐根端距上盖的适用范围，齐次临界温列的相关仍可更小。

## 用温程支付允许的磁反馈

给定终场 $h_1>0$，在 $I=[\beta(v/16),\beta(v)]$ 从终点向回解
$$
 h'(\gamma)=-3\lambda,\qquad
 \lambda=\min\{\,k,\ h(\gamma)\chi'_0(\gamma)/(6\chi_0(\gamma))\,\},
 \qquad h(\beta(v))=h_1 .                                               \tag{4}
$$
所有有场量都取 $\gamma,h(\gamma)$。$\chi_0$ 为当温零场易感率。实轴解析性及指数聚类使系数在紧正场温段连续；取最小函数可直接作一维延拓。全段 $h_1\le h(\gamma)\le4h_1$，因为 $-h'/h\le(\log\chi_0)'/2$。于是初温磁化至多 $h_1v/4$。沿此真温场曲线对 $m$ 求导并用 (1)，得到
$$
 m_{\beta(v)}(h_1)\le h_1 v/4+
 6\int_I\sqrt{P_0[\,W_E-W_X^2/W_M+W_M(k-\lambda)^2\,]}\,d\gamma .  \tag{5}
$$
特别在 $h_1=H$，以 $Hv/2\le m_{\beta(v)}(H)$ 得 $H$ 至多为该积分的 $24/v$ 倍。预定 $h_1=T/M_a$ 时亦可直接用 (5) 判定真正的割线减半，全部处方来自原格的磁、热及混合两点。

在上述正对数幂支，若所选终温有 $v\asymp u_a$，在 (4) 上读
$$
 \omega(\gamma)=
       s\frac{\sqrt{\operatorname{Cov}(L,R)_+}}{m}
              +\frac{k-\lambda}{2m},\qquad x_+=\max(x,0).
$$
有仅含一项真实磁反馈的上盖
$$
      H M_a\le C v\int_I s\,d\gamma
                     +C H M_a\,v\int_I\omega(\gamma)\,d\gamma
                       \quad(h_1=H).                                  \tag{6}
$$
确实 $P_0\le C u_a/a$ 由同一实温磁腿的横壳与轴尾得到，$W_M\le Ca v$ 由暖零场端点的一阶距矩得到；这些上盖在 $I$ 内同时成立。磁化至多为 $4Hv$。将 (1a) 用于沿温程的导数，另付 $3\chi_{\gamma,h}(k-\lambda)$，其中 $\chi_{\gamma,h}\le v$。将 (2)–(3) 放入其余项，再用 $M_a\sqrt{J_a/v}\asymp v$，即得 (6)。

因此若 $v\int_I s$ 在一列有界且 $v\int_I\omega$ 低于一个固定的充分小常数，原场就有非高斯子列。前一项允许 $v|I|$ 无界。也可先给这两项的预算和充分大的固定 $T$，只在 $h_1=T/M_a$ 的处方上作相同检验；初温磁化及磁反馈合计至多 $3h_1v/8$，而 (3) 项除以 $h_1v$ 至多 $C v\int_I s/T$。这给真正的割线减半。两端的删域磁化共同均值可以很大；需要支付的是扣掉均值后的协方差，以及不能在给定热宽中用实场抵消的那部分 $k$。

亦可全程取 $\lambda=k$。若这条实际曲线满足 $3\int_I k/h\le\log4$，仍有 $h_{\rm in}\le4h_1$，(6) 中的最后一笔超额费用直接为零。反之，如果在真正终场 $H$ 的这整条曲线上处处 $s=0$，(1a) 迫使磁化沿程恒定。因此初场实际必须满足 $h_{\rm in}\ge8H$，即 $3\int_I k/h\ge\log8$。这给精确单极支的另一端口，即使两端删域磁化高度相关也适用。

## 两端都用无序零场的普通磁腿

将 (2) 的初始权改为 $w_{z_1}G_{\gamma,0}(0,z)$，归一后记 $E_0^\star$。在普通两源加真空的完整根 $K$ 两端仍各选一枚切向邻站，令 $F_1,F_2$ 为删去同一根后、从两站出发的**零场**磁行和，被删站取零。记
$$
 R_\gamma=\frac{\sqrt{E_0^\star(F_1F_2)}}{\chi_0(\gamma)} .
$$
给定物理根 $K$，实场避鬼根相对零场的未归一磁权仅乘上 $e^{-2\Phi_K(h)}\le1$；额外轴距权依赖端点，不改这个比。GHS 又给 $LR\le h^2F_1F_2$。故以 $P_0^0,W_M^0$ 表同温零场的层和，在**任意** $h>0$ 有
$$
 \partial_\gamma m_\gamma(h)
     \le C\sqrt{P_0^0\,\mathcal J_\gamma}
          + C h\,\chi_0(\gamma)\sqrt{P_0^0 W_M^0}\ R_\gamma .        \tag{7}
$$
这是将未扣磁预测的 $W_E$ 从 (2) 放入 (1)。根的条件化与余图的场都已撤去。[避鬼根相对原根的磁压权 (2)](warm-root-distant-field.md)

在 (6) 的正对数幂与终温 $v\asymp u_a$ 前提下，取 $I_0=[\beta(v/4),\beta(v)]$。若一列上 $v|I_0|$ 有界且 $v\int_{I_0}R_\gamma\,d\gamma$ 小于一个充分小的固定数，则 $HM_a$ 有界。的确固定终场 $H$，在这段上终磁化减初磁化至少 $Hv/4$；上述磁层上盖也对全部零场成立，积分 (7) 即得
$$
 H M_a\le C v|I_0|+
                C H M_a\,v\int_{I_0}R_\gamma\,d\gamma .              \tag{7a}
$$
全项均可由暖零场原态、其普通根及临界零场两点测取。若改用 $G_{\gamma,0}(0,z)/\chi_0$ 的无轴距权，每端单独的 $E(F_1/\chi_0)=\chi'_0/(6\chi_0^2)$，由 (2) 的单根热磁公式在 $h\downarrow0$ 得到。(7a) 所需的是有轴距权、同根的两端乘积。

在三维全高斯反设下，必须计入热宽自身的发散。写 $b_0(\gamma)=\chi'_0(\gamma)/(6\chi_0(\gamma)^2)$，近邻两枚临界 IIC 的有限接通见证及暖磁端取样给 $b_0(\gamma)\to0$。故 $v|I_0|\ge[2\sup_{\gamma\in I_0}b_0(\gamma)]^{-1}\to\infty$，由逆易感率跨越 $3/v$ 立即得到。(7a) 中把热宽假为有界的充分条件在这条反设中已经被这个独立结果排除。对于 (6) 则仍可由真实谱宽支付。令 $w=\chi_0(\gamma)$、$d\mu_v=(v/15)dw/w^2$ 为 $[v/16,v]$ 上的概率，任一非负实测量 $f$ 都有 $v\int_I f\,d\gamma=\tfrac52 E_{\mu_v}[f/b_0(\beta(w))]$。因此 (6) 比较的是两端剩余磁响应及谱宽各自相对于同温近邻分离率的大小。一个随温度变小的热费本身还须在这个单位下结算。[邻端分离率与有号场的准确归一 (1)–(2)](magnetic-response-bond-range.md)

## 真半值场周围的低动量热量

令 $h\in[H/16,H/8]$。在一组长度至少 $c_0v$ 的 $w\in[v/4,v]$ 上，$\gamma=\beta(w)$ 满足 $\chi_{\gamma,h}\ge v/8$、$hv/4\le m_\gamma(h)\le hv$、$\partial_\gamma m_\gamma(h)\ge c_1 h\chi'_0(\gamma)$，三个估计对全部这些 $h$ 同时成立。确实 $m_{\beta(v)}(H)/H\ge v/2$，另一方面 $m_{\beta(v/4)}(H)/H\le v/4$。沿该场的割线导数对 $w$ 在 $[0,1]$ 内，且减小外场只会增加这导数，故可沿用倍程热宽的取温论证。[真实热率和场的整个固定区间 (2)](bulk-field-temperature-match.md)

若所有临界子列高斯，上面的原二点给 $a=v^{2/3+o(1)}$、$B_{\beta(v)}=v^{o(1)}$、$P_0\le v^{1/3+o(1)}$、$W_M\le C av$，而 $H=v^{-3/2+o(1)}$。下侧场幂由临界磁窗、上侧由 $H\le H_{1/2}$ 与 Aizenman–Fernández 的实场上盖得到。同一温度的热微分给 $\chi'_0(\gamma)\ge c v^2/B_{\beta(v)}$。在所选正份额温组，每个真实 $D_n$ 至多 $2mP_0$（$P_n\le P_0$），总和为 $\partial_\gamma m/3$。给一张非负的层表，若总量为 $V$、每层至多 $l$，其 $1+|n|$ 加权总量至少 $c V\max(1,V/l)$，把重层全部放在原点附近就给此下盖。于是
$$
 W_X\gtrsim \frac{h(\chi'_0)^2}{v P_0},\qquad
 W_M=a^{5/2+o(1)},\quad W_X=a^{7/4+o(1)},\quad
 k=a^{-3/4+o(1)},\quad W_E=a^{1+o(1)} .                            \tag{8}
$$
$W_M$ 的下盖来自 $4P_0W_M\ge\chi_{\gamma,h}^2$。$W_X$ 的上盖用 $2mW_M$，$W_E$ 的下盖用 $W_X^2/W_M$，上盖则由 (2)–(3)、$L,R\le m$ 及 $\mathcal J_\gamma\le a^{1+o(1)}$。这使宏观热磁混合的大小在实际半值场的固定子区间定幂。更具体地，$\sum_{a^{1-\epsilon}\le n\le a^{1+\epsilon}} D_n\gtrsim h\chi'_0(\gamma)$ 对任意固定 $\epsilon>0$ 成立。内段由 $D_n\le2mP_0$，外段由同温裸磁腿的轴向指数尾支付。正对数幂支若 $v\asymp u_a$，这个内截止可取 $c a/B_{\beta(v)}$，只花易感率热斜率允许的小固定份额。(8) 没有给 (6) 所需的谱宽或两端去均值后的实振幅。[真实暖长度与普通端点尾](thermal-aperture-length.md) · [零场热斜率与泡 (2)](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

## 两张实际墙号的温度信息

也可全部保持原图的均匀热微分，测两个实际平面间隔 $b\ge1$ 的整层自旋号。先取自由横截面 $N$ 站的无限长柱。其层状态为平稳 Markov 链，边界律是两头热力学极限所给的平衡律。以 $I_1,I_2(b)$ 为只报一层及报两层的温度 Fisher 信息，即对观测的对数概率求固定场的 $\gamma$ 导数后取平方期望。置
$$
 C_{b,N}^{\rm wall}=\frac{I_2(b)-I_1}{bN}
 =C_{\gamma,h,N}-\frac{E\operatorname{Var}_{\gamma,h}
       (E_{\rm slab}\mid\sigma_0,\sigma_b)}{bN}\ \ge0 .               \tag{9}
$$
$C_{\gamma,h,N}$ 是全柱每站热容。$E_{\rm slab}$ 计两面之间所有法向键、严格内层的切向键及两个端面切向键的各一半；条件律只需一枚厚 $b$ 的真膜和这两个给定的实际墙号。共享端面上确定的键不影响条件方差。确实按每 $b$ 层读一次时，每个转移的条件温度得分均值为零，不同转移的得分正交，每步的信息是 $I_2(b)-I_1$。给定全串报告，其间各膜条件独立，失去的信息恰为每膜的条件热方差。先在固定横截面的长柱保留两端的平衡权，首末边界得分和方差对每单位长度的贡献趋零，便得第二式。

在所报平面上读普通磁化和。每面每站的总方差，包括到其余所报平面的交叉项，至多 $P^0_0+v/b$；零场正转移给 $P^0_{jb}$ 随 $j$ 非增，有限柱的截断两点可由全格暖零场上盖。由温度得分 Cauchy–Schwarz，从有限横截面中心耗尽得到
$$
  (\partial_\gamma m_\gamma(h))^2
    \le [\,\chi_0(\gamma)+bP_0^0\,]\liminf_{N\to\infty} C_{b,N}^{\rm wall}.
                                                                        \tag{10}
$$
严格亚临界时磁热导的求和由 GHS 及暖零场可和磁腿控制，故横截面平均的磁化与导数都收敛。无需假定两墙信息单独有热力学极限。取 $bP_0^0\le C v$ 后在 $I_0$ 积分，真正的 $H$ 至多为 $C'v^{-1/2}\int_{I_0}\sqrt{\liminf C_{b,N}^{\rm wall}}\,d\gamma$；在正对数支及 $v\asymp u_a$ 可直接取 $b=a$。这给度量全部体热导时准确扣掉的项，(1)–(3) 则把单向热量在真镜面上的剩余费用具体化。

这同一分支的两面信息还须达到实际振幅。令 $\tau_0=v|I_0|$，在整段取相同的 $H$。积分 (10) 并再用一次 Cauchy–Schwarz，得
$$
 \frac{\tau_0^2}{J_a |I_0|}
     \int_{I_0}\liminf_{N\to\infty} C_{a,N}^{\rm wall}(\gamma,H)\,d\gamma
       \ \ge c_1 H^2 a^3 v\ \ge c_2/d_{C a}.                         \tag{10a}
$$
最后一项把终温在 $2H$ 的至少四分之一割线损失留进一枚 $Ca$ 临界宽窗，用暖四阶不超过该窗的临界四阶，并用 $v\asymp u_a$。这里减去的整膜内部条件热容与留下的信息来自同一温度和场；(10a) 只向所留下的两墙信息收费。

## 把温度漂移的终点推到真正减半

另有不需正对数幂的温程比较。令 $\ell(w)$ 为 $\beta(w)$ 处包住九成零场易感率的最小立方半径，$U_\ell(w)=\sqrt{\ell(w)^3u_{\ell(w)}}/w$。若全高斯，给定 $T>0$，对每个充分大的 $v$ 取 $x=T/U_\ell(v)$。以 $h_c$ 表临界逆等温线，存在
$$
 v<w_*\le16x/h_c(x/2),\qquad
 \frac{m_{\beta(4w_*)}(16x/w_*)}{(16x/w_*)\,4w_*}
               \le \frac9{20},\qquad
 64T\,\frac{U_\ell(4w_*)}{U_\ell(v)}
              \ge c\,d_{C\ell(4w_*)}^{-1/4}.                       \tag{11}
$$
两个端点都用九成的普通分位。剩余分支有 $\ell(v)=v^{2/3+o(1)}$，故 $U_\ell(v)=v^{1/2+o(1)}$、$x\to0$。用真实定磁化自由能置 $Y(r)=2I_{\beta(1/r)}(x)/x^2$，以 $\rho_\gamma(h)=2[\mathcal E_\gamma(h)-\mathcal E_\gamma(0)]/(h^2\chi'_0(\gamma))$ 表每站能量增量的热保留率（每站计三枚近邻键）。取常数 $s_0=16$。初温在 $s_0x/v$ 尚未减半，故 $Y(1/v)<s_0/v$，而 $Y(0)\ge h_c(x/2)/x>0$。从 $r=0$ 起，取 $Y(r)=s_0r$ 首次相交处 $r_*=1/w_*$。此前原逆场至少为 $s_0xr$，定磁化热恒等式给
$$
  \int_{w_*}^\infty \rho_{\beta(w)}(s_0x/w)\frac{dw}{w^2}
                   \le\frac1{s_0w_*}.                                \tag{11a}
$$
固定 $h=s_0x/w_*$。割线热导 $P_w(h)=\partial_w[m_{\beta(w)}(h)/h]$ 随场非增，且 $0\le P_w(h)\le\rho_{\beta(w)}(s_0x/w)\le1$ 于 $w\ge w_*$。在 $[w_*,Aw_*]$ 中固定 $P_w$ 的总量时，上述带权费用以右端满占的区间最小。积分 $w^{-2}$ 得 $\int_{w_*}^{Aw_*}P_w(h)dw\le w_*A^2/(s_0+A)$，于是所有 $A\ge1$ 的终割线比均至多 $1/A+A/(s_0+A)$。取 $A=4$ 即给 $9/20$；在这个终温使用真正半值场的暖四阶下盖，得 (11) 末式。只求一个可减半的终点时，可直接用 $w^\dagger=x/h_c(x/2)$ 的 GKS 比较。(11)–(11a) 在定磁化热流的**首次相交**同时保住处方场趋零的整段单键热积分和终温的真减半，因此两端都可使用九成分位。余下仍是原零场分位在实温区间内的增长。[定磁化热恒等式与原温段 (4)、(7a)–(7b)](bulk-field-temperature-match.md) · [九成分位的真半值下盖 (1)](warm-magnetic-field-scale.md)
