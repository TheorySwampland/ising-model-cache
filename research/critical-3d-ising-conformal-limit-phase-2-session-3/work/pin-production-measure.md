# 原 iid pin 的相对反馈闭合与实际正生产测度

日期：2026-10-28（America/Los_Angeles；UTC 为 2026-10-29）。
第九批起点 main@7650dbc0ddb3a30da3bbbcfeb27668dcecea7990；
恢复后完整重读本单元 ENTRY.md。本文为作者探索性推导，不是
独立复核或文献首创声明；其他 unit 仅只读使用。

## 结果与范围

上一批 [FP][FP] 证明，普通 pin 历史的累计纯非线性预算
$\mathscr I$ 支配原完整 current 分量的终点补集反馈 $\Phi$，
并与 [RP][RP] 合得 $\mathscr I_R(\lceil W_R\rceil)\ge B_R/128$。
本稿把两者之间的正差额也按原 Binder 质量支付。

对普通 Poisson pin 过程，有有限图精确可用的界

$$
0\le\frac{\mathscr I(t)-\Phi(t)}{Kt^2}
\le
\frac{Mt+2M\alpha/K}{1-2Mt},
\qquad 2Mt<1,\qquad \alpha=\sum_iw_ic_i^2.
$$

同一机制也适用于恰好 $N$ 次普通 iid 访问。原临界固定光滑源
满足 $M_R^2/B_R\to0$，所以在 $t_RM_R\to0$ 的增长窗口内，
差额是 $o(B_Rt_R^2)$。固定时间一及固定前缀
$N_R=\lceil W_R\rceil$ 尤其得到 $o(B_R)$ 的双向比较。
这避免了总方差比较中可能大于 $B_R$ 的绝对 $tM_R$ 回归项。

本稿还定义一个真正来自响应率增量的正生产测度，而不是将
补偿矩阵的所有正项都称为生产。它只给两个不同、尚未 pin 的
位置赋正质量。在任意固定正时间窗，其总质量与 $B_R$ 同阶；
带原零场相关 $G(i,j)$ 的质量为 $O(M_R^2)=o(B_R)$。更强地，
其未归一化位置边缘逐项被
$C_T(w_ic_i)(w_jc_j)$ 支配。因此原生产位置对在
$r_R=\lfloor\chi_R^{1/3}\rfloor$ 内的相对质量趋零。

这些是实际条件 Ising 核、原权重和普通输入上的新定量规律。
原 $B_R$ 仍可能趋零；没有证明固定正非高斯幅度或完整共形极限。

## 1. 有限原图、普通输入与两个正预算

先固定有限零场自由铁磁 Ising 图 $H$，以及非负有限源

$$
\begin{gathered}
X=\sum_{i\in S}w_i\sigma_i,\qquad
v=\mu_HX^2>0,\qquad K=-\kappa_{4,H}(X)>0,\\
W=\sum_iw_i,\qquad
c_i=\mu_H(X\sigma_i),\qquad
M=\max_{i\in S}c_i,\qquad
\alpha=\sum_iw_ic_i^2\le Mv.
\end{gathered}
\tag{PM1}
$$

零权坐标省略，不在条件背景或补集上重新归一化源。
对正 pin 集 $A$，记 $\mu_A=\mu_H(\cdot\mid\sigma_A=+)$，并沿用
SY、FP：

$$
\begin{gathered}
m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X,\quad
m_i=\mu_A\sigma_i,\quad r_i=1+m_i,\quad
C_{ij}=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j),\\
d_i=\operatorname{Cov}_{\mu_A}(X,\sigma_i),\qquad
k_i=-\kappa_{3,\mu_A}(X,X,\sigma_i),\\
\delta_i=\frac{d_i}{r_i}=m_{A+i}-m_A,\qquad
\zeta_i=\frac{k_i}{r_i}\ge0,\qquad
v_A-v_{A+i}=\zeta_i+\delta_i^2,\\
K_0(A)=\sum_iw_i\zeta_i,\qquad
a_0(A)=\sum_iw_i\delta_i^2,\qquad
\mathcal G_0g(A)=\sum_jw_j[g(A+j)-g(A)].
\end{gathered}
\tag{PM2}
$$

GKS、普通非负场 GHS 及硬 pin 极限给
$0\le d_i\le c_i\le M$、$0\le v_A\le v$。
重复访问时实际增量为零。

