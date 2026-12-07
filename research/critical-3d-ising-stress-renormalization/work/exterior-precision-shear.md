# 全空间剪切得分与逆协方差的空间尾

取一条[实际磁子列](../input/foundation.md)，其白接触 $c>0$，正则二点 $K\ne0$ 局部平方可积。$h$ 为非零光滑紧支无散度位移。记 $C=cI+K$ 为全空间协方差，$P=C^{-1}$，$D=[h\cdot\nabla,K]$。由[全空间两磁白创新构造](innovation-translation-force.md)，$D$ 是 Hilbert–Schmidt 核，一份普通全空间变量即可实现所有两磁剪切响应。这里算出原磁律为高斯时的全阶似然导数，并证明它在任意有限观测区之外都留有严格正的信息。一般实际非高斯切线同样给一个可用原四磁数据检验的方程。

## 正的屏蔽核

以 $s=|\xi|^2$，$k(s)=\int(s+m^2)^{-1}\rho(dm)$。$k(s)$ 可在零发散，$C$ 在普通 $L^2$ 上可无界；$P$ 的乘子 $p(s)=1/(c+k(s))$ 则有界。$c+k$ 为 Stieltjes 函数，其倒数为完全 Bernstein 函数。在 $p(s)=a+bs+\int s/(s+t)\,\mu(dt)$ 中由 $p(+\infty)=1/c$ 得 $b=0$ 且 $\mu$ 有限。因此
$$
  P=c^{-1}I-J,\qquad
  J(r)=\frac1{4\pi r}\int_{(0,\infty)}e^{-\sqrt t r}\,\nu(dt),\qquad
  \nu(dt)=t\mu(dt),\quad \int\nu(dt)/t\le c^{-1}.                     \tag{1}
$$
这里 $\mu$ 支撑于开正半轴。$K\ne0$ 使 $p$ 非常值，故 $J>0,J'<0$ 于每个正距离，且 $J\in L^1(\mathbb R^3)$。乘子恒等式给 $cJ+K*J=K/c$；正核的卷积可先用非负测试和 Yukawa 表示，或在热核截断下取极限。因此 $J\le K/c^2$，亦局部平方可积。所用表征见 [Schilling–Song–Vondraček, Bernstein Functions, Thms. 6.2, 7.3](https://doi.org/10.1515/9783110269338)。

对于紧支光滑测试，由 $P C=I$ 和 $h$ 无散度，
$$
            P D P=P(h\cdot\nabla)-(h\cdot\nabla)P
              =[h\cdot\nabla,J]=H_h,\qquad
 H_h(x,z)=(h(x)-h(z))\cdot\nabla J(x-z).                               \tag{2}
$$
可直接对双边用 $P$ 的紧频谱近似，或对 $P f=c^{-1}f-J*f$ 分部积分；最后一式有与 $D$ 相同的局部平方可积界，远端由 $r|J'(r)|\le C J(r/2)$ 控制。将 $C$ 的非有界性作为协方差二次型处理，各等式也可先在避开零频的稠密 Fourier 测试上验证。

## 高斯原磁律的全阶响应

本节额外假设此条实际磁律高斯。以 $Z$ 为用 $C^{-1/2}$ 白化的全空间单位等距高斯过程，即 $X(f)=Z(C^{1/2}f)$。由 $C\ge cI$，$C^{1/2}$ 在磁测试完备化与普通 $L^2$ 之间给酉等距；Schwartz 测试在加权 Fourier 二次型范数稠密。令 $U_t$ 为保体积标量流相应的拉回，$C_t=U_t C U_t^*$。两磁导核的 Hilbert–Schmidt 性以及 $U_t$ 强连续给
$$
 C_t-C=\int_0^t U_s D U_s^* ds,\quad
 A_t=C^{-1/2}(C_t-C)C^{-1/2}=tA+o_{\rm HS}(t),\quad A=C^{-1/2}DC^{-1/2}.
