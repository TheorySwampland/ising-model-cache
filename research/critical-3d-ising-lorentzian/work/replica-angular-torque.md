# 两个原副本的角流、四倍力矩与同号四磁端

取零场临界最近邻 Ising 的两个独立副本 $\sigma,\tau$，置 $\phi=(\sigma+i\tau)/(1+i)$，$\Phi(f)=(M_\sigma(f)+iM_\tau(f))/(1+i)$。对实格点权记 $C(x,f)=E[\sigma_x M_\sigma(f)]$，$D(x;f_1,f_2,f_3)=-\kappa_4(\sigma_x,M_\sigma(f_1),M_\sigma(f_2),M_\sigma(f_3))$。各式直接使用原自旋和其原转移。普通同号四磁端恰是 $D/2$，在二点匹配的复 Gaussian 场上为零。[四态钟与原四点的相位规范](four-clock-directed-current.md)

## 一枚有向原键完全消去 Wick

对任意两点置 $j_{xy}=\sigma_x\tau_y-\tau_x\sigma_y=-j_{yx}$，当 $x,y$ 为邻居时它是原钟键的角流。给四个磁槽的表 $\mathbf f=(f_1,f_2,f_3,f_4)$，有
$$
 E\!\left[j_{xy}\prod_{i=1}^4\Phi(f_i)\right]
 =\frac i2\sum_{i=1}^4\big[
   D(x;\mathbf f_{\ne i})C(y,f_i)-D(y;\mathbf f_{\ne i})C(x,f_i)\big].
                                                                    \tag{1}
$$
确实，独立副本中只有一枚或三枚 $\tau$ 外磁端的展开项留下。这两种项的有符号差相等，$(1+i)^{-4}=-1/4$ 给出系数。在每个单副本四矩中减去三个 Wick 配对；其次序互换的两项因 $j_{xy}$ 的反对称性相消。因而六枚自旋的实际角流读数只需要同一个原模型的二、四矩，按规定次序展开的原转移关联也可同样计算，只须保留各个副本的插入次序。以下关于符号、几何衰减及望远镜的估计使用欧氏真实自旋。

令四个输入全取一枚非负非零 $F$，简记 $D_F(x)=D(x;F,F,F)$、$C_F(x)=C(x,F)>0$。由 (1)，只在真实最近邻边上读取，有
$$
 \frac{E[j_{xy}\Phi(F)^4]}{2 i C_F(x)C_F(y)}
                  =\frac{D_F(x)}{C_F(x)}-\frac{D_F(y)}{C_F(y)} .
                                                                    \tag{2}
$$
可以沿任何预定格路径求和，或向初窗分配质量 $A(x)C_F(x)/C(A,F)$、向终窗分配 $B(y)C_F(y)/C(B,F)$，再按预定路径发送这些质量。所得真实边流的加权和，恰为两窗比值 $D(A;F^3)/C(A,F)-D(B;F^3)/C(B,F)$。只要两窗可在外磁源支撑外相连，路径就可全选在这些外槽以外。权重使用原二点，可在有限自由图上固定后先作自由耗尽。

## 用两枚远移磁盘传出指定的四点缺口

先取分离的四个非负宏观磁端 $A,F_1,F_2,F_3$，按原方差归一。对 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$，同层固定磁盘也可取质量一先验乘 $q(R)^{-1/2}$。记 $d_R=D(A;F_1,F_2,F_3)\ge0$。再取一对固定分离磁端 $B,G$，整体横移 $T R$，$T$ 大于固定几何常数，写 $B_T,G_T$。设 $J(A,B_T)=M_\sigma(A)M_\tau(B_T)-M_\tau(A)M_\sigma(B_T)$。对每个固定 $\epsilon\in(0,p)$，有
$$
 \left|\frac2i E\!\left[J(A,B_T)\Phi(F_1)\Phi(F_2)\Phi(F_3)
                                      \Phi(G_T)\right]
                           -C(B,G)d_R\right|
                  \le C_\epsilon T^{-2p+2\epsilon}.                 \tag{3}
