# 平移四次力在刚体内盒的条件方差与全波数下界

令 $L^{[4]}$ 为[全磁阶 Ward 接触的原格四次力](quartic-translation-force.md)，所有概率及 Wick 收缩均取同一临界自由态。固定方向 $i$，取 $h\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 在开立方 $D$ 上恒等于 $e_i$，$B\Subset D$ 是有正体积的固定立方。记 $B_R=RB\cap\mathbb Z^3$、$\mathcal F_{B_R^c}=\sigma(\sigma_z:z\notin B_R)$、$Q_R=R\sum_{x,j} h_j(x/R)L^{[4]}_{x,j}$。对 $b\to\infty$、$b/R\to0$，
$$
 \inf_{T\in L^2(\mathcal F_{B_R^c})}\operatorname{Var}(Q_R-T)
 =\mathbb E\operatorname{Var}(Q_R\mid\mathcal F_{B_R^c})
 \ \ge\ c_B R^5 V_b,\qquad
 V_b=\operatorname{Var}\left(\sum_w k_i(w)\sigma_w\right)
       \asymp \chi_b/b^5.                                               \tag{1}
$$
在已定标的 Ward 半径上，[四次力的普通涨落](quartic-force-fluctuation.md)还给同阶上界。只在 $\operatorname{sym}\nabla h$ 的消失物理半径邻域读取原自旋的应力测试，属于 (1) 的盒外类。即使允许读取整个盒外的非线性统计量，误差仍有该量级。此结论涉及普通二范数，保留了同一四次力已经证明的带符号混合 Ward 极限。

## 一颗带相反邻叶的星

沿用四次构造中的两只三次条件槽 $U_*,U$ 及一次磁腿 $A=a*\sigma$、$A_*=a_* *\sigma$。两核反演偶，$\sum a=\alpha>0$，$a_*=q_\Delta\Delta\delta_0$。令 $S_x=\{x-e_1,x+e_1,x+e_2\}$，其三根全为同一奇偶类。$U_{*,x},U_x$ 在这三根上的原多重线性三次系数分别记作 $t_*,t$。写 $u=\tanh(2\beta_c)$。由[原三次槽](cubic-score.md)的 $-q s^3$ 得 $t=-6q/\mathbb Ew_0$；[标量混合稿](scalar-mixing.md)给第二个槽 $H(\sigma_0-\tanh(\beta_cs))$ 在含相反邻对的三叶上为 $-u$，故
$$
 t_*={-6q+(\lambda_P/\lambda_D)u\over\mathbb E w_*}<0.
$$
这里 $q>0$、$\lambda_D<0$、$\mathbb E w_*>0$，并使用[至关的严格磁荷](cubic-score-signed-shear.md) $\lambda_P>0$。两个相距 $2e_1$ 的相反叶只有一个共同最近邻 $x$。三叶中的任意两叶都不相邻，故任何含全三叶的原星三次单项都仅能是以 $x$ 为中心的这只邻叶单项，不能带中心自旋。

把一般有限支撑实向量格权写为 $H_x$，$Z(H)=\sum_{z,i}H_{z,i}L^{[4]}_{z,i}$。给定一整个奇偶子格，以及另一子格在所选盒外的全部自旋，所得信息记作 $\mathcal E$。也可仅给定一整个奇偶子格。留下的自旋由最近邻 Gibbs 规格条件独立；其条件均值记作 $m_t$，条件方差至少为 $s_0=\operatorname{sech}^2(6\beta_c)>0$。对位于已给定子格且三叶均留下的 $x$，将 $Z(H)$ 按留下自旋的中心化乘积正交展开。$\prod_{z\in S_x}(\sigma_z-m_z)$ 的系数恰为
$$
 C_x(H)={1\over\alpha}\,\mathbb E\!\left[
  \sum_w\sigma_{x+w}\sum_i\left\{
   t_* H_{x,i}(a*k_i)(w)+t\,[a_* *(k_i(\cdot)H_{x+\cdot,i})](w)
  \right\}\,\middle|\,\mathcal E\right].                             \tag{2}