$$
第一式先在光滑磁窗上微分，再以 Hilbert–Schmidt 核识别右边。各有限 $t$ 的 $I+A_t$ 为正可逆：它是恒等加紧算子，且其二次型至少为 $c\|C^{-1/2}u\|^2$，没有零本征向量。于是全空间磁律在有限流下等价，且对零附近每个固定有限 $q>1$，似然比在原律 $L^q$ 强可微，导数为
$$
             S_h=\tfrac12 I_2^Z(A)=\tfrac12 :X\otimes X:(H_h),\qquad
             \mathbb E S_h^2=\tfrac12\|A\|_{\rm HS}^2 .                 \tag{3}
$$
右侧磁正规序核的范数取 $C\otimes C$，系数由 (2) 识别。为验证似然，把 $A_t$ 对角化，本征值记 $a_j$。在有限坐标上对数似然是
$\tfrac12 I_2^Z(A_t(I+A_t)^{-1})+\tfrac12\sum_j[a_j/(1+a_j)-\log(1+a_j)]$。尾和绝对收敛；无限积通过尾部在二范数收敛的归一密度及有限头部得到，反向同样成立。小 $t$ 时确定项为 $O(\|A_t\|_{\rm HS}^2)$，二阶核为 $tA+o_{\rm HS}(t)$。单位二阶高斯积分的 $L^n$ 范数至多 $Cn$ 倍其二范数，故对每个指定 $q$ 可将指数函数的二次以上余项在 $L^q$ 估为 $O_q(\|A_t\|_{\rm HS}^2)$，即得 (3)。对实际格点的实现可先用有限个有界磁窗的函数在磁概率 $L^q$ 逼近，再沿原格磁矩子列取极限。

## 有限观测区必然遗漏什么

令 $B$ 为任意有界开区，包含 $h$ 的支撑。取实光滑紧支 $f,g$，$f$ 在 $h(x_0)\ne0$ 的点附近，$g$ 在 $B$ 外的一只远球中。用 $U=X(P f),V=X(P g)$ 测量。有 $\mathbb E VX(\eta)=\langle g,\eta\rangle=0$ 对所有支于 $B$ 的 $\eta$ 成立。高斯性于是使 $V$ 独立于整个盒内磁域 $\mathcal F_B$，且
$$
     \mathbb E[UV-\mathbb E UV\mid\mathcal F_B]=0,qquad
     \mathbb E[S_h(UV-\mathbb E UV)]=\langle f,H_h g\rangle .            \tag{4}
$$
第一式来自将 $U,V$ 各自正交分解到盒内线性高斯空间及其补。取正 $f,g$，令远球方向与 $h(x_0)$ 配向；(1)–(2) 保证被积函数严格同号。由 (4)，任何在 $B$ 中由极限磁场可测、有普通 $L^q$ 矩（$q>1$）的变量，都不能给这次固定 $h$ 的所有两磁 Ward 响应。这甚至适用于 $B$ 远大于应变的支撑。测试 $P f,P g$ 虽有尾，由 (1) 它们是光滑 $L^1\cap L^\infty$ 函数，可截断并平滑，用 $K$ 近处可积、远处有界得到绝对值尾的协方差范数趋零。实际磁矩的 Wick 界与 $D$ 的 Hilbert–Schmidt 连续性使 (4) 由通常的光滑紧支磁窗任意逼近。因此普通 Ward 测试已能查出遗漏。条件均值 $\mathbb E[S_h\mid\mathcal F_B]$ 正是盒内边际似然导数；它与全空间导数之差的平方范数是增加盒外观测所得的 Fisher 信息。广义自由切线上已有[原格的局部混合应力](spectral-contact.md)，这里的限制针对普通概率变量及极限磁场的可测性。

对一般非高斯磁切线，保留 (1)、(2) 和相同的测试。若盒内原磁双线性候选 $Q(H)=:X\otimes X:(H)$ 能给全空间两磁 Ward，则它必须满足
$$
 \int_{B^2}H(x,y)\,\kappa_4\big(X(x),X(y),X(P f),X(P g)\big)\,dxdy
                      =\langle f,H_h g\rangle .                        \tag{5}
