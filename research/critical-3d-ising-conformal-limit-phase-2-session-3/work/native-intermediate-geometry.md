# 全删除链的源质量、梯度损耗与原 native 双端接触

日期：2026-10-28，America/Los_Angeles（UTC 为 2026-10-29）。
第十一批探索，起点
main@0b0279a3e709174b94e363dde490f7096df736fb。
本批完整重读 ENTRY.md。只新增本稿；没有独立复核未变化的
HA/NR/TN，没有修改其他稿件。
以下是作者推导，不作独立认证或文献优先权声明。

## 1. 不再逐点取最大值的全源支付

TN 的核心命中估计用了
\(\sup_K q_H(x)/w_x\)，从而留下
\(B_R\chi_R^3/R^3\) 这个未控制参数。本稿保留整个原非负
源，并把当前分量的两点访问与单 pin 回归项相接，再沿实际
方差损失时钟积分。

在原临界源族，写
\[
 w_R(x)=f(x/R)/\sqrt{V_R},\qquad
 W_R=\sum_xw_R(x),\quad
 b_R=\|w_R\|_\infty,\quad
 \eta_R=m_c(W_Rb_R)\longrightarrow0.
\]
归一化仍用原无限自由态的实际方差 \(V_R\)。
在包含源支撑的有限自由外盒 \(H\) 中，运行完整的实际 CD
删除链，直到所有正源点都被删除。设第 \(j\) 个完整 marked
分量为 \(C_j\)，定义其原源质量
\[
 M_j=\sum_{x\in C_j}w_R(x).
\]
则有不依赖外盒、删除步数或 Binder 分支的估计

\[
 \boxed{\qquad
 E\sum_jM_j^2\le C_f\eta_R\longrightarrow0 .
 \qquad}
 \tag{NI1}
\]

这里不需要 \(w_x\) 有正的统一下界。源的光滑零权重边缘和
分量的外部无源部分都可以保留。
新输入的组合是：公开两点访问不等式、已有 pin 分解、
CD26 在每个真实余图上的 forcing，以及下降方差时钟的积分。
本文不重新认领这些已有输入。
随后读入 session-4 的 CE8–CE9，还把访问上界的剩余量精确
识别为真实删域二点核的平方变化；NI20 给出同一个
\(O_f(\eta_R)\) 全历史支付。

对独立的原全图 native 探测簇 \(S\)，还得到

\[
 \boxed{\quad
 E\sum_j\left(\sum_{x\in S\cap C_j}w_x\right)^2
       \le\frac{\mathcal R_H}{v_0},
 \qquad
 \mathcal R_H=2\sum_xw_xc_H(x)^3.
 \quad}
 \tag{NI2}
\]

原临界源上 \(\mathcal R_R=o(B_R)\) 已由之前的磁化放大支付。
NI2 约束的是整条历史中的**源加权交叠平方**，不是未加权
相交事件。它允许随后看完整历史、甚至看完整 \(S\) 再选择
分量；所需的独立性只在原探测簇与删除链的初始联合律。

一个直接的原几何推论是：原源对的两个标记以
\(1-O_f(\eta_R)\) 的概率被不同历史分量删除。故原 native
探测簇以同样概率命中至少两条实际历史分量。该结论仍不把
这些不同余域分量当成两个独立原全图分量。

## 2. 有限图记号与真实法则

本节的有限恒等式适用于非负有限耦合的自由铁磁两体 Ising 图。
临界磁化估计从 §4 起只用于原 \(\beta_c\) 最近邻
\(\mathbb Z^3\) 的有限自由外盒及其真实删域。

固定非零非负源 \(w\)。在余图 \(D\) 保留原耦合及受限原源，
令
\[
 X_D=\sum_{x\in D}w_x\sigma_x,\qquad
 v_D=\mu_D(X_D^2),\qquad
 c_D(x)=\mathbf1_{\{x\in D\}}\mu_D(X_D\sigma_x).
 \]
写
\[
 \begin{split}
 K_D&=-\kappa_{4,D}(X_D),\\
 u_D(x)&=-\kappa_D(X_D,X_D,X_D,\sigma_x),\\
 \mathfrak k_D(x)&=-\kappa_{3,D}(X_D\mid\sigma_x=+),\\
 \mathcal R_D&=2\sum_xw_xc_D(x)^3,\qquad
 \mathcal P_D=\sum_xw_x\mathfrak k_D(x).
 \end{split}
 \]
