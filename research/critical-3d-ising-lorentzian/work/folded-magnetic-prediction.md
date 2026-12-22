# 随机读出折叠孔上的自旋与原磁传播

设三维原临界模型的经典 Coulomb 振幅 $A_c>0$。在一份真实折叠孔集 $B$ 的深处体窗内，每枚孔点仅以 $1/R$ 的概率报告，所得点集记为 $S$。以有尺度无关下界的概率，同一张表 $S$ 已足以截断固定比例的半空间游走，并从真实正半自旋与镜像自旋中预测固定份额的深处磁化。如果保留同一自由孔域 $L$，只把所报告的真实符号通过原跨边接回，磁化预测差的均方却趋零。甚至把 $S$ 连同所有现存邻边作为自由自旋重新加入 $L$，两枚固定分离磁源的协方差改变量也趋零。下文还给出两枚预先分离的光滑磁片，在同一批孔里测量完整有符号边界对协方差的尺度一致压低。[折叠孔集、游走与近孔磁腿，式 (1)–(9)](folded-vacuum-dirichlet.md)

## 一份稀疏的真实孔点表

取半空间 $H$、格点镜像 $\theta$、镜面 $P$ 及 $L=H\setminus B$ 如折叠孔域的定义。$W\Subset H_{\rm mac}=\{u_1>0\}$ 是固定小立方体。磁源紧含于其他深处体窗，与 $W$ 保持正距离。另抽一份独立于 $B$ 的原全格临界自旋 $\sigma$，定义
$$
 \tau_x=(\sigma_x-\sigma_{\theta x})/\sqrt2,\qquad
 X_f=R^{-5/2}\sum_{x\in H}f(x/R)\tau_x,\qquad
 F_f=R^{-5/2}\sum_{x\in L}f(x/R)s_x .
$$
$s$ 表示用于孔域试验的自旋。写 $k(z)=(1+|z|)^{-1}$，$D(x,y)=G(x-y)-G(x-\theta y)=E(\tau_x\tau_y)$。给定 $B$ 后，在 $B\cap RW$ 独立以 $1/R$ 抽点，关于这份几何的概率与期望包含这次抽样。置
$$
 M_S=|S|/R,\qquad E_S=R^{-1}\sum_{i,j\in S}k(i-j).
$$
存在固定 $m,K,p>0$，使所有大 $R$ 都有
$$
                    \Pr(M_S\ge m,\ E_S\le K)\ge p . \tag{1}
$$
确实，$i\in RW$ 时 $\Pr(i\in B)\asymp R^{-1}$。对不同 $i,j\in RW$，真实孔的两访界给 $\Pr(i,j\in B)\le C/R^2+C k(i-j)/R$。分别计抽样下的对角项和不同点对，得到 $EM_S\asymp1$、$EM_S^2\le C$、$EE_S\le C$。最后一项用到 $\sum_{|z|\le CR}k(z)^2=O(R)$。先用二阶矩不等式保留 $M_S\ge m$，再用 Markov 界选取 $K$。

给定 (1) 中的点表，从两枚指定分离深窗之间的半空间游走 Green 路径读 $N(i)$ 次访问。对每对相应端点，其路径律在 $i,j\in RW$ 上有 $E N(i)\ge c/R$ 和 $E[N(i)N(j)]\le C k(i-j)/R$。对 $\sum_{i\in S}N(i)$ 使用二阶矩不等式，有
$$
    \Pr_{\rm path}(\text{命中 }S)\ \ge\ c\,M_S^2/E_S . \tag{2}