令 $A_t^0$ 是各位置速率 $w_i$ 的独立 Poisson 出生集合，
其边缘 $Q_t^0$ 为
$\bigotimes_i\operatorname{Bernoulli}(1-e^{-tw_i})$。写

$$
\begin{gathered}
k(t)=E_{Q_t^0}K_0(A),\qquad a(t)=E_{Q_t^0}a_0(A),\\
\mathscr I(t)=\int_0^t k(s)\,ds,\qquad
\mathscr R(t)=\int_0^t a(s)\,ds.
\end{gathered}
\tag{PM3}
$$

原 source-weighted sourced-plus-vacuum 完整分量法则记为
$\mathbb Q$，完整分量为 $C$，实际自由补集为 $D=H\setminus C$。
令 $R_A(C)=\mu_D(\sigma_A=+)/\mu_H(\sigma_A=+)$，只在
$C\cap A=\varnothing$ 时使用。继承 FP5、FP12–FP17：

$$
\begin{gathered}
\Phi(t)=vE_{\mathbb Q\otimes Q_t^0}
  [\mathbf1_{\{C\cap A=\varnothing\}}(1-R_A(C)^2)],\\
\mathfrak D(t)=vP_{\mathbb Q\otimes Q_t^0}(C\cap A\ne\varnothing),\\
\mathscr I(t)+\mathscr R(t)=v-E_{Q_t^0}v_A
                         =\Phi(t)+\mathfrak D(t),\\
0\le\mathscr I(t)-\Phi(t)
  =\mathfrak D(t)-\mathscr R(t),\qquad
\mathfrak D(t)\le t\alpha,\qquad 0\le a(t)\le\alpha.
\end{gathered}
\tag{PM4}
$$

原 visit identity 是 $v\mathbb Q(i\in C)=c_i^2$，故直接命中
union bound 给 $\mathfrak D(t)\le t\alpha$。
$a_0$ 的单调性来自下节的真实增量公式。
主问题是支付 PM4 中两个回归阶量的差，而不是分别舍弃它们。

## 2. 平方回归率的下降由真实非线性率支付

本节的关键前向界为

$$
\boxed{\qquad
0\le-\mathcal G_0a_0(A)
\le2M K_0(A)+4M a_0(A).
\qquad}
\tag{PM5}
$$

证明只使用已发表 [SY13–SY14][SY] 的真实正场公式。
记 $H_{ij}=-\kappa_{3,\mu_A}(X,\sigma_i,\sigma_j)\ge0$、
$\mathsf D_{ij}=r_ir_j+C_{ij}$。则

$$
\begin{gathered}
S_{ij}:=\delta_i(A)-\delta_i(A+j)
 =\frac{H_{ij}+C_{ij}(\delta_i+\delta_j)}{\mathsf D_{ij}}\ge0,\\
\delta_i(A)^2-\delta_i(A+j)^2
 =2\delta_iS_{ij}-S_{ij}^2\in[0,2\delta_iS_{ij}].
\end{gathered}
\tag{PM6}
$$

将上界按 $w_iw_j$ 求和。$H$ 部分用
$\delta_i\le M$、$\mathsf D_{ij}\ge r_j$ 和
$\sum_iw_iH_{ij}=k_j$，至多 $2MK_0$。
剩余部分为
$2\sum_{ij}w_iw_jC_{ij}\delta_i(\delta_i+\delta_j)/
\mathsf D_{ij}$。对称性及 $2\delta_i\delta_j\le\delta_i^2+\delta_j^2$
将其界为
$4\sum_{ij}w_iw_jC_{ij}\delta_i^2/\mathsf D_{ij}$，
再用 $\mathsf D_{ij}\ge1$、
$\sum_jw_jC_{ij}=d_i\le M$，至多 $4Ma_0$。
这证明 PM5，包括重复位置。没有用一个边缘矩阵 PSD 来替代
SY14 的实际正场符号。

对普通过程积分 PM5，得到
$a(t)\ge\alpha-2M\mathscr I(t)-4M\mathscr R(t)$。
再积分一次，并与 PM4 的 $\mathfrak D(t)\le t\alpha$ 合并：

$$
\boxed{
\begin{aligned}
0\le\mathscr I(t)-\Phi(t)
&\le2M\int_0^t\mathscr I(s)\,ds
     +4M\int_0^t\mathscr R(s)\,ds\\
&\le2Mt\,\mathscr I(t)+2M\alpha t^2.
\end{aligned}}
\tag{PM7}
$$