$$
两磁量的相对位置在 $B_T,G_T$ 的关联中没有改变，且 $C(B,G)$ 有严格正的下界。由 MMS、Potter 及实际二点规范，任一单跨两群磁腿至多 $C_\epsilon T^{-p+\epsilon}$。在 (1) 取 $x,y$ 各按 $A,B_T$ 抹平。留下 $i=4$ 中的 $D(A;F_1,F_2,F_3)C(B_T,G_T)$。其余七项都要付至少两条跨腿：对同一单副本负累积量用 $D(U,V,Z,W)\le2C(U,Z)C(V,W)$ 的最小配对上盖即可。所有源可在固定形状下沿主时间轴给任意不同的层，只须用同一时移群的欧氏二点。式 (3) 逐尺度成立，也适用于轴向变化的 $T$。

若某条子列的原分离四点有正常数下界，就可先取充分大而固定的 $T$，在同一无界子列得到一枚**固定不动、非零的同号磁源角流读数**。反过来，在一列全高斯原场上，固定 $T$ 和六个固定分离源时 (1) 的右侧趋零。若只使用已证的逆对数四盘下界，取 $T$ 为 $\log R$ 的一个固定充分大幂，(3) 给同阶的六区下界。[分离原磁盘的逆对数下界](annular-screening-binder.md)

这一判据也可只用最近邻原角流。将 $\prod\Phi(f_i)$ 用正磁源的四次幂极化，所需的源仅是 $f_1,\ldots,f_4$ 各子集之和，非空项均为非负。若 (3) 的角流大小为 $d>0$，有一项 $F$ 的同源角流至少为 $c d$。两端各自抹平后，$C(A,F)$ 与 $C(B_T,F)$ 均有统一上界，(2) 所给的端窗平均比值差因而至少为 $c d$。在两窗中可各取一个格点，使同号的原比值差达到此量。以格边长至多 $C R(1+T)$ 的路径在外磁源支撑外相连；可将固定磁源及两端的空间投影取互不相交的小圆盘，此时有固定比例绕行余量。即使某项极化只留下属于一群的源，整条路径上的 $C_F(z)\ge c_\epsilon\sqrt{q(R)}(1+T)^{-p-\epsilon}$，由 $F$ 中任一正质量子窗和 MMS 下盖得到。故在至少一枚真实近邻键上
$$
 \frac{R}{q(R)}\left|E[j_{xy}\Phi(F)^4]\right|
             \ge c_\epsilon d (1+T)^{-1-2p-2\epsilon}.              \tag{4}
$$
这里的键及外源子集可依尺度选择；(2) 的流平均则允许事先规定两窗间的路由，保留其原二点配重。当 (3) 只给逆对数下界时，(4) 仍是逆对数幂。常数级四盘缺口会给固定宏观波形或外窗之间的一份常数加权流。已有的衰减读数尚未做到这一点。

## 每个邻域的真实四倍角力矩

令 $S_x=\sum_{y\sim x}\sigma_y$、$U_x=\sum_{y\sim x}\tau_y$，单站出流为 $d_x=\sum_{y\sim x}j_{xy}$。上标 $\mathscr F_{x^c}$ 同时保留除 $x$ 外所有两副本自旋。原 Gibbs 条件磁化给
$$
 T_x=E[d_x\mid\mathscr F_{x^c}]
    =U_x\tanh(\beta_c S_x)-S_x\tanh(\beta_c U_x)
    =-b(S_x^2,U_x^2)\operatorname{Im}(S_x+iU_x)^4,               \tag{5}
$$
其中 $b$ 在全部容许的邻场值上有严格正的上下界。确实，置 $l(t)=\tanh(\beta_c\sqrt t)/\sqrt t$，$l(0)=\beta_c$；$b(s,t)=-(l(s)-l(t))/(4(s-t))$，相等时取导数。$l'<0$ 于 $[0,36]$，零处为 $-\beta_c^3/3$。这里的四倍角是两份**近邻磁场**的真实朝向，$|S+iU|$ 有有限格上界。与距 $x$ 有正余量的任何外源一起使用时，可以将 $T_x$ 换成 $d_x$。一份普通复 Gaussian 磁场的严格连续内部旋转并不要求这个特定的格上角流成为其 Noether 流。

