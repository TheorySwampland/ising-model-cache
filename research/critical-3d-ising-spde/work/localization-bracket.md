# 原自旋布朗观测首次检出磁化时的四点缺口

2026-11-30，作者推导。在原临界零场给每个探针格点独立的弱布朗观测。当条件磁化首次达到给定的小阈值，原磁化的条件方差下降超过经过时间的部分有严格正的平均值。其系数恰为原 Binder 缺口乘一个显式的布朗退出常数。即使让真实逐点热浴在观察期间运行，只保留全程没有更新的格点，也能从窗口末的磁化读出这个系数。另一种只保留横向噪声功率的读法可以在增长的热浴时间内恢复末时磁化的绝对值，其可恢复的强度与固定强度的四点判据之间仍有距离。

## 条件磁化首次出带

先取有限自由盒，在探针支撑 $S=\{i:a_i>0\}$ 上使用该盒自身的方差归一化，$Y=\sum_i a_i\sigma_i$，$EY^2=1$。记 $n=|S|\ge2$，$G$ 为零场二点函数，沿用[物理磁化的正主模](vertical-response.md)的权重

$$
 F_i=(Ga)_i,\quad w_i=a_i/F_i,\quad X_i=\sqrt{w_i}\sigma_i,
 \quad p_i=\sqrt{a_iF_i},\quad W=\sum_iw_i .
$$

于是 $\|p\|=1$，$Y=p\cdot X$，$E(YX)=p$，$\|X\|^2=W$。设 $K=E(XX^{\mathsf T})$，由 $Kp=p$ 及矩阵元素非负得 $\|K\|_{\rm op}=1$。以下 $D=3-EY^4$。独立于自旋取标准布朗向量 $B$，报告 $O_s=B_s+sX$，记 $M_s=E(Y\mid O_{[0,s]})$，$V_s=\operatorname{Var}(Y\mid O_{[0,s]})$。给定整段观测的后验相对原态正比于 $\exp(O_s\cdot X)$，因为高斯似然的 $-sW/2$ 与构型无关。

令 $L(z)=\log E e^{z\cdot X}$，$U_{ij}=-\kappa(Y,Y,X_i,X_j)$。任意实外场中的两点截断关联由零场值逐项上盖，所以 $\partial_p^2L(z)\le1$，在零点取到最大值，$U=-D^2\partial_p^2L(0)\succeq0$。零场 Lebowitz 不等式给 $U_{ij}\ge0$。由 $X_i^2=w_i$ 得 $U_{ii}=2p_i^2$，故

$$
 \operatorname{tr}U=2,\qquad p^{\mathsf T}Up=D,\qquad
 D^2\le\operatorname{tr}U^2\le2D .                                      \tag{1}
$$