最后一步用 $\mathscr I$ 单调和
$\mathscr R(s)\le s\alpha$。因此非线性信号只按 $Mt$ 的小
比例进入扣除项，另外的绝对误差是 $M\alpha t^2\le M^2vt^2$。

## 3. Poisson 纯响应的 Binder 级上界与相对闭合

已发表 [RP20][RP] 的同一原分量上界给
$\Phi(t)\le Kt^2/2$。其依据是原有限场 current covariance
identity、纯 interaction pressure 不超过完整删除 pressure，
以及 Lee–Yang 的 $v-F_H''(t)\le Kt^2/2$。
它对所有 $t\ge0$ 成立，不是小场 Taylor 余项。

当 $2Mt<1$，吸收 PM7 右侧的 $2Mt\mathscr I$，得到

$$
\boxed{
\Phi(t)\le\mathscr I(t)
\le\frac{\Phi(t)+2M\alpha t^2}{1-2Mt}
\le\frac{(K/2+2M\alpha)t^2}{1-2Mt}.
}
\tag{PM8}
$$

代回 PM7 后，两个含 $M^2\alpha t$ 的项恰好消去，得到

$$
\boxed{
0\le
\frac{\mathscr I(t)-\Phi(t)}{Kt^2}
\le\frac{Mt+2M\alpha/K}{1-2Mt}.
}
\tag{PM9}
$$

$t=0$ 处按零质量的连续延拓理解。
这是普通独立记录上的精确有限图估计；没有比较普通 pin
record 与磁场生成 record 的总 variation，也没有将其绝对
误差除以可能更小的 $K$。

## 4. 恰好 N 次普通 iid 访问

取普通 iid 列表 $I_1,I_2,\ldots$，位置 law 为 $w_i/W$，
$A_n=\{I_1,\ldots,I_n\}$。定义
$\mathscr I_N=W^{-1}\sum_{n<N}E K_0(A_n)$、
$\mathscr R_N=W^{-1}\sum_{n<N}E a_0(A_n)$，以及按同一终点
集合定义的 $\Phi_N,\mathfrak D_N$。
令 $t_N=N/W$。PM4、PM5 的离散版给

$$
\boxed{
\begin{aligned}
0\le\mathscr I_N-\Phi_N
&=\mathfrak D_N-\mathscr R_N\\
&\le\frac{2M}{W}\sum_{n<N}\mathscr I_n
     +\frac{4M}{W}\sum_{n<N}\mathscr R_n\\
&\le2Mt_N\,\mathscr I_N+
       2M\alpha\,\frac{N(N-1)}{W^2}.
\end{aligned}}
\tag{PM10}
$$

这里 $\mathfrak D_N\le N\alpha/W$、
$\mathscr R_n\le n\alpha/W$。证明保留 $N(N-1)$，没有把首个
pin 的纯非线性零增量误当成一个正二阶项。

为得到 $\mathscr I_N$ 的上界，只需对纯非线性预算本身
Poissonize；它逐列表随访问数增加。无需假设终点完整反馈
$\Phi(A_N)$ 单调。
对 $N\ge1$，令

$$
\epsilon_N=N^{-1/4},\qquad
t_N^+=(1+\epsilon_N)N/W,\qquad
\tau_N=e^{-\sqrt N/4}.
\tag{PM11}
$$

若 $L\sim\operatorname{Poisson}((1+\epsilon_N)N)$ 独立于列表，
则 $\mathscr I(t_N^+)=E\mathscr I_L\ge P(L\ge N)\mathscr I_N$。
Poisson 下尾 Chernoff 给
$P(L<N)\le\exp[-(\epsilon_NN)^2/(2(1+\epsilon_N)N)]
\le\tau_N$。所以在 $2Mt_N^+<1$ 时，PM8 证明

$$
\boxed{
\mathscr I_N
\le
\frac{(K/2+2M\alpha)(t_N^+)^2}
     {(1-2Mt_N^+)(1-\tau_N)}.
}
\tag{PM12}
$$

这里 Chernoff 尾只以一个趋一的乘性分母出现，没有
$e^{-cN}/K$ 的附加误差。PM10–PM12 同样适用于非常小的
原非线性幅度。

