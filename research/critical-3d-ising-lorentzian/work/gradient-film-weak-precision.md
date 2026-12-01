# 真实时间梯度报告在弱精度段所能读取的膜压强

取有限自由横截面 $\Gamma$、底膜时间周长 $n$、二覆盖周长 $2n$。沿用[最近邻有向梯度报告](film-gradient-sign-reversal.md)的原观测 $F_e=\sigma_{x,j+1}-\sigma_{x,j}$、共同报告 $Y(t)=tF+W(t)$、单底膜生成律 $B$ 和带实际补偿的交换压强 $D(t,Y)$。写 $N=|\Gamma|n$，$D_0=2\log Z_B-\log Z_C$。对全部 $T\ge0$、$0<\alpha\le1$ 有
$$
 \begin{split}
   D_0-E_B D(T,Y(T))&\le \alpha D_0+C_\beta NT^2/\alpha,\\
   P_B\{\exists\,0\le s\le T:\ D_0-D(s,Y(s))\ge u\}
       &\le\sqrt2\,\exp[(\alpha D_0+C_\beta NT^2/\alpha-u)/2].
 \end{split}                                                       \tag{1}
$$
第一项恰为原有符号积分 $\int_0^T\sum_e E_B[K_e-(b_e-c_e)^2]\,dt$。因此要付固定比例的原压强，精度至少要达到 $c_{\beta,\epsilon}\sqrt{D_0/N}$。若取 $T=A n^{-3/2}$、$A$ 固定，在先固定宽比 $M$ 再送 $n$ 的 Gaussian Riesz 候选上，(1) 右边的平均费用对 $D_0$ 的比例随 $M\to\infty$ 上极限为零：固定 $\alpha$，用 $D_0\ge c M^2\log M$ 吸收第二项，随后令 $\alpha\downarrow0$。这个比较无需假定真实带场的 $K_e$ 逐项为负。[固定精度读完的最近邻试验](gradient-posterior-disagreement.md)

## 有时间梯度耦合时仍可逐域去掉交换缝

设 $Q=\sum_e F_e^+F_e^-$，上标为二覆盖的两次提升。独立两底膜上的对应量为 $Q_B=\sum_e F^{(1)}_e F^{(2)}_e$。有精确有限图比较
$$
            E_C e^{aQ}\le e^{D_0} E_{B\otimes B} e^{aQ_B},
                         \qquad  a\ge0 .                            \tag{2}
$$
在每个底站成对写 $u=(\sigma^++\sigma^-)/2,\ v=(\sigma^+-\sigma^-)/2$，恰有一项是零。普通时键的二层端匹配记为 $c_e=1$，二覆盖在一缝取 $c_e=-1$。该边的梯度乘积是 $(u_b-u_a)^2-(c_e v_b-v_a)^2$。固定域及全部 $u$ 后，新权 $e^{aQ}$ 使 $v$ 的时间键耦合为 $2(\beta+a)c_e$，横键仍为正；其余乘数只看已定变量及域。负域没有外场，对时间缝的负键作偶边高温展开逐项去号，得到两张独立底膜加 $aQ_B$ 的未归一配分上盖。$u$ 域的时键可为 $2(\beta-a)$，它作为共同条件权不影响去号。除回两个零场配分得 (2)。这一步保留了共同报告在原时间键引入的真实确定增强。

单底膜还有任意固定实时间边系数的界
$$
         E_B \exp\!\left[\sum_e h_e F_e\right]
                           \le\exp\!\left[\frac1{2\beta}\sum_e h_e^2\right].
                                                                    \tag{3}
$$
直接在有限截面、任意整数周期证明。将每条时间键写为共同正因子乘 $\exp[-\beta(\sigma_b-\sigma_a)^2/2]$，完成平方后只需证明移位的梯度配分上盖于零移位。Gaussian Fourier 变换将一层带任意向量移位 $a_j$ 的时间核写成 $V^*U_j V$，其中 $V$ 为各层相同的 Gaussian Fourier 嵌入再乘原横向半层正对角矩阵，$U_j$ 是模一的 Fourier 相位乘法。写 $B_0=VV^*$，整圈配分至公因子为 $\operatorname{Tr}\prod_j(U_jB_0)$。Schatten Hölder 给其模至多 $\prod_j\|U_jB_0\|_{\mathcal S_n}=\operatorname{Tr}B_0^n$，这正是原零移位膜。有限秩保证全部迹存在。将 $h=aF^{(2)}$ 条件在第二份独立底膜，$|F_e^{(2)}|\le2$，便有 $\log E_{B\otimes B} e^{aQ_B}\le 2Na^2/\beta$。

因 $a\mapsto\log E_Ce^{aQ}$ 凸且在零处为零，以 $\alpha$ 倍的 (2) 应用于 $a=T/\alpha$，得到
$$
                \log E_Ce^{TQ}\le \alpha D_0+2NT^2/(\beta\alpha).
                                                                    \tag{4}
