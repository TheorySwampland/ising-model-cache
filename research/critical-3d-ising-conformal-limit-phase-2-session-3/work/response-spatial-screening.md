# 实际响应到达点与整个原 current 分量的空间分离

日期：2026-10-29 UTC（2026-10-28，America/Los_Angeles）。
第十一批起点 main@0b0279a3e709174b94e363dde490f7096df736fb；
完整重读本单元 ENTRY.md。本文为作者探索性推导，不是独立
复核或文献首创声明。只新增本文，其他 unit 只读。

## 结果与范围

上一批 [TG][TG] 将实际第三到达位置与初始两个 current 源
标记分开。本稿将空间对象升级为**整个原 sourced-plus-vacuum
完整分量 $C$**。位置 $K$ 始终是 ML 停止实验实际选择的普通
pin 到达位置，不是辅助删除标签。

对原固定光滑源、固定正 Poisson 时间或
$\lceil TW_R\rceil$ 次普通 iid 访问，终点纯反馈选择下有

$$
\Pr\bigl(\operatorname{dist}_\infty(K,C)\le r\bigr)
\le C_{f,T}\eta_R^2
       \left[(r+1)^2+\frac{(r+1)^3}{\chi_R}\right].
$$

原模型还给 $\eta_R\chi_R\ge c_f>0$，所以右侧被
$C_{f,T}[(\eta_R(r+1))^2+(\eta_R(r+1))^3]$ 支配。
因此任意 $r_R\eta_R\to0$ 的半径都可剥离；例如
$r_R=\lfloor\eta_R^{-1/2}\rfloor\to\infty$ 的失败概率为
$O_{f,T}(\eta_R)$。这个半径的同一结论也适用于 ML 的真实
非线性 lift，另需的直接命中误差已由 PM 支付。

证明有两个实际原模型步骤。首先，原分量最近邻连通：若它
进入到达点周围的球而初始标记不在球内，它必碰球的顶点边界。
这把访问预算从体积 $r^3$ 降到表面 $r^2$。其次，用正定两点
函数的**盒和** Cauchy–Schwarz，证明全空间
$\sup_z\mu(X_R\sigma_z)\le C_f/W_R$；没有将源核心的行界
自动外推，也不使用仅有 $c_z\le1$ 的单点 Cauchy–Schwarz。

本稿还给距离的多尺度下尾与逆距离矩。它仍没有将分离尺度
升级为固定宏观比例 $\varepsilon R$，没有给指定宏观源盒
正质量，也没有证明 $B_R$ 的固定正下界。

## 1. 原有限实验与全顶点 visit identity

固定有限自由子图 $H\subset\mathbb Z^3$，只含原最近邻铁磁
耦合。取非零有限非负源 $w$，所有条件背景和补集均保持原
权重。记

$$
\begin{gathered}
X=\sum_iw_i\sigma_i,\quad v=\mu_HX^2>0,\quad W=\sum_iw_i,\\
G_H(i,j)=\mu_H(\sigma_i\sigma_j),\quad
c_z=\mu_H(X\sigma_z)\quad(z\in H),\quad
p_i=w_ic_i,\quad\sum_ip_i=v,\\
M_*:=\sup_{z\in H}c_z.
\end{gathered}
\tag{RS1}
$$

$c_z$ 在**所有**物理顶点定义，包括 $w_z=0$ 的位置。
不要把 $M_*$ 与只在源支撑取最大值的 $M$ 混同。

原 law $\mathbb Q$ 先按 $w_aw_bG_H(a,b)/v$ 选有序标记
$(a,b)$，再抽边界 $a\triangle b$、$\varnothing$ 的两份
独立原电流，保留并图中含 $a$ 的完整分量 $C$ 及全部记录。
$C$ 是含两个标记的最近邻连通集；重复 $a=b$ 仍保留标记分量。

对任何物理顶点 $z$，ML6 的空 pin 背景恒等式逐源对给
$G_H(a,b)\mathbb Q^{ab}(z\in C)=G_H(a,z)G_H(b,z)$。
因而

$$
\boxed{
v\mathbb Q(z\in C)=c_z^2\quad(z\in H),\qquad
v\mathbb Q(a=i)=p_i.
}
\tag{RS2}
$$

第一式不要求 $z$ 是源位置：ML 的单点软场可以加在任意
物理顶点。第二式只是原有序源对 law 的单端边缘。

## 2. 保留原交互停止核再估计