$$
这给**仅杀于这份稀疏表**的相对 Green 损失。相同比率也给 $S$ 的普通三维格点游走容量除以 $R$ 的下界，因为在 $S$ 上取均匀概率权的格 Green 能量至多 $C E_S/(R M_S^2)$。[半空间游走的两访分解](folded-vacuum-dirichlet.md#两个宏观分离的内部磁源)

## 原自旋能从这些报告读出多少

在实际报告 $\sigma_S,\sigma_{\theta S}$ 上只读一个加权和
$$
                   Y_S=R^{-1/2}\sum_{i\in S}\tau_i .
$$
对固定非负非零深源 $f$，$E_\sigma[X_f\tau_i]\ge c_f R^{-1/2}$ 在 $i\in RW$ 一致成立。把 $RD(x,i)$ 在两分离紧窗上换成 Coulomb 镜像差即可，该差严格为正。同时 $E_\sigma Y_S^2\le C E_S$。给定镜面自旋后正负两半同律，故 $E_\sigma[X_f\mid\sigma_P]=E_\sigma[Y_S\mid\sigma_P]=0$。以 $\mathcal F_S$ 表示镜面及上述两边报告的全部自旋，以下始终把孔及报告位置先固定。投影到 $Y_S$ 这一条直线即得
$$
       \|E_\sigma[X_f\mid\mathcal F_S]\|_2^2
                 \ \ge\ c_f\,M_S^2/E_S . \tag{3}
$$
任意 $S\subset B\cap RW$ 还可用容量平衡权代替均匀权。若 $\lambda$ 是 $S$ 上任一概率权，用 $\sqrt R\sum_i\lambda_i\tau_i$ 读数，则交叉协方差至少 $c_f$，方差至多 $CR\sum_{ij}\lambda_i k(i-j)\lambda_j$。取最优权得到 $c'_f\operatorname{cap}(S)/R$。

实际报告还可只输出一位。$Y_S$ 是两枚非负磁源之差，对每个满足 (1) 的点表有一致次高斯尾。对任一半侧正源用零场 Ising 次高斯矩界，其方差至多 $C E_S$，再对两份尾取并集即得。在一份普通零场 FK 试验中，这同一标量是独立簇颜色的和，各颜色权为 $(|C\cap S|-|C\cap\theta S|)/\sqrt{2R}$。因 $E_\sigma X_fY_S\ge c_fm$，固定充分大 $T$ 后也有 $E_\sigma[X_f\operatorname{clip}_{[-T,T]}Y_S]\ge c_f m/2$。用独立均匀阈值 $t\in[-T,T]$，一位 $\operatorname{sgn}(Y_S-t)$ 与 $X_f$ 的协方差对阈值平均后至少为 $c_fm/(2T)$。该阈值的随机规则与尺度和孔图无关。若取固定阈值，在好表上积分后用有界函数的反向 Fatou 不等式，也可选择一个 $t$ 和无界子列，使以固定正概率抽得的表保留固定余量。

## 通过相同跨边接回所见符号

为每个 $i\in B\cap RW$ 定义原孔域中真正的无场自由影响上盖
$$
 K_i=\beta_c R^{-5/2}\sum_{y\in L} f(y/R)
                    \sum_{x\sim i,\ x\in L}G_L(x,y).
$$
分离支撑和全格二点给 $0\le K_i\le C_fR^{-1/2}$。折叠孔的近点结果还给两个**同一孔图**的改进，均在 $i\in RW$ 一致成立，
$$
 E_B[{\bf1}_{i\in B}K_i]=o(R^{-3/2}),\qquad
 E_B[{\bf1}_{i\in B}K_i^2]=o(R^{-2}). \tag{4}
$$
第一式对 $x\sim i$ 使用 $E[{\bf1}_{i\in B}G_L(x,y)]=o(R^{-2})$ 后求和。第二式再乘逐图上界。取 $i\notin B$ 时可置 $K_i=0$。[近孔磁腿的定量消失，式 (8)](folded-vacuum-dirichlet.md#从同一份孔集旁的磁点向远源出发)

令
$$
                   Q_S(f)=\sum_{i,j\in S}K_iK_j G(i-j).
$$
在孔与抽样的联合几何概率下，
$$
                              Q_S(f)\ \longrightarrow\ 0 . \tag{5}
$$
对角部分的期望由 (4) 与 $1/R$ 抽样率给 $o(1)$。对 $0<|i-j|\le\epsilon R$，用 $K_iK_j\le C/R$、两点同时被抽中的概率及 (1) 前的孔两访上盖，所得期望至多 $C(\epsilon+\epsilon^2+R^{-1})$。距离大于 $\epsilon R$ 的部分至多 $C\epsilon^{-1}(R^{-1/2}\sum_{i\in S}K_i)^2$，而括号内非负量的期望由 (4) 是 $o(1)$。固定 $\epsilon$ 后这部分依概率趋零，随后令 $\epsilon\downarrow0$ 即得 (5)。

在 $L$ 上保留原耦合，将实际所报自旋 $\sigma_i$ 通过每条原跨边 $i\sim x\in L$ 加入为边界场，全部未报告的孔继续自由。可同时加入任一只依赖于几何及镜面自旋的共同场 $h_0$，例如镜面真实跨边给的场。分别对正半所见符号与镜半所见符号计算 $F_f$ 的 Gibbs 均值，记为 $F^+_{\rm pin},F^-_{\rm pin}$。在每份几何上都有
$$
 E_\sigma[(F^+_{\rm pin}-F^-_{\rm pin})^2/2]\le Q_S(f). \tag{6}
$$
给定镜面后，这两套报告独立同分布。固定共同场，记一套报告产生的均值为 $F(s)$。它随 $s_i$ 递增。把单个 $s_i$ 由负改正，在相关边界场上积分，使用 Ding–Song–Sun 在任意共同场下的二点协方差上界，就得半增量至多 $K_i$。故 $\sum_iK_i s_i-F(s)$ 也递增。给定镜面后，真实一侧报告的边际仍正关联，因而 $\operatorname{Var}(F(s)\mid\sigma_P)\le\operatorname{Var}(\sum_iK_i s_i\mid\sigma_P)$。给定镜面的截断二点由同一定理和域单调上盖于 $G(i-j)$。两份独立报告的差即给 (6)。因此同一批报告在原磁化条件预测与在既有孔域的直接边界作用之间有严格的均方差额。[任意外场的协方差上界](https://arxiv.org/abs/2107.09243)

还有纯零场的变化。在 $L'=L\cup S$ 放回所有原有相邻键，以同一测试规范写 $C_{L'}(f,g)$、$C_L(f,g)$。两个固定非负源都支撑在孔点抽样窗以外，则逐图有
$$
 0\le C_{L'}(f,g)-C_L(f,g)\le
                    \sqrt{Q_S(f)Q_S(g)} . \tag{7}
$$
左边是 GKS。为证上界，在 $L'$ 的零场自旋中给出 $S$ 上的全部符号。余 $L$ 的截断二点在其有符号边界下至多为 $G_L$。全协方差公式把未支付部分上盖为两个条件均值的协方差，后者由 Cauchy–Schwarz 及上一段对两项预测的方差上盖控制。这里 $S$ 上本身可以有边，它们影响报告边际，而 $G_{L'}(i,j)\le G(i-j)$ 仍成立。由 (5) 和原二点对 $C_{L'}(f,g)$ 的共同常数上盖，(7) 的改变量在每个有限 $L^p$ 都趋零。于是 $\asymp R$ 枚报告点能有 (2) 的宏观游走容量，同时在已经形成的真实孔域里重新开放这些点只改变消失的原磁协方差。

## 完整真实边界上的分离磁源

进一步给出整个镜面及 $B,\theta B$ 的原自旋，记为 $\mathcal F_B$。在正半侧，保留的区域恰为 $L$，它带来自镜面及全部孔点的实际有符号场 $\xi$。记 $C_{L,\xi}^{\rm tr}(f,g)$ 为该原 Gibbs 律中的截断磁协方差。设 $C_D^{(R)}(f,g)=E_\sigma[X_fX_g]$，则逐份几何有
$$
 C_L(f,g)-E_\sigma C_{L,\xi}^{\rm tr}(f,g)
 = C_L(f,g)- C_D^{(R)}(f,g)
   +E_\sigma\!\left[E_\sigma(X_f\mid\mathcal F_B)
                     E_\sigma(X_g\mid\mathcal F_B)\right]. \tag{8}
$$
端点落在 $B$ 时其自旋已给出，条件方差为零，故截断磁化可在 $L$ 上求和。给定镜面与两边孔点后两半条件独立，关于镜面对称取平均便得 (8)。在左边，每对非负磁源的差由 Ding–Song–Sun 逐对保证非负。右边第一项由折叠自由磁腿的均方集中，在几何概率中趋零。涉及无穷镜面与孔点时，先在有限体积按最近邻条件律证明，再用任意给定边界下的远边界影响由完整格临界正边界磁化趋零来识别。也可对镜面和孔点报告逐个耗尽，用有界条件期望的鞅收敛。[折叠磁腿的条件方差集中](folded-vacuum-dirichlet.md#两个宏观分离的内部磁源)

可事先选两枚支撑严格分离的光滑非负磁片 $f,g$，让 (8) 的最后一项在 (1) 的每份好表都统一为正。取正半空间深处一张固定紧支撑的光滑面密度，距 $W$ 有正间隔。将它向法向两侧各移 $\eta$，各以支撑在 $(-\eta/4,\eta/4)$ 的非负单位质量核加厚。两片对 $W$ 的镜像差势均有一致正下界，两片方差均有共同上界。取 $R$ 极限再令 $\eta\downarrow0$，两片之差的原反射磁化均方趋零。事实上三维 Coulomb 核在二维平面上局部可积，面片间的正则化能量由切向距离的倒数控制，镜像项光滑。故可先固定充分小的 $\eta>0$。由 (3)，好表上 $\|E(X_f\mid\mathcal F_B)\|_2\ge a>0$。投影收缩使两片预测之差的范数小于 $a/2$，因而其交叉内积至少 $a^2/2$。

## 固定在零的外部符号

将报告率改为 $\ell_R/R$，其中确定性 $\ell_R\uparrow\infty$ 取得充分慢，可以直接读实际报告之和的零阈值，同时保留 (5)–(7)。对每个固定整数 $\ell$，(5) 的证明只在对角、近对角和一次均值中分别增加 $\ell,\ell^2,\ell$ 的固定因子。对有限个固定磁源选取共同的递增尺度阈值，并令 $\ell_R\le R^{1/4}$，即得上述慢序列。记 $A=B\cap RW$，定义
$$
 M_A=|A|/R^2,\quad E_A=R^{-3}\sum_{i,j\in A}k(i-j),\quad
 Y_A=R^{-3/2}\sum_{i\in A}\tau_i,\quad
 Y'_S=(\ell_R\sqrt R)^{-1}\sum_{i\in S}\tau_i .
$$
由同一孔两访界，$EM_A\asymp1$、$EM_A^2+EE_A\le C$，故 $M_A\ge m_0,E_A\le K_0$ 有固定正概率。条件于 $B,\sigma$ 后独立抽样的方差给 $E|Y'_S-Y_A|^2\le C/\ell_R$。

在独立的原全格自旋中，$Y_A$ 可用光滑化的同一张孔表场逼近。每个 $\tau_i$ 替换为半径 $\delta R$ 内非负光滑概率核的格点平均，记所得读数 $Y_{A,\delta}$。有
$$
       \lim_{\delta\downarrow0}\limsup_R
                  E_{B,\sigma}|Y_A-Y_{A,\delta}|^2=0 . \tag{9}
$$
为证，将方差的两点按 $|i-j|\le rR$ 和其余部分拆开，$0<\delta<r/4$。$D$ 的一次及两次光滑平均均至多 $C k(i-j)$，近处用半径 $\delta R$ 球上 $k$ 的和，远处用距离比较。第一部分遂由孔两访界上盖为 $C(r+r^2+R^{-1})$。在第二部分，$RD$ 在分离紧集上一致趋于光滑的 Coulomb 镜像差，变动任一输入 $\delta R$ 至多付 $C\delta/r^2+o_R(1)$ 的放缩误差。总权 $EM_A^2$ 有界，故先令 $\delta\downarrow0$ 再令 $r\downarrow0$ 即证 (9)。此处孔表独立于所测的原自旋。

在上面的好孔图上，$M_A$ 亦有共同上界，因为 $E_A\ge cM_A^2$。固定 $\delta$ 时，$Y_{A,\delta}$ 的体测试是 $R^{-2}\sum_{i\in A}\eta_\delta(\,\cdot-i/R)$ 乘趋于一的格点核归一因子。它们在一致范数中预紧，支撑位于同一深处窗。因此正 Coulomb 分支的原高斯场收敛对这一族光滑化测试一致成立，取反例子列及其一致收敛的形状即可证明。$Y_{A,\delta}$ 的方差至多 $CE_A$，它与 $X_f$ 的协方差在该好事件上至少是 $c_f m_0$，从而方差也有正下界。这些界对充分小的 $\delta$ 一致。由二元正态的正号公式及小区间界，对固定 $\delta$ 和充分大的 $R$ 有
$$
 \inf_{\rm good\ } E_\sigma[X_f\operatorname{sgn}Y_{A,\delta}]\ge c_f'>0,
 \qquad
 \sup_{\rm good\ }\Pr_\sigma(|Y_{A,\delta}|\le b)\le Cb+o_R(1)
 \quad(b>0).
$$
先选择小 $b$，再用 (9) 选 $\delta$，最后取大 $R$。若两个读数异号，则 $|Y_{A,\delta}|\le b$ 或 $|Y'_S-Y_{A,\delta}|\ge b$。均方近似、Markov 及 Cauchy–Schwarz 将改动符号的协方差损失压小，例外的孔图及抽样表概率可取得小于好孔事件概率的一半。由此对任意预定的有限个非负非零深源，同时有
$$
                 E_\sigma[X_f\operatorname{sgn}Y'_S]\ge c_f''>0
                         \quad\text{以固定正几何概率}. \tag{10}
$$
这时 $(\ell_R R)^{-1}|S|-M_A$ 的均方趋零，$(\ell_R^2R)^{-1}\sum_{i,j\in S}k(i-j)$ 的期望有界。在 (10) 的好表中再取这两个量的共同界，仍保留正概率，并在相同的表上保住 (2) 的游走损失。另一方面，(5)–(7) 保证同一批真实报告通过既有孔域传递的磁化差以及回填它们的协方差变化都趋零。零阈值使用 $\operatorname{sgn}(0)=0$，也可在平手时独立公平取正负而不改变 (10)。

## 两张自由格图上的同一普通磁探针

在 $H$ 和 $L'=L\cup S$ 分别运行独立的普通零场 FK 着色。两图均保留整份报告点表。在各域 $D'$ 以原形状定义 $F_{D'}=R^{-5/2}\sum_{x\in D'}f(x/R)\sigma_x$，在两图使用同一个正磁源
$$
                        Z_S=(\ell_R\sqrt R)^{-1}\sum_{i\in S}\sigma_i .
$$
以下磁场比较也适用于 $\ell_R=1$。取 $|S|/(\ell_R R)\ge m$、$E_S/\ell_R^2\le K$ 的同一批好表。未穿孔的确定性自由半空间满足 $G_H(x,i)\ge D(x,i)$，因为 $G_H$ 上盖每份独立折叠孔图的 $G_L$，其均值正是 $D$。于是
$$
 \langle F_H Z_S\rangle_H\ge c_{f,m}>0,\qquad
 \operatorname{Var}_{H} Z_S\le C K,\qquad
 \operatorname{Var}_{L'}\!\left(E_{L'}[F_{L'}\mid\sigma_S]\right)
                         \le Q_S(f)\ \xrightarrow{\Pr}\ 0. \tag{11}
$$
最后一步是 (7) 证明中的单项预测界。它控制 $L'$ 中所有有界报告函数与内磁化的配对。即使两图仅在 $L$ 上现存的内端点使用 $f$，第一项仍在正概率好表上成立。$f$ 窗中被删点数是 $O_{\Pr}(R^2)$，与 $S$ 宏观分离，故在第一项舍弃这些点的费用是 $O_{\Pr}(R^{-1}|S|/(\ell_R R))$。

例如在两个自由模型中都施予固定强度 $tZ_S$，$t>0$。在 $H$ 展开 $\langle F_H e^{tZ_S}\rangle_H$，各项非负，保留一次项，再以上述次高斯界控制归一化分母，得到 $\langle F_H\rangle_{H,tZ_S}\ge c_{f,m}t e^{-CKt^2/2}$。在 $L'$，GHS 给 $\langle F_{L'}\rangle_{L',tZ_S}\le t\langle F_{L'}Z_S\rangle_{L'}\le t\sqrt{CK Q_S(f)}$。这把反比较实现为同一真实稀疏物理场在两图中的磁化响应。

取慢增的 $\ell_R$，两图甚至可用完全相同的正号门。对几何好表，在确定自由半空间中有
$$
 \langle F_H\operatorname{sgn}Z_S\rangle_H\ge c_f>0,\qquad
 \big|\langle F_{L'}\operatorname{sgn}Z_S\rangle_{L'}\big|
                         \le \sqrt{Q_S(f)}                  \tag{12}
$$
的几何概率有正常数下界。为证第一式，在未穿孔全格先对正半侧的正源 $F_H+Z_S$ 作第四累积量估计，此时所有自旋都取全格律。把 (9) 的 $\tau$ 换为 $\sigma$，同一近对角上盖及分离处 Coulomb 核的一致收敛仍成立。独立抽样的均方误差仍至多 $C/\ell_R$。因此在 $M_A\ge m_0,E_A\le K_0,|S|/(\ell_R R)\ge m,E_S/\ell_R^2\le K$ 上，$Z_S$ 可用平滑化的孔迹磁化在先 $R$ 后 $\delta$ 的平均均方中逼近。两源均有统一的六阶矩上界，因为在这些逐图能量界下所有相关正源方差有界。由 $|a^4-b^4|\le C|a-b|(|a|^3+|b|^3)$，撤去光滑化的四矩误差也趋零。光滑测试的紧性及全格高斯极限遂使该好事件上全格的 $-\kappa_4(F_H+Z_S)$ 依概率趋零。非负源的负四阶累积量随删键而不增，故确定自由半空间也有这项消失。对 $H$ 的两枚正磁源使用混合正态阈值估计，常数只依赖方差上界和 $Z_S$ 方差的正下界，后者由 (11) 的交叉协方差保证。于是 $\langle F_H\operatorname{sgn}Z_S\rangle_H$ 与 $\sqrt{2/\pi}\langle F_H Z_S\rangle_H/\sqrt{\operatorname{Var}_H Z_S}$ 相差趋零。第二式直接对 (11) 条件投影取 Cauchy–Schwarz。由此可在同一份具有宏观游走容量的表上用一位普通 FK 着色信号辨别未穿孔的自由半空间与把报告孔点重新开放的自由余域。[有限磁源正态阈值估计 (7)](shell-cluster-threshold.md) · [钟变量的删键单调性，式 (12)–(13)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/local-magnetic-response.md)

对上述两枚固定磁片，稀疏 $S$ 单独就截掉固定比例的半空间游走。完整真实边界在同一批孔上使截断磁协方差比自由孔域低固定常数。这项差额也能在有共同正概率的实际符号报告上读到，因为其逐份差非负且有同一常数上界。在自由孔域中放回 $S$ 的磁协方差成本趋零，即便重新开放的各点都可实际测量，(12) 的正号预测依旧消失。要排除 $A_c>0$，还需控制未报告孔点和它们之间的连接对边界传播的贡献。
