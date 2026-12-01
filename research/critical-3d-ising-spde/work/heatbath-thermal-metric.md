# 原热浴两时热响应的三角与分枝

2026-12-01，作者推导。在有限自由零场铁磁图的平稳速率一逐站热浴中，固定初态磁源 \(Y=\sum_x a_x\sigma_x(0)\)，\(a_x\ge0\)。记 \(F_i(t)=E[Y\sigma_i(t)]\)，\(C_{ij}(t)=\operatorname{Cov}(Y^2,\sigma_i(t)\sigma_j(t))\)，\(\theta_{ij}(t)=C_{ij}(t)/(2F_i(t)F_j(t))\)，只取分母正的根。所有零时三角及三维静态下界直接用[原三根响应 (A)–(D)、(4)、(5a)](rotor-three-root-response.md)。最大度至多二时，共同相并游走把零时的全部距离送到任意正时刻。在森林上，所有磁源、所有正时刻的三角成立，当且仅当正权分量都是路径。三维完整原格上的平滑磁源仍给出带显式误差的三角，以及逐条真实热键的幂次时窗。

## 分枝处的反例

取有限正权树上的 \(o\)，其相邻点含 \(i,j\) 及第三点。取 \(Y=a\sigma_o+b\sigma_j\)，\(a,b>0\)，置 \(u_l=\tanh J_{ol}\)，\(f=a+bu_j\)，\(g=au_j+b\)。待检三角与下式的非负性等价，
\[
 H(t)=F_j(t)C_{io}(t)+F_i(t)C_{oj}(t)-F_o(t)C_{ij}(t).
\]
树边符号独立，\(\eta_l=\sigma_o\sigma_l\) 的均值为 \(u_l\)。零时 \(F_o=f,F_i=u_i f,F_j=g\)，\(C_{io}=0,\ C_{oj}=2ab(1-u_j^2),\ C_{ij}=u_i C_{oj}\)，故 \(H(0)=0\)。设 \(v_x=\operatorname{sech}^2(\sum_{y\sim x}J_{xy}\sigma_y)\)，\(d_x=\mu v_x\)。用 \(\nabla_x k=[k(\sigma^{x,+})-k(\sigma^{x,-})]/2\)，速率一热浴的 Dirichlet 型为 \(\sum_x\mu[v_x\nabla_x k\nabla_x l]\)。因此 \(F'_x(0)=-a_xd_x\)，且
\[
 (C'_{io},C'_{oj},C'_{ij})(0)
 =-2ab\big(\mu[v_o\eta_i\eta_j],\,d_o+d_j,\,u_i d_j\big),\qquad
 H'(0)=-2abg\big(\mu[v_o\eta_i\eta_j]+u_i u_jd_o\big).
 \tag{1}
\]
最后一个 \(C'\) 用到 \(v_j\) 仅依赖 \(j\) 的入射边符号，因而与 \(\eta_i\) 独立。

以公平独立 \(\epsilon_l\) 写 \(T=\sum_{l\ne i,j}J_{ol}\epsilon_l\)，\(B_\pm=J_{oi}\pm J_{oj}\)。树边符号按 \(\exp(\sum_l J_{ol}\epsilon_l)/\prod_l\cosh J_{ol}\) 重加权。乘 \(v_o\) 后，对偶函数可将分子替换为 \(\operatorname{sech}(\sum_lJ_{ol}\epsilon_l)\)。对两枚指定符号求和，(1) 最后括号恰为
\[
 \frac{E\!\left[\cosh T\left(
 \frac{\cosh^2 B_+}{\cosh^2 B_++\sinh^2 T}
 -\frac{\cosh^2 B_-}{\cosh^2 B_-+\sinh^2 T}\right)\right]}
      {2\cosh J_{oi}\cosh J_{oj}\prod_l\cosh J_{ol}} .
\]
第三条正边使 \(P(T\ne0)>0\)，上式严格为正。特别地，在立方格中取中心与三枚坐标正向邻点的诱导自由子图，所有边同为 \(J>0\)，写 \(u=\tanh J\)，则
\[
 H'(0)=-4abg\,\frac{u^4(1-u^2)^2}{1+3u^2}<0.                         \tag{2}
\]
该四站图可取原三维临界耦合。在此图 \(\mu[v_o\eta_i\eta_j]=(\operatorname{sech}(3J)-\operatorname{sech}J)/(4\cosh^3 J)<0\)，故三条 \(C\) 在充分小的正时间全为正。固定这样的 \(t\) 后，可由连续性给其余各站加小正源。式 (2) 适用于该自由子图，在完整立方格上移除外部边会改变动力。

非均匀耦合甚至容许一条实际热响应变负。在同一三枝星取 \(J_{oi}=J_{oj}=K>0\)，第三边 \(L>2K+\operatorname{arcosh}\sqrt2\)。此时
\[
 \mu[v_o\eta_i\eta_j]
 =\frac{\operatorname{sech}(L+2K)+\operatorname{sech}(L-2K)-2\operatorname{sech}L}
        {4\cosh^2K\cosh L}>0,
\]
因为 \(\operatorname{sech}\) 在这一段严格凸。故 \(C_{io}(0)=0,\ C'_{io}(0)<0\)。这给出了同一原热浴中两枚不同原键由零协方差走到负值的例子。

## 磁源与端根任意分离的反例

固定任意整数 \(d\ge1\)。从 \(o\) 引出测叶 \(i\)、测根 \(j\) 及长 \(d\) 的臂 \(x_1,\ldots,x_d\)，再从 \(j\) 接长 \(d\) 的臂 \(y_1,\ldots,y_d\)。可取 \(o=0,\ i=e_1,\ j=e_2,\ x_s=s e_3,\ y_s=(s+1)e_2\)，使用诱导自由子图。所有边同为 \(J>0\)，只在两个远端放源 \(Y=a\sigma_{x_d}+b\sigma_{y_d}\)。源到三枚被测根的最小距离是 \(d\)。仍取同一个中根 \(o\) 的 \(H\)，记 \(u=\tanh J,\ k=u/(1+u^2),\ p_d=u k^{d-1},\ g=F_j(0)=u^d(au+b)\)。则
\[
 H^{(r)}(0)=0\quad(0\le r\le d),\qquad
 H^{(d+1)}(0)=-4abg\,p_d u^{d+4}\frac{(1-u^2)^2}{1+3u^2}<0.           \tag{2a}
\]
所以对每个指定分离距离，未经换律的单条原路径在充分小正时都违反普通三角。

以 \(L\) 记原生成元。沿臂的条件均值从末叶向内跨一步的系数为 \(u\)，从任一内点向内为 \(k\)。对初源的 \(r+1\) 阶导，在前 \(r\) 次把 \(L\) 移到初源，第 \(r+1\) 次取与端读数的负 Dirichlet 型。若 \(r<d\)，初源尚未传播到任何端根，所得 \(F,C\) 导数皆为零。若 \(r=d\)，每次都向内走一格才赶得到端根。在模掉一切仅依赖 \(\{i,o,j\}^c\) 的函数后，精确有
\[
 L^dY=p_d(a\sigma_o+b\sigma_j),\qquad
 L^dY^2=2ab p_d(\sigma_o\sigma_{y_d}+\sigma_{x_d}\sigma_j).
\]
第二式来自每次只更新一枚自旋，故恰有一条磁腿能到端根。零时静态量等于把源合并为 \(au^d\sigma_o+bu^d\sigma_j\) 的量，因为剩余臂的符号串独立。此处 \(F^{(d+1)}_o=-a p_dd_o,\ F^{(d+1)}_j=-b p_dd_j,\ F^{(d+1)}_i=0\)。三条 \(C^{(d+1)}\) 恰为 (1) 第一式的 \(p_d u^d\) 倍，额外的 \(u^d\) 来自另一条未动的远臂。代回 \(H\)，得到 \(-2abg p_d u^d[\mu(v_o\eta_i\eta_j)+u^2d_o]\)，即 (2a)。若在 \(o\) 的空方向经一条桥边另挂任意有限自由三维块，也仍有严格负的首项。零场桥边的符号独立于其它臂，故保留上式并用 (1) 的一般正括号。其余三维块可含任意回路。

## 路径和环上的共同游走

当所有正权度数至多二时，条件均值 \(\mu(\sigma_i\mid\sigma_{\ne i})\) 对左右两邻点线性。若两边为 \(J_-,J_+\)，左系数为 \([\tanh(J_-+J_+)+\tanh(J_--J_+)]/2\)，右系数交换左右，端点仅有系数 \(\tanh J\)。以此作矩阵 \(D\) 的非对角元素，对角置 \(-1\)，则 \(F(t)=e^{tD}Ga\)。对不同的 \(i,j\)，更新两根只动其中一根，碰到时出现的 \(\sigma_i^2=1\) 的协方差为零。因此 \(\dot C_{ij}=\sum_x D_{ix}C_{xj}+\sum_xD_{jx}C_{ix}\)，对角恒为零。只用包含源的分量，其上 \(F\) 始终严格正。

固定终时 \(T\)。从所有被测根同时启动一套相并游走，过程年龄 \(s\in[0,T]\) 从 \(i\) 跳到 \(x\ne i\) 的率为 \(D_{ix}F_x(T-s)/F_i(T-s)\)。各点各有独立箭头时钟，根相碰后永远同走。以 \(\Xi_i\) 记从 \(i\) 出发在年龄 \(T\) 的终点。精确有
\[
       \theta_{ij}(T)=E[\theta_{\Xi_i,\Xi_j}(0)].                      \tag{3}
\]
事实上，将 \(\dot C\) 除以 \(2F_iF_j\) 并用 \(\dot F=DF\)，第一根贡献为 \(\sum_{x\ne i}D_{ix}(F_x/F_i)(\theta_{xj}-\theta_{ij})\)，第二根同理。这恰是终值 \(\theta(0)\) 通过上述相并过程的后向方程，碰到后的收益恒为零。由同一随机映射 \(\Xi\) 同时拉回每条边，每份样本都服从原静态三角，取期望即可。此证明覆盖任意非均匀的单环。不同分量之间的 \(\theta\) 等于一。结合 (1) 即得森林上的刻画。

在路径上还有一个等号。对 \(u<v,\ i<j\)，树边的独立符号给 \(\operatorname{Cov}(\sigma_u\sigma_v,\sigma_i\sigma_j)=\det G_{(i,j),(u,v)}\)，包括共享端点。当磁源仅在 \(u,v\) 时，顺序两根的零时 \(\theta_{ij}\) 等于 \(p_j-p_i\)，其中 \(p_i=a_vG_{iv}/F_i(0)\)。相邻步及相并保持任意三个游走的弱次序，故 (3) 使中根三角在每个时刻都取等号。

## 三维原钟的局部误差

在原临界正平台沿用 \(N=R^3,\ h=\chi_R/N,\ a_*=\max a_x\le C/\sqrt{N\chi_R}\)，有 \(\sup_x F_x(0)\le C\sqrt h\)，所测各根 \(F_i(0)\ge c\sqrt h\)。以下先在足够大的自由盒工作，各传播常数与外盒无关。固定微观时间可直接得到
\[
 |\theta_{ij}(t)-\theta_{ij}(0)|\le C(e^{Ct}-1)/\chi_R,\qquad
                       e^{Ct}-1\le c\chi_R.                             \tag{4a}
\]
事实上，\(-\dot F_i=\sum_xa_x\mu[v_x\nabla_xP_t\sigma_i]\ge0\)，而
\(-\dot C_{ij}=2\sum_xa_x\mu[Y_{\ne x}v_x\nabla_xP_t(\sigma_i\sigma_j)]\)，其中 \(Y_{\ne x}=Y-a_x\sigma_x\)。对任意函数 \(k\)，在 \(\sigma_y=\pm\) 下作单调耦合，站点 \(z\) 的分歧概率恰为 \(G_{yz}\)，故 \(|\mu(Y_{\ne x}k)|\le\frac12\sum_zF_z(0)\operatorname{osc}_z k\)。从一个或两个被测根逆读提议时钟，遇到更新就以所有邻点替换该根，得到初态可能影响读数的集合 \(A_t\)；其大小由有界分枝率过程支配，\(E|A_t|^2\le Ce^{Ct}\)。对 \(g=\sigma_i\) 或 \(\sigma_i\sigma_j\)，\(\|\nabla_xP_tg\|_\infty\le P(x\in A_t)\)，两处不同差分的范数至多 \(P(x,y\in A_t)\)。\(v_x\) 只读相邻点，故 \(\sum_{x,y}\operatorname{osc}_y(v_x\nabla_xP_tg)\le Ce^{Ct}\)。积分得到 \(|\Delta F_i|\le Ca_*(e^{Ct}-1)\)，\(|\Delta C_{ij}|\le Ca_*\sqrt h(e^{Ct}-1)\)，归一即为 (4a)。

要处理增长的时间，取同一 \(g\) 的一或两个根的半径 \(\ell\) 立方邻域并为 \(U\)，只更新 \(U\) 内的半群记 \(P_t^U\)。已有[原热浴的局部半群比较，(3) 的证明](release-increment.md)给出
\[
 \|(P_t-P_t^U)g\|_2\le Ce^{-c\ell}+Ce^{-c\ell^2/(1+t)}.
 \tag{4}
\]
对任意固定 \(M\)，取 \(\ell=\lceil C_M[\log(2+R)+\sqrt{(1+t)\log(2+R)}]\rceil\)，取足 \(C_M\) 可令最终归一后的余项至多 \(R^{-M}\)。\(Y,Y^2\) 有一致二阶矩。设 \(S=\partial^+U,\ Z=\sum_{x\in U}a_x\sigma_x,\ W=Y-Z\)，\(g^\Delta=(P_t^U-I)g\)。它只读 \(U\cup S\)，给定外界的均值为零。故 \(W,W^2\) 与 \(g^\Delta\) 正交，且由空间 Markov 性，
\[
 \mu[W Z g^\Delta]
 =\mu\!\left[E(W\mid S)\operatorname{Cov}(Z,g^\Delta\mid S)\right].
 \tag{5}
\]
依次揭示 \(S\) 的自旋。每步 \(E(W\mid\cdot)\) 的鞅差方差是条件协方差 \(\operatorname{Cov}(W,\sigma_x\mid\cdot)^2\) 除以尚未揭示的自旋方差，后者由有限能量一致下界。任意已揭示符号的外场比较及 GKS 给 \(0\le\operatorname{Cov}(W,\sigma_x\mid\cdot)\le F_x(0)\)。因此 \(\|E(W\mid S)\|_2\le C\ell\sqrt h\)。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243)

给定 \(S\)，用吸引性与 FKG。递增 \(Z\) 与未来递增函数的协方差非负。对单根 \(p\)，\(\operatorname{Cov}(Z,\sigma_p(t)\mid S)\) 对时间递减，因为其导数是 \(-\mathcal E_S(Z,P_t^U\sigma_p)\)。其零时值至多 \(a_*\sum_{x\in U}G_{xp}\le Ca_*\chi_{C\ell}\)。最后一步即使两根相隔很远也成立。离根 \(O(\ell)\) 的盒直接纳入中心盒，更远的盒由轴向二点单调性及原比较 \(G(z)\le C G(\lfloor |z|_\infty/C\rfloor e_1)\) 上盖为 \(C\chi_{C\ell}\)。对双根用 \(\sigma_i+\sigma_j\pm\sigma_i\sigma_j\) 同为递增，分别在时刻零及 \(t\) 应用，得 \(|\operatorname{Cov}(Z,g^\Delta\mid S)|\le Ca_*\chi_{C\ell}\)。同时 \(|\mu[Z^2g^\Delta]|\le2\mu Z^2\le C a_*^2\ell^3\chi_{C\ell}\)。[原二点的轴向比较及红外上界](spatial-field-screen.md)

单根只须 \(Z\) 项。结合 (4)–(5)，归一前 \(F\) 的局部误差至多 \(Ca_*\chi_{C\ell}\)，\(C\) 的局部误差至多 \(C(a_*\chi_{C\ell}\ell\sqrt h+a_*^2\ell^3\chi_{C\ell})\)。用零时 \(0\le\theta\le1\) 及 \(a_*/\sqrt h\le C/\chi_R\)，若 \(\chi_{C\ell}/\chi_R\) 充分小，则
\[
 \max_{i,j}|\theta_{ij}(t)-\theta_{ij}(0)|
 \le C\left(\frac{\ell\chi_{C\ell}}{\chi_R}
           +\frac{\ell^3\chi_{C\ell}}{\chi_R^2}\right)+R^{-M}
 \le C'\frac{\ell^3}{\chi_R}+R^{-M}\quad(\ell^2\le\chi_R).
 \tag{6}
\]
末步用了三维红外 \(\chi_{C\ell}\le C'\ell^2\)。因此两时三角的加性亏损至多三倍 (6)。在 \(p_*<p<3/2\) 的严格记录上，\(\chi_R/R\) 至少按正幂增长。取
\[
 0\le t\le c\,(\chi_R/R)^{2/3}/\log(2+R)
 \tag{7}
\]
并令 \(c>0\) 充分小，(6) 小于[平台逐键静态下界 (4)](rotor-three-root-response.md)的一半。故每一条平台近邻键在这一时窗有 \(C_{ij}(t)\ge c'\chi_R/R^4\)，同轴 \(\asymp R^3\) 条键的实际热响应和至少 \(c''\chi_R/R\)。这里 \(Y\) 的支撑包含被测近邻。

若磁源支撑与被测根相隔 \(d\)，在 (4) 取 \(\ell\asymp d\) 且 \(U\) 避开磁源。则 \(Y,Y^2\) 及两枚初磁源的乘积 \(Y_A Y_B\) 都与 \(g^\Delta\) 严格正交。因此原[分离双磁窗与同轴走廊 (5a)](rotor-three-root-response.md)在真实速率一热浴满足
\[
 \operatorname{Cov}\!\left(Y_A(0)Y_B(0),\sum_{ij\in E_R}
                              \sigma_i(t)\sigma_j(t)\right)
 \ge c\chi_R/R,\qquad 0\le t\le c'R^2/\log(2+R).                      \tag{8}
\]
取小 \(c'\) 使每键的误差为任意所需负幂，即可对 \(O(R^3)\) 条键相加。在同样分离且 \(F_i(0)\ge c\sqrt h\) 的根上，三角误差也可取任意预定负幂，时间常数随所取幂次。

## 两支真旋子桥的终端读数

从一份原初态 \(\sigma\sim\mu\) 独立运行两份[原旋子桥向前半段 (1)–(3)](rotor-critical-bridge.md)，每站独立掷一次公平币，在相同年龄 \(0\le t\le s_0\) 读取所选分支的真实硬自旋。这个协议在同一实验中定义所有根以及所有端对。记其读数为 \(\bar F,\bar C\)，置 \(c=\cosh(2t),\ z=\tanh(2t),\ r_A=\sqrt{\mu(\sigma^A)/\mu(\sigma)},\ b_A=\mu r_A\)。写 \(F_j^{\setminus i}=\mu_{\Lambda\setminus i}[\sigma_j\sum_{x\ne i}a_x\sigma_x]\)，删除时用自由边界。对 \(i\ne j\) 有
\[
 \frac{\bar F_i}{c}=F_i(0)-z a_i b_i,\qquad
 \frac{\bar C_{ij}}{c^2}=C_{ij}(0)
    -2z\big[a_i b_i F_j^{\setminus i}+a_j b_j F_i^{\setminus j}\big]
    +2z^2 b_{ij}a_i a_j.                                               \tag{9}
\]
事实上，给定中点，单支上的终端积除以 \(c^2\) 为 \(\sigma_i\sigma_j[1-z(r_i+r_j)+z^2r_{\{i,j\}}]\)。异支时末项中的 \(r_{\{i,j\}}\) 变为 \(r_i r_j\)。\(\mu r_{\{i,j\}}\) 删掉 \(\{i,j\}\) 的割边，内部仍有 \(+J_{ij}\)，\(\mu r_i r_j\) 有相同外部和总质量 \(b_{ij}\)，内部成为 \(-J_{ij}\)。两者等量混合后内部正好是两个独立公平自旋，与外部独立。单删站的符号同样公平独立。对这些测度积分原始 \(Y,Y^2\) 即得 (9)。

因此只要被测根都避开初态磁源，所有 \(\bar\theta_{ij}=\theta_{ij}(0)\) 精确成立，含相邻端对。(8) 的静态走廊预算在该协议中恰乘 \(c^2\)。若允许根与磁源重合，由 \(b_A\le1,\ F_j^{\setminus i}\le F_j(0)\) 及 (9)，固定桥段上 \(|\bar\theta_{ij}-\theta_{ij}(0)|\le C z(a_i/F_i(0)+a_j/F_j(0))\)，在平台至多 \(C z/\chi_R\)。若两根强制读同一分支，磁源避开根时单支的 \(\bar C_{ij}/c^2\) 另有接触修正 \(-z^2 b_{ij}\tanh J_{ij}[\mu Y^2-\mu_{\Lambda\setminus\{i,j\}}Y^2]\)。这给出了更改终端取样对真正相邻热键的确切影响。两支从同一原平衡磁源发出，(6)–(8) 则均只使用一条平稳原热浴路径。