$$
卷积取 $(a*k)(w)=\sum_z a_z k(w-z)$。检验时先展开真实四次 Wick 单项为四只原自旋的乘积加次数至多二的项，低次项的条件展开无三阶系数。每一只原四次单项的三个星槽直径至多二，第四槽到它们的距离至少 $b/2-O(1)>2$；若原支撑含 $S_x$，则其三叶必全在同一星，远根不能替代任一片。冻结额外近腿或取其条件均值也不能给原支撑添加一片叶。由唯一中心，剩余仅为这两种项：$U_{*,x}$ 给三叶时远根系数为 $H_{x,i}(a*k_i)(w)$；$U_x$ 给三叶时原锚点为 $x+w-z$，$z$ 为 $a_*$ 的偏移。定义力中的负号与 $k_i(z-w)=-k_i(w-z)$ 抵消，得到 (2) 第二项。远根若冻结则保留其值，若留下则取条件均值，恰合条件期望。不同 $x$ 的三叶集相异，其中心化积条件正交，即使共享一叶也成立，且各自平方范数至少 $s_0^3$。

## 刚体内区仍有全量级方差

在 $B_R$ 的固定比例内立方选取偶中心，给定全部偶自旋和盒外奇自旋。取 $H_{x,j}=R h_j(x/R)$。对这些中心，式 (2) 的相关锚全在 $RD$ 中，故 $C_x=(R/\alpha)\mathbb E[\sum_w l(w)\sigma_{x+w}\mid\mathcal E]$，其中
$$
 l=t_*(a*k_i)+t(a_* *k_i)=t_*\alpha k_i+O(b^{-6}).
$$
最后的逐点估计由偶性、两次核差分及固定支撑得到，余项也在略放宽的环上。若连续径向概率窗为 $j$，其偏导在环内的一个开球上满足 $|\partial_i j|\ge c>0$。归一化采样与中心差分使此开球缩小后对所有格点有 $|k_i(w)|\ge c' b^{-4}$，其中两种奇偶根各有 $\gtrsim b^3$ 个。这也验证了远根逐点系数没有因混合而全部相消。获得磁化率增益需保留其协方差：用 $G\ge0$、支撑内每行的二点质量 $\le C\chi_b$，上式余项配原磁场的二范数至多 $C b^{-6}\sqrt{b^3\chi_b}$。相比之下，[实际磁切线的环梯度方差](mesoscopic-score-variance.md)给 $\|\sum_w k_i(w)\sigma_{x+w}\|_2=\sqrt{V_b}\asymp\sqrt{\chi_b/b^5}$。所以 $\|\sum_w l(w)\sigma_{x+w}\|_2\ge c\sqrt{V_b}$。

给定 $\mathcal E$ 后这一磁腿的条件方差至多 $\sum_w|l(w)|^2\le C b^{-5}$。由于原临界 $\chi_b\to\infty$，$\mathbb E|C_x|^2\ge c R^2 V_b$。盒外任意 $T$ 都是 $\mathcal E$ 可测，其三叶系数为零。条件正交并对 $\gtrsim_B R^3$ 个中心求和即得 (1)；这是条件方差的**期望**下界。

## 任意非零波数及原磁对投影

令 $\mathcal Q_2$ 为全格中心化两磁多项式的 $L^2$ 闭线性包。对任意有限支撑格权 $H$ 和充分大 $b$，
$$
 \inf_{P\in\mathcal Q_2}\operatorname{Var}(Z(H)-P)
                  \ \ge\ c V_b\sum_x |H_x|^2,                         \tag{3}
