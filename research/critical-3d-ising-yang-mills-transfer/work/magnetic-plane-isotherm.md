# 仅在一张原格面施场时，磁化怎样传到体内

在精确临界的原三维自由态，仅给整张坐标面 $\Pi$ 施无量纲均匀正场 $t$，记距面 $j$ 的原站磁化为 $m_j(t)$，$m_0(t)$ 是面自身的磁化。先对有限面区、有限自由宿主取值，再由铁磁单调性耗尽。本文用两点量 $u_R=\sum_{Q_R}G$、$h_R=u_R/R^3$、$J_R=u_R^2/R^3$，并以 $d_R$ 记能覆盖下述固定几何的一枚三维正平台窗的方差归一负四阶。

## 尖格层的四阶怎样送回体窗

取 $\Pi$ 中半宽为 $c_0R$ 的格方片 $S_R$、$M=\sum_{x\in S_R}\sigma_x$，写 $n=|S_R|$、$V=\operatorname{Var}M$、$a_R=V/n$、$d_{\Pi,R}=-\kappa_4(M)/V^2$。其中 $c_0>0$ 固定且充分小。在 $H_R=u_R/R^{3/2}$ 的二幂创高纪录上有
$$
       n\asymp R^2,\qquad a_R\asymp R^2h_R,\qquad
       d_{\Pi,R}\le C d_R^{1/7}.                                      \tag{1}
