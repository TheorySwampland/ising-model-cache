# 重叠标签的纯场 Poisson 校正与两个不同格点的时间代价

2026-11-30，作者推导。上一份三个分离窗的 Poisson 试探，在每个根的瞬时梯度上留下单层条件涨落，总方差至少为 \(c\chi_R\)。下面给出一个能精确消去这项涨落的后验散度试探。校正只需求解两份独立原 Langevin 的 Poisson 方程，真实标签仅作为已知系数进入。它保留对每个纯观测量的分子，且没有同一格点重复出现的费用。新费用是两个不同物理格点的对称响应，其关于任一单层的条件均值均为零。只准使用一格的私有高斯坐标时，这一校正有可证的障碍。[原实验与单层方差下界 (15)–(19)](overlap-posterior-clock.md)

## 只用原动力求解的校正

先在有限自由盒中使用固定站点系数 \(a_*>0\) 的原局域连续提升，标量生成元取非负号 \(H\)。两层零场平衡律为 \(\mu_0=\mu\otimes\mu\)，生成元 \(H_0=H\otimes I+I\otimes H\)。记 \(m_i^a=\tanh[(Q_0^{\mathsf T}z^a)_i]\)、\(u_i=m_i^1m_i^2\)、\(D_i g=\nabla u_i\cdot\nabla g\)。令 \(H_h\) 来自保留真实同格竖键 \(h_i\) 的后验势，以 \(d_h^*\) 记梯度在该平衡律中的伴随。观测格为 \(Q\)，\(N=R^3,\ J=\chi_R^2/N,\ u^2=\chi_R/N,\ s=t_R/J\)。观测为 \(h_i=s q_i^*+\sqrt{s}\,Z_i\)，其中 \(q^*\) 来自两层独立真实自旋。给定全部零场坐标 \(z\)，各处 \(h_i\) 独立。令 \(\nu_s=[N(s,s)+N(-s,s)]/2\)，则其条件密度相对 \(\nu_s\) 为 \(1+\eta_i u_i\)，其中 \(\eta_i=\tanh h_i\)。定义

\[
 w_i=\frac{\eta_i}{1+\eta_i u_i},\qquad
 k_i=E[w_i^2\mid z]=E_{\nu_s}\frac{\eta^2}{1-\eta^2u_i^2}.
 \qquad E[w_i\mid z]=0,\quad c s\le k_i\le C s\quad(0<s\le1).
                                                                        \tag{1}
\]

纯坐标边际正是 \(\mu_0\)。最后一界可用 \(E_{\nu_s}\eta^2\le k_i\le E_{\nu_s}\sinh^2h\)。以下各项在固定盒上先取光滑试探，再作能量闭包。每个此类有限盒都有正的、可依赖盒的谱隙，零均值的纯逆写作 \(H_0^{-1}a=\int_0^\infty e^{-vH_0}a\,dv\)。

取不读标签的种子 \(g\)，令 \(X_i=D_i g\)。对每格取任意纯向量场 \(V_i(z)\)。在真后验的散度中试

\[
       \mathcal V_h=\nabla g+\sum_{i\in Q}w_i V_i .
\]

由于 \(E[\mathcal V_h\mid z]=\nabla g\)，每个纯读数 \(f\) 的配对精确为 \(E[f\,d_h^*\mathcal V_h]=\langle f,H_0g\rangle_0\)。写 \(D_j[V_i]=\nabla u_j\cdot V_i\)。由 \(\nabla w_i=-w_i^2\nabla u_i\) 和 \(d_h^*=d_0^*-\sum_j w_jD_j[\cdot]\)，得到逐构形恒等式

\[
 d_h^*\mathcal V_h
  =H_0g+\sum_iw_i(d_0^*V_i-X_i)
       -\sum_{i<j}w_iw_j\{D_j[V_i]+D_i[V_j]\}.                         \tag{2}
\]

同点项在微分时已精确消去。给定 \(z\)，不同的单点项、不同的无序点对项、以及这两个阶数之间均正交。因此