确实，半正定性给 $U_{ij}\le2p_i p_j$，逐项乘以 $U_{ij}$ 求和即得上界。点彼此重合时上述四点式仍成立。[Ding–Song–Sun 的任意外场二点上界](https://arxiv.org/abs/2107.09243)

取固定 $b>1$，令 $\tau_t=t\wedge\inf\{s:|M_s|\ge b\sqrt t\}$。用独立的一维标准布朗运动 $B^0$ 定义 $\theta=1\wedge\inf\{u:|B^0_u|\ge b\}$，$c_b=E[(b^2-\theta)\mathbf1_{\{\theta<1\}}]>0$。则

$$
 \boxed{\displaystyle
 \lim_{t\downarrow0}\frac1t E\!\left[
      \mathbf1_{\{\tau_t<t\}}(1-V_{\tau_t}-\tau_t)\right]
     =\frac{c_b}{2}D.}                                                  \tag{2}
$$

给出推导。在同一概率空间可写 $O_{tu}=\sqrt t\,B_u+tuX$，$0\le u\le1$。自旋翻转对称与 $Kp=p$ 给出，随 $t\downarrow0$，$M_{tu}/\sqrt t\to p\cdot B_u$，$(1-V_{tu})/t\to B_u^{\mathsf T}UB_u/2$，两者对 $u$ 一致。固定有限个自旋及探针时，$L$ 的每个固定阶导数由有界变量的累积量控制；二次余项和布朗最大值的有限矩给后一族一致可积。布朗路径几乎必然在首次命中后立即越过该水平，且其在 $[0,1]$ 上的绝对最大值无原子。因此停止时刻及退出指示也一起收敛。给定纵向路径 $p\cdot B$，横向增量 $(I-pp^{\mathsf T})B_\theta$ 是协方差 $\theta(I-pp^{\mathsf T})$ 的中心高斯。利用 (1)，

$$
 E\!\left[\frac12 B_\theta^{\mathsf T}UB_\theta-\theta
          \;\middle|\;p\cdot B_{[0,1]}\right]
   =\frac{D}{2}\big((p\cdot B_\theta)^2-\theta\big).
$$

在退出事件上纵向平方等于 $b^2$，得 (2)。在确定终点，同一极限 $S=B_1^{\mathsf T}UB_1/2$ 满足 $ES=1$、$D^2/2\le\operatorname{Var}S=\operatorname{tr}(U^2)/2\le D$。因而局域布朗方向间的初始方差损失若有尺度一致的波动，便给出严格正的原四点下界。这里先对各个 $R$ 取小时间极限。

对应的连续鞅括号有与盒大小无关的误差。写 $dI_s=dO_s-E(X\mid O_s)ds$，这是观测过滤中的布朗增量；其条件漂移为零，二次变差为单位阵。设 $f_s=\operatorname{Cov}(Y,X\mid O_s)$，$g_s=\kappa(Y,Y,X\mid O_s)$，则对有限和后验用 Itô 公式得

$$
 dM_s=f_s\cdot dI_s,\qquad dV_s=g_s\cdot dI_s-\|f_s\|^2ds,\qquad
 N_s=\int_0^s g_u\cdot dI_u .
$$

Ding–Song–Sun 和 FKG 给出逐项 $0\le f_s\le p$。又 $p\cdot f_s=V_s$，故 $0\le1-\|f_s\|^2\le2(1-V_s)$，$E(1-V_s)=EM_s^2\le s$。对任一 $\tau\le t$ 和可在 $\tau$ 判定的事件 $A$，令 $J_s=E(\mathbf1_A\mid O_{[0,s]})$。停止乘积公式给

$$
 0\le -E\langle J,N\rangle_\tau-E[\mathbf1_A(1-V_\tau-\tau)]
   =E\!\left[\mathbf1_A\int_0^\tau(1-\|f_s\|^2)ds\right]\le t^2 .       \tag{2a}
$$

取 (2) 的退出事件，$-t^{-1}E\langle J,N\rangle_{\tau_t}$ 因而也趋于 $c_bD/2$。若去掉退出事件，对任一有界停时都有 $E(1-V_\tau-\tau)\le0$；这里保留首次退出信息正是为了读出有相反符号的四阶部分。

## 固定观测时间的有符号比较

也可以把所有格点的观测保留到读出 $V$，只用它们的纵向和 $Z_s=p\cdot O_s=B_s^0+sY$ 决定停时。记 $m_s=E(Y\mid Z_{[0,s]})$、$v_s=\operatorname{Var}(Y\mid Z_{[0,s]})$，令 $\rho=t\wedge\inf\{s:|m_s|\ge b\sqrt t\}$，$A=\{\rho<t\}$。存在只依赖 $b>1$ 的 $t_b,c,C>0$，在任何尺度及 $0<t\le t_b$ 都有

$$
 c\,tD\ \le
 \mathcal L_b(t):=E\!\left[\mathbf1_A
 \left\{(1+\rho)^{-1}-V_\rho-(M_\rho-m_\rho)^2\right\}\right]
 \ \le\ C\,tD,\qquad
 E[(M_\rho-m_\rho)^2]\le C t^2 .                                        \tag{2b}
$$

第一项用高斯条件方差作基准，平方项是其余局域记录多解释的磁化方差。证明先用两层条件方差公式，$\mathcal L_b(t)=E[\mathbf1_A((1+\rho)^{-1}-v_\rho)]$；$\rho$ 与 $A$ 均可由纵向历史判定。给定 $Z_s=z$ 的标量后验相对原磁化律正比于 $e^{zY-sY^2/2}$。在 $|z|\le 2b\sqrt t,\ 0\le s\le t$，其均值为 $z+O_b(t^{3/2})$，方差满足

$$
 (1+s)^{-1}-v(z,s)=\tfrac D2(z^2-s)+O_b(Dt^2).                        \tag{2c}
$$

说明余项保留 $D$ 的依据。写 $G_0$ 为标准高斯，$\delta_{2k}=EG_0^{2k}-EY^{2k}$。零场单源 Lee–Yang 乘积 $Ee^{zY}=e^{gz^2/2}\prod_j(1+q_jz^2/2)$ 满足 $g+\sum q_j=1$、$3\sum q_j^2=D$。在非负幂系数的序下，$e^x-1-x$ 逐项上盖于 $x^2e^x/2$。逐个将线性因子换成指数得 $0\le\delta_{2k}/(2k)!\le [z^{2k}](Dz^4e^{z^2/2}/24)$、$\delta_4=D$。故高斯与原 $E e^{zY-sY^2/2}$ 之差为 $D(z^4/24-sz^2/4+s^2/8)+O_b(Dt^3)$，其一、二次 $z$ 导数的余项分别为 $O_b(Dt^{5/2}),O_b(Dt^2)$。确实，将 $z^i(-s/2)^j\delta_{i+2j}/(i!j!)$ 按 $i+2j$ 分组，余项从六阶起；在稍大固定的 $t<1$ 上可用上述系数界对绝对值求和，这等于用高斯的 $e^{2b\sqrt t|G_0|+tG_0^2/2}$ 加固定多项式作支配。取对数的二阶导数得 (2c)，两配分函数均为 $1+O_b(t)$。同样的一阶展开给均值估计。[单源乘积及其归一化](ordinary-field-chain.md)

标量后验均值对 $z$ 单调，在 $\pm2b\sqrt t$ 已越过阈值；故退出时 $Z_\rho^2=b^2t+O_b(t^2)$。事件 $|Z_t|\ge2b\sqrt t$ 保证已经退出，其概率有统一正下界，因为给定 $Y$ 的 $Z_t/\sqrt t$ 是平移的标准高斯。将 (2c) 代入得 $\mathcal L_b(t)=\tfrac D2 E[\mathbf1_A(b^2t-\rho)]+O_b(Dt^2)$，从而得 (2b) 两端。

最后写 $L_s^0=Z_s/(1+s)$。在现场观测的创新布朗运动 $I_s$ 下有 $d[(1+s)(M_s-L_s^0)]=[(1+s)f_s-p]\cdot dI_s$。由 $0\le f_s\le p$、$E\|p-f_s\|^2\le E(1-V_s)\le s$，这个鞅在 $\rho$ 的期望括号至多 $Ct^2$。将 $M_\rho$ 投影到纵向历史，其投影为 $m_\rho$，便得 (2b) 的平方项上界。结合 (2a)，同一退出还能在 $O(t^2)$ 的绝对误差内完全用一次负交叉括号测量。固定小 $t$ 时，(2b) 的完整补偿已有相对的双边界。

## 真实热浴窗口末的磁化

在原零场平稳态运行每点速率一的连续时间热浴，时长 $\ell>0$。预先抽取独立于初态的更新尝试时钟，在 $S$ 中只保留全程没有更新尝试的格点，记掩码为 $I_i$。各 $I_i$ 独立，$\pi=P(I_i=1)=e^{-\ell}$。在这些位置沿实际轨迹积分自旋加独立布朗噪声。以观测时间 $0\le s\le t$ 表示物理时间 $\ell s/t$，所保留的观测恰为

$$
 O_s^I=B_s^I+s X^I,\qquad X_i^I=\sqrt{w_i/\pi}\,\sigma_i(\ell)
 \quad(I_i=1).
$$

给定完整尝试时钟，每次指定位置的热浴都保持同一个零场 Gibbs 律，因此末时构型仍有原态分布。保留的符号在整个窗口与末时相同。于是给定掩码后，末时原磁化和全部保留数据有上述静态信道的精确联合律，内部停时可用来预测窗口末的磁化。试验只需要知道掩码及其上的传感器报告。全程未更新的选点也曾用于壳上的线性预测增益。[热浴时钟与局域传感器](shell-relaxation.md)

给定掩码写 $f_i=E(YX_i^I\mid I)=p_i/\sqrt\pi$，$L_I=\|f\|$，$e=f/L_I$，$Y_I=e\cdot X^I$。各向量只在保留点上取值。此时以条件均值首次达到 $bL_I\sqrt t$ 定义 $\tau_t^I$，$V_s^I$ 是末时原磁化的条件方差。空掩码赋零权。按 (2) 的证明，将 $p$ 的单位方向改成 $e$，零场 Hessian 改成 $U^I_{ij}=U_{ij}/\pi$，有 $\operatorname{tr}U^I=2L_I^2$。平均前乘 $L_I^2$ 后得到精确的原量

$$
 \frac{2}{c_b}\lim_{t\downarrow0}\frac1t
 E\!\left[L_I^2\mathbf1_{\{\tau_t^I<t\}}
      (1-V_{\tau_t^I}^I-L_I^2\tau_t^I)\right]
  =D+2(\pi^{-1}-1)\sum_i p_i^4 .                                      \tag{3}
$$

事实上 $L_I^2e^{\mathsf T}U^Ie=\pi^{-2}\sum_{i,j}I_iI_jp_ip_jU_{ij}$。对角项的保留概率为 $\pi$，异点为 $\pi^2$，得到 (3)。需扣去的显式量只用零场二点函数。固定 $R$ 时掩码数有限，所有公式也可直接用于无限自由态的有限支撑自旋边际。真实热浴的等分布先在有限自由盒证明，再在该固定尺度穷竭即可。

固定时间的 (2b) 也能传给真实热浴的完整末时磁化。在[严格记录的二点条件](vertical-response.md)下 $n\asymp R^3$、$J_R=\chi_R^2/n\to\infty$。取 $\pi=J_R^{-1/2}$、$\ell=\tfrac12\log J_R$，如此 $\pi\chi_R=\sqrt n$。给定非空掩码，令 $Y'=\pi^{-1}\sum I_i a_i\sigma_i(\ell)$，用该掩码自己的零场标准差将其归一为 $Y^\sharp=Y'/\sqrt{\operatorname{Var}_\mu Y'}$。以 $Y^\sharp$ 作为 (2b) 的探针重新计算传感器权重、纵向记录和退出时刻 $\rho$。读出时，$M_\rho,m_\rho,V_\rho$ 全都改用完整末时 $Y=Y(\sigma(\ell))$ 的条件矩。这样定义 $\mathcal L_b^{\rm end}(t)$，空掩码记零，则

$$
 ctD-C_b n^{-1/4}\le \mathcal L_b^{\rm end}(t)\le CtD+C_b n^{-1/4},
                         \qquad 0<t\le t_b .                            \tag{3a}
$$

证明时给定末时自旋，掩码仍独立；中心掩码和的四阶矩给

$$
 E|Y'-Y|^4\le C\big[(\pi\chi_R)^{-2}+
                (n\pi^3\chi_R^2)^{-1}\big]\le C/n .
$$

这里 $\sum a_i^2\le C/\chi_R$、$\max_i a_i^2\le C/(n\chi_R)$、$\pi n\ge\sqrt n$。归一化也只付同一量级。在非空掩码上 $\|Y^\sharp-Y'\|_{4\mid I}\le3^{1/4}|1-\sqrt{\operatorname{Var}_\mu Y'}|\le3^{1/4}\|Y'-Y\|_{2\mid I}$，第一步用非负原磁源的四矩上界。因此平均的 $|E_\mu[(Y^\sharp)^4]-EY^4|$ 至多 $Cn^{-1/4}$。对同一观测过滤，将一个变量换成另一个，其条件方差的平均绝对误差至多 $2(\|Y^\sharp\|_2+\|Y\|_2)\|Y^\sharp-Y\|_2$。将 (2b) 先写作纵向条件方差之差，替换后再写回全部格点的条件矩就给 (3a)。空掩码概率至多 $e^{-\pi n}$。在概率趋一的掩码上，每个传感器的累计信噪比至多 $Ct/\sqrt n$。事实上其权重为 $a_i/\sum_j G(i,j)I_j a_j$，严格记录上 $G(i,j)\ge c\chi_R/n$，且以趋一概率 $\sum I_i a_i\ge\pi\sum a_i/2$，由掩码方差直接得到。式 (3a) 的热浴时间趋于无穷，观测强度 $t$ 可固定，目标自旋在真实末时读出。