缺失顶点的源行和 pin 量按零延拓。旧 PB3–PB4 给
\[
 u_D(x)=2c_D(x)^3+\mathfrak k_D(x),\qquad
 \mathfrak k_D(x)\ge0,\qquad
 K_D=\mathcal R_D+\mathcal P_D.
 \tag{NI3}
\]
非负性来自固定 plus pin 后的普通非负场 GHS。

当前删除核 \(Q_D=Q^{\rm aug}_{D,w}\) 先按
\(w_aw_bG_D(a,b)/v_D\) 选有序源对，再抽原有源及独立无源
整数电流，保留包含源标记的完整并图分量 \(C\)。
所有内部整数计数、重复源标记及补图权重均保留。
之后 \(D'=D\setminus C\)。旧 MC3 和 CD 的漂移恒等式给
\[
 E_{Q_D}[c_D(x)-c_{D'}(x)]=\frac{u_D(x)}{2v_D},
 \qquad
 E_{Q_D}(v_D-v_{D'})=\frac{K_D}{2v_D}.
 \]
源灭绝时所有支付取零。

令 \(D_0=H\)，
\(D_j=D_{j-1}\setminus C_j\)，
\(v_j=v_{D_j}\)，
\(\Delta_j=v_{j-1}-v_j\ge0\)。
至多 \(m=|\{x:w_x>0\}|\) 个非墓地步骤之后
\(v_m=0\)，\(\sum_j\Delta_j=v_0\)。
后续求和均可补齐到这个确定有限时界。

## 3. 保留精确源梯度与非线性余项

### 3.1 两点访问后的平方差恒等式

固定一个非负确定 mask \(f_x\)，只要求它在有限源支撑上
取有限值。定义
\[
 M_f(C)=\sum_{x\in C}w_xf_x,\qquad
 \Phi_f(D)=\sum_xw_xf_x^2c_D(x).
\]
ADC (A.10)–(A.11) 的原源平均给
\[
 Q_D(x,y\in C)
 \le\frac{2G_D(x,y)c_D(x)c_D(y)}{v_D}.
 \]
其对角项由一点评估放松，重复源仍在原 marked 法则内。
因此
\[
 E_{Q_D}M_f(C)^2
 \le\frac2{v_D}
       \sum_{x,y}w_xw_yG_D(x,y)f_xc_D(x)f_yc_D(y).
 \]

保留这个二次型，定义
\[
 \mathcal E_f(D)=
 \frac12\sum_{x,y}w_xw_yG_D(x,y)
       [f_xc_D(x)-f_yc_D(y)]^2.
 \]
因为 \(c_D(x)=\sum_yG_D(x,y)w_y\)，有精确代数恒等式

\[
 \boxed{\quad
 \sum_{x,y}w_xw_yG_D(x,y)f_xc_D(x)f_yc_D(y)
 =\sum_xw_xf_x^2c_D(x)^3-\mathcal E_f(D).
 \quad}
 \tag{NI4}
\]

没有把差矩阵当作半正定，也没有给 current 法则假定 FKG。
这是使用真实 \(G_D\) 的非负平方差。

### 3.2 正的单步收支

将公开两点访问上界的剩余量记为
\[
 \mathcal S_f(D)=
 \frac2{v_D}\sum_{x,y}w_xw_yG_D(x,y)
                     f_xc_D(x)f_yc_D(y)
        -E_{Q_D}M_f(C)^2\ge0.
 \]
另写
\(\mathcal P_f(D)=\sum_xw_xf_x^2\mathfrak k_D(x)\ge0\)。
MC3 与 NI3–NI4 给

\[
 \boxed{\quad
 2E_{Q_D}[\Phi_f(D)-\Phi_f(D')]
  =E_{Q_D}M_f(C)^2
      +\frac{2\mathcal E_f(D)}{v_D}
      +\frac{\mathcal P_f(D)}{v_D}
      +\mathcal S_f(D).
 \quad}
 \tag{NI5}
\]

证明中左侧恰等于
\(v_D^{-1}\sum_xw_xf_x^2u_D(x)\)。
再代入 \(u_D=2c_D^3+\mathfrak k_D\)，使用 NI4 即得等式。
四个右侧项都保留，未把单 pin 非线性重新命名成一个未证的
几何下界。

沿真正删除链求和，并用源灭绝时 \(\Phi_f(D_m)=0\)，得到

\[
 \boxed{\quad
 E\sum_j\left[
      M_f(C_j)^2+
      \frac{2\mathcal E_f(D_{j-1})+\mathcal P_f(D_{j-1})}
           {v_{j-1}}
      +\mathcal S_f(D_{j-1})\right]
       =2\Phi_f(H).
 \quad}
 \tag{NI6}
\]

零方差墓地项定义为零。这个带原源权重的完整收支不要求
正核心截断。特别地，
\[
 E\sum_j M_f(C_j)^2\le2\sum_xw_xf_x^2c_H(x).
 \]
对 \(f\equiv1\)，有 \(\Phi_1(D)=v_D\)，所以

\[
 \begin{split}
 E_{Q_D}M(C)^2+
       \frac{2\mathcal E_1(D)}{v_D}+\mathcal S_1(D)
       &=\frac{\mathcal R_D}{v_D},\\
 E\sum_jM(C_j)^2&\le2v_0.
 \end{split}
 \tag{NI7}
\]

最后的 \(2v_0\) 只是一般有限图界。下面使用实际临界模型把
它改进成趋零的 \(O(\eta_R)\)。

## 4. 在下降方差时钟上积分，支付整个中间阶段

固定原临界源族。令 \(c_\infty(x)=\mu(X_R\sigma_x)\)，
\[
 M_R=\max_{w_R(x)>0}c_\infty(x),\qquad
 W=W_R,\quad b=b_R,\quad \eta=\eta_R=m_c(Wb).
 \]
已有源比较给 \(WM_R\le A_f\)，其中 \(A_f\) 只依赖固定形状
\(f\)。有限外盒内 \(v_0\le1\)，且每个真实余图在正源支撑上
满足 \(0\le c_D(x)\le M_R\)。
故
\(\mathcal R_D\le2M_R^2v_D\)。

CD26 已在同一原源、同一实际余图中证明
\[
 v_D\ge4\eta
 \quad\Longrightarrow\quad
 K_D\ge\frac{3v_D^3}{8W^2\eta^2}.
 \]
本批读取了该 forcing 的完整所用证明：对
\(t=4W\eta/v_D\le W\)，
\(F_D'(t)\le W\eta\)，
\(F_D(t)\le tF_D'(t)\)，再比较原 Lee–Yang 四阶下界。
这里没有假定随机余域处在它自己的临界点。

取
\[
 C_*= \max\{16,\tfrac{16}{3}A_f^2\},\qquad
 g_\eta(v)=\min\{1,C_*\eta^2/v^2\}\quad(v>0).
 \]
由 \(K_D\ge\mathcal R_D\) 和 CD26，

\[
 \boxed{\qquad
 \frac{\mathcal R_D}{K_D}\le g_\eta(v_D)
 \quad\text{在每个非墓地真实余图中成立}.
 \qquad}
 \tag{NI8}
\]

当 \(v_D<4\eta\) 时，\(C_*\ge16\) 保证右侧等于一，
无需把 CD26 延伸到未满足条件的阶段。

函数 \(g_\eta\) 随 \(v\) 下降而增加。因此，对每一条完整
历史，逐步都有
\[
 \Delta_jg_\eta(v_{j-1})
       \le\int_{v_j}^{v_{j-1}}g_\eta(u)\,du.
 \]
相加得到没有删除次数因子的路径界

\[
 \boxed{\quad
 \sum_j\Delta_jg_\eta(v_{j-1})
       \le\int_0^{v_0}g_\eta(u)\,du
       \le2\sqrt{C_*}\,\eta .
 \quad}
 \tag{NI9}
\]

最后一项直接积分 \(\min\{1,C_*\eta^2/u^2\}\)。
跨越许多方差层的大跳跃不会破坏这个界；它使用下降区间上
的较小端点值，而不是把早阶段全部按一个最坏阈值估算。

由于
\[
 \frac{\mathcal R_{D_{j-1}}}{v_{j-1}}
  =2\frac{\mathcal R_{D_{j-1}}}{K_{D_{j-1}}}
                  E[\Delta_j\mid{\cal F}_{j-1}],
 \]
NI8–NI9 证明

\[
 \boxed{\quad
 E\sum_j\frac{\mathcal R_{D_{j-1}}}{v_{j-1}}
       \le4\sqrt{C_*}\,\eta .
 \quad}
 \tag{NI10}
\]

由 NI7 立即得到 NI1，可取 \(C_f=4\sqrt{C_*}\)。
这个常数依赖固定源形状通过 \(WM_R\le A_f\) 的上界；
不依赖外部盒、步数或 \(B_R\)。
新支付是 NI7 与真实方差时钟积分的组合，CD26 本身是旧输入。

同时还保留两个更完整的结论：

\[
 \boxed{\quad
 E\sum_j\left[
 M_j^2+\frac{2\mathcal E_1(D_{j-1})}{v_{j-1}}
               +\mathcal S_1(D_{j-1})\right]
  =E\sum_j\frac{\mathcal R_{D_{j-1}}}{v_{j-1}}
  \le C_f\eta ,
 \quad}
 \tag{NI11}
\]

\[
 \boxed{\quad
 E\sum_j\frac{\mathcal P_{D_{j-1}}}{v_{j-1}}
   =2v_0-
       E\sum_j\frac{\mathcal R_{D_{j-1}}}{v_{j-1}}
   =2v_0-O_f(\eta).
 \quad}
 \tag{NI12}
\]

NI12 使用
\(E\sum_jK_{D_{j-1}}/v_{j-1}
 =2E\sum_j\Delta_j=2v_0\)。
它是沿整个实际删除链、带当前方差分母的非线性支付。
不能把它改写成原单一全图 \(K_H\) 的正下界。
NI11 的梯度是原未另归一化的源行梯度；再除一个小
\(v_{j-1}\) 的梯度预算尚未支付。

### 4.1 CE 的精确二点恒等式支付真实核平方变化

这里采用 session-4 新稿 [current-exposure-budget][CE]
的 CE8–CE9，而不把其二点恒等式作为本稿发现。
本批已读 CE §§2–3 的完整系数证明；所用都是同一个有限
实际完整分量法则，并包括重复源。

把所有删域相关核按缺失顶点零延拓，定义
\[
 r_{D,C}(x,y)=G_D(x,y)-G_{D\setminus C}(x,y)\ge0,
 \qquad
 r_j(x,y)=G_{D_{j-1}}(x,y)-G_{D_j}(x,y).
\]
CE8 在每个实际 \(D\) 给
\[
 E_{Q_D}r_{D,C}(x,y)^2+Q_D(x,y\in C)
      =\frac{2G_D(x,y)c_D(x)c_D(y)}{v_D}.
\]
故 NI5 的剩余量有完全具体的解释；代入 NI11 并用条件期望
得到

\[
 \boxed{\begin{aligned}
 \mathcal S_f(D)
   &=E_{Q_D}\sum_{x,y}w_xw_yf_xf_y\,r_{D,C}(x,y)^2,\\
 E\sum_j\left[
 M_j^2+\frac{2\mathcal E_1(D_{j-1})}{v_{j-1}}
       +\sum_{x,y}w_xw_y r_j(x,y)^2\right]
   &\le C_f\eta_R .
 \end{aligned}}
 \tag{NI20}
\]

为使所用源权重与核范围可核查，记录 CE8 的短推导。
在固定 \(D\) 写 \(G=G_D(x,y)\)、
\(g=G_{D\setminus C}(x,y)\)、\(r=G-g\)，
\(d=-\kappa_{4,D}(X_D,X_D,\sigma_x,\sigma_y)\)。
用三场
\(F_D(h,s,t)=\log\mu_D e^{hX_D+s\sigma_x+t\sigma_y}\)
及相应的零延拓余域场，完整分量 switching 给
\[
 \frac{\partial_h^2F_D(h,s,t)}{v_D}
 =E_{Q_D}\exp\{-2(F_D-F_{D\setminus C})(h,s,t)\}.
\]
二值自旋恒等式
\(\kappa_4(A,A,B,B)=4m_Am_B\operatorname{Cov}(A,B)
 -2\operatorname{Cov}(A,B)^2\)
在 \(hX_D\) 倾斜下展开，得到
\[
 \kappa_{6,D}(X_D,X_D,\sigma_x,\sigma_x,\sigma_y,\sigma_y)
       =8Gc_D(x)c_D(y)+4Gd.
\]
上面 switching 恒等式的 \(s^2t^2\) 系数因此为
\[
 \frac{2Gc_D(x)c_D(y)+Gd}{v_D}
  =E_{Q_D}\{G^2-g^2+2r^2+
                  \mathbf1_{x\in C}\mathbf1_{y\in C}\}.
\]
二次系数又给 \(E_{Q_D}r=d/(2v_D)\)。使用
\(G^2-g^2=2Gr-r^2\) 后混合四阶项恰好消去，得到 CE8。
当 \(x=y\) 时，\(r=\mathbf1_{x\in C}\)，两项均为
一点评估，故同一公式成立。顶点已不在 \(D\) 时，相关各项
均为零。对 \(w_xw_yf_xf_y\) 求和即得 NI20 第一式；
第二式只是 NI11 中条件期望的展开。

因此得到的是整个真实历史的**原源加权二点核平方增量**，
不是抽象非负 slack。并未除以当前小方差，也不把平方和小
误写成总核损失小；许多小增量仍可累加成完整的方差损失。

## 5. 任意历史后选的源质量与直接删源

对任意由完整历史决定、甚至同时读取独立探测簇的步骤集合
\(I\)，若路径上 \(|I|\le k\)，则逐路径
\[
 \left(\sum_{j\in I}M_j\right)^2
       \le k\sum_jM_j^2.
 \]
因此

\[
 \boxed{\quad
 E\max_jM_j^2\le C_f\eta,\qquad
 E\left(\sum_{j\in I}M_j\right)^2\le C_fk\eta.
 \quad}
 \tag{NI13}
\]

这不需要 TN 的当前记录 KL 或 \(\chi^2\) 费用。
区别在于本节控制的是源质量，并非未加权 native 命中事件。
候选数只受期望上界时，不能直接把 \(k\) 换成该期望，因为
选择数量可与整链质量平方相关。

令 \(U_I=\bigcup_{j\in I}C_j\)。对每个自旋配置都成立
\[
 \left|\sum_{x\in U_I}w_x\sigma_x\right|
       \le\sum_{j\in I}M_j .
 \]
因此若 \(k_R\eta_R\to0\)，任意这样的后选并集所直接移走的
原源场在联合 \(L^2\) 中趋零。这个结论不要求后选独立于
探测信息；点态质量界已付清这种选择。

若另用原 \(H\) 自旋态评估随机源分割，非负相关还给
\[
 V_H(w\mathbf1_{U_I})
       \le\left(\sum_{j\in I}M_j\right)^2 .
 \]
它没有比较 \(V_H(w\mathbf1_{H\setminus U_I})\) 与删域自身的
\(V_{H\setminus U_I}(w)\)。几何删除可以在直接源质量很小时
显著改变后者；这正是本方向仍需理解的屏蔽效应。

## 6. 独立原 native 探测簇的全历史加权交叠

现在取 \(S\sim Q^{\rm odd}_{H,w}\)，与删除链独立。
其源对是原
\(\nu_H(a,b)=w_aw_bG_H(a,b)/v_0\)，全部未标记奇边背景仍按
原法则求和；重复源保留标记点。

先固定整个 \(S\)，在 NI6 中取 \(f_x=\mathbf1_{\{x\in S\}}\)。
这是对删除链固定的非负 mask，不是在 native 的局部余片段
上重新抽两源。保留全部正项后，
\[
 E\!\left[\sum_j
       \left(\sum_{x\in S\cap C_j}w_x\right)^2
                  \,\middle|\,S\right]
       \le2\sum_{x\in S}w_xc_H(x).
 \]
再平均原 \(S\)，并用原 native 包含于同源 augmented 分量
的一点上界 \(q_H(x)\le c_H(x)^2/v_0\)，得到

\[
 \boxed{\quad
 E\sum_j
       \left(\sum_{x\in S\cap C_j}w_x\right)^2
 \le2\sum_xw_xc_H(x)q_H(x)
 \le\frac{\mathcal R_H}{v_0}
 \le2\max_{w_x>0}c_H(x)^2.
 \quad}
 \tag{NI14}
\]

这是 NI2 的证明。所有和均由原源权重支持，未要求
\(\inf w_x>0\)，也未把 native 占据在整个空间替换成一个
未经陈述的统一上界。

若 \(|I|\le k\)，允许 \(I\) 同时读取完整历史和完整 \(S\)，
则

\[
 \boxed{\quad
 E\left(\sum_{j\in I}\sum_{x\in S\cap C_j}w_x\right)^2
       \le k\,\frac{\mathcal R_H}{v_0}.
 \quad}
 \tag{NI15}
\]

原临界源上，外盒先耗尽后
\(\mathcal R_R\asymp_f s_R\)、
\(B_R/s_R\to\infty\) 是已付输入。因此固定 \(k\) 的
右侧为 \(o(B_R)\)。这是一个完全原源加权、可以承受探测可见
后选的预算。

不能由 NI15 推出相交概率小。一次真实相交的源权重可以只有
一个趋零的 \(w_x\)，也可以发生在 \(w_x=0\) 的区域；
该事件没有固定的源质量门槛。重新除以正核心的最小源权重，
会再次引入 TN 已指出的尺度损失。本文没有用加权量冒充原
未加权四源相交事件。

## 7. 原源两端分散到不同历史分量

NI1 还给一个不依赖源质量下阈值的原几何结论。
令独立源对 \((a,b)\) 具有原 \(\nu_H\) 法则。
对一个固定完整历史，两个正源端点被同一历史分量删除的
概率恰为
\[
 \sum_j\sum_{a,b\in C_j}\nu_H(a,b)
       =\frac1{v_0}\sum_j V_H(w\mathbf1_{C_j}).
 \]
这里使用的是原 \(H\) 的核 \(G_H\)，没有把它换成
\(G_{D_{j-1}}\)。因 \(0\le G_H(a,b)\le1\)，
\(V_H(w\mathbf1_{C_j})\le M_j^2\)。所以

\[
 \boxed{\quad
 P_\mathrm{history}\otimes\nu_H
       (a,b\text{ 被同一历史分量删除})
 \le \frac{C_f\eta_R}{v_0}.
 \quad}
 \tag{NI16}
\]

每个正源点最终被删除。对独立原 native 探测簇 \(S\)，其两个
源标记都属于 \(S\)。因此若两源的历史分量不同，\(S\) 至少
命中两条实际历史分量。写 \(\tau_2\) 为第二次命中的步骤，
便有

\[
 \boxed{\quad
 P(\tau_2\le m)
 \ge1-\frac{C_f\eta_R}{v_0}
       \longrightarrow1 .
 \quad}
 \tag{NI17}
\]

重复源属于 NI16 的失败事件，不被遗漏。
NI17 与 NR 的全部接触时钟均值 \(\Theta(B_R)\) 相容：
多次接触可以落在许多极短的方差时钟区间上。
它排除了把典型原 native 探测簇解释成只接触一次完整历史
的情形；它不挑出一条有正常数原相交概率的独立全图分量。

对任何指定原源对事件 \(E\subset H^2\)，同一证明只给

\[
 \boxed{\quad
 P(E\text{ 且两源被不同历史分量删除})
       \ge\nu_H(E)-C_f\eta_R/v_0 .
 \quad}
 \tag{NI18}
\]

若 \(E\) 是宏观分离源窗，只有在另已支付
\(\nu_H(E)\gg\eta_R\) 时才得到相对保持。
SS 的 Binder 加权近源剥离不自动给这个原两源概率下界；
本稿没有把两种权重混同。

还有等价的原源协方差内容。固定历史，以原 \(H\) 自旋态
评估 \(X_j=\sum_{x\in C_j}w_x\sigma_x\)。所有正源被覆盖，
所以 \(X_H=\sum_jX_j\)，且

\[
 \boxed{\quad
 E_\mathrm{history}\sum_j\mu_H(X_j^2)
       \le C_f\eta_R,\qquad
 E_\mathrm{history}\sum_{i\ne j}\mu_H(X_iX_j)
       \ge v_0-C_f\eta_R.
 \quad}
 \tag{NI19}
\]

即原源方差主要由不同历史分量之间的原核相关承载。
这不是独立分量分解：历史中分量的实际采样域不同，评估
NI19 时使用的又是未删除的原 \(H\)。

CO 的方差选择仍恢复原源对边缘，但该源对与完整历史的细粒度
依赖不能省去。其完整源对 TV 与信息后果移交同批
[history-source-incidence.md](history-source-incidence.md) 记录，
本文不重复展开。

## 8. 极限次序、没有完成的转换及来源

所有恒等式先在有限自由图成立。临界 O(\(\eta_R\)) 估计固定
原方差归一化源族，要求 \(H\) 是原 \(\beta_c\) 最近邻
\(\mathbb Z^3\) 的有限自由外盒。每一步保留原受限系数和原
内部耦合。固定 \(R\) 后先耗尽外盒；此时 \(v_0\to1\)，
原 native 一条完整记录及原源对的极限沿用已付局域化。

整条历史的估计也可以一直作为逐外盒有限实验使用；它们的
常数与外盒大小和最多删除步数无关。
本稿没有仅凭局部弱收敛构造一个唯一的无限域完整删除历史。

本批新增的实质是 NI5–NI6 的精确 mask 收支、NI9–NI12 的
整链方差积分支付、NI14–NI15 的原 native 加权交叠，以及
NI16–NI17 的原两源分散和至少两次历史接触。
NI20 另将 session-4 已证的 CE8–CE9 与这个全历史预算结合，
支付实际删域核的原源加权平方变化。

没有完成的转换仍很具体：

- 原源质量平方虽已不再含 \(B_R\chi_R^3/R^3\)，但一次未加权
  native 相交没有固定正源质量，故该参数尚未从 TN 的未加权
  命中上界中被删除。
- NI12 的正非线性总量是随机余域、整条历史与当前方差分母
  的累计量，不能充当原单域 \(B_R\) 的正常数下界。
- NI17 支付至少两条历史分量的接触，但未把它们压缩成少数
  独立原全图分量，也未给宏观四源原事件的尺度一致下界。

因此原非高斯联合极限题仍未解决。

### 来源账本

1. Aizenman–Duminil-Copin,
   [Marginal triviality of the scaling limits of critical 4D Ising
   and \(\phi_4^4\) models][ADC]，Appendix A.2，(A.10)–(A.16)。
   所用完整有限证明上批已读，未变动故不追加独立复核。
   只使用两点访问；原源求和后的版本亦已在 TN6 写出。
2. 本单元 [mixed-current-budget.md](mixed-current-budget.md)，
   MC3 第一式及两场系数证明。本批读取所用完整推导；
   它支付 NI5 的实际源行漂移，不需要另假设混合累积量单调。
3. [pin-budget.md](pin-budget.md) PB3–PB4：原单 pin
   回归/非线性分解与普通非负场 GHS。本批读取所用有限
   证明。其历史来源保持原稿归属。
4. [current-deletion-flow.md](current-deletion-flow.md) §7，
   CD25–CD26。本批读取所用完整 forcing 证明。
   NI8 使用其真实余域下界；新步骤是与源质量二阶矩、下降
   方差积分的合成。
5. [source-separation.md](source-separation.md) 的正源支撑
   行界与 \(WM_R\le A_f\)，以及
   [pin-evolution.md](pin-evolution.md) 的临界磁化连续性和
   \(B_R/s_R\to\infty\) 放大。仅沿用已付的原模型范围。
6. [current-occupation-law.md](current-occupation-law.md)、
   [native-revisit-budget.md](native-revisit-budget.md)、
   [terminal-native-response.md](terminal-native-response.md)
   提供同一实际链、完整记录、原探测法则和本批要处理的
   中间阶段边界。没有修改它们或把旧认证标签当作新证明。
7. session-4 [current-exposure-budget.md][CE]，固定提交
   `0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12`，blob
   `06c0560463da5ef012a78d7ad74412eafcef79fc`。
   本批读取 CE §§2–3 所用完整证明，采用 CE8–CE9 的精确
   两点访问/核平方损耗恒等式；NI20 保留其来源归属。
   该稿其他曝光、FK 接触与密度结论没有被本稿采用。

没有新增数值例子或不必要测试；上述新推导均在正文保留真实
源、删域核和非负余项。

[ADC]: https://arxiv.org/html/1912.07973v4
[CE]: https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-exposure-budget.md