$$
常数独立于权的支撑和振荡。此时在两种奇偶类中选取承载至少一半 $\sum|H_x|^2$ 的一类，冻结这一类的全部自旋，其他自旋均留下。式 (2) 的主项是在 $x$ 处以 $t_*H_{x,i}$ 配 $k_i$。立方对称使三个 $k_i*\sigma$ 的同点协方差为 $V_b I$，条件投影仅损失至多 $C b^{-5}|H_x|^2$ 的方差；$a*k_i-\alpha k_i$ 的余项二范数如上，至多 $C b^{-2}|H_x|\sqrt{V_b}$。

回传项若逐点使用 $H$ 的平滑性就只能得到低频结论。此处其系数核是 $a_* * f_{x,i}$，$f_{x,i}(w)=k_i(w)H_{x+w,i}$。在原格 Fourier 胞上，最近邻临界红外界 $\widehat G(p)\le C/\sum_j(1-\cos p_j)$，且原态无零动量原子；$\widehat a_*(p)=-2q_\Delta\sum_j(1-\cos p_j)$。故 $|\widehat a_*|^2\widehat G$ 一致有界，对任意有限系数 $f$ 有
$$
 \left\|\sum_w(a_* * f)(w)\sigma_{x+w}\right\|_2^2
              \le C\sum_w |f(w)|^2.
$$
条件期望是压缩映射。对 $i$ 用有限和 Cauchy–Schwarz 后，回传项在所有所选 $x$ 上的二阶矩和至多 $C\sum_{x,w,i}|k_i(w)|^2 |H_{x+w,i}|^2\le C b^{-5}\sum_y|H_y|^2$。这比主项小 $O(1/\chi_b)$ 的平方量级。在所选子格的 $\ell^2(L^2)$ 范数中作三角不等式，得到 $\sum_x\mathbb E|C_x(H)|^2\ge cV_b\sum|H_y|^2$。任何二次磁多项式均无条件三叶系数；乘 $s_0^3$ 并由闭包取极限即得 (3)。

取 $P=0$，由三角多项式测试的稠密性，固定充分大 $b$ 的四次力平移协方差矩阵谱测度支配 $cV_b I\,dp/(2\pi)^3$；具体地，对各实部、虚部应用 (3)，即为所有向量三角多项式的积分不等式，再用连续测试逼近。该下界覆盖整个 Brillouin 区的三个极化方向，也适用于从各格点力中正交投影掉全格 $\mathcal Q_2$ 后的平移协变场。式 (1) 另外允许在外盒使用任意次数的读数。


投影后的场还有同阶上界。未去二次项的完整力与 $Z(H)$ 恰相差一个二次磁多项式，因而足以控制完整力。把每项重新按条件槽的中心 $x$ 收集，得到两组形如 $U_xD_x$ 的项，此处 $U_x$ 表示其中任一固定条件槽，$D_x=\sum_z d_x(z)\sigma_z$ 的支撑距其星 $\asymp b$。两组核正是 (2) 中去除 $t_*,t$ 的两个磁核（含相应固定归一）。前述磁腿界给 $\sum_x\|D_x\|_2^2\le C V_b\sum_x|H_x|^2$，且两组都满足 $\sum_{x,z}|d_x(z)|^2\le Cb^{-5}\sum_x|H_x|^2$，后者也由 $a,a_*$ 的有限 $\ell^1$ 范数得到。相邻或相同中心的协方差逐项用有界条件槽和 Cauchy–Schwarz，求和至多 $C\sum_x\|D_x\|_2^2$。非相邻中心 $x,y$ 在给定其余自旋后独立；两只条件槽必须同时被对方磁腿命中，协方差绝对值至多 $C|d_x(y)d_y(x)|$，总预算至多 $C\sum_{x,z}|d_x(z)|^2$。分别对两组估计再取三角不等式，即得
$$
 \inf_{P\in\mathcal Q_2}\operatorname{Var}(Z(H)-P)
                      \le C V_b\sum_x|H_x|^2 .
$$
因此投影后协方差谱测度绝对连续，几乎处处所有特征值都介于 $cV_b$ 和 $CV_b$ 之间，在非零波数也没有奇异余量。