## 横向观测中的带符号二次读数

回到没有掩码的原传感器。令 $P=I_n-pp^{\mathsf T}$，只保留 $Z=PO_t/\sqrt t$。给定该横向向量，原自旋后验相对零场正比于

$$
 \exp\!\left(\sqrt t\,Z\cdot X+\tfrac t2Y^2\right).
$$

其中正二次耦合来自 $\|PX\|^2=W-Y^2$，故保留铁磁性。$E(Y Z)=0$。若 $H=PHP\succeq0$ 是任一定域或全域的对称二次读数，原物理量满足

$$
 -\operatorname{Cov}(Y^2,Z^{\mathsf T}HZ)
  =t\operatorname{tr}(HU)\ge0,\qquad
 D\ge \frac{\operatorname{Cov}(Y^2,Z^{\mathsf T}HZ)^2}
                 {2t^2\|H\|_{\rm HS}^2}\quad(H\ne0).                    \tag{4}
$$

这是因为 $\operatorname{Cov}(Y^2,X_iX_j)=2p_ip_j-U_{ij}$ 且 $Hp=0$，再用 (1)。有相同子空间限制的所有确定性二次读数所能解释的 $Y^2$ 方差，记为 $Q(t)=\sup_H \operatorname{Cov}(Y^2,Z^{\mathsf T}HZ)^2/\operatorname{Var}(Z^{\mathsf T}HZ)$，允许一般对称 $H$。有

