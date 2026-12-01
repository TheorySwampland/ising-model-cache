# 一张真实切片能分辨多少个模四相同的整数荷

取两个独立的原临界 Ising 副本，$\phi=(\sigma+i\tau)/(1+i)$。在真实四态字符转移中令 $a_m=S_f^m\Omega$，其中 $f\ge0$ 是同一切片上的有限磁窗，$m\ge0$。真空及 $a_m$ 在字符基逐项非负，$a_m$ 的总字符荷是 $m\bmod4$。两端插入互为时间反射，相隔 $2N$ 步。写 $\gamma=G_{2N}(f,f)>0$、$\delta=-\kappa_4(X_f^4)/2$，$X_f=\sum_x f_x\sigma_x$。当 $\delta/\gamma^2$ 小，在同一模四部门内，一张真实中间切片可同时分辨所有 $m\ll\gamma/\sqrt\delta$。取一个充分小但固定的 $s>0$，当 $m\sim s\gamma/\sqrt\delta$ 时，相差四的两枚整数荷已有固定的最低判别误差。主系数只取自磁窗自身的 Lee–Yang 四点，见 (4)。[原非负字符切片、真实近邻转移及二态桥](angular-charge-transfer.md)

## 全塔的原磁生成函数

记 $Z_f=\sum f_x\phi_x$，$b=(1-i)/2$。单副本 $X_f$ 的正 Lee–Yang 零点高度为 $y_j$。即使磁源格权不公度，有限支撑上的偶指数母函数亦有成对零点乘积。独立副本给
$$
 E e^{tZ_f}=E e^{btX_f}\,E e^{ibtX_f}
       =\prod_j\left(1+\frac{t^4}{4y_j^4}\right),\qquad
 E Z_f^{4k}=(4k)!\,e_k\big((4y_j^4)^{-1}:j\ge1\big).           \tag{1}
