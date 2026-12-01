# 同一四副本宇称的局域量子测量与经典未来记录

在精确临界三维原无限自由态取四个独立副本，$P_x=\prod_j Z_x^{(j)}$，$P_x(t)=e^{itD_R}P_xe^{-itD_R}$，$D_R=R H^{(4)}$，$c_R=b_RR^3$。取 SQ 尺度，非负紧空间盘 $a$ 与四枚非负归一磁源 $M_j(f_j)$ 均不为零。设 $\Omega=1$ 为真空切片律 $\pi_R$ 上的常数，置
$$
 Z_R=c_R^4 R^{-2}\sum_xa(x/R)P_x,\qquad
 X_R=\prod_{j=1}^4 M_j^{(j)}(f_j),\qquad
 \xi_R=e^{-s_R D_R}X_R\Omega,\quad s_R=\lfloor sR\rfloor/R,
 \qquad s>0.                                                       \tag{1}
$$
四源的形状和盘距可先选在 SQ 长磁腿的正余量内，各 $M_j$ 位于同一早层。$\xi_R$ 是实的、均值为零，所有固定阶零层 $L^p$ 范数一致有界，这来自真实整数 Markov 步、各盘的次高斯矩及四份独立性。令 $d_R=-\kappa_4(M(f_1),\ldots,M(f_4))$ 为一份原模型的四盘缺口。对任意预给的有界非空实时间开区间 $I$，下述两项在相同空间盘和相同尺度成立。

* 在由 $\{P_x(t): x/R\in\operatorname{supp}a,\ t\in I\}$ 生成的真实量子算符代数内，存在一份明确的正收缩 $0\le E_R\le1$，及两种严格为正的切片纯态 $u_{R,+},u_{R,-}$。测 $E_R$ 时，两态的概率差有尺度无关的正下界。时间窗、空间形状、时间核及最后施加的函数都能在全部这些尺度取作相同。
* 从完全相同的两态分别按 $|u_{R,\pm}|^2\pi_R$ 抽初始切片，再按原 Markov 转移向前。即使读取未来全空间、全时间的全部 $P$，两种记录的总变差距离也至多 $C d_R$。因此若 $d_R\to0$，任何利用这一经典记录、允许辅助随机性的规则，要同时复现上述两种量子概率，都有尺度无关的最坏误差。

此结论来自单份四副本轨道的真实反射正性和同一组 $P$ 的非对易实时间算符，不需要构造两条轨道之间的反射正重抽。以下还说明经典未来制备的 Hilbert 闭包与量子可达闭包相同，而趋于 Wick 时，相关的有界量子态有固定质量落到一个可以用**只观察经典 $P$** 定义的趋零奇异值区间。[原四副本预测不等式](four-replica-prediction.md) · [保持乘积的联合重抽约束](replica-resampling-transfer.md)

## 由有界实时间窗实际制备四磁态

令 $\zeta_R=Z_R\Omega$。对 $\Lambda\ge1$，其正谱满足
$$
            \|{\bf1}_{D_R\le\Lambda}\zeta_R\|^2
                               \le C_a(1+\Lambda)^6 .                \tag{2}