$$
 \frac{t^2}{2(1+t)^2}\|PUP\|_{\rm HS}^2
 \le Q(t)\le\frac{t^2}{2}\|PUP\|_{\rm HS}^2\le t^2 D .                 \tag{5}
$$

独立高斯噪声自身的二阶项贡献 $2\|H\|_{\rm HS}^2$ 方差。总方差至多 $2(1+t)^2\|H\|_{\rm HS}^2$。其中混合项方差为 $4t\operatorname{tr}(H^2K)$；纯自旋部分用零场 GKS 和 Lebowitz 的 $0\le\operatorname{Cov}(X_iX_j,X_kX_l)\le K_{ik}K_{jl}+K_{il}K_{jk}$ 逐项取绝对值后估计。矩阵 $|H|$ 在此逐项取绝对值，两项配对总和至多 $2\|K^{1/2}|H|K^{1/2}\|_{\rm HS}^2\le2\|H\|_{\rm HS}^2$。最后取 $H=PUP$ 给 (5) 的下界；它为零时两界均为零。式 (4) 给的是一份原物理样本上磁化平方与横向功率的有符号协方差。

## 一个径向读数的可恢复强度

只保留整条径向记录 $r_s=\|PO_s\|$。其路径给定自旋时只依赖 $A=Y^2$。终点 $r_t$ 是这条径向路径对 $A$ 的充分统计量。事实上在标准布朗参考律下，给定整条径向路径，终端向量的方向由旋转不变性仍在横向单位球面上均匀。对固定横向漂移的高斯似然在此方向上积分，所得密度只依赖 $r_t$ 与漂移长度 $\sqrt{W-A}$。因此每个只看半径的停时也保留物理翻转对称，条件磁化均值为零。

