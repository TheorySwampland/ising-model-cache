# 普通 pin 历史的全时间形成规律与无对数单跳界

日期：2026-10-29（UTC；客户端日期 2026-10-28，
America/Los_Angeles）。第十批起点
main@5ac7ff843f664eb4213c0999b180b8ca491448d2；
恢复后完整重读本单元 ENTRY.md。
本文为作者探索性推导，不是独立复核或文献首创声明。
其他 unit 只读；只新增本稿。

## 结果与范围

本稿研究同一原源、同一普通独立 pin 过程在**单条历史**上
何时形成响应。新增的核心是：

1. 残余 current 的单点恒等式给出椭圆约束
   $d_i^2+k_i^2/(4v_A)\le c_i^2$，进而真实方差单跳满足
   $\ell_i(A)\le\min\{v_A,2c_i\sqrt{v_A}\}$。
   原方差一族因此有 $\ell_i\le2M_R$，去掉 IP20 的对数因子。
2. 单条普通 pin 历史的全部方差损失构成一个时间概率
   $\nu_\omega^{\,v}$。它与自身退火 law 在**全时间**上满足
   $$
   E\,W_1\!\left(\log_*\nu_\omega^{\,v},
                \log_*E\nu_\omega^{\,v}\right)
   \le C_f\sqrt{M_R\log(\mathrm e/M_R)}\longrightarrow0.
   $$
   证明用产品记录的方差张量化、精确耗尽预算和已付端点。
   这不是旧 IP23 对同一路径补偿量的比较，也不重述 IP/CR
   的退火累计分布界。
3. 对真正归一化的路径纯非线性时间 law，得到统一于全部时间
   的对数 Lévy 收敛，即允许趋零乘性时移及趋零概率误差的
   quenched 形成规律。由此在 $t\asymp B_R^{-1/2}$ 上，实际
   路径的累计纯响应不超过 $B_Rt^2/2+o_{\mathbb P}(1)$。
   固定响应比例 $q$ 的路径触发时刻至少为
   $(\sqrt{2q}-o_{\mathbb P}(1))/\sqrt{B_R}$。

上下端都在原源归一化中计算。没有推出在
$C/\sqrt{B_R}$ 内捕获固定正比例的上界，也没有证明 Binder
正幅度。对归一化纯 law 不把小 TV 误差直接送入无界对数
Wasserstein 距离；第 8 节另外支付回归时间的对数尾并明确其范围。

## 1. 原残余 current 给条件响应的椭圆约束

先取有限零场自由铁磁 Ising 图和非负有限源，写

$$
\begin{gathered}
X=\sum_{i\in S}w_i\sigma_i,\qquad
v_0=\mu X^2>0,\quad W=\sum_iw_i,\quad
c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,\\
m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,\quad
m_i=\mu_A\sigma_i,\quad r_i=1+m_i,\\
d_i=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\qquad
k_i=-\kappa_{3,\mu_A}(X,X,\sigma_i)\ge0,\\
\delta_i=d_i/r_i,\qquad \zeta_i=k_i/r_i,\qquad
\ell_i=v_A-v_{A+i}=\zeta_i+\delta_i^2.
\end{gathered}
\tag{NF1}
$$

$\mu_A$ 是原模型在 $\sigma_A=+$ 下的条件 law；
源权保持不变。已有 GKS/GHS 给 $0\le d_i\le c_i$、
$0\le v_A\le v_0$。重复 pin 的所有增量为零。

采用 [FP4、FP9–FP10][FP] 的原完整 sourced-plus-vacuum
分量 measure
$\Lambda_A=v_0\mathbf1_{\{C\cap A=\varnothing\}}R_A(C)^2\mathbb Q$，
其质量为 $v_A$。记
$Y_i(C)=\mathbf1_{\{i\notin C\}}\mu_{H\setminus C,A}\sigma_i$。
那些精确式给

$$
\begin{gathered}
k_i=2\int(m_i-Y_i)\,d\Lambda_A,\qquad
\int(m_i-Y_i)^2\,d\Lambda_A
 =\Lambda_A(i\in C)-d_i^2,\\
\Lambda_A(i\in C)\le v_0\mathbb Q(i\in C)=c_i^2.
\end{gathered}
\tag{NF2}
$$