## 5. 原固定光滑源族与完整 current 标签后果

取规定的三维临界最近邻自由态，固定非零非负紧支光滑 $f$，
原系数为
$w_{R,i}=f(i/R)/\sqrt{\mu(\sum_jf(j/R)\sigma_j)^2}$。
保持 $\mu X_R^2=1$，记 $B_R=-\kappa_4(X_R)$。
继承 PE12、SS 与 FP 的全尺度输入：

$$
\begin{gathered}
M_R\to0,\qquad 1\le M_RW_R\le A_f,\qquad
\alpha_R\le M_R,\\
\eta_R=m_c(W_R\|w_R\|_\infty)\to0,\qquad
B_RW_R^2\eta_R^2\ge3/8,\qquad
\frac{M_R\alpha_R}{B_R}\le\frac{M_R^2}{B_R}
 \le\frac83 A_f^2\eta_R^2\to0.
\end{gathered}
\tag{PM13}
$$

先固定 $R$，用这些无限态原系数耗尽自由外盒 $H$。
有限 $v_H\to1$、$K_H\to B_R$、$M_H\to M_R$、
$\alpha_H\to\alpha_R$，而所有有限 pin 条件矩收敛。
非线性预算按 FP17 的固定源论证收敛；完整 current 函数
保留外盒有序极限，不另行假定完整无限分量的构造。

若 $t_R>0$、$t_RM_R\to0$，PM8–PM9 给

$$
\boxed{
\begin{gathered}
\mathscr I_R^0(t_R)
 \le\left(\tfrac12+o(1)\right)B_Rt_R^2,\\
\limsup_{H\uparrow\mathbb Z^3}
\frac{|\mathscr I_R^0(t_R)-\Phi_{H,R}^0(t_R)|}
     {B_Rt_R^2}
\le
\frac{M_Rt_R+2M_R\alpha_R/B_R}{1-2M_Rt_R}
\longrightarrow0.
\end{gathered}}
\tag{PM14}
$$

第一行用实际无限态的纯预算；第二行的右端是通过有限盒
参数极限得到。对 iid 取 $t_R=N_R/W_R$，若 $N_R\to\infty$
且 $t_RM_R\to0$，PM10–PM12 给相同的
$(1/2+o(1))B_Rt_R^2$ 上界及 $o(B_Rt_R^2)$ 差额。
$N_R\to\infty$ 只用于上界系数趋于 $1/2$；
差额为 $o(B_Rt_R^2)$ 在 $N_R\ge1$、$t_RM_R\to0$ 时仍成立，
因为 PM12 的计数因子统一有界。

特别地，对固定 $T>0$ 的 Poisson 终点及
$N_R=\lceil TW_R\rceil$ 的 iid 终点，

$$
\boxed{
\begin{gathered}
\limsup_H
\frac{|\mathscr I_R^0(T)-\Phi_{H,R}^0(T)|}{B_R}
 \le C_T(M_R+M_R^2/B_R)\longrightarrow0,\\
\limsup_H
\frac{|\mathscr I_R(\lceil TW_R\rceil)
           -\Phi_{H,R}(\lceil TW_R\rceil)|}{B_R}
 \le C_T(M_R+M_R^2/B_R)\longrightarrow0.
\end{gathered}}
\tag{PM15}
$$

这些上界对充分大 $R$ 成立。PM15 是新增的相对闭合；
仅从旧绝对总方差比较不能得到它。
在 $T=1$，RP29–FP20 已支付两种 $\mathscr I$ 的 $cB_R$
下界，故两侧总质量在相对意义上趋于相同。

### 与本批 marked-pin-lift 的组合

完整读取 companion [marked-pin-lift.md][ML] 的 ML1–ML23。
其 direct-only thinning 给同一扩展空间上的有限测度
$\mathsf P=\mathbf1_{\{\text{终点避免 }C\}}\mathsf L$，
保留原 current 完整记录、初始源对、全部普通 pin 历史、
停止位置、实际到达时刻与独立阈值，并有真实三源张量边缘。
ML22–ML23 精确给

$$
\begin{gathered}
v\|\mathsf L-\mathsf P\|_{\rm var}=\mathscr I-\Phi,\\
d_{\rm TV}\left(
\frac{\mathsf L}{\mathsf L(1)},\frac{\mathsf P}{\mathsf P(1)}
\right)=\frac{\mathscr I-\Phi}{\mathscr I}.
\end{gathered}
\tag{PM16}
$$