令 $m=n-1$，报告

$$
 \widehat A_t=W-\frac{r_t^2-mt}{t^2},\qquad
 E[\widehat A_t\mid\sigma]=Y^2,\qquad
 E(\widehat A_t-Y^2)^2=\frac{2m}{t^2}+\frac{4(W-1)}{t}.                 \tag{6}
$$

后两式来自展开高斯平方。对任意含历史的径向决策还有另一侧的估计。给定自旋，$r_t^2/t$ 为自由度 $m$、非中心参数 $t(W-A)$ 的非中心卡方。将它与参数 $tW$ 的参考律比较，用均值是非中心参数一半的 Poisson 数 $N$ 混合中心 $\chi^2_{m+2N}$。对两种参数单调耦合 $N$；自由度 $k$ 增到 $k+2$ 的总变差至多 $1/\sqrt{2k}$，因为密度比是 $x/k$。相加后对自旋平均，用 $EA=1$ 并用径向充分性得到

$$
 \big\|\mathcal L(\sigma,r_{[0,t]})-
       \mu\otimes\mathcal L_{\sqrt W}(r_{[0,t]})\big\|_{\rm TV}
       \le \frac{t}{2\sqrt{2m}} .                                      \tag{7}
$$

右侧参考半径来自任一固定长度 $\sqrt W$ 的横向漂移。故在 $t=o(\sqrt n)$ 时，即使看完整径向历史，也不能以固定正优势判定一个物理磁化带。这个结论适用于任意非线性径向决策。

在 $W=o(\sqrt n)$ 的尺度上，过渡窗口本身可识别。沿 $Y^2\Rightarrow A_*$ 的子列，在 $t=s\sqrt n$ 令 $H_s=[mt+t^2W-r_t^2]/n$，则在每个固定紧时间区间