$$
这里 $g$ 仍支于 $B$ 外，$H$ 可先取光滑积测试。$V$ 和盒内任何一根磁腿的两点收缩都为零，断开真空的项已扣，因而 (5) 左边只有真实四累积量。对一般 $H\in L^2_{\rm sym}(B^2)$ 用[原四磁矩算子上界](local-magnetic-observable.md)扩张。等式右边由原二点确定且可用前述窗取严格符号；它给出一项不可由局部高斯收缩支付的实际响应，并未假设非高斯切线的 $U,V$ 独立。

## 读取更远磁源的代价

以下仍取高斯律，记 $B_R$ 为同心球并令
$E_R=\|S_h-\mathbb E[S_h\mid\mathcal F_{B_R}]\|_2^2$。两端的量均按全空间同一原磁概率计算。若 $K=A G_m$、$A>0,m>0$，由 (1)
$$
       J=(A/c^2)G_\mu,\qquad \mu=\sqrt{m^2+A/c},\qquad
       E_R\asymp_h e^{-2\mu R}.                                        \tag{6}
$$
确实二阶磁核的范数在此介于 $c\|H\|_2$ 与 $(c+A/m^2)\|H\|_2$ 之间；盒内二阶投影对应支于 $B_R^2$ 的闭核空间。与其距离上下均由截去 $H_h$ 在该集合外的 $L^2$ 尾控制。$x$ 在 $h$ 支撑内，$z$ 在大球外，正锥下界和全角上界给 $\int_R^\infty r^2 |G_\mu'(r)|^2dr\asymp e^{-2\mu R}$。该单质量分支的高斯性已由[谱刚性](spectral-rigidity.md)从实际二点推出。

若 $K(r)=a r^{-p_0}$、$1<p_0<3/2$，仍假设该实际切线高斯。写 $\gamma=(3-p_0)/2\in(3/4,1)$、$k(s)=a_0 s^{-\gamma}$。则
$$
                             E_R\asymp_h R^{-5-2\gamma}=R^{p_0-8}.        \tag{7}
$$
由 $\widehat J=a_0/[c(a_0+cs^\gamma)]$ 的 Stieltjes 边值，(1) 中 $\nu$ 的密度为
$a_0 t^\gamma\sin(\pi\gamma)/(\pi|a_0+c t^\gamma e^{i\pi\gamma}|^2)$，在零处与 $t^\gamma$ 成正比。换元 $u=r\sqrt t$ 给 $J(r)\asymp r^{-(3+2\gamma)}$ 及 $-J'(r)\asymp r^{-\beta}$，$\beta=4+2\gamma$。上界取支于 $B_R^2$ 的截断磁核作候选。余核由常数乘 $\mathbf1_{B_0}(x)w_R(z)$ 及其转置支配，$B_0$ 是固定内盒，$w_R=\mathbf1_{|z|>R}|z|^{-\beta}$。$C$ 为正测度核，缩放给 $\|w_R\|_C^2=O(R^{3-2\beta}+R^{6-2\beta-p_0})$；双积分常数有限，由 $\beta>3$、近对角的 $p_0<3$ 得到。因此 $E_R=O(R^{-5-2\gamma})$。

下界在 (4) 中固定内窗 $f$，在配向锥中取远环窗 $g_R(z)=g(z/R)$，$g$ 非负且固定支于 $2<|z|<3$。由 (2) 其响应绝对值至少 $c_hR^{3-\beta}$，而
$\mathbb E X(Pg_R)^2=\langle g_R,Pg_R\rangle\le C R^{3-2\gamma}$，因为 $p(s)\le s^\gamma/a_0$。中心化 $UV$ 的方差由高斯收缩至多 $2\mathbb E U^2\mathbb E V^2$。用 (4) 对盒外遗漏作 Schwarz，即得 $E_R\ge c R^{3-2\beta+2\gamma}=c R^{-5-2\gamma}$。这些衰减率是对原磁全部观测定义的实际平方误差；未把局部混合应力的同点方差假定为有限。