最后一步保留 $R_A^2\le1$ 和原 visit identity；
没有在 pin 后重新抽一个 current law。
若 $v_A>0$，Cauchy–Schwarz 因而给新约束

$$
\boxed{\qquad
d_i^2+\frac{k_i^2}{4v_A}
\le\Lambda_A(i\in C)\le c_i^2.
\qquad}
\tag{NF3}
$$

$v_A=0$ 时所有相应累积量与跳跃均为零。
NF3 比仅分别控制 $d_i$ 或 $k_i$ 更强：条件协方差保留得越多，
这个位置还能承担的三阶响应就越小。

### 无对数单跳界

由 $r_i\ge1$，先保留原式
$\ell_i=k_i/r_i+d_i^2/r_i^2$。
若 $0<c_i\le\sqrt{v_A}$，NF3 与
$\sqrt{1-u}\le1-u/2$ 给

$$
\begin{aligned}
\ell_i
&\le2\sqrt{v_A}\sqrt{c_i^2-d_i^2}+d_i^2\\
&\le2c_i\sqrt{v_A}
 +\left(1-\frac{\sqrt{v_A}}{c_i}\right)d_i^2
\le2c_i\sqrt{v_A}.
\end{aligned}
$$

若 $c_i>\sqrt{v_A}$，直接用 $\ell_i\le v_A$ 即可；
$c_i=0$ 时 NF3 给 $\ell_i=0$。因此

$$
\boxed{
0\le\ell_i(A)\le\min\{v_A,\,2c_i\sqrt{v_A}\}
\le\Omega:=\min\{v_0,\,2M\sqrt{v_0}\}.
}
\tag{NF4}
$$

它在每个实际正 pin 背景成立，不需要 DSS 尾截断。
对原方差一族可取 $\Omega_R=\min\{1,2M_R\}$。
这改善 IP20 的
$\min\{1,10M_R\sqrt{\log(\mathrm e/M_R)}\}$；
旧定义仍是有效上界，只是不再需要其对数损失。

NF3 还有一个同源收缩。对向量
$(d_i,k_i/(2\sqrt{v_A}))$ 用加权三角不等式，利用
$\sum_iw_id_i=v_A$、$\sum_iw_ic_i=v_0$，得到

$$
\boxed{
[-\kappa_{3,\mu_A}(X)]^2
\le4v_A(v_0^2-v_A^2),\qquad
K_0(A):=\sum_iw_i\zeta_i
\le2\sqrt{v_A(v_0^2-v_A^2)}.
}
\tag{NF5}
$$

这是两个方差端点的上界，不把它反向当成正生产下界。

## 2. 单条普通 pin 历史的方差损失概率

各点以原速率 $w_i$ 独立首次到达，记 $\tau_i$ 为其到达时间、
$A_t=\{i:\tau_i\le t\}$。位置出生独立，条件 Ising 相互作用
仍然全部保留。对这条完整路径 $\omega$ 定义

$$
\begin{gathered}
\nu_\omega^{\,v}
 =\frac1{v_0}\sum_{i\in S}
       \ell_i(A_{\tau_i-})\,\delta_{\tau_i},\\
\nu_\omega^{\,v}((0,t])
 =1-\frac{v_{A_t}}{v_0},\qquad
\nu_\omega^{\,v}((0,\infty))=1,\\
V_0(t)=E v_{A_t},\qquad
\bar\nu^{\,v}=E\nu_\omega^{\,v},\qquad
\bar\nu^{\,v}((t,\infty))=V_0(t)/v_0.
\end{gathered}
\tag{NF6}
$$

所有点最终到达，最后 $v_{A_\infty}=0$，所以每条路径的质量
恰为一。该概率和其退火边缘是 IP16、IP25 已有的对象；
下面新增的是单条路径与退火 law 的全时间集中。

## 3. 产品记录的方差在对数时间上可积

固定 $t$，$A_t$ 是独立 Bernoulli 集合，参数
$q_i=1-e^{-tw_i}$。产品方差张量化给

$$
\operatorname{Var}(v_{A_t})
\le\sum_iq_i(1-q_i)
 E_{A_t\setminus\{i\}}\ell_i(A_t\setminus\{i\})^2.
$$

可由依次揭示 Bernoulli 坐标的 Doob martingale 证明：各层
增量正交，再对未揭示坐标用 Jensen，得到右侧条件单坐标
方差之和。这里没有 Ising 记录独立性的额外假设。