$$
        (Y^2,H_s)\ \Longrightarrow
          (A_*,s^2A_*+\sqrt2\,\widetilde B_{s^2}),                      \tag{8}
$$

其中 $\widetilde B$ 独立于 $A_*$。证明时 $m$ 个独立标准布朗坐标 $B_j(s)$ 的中心平方和除以 $\sqrt n$ 构成连续鞅，括号为 $4n^{-1}\sum_{j\le m}\int_0^s B_j(v)^2dv$，在紧时间区间依概率一致趋于 $2s^2$。这由逐时大数律与括号单调性得到。连续鞅中心极限定理给 (8) 中的噪声。交叉项为 $2s n^{-1/4}\langle B(s),PX\rangle$，由 Doob 不等式其紧时间区间最大值的二阶矩至多 $C W/\sqrt n=o(1)$。前一噪声从始至终独立于自旋。

以上读法能在增长的真实热浴窗口工作。在[严格记录的二点界](vertical-response.md)下，$n\asymp R^3$、$w_i\le C/\chi_R$、$p_i^2\le C/n$、$W\le Cn/\chi_R$、$J_R=\chi_R^2/n\to\infty$。在 (3) 的掩码实验取 $\pi=J_R^{-1/2}$、$\ell=\tfrac12\log J_R$。于是保留点数 $n_I\asymp\pi n$ 以趋一概率成立，$L_I\to1$ 依均方成立（先对 $L_I^2$ 计算方差 $\le C/(\pi n)$）。$W_I=\pi^{-1}\sum I_iw_i$ 的期望为 $W$。取确定的 $\sqrt{\pi n}\ll t_R\ll\pi\chi_R$，可行性来自 $\pi J_R\to\infty$。在保留点上按 $e$ 做横向投影，(6) 给 $Y_I^2$ 的无偏估计，其平均条件噪声误差至多 $2\pi n/t_R^2+4W/t_R=o(1)$；空掩码不报告。每个格点的累计信噪比 $t_R w_i/\pi=o(1)$。

在 $1/2\le L_I\le2$ 上，$Y_I$ 在 $L^4$ 意义下逼近真实末时 $Y$。为见此，给定末时自旋时掩码仍独立，$\pi^{-1}\sum (I_i-\pi)a_i\sigma_i(\ell)$ 的四阶矩至多 $C[(\sum a_i^2/\pi)^2+\sum a_i^4/\pi^3]=o(1)$，因为 $\sum a_i^2\le C/\chi_R$、$\max a_i^2\le C/(n\chi_R)$。$L_I\to1$，并且末时 $Y$ 与掩码独立，$EY^4\le3$。在坏掩码上直接报告零，其对原磁化平方均方误差的贡献也趋于零。因此一项径向读数在每点信噪比趋零、真实热浴经过 $\ell\to\infty$ 后，仍以均方误差 $o(1)$ 读出原末时 $Y^2$。

这允许在一个有界条件磁化带上停止。给定掩码与径向历史的过滤 $\mathcal R_s$，写 $A_s=E(Y^2\mid\mathcal R_s)$、$C_s=\operatorname{Var}(Y^2\mid\mathcal R_s)$。上段给 $EC_{t_R}=o(1)$。由 $EY^2=1$、$EY^4\le3$，$1/2\le Y^2\le10$ 的概率有统一正下界。故在 $t_R$ 之前首次达到 $1/4\le A_s\le12$ 且 $C_s\le1/16$ 的概率也有统一正下界。条件分布由径向似然给出连续版本。命中时条件均值为零，原末时磁化的负条件四阶累积量为 $2A_s^2-C_s\ge1/16$。释放条件信息的精确公式为

$$
               E[-\kappa_4(Y\mid\mathcal R_s)]
                  =D+3\operatorname{Var}(A_s),                         \tag{9}
$$

在截于 $t_R$ 的停时也成立。在恢复区 $\operatorname{Var}(A_{t_R})=2-D-o(1)$，故这个条件下界可与 $D\to0$ 共存。对无条件原题，(2)–(5) 要求在原单位上给停止后的超额方差损失或固定观测强度的横向二次响应一个统一正下界。径向功率在 (7) 的时间尺度内提供的信息趋零，增长强度取得的 (9) 仍需扣掉方差补偿。