$$
在 $T\le\sqrt{\beta D_0/(2N)}$ 时可优化到 $2T\sqrt{2ND_0/\beta}$。确定零精度的真实反足斜率还满足 $E_C Q\le0$，其绝对值不超过 $C N q(n)/n^2$ 于正则 $p>1$；这是热谱里保留两次法向差的性质。[反足热谱与真实局部振子](film-dirichlet-seam.md#反足热谱支付两次边界法向差)

## 逐份报告及沿整个弱段的比较

用 $\Phi_B(t,Y)$、$\Phi_C(t,Y)$ 表底膜及覆盖的报告配分各自除以原配分。报告在标准噪声 Wiener 律下的底膜似然是 $\Phi_B$。令 $S_e=F_e^++F_e^-$、$\mathcal E_t(S)=\exp[Y(t)\cdot S-t\|S\|^2/2]$，则
$$
    e^{(D_0-D(t,Y))/2}=\sqrt{\Phi_C(t,Y)}/\Phi_B(t,Y),\qquad
                    \Phi_C(t,Y)=E_C[\mathcal E_t(S)e^{tQ}].         \tag{5}
$$
终点时换测度、再用 Cauchy–Schwarz 给 $E_B e^{(D_0-D(T,Y))/2}\le (E_C e^{TQ})^{1/2}$，Jensen 及 (4) 得 (1) 的平均界。沿整段令 $\mathcal M_t=E_C[\mathcal E_t(S)e^{T Q_+}]$，$Q_+=\max(Q,0)$。这是噪声律下的非负鞅，在 $0\le t\le T$ 支配 $\Phi_C$。因而 $\sqrt{\mathcal M_t}/\Phi_B(t,Y)$ 是真实底膜报告律下的非负上鞅，其起始值至多 $\sqrt{1+E_C e^{TQ}}$。最大不等式给 (1)。这些界亦可用于观察同一报告路径后选择的停止精度。

## 到真实磁化率倒数的费用

在 $C$ 中展开 $Q$ 为自旋对的线性组合，令 $V_{ij}=V_{ji}$ 为无序对系数的绝对值，$V_{ii}=0$。这些对的时间距为 $n$ 或 $n\pm1$，最大行和 $d\le C$。记 $G_{ij}=\langle\sigma_i\sigma_j\rangle_C$，并写
$$
 b_0=\sup_{V_{ij}>0}G_{ij},\qquad
 \chi=\max_i\sum_j G_{ij},\qquad B_2=\max_i\sum_jG_{ij}^2 .
$$
若 $Td\chi\le 1/2$，则
$$
             \log E_C e^{TQ}\le C N(Tb_0+T^2 B_2).                  \tag{6}
$$
以 $\cosh$ 及 $\tanh$ 展开附加键，原图各自旋积矩非负，故将系数逐键改成绝对值给上盖。令 $G_s$ 为原覆盖增添铁磁键 $sV$ 后的磁腿。Lebowitz 四点不等式给逐项微分界 $G_s'\le G_s V G_s$，对共享一个端点或两个端点的项也成立。解对应等式为 $G(I-sVG)^{-1}$。在 $sd\chi<1$ 的紧区间逐项上盖 $G_s$，可先把初值每项增加 $\epsilon>0$，在等式右端再加同一正矩阵，逐项首次相交比较，最后连续地送 $\epsilon\downarrow0$。$\|G\|_{2\to2}\le\chi$、$\|V\|_{2\to2}\le d$，而 $G$ 任一行或列的 $\ell^2$ 范数不超过 $\sqrt{B_2}$。故 $G(VG)^k$ 每一项对 $k\ge1$ 至多 $B_2d^k\chi^{k-1}$。正向配分的对数导数为 $\sum_{i<j}V_{ij}(G_s)_{ij}$；首项在实际新增的键上至多 $b_0$，尾和至多 $2s d B_2$，积分给 (6)。整个证明在零场的原正键增添中完成。

在临界原轴腿 $q(r)=r^{-p}\ell(r)$，$1<p<3/2$ 时，考虑半宽 $L\asymp Mn$ 的方截面，$M\ge1$。逐对展开时间覆盖为纵向无限求和，以真实无限自由态的原磁腿支付每项，得到
$$
 b_0\le C q(n),\qquad \chi\le C L^3 q(L),\qquad
 B_2\le C[n^3 q(n)^2+L^4 q(L)^2/n].
$$
这里用 $q(1)$ 或常数处理零距。MMS 给全格磁腿在最大坐标距 $r$ 的上盖 $Cq(r)$。对 $\chi$ 展开时间，横距不超过 $CL$ 且纵向无限；纵尾可和需 $p>1$。对 $B_2$，先在横距至多 $n$ 时，将最短时间提升留下，其余提升之和至多 $Cq(n)$，再用 $3-2p>0$ 积分近区。横距 $r>n$ 时每个时间位置的全部提升之和至多 $C rq(r)/n$，平方后对最多 $n$ 的常数倍个时间位置及每环 $Cr$ 个横点求和，给第二项。[原磁腿的真实覆膜展开](film-pressure-bound.md#在原轴向磁腿上支付降温积分)

因此对任意 $0<\epsilon<2-p$ 有
$$
 T\le\frac{c}{L^3q(L)}
 \quad\Longrightarrow\quad
 D_0-E_B D(T,Y(T))\le C_\epsilon(1+M^{p-1+\epsilon}).              \tag{7}
$$
将 (6) 代入 (5)。线性项为 $O(nq(n)/(Lq(L)))$；二次项为 $O(1+n^4q(n)^2/[L^4q(L)^2])$。Potter 界给 (7)。同一右侧代替 (1) 指数中的 $\alpha D_0+C_\beta NT^2/\alpha$ 也给沿这整段的路径上盖。对每个固定宽比，这涵盖 $T\asymp_M[n^3q(n)]^{-1}$ 的弱精度。弱段的绝对费用已经低于每单位宏观面积的常数，在更高精度仍需控制附加的磁响应。

## 一种同质零场耦合在固定强度读完原压强

比较双底膜和覆盖的两张实际配分
$$
 \mathscr D(a)=D_0+\log E_{B\otimes B}e^{aQ_B}-\log E_Ce^{aQ},
 \qquad a\ge0 .
$$
(2) 给 $\mathscr D(a)\ge0$。当 $n$ 为偶数，任何固定
$$
              a\ge a_0(\beta)=\tfrac12\operatorname{arcosh}(e^{2\beta})
$$
均有
$$
                \mathscr D(a)\le C_{\beta,a}|\Gamma|e^{-c_{\beta,a} n}.     \tag{8}
$$
这把原压强写成平移不变、没有报告及外场的两份真实梯度间的响应。

证明保留普通时边、缝上时边及横边。给底站一种颜色 $\tau=u^2-v^2=\pm1$ 和一个取值 $\pm1$ 的自旋，为非零的 $u,v$ 所带的号。$aQ$ 的站点项为 $2a\sum_z\tau_z$。不等色相邻站的边权为一，等色横向耦合均为 $2\beta$。等色时间耦合在正、负两域各为 $2(\beta-a)$、$2(\beta+a)$，覆盖只在负域时间缝处反号。$a_0(\beta)>\beta$；在正域用 $(-1)^j$ 乘时间 $j$ 上的自旋，不改横键，偶周期把正域时键全变为 $J_+=2(a-\beta)>0$，负域时键记 $J_-=2(a+\beta)$。

在双底膜将每条等色权展开成 $1+(\cosh J-1)+s_zs_w\sinh J$。后两项各作一种活跃标记。未标边对颜色无限制。求和所有自旋符号，带 $s_zs_w$ 的奇标边在每点度数为偶。令 $H$ 遍历所有活跃边的连通分量，含孤点。给定不带颜色的两类标记，各 $H$ 的颜色独立，取负色与正色的赔率为
$$
 R_H=e^{-4a|H|} r_o^{k_o(H)}r_e^{k_e(H)},\quad
 r_o=\frac{\sinh 2(a+\beta)}{\sinh 2(a-\beta)},\qquad
 r_e=\left[\frac{\sinh(a+\beta)}{\sinh(a-\beta)}\right]^2 .         \tag{9}
$$
$k_o,k_e$ 只数两类已标**时间**边。横边权和符号求和的 $2^{N}$ 均与颜色无关。记 $w(H)$ 为该分量中穿过所定缝的奇标边数模二。覆盖在这一展开中只给每个 $w(H)=1$ 的负色分量一枚负号。于是
$$
             e^{-\mathscr D(a)}
                 =E\prod_{H:w(H)=1}\frac{1-R_H}{1+R_H}.             \tag{10}
$$
右侧期望在普通两底膜耦合后生成的不带颜色标记上取。

每个 $H$ 至多有 $|H|$ 条时间边；将时边指派给朝正时方向的起点即可。$r_o/r_e=\coth(a+\beta)/\coth(a-\beta)<1$，而 $r_e\le e^{4a}$ 等价于 $\cosh(2a)\ge e^{2\beta}$。一份 $w(H)=1$ 的奇标子图必含奇时间绕数的圈，故 $k_o(H)\ge n$。在 (9) 有 $R_H\le(r_o/e^{4a})^n$，上述阈值取等时仍有严格指数余量。在同一记录中这类 $H$ 互不相交，各自至少占所定接缝的一条边，合共至多 $|\Gamma|$ 份。(10) 的每因子均至少 $(1-e^{-cn})/(1+e^{-cn})$，得到 (8)。

记 $\langle\cdot\rangle_{C,a}$、$\langle\cdot\rangle_{B^2,a}$ 为按各自 $e^{aQ}$、$e^{aQ_B}$ 倾斜后之真期望。对任何固定 $a_*\ge a_0$，有两条确定的收支式
$$
 \begin{split}
  \int_0^{a_*}(\langle Q\rangle_{C,a}-\langle Q_B\rangle_{B^2,a})\,da
       &=D_0-\mathscr D(a_*),\\
  \int_0^{a_*}(a_*-a)
       [\operatorname{Var}_{C,a} Q-\operatorname{Var}_{B^2,a} Q_B]\,da
       &=D_0-\mathscr D(a_*)-a_* E_C Q.                              \tag{11}
 \end{split}
$$
因独立、零场 $E_{B^2}Q_B=0$，而 $E_C Q\le0$，第二个有符号的四梯度积分至少支付 $D_0-C|\Gamma|e^{-cn}$。这里各方差为成对乘积的截断关联。只减组间均值积时仍保留两种交叉配对，在高斯场中也可能非零。各精度的介质为两层带真实梯度耦合的同质模型；(7) 和 (11) 均未把全部费用接回无场无限原态的分离磁四点。

## 四磁费用可局限到预先选择的时间层

令 $J\subset\mathbb Z/n$，只在 $j\in J$ 的完整时间切口使用 $F^+_{x,j}F^-_{x,j}$，记其和为 $Q_J$，相应地定义 $Q_{B,J}$ 和 $\mathscr D_J(a)$。原 $\beta$ 键全部保留。若 $k=|J|$ 为正偶数，$n$ 可奇可偶，则对固定 $a\ge a_0(\beta)$ 有
$$
            0\le\mathscr D_J(a)\le C_{\beta,a}|\Gamma|e^{-c_{\beta,a}k}.
                                                                    \tag{12}
$$
正域时间键恰在所选 $k$ 道切口反号，按时间层赋予一致的规范符号即可去号，因为绕一周翻号次数为偶。每条被选键的站点项为 $a(\tau_z+\tau_w)$。给定无色标记，对 $H$ 中一条已标的被选键，其两端给负色赔率 $e^{-4a}$；每一端按实际邻接的被选键分别计数，恰好由原站点项支付。其余被选端点还有正域偏好，可以放宽上盖为一。未选边的两色键权相同。奇绕圈分量的奇标子图在**每道**指定切口都有奇数条奇标边，因欧拉性使各切口奇偶相同。故 (10) 中每个相关 $R_H\le (r_o/e^{4a})^k$，在同一切口数互不相交分量便得 (12)。

选 $k$ 为充分大常数乘 $\log n$ 向上取偶即可使残余不超过 $C|\Gamma|/n^2$，将 (11) 两式的 $Q$ 全换成 $Q_J$。所选各切口既可相隔 $\asymp n/k$，也可都放在一段厚 $O(\log n)$ 的窄条内。后一种安排使两个反足窄条外的全体作用保持在原精确温度。均匀取所选键和耦合 $a\in[0,a_*]$，在高斯 Riesz 热迹反设下减去双底膜的有符号平均梯度乘积至少 $c\log M/(n^2\log n)$，对充分大、固定的 $M$ 在 $n$ 的尺度下极限成立。

一枚指定切口也可在增长的强度完成同一试验。$J=\{j\}$ 时，所有 $a\ge0$ 满足
$$
           0\le\mathscr D_{\{j\}}(a)
                       \le C_\beta (1+a)|\Gamma|e^{-4a}.             \tag{13}
$$
将覆盖的换张放到选定切口。给定重叠域及正域符号后，负域仍是零场铁磁，候选缝上耦合为 $2(\beta+a)$。逐形变号比较与 Jensen 给 $\mathscr D_{\{j\}}(a)$ 至多 $4(\beta+a)$ 乘普通倾斜双底膜中两端均负色的期望缝键数。在每个 $x$，给定此键四枚端点以外的全部自旋。其它增强项使用的站点互不相交，局部原 Ising 作用在四站点上的振幅由 $C_\beta$ 控制。两端均负色时 $F^+F^-=-(v_b-v_a)^2\le0$，还总有一份可选局部构形使 $F^+F^-=4$。后验有限态条件概率至多 $C_\beta e^{-4a}$。对 $x$ 求和得 (13)。因此 (11) 第一式可在单一切口、$a\in[0,\infty)$ 解读为收敛的反常积分，恰等于 $D_0$；要使误差 $O(|\Gamma|/n^2)$，只需 $a=A\log n$，任意固定 $A>1/2$。这一形式只有一对相隔 $n$ 的最近邻时间层承受耦合，容许全体横点各自保留原自旋。

在一枚切口的另一端，(6) 只需将 $G$ 限制到参加 $Q_J$ 的底膜和提升的四张横向平面。对角行平方和在每个固定宽比 $M$ 满足 $\limsup_{n\to\infty}B_{2,J}\le C$，其中极限常数可与 $M$ 无关。确实每张面横距 $r\le n$ 时求和 $\sum (1+r)q(1+r)^2$ 收敛，使用 $p>1$；还要加 $O(n^2q(n)^2)$ 支付绕远的时间提升。横距 $r>n$ 的尾至多 $CL^4 q(L)^2/n^2=o_M(1)$。同样 $\chi_J\le CL^3 q(L)/n$，故 $T=A/n$ 在每个固定 $A,M$ 时满足 (6) 的小性条件。对均匀报告或对确定双层耦合都得到
$$
 \limsup_{n\to\infty}
 \max\big\{D_0-E_BD_{\{j\}}(A/n,Y),            D_0-\mathscr D_{\{j\}}(A/n)\big\}\le C A^2 M^2.         \tag{14}
$$
这里 $D_{\{j\}}$ 只收单切口的实际报告。两项均由 $\log E_C e^{TQ_J}$ 支付，确定耦合一侧用 $\log E_{B^2}e^{TQ_{B,J}}\ge0$。线性项 $O(A M^2 n q(n))$ 消失。(13) 和 (14) 把同一个原热压强的未知费用限定在单切口的增强强度 $A/n$ 至 $O(\log n)$ 之间，在高斯 Riesz 反设下两头都只付 $O(M^2)$。

## 在单一反足切口用固定负梯度耦合精确消去交换

$J=\{j\}$ 时写 $Q=Q_J$。在相同的确定梯度耦合中取 $a=-A$，$0\le A\le\beta$。全段 $\mathscr D(-A)\ge0$，因为条件负域中的缝键仍有 $2(\beta-A)\ge0$。终点有精确的
$$
                             \mathscr D(-\beta)=0 .                  \tag{15}
$$
逐格设输入为 $s_1,s_2$，输出为 $t_1,t_2$。在该切口的原两时键乘上 $e^{-\beta(t_1-s_1)(t_2-s_2)}$ 后，权重为
$$
       \exp\{\beta(s_1+s_2)(t_1+t_2)-\beta(s_1s_2+t_1t_2)\}.
$$
任一处的末端两取值都可以交换。除该切口外底膜两份与覆盖的处理相同，故全部配分逐项相等。

全段保持固定切口时间反射的正性。单格四态的转移 $K_A(s,t)=\exp[\beta(s_1t_1+s_2t_2)-A(t_1-s_1)(t_2-s_2)]$ 为实对称。将 $|++\rangle,|--\rangle$ 的差及 $|+-\rangle,|-+\rangle$ 的差各归一，前者本征值 $e^{2\beta}-e^{-2\beta-4A}>0$，后者为 $e^{2\beta}-e^{-2\beta+4A}\ge0$；后一种恰在终点为零。余下两个归一和向量所成实块的对角为 $e^{2\beta}+e^{-2\beta\mp4A}$，非对角为二。行列式至少 $(e^{2\beta}+e^{-2\beta})^2-4>0$。横向正对角作用仍夹在切口时间核两侧。末端被消去的正是每个格点的局部副本交换奇态。

积分 (15) 两次可得原单切口、固定强度的四磁收支
$$
 \begin{split}
  D_0&=\int_0^\beta
           (\langle Q_B\rangle_{B^2,-A}-\langle Q\rangle_{C,-A})\,dA,\\
  D_0+\beta E_C Q
     &=\int_0^\beta (\beta-A)
        [\operatorname{Var}_{C,-A}Q-\operatorname{Var}_{B^2,-A}Q_B]\,dA .
 \end{split}                                                        \tag{16}
$$
$|E_C Q|\le C|\Gamma| q(n)/n^2$，由原反足二阶差直接给出，在固定宽比趋零。因此在高斯 Riesz 热迹下，第二式除以 $|\Gamma|$ 至少给 $c\log M/n^2$ 的下界，只在单一反足切口、固定长的参数区间发生。式 (14) 对该负向确定倾斜也成立，因为 (6) 的新增正键上盖同样适用于 $-Q$，普通双底膜仍由 Jensen 给非负的对数母函数。由此也能删去 $[0,A_1/n]$ 的原压强降幅，至多付 $C A_1^2 M^2$。

## 保持原电流底图的零场铁磁分流

还可逐时键守恒原键总强度。固定 $k$ 道时间切口，每道的原 $\beta$ 时键分成 $\beta(1-\theta)$ 的直连与 $\beta\theta$ 的换张两种键，$0\le\theta\le1/2$；其余边不动。一次实验从两张独立底图开始，另一次从真实二覆盖开始，在每个选定切口均针对该图原来的连接实施相同分流。记 $Z_{B,\theta},Z_{C,\theta}$ 为两图配分（第一项起于 $Z_B^2$），$D_\theta=\log Z_{B,\theta}-\log Z_{C,\theta}$。用原有限底膜上**相同、无偏置的两份临界无源整数流总和** $N$ 计算所有强度。令 $H$ 遍历 $N$ 的顶点分量，$m_H$ 是其经过被选时键的全部单位数，保留重数；$w_H$ 是穿任一道完整时间切口的单位奇偶。写 $z=1-2\theta$。有
$$
 \frac{Z_{B,\theta}}{Z_B^2}
     =E\prod_H\frac{1+z^{m_H}}2,\qquad
 \frac{Z_{C,\theta}}{Z_B^2}
     =E\prod_H\frac{1+(-1)^{w_H}z^{m_H}}2 .                         \tag{17}
$$
同一底边原 $N_e$ 枚单位可临时区分，直连或换张独立按两种键强度占比选。给定这些选择，以每单位尾张号为未知元，顶点无源方程在 $H$ 上可解恰当其中换张单位总数为偶。覆盖还须加原换张的 $w_H$。一旦可解解数相同，与边种类选择无关；除以原两无源流配分后只余这些奇偶条件的条件概率。每个 $H$ 内有 $m_H$ 枚独立 Bernoulli 位给 $z^{m_H}$，不同 $H$ 的位互不相交，直接得 (17)。原流的分布及图全程相同。[初始两覆盖的单位张号方程](film-pressure-bound.md#在二重覆盖上重新分配所有单位)

每个 $w_H=1$ 都有 $m_H\ge k$，且总数至多 $|\Gamma|$。对 (17) 两个未平均的乘积作逐因子比较，有
$$
    0\le D_\theta\le |\Gamma|\log\frac{1+z^k}{1-z^k}
          \qquad(0<\theta\le1/2).                                  \tag{18}
$$
对 $k=n$，选 $\theta_n=A\log n/n$，固定 $A\ge1$ 即得 $D_{\theta_n}\le C|\Gamma|/n^2$。所以能在所有新两体铁磁键的**单边强度趋于零**时读取热压强，沿途横向耦合与纵键投影总强度皆保持精确原值。也可取一枚指定切口及 $\theta=1/2$，此时 (17) 两式逐记录相等。

显式响应使用所选键的 $R_{x,j}=(s_1-s_2)(t_1-t_2)$，$s,t$ 按各图的原时键匹配；记 $R=\sum R_{x,j}$。其在两图的作用增量同为 $-\beta\theta R$。因此
$$
 D_0-D_\theta
      =\beta\int_0^\theta
          [\langle R\rangle_{B,s}-\langle R\rangle_{C,s}]\,ds .      \tag{19}
$$
这条正键路线放弃了 $Q$ 的两次时间差，改测两个副本差在一格时间上的乘积。式 (17) 恢复对原未改温真空记录的表达；式 (19) 的积分被积项仍在分流后的铁磁膜。取得所需宏观面积上盖还须控制在 $\theta\downarrow0$ 时奇绕圈分量的数目及同一分量对所选切口的单位数。

保留所有原直连而只增添正的跨层两体键，还能把费用限制在两个均趋零的耦合之间。令每层的两枚换张时键各有新增强度 $h$，$0\le h\le\beta$，记此时的交换压强为 $D^+(h)$、新增跨键的全部自旋乘积和为 $X$。将每条时键的投影总强度写为 $\beta+h$，则 (17) 可用底膜纵键 $\beta+h$ 的两独立无源流，换张位概率为 $h/(\beta+h)$。由 (18) 取 $h_*=A\beta\log n/n$，任一固定 $A\ge1$ 给 $D^+(h_*)\le C|\Gamma|/n^2$。在另一端，原 $B^2$ 上 $E_{B^2}X=0$，在原 $C$ 上每条新增键的时间距为 $n\pm1$。故
$$
 D_0-D^+(h)
    =\log E_C e^{hX}-\log E_{B^2}e^{hX}
    \le \log E_C e^{hX}
    \le C_\epsilon(1+M^{p-1+\epsilon}),
 \qquad 0\le h\le h_0=\frac{c}{L^3q(L)} .                          \tag{20}
$$
末步直接对正的跨键阵应用 (6)、(7)。因此在高斯 Riesz 热迹下，首先固定充分大的 $M$，
$$
  \liminf_{n\to\infty}
   \int_{h_0}^{h_*}
      (\langle X\rangle_{C,h}-\langle X\rangle_{B^2,h})\,dh
        \ge c M^2\log M-C M^2-C_\epsilon(1+M^{p-1+\epsilon}).        \tag{21}
$$
所用 $h$ 的整个区间收缩至零，且原铁磁键全保留，响应只含普通二点。被测跨层两点在原覆盖的尺度为半周，倾斜后它们的端点间各有一条强度 $h$ 的直接正键。故把 (21) 接回无新增键的无限真空磁化，仍需控制这类在 $n$ 增长时一起变弱的桥。

式 (21) 的磁腿差逐条非负。允许每个选中底键独有 $0\le h_e\le\beta$，在两次提升增添相同的换张强度 $h_e$。普通两层给定重叠域的正、负时间耦合为 $J_e^+=2(\beta+h_e)$、$J_e^-=2(\beta-h_e)$。其重叠律为两域零场正键 Ising 配分的乘积，保持 FKG 格条件。将某个 $h_e$ 增加 $\delta$，对已有域律的未归一似然比在两个端点均正色时为 $\cosh(2\delta)+\sinh(2\delta)G_+(i,j)$，随正域扩张增加且至少一。均负色时为 $\cosh(2\delta)-\sinh(2\delta)G_-(i,j)$，随负域缩小增加，且至多一，因为 $G_-(i,j)\ge\tanh J_e^-\ge\tanh(2\delta)$。混色时为一。该似然比于全部 $\tau$ 递增。由 FKG，新的重叠随机支配旧重叠。给定域时覆盖的相对权 $r$ 为负域中没有奇绕圈的 FK 概率；移走负域顶点或减小该负域键耦合都使 $r$ 增加。两步比较说明 $e^{-D^+}=E_{B,h}r$ 对每个 $h_e$ 均递增。求其对数偏导，利用全局两层交换对称，就得每个新增跨键
$$
                 \langle s_1 t_2\rangle_{C,h}
                            \ge\langle s_1 t_2\rangle_{B,h}.         \tag{22}
$$
这里各图用与原直连相反的那枚键定义 $s_1t_2$。相同证明适用 (19) 的守恒分流，此时 $J_e^+$ 保持原值而 $J_e^-$ 降低，给该式全部逐边差非负。具体使用的域配分对数超模性与无奇圈比较见[普通双膜的重叠域比较](film-pressure-bound.md#在原轴向磁腿上支付降温积分)。

也可将纯跨键加法的全部强度放回**未经改温**的原两无源流。令 $m_H$ 为 $H$ 中所有时间边的单位数，$t=h/\beta$，定义
$$
 W_t(m)=\frac{(1+t)^m+(1-t)^m}{2},\qquad
 S_t=\sum_{H:w_H=1}\log\coth\big(m_H\operatorname{arctanh}t\big).
$$
$0<t<1$ 时，$W_t\ge1$。在 (17) 中将 $\beta+h$ 的纵向电流权相对原值展开，因各单位基权线性增加，直接得到
$$
  E_{B^2}e^{hX}=E_{\beta}^{00}\prod_H W_t(m_H),\qquad
  e^{-D^+(h)}=
   \frac{E_{\beta}^{00}[e^{-S_t}\prod_H W_t(m_H)]}
        {E_{\beta}^{00}\prod_H W_t(m_H)} .                          \tag{23}
$$
在 (20) 的 $h\le h_0$ 上，右侧分母在所有 $n,M$ 一致有界。为证，把两层间的 $X$ 写作 $\sigma_1^\mathsf T A\sigma_2$，$A$ 为非负的正、反时间平移之和，最大行列和至多二。两独立底膜上的母函数展开全为非负系数。每层的每个偶磁矩用原二点的 Wick 配对和上盖，奇磁矩原本为零，故由两个独立、协方差 $G_B$ 的匹配 Gaussian 双线性母函数上盖。设 $V=G_B^{1/2}A G_B^{1/2}$，则
$$
             E_{B^2} e^{hX}\le \det(I-h^2 V^*V)^{-1/2}
                              \le\exp(C h^2\|V\|_{\rm HS}^2).
$$
因 $h\|V\|\le2h\chi_B\le1/2$。两次时间平移由时间平稳性与 $G_B$ 对易，从而 $\|V\|_{\rm HS}^2\le4N B_{2,B}$。底膜与二倍周期膜具有相同的行和及平方行和级数上盖，代入 (7) 中的二次项便得到常数。由于 $\prod W_t\ge1$，对原图任意 $u$ 有
$$
     \Pr^{00}_{\beta}\{S_t\le u\}\le C e^{u-D^+(h)}
                            \qquad (0<h\le h_0).                     \tag{24}
$$
在高斯 Riesz 热迹反设下，取 $h=h_0$，多数原记录的这个带真实时键**重数**的量至少是 $cM^2\log M$，小值概率的尺度上极限不超过 $C e^{-c'M^2\log M}$。对整分量顶点体积已有更直接的薄绕圈结果；(23) 额外辨认出使跨层两点响应变化的确切偶重数权。[消去大体积原绕圈之后的压强](thin-winding-pressure.md)

## 用相同覆盖边际检查完整的负耦合终点

取一枚完整时间切口，$F$ 为该切口全体有向梯度构成的向量，写
$$
 M(n)=\log E_{B_n\otimes B_n}e^{-\beta F\cdot F'},\qquad
 J(n)=\log E_{B_{2n}}e^{-\beta F^+\cdot F^-}-M(2n).
$$
(15) 给严格的
$$
       D_0(n)=J(n)+M(2n)-M(n),\qquad J(n)\ge0 .                     \tag{25}
$$
$-F^-$ 是 $F^+$ 在两切口中间的时间反射，站点或键中心的镜面皆适用。对任一 $F^+$ 的单项式 $f$，反射正性和反射 Cauchy–Schwarz 给 $E[f(F^+)f(-F^-)]\ge(E f(F^+))^2$。将核 $e^{\beta x\cdot y}$ 按多重指标展开，每项系数非负，在同一覆盖的真实边际上比较实际两份与独立两份，得 $J(n)\ge0$；第二份独立梯度可整体变号，因为原边际全局翻号对称。

若将该式中的 $J$ 单独换成两点完全匹配的 Gaussian 测试，保留相同全体单切口协方差，整个固定端点有
$$
                   0\le J_{\rm G}(n)\le C_\beta |\Gamma|q(n)/n^2.    \tag{26}
$$
这里需有严格强于 (3) 二次项的时向红外常数，以使 Gaussian 负倾斜在 $\beta$ 处也一致可积。对原单个时键写 $K(s,t)=e^{\beta st}$、$K_b(s,t)=e^{b(t-s)}K(s,t)$。令 $d_b=K^{-1/2}K_bK^{-1/2}$。其行列式为一，在 $K$ 的和、差本征基中两个非对角元互为相反数。两个对角元之差为 $(\cosh(2b)-1)/\sinh(2\beta)$。对这类实二阶矩阵，$\operatorname{tr}(d_b^\mathsf T d_b)-2$ 等于两个对角元之差的平方。故有精确的
$$
        \log\|d_b\|=\operatorname{arsinh}
                         \frac{\sinh^2 b}{\sinh(2\beta)} .
$$
在整层的时间核中插入全部 $d_{b_{xj}}$ 的张量积，两侧夹相同的零场 $K^{1/2}$ 及横向半层。沿周期应用 (3) 中的 Schatten Hölder，每层插入矩阵的算子范数即是站点范数之积。得到任意全体时键实权 $b$ 的 $\log E e^{\sum b_e F_e}\le\sum_e\operatorname{arsinh}(\sinh^2 b_e/\sinh(2\beta))$。以同方向的小倍数求二阶导数，
$$
          \operatorname{Cov}(F_{\rm 全时间边})
                 \preceq c_\beta I,\qquad
          c_\beta=\frac{2}{\sinh(2\beta)}<\frac1\beta .               \tag{27}
$$
对任意有限正温、有限截面与时间圈均成立。

令 $H=\operatorname{Cov}(F^+,F^+)$，$K_0=\operatorname{Cov}(F^+,F^-)$。反射正性给 $K_0\preceq0$；原反足二阶差给 $\|K_0\|_1=-\operatorname{Tr}K_0\le C|\Gamma|q(n)/n^2$。Gaussian 和、差两通道的协方差分别是 $H+K_0,H-K_0$。它们以及边际 $H$ 均由 (27) 上盖。对 $0\le A\le\beta$，真实协方差匹配的负梯度双线性 Gaussian 对数母函数为
$$
  -\tfrac12\log\det(I+A(H+K_0))
  -\tfrac12\log\det(I-A(H-K_0)).
$$
在 $K_0$ 与零之间沿直线积分，两个逆矩阵范数均不超过 $(1-\beta c_\beta)^{-1}$，故与相同边际的独立 Gaussian 差至多 $C_\beta A\|K_0\|_1$。非负号由 $K_0\preceq0$ 可逐项看出。取 $A=\beta$ 得 (26)。在高斯 Riesz 的超面积热迹下，尚要区分实际 $J(n)$ 超出这个同边际 Gaussian 值的份额，及实际单层热参数由 $n$ 到 $2n$ 时对 $M$ 的改动。(25) 在还没有这份区分时保留了两项。

## 原零场、同一覆盖边际的反足梯度母函数下界

在 $C=B_{2n}$ 抽一份真实零场自旋，分别在时间键层 $0\to1$ 和 $n\to n+1$ 取向量 $F^+,F^-$。再从**两次相互独立的完整 $B_{2n}$ 零场实验**各取第一枚键层的向量 $F,F'$。因此四个向量的单层边际完全相同。用这些原磁自旋直接计算两个正数，取其比以后再取对数。有
$$
 J(n)=\log
       \frac{E_{B_{2n}}\exp[-\beta\sum_{x\in\Gamma}F_x^+F_x^-]}
            {E_{B_{2n}\otimes B_{2n}}\exp[-\beta\sum_{x\in\Gamma}F_xF'_x]}
       \ ge\ \log P_\Gamma(2n),\qquad
       P_\Gamma(k)=\operatorname{Tr}e^{-kH_\Gamma}.                  \tag{28}
$$
两个指数在各自实验中均为**单次**使用。所有期望都取在原温度、原零场，不需实际改变任何边。分母没有用时间 $n$ 膜的边际。这里 $J(n)$ 是逐配置有限指数权的对数矩比，尚未拆成有限多个方差归一磁脉冲。

为证，用原横向半层与实对称时间转移，将 $T=e^{-H_\Gamma}$ 归一到最大本征值为一。单站垂直核为 $e^{\beta st}=e^{\beta}E_{k\sim N(0,\beta)}e^{ik(s-t)}$。各横点独立取 $k_x$，将固定公因子及两侧横向半层放进向量，得
$$
                   T=\int |v_k\rangle\langle v_k|\,d\gamma(k).
$$
(15) 的负终点双层核恰为 $\int (|v_k\rangle\langle v_k|)^{\otimes2}\,d\gamma(k)$。事实上原两个差 $F_1,F_2$ 的 Gaussian 因子原为 $e^{-\beta(F_1^2+F_2^2)/2}$，乘 $e^{-\beta F_1F_2}$ 后成 $e^{-\beta(F_1+F_2)^2/2}$，所以只需共用同一 $k$。对每个 $j\ge1$ 定义
$$
    L_j(k)=\frac{\langle v_k,T^{j-1}v_k\rangle}{P_\Gamma(j)}\ge0,
    \qquad \int L_j\,d\gamma=1,\qquad e^{M(j)}=\int L_j^2\,d\gamma .
$$
由 $0\preceq T\preceq I$，逐 $k$ 有 $P_\Gamma(2n)L_{2n}(k)\le P_\Gamma(n)L_n(k)$。平方积分给 $M(2n)-M(n)\le2\log[P_\Gamma(n)/P_\Gamma(2n)]$。代入 (25) 以及 $D_0=2\log P_\Gamma(n)-\log P_\Gamma(2n)$，得 (28)。

在正则 $1<p<3/2$ 的原临界支，两个热实验的真实协方差保持完全相同地用中心 Gaussian 延拓时，同一个 $J_{\rm G}(n)$ 由 (26) 至多付 $C|\Gamma|q(n)/n^2=o_M(1)$。这里负的二次倾斜在 $\beta$ 处仍与发散门槛相隔固定距离；所有插值中 Hessian 的下界为 $1-2\beta/\sinh(2\beta)>0$。实际 $J(n)$ 在固定宽比有 $\log(1+e^{-2n m_1(\Gamma)})$ 下界，在原磁化高斯 Riesz 假设下沿同一子列有 $\liminf J(n)\ge c_{2t}M^2\log M$。后式使用两倍物理时间的[真正磁热迹](finite-magnetic-entropy.md)，因此 (25) 中另一项已经受到充分控制。

若两个键层切开圆柱后弧长为正整数 $n,m$，同一真实 $B_{n+m}$ 的跨层指数矩等于
$$
    \frac{P_\Gamma(n)P_\Gamma(m)}{P_\Gamma(n+m)}
                          \int L_n(k)L_m(k)\,d\gamma(k) .
$$
与来自两份独立 $B_{n+m}$ 的相同边际指数矩 $\int L_{n+m}^2\,d\gamma$ 比较，两次用 $T\preceq I$ 即得对数比至少 $\log P_\Gamma(n+m)$。这允许将另一条弧选得远长于试验的实际时间分离；下界相应使用全周期的热迹。