独立于整个原 current，抽普通 iid pin 历史，或各位置出生率
$w_k$ 的普通 Poisson 历史。对当前 pin 集 $A$，沿用 ML：

$$
\begin{gathered}
D=H\setminus C,\qquad
R_A(C)=\mu_D(\sigma_A=+)/\mu_H(\sigma_A=+)\quad(A\subset D),\\
Z_A(C)=\mathbf1_{\{A\cap C=\varnothing\}}R_A(C)^2,\qquad
m_k^H(A)=\mu_{H,A}\sigma_k,\quad
m_k^D(A)=\mu_{D,A}\sigma_k,\\
h_k(A,C)=1-
 \left(\frac{1+m_k^D(A)}{1+m_k^H(A)}\right)^2
 \quad(A\subset D,\ k\in D).
\end{gathered}
\tag{RS3}
$$

在其他情形把 $Z_Ah_k\mathbf1_{\{k\in D\}}$ 定义为零。
由 GKS，$0\le m_k^D\le m_k^H$，所以

$$
0\le h_k(A,C)
\le\frac{2[m_k^H(A)-m_k^D(A)]}{1+m_k^H(A)}
\le2m_k^H(A),\qquad 0\le Z_A\le1.
\tag{RS4}
$$

令 $\mathfrak N_T^0$ 为原停止实验在 $[0,T]$ 内所有 non-hit
停止的**物理质量 measure**：即 ML 基底停止概率乘原方差
$v$，再限制在实际到达点 $K\notin C$。积分指数阈值后，其
current、到达时间、背景及位置的核为

$$
\boxed{
d\mathfrak N_T^0(t,A,C,k)
=\mathbf1_{\{t\le T\}}
v w_k Z_A(C)h_k(A,C)\mathbf1_{\{k\notin C\}}
\,dt\,Q_t^0(dA)\,\mathbb Q(dC).
}
\tag{RS5}
$$

这里的 $\mathbb Q$ 可保留原有序 pair 与两份完整电流记录。
ordinary iid 的第 $n$ 次 atom 将 $w_kdt$ 换成 $w_k/W$，
背景使用原前 $n-1$ 次访问的 law。

RS5 的乘积参考 law 是**响应选择之前**的原 current 与整个
普通输入。应用 RS4 并舍去 $Z_A\le1$ 后，才可以把
$m_k^H(A)$ 的普通输入期望与 current 几何概率分开。
本文没有在响应后重新宣称两个坐标独立。

ML 的 direct-only thinning 保留所有 non-hit stop。若用
$\mathfrak L=v\mathsf L$、$\mathfrak P=v\mathsf P$ 表示相应
物理非线性 lift 与终点纯反馈 measure，则

$$
\boxed{
0\le\mathfrak P\le\mathfrak N\le\mathfrak L,\qquad
\mathfrak L(1)=\mathscr I,\qquad
\mathfrak P(1)=\Phi,\qquad
(\mathfrak L-\mathfrak P)(1)=\mathscr I-\Phi.
}
\tag{RS6}
$$

例如 Poisson 终点的纯反馈核，可在 RS5 中再乘
$e^{-(T-t)s_C}$，其中 $s_C=\sum_{i\in C}w_i$；这正是之后
原独立访问仍避免 $C$ 的概率。iid 终点的相应因子为
$(1-s_C/W)^{N-n}$。这一观察只解释同一原历史上的限制关系；
后面的上界仅需 $\mathfrak P\le\mathfrak N$。

## 3. 完整分量连通性把体积预算降为表面预算

写
$\Lambda_r(k)=\{z:\|z-k\|_\infty\le r\}$，整数 $r\ge1$ 的
顶点边界为 $\partial\Lambda_r(k)=\{z:\|z-k\|_\infty=r\}$。
集合与 $H$ 的交无需特别写出；$H$ 外的 visit 质量为零。
若 $C$ 进入 $\Lambda_r(k)$，但其第一个标记 $a$ 不在球内，
含 $a$ 的原最近邻路径必须经过该顶点边界。因此逐记录有

$$
\boxed{
\mathbf1_{\{\operatorname{dist}_\infty(k,C)\le r\}}
\le\mathbf1_{\{a\in\Lambda_r(k)\}}
 +\sum_{z\in\partial\Lambda_r(k)}\mathbf1_{\{z\in C\}}.
}
\tag{RS7}
$$