两点 $x,y$ 格距大于二时，两份局部投影可相继撤去；设 $\Delta$ 为 $\sum_{\|e\|_1=1}(\tau_e-1)$，$r=x-y$。实际角力矩的两点为
$$
       E[T_x T_y]=E[d_xd_y]
              =2\big[G(r)\Delta^2G(r)-(\Delta G(r))^2\big].        \tag{6}
$$
理由为 $d_x=\sigma_x\Delta\tau_x-\tau_x\Delta\sigma_x$ 且两个副本独立。特别地，这个分离的四倍角响应只使用单副本二点。

若 $q(R)=R^{-p}\ell(R)$、$1<p<3/2$，则对 $u\ne0$ 在穿孔紧集上一致有
$$
 \frac{R^4}{q(R)^2} E[T_0 T_{[Ru]}]
        \ \longrightarrow\
          4p(p-1)(2p+1)|u|^{-2p-4}>0.                              \tag{7}
$$
按轴向二点归一的 Riesz 切向是 $|u|^{-p}$。原格的任意固定阶差在 $|u|\asymp1$ 时由 $C_k q(R)R^{-k}$ 上盖。可取一个大的坐标分量作时间，所有横差用原硬谱锥将其 Fourier 乘子上盖于同阶时间能量，长热段支付 $R^{-k}$，两端的反射平方范数各由 $G(cR)$ 支付。再以更高一阶差控制格差商的等度连续性，即可在 (6) 传递两阶及四阶差。连续核的 $\Delta |u|^{-p}=p(p-1)|u|^{-p-2}$，$\Delta^2 |u|^{-p}=p(p-1)(p+1)(p+2)|u|^{-p-4}$，代入得 (7)。[真实原转移的全动量硬谱锥](local-transfer-cone.md) · [Riesz 二点切向与抹平磁核](fused-mass-continuum.md)

还能只读真正原钟的扭转自由能。对有限格取两枚非负光滑的固定体角 $h,k$，其宏观支撑分离，在边 $xy$ 将 $2\beta_c\cos(\theta_x-\theta_y)$ 换为 $2\beta_c\cos(\theta_x-\theta_y+s(h_x-h_y)+t(k_x-k_y))$。这里 $h_x=h(x/R)$，$\phi_x=e^{i\theta_x}$。在 $s=t=0$，直接对有限配分和作混合微分。两场的梯度支撑分离，单键混合导数为零；一阶因子为 $\beta_c j_{xy}$（按所写取向）。格点分部求和两次后得到
$$
 \left.\partial_s\partial_t\log Z(s,t)\right|_{0}
       =\beta_c^2\sum_{x,y} h_x k_y\,E[T_x T_y].
$$
固定 $R$ 先耗尽原自由图，只涉及两处有限支持；继而 (7) 给
$$
 \lim_{R\to\infty}\frac{1}{R^2 q(R)^2}
       \left.\partial_s\partial_t\log Z(s,t)\right|_0
   =4\beta_c^2 p(p-1)(2p+1)
               \iint \frac{h(u)k(v)}{|u-v|^{2p+4}}\,du\,dv>0.       \tag{8}
$$
这是一项来自两个分离区域的绝对混合响应；同一均匀旋转产生的单区内部方差或接触项都没有进入 (8)。式 (8) 的未归一量为 $R^2q(R)^2$ 的量级，会随 $R$ 衰减。它量化了原时空角流的纵向份额，而 (1)–(4) 才按原四点判别高斯性。单靠朴素的四倍电荷维数 $2p<3$ 仍不足以给 (3) 的固定四盘响应以常数下界；需要控制局部力矩在四个普通远磁端上的投影。

## 固定实时间窗内的力矩谱