\[
 \begin{split}
 \mathcal B(\mathcal V)
 :=E[(d_h^*\mathcal V_h)^2]
  ={}&\|H_0g\|_2^2+\sum_i E_0[k_i(d_0^*V_i-X_i)^2]\\
    &+\sum_{i<j}E_0[k_i k_j\{D_j[V_i]+D_i[V_j]\}^2],\\
 E\,\operatorname{Var}_{\rho_h}(f)&\ \ge\
              |\langle f,H_0g\rangle_0|^2/\mathcal B(\mathcal V).
 \end{split}                                                           \tag{3}
\]

最后一步用每份标签下 \(d_h^*\mathcal V_h\) 的零均值和 Cauchy–Schwarz。该向量场一般不是梯度，但在每个有限后验中可取标量 \(H_h^{-1}d_h^*\mathcal V_h\)，其梯度具有相同散度，作用于真实的同一扩散。计算 (2)–(3) 并不需要求这个后验逆。若额外要求试探完全不读标签，则 (2) 中的 \(w_i\) 不能直接用作试探系数。

现在取 \(g=g_L=\int_L^\infty P_v^0(F\otimes G)\,dv\)，其中 \(F,G\) 是分别属于两层、远离 \(Q\) 并互相分开的两个正磁源，\(L=\alpha R^2\) 可取固定小 \(\alpha>0\)。对 \(f_R=\chi_R^{-1}\sum_{i\in Q}\psi_i u_i\)，已有 \(\langle f_R,H_0g\rangle_0\ge c\)、\(\|H_0g\|_2\le C\)。取 \(e_i=E_0 X_i\)，已有 \(\sum e_i^2\le CJ\)。以 \(E_a\) 表对第 \(a\) 层的纯平衡积分。给 \(V_i\) 有两种直接的纯方程选择，

\[
 \begin{array}{ll}
 V_i=\nabla H_0^{-1}(E_1X_i+E_2X_i-2e_i)
    &\text{去掉两枚单层条件均值的中心部分},\\[2mm]
 V_i=\nabla v_i,\quad v_i=H_0^{-1}(X_i-e_i)
    &\text{去掉整枚中心化方向涨落}.
 \end{array}                                                           \tag{4}
\]

第一行只需分别运行两个单层 Poisson 时钟。此时 \(X_i-d_0^*V_i=e_i+(I-E_1)(I-E_2)X_i\)。第二行使该差直接等于 \(e_i\)。种子在两层分别反演时都是奇函数，故 \(X_i,v_i\) 在两层分别为偶函数。两种选择所产生的 \(D_j[V_i]+D_i[V_j]\) 在两层分别是奇函数，给定任一完整原层后其条件均值恰为零。于是上次证明 \(c\chi_R\) 本底的那项无法在新点对费用中作为单层条件均值重现。特别地，第二行只需

\[
 s^2\sum_{i<j}
    \|D_j H_0^{-1}(X_i-e_i)+D_i H_0^{-1}(X_j-e_j)\|_2^2\le C           \tag{5}
\]

即可留下固定的后验方差。如果重构使 \(\delta_R=E\operatorname{Var}_{\rho_h}f_R\to0\)，则 (3) 反过来迫使 (5) 的左端至少为 \(c/\delta_R\)，因为 \(\sum k_i e_i^2\le Ct_R\)。这里是同一出发构形上两种根点次序的和，不能把平方擅自分配给两种次序。式 (5) 的尺度一致上界仍未取得。

## 两条独立续程所测的时间条件

令 \(\bar X_i=X_i-e_i\)，在 (4) 第二行改用 \(v_i=(H_0+\lambda)^{-1}\bar X_i\)，其中 \(\lambda>0\)。由 (1) 以及逐构形的 \(\sum_j(D_j v)^2\le C|\nabla v|^2\)，(3) 的分母由下式上盖，

\[
 C(1+t_R)+Cs\sum_i
 \left\{\left\|\frac{\lambda}{H_0+\lambda}\bar X_i\right\|_2^2
        +s\left\langle\bar X_i,
          \frac{H_0}{(H_0+\lambda)^2}\bar X_i\right\rangle_0\right\}.   \tag{6}
\]

取 \(\lambda=s\)，括号两项之和恰为 \(\langle\bar X_i,s(H_0+s)^{-1}\bar X_i\rangle_0\)。所以重构给出一个比单时方差更强的必要条件，

\[
 s^2\int_0^\infty e^{-s v}
        \sum_{i\in Q}\operatorname{Cov}_0(X_i(z_0),X_i(z_v))\,dv
                    \ge c/\delta_R .                                   \tag{7}
\]