这里 finite-measure variation 不带 $1/2$，概率 TV 带
$1/2$。于是 PM15 加 RP–FP 的 $cB_R$ 下界，在时间一或
$\lceil W_R\rceil$ 前缀，支付这个**完整标记空间**的
未归一化 $o(B_R)$ variation 和归一化 TV 收敛。
这是对 ML 所规定 lift 的结论，不将它与旧 CS 的另一种
具有相同物理三源边缘的 thinning 混同。
TV 不自动转移新的无界几何矩。

## 6. 真正的正生产：响应率对称增量的正部

接下来仍在同一个普通独立 pin 过程上，研究实际响应率的
产生，而不只研究其时间积分。令

$$
\begin{gathered}
\Gamma_{ij}(A)
 =\frac12\{\zeta_i(A+j)-\zeta_i(A)
            +\zeta_j(A+i)-\zeta_j(A)\},\\
p_{ij}(A)=[\Gamma_{ij}(A)]_+,\qquad
n_{ij}(A)=[\Gamma_{ij}(A)]_-,\\
P(A)=\sum_{ij}w_iw_jp_{ij}(A),\qquad
N(A)=\sum_{ij}w_iw_jn_{ij}(A).
\end{gathered}
\tag{PM17}
$$

这保留原两个源权。若某一位置已 pin，则
$\Gamma_{ij}=0$；若 $i=j$，则 $\Gamma_{ii}=-\zeta_i\le0$。
因此 $p_{ij}$ 只在两个不同、尚未 pin 的位置上有正质量。
它描述两次实际原位置访问之间的对称非线性增益。

为控制其符号部分，采用 FP24–FP29 已证明的补偿矩阵。
记 $q_{ij}=\kappa_{4,A}(X,X,\sigma_i,\sigma_j)$，
$m=m_A$，以及

$$
\begin{aligned}
\Pi_{ij}&=-q_{ij}+m_i k_j+m_j k_i,\\
\widehat Q_{ij}
 &=\frac{\Pi_{ij}-C_{ij}(\delta_i^2+\delta_j^2)}
         {\mathsf D_{ij}}\ge0,\\
\widehat D_{ij}
 &=\frac{m_i k_j+m_j k_i+C_{ij}(\zeta_i+\zeta_j)
                    +H_{ij}(\delta_i+\delta_j)}
         {\mathsf D_{ij}}\ge0.
\end{aligned}
\tag{PM18}
$$

SY18 的实际增量对称化给
$\Gamma_{ij}=\widehat Q_{ij}-\widehat D_{ij}$，所以
$p_{ij}\le\widehat Q_{ij}$、$n_{ij}\le\widehat D_{ij}$。
记 $\mathcal Q=\sum w_iw_j\widehat Q_{ij}$、
$\mathcal D=\sum w_iw_j\widehat D_{ij}$，则

$$
\begin{gathered}
\mathcal G_0K_0=P-N=\mathcal Q-\mathcal D,\qquad
0\le\mathcal D\le(2m_A+4M)K_0,\\
\mathcal P(T):=\int_0^T E_{Q_t^0}P(A)\,dt,\qquad
\mathcal N(T):=\int_0^T E_{Q_t^0}N(A)\,dt,\\
k(T)=\mathcal P(T)-\mathcal N(T),\qquad
\mathcal P(T)\ge \mathscr I(T)/T\quad(T>0).
\end{gathered}
\tag{PM19}
$$

最后一界由 $k(0)=0$ 和
$k(s)\le\int_0^s E P(A_t)\,dt$ 再积分得到。
FP 的补偿生产是一个有用上界；PM17 则去掉其中与死亡项
逐点共同存在的人工正质量，包括全部已 pin 坐标及正对角质量。

## 7. Poisson Mecke 将随机全局均值支付成确定性速率界

保留整个 Poisson 到达记录的计数 $L_t$，包括重复访问。
逐路径 $m_{A_t}\le M L_t$。Poisson 插入一条访问的恒等式给

$$
\boxed{
E[L_tK_0(A_t)]
=t\sum_iw_i E K_0(A_t+i)
=tWk(t)+t k'(t).
}
\tag{PM20}
$$

例如对各独立整数 Poisson 计数先用
$E[N_i f(N)]=tw_i E f(N+e_i)$，再求和即可。
所有函数在有限源上有界，导数和积分合法；不需要对大计数
事件另加截断误差。