$$
一处 $P_x\Omega$ 的谱是四份单点真空磁谱的卷积，每条 $c_R Z_x\Omega$ 的 $[0,\Lambda]$ 质量至多 $C(1+\Lambda)^{3/2}$。总能窗保每份都在同一窗；空间格和用三角不等式。这个原格估计不需要 Gaussian 切向。尤其对固定 $q>3$ 有 $\|(1+D_R)^{-q}\zeta_R\|\le C_q$。给定任意实或复 $g\in C_c^\infty(I)$，实际有界磁包 $B_R(g)=\int_I g(t) Z_R(t)\,dt$ 属于上述局域量子代数；固定 $R$ 的算子范数可以依尺度。由[有序点乘磁场的原能壳 (4)–(6)](ordered-replica-wick-field.md#格距以上与以下的真能壳)，涉及 $B_R(g),B_R(g)^*$ 的任意固定长度真空字均有与尺度无关的范数预算。这里用的是该文证明中的原格估计，它在识别 Gaussian 极限之前已成立。

对给定 $\tau>0$、$v_R=e^{-\tau_R D_R}\zeta_R$，其中 $\tau_R=\lfloor\tau R\rfloor/R$，或 $v_R=\chi(D_R)\zeta_R$、$\chi\in C_c^\infty([0,\infty))$ 固定，有
$$
 \forall\delta>0\quad \exists C_{\delta,I}<\infty,\quad
      A_R\in W^*(P_x(t):x/R\in\operatorname{supp}a,\ t\in I),\quad
      \|A_R\|\le C_{\delta,I},\qquad
                  \|A_R\Omega-v_R\|\le\delta                        \tag{3}
$$
于一切充分大 SQ 尺度。按固定误差可先选同一时间核及同一个有界函数。为证明，复时间核 $\widehat g(E)=\int_I g(t)e^{itE}dt$ 在正半轴的带权 $C_0$ 范数 $\sup_{E\ge0}(1+E)^q|\cdot|$ 中的复线性张成稠密。若有限复测度 $\nu$ 消去所有加权变换，$\mu=(1+E)^q\nu$ 的 Fourier 边值分布在 $I$ 为零。取整数 $m>q$，$F(z)=\int e^{izE}(1-iE)^{-m}\,d\mu(E)$ 在上半平面有界全纯、连续到边界，且 $(1-\partial_t)^mF=0$ 于 $I$；故该段边值为 $e^t$ 乘次数 $<m$ 的多项式。减去此整函数后作零边值反射，得到全上半平面相同；$F$ 在整条实轴有界迫使多项式为零。Fourier 唯一性给 $\nu=0$。Hahn–Banach 即证稠密。用它逼近 $e^{-\tau E}$ 或 $\chi(E)$，并用 (2)；舍去取整 $\tau_R-\tau$ 的费用由同一带权范数控制。

从而 $B_R(g)\Omega$ 一致逼近 $v_R$，但 $B_R(g)$ 未必自伴。取
$$
      A_R=B_R(g)(1+B_R(g)^*B_R(g)/L^2)^{-1/2},\qquad \|A_R\|\le L .
$$
极分解和 $1-(1+x)^{-1/2}\le x/2$ 给真空误差至多 $\langle(B_R^*B_R)^3\rangle^{1/2}/(2L^2)$，六插入的一致预算可先固定 $L$。这证明 (3)，正误差固定时不需要付 $c_R^4$ 的算子范数。$A_R$ 属于同一时空窗的代数，是固定时空磁包的有界算符函数；此处控制算子范数，不对实现它所需的基本门数作估计。

## 同一对正初态给出的实际区分

真空重叠
$$
       b_R^{\,*}=\langle \xi_R,\zeta_R\rangle
          = R^{-2}\sum_x a(x/R)\prod_{j=1}^4
                \{c_R\langle M_j(f_j)\Omega,e^{-s_RD_R^{(j)}}Z_x\Omega\rangle\}
                      \ge c_0>0                                     \tag{4}
$$
只含四条正热磁腿。$D_R^{(j)}=RH^{(j)}$，$b_R^{\,*}$ 与原归一 $b_R$ 不同。对任一另给的固定 $\tau>0$ 在这些盘的余量内，$\langle \xi_R,e^{-\tau_R D_R}\zeta_R\rangle$ 也有固定正下界，只需将两段正热时间相加。[四条原磁腿的正下界](local-parity-lorentz-response.md#同一检测在固定真能窗内的态)

为了对两种实正初态用一个自伴效果，在 $I$ 内选取一枚固定**实** $g$。令 $w(E)=(1+E)^q e^{-sE/2}$。函数 $w(E)\int_Ig(t)\cos(tE)dt$ 的实线性张成在实 $C_0([0,\infty))$ 中稠密：若有限实测度 $\nu$ 消去它们，则 $w(E)\,d\nu$ 的余弦变换在 $I$ 为零。指数权使变换在 $|\Im t|<s/2$ 解析，故在全实轴为零，对称延拓测度的 Fourier 唯一性给 $\nu=0$。特别可用一个实 $g$ 使 $\sup w(E)|\int g(t)\cos(tE)dt-1|$ 小于预定的任一正数。各切片磁源与转移都是实的，故在 $\operatorname{Re}\langle\xi_R,B_R(g)\Omega\rangle$ 中恰取余弦变换。用 $s_R\ge s/2$、(2)、$\|X_R\Omega\|\le C$ 与 (4)，可固定该误差使
$$
              \operatorname{Re}\langle\xi_R,B_R(g)\Omega\rangle
                              \ge c_0/2 .
$$
由真实六插入界 $\|B_R(g)^3\Omega\|\le C_g$，对充分小而固定的 $\eta>0$，
$$
 E_R={1+\sin(\eta B_R(g))\over2},\qquad
 0\le E_R\le1,\qquad
                  \operatorname{Re}\langle\xi_R,E_R\Omega\rangle\ge c_1>0 .
                                                                    \tag{5}
$$
这里用 $\langle\xi_R,\Omega\rangle=0$，并用 $|\sin u-u|\le |u|^3/6$。选定 $\eta$ 后它不随原尺度改变。对一个时间窗口内各次实际 $P(t)$ 的线性积分先取自伴磁包，再作这一个有界函数。该操作只使用 $P$ 的量子代数。

将 $\xi_R$ 视为同一切片上的实函数。取充分小的固定 $\varepsilon>0$，以 $a_\pm=|\xi_R|\pm\xi_R$ 定义
$$
   u_{\pm}=
     {\sqrt{1+\varepsilon a_\pm}\over\sqrt{1+\varepsilon E|\xi_R|}} .
$$
两纯态单位归一，逐点有一致正下界，且所有固定切片矩一致。由 $|\sqrt{1+x}-1-x/2|\le x^2/8$、$\|\xi_R\|_4\le C$、$\|E_R\|\le1$，
$$
 \langle u_+,E_Ru_+\rangle-\langle u_-,E_Ru_-\rangle
    ={2\varepsilon\operatorname{Re}\langle\xi_R,E_R\Omega\rangle
              +O(\varepsilon^2)\over 1+\varepsilon E|\xi_R|}
                          \ge c_2\varepsilon .                      \tag{6}
$$
两者的实正振幅排除了以初态相位作为额外信息的可能。

令 $\mathcal P_+$ 表自零时起所有格点的经典 $P$ 历史。在原平稳真实轨道律中以 $|u_\pm(\eta_0)|^2$ 倾斜，所见记录律记为 $\mu_\pm^{P,+}$。它们的总变差距离精确为
$$
 \|\mu_+^{P,+}-\mu_-^{P,+}\|_{\rm TV}
     ={\varepsilon\|E[\xi_R\mid\mathcal P_+]\|_1
                            \over1+\varepsilon E|\xi_R|}
     \le {\varepsilon d_R\over2(1+\varepsilon E|\xi_R|)} .          \tag{7}
$$
条件于零层切片，真实过去与未来独立，过去 $-s_R$ 的四磁源之积 $X$ 所给条件期望正是 $\xi_R$。故对任何未来 $P$ 测试 $b$ 有 $E[\xi_R b]=E[X b]$；[全时空四副本预测不等式 (1)](four-replica-prediction.md) 给它的 $L^\infty$ 对偶上界 $d_R/2$。这是用原 Markov 过程由上述两初态抽出的真实未来记录。(6)–(7) 意味着任何只见该记录的二值测量模拟，其在这两状态的最坏概率误差至少 $(c_2\varepsilon-\|\mu_+^{P,+}-\mu_-^{P,+}\|_{\rm TV})/2$。加入独立随机数也服从同一 TV 收缩。若原磁化 SQ 趋 Gaussian，$d_R\to0$，该最坏误差沿这些尺度严格离零。

这同一个有界探针还有可直接测量的非对易伴侣。对 $0<e\le1$，单点 $c_R Z_x\Omega$ 的 $D_R^{(j)}\le e$ 正谱质量由 $k\asymp R/e$ 的长热二点上盖为 $Ce$，这是 SQ 外尺度的滑动红外界。四份独立谱和空间求和如 (2)，给 $\|{\bf1}_{D_R\le e}\zeta_R\|\le C e^2$。[原点磁态低能预算](local-parity-lorentz-response.md#四个较早的磁源与一枚较晚的单格点检测) 由 (4) 后所得下界，$\|B_R(g)\Omega\|$ 离零；低能部分至多 $C_g e^2$，因此
$$
       \frac12\left|\omega([B_R(g),B_R(g')])\right|
         =\int_0^\infty E|\widehat g(E)|^2\,d\rho_{\zeta_R}(E)\ge c_g>0 .
$$
恒等式用实 $g$、$\widehat{g'}(E)=-iE\widehat g(E)$ 及同一真空谱。两份正弦分别在真空使用六矩余项，由 Cauchy–Schwarz 得
$$
     \left|\omega\big([\sin(\eta B_R(g)),\sin(\eta B_R(g'))]\big)\right|
                              \ge c'_g\eta^2                         \tag{8}
$$
于充分小的固定 $\eta$，可同 (5) 取相同值。两窗都在预定 $I$ 内。两枚裸 $P$ 的乘积与交换子对每一原副本的全局翻转都是偶的，故其真空向量同四磁目标 $\xi_R$ 的内积恰为零。从该真空读取非对易性与制备四磁方向分别由 (8)、(3) 给出。

## 用原宇称反射二次型定位制备成本

固定 $R$，令 $\mathcal X_R=L^2(\mathcal P_+)$，$\mathcal H_R=L^2(\pi_R)$。原 Markov 制备映射及其伴随为
$$
         K B=E[B\mid\eta_0],\qquad K^*v=E[v(\eta_0)\mid\mathcal P_+].
$$
取 $J=K^*K$ 于 $\mathcal X_R$，$G=K K^*$ 于 $\mathcal H_R$，二者都为正收缩。对任意两个 $P$ 未来测试，$J$ 由同一条实际轨道的观测完整给定，
$$
      \langle B,JC\rangle_{\mathcal X_R}
                   =E[\overline{B(\Theta P)}\,C(P)].                \tag{9}
$$
$\Theta$ 是关于初始切片的原时间反射；条件于切片，两个半空间独立且同分布。特别 $J$ 只需要经典可见记录的前后反射矩。它不是物理时间转移 $e^{-D_R}$。

忽略制备费用时，$\overline{\operatorname{Ran}K}$ 恰等于全部实时间 $P$ 算符作用于真空的闭线性空间，同样等于 $\overline{W^*(P_x(t): t\in I,\ x\in\mathbb Z^2)\Omega}$。事实上，经典未来柱函数的 Walsh 字符在 $\mathcal X_R$ 稠密，它们的 $K$ 像正是按时间次序以非负整数热步隔开的 $P$ 乘积真空向量。这个闭空间在 $T=e^{-D_R/R}$ 与零时 $P_x$ 下不变；两者自伴，故在所有真实幺正时间及这些乘法下也不变。反之，以全部实时间生成的真空空间在所有幺正时间下不变，自然包含热步和先前的热字。限制到一个开窗时，若向量 $w$ 与所有窗内词正交，则 $\langle w,P_{x_1}(t_1)\cdots P_{x_n}(t_n)\Omega\rangle$ 在 $I^n$ 消失。在变量 $t_1,t_2-t_1,\ldots,t_n-t_{n-1}$ 的每个上半平面内它有界全纯、连续到实边，因为中间只有正能演化及有界乘法。$I^n$ 的像含有实开矩形，逐个变量作零边值反射，得到对全实时间都为零。闭包相等。若在两边都限制 $x$ 属于同一固定站集，论证同样成立。

取 $k=\lfloor\tau R\rfloor$，令 $F_R^0=c_R^4 R^{-2}\sum_xa(x/R)P_x(k)$ 为确实可见的未来切片量。则 $v_R=K F_R^0=e^{-\tau_R D_R}\zeta_R$，$\|v_R\|\le C$、$|\langle\xi_R,v_R\rangle|\ge c_3$。另一方面 (7) 所用的一阶预测界与条件 Jensen 的全阶矩给
$$
    \|G^{1/2}\xi_R\|_2=\|K^*\xi_R\|_2\le
            e_R=C\sqrt{d_R}\,[1+\log_+(1/d_R)].                    \tag{10}
$$
对 $d_R=0$ 右侧取零。推导可在 $|K^*\xi_R|\le C[1+\log_+(1/d_R)]^2$ 处截尾，余部由 $\|K^*\xi_R\|_p\le Cp^2$ 支付。[四盘源的经典均方预测预算](local-parity-lorentz-response.md#从经典四副本观测制备该态的费用)

任取 $\lambda>0$，$\|{\bf1}_{G>\lambda}\xi_R\|\le e_R/\sqrt\lambda$。在 $d_R\to0$ 的任一子列，取 $\lambda_R=C' e_R^2<1$，固定 $C'$ 充分大。因 $v_R\perp\ker G$，至少有一份尺度无关的**正奇异谱**落在极小区间，
$$
 \|{\bf1}_{0<G\le\lambda_R}v_R\|^2
    =\int_{(0,\lambda_R]} u\,d\langle F_R^0,{\bf1}_{J\le u}F_R^0\rangle
                           \ge c_4>0.                               \tag{11}
$$
下盖按 (10) 先去掉 $G>\lambda_R$ 的重叠，再用 $\|\xi_R\|\le C$；等号由 $K$ 的极分解。该量完全可用 (9) 表示。对任何 $\|B\|_{\mathcal X_R}\le L$，在这个区间 $\|{\bf1}_{0<G\le\lambda_R}KB\|\le L\sqrt{\lambda_R}$，所以与量子局域代数依 (3) 有界制备的同一 $v_R$ 存在实际距离。更一般地，若要从 $P$ 未来记录正则化制备 $v_R$，最小化 $\|KB-v_R\|^2+\alpha\|B\|^2$ 的精确解为 $B_\alpha=(J+\alpha)^{-1}J F_R^0$，其中所有输入及 Gram 均由 (9) 读取。无界成本时闭跨度完全相同；(11) 定位了在趋于 Wick 的反设下无法以固定经典均方成本获取的那份四磁态。当前仍无原格输入将 (11) 的正谱区间一致抬离零，尚未由此推出正常数 Binder 下界。

## 由一层新记录获得的真时间正核

令 $S$ 为经典未来 $P$ 历史的前移，$SB$ 将 $B$ 的全部指标向未来移一格。原律平移不变，故 $S$ 在 $\mathcal X_R$ 等距，其像恰为只依赖 $k\ge1$ 层的闭子空间。原 Markov 性给出精确交织
$$
        KS=TK,\qquad S^*K^*=K^*T,\qquad
        Q:=G-TGT=K(1-SS^*)K^*\ge0 .                               \tag{12}
$$
记 $\mathcal P_{\ge k}$ 为自第 $k$ 层起的可见未来。对任意切片向量 $v$，
$$
 \langle v,T^k Q T^k v\rangle
 =\big\|E[v(\eta_0)\mid\mathcal P_{\ge k}]
            -E[v(\eta_0)\mid\mathcal P_{\ge k+1}]\big\|_2^2 .
                                                                    \tag{13}
$$
确实两条件期望是对 $K^*v$ 的嵌套正交投影，分别为 $S^k S^{*k}$、$S^{k+1} S^{*(k+1)}$。因此 $G=\sum_{k=0}^{n-1}T^kQ T^k+T^n G T^n$。无限和在正算子强拓扑收敛，其余项趋于 $\Pi_0G\Pi_0$，$\Pi_0={\bf1}_{T=1}$。这直接联系了物理正转移和经典未来后验的每一笔新增信息。特别对于 (1) 的宏观四磁源，(10) 把 (13) 的全部非负项之和限制在 $e_R^2$ 内。

真实时间相位也不能避开这项后验限制。任给固定紧实时间集 $I_0$，存在 $0<\theta_{I_0}\le1$ 及有限常数使
$$
       \sup_{t\in I_0}\|K^* e^{itD_R}\xi_R\|_2
                   \le C_{I_0}\,(e_R+R^{-1})^{\theta_{I_0}} .      \tag{14}
$$
由 (12)，每个非负整数格距有 $\|G^{1/2}T^k\xi_R\|\le e_R$。向量 $F(z)=G^{1/2}e^{-zD_R}\xi_R$ 在 $\Re z>-s/3$ 因 (1) 的热缓冲而一致全纯有界。对某个固定正实热区间，如 $1\le u\le2$，用最近 $k/R$ 的真整步逼近；$\|D_R e^{-(u+s_R)D_R}X_R\Omega\|\le C$ 保证 $\|F(u)\|\le e_R+C/R$。在该右半平面的固定有界子域挖去正实区间的内部小段，使所有 $-it$、$t\in I_0$ 仍位于同一紧内部；各点到实缝的调和测度有固定正下盖。对标量 $\langle w,F(z)\rangle$ 用两常数定理，再在单位 $w$ 上取上确界即得 (14)。左端正等于这些真实时间磁态在未来宇称后验中的 $L^2$ 可见度。若反过来能在固定实时间取其中一个正下界，(14) 与 (10) 便给原四盘正常数缺口。这一步需要的是同一原轨道实际给出的后验信息，而 (5) 的量子代数已能在该窗以有界范数工作。