式 (7) 还在实际转移中识别一个标量正质量谱。写 $K_p=4p(p-1)(2p+1)$。在正欧氏时间 $s>0$ 及横向间距 $z$，极限核有
$$
 \frac{K_p}{(s^2+|z|^2)^{p+2}}
    =\int_0^\infty\frac{e^{-m\sqrt{s^2+|z|^2}}}
                           {4\pi\sqrt{s^2+|z|^2}}\,
                         \frac{4\pi K_p}{\Gamma(2p+3)}m^{2p+2}\,dm .
                                                                    \tag{9}
$$
对角接触不会改变任意 $s>0$ 的式子。质量平方 $m^2$ 的谱密度因而正比于 $(m^2)^{p+1/2}$。正谱直接由指数积分和原时间反射识别，不以原磁化场高斯为前提。

具体地，在某一层放置 $q(R)^{-1}\sum_{x\in\mathbb Z^2}f(x/R) T_{(0,x)}$。$f$ 为固定实光滑的横向紧支撑。$T_{(0,x)}$ 读本层和相邻两层。在有限截面以这三层的联合磁矩制作一枚真实转移插入：对外侧层状态 $s,u$，把相邻核 $P(s,t)P(t,u)$ 乘中间这份表后对 $t$ 积分，$P$ 为平稳层链的原正转移。表对两侧层互换不变，所得算符自伴；其对角真空均值为零。用 $P^{\lfloor bR\rfloor}$ 从两边缓冲，$b>0$ 是任一固定宏观时间。对两枚这样的插入，固定 $R$ 自由耗尽后，真空向量的笛卡尔实时间演化由同一生成元 $RH$ 给出。固定 $R$ 时也可用三层表的 OS 向量来定义这份交叉谱。

在非负的欧氏宏观间隔 $t$，缓冲后两算符的原热矩收敛到
$$
 \iint f(x)g(y)\,K_p[(2b+t)^2+|x-y|^2]^{-(p+2)}\,dx\,dy .
$$
两个额外格距的时间移位在 (7) 中消失，非整数宏观热时间可先取前后格点层，用对角正谱单调及极化夹住。$t=0$ 的总质量也收敛，且右端在 $0$ 连续，因此 Laplace 变换唯一性及正谱紧性给出缓冲谱的弱收敛，对实 $s$ 的 Fourier 值同样收敛。对应真实迟滞部是上述解析函数在 $t=is$ 的虚部。取 $f,g\ge0$ 在两枚固定分离盘上非零，并令 $I$ 为两个盘全体横距以上的紧正时窗。在 $s\in I$、再令 $b\downarrow0$ 时其极限为
$$
 -K_p\sin(\pi p)\iint
       \frac{f(x)g(y)}{(s^2-|x-y|^2)^{p+2}}\,dx\,dy>0 .            \tag{10}
$$
该收敛在 $I$ 上一致，故可预先选一枚充分小的**固定**缓冲 $b$，使同一严格类时窗的原力矩迟滞读数有尺度无关下界。此处测两枚真实邻域的四倍角力矩；它在分离处的谱强度已由 (6) 完全给出。普通四个同号线性磁端的剩余问题仍是 (1) 中的四点投影。

## 在固定非零角度直接施加两份真实磁场

取一个固定非负、非零光滑体形状 $f$，$f_x=f(x/R)$，$M_f=\sum_x f_x\sigma_x$，$V=E M_f^2\asymp R^6q(R)$。固定 $t>0$、$0<\lambda<1$，让两个真实副本分别受 $h f_x,\lambda h f_x$ 的外场，其中 $h=t/\sqrt V$。这等于在内部角度 $\arctan\lambda$ 施一枚有界宏观磁化源。选固定立方体 $Q$ 将 $f$ 全部支撑包在严格内部。记 $X=M_f/\sqrt V$、$m_X(s)=\partial_s\log E e^{sX}$ 以及 $c_* =E\operatorname{sech}^2(\beta_c S_0)>0$。则实际固定邻域的四倍角力矩满足
$$
 -\sum_{x\in RQ}E_{h f,\lambda h f} T_x
 = 6c_*\,t[m_X(\lambda t)-\lambda m_X(t)]
       +O_{f,Q,t}(\sqrt{q(R)}+R q(R)+R^{-1}).                        \tag{11}