$$
写 $G(v,w)$ 表磁源的协方差，$D=-\kappa_4$。$a_R$ 的估计来自[原平行层的行和 (1)](layer-contact-return.md#体磁量与平方磁量分别由哪个距离支付)。令 $f$ 为 $M/\sqrt V$ 的系数，$f_j$ 为法向平移 $j$ 步的同一源，则
$$
        \|f-f_j\|_G^2\le C(j/R)^{1/2}\qquad(1\le j\le R).             \tag{2}
$$
在 Fourier 积分中，$|\omega|\le1/R$ 的法向频率只付 $(j/R)^2$ 乘整份方差。在 $|\omega|\ge1/R$，全格方向壳上 $\widehat G(k,\omega)\le C u_{\max(1,\lfloor1/|\omega|\rfloor)}\le C H_R|\omega|^{-3/2}$，横频 $k$ 可任取，格频上界常数可吸收。于是法向差的这一积分至多 $C H_R\int_{1/R}^{\pi}\min(1,j^2\omega^2)\omega^{-3/2}d\omega\le C H_R\sqrt j$。横频的权积分为 $n/V=1/a_R$，得到 (2)。[实际磁谱的全方向壳比较](../../critical-3d-ising-lorentzian/work/invariant-thermal-two-pair.md#非正则尺度的逆核预算)

取 $f^{(w)}=w^{-1}\sum_{0\le j<w}f_j$。在非负源的线段 $v_s=(1-s)f+s f^{(w)}$ 上有 $\|v_s\|_G\le1$。末槽允许有号的三次投影界为 $|D(v_s,v_s,v_s,g)|\le \sqrt{3D(v_s^4)}\,\|v_s\|_G\|g\|_G$。沿线段积分 $\sqrt{D(v_s^4)}$ 的变化（可先在根号内加正数），得
$$
       \sqrt{d_{\Pi,R}}\le\sqrt{D((f^{(w)})^4)}+C(w/R)^{1/4}.
$$
将 $f^{(w)}$ 的各起始层在长度 $R$ 的区间平移求平均。四个固定层号至多来自 $w$ 个相同的起始层，$D$ 逐格非负。故此平均至多为覆盖体窗的未归一四阶乘 $1/(R w^3 V^2)$。体窗方差与 $R^2V$ 可比，遂有 $D((f^{(w)})^4)\le C(R/w)^3d_R$。取 $w$ 为 $R d_R^{2/7}$ 的整数近似得到 (1)；该量小于一时直接用 $w=1$ 的平移界，$f^{(1)}=f$。$d_R$ 在常数区间时调整常数即可。[三次投影的原磁四阶费用 (5)](irreducible-magnetic-response.md#局部得分可消去的部分与原图中的胞余量)

若所有大半径有 $q(r)\asymp r^{-3/2}\ell(r)$，$\ell$ 正且慢变，$a_R\asymp R^2h_R$ 遍及所有尺度。式 (2) 的右边可用 $C_\epsilon(j/R)^{1/2-\epsilon}$，由 Potter 界分壳。因此对每个 $\zeta>0$，在所有大半径有 $d_R\ge c_\zeta d_{\Pi,R}^{\,7+\zeta}$。双侧正对数幂 $\ell(r)=(\log(2+r))^\alpha$、$\alpha\ge0$ 时，较短尺度的 $\ell$ 一致受 $\ell(R)$ 上盖，(1) 的幂七本身对全部尺度成立。

## 一张薄磁面的等温线

在剩余的 $p_*=3/2$ 分支，对全部充分小的 $t>0$ 有
$$
                            m_0(t)=t^{3/5+o(1)} .                     \tag{3}
$$
上盖取以面心为中心的 $Q_L$，其中外壁全钉正，内面施同场。初始盒心均值至多 $L^{-3/4+o(1)}$。沿内面增加 $t$，Ding–Song–Sun 的截断协方差上盖使增量至多 $t\sum_{x\in\Pi\cap Q_L}G(0,x)\le t L^{1/2+o(1)}$。原模型外来的任意边界由全正壁上盖。取 $L=\lfloor t^{-4/5}\rfloor$。反向只给 $S_L$ 施场，面上的齐次 $m_0(t)$ 至少是片磁化均值除以片面积。标量 Lee–Yang 实场下盖给
$$
 m_0(t)\ge \frac{t (V_L^\Pi/|S_L|)}
                  {1+t^2 V_L^\Pi d_{\Pi,L}/6},\qquad d_{\Pi,L}\le2 .
$$
此处仅需 $q(r)=r^{-3/2+o(1)}$，它给 $V_L^\Pi=L^{5/2+o(1)}$。按首次越过一的 $t^2 V_L^\Pi$ 选二幂 $L$；盒求和的固定倍率上盖保证越界值有界（将大方片分为有限小方片用磁 Cauchy–Schwarz 即可）。故 $L=t^{-4/5+o(1)}$ 并得到 (3) 的另一侧。在任一列有固定幂次偏离的真实原面场，因而能排除全部磁化切向高斯。[原正边界磁化上盖](boundary-marginal.md) · [实场的一窗及混合下盖](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md) · [任意背景场协方差比较](https://arxiv.org/abs/2107.09243)

## 在外场以外的一站取信号

在 (1) 的纪录，于 $0\le j\le c_0 R$ 取与 $S_R$ 同形的平移片 $S'_R$。缩小 $c_0$ 后，两窗协方差至少为 $cV$，由创高半壳的 $q(\lfloor R/2\rfloor)\ge ch_R$ 与 MMS 得到。在上面的双侧慢变包络上也适用于所有半径。对所有 $t>0$ 有
$$
              m_j(t)\ \ge\
        \frac{c\,t a_R}{1+C t^2 V d_{\Pi,R}} .                        \tag{4}
$$
在 $S_R$ 施局部场，求 $S'_R$ 的磁化再除 $n$。混合 Lee–Yang 下盖的分母含 $t^2D(M',M,M,M)/(6G(M',M))$。原负四阶的正槽 Hölder 及平移将分子中的四阶至多估为 $D(M^4)$。扩展至整面只会增大磁化。这给 (4)，面源以外的被测站始终无场。[四槽 Hölder (3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md)

还可在指定的 $j$ 上按真割线选 $t=t_{R,j}$，令 $m_j(t)/t=\eta a_R$，其中固定 $\eta>0$ 小于 (4) 分子中的常数的一半。对每个固定 $j$，$m_j(t)$ 由 GHS 非减凹、在 $t>0$ 连续。其零处值由批量施均匀体场的磁化在临界连续而为零，原点割线无穷大：先取任一有限面源的导数，再将面扩展，$\sum_{x\in\Pi}G(je_3,x)=\infty$。在无穷远割线至多 $1/t$，所以这种正场确实存在。在纪录上记 $K_{\Pi,j}(t)=m_j(t)^5/t^3$，则
$$
     d_R\ \ge\ c\,\left[\frac{J_R^2}{K_{\Pi,j}(t_{R,j})}\right]^7 .  \tag{5}
$$
因为 (4) 给 $d_{\Pi,R}\ge c/(t^2V)$，而 $a_R^4/n\asymp J_R^2$，$K_{\Pi,j}(t)=\eta^5 t^2 a_R^5$ 于该场恰好成立。正则慢变的全尺度版本可取 $7+\zeta$，正对数幂时可取七。这项判据可用一张弱正面和一个离它固定宏距的原自旋来读。

在双侧慢变平方边际，全高斯还迫使在仅由原两点指定的 $t_R=(V_R^\Pi)^{-1/2}$ 上有
$$
              \inf_{0\le j\le c_0 R}\frac{m_j(t_R)}{\sqrt{h_R}}
                           \longrightarrow\infty .                    \tag{6}
$$
为证，对每个先固定的大整数 $T$，把 (4) 用在横宽 $TR$ 的方片及原来的同一真实场 $t_R$。$t_R^2V_{TR}^\Pi$ 对固定 $T$ 有界，(1) 的全尺度版给 $d_{\Pi,TR}\to0$。而 $t_R a_{TR}/\sqrt{h_R}\asymp a_{TR}/a_R$ 的下极限至少 $cT^{1/2}$，常数与 $T$ 无关，因为 $\ell(TR)/\ell(R)\to1$。再令 $T\to\infty$ 得证。因此在距面 $\lfloor c_0 R\rfloor$ 处只要真实磁化沿一列至多 $C\sqrt{h_R}$，就有原三维非高斯子列。在 $\ell(r)=(\log(2+r))^\alpha$、$\alpha>0$ 的分支，(6) 在 $j=0$ 还要求
$$
       \frac{m_0(t)}{t^{3/5}[\log(1/t)]^{4\alpha/5}}
                    \longrightarrow\infty\qquad(t\downarrow0).       \tag{7}
$$
这里所有小场都可用相邻二幂的 $t_R$ 夹住，$m_0$ 单调且标度单位在固定倍径内可比。式 (3) 的纯幂仍容许 (7)；尚无原模型估计给出 (5) 或 (6) 所需的反向幅度。