将 $E[m_AK_0]\le M E[L_tK_0]$ 代入 PM19 的
$k'\ge-E\mathcal D$，得到实际普通过程的确定性微分界

$$
\boxed{
(1+2Mt)k'(t)\ge-(2MWt+4M)k(t).
}
\tag{PM21}
$$

这比简单把随机 $m_A$ 换成平均值严格：PM20 保留了它与
$K_0$ 的相关性，出现的 $k'$ 一并移到左侧。
特别地，由
$k'(s)\ge-(2MWs+4M)k(s)$，对 $s\in[T,T+1]$ 积分给

$$
\boxed{
k(T)\le
\exp\{MW(2T+1)+4M\}\,\mathscr I(T+1).
}
\tag{PM22}
$$

因此在固定 $MW$ 上界和固定时间窗内，响应率的任何尖峰都由
随后一个单位时间的实际累计非线性预算支付。

另将 PM20 在 $[0,T]$ 上积分，按分部积分处理 $tk'$：

$$
\begin{aligned}
\int_0^T E[m_AK_0]\,dt
&\le M\left[W\int_0^T tk(t)\,dt+Tk(T)-\mathscr I(T)\right],\\
\int_0^T E\mathcal D\,dt
&\le2MWT\,\mathscr I(T)+2MTk(T)+2M\mathscr I(T).
\end{aligned}
$$

由于 $k(0)=0$，得到正生产的有限上界

$$
\boxed{
\mathcal P(T)\le\int_0^T E\mathcal Q\,dt
\le(1+2MT)k(T)+(2MWT+2M)\mathscr I(T).
}
\tag{PM23}
$$

在原临界族，PM8、PM13、PM22–PM23 给固定时间内
$k_R(T)=O_{f,T}(B_R)$、
$\int_0^T E\mathcal Q\,dt=O_{f,T}(B_R)$。
下界由 PM19 与 RP 的固定时间反馈下界给出：
若 $0<T\le1$，RP19 的参数直接给
$\mathscr I_R^0(T)\ge cT^2 B_R$ 对充分大 $R$ 成立；
若 $T>1$，用时间一的已有下界及生产质量单调性。因此对每个
固定 $T>0$，存在正有限 $c_{f,T},C_{f,T}$ 使

$$
\boxed{
c_{f,T}B_R\le\mathcal P_R(T)
\le\int_0^T E\mathcal Q_R\,dt\le C_{f,T}B_R
}
\tag{PM24}
$$

对充分大 $R$ 成立。这是同一普通历史中的实际正生产总量，
不预设一个生产幅度下界，也不需要额外响应选择后的 pin law。

## 8. 原源位置上的生产密度与相关重叠预算

这里需要一个与 FP 的 signed 下界不同的**上界**。
仍在零场硬 ghost 图中，只把原非负 $X$ 放入前两槽。
零场 Lebowitz 配对界给

$$
D^g(X,X;i,j)\le
2\,\mu_g(X\sigma_i)\mu_g(X\sigma_j)
 =2(d_i+mm_i)(d_j+mm_j).
$$

使用 PO16 的完整偶矩展开以及 FP24，不遗漏秩一均值项，
整理为

$$
\boxed{
0\le\widehat Q_{ij}\le\Pi_{ij}
\le2d_id_j+2m(d_im_j+d_jm_i)-2mH_{ij}
\le2d_id_j+2m(d_im_j+d_jm_i).
}
\tag{PM25}
$$

第一步用 $\mathsf D_{ij}\ge1$ 和其非负分子。
此处的零场配对上界只收缩原非负源 $X$；没有对 signed
$X-m\sigma_g$ 使用逐项 Lebowitz 或 CJN 单调性。
正是 $D^g$ 与 $\Pi$ 的准确展开消去了
$2m^2m_im_j$，而非将它直接丢弃。

### 产品记录下的两个均值

令 $F(A)=m_A$、$F_i(A)=m_i^A$。
添加一个 pin $l$ 的增量分别被 $c_l$ 和原 $G_H(i,l)$
支配。对产品集合 $Q_t^0$ 依次揭示 Bernoulli 坐标，两个 Doob
martingale 的同坐标增量协方差至多
$q_l(1-q_l)c_lG_H(i,l)$。不同 martingale 层正交，故