这使用整个原完整分量的几何连通性。若 $C$ 完全包含在球内，
由第一项支付；没有默默排除这类分量。对于实 $r$ 使用整数
部分，$r=0$ 可直接使用 $\{k\in C\}$ 或将常数写成 $r+1$。

定义确定性的原源预算

$$
\mathcal A_r(w,H)=
\sum_k p_k\left[
 \sum_{a\in\Lambda_r(k)}p_a
 +\sum_{z\in\partial\Lambda_r(k)}c_z^2\right].
\tag{RS8}
$$

RS2、RS7 给
$v\mathbb Q(\operatorname{dist}(k,C)\le r)$ 不超过方括号。
另一方面，TG8 的普通输入均值界是
$E_{Q_t^0}m_k^H(A)\le tc_k$、
$E_{\rm iid}m_k^H(A_{n-1})\le(n-1)c_k/W$。
将这些界用于 RS4–RS5，得到带时间的实际原核估计

$$
\begin{aligned}
\frac d{dt}\mathfrak N_t^0
  (\operatorname{dist}(K,C)\le r)&\le2t\,\mathcal A_r,\\
\mathfrak N_N^{\rm iid}
 (J=n,\operatorname{dist}(K,C)\le r)
 &\le\frac{2(n-1)}{W^2}\mathcal A_r.
\end{aligned}
$$

因此

$$
\boxed{
\begin{aligned}
\mathfrak N_T^0(\operatorname{dist}(K,C)\le r)
 &\le T^2\mathcal A_r,\\
\mathfrak N_N^{\rm iid}(\operatorname{dist}(K,C)\le r)
 &\le\frac{N(N-1)}{W^2}\mathcal A_r.
\end{aligned}}
\tag{RS9}
$$

相同上界当然适用于终点纯反馈 $\mathfrak P$。乘入任意
$[0,1]$ 的其他 current 或历史 mask 后，上界继续成立；若
再对该额外 mask 条件化，仍需单独支付其正总质量。

在三维最近邻格点上，球含至多 $C(r+1)^3$ 个点、顶点边界
含至多 $C(r+1)^2$ 个点。故

$$
\boxed{
\mathcal A_r\le
C v\left[(r+1)^3\sup_i p_i+(r+1)^2M_*^2\right].
}
\tag{RS10}
$$

若不使用连通性，只能直接把全部球中 visit 相加，得到
$Cv(r+1)^3M_*^2$。RS7–RS10 的表面项是本稿实际原几何的
增益，不是对 TG 的源标签近对上界换一个名称。

## 4. 全空间源行界：正定盒平均的完整证明

本节处理 $c_z$ 的取上确界范围。设 $G(z)=G(0,z)$ 为原
平移不变零场铁磁态的两点函数，非负且正定。令
$Q_{2L}=\{0,\ldots,2L-1\}^3$、
$S_Q=\sum_{x\in Q_{2L}}\sigma_x$，以及

$$
T_L(u)=|Q_{2L}\cap(Q_{2L}+u)|
      =\prod_{j=1}^3(2L-|u_j|)_+.
$$

对 $\|u\|_\infty\le L$，$T_L(u)\ge L^3$。于是对**任意**
$a\in\mathbb Z^3$，非负性、平移不变性与盒和
Cauchy–Schwarz 依次给

$$
\begin{aligned}
L^3\sum_{\|u\|_\infty\le L}G(a-u)
&\le\sum_uT_L(u)G(a-u)\\
&=\mu(S_QS_{Q+a})\\
&\le\sqrt{\mu S_Q^2\,\mu S_{Q+a}^2}
 =\mu S_Q^2
 \le(2L)^3\chi_{2L}.
\end{aligned}
$$

因此全空间平移盒的行和满足

$$
\boxed{
\sup_a\sum_{\|u\|_\infty\le L}G(a-u)\le8\chi_{2L}.
}
\tag{RS11}
$$

这里对两个**盒和**作 Cauchy–Schwarz，体积因子 $L^3$ 来自
正定卷积核的下界；并非直接使用
$\operatorname{Cov}(\sigma_z,X)\le\sqrt{\operatorname{Var}X}$。

固定原非零非负紧支光滑 $f$，令
$V_R=\mu(\sum_i f(i/R)\sigma_i)^2$、
$w_{R,i}=f(i/R)/\sqrt{V_R}$。其支撑包含于一个半径 $O_f(R)$
的平移盒。RS11 与 SS11 的固定倍数 susceptibility 比较给