另一方面，精确出生导数为

$$
-V_0'(t)=\sum_iw_i(1-q_i)
 E_{A_t\setminus\{i\}}\ell_i(A_t\setminus\{i\}).
$$

用 NF4 的 $\ell_i^2\le\Omega\ell_i$ 和
$q_i\le tw_i$，得到

$$
\boxed{
\operatorname{Var}(v_{A_t})
\le\Omega\,t[-V_0'(t)].
}
\tag{NF7}
$$

对 $t$ 按 $dt/t$ 积分，利用总方差下降为 $v_0$：

$$
\boxed{
\int_0^\infty
\operatorname{Var}\!\left(\frac{v_{A_t}}{v_0}\right)\frac{dt}{t}
\le\frac{\Omega}{v_0}.
}
\tag{NF8}
$$

这个全时间预算不要求截断形成时间或先知道其位置。
它也不声称每个固定时刻的方差都小：若退火响应非常陡，
NF7 的瞬时右侧可以大。正确结论是对数时间上的积分集中。

## 4. 两端可付的全时间 log-Wasserstein 界

需要控制对数时间的两端，而不能只把 NF8 乘一个无限区间长度。
令
$a_0(A)=\sum_iw_i\delta_i(A)^2$、
$\alpha=a_0(\varnothing)=\sum_iw_ic_i^2$，
$K=-\kappa_{4,\mu}(X)>0$。

首先，精确均值生成元满足
$v_A/2\le\mathcal G_0m_A\le v_A$。将均值从零积分到其最大值
$W$，给

$$
W\le\int_0^\infty V_0(t)\,dt\le2W.
\tag{NF9}
$$

这只是 IP12 的均值增量预算，也是 [CS27][CS] 的连续时间版本，
不列为新的退火平均时间结果。

在早端，[PM8][PM] 给实际纯非线性预算
$\mathscr I(t)\le(K/2+2M\alpha)t^2/(1-2Mt)$，
而累计回归 $\mathscr R(t)\le\alpha t$。因此

$$
1-\frac{V_0(t)}{v_0}
\le\frac1{v_0}
 \left[\alpha t+
       \frac{(K/2+2M\alpha)t^2}{1-2Mt}\right],
\qquad 2Mt<1.
\tag{NF10}
$$

对正时间概率取 $\log$ 的推前，使用实线一维
$W_1$ 的 CDF 积分公式。对任意 $0<a<b$、$2Ma<1$，有

$$
\boxed{
\begin{aligned}
&E\,W_1\!\left(\log_*\nu_\omega^{\,v},
                  \log_*\bar\nu^{\,v}\right)\\
&\quad\le
\frac{2\alpha a}{v_0}
+\frac{(K/2+2M\alpha)a^2}{v_0(1-2Ma)}
+\sqrt{\frac{\Omega}{v_0}\log\frac ba}
+\frac{4W}{v_0b}.
\end{aligned}}
\tag{NF11}
$$

证明如下。实线 CDF 变量换成 $y=\log t$ 后，距离为
$\int_0^\infty |v_{A_t}/v_0-V_0(t)/v_0|\,dt/t$。
在 $[a,b]$ 上，先用期望绝对差不超过标准差，再对 $dt/t$
用 Cauchy–Schwarz，NF8 给第三项。
在 $(0,a)$，一个 $[0,1]$ 随机变量的平均绝对差不超过其
距上端一的平均距离的二倍；用 NF10 积分，得到前两项。
在 $(b,\infty)$，改用距下端零的距离二倍，再用 NF9 和
$t^{-1}\le b^{-1}$，得到最后一项。
可先在有限对数区间使用 CDF 公式，再用这些正尾界通过极限，
所以同时支付对数一阶矩的有限性。

等价地，设 $\tau_\omega^{\,v}(q)$ 和
$\bar\tau^{\,v}(q)$ 分别是 NF6 两个概率的广义分位时刻，
$0<q<1$。同一个分位参数的最优耦合给

$$
W_1\!\left(\log_*\nu_\omega^{\,v},\log_*\bar\nu^{\,v}\right)
=\int_0^1\left|
   \log\frac{\tau_\omega^{\,v}(q)}{\bar\tau^{\,v}(q)}
          \right|\,dq.
\tag{NF12}
$$

这是实际单条历史的方差损失触发时钟，而不是重新定义的磁场
响应或最近零点 law。

## 5. 原临界族的定量全时间 quenched 收敛

采用同一固定非零非负紧支光滑 $f$，以原无限临界自由方差
归一化为 $\mu X_R^2=1$。保留已付输入

$$
\begin{gathered}
M_R\to0,\qquad 1\le M_RW_R\le A_f,\qquad
0<B_R\le2,\qquad \alpha_R\le M_R,\\
\eta_R=m_c(W_R\|w_R\|_\infty)\to0,\qquad
B_RW_R^2\eta_R^2\ge3/8,\qquad
M_R/\sqrt{B_R}\to0.
\end{gathered}
\tag{NF13}
$$

最后一界来自 PE12 与 $M_RW_R\le A_f$。
它不要求 $B_R$ 有正下界。
先在固定 $R$ 耗尽有限自由外盒，保持原系数；
NF2–NF11 的条件矩和有限产品记录通过极限。
下文在实际无限态的有限源上使用 $v_0=1$。

设

$$
L_R=\log(\mathrm e/M_R),\qquad
\rho_R=\sqrt{M_RL_R},\qquad
a_R=\rho_R/\sqrt{B_R},\qquad
b_R^{\,\mathrm{cut}}=W_R/\rho_R.
\tag{NF14}
$$

$b_R^{\,\mathrm{cut}}$ 是截断时刻，不是 Lee–Yang 的最近零点
逆平方参数。充分大 $R$ 时 $\rho_R\to0$、
$2M_Ra_R\to0$，且 $a_R<b_R^{\,\mathrm{cut}}$。
由 $W_R\le A_f/M_R$、$B_R\le2$，

$$
\log\frac{b_R^{\,\mathrm{cut}}}{a_R}
=\log\frac{W_R\sqrt{B_R}}{M_RL_R}
\le C_f+2L_R.
$$

非空性则由 $W_R\sqrt{B_R}\to\infty$ 保证。
在 NF11 中取这些截断和 $\Omega_R\le2M_R$：
早端第一项至多 $2\rho_R M_R/\sqrt{B_R}=o(\rho_R)$；
第二项为 $O(\rho_R^2)$；中段和晚端均为 $O_f(\rho_R)$。
所以得到全时间结论

$$
\boxed{
E\,W_1\!\left(\log_*\nu_{\omega,R}^{\,v},
             \log_*\bar\nu_R^{\,v}\right)
\le C_f\sqrt{M_R\log(\mathrm e/M_R)}
\longrightarrow0.
}
\tag{NF15}
$$

这里对数因子的支付明确来自 $M_R\log(\mathrm e/M_R)\to0$。
即使只使用旧 IP20，也有
$\Omega_R\log(\mathrm e/M_R)
\le10M_R[\log(\mathrm e/M_R)]^{3/2}\to0$；
没有从单纯的 $\Omega_R\to0$ 默认推出可乘任意对数。

由 NF12，另一个直接表述是

$$
\boxed{
E\int_0^1\left|
\log\frac{\tau_{\omega,R}^{\,v}(q)}
         {\bar\tau_R^{\,v}(q)}
\right|dq
\le C_f\rho_R.
}
\tag{NF16}
$$

因此若独立均匀抽取一个方差损失分位 $q$，实际触发时刻与
其退火分位时刻的比值，其对数在 $L^1$ 中趋零。
对指定固定 $q$，没有在缺少退火分位正则性时删去邻近分位误差；
下一节给统一且不需要该正则性的陈述。

## 6. 实际纯非线性 law：全时间乘性时移比较

对两实线概率，用 $d_{\rm L}$ 表示 Lévy 距离：
$d_{\rm L}(\mu,\nu)\le\varepsilon$ 意味着两个 CDF 在横向
$\varepsilon$ 位移和纵向 $\varepsilon$ 误差下互相夹住。
若 $W_1(\mu,\nu)\le\varepsilon^2$，最优耦合和 Markov
不等式给 $d_{\rm L}\le\varepsilon$。NF15 因而给

$$
P\!\left\{
d_{\rm L}(\log_*\nu_{\omega,R}^{\,v},
          \log_*\bar\nu_R^{\,v})>\varepsilon
\right\}
\le C_f\rho_R/\varepsilon^2.
\tag{NF17}
$$

沿同一条历史，定义实际原子纯非线性和回归子测度

$$
\begin{gathered}
\mathsf N_\omega
 =\sum_i\zeta_i(A_{\tau_i-})\,\delta_{\tau_i},\qquad
\mathsf R_\omega
 =\sum_i\delta_i(A_{\tau_i-})^2\,\delta_{\tau_i},\\
\nu_\omega^{\,v}=\mathsf N_\omega+\mathsf R_\omega,\qquad
S_\omega=\mathsf N_\omega(1)=1-r_\omega,\quad
r_\omega=\mathsf R_\omega(1),\\
a_R^{\rm reg}:=E r_\omega\le
e_R:=(2A_f+1)\eta_R\to0,\qquad
n_R=E S_\omega=1-a_R^{\rm reg}.
\end{gathered}
\tag{NF18}
$$

最后一行是既有 IP15–IP17 的全时间回归支付。
$S_\omega>0$ 时令
$\widehat{\mathsf N}_\omega=\mathsf N_\omega/S_\omega$；
$S_\omega=0$ 的事件概率至多 $e_R$，在其上任选一个概率作
定义即可。退火纯 law 始终定义为
$\widehat{\mathsf I}_R=E\mathsf N_\omega/n_R$，
而非先逐路径归一化再平均。

正子测度比较直接给

$$
d_{\rm TV}(\widehat{\mathsf N}_\omega,\nu_\omega^{\,v})
\le r_\omega,\qquad
d_{\rm TV}(\widehat{\mathsf I}_R,\bar\nu_R^{\,v})
\le a_R^{\rm reg}.
\tag{NF19}
$$

取任意 $\varepsilon_R\downarrow0$，满足
$\rho_R/\varepsilon_R^2\to0$、
$e_R/\varepsilon_R\to0$。例如可取
$\varepsilon_R=(\rho_R+e_R)^{1/3}$。
NF17–NF19 和 Markov 不等式给：以概率至少
$1-C_f\rho_R/\varepsilon_R^2-e_R/\varepsilon_R$，
对**全部** $t>0$，

$$
\boxed{
\widehat{\mathsf I}_R((0,e^{-3\varepsilon_R}t])
-3\varepsilon_R
\le\widehat{\mathsf N}_\omega((0,t])
\le
\widehat{\mathsf I}_R((0,e^{3\varepsilon_R}t])
+3\varepsilon_R .
}
\tag{NF20}
$$

这里还取充分大 $R$ 使 $e_R\le\varepsilon_R$。
这个结论允许在读完路径后选择 $t$ 或响应分位，因为事件
本身统一于全时间；没有把 ordinary pin 输入改成自适应源。

令 $\tau_\omega^{\rm nl}(q)$ 和
$\bar\tau_R^{\rm nl}(q)$ 为两种归一化纯 law 的分位时刻。
在同一高概率事件上，记 $\epsilon=3\varepsilon_R$，则

$$
\boxed{
e^{-\epsilon}\bar\tau_R^{\rm nl}(q-\epsilon)
\le\tau_\omega^{\rm nl}(q)
\le e^\epsilon\bar\tau_R^{\rm nl}(q+\epsilon),
\quad \epsilon<q<1-\epsilon .
}
\tag{NF21}
$$

这给实际上下形成时钟，保留必要的分位误差。
只有再证明退火分位在 $q$ 附近的相对正则性，才能把两端都
替换成同一个 $\bar\tau_R^{\rm nl}(q)$；本稿不假定该性质。

## 7. Binder 时间尺度上的实际路径下触发界

在 $t=s/\sqrt{B_R}$ 上，旧 CR9 给退火磁场上界；
PM8 新增的是普通纯非线性预算自己的

$$
\widehat{\mathsf I}_R((0,t])
\le
\frac{(B_R/2+2M_R\alpha_R)t^2}
     {n_R(1-2M_Rt)}.
$$

对每个固定 $S<\infty$，NF13 保证该界统一适用于
$t\le e^{3\varepsilon_R}S/\sqrt{B_R}$。
将它放入 NF20，并用
$M_R/\sqrt{B_R}\to0$、$M_R\alpha_R/B_R\to0$、$n_R\to1$，
得到新的 quenched 结论

$$
\boxed{
\sup_{0\le s\le S}
\left[
\widehat{\mathsf N}_\omega
 \bigl((0,s/\sqrt{B_R}]\bigr)-\frac{s^2}{2}
\right]_+
\xrightarrow{\mathbb P}0.
}
\tag{NF22}
$$

由于 $\mathsf N_\omega=S_\omega\widehat{\mathsf N}_\omega$
且 $S_\omega\le1$，同一上界也适用于未归一化的实际累计
纯非线性损失。

对固定 $0<q<1$，定义原预算的触发时间
$T_{\omega,R}(q)=\inf\{t:\mathsf N_\omega((0,t])\ge q\}$，
未达到时取无穷。NF22 给

$$
\boxed{
\sqrt{B_R}\,T_{\omega,R}(q)
\ge\sqrt{2q}-o_{\mathbb P}(1).
}
\tag{NF23}
$$

同样可统一于任何固定闭区间 $q\in[q_0,q_1]\subset(0,1)$。
这是单条实际历史的触发界；仅知道退火 CDF 不超过 $s^2/2$
不能推出它。新增支付是 NF15–NF20 的全时间 quenched 比较。

已付上端仍保留 IP29 的范围：令
$U_R=W_R\sqrt{\eta_R}$，则原路径在 $2U_R$ 前的纯预算
期望至少 $1-\sqrt{\eta_R}-e_R$，所以

$$
P\{T_{\omega,R}(q)>2U_R\}
\le\frac{\sqrt{\eta_R}+e_R}{1-q}\longrightarrow0.
\tag{NF24}
$$

NF24 是旧捕获预算的直接后果，不列作新的上捕获尺度。
新结果将上下触发与同一实际 quenched 时间 law 联系起来，
但没有把 $2U_R$ 降到 $C/\sqrt{B_R}$。
已阅读 CR6–CR22 和 RP30–RP31；它们分别指出全 variance-weighted
Lee–Yang 谱与最近零点参数的作用。这里没有把它们已有的
退火时钟重新命名为新结论。

## 8. 回归时间的对数尾与明确的概率补全

纯 law 与总 law 的 TV 距离趋零，本身不能支付无界
$|\log t|$。下面直接支付回归子测度的对数矩。
设 $\bar{\mathsf R}=E\mathsf R_\omega$，质量为
$a=a_R^{\rm reg}\le e_R$。在原归一化中，

$$
\begin{gathered}
\bar{\mathsf R}((0,t])\le\alpha_Rt\le M_Rt,\\
\bar{\mathsf R}((t,\infty))
\le\bar\nu_R^{\,v}((t,\infty))=V_0(t)
\le2W_R/t.
\end{gathered}
\tag{NF25}
$$

后一界用 NF9 与 $V_0$ 的单调性。
对 $z\ge0$，以 $t=W_Re^{-z}$ 或 $W_Re^z$ 代入，两个
对数尾分别被 $\min(a,A_fe^{-z})$、
$\min(a,2e^{-z})$ 控制。因此

$$
\boxed{
\int\left|\log\frac t{W_R}\right|\,\bar{\mathsf R}(dt)
\le a\left[2+\log\frac{2A_f}{a^2}\right]
\le C_fa\log(\mathrm e/a)\longrightarrow0.
}
\tag{NF26}
$$

$a=0$ 时右侧取零。这不需要
$\eta_R\log W_R\to0$，也没有借 TV 转移对数矩。

若希望保留全时间 $W_1$ 陈述，可明确把每条路径缺失的回归
质量放在参考时刻 $W_R$，定义概率

$$
\widetilde\nu_\omega^{\,\rm nl}
 =\mathsf N_\omega+r_\omega\delta_{W_R},\qquad
E\widetilde\nu_\omega^{\,\rm nl}
 =E\mathsf N_\omega+a\delta_{W_R}.
$$

将每个回归原子移到 $W_R$ 的明确耦合，成本为其对数距离。
NF15、NF26 及三角不等式给

$$
\boxed{
E\,W_1\!\left(
 \log_*\widetilde\nu_\omega^{\,\rm nl},
 \log_*E\widetilde\nu_\omega^{\,\rm nl}\right)
\le C_f\left[
 \sqrt{M_R\log(\mathrm e/M_R)}
 +e_R\log(\mathrm e/e_R)\right]\longrightarrow0.
}
\tag{NF27}
$$

补全原子只是明确的缺失质量记账，未改变原 spin 或 pin
实验。NF27 不声称删去该原子并逐路径重新归一化仍有同一个
$W_1$ 界：那一步一般会出现
$r_\omega\int|\log(t/W_R)|\,d\widehat{\mathsf N}_\omega(t)$
等额外成本，现有质量上界未支付它。
真正归一化纯 law 的已证全时间结论是 NF20–NF21；
本稿将二者分开陈述。

## 9. 新增推进与仍缺的形成机制

NF3–NF5 是从原残余 current identity 得到的条件响应约束，
其中无对数单跳界直接强化了实际普通过程的路径控制。
NF7–NF16 则把小跳跃与产品记录结合，证明旧 IP 明确未给出的
全时间 quenched 形成 law。NF20–NF23 将这一规律送到真正的
纯非线性触发时间，并在 Binder 时间尺度保留原模型的上包络。

这些推导没有得到在 $C/\sqrt{B_R}$ 内捕获固定正比例的下界。
CR 的原谱公式只用 Binder 时，控制的是一个逆平方矩；
RP 的最近零点下界仍可能只捕获趋零的 $B_R/b_R$ 质量。
NF15 的新集中不会产生退火 law 本身尚未有的质量：
它说明实际路径的形成规律与那个 law 一致到所述乘性误差，
而不是为其补上一个缺失的量级上界。

一般自适应改变各位置源场会破坏 NF7 使用的产品记录 law。
本稿允许事后或停止时选择触发时刻，因为 NF20 统一于全时间；
没有把这个选择自由误当成任意历史依赖 pin 强度的定理。
纯幂归一化、Binder 正幅度、指定宏观几何质量及完整共形极限
仍未解决。

### 来源与准确读取范围

- [FP4、FP9–FP10][FP] 和上一批已发表的
  [ML5–ML6][ML]：原残余 complete-current measure、单点
  一次／二次系数及正 visit 支付。NF3 只用其 scalar 版本。
  ML 的逐源对版本同样存在，但本文不扩张本次结论的源槽。
- [IP10–IP29][IP]：实际单 pin 分解、完整 ordinary 路径、
  全时间回归总量、旧单跳模量、同路径补偿 martingale、
  退火 CDF 夹逼及捕获上端。本批按需读取其完整相关证明，
  新增的 quenched 比较与这些旧结论明确区分。
- [PM5–PM15][PM]，上一批 48c9ff93 已发布：
  普通纯非线性预算的有限图 Binder 级上界及增长窗相对误差。
  NF10 使用 PM8；NF22 的增长窗保持其 $tM_R\to0$ 条件。
- [CR][CR] 本批完整读取，尤其 CR6–CR22：
  原 variance-weighted Lee–Yang 谱、退火时间 law、下触发尺度
  及实际磁化连续性上端。其全时间退火比较和最近零点对象
  均不列为本稿新增结果。
- [RP30–RP31][RP] 本批完整读取：
  最近零点时钟只保证 $B_R/b_R$ 级反馈，本稿没有默认
  $b_R\asymp B_R$。
- [PE12][PE] 及已有原源边缘界：
  $M_RW_R\le A_f$、$M_R/\sqrt{B_R}\to0$ 与
  $\eta_R\to0$。没有添入临界指数或任何对数磁化速率。
- 产品方差张量化、Poisson 均值预算和一维 CDF／分位
  Wasserstein 恒等式的具体使用已在 NF7–NF12 写出；
  没有借额外数值例子或旧稿复核代替这些证明。

固定原源之后先取自由外盒极限，再令源尺度增长。NF6 的路径
只有有限个源位置，条件 spin 矩的极限和独立到达记录都明确，
所以不需要构造无限体积完整电流分量来定义其形成时钟。

[FP]: pin-forcing-persistence.md
[ML]: marked-pin-lift.md
[IP]: independent-pin-flow.md
[PM]: pin-production-measure.md
[CR]: crossover-response.md
[RP]: relative-pin-transport.md
[PE]: pin-evolution.md
[CS]: https://github.com/TheorySwampland/ising-model-cache/blob/5ac7ff843f664eb4213c0999b180b8ca491448d2/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-survival-clock.md