$$
其中 $e_k$ 为基本对称函数，$\sum_j(4y_j^4)^{-1}=\delta/24$。已有的同号多磁端换源也把 (1) 识别为全体带源分量各含四倍数枚标签的真实质量。同阶向量与真空的热内积在任一时间都是 (1)。[原两电流的同号荷及磁零点](complex-source-current-partition.md#在每个实际分量上求磁源的两种颜色)

零热间隔还可直接读整数差的整份分布。两端都用一枚非负向量 $e^{tS_f}\Omega$，按指数展开取两个实际插入数 $M_-,M_+$。令 $Q=(M_+-M_-)/4\in\mathbb Z$。以 $e^{\pm iu/4}$ 在两端计数，合并同层原自旋后，两个独立母函数的参数为 $t(\cos(u/4)\pm\sin(u/4))$。除以未加相位的质量得
$$
 E e^{iuQ}=\prod_j\left[1-
     \left(\frac{t^2}{y_j^2+t^2}\right)^2\sin^2(u/2)\right].      \tag{2}
$$
即 $Q$ 的律为独立对称整数步之和，每步取 $+1,-1$ 的概率各为所示平方的四分之一，其余取零。式 (2) 用的是原正桥的插入数，零点参数用来计算这份律。[原磁化的 Lee–Yang 乘积](local-lee-yang-zero.md)

## 保留 Gaussian 配对后的逐行估计

定义 $v_m=T^Na_m/\sqrt{m!\gamma^m}$，$H_{mn}=\langle v_m,v_n\rangle$。令 $Z_-,Z_+$ 表两端的时移磁化。双变量母函数为 $\mathcal Z(u,v)=E e^{u\overline Z_-+v Z_+}$。由于两个副本独立，其对数二次项恰为 $\gamma uv$，其余记为 $L(u,v)$。对幂级数置 $\|A\|_r=\sum_{a,b}|[u^av^b]A|r^{a+b}$。令 $X_F=X_{f,-}+X_{f,+}$、$\Delta=-\kappa_4(X_F^4)/2\le16\delta$，最后一步用真实四槽 Hölder 及时间平移。零场有符号 Ursell 在给定偶次数逐格同号，标签可重合。因此 $L$ 中总次数 $2j$ 的绝对系数范数至多 $2(r/\sqrt2)^{2j}|\kappa_{2j}(X_F^{2j})|/(2j)!$。原 $F$ 的 Lee–Yang 零点 $y_{j,F}$ 给 $|\kappa_{2l}(X_F^{2l})|/(2l)!=l^{-1}\sum_j y_{j,F}^{-2l}\le l^{-1}(\Delta/6)^{l/2}$，$l\ge2$。设 $x=C\sqrt\delta\,r^2<1/2$，则 $\|L\|_r\le Cx^2$ 且 $\|e^L-1-L_4\|_r\le Cx^3$，$L_4$ 是四次项。[有符号 Ursell 的逐标记符号及原始定理勘误](vacuum-magnetic-angle.md) · [四槽 Hölder 与宽源零点预算](fractional-retarded-defect.md)

关键是精确保留 $\mathcal Z=e^{\gamma uv}e^L$ 中的二次项。一个修正项 $u^av^b$ 乘 $e^{\gamma uv}$ 后，按 $H$ 的归一仅在 $m-a=n-b=k\ge0$ 这一条对角线上有值。该值为 $\sqrt{(k+a)!(k+b)!}/(k!\gamma^{(a+b)/2})$，在 $m,n\le K$ 时至多 $(K/\gamma)^{(a+b)/2}$。每一行只付一次。因此当 $\sqrt\delta K/\gamma\le c_0$ 时，有与格距、热长度均无关的界
$$
  \max_{0\le m\le K}\sum_{0\le n\le K}|H_{mn}-{\bf1}_{m=n}|
               \le C\,\delta K^2/\gamma^2=: \eta .                 \tag{3}
$$
对 $(m,m+4)$，四次项只可能取 $v^4 EZ_+^4/24=\delta v^4/24$。对余项用 $r^2=(m+4)/\gamma$，得到
$$
 \boxed{\ H_{m,m+4}=
 \frac{\sqrt{(m+1)(m+2)(m+3)(m+4)}}{24\gamma^2}\,\delta
     +O\!\left(\left[\frac{\sqrt\delta(m+4)}{\gamma}\right]^3\right).\ }\tag{4}
$$
在 $m\sim s\gamma/\sqrt\delta$、$\sqrt\delta/\gamma\to0$ 时，主项趋于 $s^2/24$。充分小的固定 $s$ 使余项小于主项的一半。于是两枚物理切片概率 $v_m^2/H_{mm}$、$v_{m+4}^2/H_{m+4,m+4}$ 的 Hellinger 亲和度至少为 $c s^2$，等先验的最优误判率至少为 $c' s^4$。这项消失与出现的量级在 (3)、(4) 两侧相合。

同一真实热转移还可单独读取**跨两个端层的原四点**。令 $U_N=-\kappa_4(X_-,X_-,X_+,X_+)/2$，逐槽 Hölder 给 $0\le U_N\le\delta$。由两个独立副本，四次对数项的完整表达为 $L_4=\delta(u^4+v^4)/24-U_Nu^2v^2/4$。它在同荷 Gram 只留中间项。因此
$$
 H_{mm}=1-\frac{m(m-1)}{4\gamma^2}U_N
                 +O\big((m\sqrt\delta/\gamma)^3\big),\qquad
 \frac{1-H_{mm}}{6H_{m,m+4}}=\frac{U_N}{\delta}+o(1)              \tag{4a}
$$
后式取 $m\to\infty$ 且 $m\sqrt\delta/\gamma\to0$。前一读数是原同荷磁态的热返回相对于 Gaussian 配对的亏损，分母是同一制备中两种不同整数荷的正内积。用 (4) 的绝对余项消去已知因子，所得误差为 $O(1/m+m\sqrt\delta/\gamma)$。固定 $m=2$ 的前式实际上无高阶余项，因为两个实际双磁端共只有四个标签。

## 同一物理部门的整数判别与近守恒模式

固定任一总荷余类，令 $I\subset[0,K]$ 为这一余类中的整数，$d=|I|$。在中间字符配置 $q$，只读一次 $D(q)=\arg\max_{m\in I}v_m(q)$，平局依预定顺序。对每枚真实制备 $v_m^2/H_{mm}$，在误判处 $v_m^2\le v_m v_{D(q)}$。若 (3) 的 $\eta<1/4$，每个标签的误判率都至多 $\eta/(1-\eta)$。特别可令 $K=\lfloor(\gamma/\sqrt\delta)^{1-\epsilon}\rfloor$，$0<\epsilon<1$ 固定，取得增长多个整数的同时可靠判别。中间切片对均匀先验整数的互信息至少为 $(1-C\eta)\log d-\log2$。这里所有标签有完全相同的总荷模四。

用同一非负向量 $s=\sum_{m\in I}a_m/\sqrt{m!\gamma^m}$ 制备桥的两端，在端点依各项正权取标签 $M_-,M_+$。两端标签的真实联合律为 $H_{mn}/\sum_{i,j\in I}H_{ij}$，所以各自边际 $\pi_m\asymp1/d$，两端标签不同的概率至多 $C\eta$。在任一内部切口写 $p_m(q)=P(M_-=m\mid q)$。给定该切口，前后端独立，故用 $p_m$ 最大项猜初端的错误率至多 $P(M_-\ne M_+)$。从 $1-\sum p_m^2\le2(1-\max p_m)$ 得
$$
 \operatorname{diag}\pi-E[pp^{\mathsf T}]\succeq0,\qquad
             \operatorname{tr}(\operatorname{diag}\pi-E[pp^{\mathsf T}])
                             \le C\eta .                             \tag{5}
$$
对每个初端指示用原转移桥的反向鞅恒等式，再对 $m$ 求和。由 (5)，全部空间作用段的逐键平方损失和至多 $C\eta$。在任一含固定比例热层的时间区间，可取同一完整空间段及其 $r\in[1/4,3/4]$，使该切口边际 $\mu$ 的横键形式 $\mathcal E(g)=\sum_{q,e,\pm}\beta_e\mu(q)|g(q\pm v_e)-g(q)|^2$ 满足 $\sum_{m\in I}\mathcal E(p_m)\le C_\beta\eta/N$。这是原逐键鞅等式，段内正核前后权的平移比界对任何非负制备均成立。[真实全部横键的平方形式](angular-charge-transfer.md#在同一中间状态同时看整张切片)

式 (5) 表明在一个余维至多 $C\eta d$ 的系数子空间上，$\|\sum_m b_m p_m\|_{L^2(\mu)}^2\ge c\sum_m b_m^2/d$。系数空间的能量矩阵是正半定，迹至多 $C_\beta\eta/N$，其特征值超过 $4C_\beta\eta/(dN)$ 的方向至多 $d/4$ 个。两子空间相交，得到至少 $cd-1$ 个非常数方向，在它们的整个张成空间上有
$$
        \mathcal E(g)\le C_\beta\frac{\delta K^2}{\gamma^2N}
                                  \|g\|_{L^2(\mu)}^2 .              \tag{6}
$$
这些方向共用同一切口、同一份真实桥边际、同一个固定模四部门。若在这一族桥上能给 $O(1/N)$ 以下的非常数横键本征值个数一个尺度统一上界，(6) 即会转成固定四点下界。桥随 $K$ 及 $f$ 改变，有限切片的不可约性没有给出这一计数。

## 原 Hamiltonian 在相邻荷上的热谱

令 $V_0=G_0(f,f)$，先用零时规范 $b_m=a_m/\sqrt{m!V_0^m}$，只取一个固定模四余类 $I$。这些向量的普通 Gram 矩阵夹在 $(1\pm\eta)I_d$ 之间，因 (3) 也适用于零层距且 $V_0\ge\gamma$。热 $2N$ 的 Gram 矩阵为 $A H A$，其中 $A_{mm}=(\gamma/V_0)^{m/2}$。故原 $T^{2N}$ 在它们张成空间上的压缩，其按降序的 Ritz 值分别落在 $(\gamma/V_0)^m(1\pm C\eta)$，指数 $m$ 取 $I$ 的递增次序。这是两套 Gram 的广义 Rayleigh 商及 min–max。相应地，原 Hamiltonian 的同模四部门在 $[0,(K\log(V_0/\gamma)+C\eta)/(2N)]$ 内具有至少 $d$ 个态，先在有限横截面解释秩。

还可把增长荷的谱放在更窄的能带。设 $N/R$ 有固定正下界、$V_0\le C$、$\gamma\ge c>0$。以 $RH$ 记两副本的原宏观尺度 Hamiltonian。用 $v_1$ 的归一谱测度计算均值 $e_R$、方差 $s_R^2$，热缓冲给各阶矩一致有界。若 $m=m_R\to\infty$、$m\sqrt\delta\to0$、$\sqrt m/R\to0$，在 $s_R^2\to s^2$ 的任一子列，$v_m/\|v_m\|$ 的真实原谱满足
$$
                    \frac{RH-m e_R}{\sqrt m}\ \Longrightarrow\ N(0,s^2).
                                                                        \tag{6a}
$$
取整数附加热间隔 $l$ 使 $h_R=l\sqrt m/R\to h$，可正可负。$\gamma_{2N+l}=G_{2N+l}(f,f)$ 仍有共同正下界，这是单荷热谱的一致指数矩及 $l/R\to0$。由 (3) 对角式，左边在 $-h_R$ 的矩母函数，等于
$$
  \left[E_{v_1}\exp\{-h_R(RH-e_R)/\sqrt m\}\right]^m(1+o(1)).
$$
真实整层上两次对角估计均为相对误差，因而前因子的宏观指数不放大误差。一次正热缓冲给单荷谱相同的指数矩，即可在零点 Taylor 展开到三阶。所得极限为 $\exp(h^2s^2/2)$。热格步长 $\sqrt m/R\to0$，夹在相邻实参的凸性及指数矩紧性将结果传给固定 $h$，证明 (6a)。即使方差子列未选定，取有界 $h$ 也给标准化能量的共同指数尾。

取满足同一条件的 $M\to\infty$，让 $m$ 遍历 $[M,M+\sqrt M]$ 中的同一余类。每个真实热态在 $[Me_R-B\sqrt M,Me_R+B\sqrt M]$ 中至少有一半质量，$B$ 可取固定值。由 (3)，这些近正交向量的 $\sum |v_m\rangle\langle v_m|$ 算子范数至多 $1+\eta$。将其同上述原谱投影取迹，得到**同一实际模四部门、同一原能带**中的秩至少为 $c\sqrt M$。这里用热时与源规范在全族一致的有限横截面，随后可随 $R$ 作足够大的横向耗尽。能带中心随荷增长，(6a) 没有把这些高荷都放入一枚固定宏观能窗。

## 真实四标签同站在混同中占多少

在 $m$ 到 $m+4$ 的两端真实正桥中给大端的所有 $m+4$ 枚磁插入编号，令 $J$ 计数其中同站的无序四元组，写 $d_f=\sum_x f_x^4$。每个指定四元组可在同一格点使用 $S_x^4=I$ 精确消去，其余端点与原热转移保持原权。写 $G_{mn}=\langle a_m,T^{2N}a_n\rangle$，逐组求和给
$$
 E_{m,m+4}J=\binom{m+4}{4}\,d_f\frac{G_{mm}}{G_{m,m+4}}
       =\frac{d_f}{\delta}\left[1+O\!\left(
                              \frac{\sqrt\delta(m+4)}{\gamma}\right)\right].\tag{7}
$$
后式用 (3)、(4)，要求所示小参数低于一个充分小的绝对常数。故即使 $m$ 已达 (4) 中有固定判别损失的量级，只要 $d_f=o(\delta)$，这批真实桥里以趋一概率没有任何同站四元组。

以上切片磁源还可取为切口一侧有界时带内的任一原时空磁源。依真实 Euclidean 时序在每层插入 $e^{t S_{f_r}}$，用真实热转移隔开，各次系数乘 $m!$ 即定义 $a_m$。它仍逐坐标非负、确有总荷 $m\bmod4$，热 Gram 的母函数仍为两份时带磁化的 $\mathcal Z$。反射制备和时带外的公共热段给 (3)–(6)，在同一时空站点删四个标记仍给 (7)。例如三维正则 $1<p<3/2$ 时，方差归一的固定宽体源有 $d_f=O(R^{-9}/q(R)^2)$。原格已得的 $\delta\ge cR q(R)$ 使 $d_f/\delta\to0$，所以同站四荷在强判别损失中的份额确实趋零。先在每个固定 $R$ 作自由盒耗尽，再取磁化尺度子列。[同一真实宽磁源的原四点下盖](fractional-retarded-defect.md)