$$
\sup_z\sum_i f(i/R)G(z-i)\le C_f\chi_R.
$$

由 SS12 的 $V_R\asymp_fR^3\chi_R$ 及
$\sum_i f(i/R)\asymp_fR^3$，得到确切所需的全域界

$$
\boxed{
M_{*,R}:=\sup_{z\in\mathbb Z^3}\mu(X_R\sigma_z)
\le\frac{C_f\chi_R}{\sqrt{V_R}}
\le\frac{A_f}{W_R}.
}
\tag{RS12}
$$

有限自由外盒保持这些原系数时，$G_H\le G$，所以
$M_{*,H,R}\le M_{*,R}$，对外盒统一。这个证明覆盖外部任意
点。本文没有引用 SG26 作全域行界：当前 SG26 是删域空洞
估计；也没有将 TN 的源核心上界改成全空间上界。

## 5. 原临界族的相对整个分量距离界

仍取原三维临界最近邻自由态与固定 $f$，保持
$\mu X_R^2=1$、$B_R=-\kappa_4(X_R)$，并沿用

$$
H_R=W_R\|w_R\|_\infty,\qquad
\eta_R=m_c(H_R)\to0,\qquad
\chi_R=\sum_{\|z\|_\infty\le R}G(z).
$$

已发表的 SS/PE 给

$$
\begin{gathered}
\sup_i p_{R,i}\le C_fR^{-3},\qquad
W_R^2\asymp_f R^3/\chi_R,\qquad
B_RW_R^2\eta_R^2\ge3/8,\\
M_R^2/B_R\le C_f\eta_R^2,\qquad H_R\asymp_f\chi_R^{-1}.
\end{gathered}
\tag{RS13}
$$

还有两个直接后果。将均匀正场模型的全部铁磁耦合降低为零，
GKS 给 $m_c(h)\ge\tanh h$。由于 $H_R\to0$，
$\eta_R\chi_R\ge c_f>0$。又由
$B_R=3-\mu X_R^4\le2$，PE12 给 $W_R\eta_R\ge\sqrt3/4$。
与 RS12 合并：

$$
\boxed{
\eta_R\chi_R\ge c_f>0,\qquad
M_{*,R}\le C_f\eta_R.
}
\tag{RS14}
$$

先固定 $R$，用这些无限态原系数耗尽自由外盒 $H$。在所有
外盒中，RS10–RS13 一致给

$$
\mathcal A_{r,H,R}\le
C_f\left[\frac{(r+1)^3}{R^3}
              +\frac{(r+1)^2}{W_R^2}\right].
\tag{RS15}
$$

### 固定正时间及 ordinary iid 前缀

对每个固定 $T>0$，令终点为 Poisson 时间 $T$，或
$N_R=\lceil TW_R\rceil$ 次 ordinary iid 访问。TG §5 已支付
这两个原输入上的 $\mathscr I_R\ge c_TB_R$；PM15 给
$\mathscr I_R-\Phi_{H,R}=o(B_R)$，按固定源外盒极限理解。
因此，对充分大 $R$，随后充分大外盒，

$$
\mathfrak P_{H,R}(1)=\Phi_{H,R}\ge c'_TB_R,
\qquad\mathfrak N_{H,R}(1)\ge\Phi_{H,R}.
$$

对任一归一化 law
$\widehat{\mathfrak P}=\mathfrak P/\Phi$ 或
$\widehat{\mathfrak N}=\mathfrak N/\mathfrak N(1)$，RS9、RS13、
RS15 给

$$
\boxed{
\limsup_{H\uparrow\mathbb Z^3}
\Pr\bigl(\operatorname{dist}_\infty(K,C)\le r\bigr)
\le C_{f,T}\eta_R^2
       \left[(r+1)^2+\frac{(r+1)^3}{\chi_R}\right]
\le C_{f,T}\left[(\eta_R(r+1))^2+(\eta_R(r+1))^3\right].
}
\tag{RS16}
$$

这对任意 $r\ge0$ 成立，右侧可截到一。距离事件始终在有限
原 current 实验中定义；没有假设一个完整无限 current 分量
已存在或几乎处处有限。

特别地，任意 $r_R\eta_R\to0$ 都给相对趋零。取明确的增长
半径

