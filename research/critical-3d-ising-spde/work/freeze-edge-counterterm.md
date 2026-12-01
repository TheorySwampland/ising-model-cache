# 硬端的近邻反项与两步格键

2026-12-01，作者推导。取边长至少六的偶周期三维立方格，\(n\) 个点，\(\beta>0\) 固定。以 \(\mu_\beta\) 表示零场硬 Ising。沿固定所有站点方差和所有原边二点的局域四次 Langevin 流，记实际二次参数为 \(b,j\)，平衡密度正比于
\[
  \exp\!\left[-\lambda\sum_i(x_i^2-1)^2-b\sum_i x_i^2+
                                    j\sum_{ik\in E}x_ix_k\right].
\]
模长积分在符号作用中产生两步轴键和面对角键。近邻调节满足体积一致的 \(|j-\beta|\le C_\beta/\lambda\)。其首系数可只从硬自旋的三种二点函数及相应温度导数求出。对于按自身方差归一的平滑磁化，连续读数与符号读数之间的硬端一阶差只占 \(O(R^{-2}+\chi_R^{-1})\) 倍原 Binder；余下的一阶差由真实两步能量对硬磁化的热响应决定。[冻结流及原有的近邻估计 (11)](covariance-freezing.md)

## 首个反项

设 \(\delta=1/(4\lambda)\)，\(u_i=\sum_{k\sim i}\sigma_i\sigma_k\)，\(H=\sum_{ik\in E}\sigma_i\sigma_k\)，\(m=\mu_\beta H\)，\(V_H={\rm Var}_\beta H\)。定义
\[
  \bar u=2m/n,\qquad B=\sum_i(u_i-\bar u)^2,\qquad W=\mu_\beta B,
  \qquad b_0=\beta m/n-1/2 .
\]
所有这些量均用同一有限硬模型计算。固定周期图时
\[
 \boxed{\quad
     \frac{j-\beta}{\delta}\ \longrightarrow\
     j_1=\frac{\beta}{2}
          -\frac{\beta^2}{4}\frac{{\rm Cov}_\beta(H,B)}{V_H}
          -\frac{\beta W-m}{2V_H}.
       \quad}                                                        \tag{1}
\]
所有周期盒上的 \(j_1\) 一致有界。以下也将得到
\[
   b=b_0+O_\beta(\delta),\qquad |j-\beta|\le C_\beta\delta,\qquad
   |j-\beta-\delta j_1|\le C_\beta n\delta^2\quad(n\delta\le c_\beta).
                                                                     \tag{2}
\]
最后的条件保证在 \(n/\lambda\to0\) 的同时极限中，(1) 的余项仍低于首阶。关于磁化矩则有只涉及温度窗口的较宽转移条件。

## 条件模长与真实符号作用

令 \(r_i=|x_i|\)，先固定整个符号构形。单站在给定其它模长时的密度正比于 \(e^{-\lambda(r^2-1)^2-br^2+zr}\)，\(r\ge0\)，其中 \(z=j\sum_{k\sim i}\sigma_i\sigma_k r_k\)。在 \(b,j\) 的固定紧区间，下面的一维 Laplace 展开经对邻位模长平均后，余项均统一于符号及体积：
\[
 \begin{split}
 E(r_i-1\mid\sigma)&=\delta[-b-3/4+(j/2)u_i]+O(\delta^2),\\
 E((r_i-1)^2\mid\sigma)&=\delta/2+O(\delta^2),\\
 E((r_i-1)(r_k-1)\mid\sigma)&=O(\delta^2)\quad(k\ne i),\\
 E(r_i^2-1\mid\sigma)&=2\delta[-b-1/2+(j/2)u_i]+O(\delta^2).
 \end{split}                                                         \tag{3}
\]
给出余项所需的控制。固定邻位时令 \(y=r^2-1\)，其密度相对于 \(y>-1\) 上的 \(e^{-\lambda y^2}dy\) 有光滑局部因子 \((1+y)^{-1/2}e^{-by+z(\sqrt{1+y}-1)}\)。在 \(|y|\le1/2\) 对分子及分母展开到三阶，积分所有奇次项为零，\(E_{\rm G} y^2=2\delta\)，四次余项为 \(O(\delta^2)\) 乘 \(C(1+|z|)^C e^{C|z|+Cz^2/\lambda}\)。分母由 \(|y|\le\lambda^{-1/2}\) 的积分下盖，除法只额外付 \(C e^{C|z|/\sqrt\lambda}\)。区域外在 \(r\) 坐标可用 \(|r-1|\le |r^2-1|\) 和 Young 不等式吸收 \(z(r-1)\)，余项指数小，允许相同的 \(z\) 因子。由此单站的前三种读数 \(r-1,(r-1)^2,r^2-1\) 分别有 (3) 中的条件展开，其中 \(ju_i\) 暂换成 \(z\)。同样给 \(E[|r-1|^{2l}e^{A r^2}\mid\text{邻位}]\le C_{l,A}\delta^l e^{C_A|z|+C_Az^2/\lambda}\) 于固定 \(l,A\)。