$$
右边主项与同一枚原磁化的 Binder 缺口 $-\kappa_4(X)$ 上下可比，比较常数依赖 $t,\lambda$。因此在 $1<p<3/2$ 的正则分支，上述固定角度实验已在原定标上给出逆对数幂的真实力矩总和。正四盘下界可用同一宽体源的非负四点上盖传给其四次同槽，亦可直接取[多壳估计中的宽体缺口](annular-screening-binder.md)。转为固定角度只用了 Lee–Yang 正乘积及单站条件磁化。

确实，置 $m_z^{(s)}=E_{s h f}\sigma_z$、$\overline S_x^{(s)}=\sum_{z\sim x}m_z^{(s)}$，$s=1,\lambda$。单份真外场下有
$$
 B_s(x)=E_{s h f}[\tanh(\beta_cS_x+s h f_x)-\tanh(\beta_c S_x)]
       =s h f_x[c_*+O_{f,t}(h+\sqrt{q(R)})].
$$
GHS 给 $0\le m_z^{(s)}\le sh\sum_y f_yG(z,y)\le C_{f,t}\sqrt{q(R)}$，最后一步用体窗行和及 $q$ 的正则变化。原外场态与零场态的单调耦合使六邻局部表的期望差至多常数倍的最大磁化；再用 $\tanh$ 的有界二阶导数即得。因两副本保持独立，(5) 在这一次取样中给
$$
 E_{h f,\lambda h f}T_x
 =E_{h f,\lambda h f}d_x-\overline S_x^{(\lambda)}B_1(x)
                                  +\overline S_x^{(1)}B_\lambda(x).
$$
把 $f_x\overline S_x^{(s)}$ 在全支撑求和，与 $6\sum_x f_x m_x^{(s)}$ 只差 $O(R^{-1})\sum_{x\in RQ}m_x^{(s)}$，因为 $f$ 光滑且有固定边界余量。乘以 $h$ 后误差 $O(R^{-1})$，局部磁化近似的另一项花 $O(h+\sqrt{q(R)})$。

$d_x$ 在 $RQ$ 的和只读边界原角流。对每条向外的法向键 $x,x+e$，$|\nabla_e m_x^{(s)}|\le C_{Q,f,t}\sqrt{q(R)}/R$。可在源与这张边界面之间的固定宏观距离处切反射。在切口内积中，用点向量两格值之差与 $e^{shM_f}$ 配对；点向量的平方范数是深 $cR$ 处的二点二阶时间差，正转移给 $C q(R)/R^2$。指数的反射范数至多 $(Ee^{2shM_f})^{1/2}\le e^{t^2}$，分母 $Ee^{shM_f}\ge1$。立方格对称允许依所在面调换时间轴。于是逐键
$$
 |E j_{x,x+e}|=
 |m_x^{(1)}\nabla_e m_x^{(\lambda)}
                 -m_x^{(\lambda)}\nabla_e m_x^{(1)}|\le C q(R)/R .
$$
边界共 $O(R^2)$ 枚键，给 (11) 中的 $R q(R)$。这些预算在外盒足够大后传给无限自由态。与全局角度的对数配分函数导数相比，(11) 的左端只含真实窗口中的局部表。[原磁化的 Lee–Yang 正乘积](local-lee-yang-zero.md)

若 $iy_k$ 为 $X$ 的正虚轴零点（计重数），$2\sum_k y_k^{-2}=1$，$-\kappa_4(X)=12\sum_k y_k^{-4}$。因而
$$
 t[m_X(\lambda t)-\lambda m_X(t)]
     =2\lambda(1-\lambda^2)t^4
           \sum_k\frac{1}{(y_k^2+\lambda^2t^2)(y_k^2+t^2)}
                       \asymp_{t,\lambda} -\kappa_4(X).
$$
正则 $p>1$ 时 (11) 的三项误差都有固定负幂上界。若以磁化归一的整个子列高斯，(11) 允许这份固定角度总和趋零。