$$
\boxed{
r_R=\lfloor\eta_R^{-1/2}\rfloor,\qquad
\limsup_H\Pr_{\widehat{\mathfrak P}_{H,R}}
          (\operatorname{dist}_\infty(K,C)\le r_R)
\le C_{f,T}\eta_R\longrightarrow0.
}
\tag{RS17}
$$

同一式对 $\widehat{\mathfrak N}$ 成立。$\eta_R\to0$ 保证
$r_R\to\infty$；由 $\eta_R^{-1}\le C W_R$ 及
$W_R\le C_fR^{3/2}$，还有 $r_R\le C_fR^{3/4}=o(R)$。
这里最后的粗界只需 $G(0)=1$ 给源方差的对角下界。

### 真正非线性 lift 的直接命中部分

在 ML 的 $\mathfrak L$ 中，non-hit 部分恰为
$\mathfrak N$。所以剩下的 direct 质量不超过
$\mathfrak L(1)-\mathfrak P(1)=\mathscr I-\Phi$。
PM15 以及 $\mathscr I\ge c_TB_R$ 给

$$
\frac{(\mathfrak L-\mathfrak N)(1)}{\mathscr I}
\le C_{f,T}(M_R+M_R^2/B_R)\le C_{f,T}\eta_R.
$$

结合 RS16–RS17 得实际正确三源边缘 lift 的整个分量结论

$$
\boxed{
\limsup_H\Pr_{\widehat{\mathfrak L}_{H,R}}
  (\operatorname{dist}_\infty(K,C)\le\lfloor\eta_R^{-1/2}\rfloor)
\le C_{f,T}\eta_R\longrightarrow0.
}
\tag{RS18}
$$

这不同于只证明 $K$ 远离初始两个源。$K$ 到原分量的其他
顶点、内部长支路和边界也被同一个距离事件覆盖。全部 current
记录、真实第三位置和普通 pin 历史仍保留。

## 6. 多尺度距离下尾与可直接支付的逆距离矩

令 $D_C=\operatorname{dist}_\infty(K,C)$。
RS16 的无量纲形式为

$$
\boxed{
\limsup_H\Pr_{\widehat{\mathfrak P}_{H,R}}
   (\eta_R D_C\le u)
\le C_{f,T}\bigl[(u+\eta_R)^2+(u+\eta_R)^3\bigr],
\qquad u\ge0.
}
\tag{RS19}
$$

$\widehat{\mathfrak N}$ 同样成立。因而足够小的固定 $u>0$
给至少一个固定正比例的实际 Binder 级反馈，其到达点距整个
原分量至少 $u/\eta_R$。这个结论不限于事先选定一个更小的
增长半径，也不是断言距离必有一个极限分布。

对 non-hit law，$D_C\ge1$。考虑
$Y_R=\eta_R(D_C+1)$。当 $u<2\eta_R$ 时
$\Pr(Y_R\le u)=0$；在 $2\eta_R\le u\le1$ 时，RS16 给
$\Pr(Y_R\le u)\le C_{f,T}u^2$，因为
$\eta_R(r+1)\le u$。对 $u\ge1$ 用概率至多一。
由正的尾积分公式，任意 $0<q<2$ 都得到

$$
\boxed{
\limsup_H E_{\widehat{\mathfrak P}_{H,R}}(D_C+1)^{-q}
\le C_{f,T,q}\eta_R^q,
\qquad
\limsup_H E_{\widehat{\mathfrak N}_{H,R}}(D_C+1)^{-q}
\le C_{f,T,q}\eta_R^q.
}
\tag{RS20}
$$

具体地，$E Y_R^{-q}=q\int_0^\infty
u^{-q-1}\Pr(Y_R<u)\,du\le1+C_{f,T}q/(2-q)$。
有限图界一致，故先积分该统一尾上界，再作外盒极限。
没有通过一般 TV 转移一个随 $R$ 无界的 observable。

对完整非线性 lift，要另外加上 direct 质量。RS18 的证明
给该质量 $O(\eta_R)$，所以特别地

$$
\limsup_H E_{\widehat{\mathfrak L}_{H,R}}(D_C+1)^{-1}
\le C_{f,T}\eta_R.
\tag{RS21}
$$

作为物理相关的直接推论，原三维最近邻临界红外上界
$G(k,z)\le C/(1+\|k-z\|_\infty)$，见一手 [ADC (1.23)][ADC]，
给这三个 law 中的