这些因子可在实际条件模长上积分。此处和下一节的 FK 键图中都有统一的一站指数矩。具体地令 \(M_k=\max_i E r_i^{2k}\)，在任一给定符号或给定 FK 图上作径向分部积分，用 \(r_i^{2k+1}\) 乘对数密度导数。给定符号时边作用导数乘 \(r_i\) 绝对值至多 \(C r_i r_j\)。给定 FK 图时，闭边同样，开边为 \(j r_i r_k\coth(jr_i r_k)\le1+C r_i r_k\)。Hölder 将跨点项以上盖 \(M_{k+1}\)，故
\[
 M_{k+2}\le(1+C/\lambda)M_{k+1}
                    +C(k+1)M_k/\lambda .
\]
用 \(M_1^2\le M_2\) 先得 \(M_1\le1+C/\lambda\)。此后指数生成函数 \(F(t)=\sum M_k t^k/k!\) 满足 \(F''\le(1+C(1+t)/\lambda)F'+(C/\lambda)F\)，或对部分和用同一上微分不等式。因此固定 \(A<\infty\) 有 \(\sup_i E e^{A r_i^2}\le C_A\)，在所有充分大 \(\lambda\) 上一致。对至多六个邻位应用 Hölder 即可平均上述一维余项。

特别地各 \(E(r_i-1)=O(\delta)\)，所以 \(E z=ju_i+O(\delta)\)。对 \(i\ne k\)，将 \(r_k-1\) 乘入 \(i\) 的条件一次公式，所遇 \(E[r_l(r_k-1)]\) 为 \(O(\delta)\)，由一次均值和二次矩 Cauchy 得到。由此给 (3) 的第三行。固定三个或四个有重数的因子时，三次带号矩也是 \(O(\delta^2)\)：若有一次幂的点，先在该点用条件一次公式，再用其余两次绝对矩；三次全在同一点直接作前述偶高斯积分。四次绝对矩由 Hölder 即可。

固定符号的未归一化模长积分记作 \(Z_r(\sigma;b,j)\)。其 \(j\) 导数的对数是软总键能的条件均值。由 (3) 逐边求和，然后从 \(j=0\) 积回，得到
\[
 \begin{split}
 \log Z_r(\sigma;b,j)
     &=c_{n,\lambda,b}+jH+\delta A_{b,j}(\sigma)+O_\beta(n\delta^2),\\
 A_{b,j}&=-2j(b+3/4)H+\frac{j^2}{4}\sum_i u_i^2,\\
 E\!\left(\sum_{ik\in E}x_ix_k\mid\sigma\right)
     &=H+\delta\left[-2(b+3/4)H+
                                  \frac j2\sum_i u_i^2\right]+O_\beta(n\delta^2).
 \end{split}                                                         \tag{4}
\]
误差是逐符号的统一界，\(c_{n,\lambda,b}\) 与符号无关。这里用到了 \(\sum_{ik\in E}\sigma_i\sigma_k(u_i+u_k)=\sum_i u_i^2\)。由于 \(\sigma_i^2=1\)，
\[
   \sum_i u_i^2=6n+
        2\sum_i\sum_{\{k,l\}\subset N(i)}\sigma_k\sigma_l .
\]
因此每对共享一个格点的两条原边产生一枚强度 \(\beta^2/(8\lambda)\) 的铁磁两步键。轴向相隔两步的点对计一次，面对角点对计两次。实际软动力学的原漂移仍是最近邻；上述距离二的作用来自其平衡模长的积分。

## 软 FK 键图的体积一致夹持

由已有估计，校准的 \(b\) 有界而 \(j\) 落在 \([\beta/2,2\beta]\) 内。条件于正模长，符号是边强度 \(j r_i r_k\) 的普通零场铁磁。作 Edwards–Sokal 展开，给定完整 FK 键图 \(\omega\)，模长密度的边因子于闭边为 \(e^{-jr_i r_k}\)，于开边为 \(2\sinh(jr_i r_k)\)。簇符号独立公平且与条件模长独立。[Edwards–Sokal 联合表示](https://doi.org/10.1103/PhysRevD.38.2009)

给定其它模长，在站 \(i\) 从所有开边提出 \(r_i^{d_i(\omega)}\)。其余边因子的对数 \(V_i(r)\) 满足 \(|V_i'|\le C\sum_{k\sim i}r_k=:K_i\)，因为 \(0\le\coth t-t^{-1}\le1\)。在单站基准 \(r^{d_i(\omega)}e^{-\lambda(r^2-1)^2-br^2}dr\) 下，\(E_0(r-1)=O(\delta)\)。乘以 \(e^{V_i(r)-V_i(1)}\) 后，分母至少 \(e^{-C K_i/\sqrt\lambda}\)，而在一次矩的分子中替换该因子为一至多花 \(K_i E_0[(r-1)^2e^{K_i|r-1|}]\)。用 \((r^2-1)^2\ge(r-1)^2\) 及上节的共同指数矩，可得对每个完整图一致的
\[
 |E_\omega(r_i-1)|\le C\delta,\qquad
 E_\omega[|r_i-1|^{2l}e^{Ar_i^2}]\le C_{l,A}\delta^l .
\]
由乘积展开和 Hölder，\(E_\omega(r_i r_k)=1+O(\delta)\)，且 \(E_\omega e^{2jr_i r_k}=e^{2j}+O(\delta)\)。后者先在 \(r_i r_k=1\) 展开至一次，再用 \(r_i r_k\le(r_i^2+r_k^2)/2\) 付二次余项。上述证明同样给至多四枚模长带重数的条件乘积 \(1+O(\delta)\)。

只给定其余 FK 边时，一条边的开赔率等于其簇数因子 \(1\) 或 \(1/2\) 乘以在该边闭合图中的 \(E_\omega(e^{2jr_i r_k}-1)\)。于是给定任意背景，该赔率介于相同接线下普通 FK 的 \(j-C\delta,\ j+C\delta\) 两种赔率之间。普通 FK 的条件开率随其它开边增加。用共同均匀数作单边更新，即把软键图的边际夹在这两种普通 FK 图之间。任一偶数个标记的符号积，给定图后的均值是“每个簇内标记数为偶”的指标，重复点按重数计；该事件在加开边时递增。因此软符号全部这些矩逐项夹在相应两种硬温度之间，软连续矩另乘上述 \(1+O(\delta)\) 的条件模长因子。

特别是软边约束使 \(g_1(\beta)\) 介于 \(g_1(j-C\delta)-C\delta\) 与 \(g_1(j+C\delta)+C\delta\) 之间，其中 \(g_1\) 为同盒普通轴邻二点。由奇偶子格条件方差，\(g'_1(\alpha)=V_{H,\alpha}/(3n)\ge c_\beta\) 于包含 \(\beta,j\) 的固定正温区间，常数对体积一致。因此 \(|j-\beta|\le C_\beta\delta\)。另由软边能及 (4)，符号律 \(P_\lambda\) 满足 \(E_{P_\lambda}H=m+O(n\delta)\)。平移对称及 \(E x_i^2=1\) 代入 (3) 最后一行便得 \(b=b_0+O_\beta(\delta)\)。[硬能量的体积一致下界](covariance-freezing.md)

## 能量投影及误差的极限次序

于 \(b_0,\beta\) 处，\(A_{b_0,\beta}\) 除常数外等于 \(\beta^2 B/4-\beta H/2\)。由 (4) 对固定 \(b\) 的软边读数，\(\mu_\beta(\partial_j A_{b_0,\beta})=(\beta W-m)/2\)。设 \(\alpha=j-\beta\)。因此 (4) 给符号律相对硬律的对数权为 \(\alpha H+\delta A_{b_0,\beta}+\mathcal E\) 加常数，且 \(\|\mathcal E\|_\infty\le C n\delta^2\)。固定图的软边约束给
\[
 0=\alpha V_H+\delta\,{\rm Cov}_\beta(H,A_{b_0,\beta})
                         +\delta\,\mu_\beta(\partial_j A_{b_0,\beta})+O_{n,\beta}(\delta^2).
\]
这就给 (1)。其最后一项保留了测定的是 \(x_ix_k\) 而符号是 \(\sigma_i\sigma_k\) 的差异。

无需假设单位体积的热容 \(V_H/n\) 有上界。对任何共享中点 \(i\) 的两邻居 \(k,l\)，及任意点对 \(x,y\)，有
\[
 0\le {\rm Cov}(\sigma_k\sigma_l,\sigma_x\sigma_y)
       \le (\tanh 2\beta)^{-1}
             \left[{\rm Cov}(\sigma_k\sigma_i,\sigma_x\sigma_y)+
                   {\rm Cov}(\sigma_i\sigma_l,\sigma_x\sigma_y)\right] .          \tag{5}
\]
取两份独立硬自旋 \(\sigma,\tau\)，给定 \(q=\sigma\tau\)，\(q=\pm1\) 的两域各自是独立的零场 \(2\beta\) 诱导 Ising。用两份磁积差之积的一半表示协方差。只有 \(q_k\ne q_l,\ q_x\ne q_y\) 的配置有贡献，条件贡献是两域内分别连接同号端点的两个二点之积乘二。当 \(q_i=q_k\)，域内邻边 \(ik\) 的二点至少为 \(\tanh(2\beta)\)，GKS 给 \(G_D(k,z)\le G_D(i,z)/\tanh(2\beta)\) 对该域任意 \(z\) 成立。换一端后即由 \(il\) 那一项支付。\(q_i=q_l\) 时使用 \(ki\)。这也处理两对标记有重合。对 (5) 求和，在需要时对两枚距离二的点对各作一次，得到
\[
       {\rm Var}_\beta\Big(\sum_i u_i^2\Big)\le C_\beta V_H,\qquad
       |{\rm Cov}_\beta(H,B)|+{\rm Var}_\beta B\le C_\beta V_H .
\]
由于 \(W,|m|\le Cn\) 而 \(V_H\ge c_\beta n\)，(1) 的各项均有统一常数上界。

当 \(n\delta\le c_\beta\)，令 \(L=\alpha H+\delta A_{b_0,\beta}+\mathcal E\) 减去其硬均值。上面的方差界及 \(|\alpha|\le C\delta\) 给 \(\|L\|_\infty\le C n\delta\)、\(\|L\|_2\le C(\delta\sqrt{V_H}+n\delta^2)\)。在 \(E_\beta[(H-m)e^L]/E_\beta e^L\) 中余项由 \(|e^L-1-L|\le C\|L\|_\infty |L|\) 和 Cauchy 支付。分母亦在一的 \(O(\|L\|_\infty)\) 内。线性项中 \(\mathcal E\) 的代价至多 \(C n\delta^2\sqrt{V_H}\)。同样 \({\rm Var}_\beta(\partial_j A_{b_0,\beta})\le C V_H\)，故 (4) 中用硬期望代替该导数的软符号期望所花的 \(\delta\) 倍误差至多 \(C\delta\sqrt{V_H}\|L\|_2\)。加总并除以 \(V_H\) 即得 (2) 的最后一式。

还可使用同盒实际硬二点矩阵的 \(Q=(\operatorname{tr}G^2)^{1/2}\)，它满足 \(Q^2=n\sum_yG(0,y)^2\ge\max(n,\|G\|^2)\)。当 \(\delta Q\le c_\beta\)，有另一统一余项
\[
        |j-\beta-\delta j_1|\le C_\beta\,\delta^2 Q^2/\sqrt{V_H}.    \tag{5a}
\]
为看这一点，邻键和 \(H\)、距离二的和 \(\sum u_i^2\) 都是 \(\sigma^{\mathsf T}M\sigma\)，其中 \(M\) 逐项非负且算子范数有界。其中心化变量除以 \(Q\) 具有统一的双侧小实指数矩。具体地，取独立硬副本将中心化二次式的指数用 Jensen 上盖于二次式之差的指数。给定两副本的同号、异号域后，和自旋及差自旋分别为独立的两域自旋，重叠 FKG 对反向单调的两域偶矩给乘积上盖。随后逐项 Wick 比较得到两个独立 \(N(0,2G)\) 之间双线性型的行列式上界。对应矩阵 \(G^{1/2}MG^{1/2}\) 的算子范数至多 \(C Q\)，平方迹至多 \(C Q^2\)，后一界由 Schatten Hölder 得到。这给所需的指数矩。[单层中心化二次式的双副本证明](endpoint-disorder.md) · [一般正系数二次核的形式 (4)](surface-white.md)

将前一段的 \(L\) 写成 \(L_1+\mathcal E-\mu\mathcal E\)，其中 \(L_1\) 为硬中心化的一阶热作用。刚证的指数矩给 \(\||L_1|^2e^{|L_1|}\|_2\le C\delta^2Q^2\)，而 \(\|\mathcal E-\mu\mathcal E\|_\infty\le C n\delta^2\)。所以 \(e^L-1-L_1\) 的 \(L^2\) 范数为 \(O(\delta^2Q^2)\)，分母的一阶均值为零。与 \(H-m\) 配对花至多 \(C\sqrt{V_H}\delta^2Q^2\)。更换 \(\partial_j A\) 的期望只花 \(O(\delta Q\sqrt{V_H})\) 再乘 \(\delta\)，由 (5) 给出的真实硬方差界得到。余下的逐构形径向误差为 \(O(n\delta^2)\)。除以 \(V_H\) 即得 (5a)。特别地可在 \(\lambda\gg Q^2/\sqrt{V_H}\) 时取联合首系数极限，因 \(V_H\le C Q^2\) 由 Lebowitz 给出。该条件和 \(n/\lambda\to0\) 可择其较宽者，并未将发散的热容替换成常数。

若要逐项测 (1)，写 \(g_1=G(e_1)\)、\(g_2=G(2e_1)\)、\(g_{11}=G(e_1+e_2)\)。有 \(m/n=3g_1\)、\(W/n=6+6g_2+24g_{11}-36g_1^2\)，以及
\[
    \frac{{\rm Cov}(H,B)}{V_H}
      =2\,\frac{g_2'+4g_{11}'}{g_1'}-\frac{8m}{n}.                   \tag{6}
\]
导数在同一个有限周期盒的 \(\beta\) 处取。若 \(V_H/n\) 发散，(1) 中 \((\beta W-m)/(2V_H)\) 趋零；(6) 则需要真实温度斜率的比值。有限能量及 (5) 给比值的有界性。当前未证明临界热力学极限存在唯一首系数。任取一个比值收敛的子列，先取硬端，或同时取 \(n/\lambda\to0\)，上式均保留相应的首系数。

## 接回磁矩与 Binder

令 \(Y=\sum_i a_i\sigma_i\)，\(a_i\ge0\)，\(v=\mu_\beta Y^2>0\)，\(D=3v^2-\mu_\beta Y^4\)，\(\mathcal B_\beta=D/v^2\)。对任一固定硬符号函数 \(F\)，符号边际的首个修正为 \(\delta\,{\rm Cov}_\beta(F,T)\)，其中
\[
     T=\frac{\beta^2}{4}\left[B-\frac{{\rm Cov}(H,B)}{V_H}H\right]
           -\frac{\beta W-m}{2V_H}\,H .                              \tag{7}
\]
这是 (1)、(4) 的直接代入。括号里的距离二热作用扣掉了沿最近邻总能量的正交投影。其对磁矩的协方差仍要估计。对符号的标准化 Binder，其首修正系数由 (7) 取 \(F=-[Y^4-2(\mu_\beta Y^4/v)Y^2]/v^2\) 给出。

距离二的剩余作用在任意体积都有定量大小，
\[
 \inf_{c\in\mathbb R}{\rm Var}_\beta\!\left(\sum_i u_i^2-cH\right)
        \ge c_\beta n,\qquad
 c_\beta n\le {\rm Var}_\beta T\le C_\beta V_H .                    \tag{7a}
\]
给定全体奇子格符号，偶点独立且各自方差至少 \(\operatorname{sech}^2(6\beta)\)。此时 \(H\) 对偶点是线性的，\(\sum_i u_i^2\) 的偶点二次项包含至少 \(cn\) 对不同的两步端点，每对系数至少二。将偶自旋各自中心化后，不同点对的二次单项条件正交，也与所有一次项正交。它们的方差和给出第一个下界。第二个下界是 (7) 中对 \(\sum_i u_i^2\) 的系数为 \(\beta^2/4\) 的结果，上界用 (5)。固定盒中还有 \({\rm KL}(P_\lambda\Vert\mu_\beta)=\delta^2{\rm Var}_\beta T/2+O_{n,\beta}(\delta^3)\)，由有限状态的密度展开直接得到。因此最近邻系数的一项调节不能将硬符号密度的首个非恒定修正消完。这一范数下界没有指定它在 Binder 方向的投影。

连续磁化 \(Y_x=\sum_i a_i x_i\) 还有可逐项计算的模长修正。令 \(A_{\rm lat}a\) 表示六邻点系数之和，\(\Delta_{\rm lat}=A_{\rm lat}-6I\)，记 \(Y_b=\sum b_i\sigma_i\)。由 \(\sigma_i u_i=\sum_{k\sim i}\sigma_k\)，连续磁腿的条件均值首项是
\[
    M_a=(-b_0-3/4)Y+\frac{\beta}{2}Y_{A_{\rm lat}a}.
\]
固定盒中对次数至多四的 \(f\)，(3) 给
\[
 E_{\nu_\lambda}f(Y_x)-E_{P_\lambda} f(Y)
       =\delta\,\mu_\beta\!\left[f'(Y)M_a+
                            \frac{\|a\|_2^2}{4} f''(Y)\right]+O_{n,a,\beta}(\delta^2).
\]
所以连续减符号的标准化 Binder 在 \(\delta\) 处的右导数为
\[
 -\frac{2\beta}{v^2}\kappa_\beta(Y,Y,Y,Y_{\Delta_{\rm lat}a})
 -\frac{2\beta D}{v^3}{\rm Cov}_\beta(Y,Y_{\Delta_{\rm lat}a})
 -\frac{D}{v^3}\|a\|_2^2 .                                          \tag{8}
\]
在未标准化的四阶累积量中，独立高斯型的二阶修正已经消去；标准化又消去了 \(M_a\) 中整项常数倍的 \(Y\)。对于题面 \(a_i\propto\varphi(i/R)\)，\(|\Delta_{\rm lat}a_i|\) 被 \(C R^{-2}\) 倍同归一的固定正光滑包络上盖。平移覆盖、二点范数三角不等式及非负四点核的正锥比较使 (8) 的绝对值至多 \(C_\varphi(R^{-2}+\|a\|_2^2/v)\mathcal B_\beta\)。若固定 \(R\) 先穷竭周期盒，临界唯一性给 \(\|a\|_2^2/v\asymp1/\chi_R\)。该界针对有限盒的首个系数；跨多个同时变化尺度的余项另由下列温度比较控制。[固定体探针的二点与四点包络](separated-deficit.md)

还有不依赖首系数收敛的完整硬端比较。令 \(v_\pm=\mu_{\beta\pm C_\beta/\lambda}Y^2\)。上述 FK 夹持使符号二、四阶磁矩夹在这两个真实硬温度之间，连续二、四阶磁矩额外容许相对 \(C_\beta/\lambda\) 的误差。正源的 \(3v^2-\mu Y^4\) 随任一铁磁键耦合增加，所以两个硬温度的四阶矩差至多 \(3(v_+^2-v_-^2)\)。若 \(v_+\le2v\)、\(v_-\ge v/2\)，在两种软读数上都有
\[
   |\mathcal B_{\rm soft}-\mathcal B_\beta|
       \le C_\beta\left(\lambda^{-1}+\frac{v_+-v_-}{v}\right).
                                                                     \tag{9}
\]
在对应周期盒写 \(\chi_\Lambda=\sum_y G_\beta(x,y)\)。Lebowitz 四点界给 \(\partial_b v_b\le6\chi_{\Lambda,b}v_b\)，因为无向边求和的 \(2(G_b a)_i(G_b a)_j\) 至多 \(6\|G_b a\|_2^2\)。对常数源亦有 \(\partial_b\chi_{\Lambda,b}\le6\chi_{\Lambda,b}^2\)，故在 \(\lambda\ge C_\beta\chi_\Lambda\) 取足够大常数后，(9) 的右侧至多 \(C_\beta(1+\chi_\Lambda)/\lambda\)。这是完整软场及其实际符号的统一估计。[Ursell 逐键单调性与证明修正](https://arxiv.org/abs/2611.09151) · [温度响应的 Lebowitz 界](thermal-window.md)

每个 \(R\) 可先取周期盒使原硬磁矩逼近无限体积临界值，再用该盒实际 \(\chi_\Lambda\) 选择冻结强度。若 \((1+\chi_\Lambda)/\lambda=o(D_R)\)，(9) 在原硬四点幅度以下接回两种读数。沿任意趋大的周期盒，临界唯一性以及固定小盒磁化对全盒平均的 Jensen 上界给 \(\chi_\Lambda/n\to0\)。因此只要求固定绝对精度的完整磁矩比较可以在 \(n/\lambda\) 尚不小时应用。这个硬端窗口和小耦合 \(g/R\) 的软 SPDE 窗口之间仍有间隔，(7) 的投影热响应也没有统一给出原三维 Binder 的正下界。[小耦合动态窗口](freeze-langevin-response.md)

## 用有限范围权重消去首项

原最近邻扩散还有一种可由真实平衡样本计算的补偿读数。使用已校准的实际 \(b,j\)，对每个符号构形乘以
\[
 U_\lambda(\sigma)=
  \exp[-(j-\beta)H(\sigma)-\delta A_{b,j}(\sigma)] .
\]
以 \(E_{P_\lambda}U_\lambda\) 归一后所得符号律记作 \(P_\lambda^\#\)。由 (4) 的逐构形误差，对所有充分大 \(\lambda\) 及所有周期盒精确有界
\[
 e^{-C_\beta n/\lambda^2}\le
    \frac{dP_\lambda^\#}{d\mu_\beta}(\sigma)
            \le e^{C_\beta n/\lambda^2}.                             \tag{10}
\]
因此任一硬磁源的非负二、四阶矩只有 \(e^{O_\beta(n/\lambda^2)}\) 的相对误差。若 \(n/\lambda^2\le c_\beta\)，Wick 上界给按自身方差标准化的 Binder 绝对误差至多 \(C_\beta n/\lambda^2\)。当 \(n/\lambda^2=o(D_R)\) 时，有限体积的这项补偿误差低于原物理信号。用于计算该测度的比值只需要 \(H\) 和两步键和。式 (10) 衡量重加权后的系统误差；原样本权重的全范围之比仍可达 \(e^{C_\beta n/\lambda}\)，这里未给出体积一致的抽样效率。

也可直接造一条别的可逆软扩散，实现同一消项。在对数密度中取最近邻系数 \(\beta+2\delta\beta(b_0+3/4)\)、站点系数 \(b_0\)，并加入
\[
       -\frac{\delta\beta^2}{4}\sum_i
                   \left(\sum_{k\sim i}x_k\right)^2 .
\]
展开此平方只产生一项有界的站点系数改动及距离二的二次耦合。固定符号时，(3) 的模长证明适用于有界度、两种符号的有界成对耦合。沿该新增二次项的系数从零积分到终点，其导数相对于直接把 \(x_i\) 代为 \(\sigma_i\) 的误差为 \(O(n\delta)\)，乘以系数长度再付 \(O(n\delta^2)\)。各阶控制因最近邻系数的 \(O(\delta)\) 变动也只增加 \(O(n\delta^2)\)。于是 (4) 的两项非恒定 \(\delta\) 次修正逐构形抵消，所得完整符号律亦满足 (10)。这条扩散的相互作用达到两步格距，两步反项具有指定负号。它的连续边二点没有施加原流的精确约束；若固定图上还要在一阶恢复该约束，最近邻系数再减 \(\delta(\beta W-m)/(2V_H)\)，留下相同大小的硬温度移动。这说明了维持原物理软键读数与消除符号的全部首项所需的区别。