$$
\begin{gathered}
\operatorname{Cov}_{Q_t^0}(m_A,m_i^A)
 \le\sum_lq_l(1-q_l)c_lG_H(i,l)
 \le tM c_i,\\
E_{Q_t^0}m_A\le tv,\qquad E_{Q_t^0}m_i^A\le t c_i,\\
E_{Q_t^0}(m_A m_i^A)\le(t^2v+tM)c_i,\qquad
E_{Q_t^0}m_A^2\le t^2v^2+t\alpha.
\end{gathered}
\tag{PM26}
$$

两个均值上界也可直接由其出生生成元不超过 $v$、$c_i$
积分得到。最后一式是同一 martingale 的平方变差界。
这些计算保留条件均值的相关性，不把它们当作独立随机变量。

由 $d_i\le c_i$，PM25–PM26 逐位置给

$$
\boxed{
E_{Q_t^0}p_{ij}(A)
\le E_{Q_t^0}\widehat Q_{ij}(A)
\le2(1+2t^2v+2tM)c_ic_j.
}
\tag{PM27}
$$

定义在实际记录、时间和两个生产位置上的正测度

$$
d\mathsf P_T(t,A,i,j)
=\mathbf1_{\{0\le t\le T\}}
 w_iw_jp_{ij}(A)\,Q_t^0(dA)\,dt.
$$

其总质量为 $\mathcal P(T)$。时间和背景积分后的逐项边缘满足

$$
\boxed{
\mathsf P_T(i,j)
\le L_T\,(w_ic_i)(w_jc_j),\qquad
L_T=2T+\frac43vT^3+2MT^2.
}
\tag{PM28}
$$

所以保留原位置权重的所有非负 pair masks 都可用于该上界。
没有把到达源替换成一个稀疏选择源。

还有一个在每个背景成立的更直接重叠界。给 PM25 乘原零场
$w_iw_jG_H(i,j)$，用 $d_i\le M$、
$\sum_jw_jG_H(i,j)=c_i\le M$，得到

$$
\boxed{
\sum_{ij}w_iw_jG_H(i,j)\widehat Q_{ij}(A)
\le2M^2(v+2m_A^2).
}
\tag{PM29}
$$

例如其中
$\sum_{ij}w_iw_jG_H(i,j)d_im_j\le M^2m_A$。
积分 PM29 并使用 PM26：

$$
\boxed{
\int G_H(i,j)\,d\mathsf P_T
\le2M^2\left(vT+\frac23v^2T^3+\alpha T^2\right).
}
\tag{PM30}
$$

这里也可将 $p_{ij}$ 换成补偿生产 $\widehat Q_{ij}$。
真正用于空间结论的分母则是 PM24 已支付的实际生产总量。

## 9. 实际生产位置对的相对剥离

将 $\mathsf P_{R,T}$ 除以其正总质量，得到实际生产概率
$\widehat{\mathsf P}_{R,T}$。PM13、PM24、PM30 证明

$$
\boxed{
E_{\widehat{\mathsf P}_{R,T}}G(i,j)
\le C_{f,T}\frac{M_R^2}{B_R}
\le C_{f,T}\eta_R^2\longrightarrow0.
}
\tag{PM31}
$$

因此任何原相关阈值 $\varepsilon_R>0$，只要
$M_R^2/(B_R\varepsilon_R)\to0$，高相关位置对
$\{G(i,j)\ge\varepsilon_R\}$ 的生产概率就趋零。
固定微观邻域尤其不能承担这个 Binder 级生产。

原正定块和引理 [SS8–SS13][SS] 给
$\nu_R(i):=w_{R,i}c_{R,i}$ 是概率，且
$\sup_i\nu_R(i)\le C_fR^{-3}$。
PM28 因而给更明确的空间尺度：

$$
\boxed{
\widehat{\mathsf P}_{R,T}(\|i-j\|_\infty\le r)
\le
C_{f,T}\frac{(r+1)^3}{R^3B_R}.
}
\tag{PM32}
$$

这个上界对所有实 $r\ge0$ 成立，右侧可截到一。
它不要求原 $G$ 的点态幂律下界。

同一源的 $W_R^2\asymp_f R^3/\chi_R$ 与 PM13 进一步给
$B_R\ge c_f\chi_R/(R^3\eta_R^2)$。因此可在已付端点取