其中 \(z_v\) 运行两个独立原 Langevin。也可从同一纯平衡初态独立运行两条续程，各走 \(v/2\)，在两条末态读取 \(\bar X_i\) 后相乘，由可逆性恰好得到被积函数。每个 \(X_i\) 内部仍只读年龄至少 \(L\) 的原响应。独立续程在这里测量一个真正的二时算子。若给原试探附加一份完全独立的平衡系统和独立生成元 \(H'\)，对任何扩展标量试探 \(a\) 按该系统取均值得 \(\bar a\)。则 \(E'[(H_0+H')a]=H_0\bar a\)、\(E'D_i a=D_i\bar a\)。Jensen 保留分子并降低未校正的两种平方费用，因此只增加独立辅助样本本身不能代替 (2) 中的散度校正。

这也给出有限物理频率的界。取独立的指数滞后，速率为 \(\omega>0\)。在 (3) 的左端改用 \(E\langle f,H_h(H_h+\omega)^{-1}f\rangle_{\rho_h}\)，即两次真实平稳读数之差的均方半值。在分母增加
\[
 \omega E\|\mathcal V_h\|^2
 =\omega\left(\mathcal E_0(g)+\sum_iE_0[k_i|V_i|^2]\right)
\]
即可。事实上将 \(\mathcal V_h\) 投影到后验梯度空间保持散度，梯度能量至多为原向量范数平方，再用物理半群的变分公式。若在 (6) 取 \(\lambda=s+\omega\)，新增项连同原两笔校正至多由
\[
 C\omega\mathcal E_0(g)+Cs\sum_i
       \left\langle\bar X_i,
        \frac{s+\omega}{H_0+s+\omega}\bar X_i\right\rangle_0
\]
支付。这个时间截断可以在原动力的两条独立续程上直接施行。[正物理频率处的半群变分式](overlap-posterior-clock.md)

还可继续消去一个完整阶数。记 \(w_I=\prod_{i\in I}w_i\)，则

\[
 d_h^*(w_I\nabla v)=w_I H_0v-\sum_{j\notin I}w_{I\cup\{j\}}D_jv .
                                                                         \tag{8}
\]

在 (4) 的零质量全校正中，令 \(Z_{ij}=D_jv_i+D_iv_j\)。因前述奇偶性，\(E_0Z_{ij}=0\)。将 \(\sum_{i<j}w_iw_j\nabla H_0^{-1}Z_{ij}\) 加入试探，就把二阶费用精确移到三个互异格点的对称响应。任意固定阶均可按同一公式迭代，在取逆前减去该阶纯均值。若将所有非空子集都做完，留下的常数是 \(H_0g\) 与这些 \(u_i\) 的联合累积量。事实上固定 \(h\) 的散度均值为零，乘回 \(\prod_i(1+\eta_i u_i)\) 的归一化前密度，系数满足
\[
 E_0[(H_0g)\prod_{i\in I}u_i]
    =\sum_{\varnothing\ne B\subset I}e_B E_0\prod_{j\in I\setminus B}u_j ,
\]
这里和包括 \(B=I\)，是带一个标记的矩–累积递推。对本稿的种子，标记是位于真实时差 \(L\) 的两层外窗磁化乘积，其余格点在零时读取。只出现一次的标记可以用 \(P_L^0(F\otimes G)\) 取代，故这些系数也都是原动力的混合时刻累积量。这个有限恒等式没有给出阶数增长时的尾界。式 (5)–(7) 只用一次校正，无需对该级数求和。[相异标签的连通系数及既有阶数界](overlap-marked-chaos.md)

## 截断太早时仍有可测的根自相关

对 (4) 第二行的带质量试探，(3) 的单点费用本身给出限制。设 \(1\ll\tau=1/\lambda\ll\chi_R\)，则在上述严格记录的充分大自由盒中

\[
 \sum_{i\in Q}\left\|\frac{\lambda}{H_0+\lambda}\bar X_i\right\|_2^2
                 \ge cJ\sqrt{\chi_R/\tau}-CJ .                         \tag{9}
\]

复述所需的纯态输入。在 \(Q\) 的一个固定内立方 \(Q'\) 取 \(D=(Nu)^{-1}\sum_{j\in Q'}m_j\) 于单层。在至少 \(cN\) 个根上，交换层号后可取
\[
 E_1 X_i=m_i U_i+B_i,\quad B_i\ge0,\quad
 U_i\text{ 递增且为奇函数},\quad
 \langle U_i,D\rangle\ge cu,\quad \|U_i\|_4\le Cu .
\]
这里 \(U_i=\int_L^\infty[-\partial_v\langle P_vF,m_i\rangle]P_vG\,dv\)，非负的 \(B_i\) 来自另一层的梯度。[这组根及正项的构造 (19)](overlap-posterior-clock.md)

原水平 Langevin 从每个固定初态出发的转移律保持关联。取足够小步长的 Euler 逼近，漂移的非对角导数非负，对角导数下有固定界。更新对先前坐标及本次独立高斯增量均递增，归纳及强收敛即得这一性质。[扩散保序与正关联](https://doi.org/10.1007/BF01312211)因此
\[
 P_\tau(E_1X_i)\ge (P_\tau m_i)(P_\tau U_i).
\]
又 \(\mathcal E(D)\le C/\chi_R\)，故 \(\|P_\tau D-D\|_2=o(1)\)，给出 \(\langle P_\tau U_i,D\rangle\ge c'u\)。四阶矩收缩和对称性使 \(P_\tau U_i\ge c''u\) 有固定正概率。纯平衡本身满足 FKG，因而将这个递增事件与 \([(P_\tau m_i)_+]^2\) 配对，得
\[
 \|P_\tau E_1\bar X_i\|_2^2
     \ge c u^2 \|P_\tau m_i\|_2^2-Cu^4 .                               \tag{10}
\]
\(E_1\) 与纯双层演化对易，且 \(\lambda/(x+\lambda)\ge e^{-x/\lambda}\)，所以 (10) 确为 (9) 左端相应项的下界。

最后只需原单层的局部二时下界。在无限平移不变态令 \(D_r=|B_r|^{-1}\sum_{j\in B_r}m_j\)。独立给定连续坐标的自旋使异点上 \(E m_i m_j=G_c(i,j)\)，对角差至多一，故 \(\operatorname{Var}D_r\ge c\chi_r/r^3\) 及 \(\mathcal E(D_r)\le C/r^3\)。取 \(r=\lceil K R\sqrt{\tau/\chi_R}\rceil\)，固定充分大的 \(K\)。滑动尺度界 \(\chi_r\ge c(r/R)^2\chi_R\) 使 \(\chi_r\ge C\tau\)。由平移、Jensen 和谱定理，
\[
 \|P_\tau m_i\|_2^2\ge\|P_\tau D_r\|_2^2
 \ge \operatorname{Var}D_r-2\tau\mathcal E(D_r)
 \ge c\,u^2\sqrt{\chi_R/\tau}.
\]
每个固定 \(R,\tau\) 可取足够大自由盒同时保留 \(Q'\) 各格的这项局部二时界，局域有限时传播和原自由态穷竭即可。对 (10) 求和，使用 \(Nu^4=J\)，即得 (9)。[滑动易感率与原盒归一化](coulomb-rate.md)

在 \(k_i\ge cs\) 的单点费用中，均值 \(e_i\) 与中心化谱项在纯测度下正交。故 (9) 使该费用至少为 \(c t_R\sqrt{\lambda\chi_R}-C t_R\)。若要把这项费用限制在常数量级，指数截断的纯 Poisson 记忆 \(1/\lambda\) 需要至少达到 \(c\chi_R t_R^2\)，在上述时间范围内成立。特别是在 \(t_R\gg u^{2/3}\) 时，\(\lambda\asymp s\) 的试探仍付发散单点费用。零质量全校正 (4) 恰好移去它，但此时必须支付 (5) 的不同格点费用。

同一记忆下界还覆盖确定截止与随机截止。若每根选定一份与纯轨迹独立的截止律 \(\pi_i\)，取
\[
 v_i=\int\!\pi_i(dT)\int_0^T P_v^0\bar X_i\,dv ,
\]
则单格余项的中心部分为 \(-\int P_T^0\bar X_i\,\pi_i(dT)\)。若每份截止律都在 \([0,\tau]\) 上有至少 \(\eta>0\) 的质量，其谱乘子绝对值逐频率下盖于 \(\eta e^{-\tau x}\)。式 (10) 因而给这一整类校正真实单格费用的下界 \(c\eta^2 t_R\sqrt{\chi_R/\tau}-C t_R\)，包括所有在 \(\tau\) 强制结束的正时间平均。


## 两种更受限的试探

若每枚 \(V_i\) 只沿格点 \(i\) 两层的私有站点行取值，允许系数读取全部纯坐标并使用任意长的原动力，则 \(D_j[V_i]=0\) 对 \(j\ne i\) 恒成立。固定其余行后，对两枚私有坐标分部积分给 \(E[d_0^*V_i\mid\text{其余行}]=0\)。因此不产生点对费用的这整类校正，仍有

\[
       \sum_{i\in Q}E_0[k_i(d_0^*V_i-X_i)^2]\ge cs\chi_R.             \tag{11}
\]

为证，对 (10) 以前的 \(E_1X_i=m_iU_i+B_i\) 进一步只积分第二层在 \(i\) 的私有行。写 \(J_i\) 表示这次条件均值。若 \(b_i\) 是作用于 \(i\) 的所有水平边行所给的局部场，单格条件密度正比于 \(e^{-z^2/2}\cosh(b_i+a_* z)\)，直接积分得到 \(J_i m_i=\tanh b_i\)。该格在盒内且有水平键。给定自旋后边行含非退化高斯噪声和一致有界的均值，因此 \(J_i m_i\ge c\) 有固定正概率。条件单坐标 FKG 给 \(J_i E_1X_i\ge(J_i m_i)(J_i U_i)\)。单调条件分布使 \(J_iU_i\) 在剩余坐标上递增，仍为奇函数。删去此行只改变 \(D\) 中的一项，\(\|D-J_iD\|_2\le C/(Nu)\)。故 \(J_i U_i\ge c'u\) 仍有固定正概率。剩余行的边际保留正关联，重复 (10) 的事件证明得 \(\|J_i E_1X_i\|_2^2\ge c u^2\)。这比只积分两层各自的私有行包含更少资料，因此也下盖后者的条件均值平方。对上述 \(cN\) 个好根求和即为 (11)。可行的零质量校正必须容许在不同物理格点之间传递。

另外，设完全不读标签的标量试探在两层各为一次裸坐标，即 \(g=(z^1)^{\mathsf T}Bz^2\)，\(B\) 可任意有符号、非对称及全秩。则在同一个实际连续提升中，

\[
                |\langle f_R,H_0g\rangle|
                      \le C J^{-1/2}\|H_0g\|_2 .                        \tag{12}
\]

单层线性漂移 \(Hz=z-Q_0m\) 的协方差有体积一致下界 \(cI\)。具体地，给定真实自旋及全部边行高斯噪声，每个站点的私有噪声 \(\xi_i\) 独立。第 \(i\) 项的磁化均值是 \(\tanh(b_i'+a_*\xi_i)\)，只给定自旋时，\(b_i'\) 的高斯均值、方差均有统一上界。存在 \(K<\infty\)，使 \(|b_i'|\le K\) 的概率至少一半。在这一事件上，\(\tanh(b_i'+a_*\xi_i)\) 到单格 \(\operatorname{span}\{1,\xi_i\}\) 的均方距离有统一正下界，由非线性和紧区间连续性即得。对 \(v\cdot Hz\) 在每个独立私噪上取这一正交分量，给出 \(\operatorname{Var}(v\cdot Hz)\ge c|Q_0^{\mathsf T}v|^2\)。在 \(Q_0\) 的列空间上，\(Q_0^{\mathsf T}Q_0\succeq a_*^2 I\)。正交余部则是与列空间独立的标准高斯行，线性漂移就是该行本身。这证明所需下界。

由于 \(\langle Hz,z^{\mathsf T}\rangle_\mu=I\)，计算 \(H_0g\) 的两个独立层贡献的交叉项为 \(2\|B\|_{\rm HS}^2\)。两个平方项由刚证的漂移下界合计至少为 \(c\mathcal E_0(g)\)。最后 \(\mathcal E_0(f_R)\le C/J\)，Dirichlet Cauchy–Schwarz 给 (12)。给种子另加只依一层的标量也无助于抵消旧的条件费用。对单层分别反演作奇偶投影时，\(f_R\) 只在奇–奇扇区，而 (1) 的 \(k_i\) 保持各自反演。这两项说明了真实时间积分和标签得分各承担哪一部分。三维原系统中尚缺的是经过这两步后对 (5) 的空间–时间估计。

这覆盖一类短时间的双续程试探。每层各取支撑于 \([0,T]\) 的概率律 \(\pi_a\)，用 \(A_a=\int P_v\,\pi_a(dv)\) 先演化该层的每个裸坐标，试探为 \((A_1z^1)^{\mathsf T}B(A_2z^2)\)。对单层任一 \(U=v\cdot z\)，其归一 Dirichlet 谱测度 \(x\langle U,\mathbf1_{dx}(H)U\rangle/|v|^2\) 总质量为一。一阶矩由漂移下界至少为 \(c\)，二阶矩为 \(\|\nabla H U\|_2^2/|v|^2\le C\)，因为原势的 Hessian 范数统一有界。故有固定区间 \([a,b]\subset(0,\infty)\) 承担至少固定比例的 Dirichlet 权。对 \(A_a\) 的谱乘子有 \(e^{-Tx}\le A_a(x)\le1\)，遂有 \(\|H A_a U\|^2\ge c e^{-2bT}\mathcal E(A_a U)\)。分别对两层使用，再用两层生成元的交叉平方项非负，(12) 的右端至多改为 \(C e^{bT}J^{-1/2}\|H_0g\|\)。因此即使裸坐标矩阵任意并使用两条独立的原运动，\(T=o(\log J)\) 的这整类试探也无法保留常数分子与有界纯代价。这里每层的时间滤波固定，允许两层滤波不同。

## 显式标量所需的额外两项

若试探必须以标量函数给出并且只求纯动力的逆，也能保留同一分子。令 \(S_i=H_0v_i,\ R_{ji}=D_jv_i\)，\(\rho=E_{\nu_s}\eta^2\)。取
\[
 H_0W=\sum_i(u_iS_i-R_{ii}),\qquad
 T_h=g+\sum_i\eta_i v_i-\rho W .                                       \tag{13}
\]
右侧源逐项居中，因为 \(E_0 u_iH_0v_i=E_0D_i v_i\)。条件于 \(z\) 有 \(E\eta_i=\rho u_i\)、\(E(w_i\eta_i)=\rho\)，于是 \(E[H_h T_h\mid z]=H_0g\)。它比只保持所选宏观源的配对更强，且三处势函数 \(g,v_i,W\) 都是原双层扩散中的量。

具体地，令 \(p_i=\eta_i-\rho u_i\)、\(b_i'=w_i\eta_i-\rho\)。它们给定 \(z\) 均中心化，并有 \(p_i=w_i+u_i b_i'\)。显式标量的条件涨落恰为
\[
\begin{split}
 H_hT_h-H_0g={}&
  \sum_j w_j\Big[S_j-X_j+
       \rho\Big(D_jW-\sum_{i\ne j}u_iR_{ji}\Big)\Big]
       +\sum_j b_j'(u_jS_j-R_{jj})\\
 &-\sum_{i<j}\big(p_iw_j R_{ji}+p_jw_i R_{ij}\big).
\end{split}                                                             \tag{14}
\]
这从 \(H_h=H_0-\sum_j w_jD_j\) 展开即可。每个单格和每对不同格仍在条件正交的子空间内，但同一格的 \(w_j,b_j'\) 可以相关。统一地 \(E[(b_j')^2\mid z]\le Cs^2\)，由 \(E_{\nu_s}[\eta^4/(1+u_j\eta)]\le E_{\nu_s}[\eta^4/(1-|\eta|)]\) 及方差 \(s\) 的高斯指数矩得到。取 (4) 第二行时 \(S_j-X_j=-e_j\)，旧的随机方向首项照样消失。显式标量额外支付同格的 \(b_j'\) 项，以及 \(W\) 未能把向量 \(\sum_i u_i\nabla v_i\) 完全写成梯度的误差。后者的梯度投影恰为 \(\nabla W\)。使用 (2) 的真正后验散度时无需支付这两笔，且分子不变。对于 (5) 的最简剩余费用，目前尚无常数上界。