在两份**均匀**场 $h,\lambda h$ 中还可于一枚格点读到严格角向变化。令 $m(h)$ 为单副本均匀磁化。由平移不变性 $Ed_0=0$，又 $\overline S_0^{(s)}=6m(sh)$。临界态在 $h=0$ 连续及同一单调耦合给 $B_s(0)=s h[c_*+o(1)]$，故
$$
 \frac{E_{h,\lambda h}T_0}{h\,m(h)}
       =6c_*\left[\lambda-\frac{m(\lambda h)}{m(h)}\right]+o(1).
                                                                    \tag{12}
$$
取 $\alpha=p/(6-p)<1$，则
$$
       \limsup_{h\downarrow0}m(\lambda h)/m(h)\ge\lambda^\alpha .
$$
为证，以边长 $R$ 的一致正块作零场试验。取 $h^2\operatorname{Var}(M_{\rm block})\asymp1$，则自旋翻转及 $\cosh v\ge1+v^2/2$ 使 $\log E e^{hM_{\rm block}}\ge c$。在大盒中用同样的块平铺，FKG 使加正场的热力学压力差至少为 $c/R^3$；压力的凸性给 $m(h)\ge c/(h R^3)$。由 $V_R=R^{6-p+o(1)}$ 及相邻尺度的有界方差比，为所有充分小 $h$ 可取 $R=h^{-2/(6-p)+o(1)}$。所得 $m(h)\ge h^{\alpha+o(1)}$。若所给比值最终严格小于 $\lambda^\alpha$，沿 $h,\lambda h,\lambda^2h,\ldots$ 迭代即与此下界冲突。因 $\lambda^\alpha>\lambda$，(12) 沿一列小场有严格负的上界。这里全空间的常数级归一信号和 (11) 的有限体窗测量有不同的场分布；两者的匹配仍需原临界模型的尺度估计。

## 高斯假设所要求的远方场响应

任取 $h\downarrow0$，取整数 $R$ 使 $h\sqrt{V_R}\to t\in(0,\infty)$。对固定平滑正源有 $V_{R+1}/V_R\to1$，这由二点正则变化及 Riemann 和得到。对固定的 $M>2$，在 $Q_M$ 内取在大半个 $Q_M$ 上为一的平滑正形状 $0\le g_M\le1$。只在这片窗施 $h g_M(\cdot/R)$ 场。用 $X_R(f),X_R(g_M)$ 表示都除以 $\sqrt{V_R}$ 的原磁化。若所有磁化极限高斯，以 GHS 的一致指数矩控制固定的 $M,t$，得到
$$
 E_{h g_M}X_R(f)\ \longrightarrow\
                     t\,\operatorname{Cov}(\Phi(f),\Phi(g_M)).
$$
右端对充分大固定 $M$ 至少为 $c tM^{3-p}$。正场单调性将左边上盖于 $m(h)\sum_x f_x/\sqrt V\le C m(h)/\sqrt{q(R)}$。先取 $R\to\infty$，再增大固定常数 $M$，故高斯假设迫使 $m(h)/\sqrt{q(R)}\to\infty$。这项结论对选中 (12) 的小场子列亦成立。

因此，在 (12) 中 $m(\lambda h)/m(h)\ge(\lambda+\lambda^\alpha)/2$ 的场序列上，取上述 $R$，任一固定 $M\ge1$ 有
$$
 -\sum_{x\in R M Q}E_{h,\lambda h}T_x\ \longrightarrow\infty,
 \qquad
 \sum_{x\in R M Q}E_{h f_M,\lambda h f_M}T_x\ \longrightarrow0       \tag{13}
$$
于全高斯假设下。第二项的 $f_M$ 为任一固定平滑非负形状，紧含 $M Q$，可在核心区恒为一。其实际场标度 $h\sqrt{\operatorname{Var}M_{f_M}}$ 有有限极限，故 (11) 可用于同一 $R$；零源的读数也为零。第一项用平移不变性和 $R^3h\,m(h)\asymp m(h)/\sqrt{q(R)}$。式 (13) 以同一真实局部表区分任一固定宏观支撑和全空间施场，将差额定位到远方边界的磁影响。尚无原格界能把该响应压至常数以下。