$$
\boxed{
r_R=\lfloor\chi_R^{1/3}\rfloor,\qquad
\widehat{\mathsf P}_{R,T}(\|i-j\|_\infty\le r_R)
\le C_{f,T}\eta_R^2\longrightarrow0.
}
\tag{PM33}
$$

$\chi_R\to\infty$，所以这是增长的实际格点尺度。
已有 $\chi_R\le CR^2$ 还保证该尺度小于原源尺度。
PM33 只给介观近对剥离；它没有证明生产两位置位于指定分离
宏观盒的正质量，更不将条件 Ising 交互替换成独立几何对象。

## 10. 新增内容、已付来源与具体剩余障碍

PM5–PM12 的新增支付是：回归率的下降由已有真实非线性率和
回归率自身控制。与 FP 的首次命中正差额结合，得到此前未付的
Binder 相对上界。PM14–PM16 因此可以处理 $B_R\to0$ 的分支，
并把完整 marked lift 与终点反馈的差额降到 $o(B_R)$。

PM17–PM24 研究真正的响应率正增量。Poisson Mecke 恒等式把
随机全局均值与响应率的相关性写成一个 $k'$ 项，使完整固定
时间窗的正生产总量也被 $C_{f,T}B_R$ 支配。
PM25–PM33 则说明这部分生产在原位置权重下的密度和空间剥离。
这些不要求新增的 Binder floor。

本稿没有把非负补偿生产的正性直接当成幅度放大机制。
恰相反，已付固定时间内的全部实际正生产仍在原 Binder
量级；要取得尺度无关幅度，尚缺超出这些有限时间传播恒等式
的原模型下界。原 $B_R$ 的正下界、宏观指定盒质量和纯幂／
共形结论仍未证明。

准确来源与读取范围：

- [SY13–SY22][SY]：已发表的真实正 pin 增量、$S_{ij}$ 的
  符号及有符号四阶演化。本稿从其原公式推 PM5，没有将高阶
  cumulant 预设定号。旧全路径绝对阻尼预算不作为本稿的
  Binder 相对误差。
- [FP10–FP17、FP24–FP30][FP]，上一批
  e04d90de 已发表：首次命中支付、原反馈正差额、固定源耗尽，
  以及 fixed-pair PSD 的补偿生产／死亡分解。
  本稿按其既定范围采用，不重做旧证明。
- [RP19–RP20、RP29][RP]：普通 pin 的原分量反馈上下界和
  固定时间的 $cB_R$ 下界。其底层完整外部分量、真实补集及
  Lee–Yang 来源保持不变。PM8 使用的是其全时间上界
  $\Phi(t)\le Kt^2/2$。
- [marked-pin-lift.md][ML]，本批完整读取 ML1–ML23：
  逐源对正残余 identity、direct-only thinning、正确三源
  边缘，以及完整标记空间的限制关系和 variation 公式。
  PM16 是组合后果；lift 本身归于 companion。
- [SS8–SS13][SS]：仅采用原固定光滑源的正定块和边缘界
  $\sup_i w_ic_i\le C_fR^{-3}$ 及
  $V_R\asymp R^3\chi_R$。PM32–PM33 是其在新实际生产
  measure 上的用途，不声称这个静态块和引理是新结果。
- [PE12][PE]：临界磁化连续性支付
  $B_RW_R^2\eta_R^2\ge3/8$ 及 $M_R^2/B_R\to0$。
  本稿没有添入猜测的临界指数。
- PM25 使用零场原四点的配对上界，范围与 SY9 相同；
  一手 random-current 来源为
  [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.1–3.2][ADC]。
  只对非负 $X$ 收缩，在零场有限 ghost 图先使用，再取硬边
  极限；未把这个上界移植到任意 signed 源。

所有 current 相关断言先在有限自由外盒证明，固定原源后耗尽，
最后才令 $R$ 增长。生产 measure 只用有限源的条件 spin 矩，
故可以直接在实际无限态定义；其有限图证明按同一耗尽传递。
没有新增数值例子、旧稿重测或未经支付的无限分量假设。

[FP]: pin-forcing-persistence.md
[SY]: pin-synergy-scale.md
[RP]: relative-pin-transport.md
[ML]: marked-pin-lift.md
[SS]: source-separation.md
[PE]: pin-evolution.md
[ADC]: https://arxiv.org/html/1912.07973v4