$$
\boxed{
\limsup_H E\left[\sup_{z\in C}G(K,z)\right]
\le C_{f,T}\eta_R\longrightarrow0.
}
\tag{RS22}
$$

这里是到整个分量的**最大单点相关**。它不控制
$\sum_{z\in C}G(K,z)$、电容量、连通概率或边界的总磁化
影响；大量远处顶点的集体作用仍可能存在。

## 7. 时间一致性与仍未支付的宏观部分

RS9 保留真实到达时间和原输入的精确二次因子。若一族时钟
$T_R>0$ 已由 RP19 支付
$\Phi_{H,R}^0(T_R)\ge cB_RT_R^2$，则 RS16–RS20 中的
$T_R^2$ 与分母消去，常数改为依赖该正比例 $c$，无需要求
时钟固定。

一个已付充分窗口是 $b_RT_R^2\le1/4$、$T_RM_R\to0$，其中
$b_R$ 为同源最大逆平方 Lee–Yang 零点参数。它包括 RP31 的
$T_R=c_0/\sqrt{b_R}$、$0<c_0\le1/2$。该稿相应的 iid
前缀下界连同 RS9 也给同样的整个分量几何。在固定 $R$ 的
外盒耗尽中，权重和这个时钟保持固定；之后才令 $R\to\infty$。

对这类增长时钟，PM14 的完整非线性 lift direct 误差是
$O(T_RM_R+M_R^2/B_R)$，所以 RS18 改为
$O(\eta_R+T_RM_R)$；纯反馈与 non-hit law 的
$O(\eta_R)$ 不变。逆距离矩若要转给整个 lift，也必须保留
这个额外直接命中预算，不能只引用归一化 TV 趋零。

本稿已完整读取 [SO][SO]。SO 的单历史源分布控制普通二点
源 law，并且不保留选择索引或完整分量独立性；其粗标签误差
也不是本稿 Binder 级事件的相对误差。上面没有使用一个
未经支付的 SO 几何后选择，也没有把 source occupation
的边缘改成 ML 的四阶亏损偏置。这里是直接利用原 current
访问 identity、最近邻连通性和真实 non-hit 停止核。

对宏观半径 $r=\varepsilon R$，现有界仍含
$C_{f,T}(\varepsilon R\eta_R)^2$。没有证明
$R\eta_R$ 有界或趋零，因此本稿不能给固定宏观比例的分量
分离。更窄的下一缺口是：在同一真实 non-hit 核下，支付
宏观分隔面上完整 current 的联合访问预算，或把当前逐顶点
表面并集界改成利用边界相关结构的估计。SO 的 coarse-label
解耦本身不提供这项几何控制。

## 8. 来源与范围

- [ML5–ML6、ML13–ML15][ML]：逐源对 residual current、
  空背景全顶点 visit identity、所有 non-hit 停止完整保留、
  终点反馈为限制子测度。原完整分量与外部配分因子的
  GG/PF/CS 来源保持原归属。
- [TG8][TG]：原普通输入的均值预算；TG 的距离对象仅是
  三个真实标记。本稿 RS7–RS10 改为整个原完整分量，并
  加入其最近邻连通性。没有把辅助删除源当第三到达点。
- [SS8–SS13][SS]、[PE12][PE]：原固定源的正定块和、
  susceptibility 比较、Binder 放大及磁化连续性。RS11–RS12
  在文内另给全空间行界的完整证明，避免超出源核心界的范围。
- [PM7–PM15][PM]、[RP19、RP29、RP31][RP]：实际普通输入
  上的正质量及 relative 差额，按原时间和外盒量词使用。
- [SO1–SO19][SO] 已完整读取；本文没有采用其 coarse label
  独立性替代完整 current law 的独立性。
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4 (1.23)][ADC]：
  本批重新打开，仅在 RS22 采用三维最近邻的红外两点上界。
  本稿不使用该文的四维平凡性结论。

主进展是原真实到达点与整个原 complete component 的正比例
距离下界、多尺度近邻支付及其完整 marked lift 版本。它仍
容许 $B_R\to0$，不解决固定正幅度或原题的完整共形标度极限。

[ML]: marked-pin-lift.md
[TG]: three-source-response-geometry.md
[SS]: source-separation.md
[PE]: pin-evolution.md
[PM]: pin-production-measure.md
[RP]: relative-pin-transport.md
[SO]: source-occupation-concentration.md
[ADC]: https://arxiv.org/html/1912.07973v4#S1.E23
