# 低方差末端的原 native 响应与几何检查费用

日期：2026-10-28，America/Los_Angeles（UTC 为 2026-10-29）。
第十批探索，起点 main@5ac7ff843f664eb4213c0999b180b8ca491448d2。
完整重读本单元 ENTRY.md。接续已发布 CO/NR，不追加旧结果的
独立复核。以下为作者推导，未作独立认证或文献优先权声明。

## 1. 得到的末端控制及其信息范围

NR 以剩余方差支付原 native 分量的全部返回，但归一化的
下一次命中概率在方差趋零时可能变大。本稿给一个不同的末端
支付：在原源严格为正的固定核心内，用原 native 的占据概率
和真正余域分量的**源质量一阶、二阶矩**控制命中。

固定原 \(\beta_c\) 最近邻 \(\mathbb Z^3\) 模型的有限自由
外部盒 \(H\) 及原非负源 \(w\)，以原 \(w\) 运行实际
CD 删除链。下文的 \(m_c\) 包络始终限于这个模型及其真实
自由删域；不作为任意铁磁图的通用磁化上界。
独立原 native 探测分量为 \(S\)，
\(q_H(x)=P(x\in S)\)。观察集合 \(K\) 满足 \(w_x>0\)。
置
\[
 A_K=\sup_{x\in K}\frac{q_H(x)}{w_x},\qquad
 b=\|w\|_\infty,\qquad
 {\cal C}_w(a)=
 \min\left\{\sqrt a,\ e^{1/2}\sqrt a\,
                     m_c(b/\sqrt a)\right\}.
\]
这里 \(m_c\) 是原三维临界模型的均匀正场磁化；没有假设其
指数。对**任意真实自由余图** \(D\subset H\)，有

\[
 \boxed{\quad
 v_D\le a
 \ \Longrightarrow\
 (Q_H^{\rm odd}\otimes Q^{\rm aug}_{D,w})
       (S\cap C\cap K\ne\varnothing)
       \le A_K{\cal C}_w(a).
 \quad}
 \tag{TN1}
\]

右侧不含 \(1/v_D\) 的发散项。它适用于任意形状和任意多孔的
实际余图，保留原 \(S\) 的源法则以及 \(D\) 的真实相关核。
条件是此处的原 \(S\) 与选取 \(D\) 的信息独立。读取 \(S\)
后选择余图时，不能继续冒用这个平均；§8 给相应的信息费用。

本稿还允许一种真正的几何后选：策略逐次检查实际当前分量，
在第一个合格记录处接受，接受决定可以读取其完整内部几何和
源标记，但不能读取独立 \(S\)。若所有检查均在抽前
\(0<v_{j-1}\le a\) 的阶段，检查次数为 \(N\)，则

\[
 \boxed{\quad
 P(\text{输出分量在 }K\text{ 命中 }S)
       \le \sqrt{2EN}\,A_K{\cal C}_w(a).
 \quad}
 \tag{TN2}
\]

这允许看见候选后才决定接受，区别于 NR 的抽前候选选择。
源在跨过阈值的一步就灭绝、之后没有合格阶段可抽时，输出
无命中的墓地记录；不能把那条抽前方差仍大于 \(a\) 的分量
作为末端的默认接受对象。

在原临界平滑源的正核心中，本稿给一个明确的扩大末端窗口
\(a_R\to0\)，其 \(A_K{\cal C}_w(a_R)\to0\)。因而正比例
核心命中需要发散的检查次数。与 NR 合并还得到全阶段的
检查复杂度界，但涉及的 \(B_R\chi_R^3/R^3\) 衰减仍未证明。

## 2. 实际源行的均匀磁化包络

对任意有限自由余图 \(D\)，保留原受限非负源
\[
 X_D=\sum_{x\in D}w_x\sigma_x,\qquad
 v_D=\mu_D(X_D^2),\qquad
 c_D(x)=\mathbf1_{\{x\in D\}}\mu_D(X_D\sigma_x).
\]
零源图的所有相关支付取零。以下先假设 \(v_D>0\)。
GHS 沿非负源方向积分给标准的零场上界
\[
 \mu_D e^{tX_D}\le e^{t^2v_D/2},\qquad t\ge0.
 \tag{TN3}
\]

另一方面，GKS 保证每个
\(\mu_D(\sigma_xX_D^{2n+1})\ge0\)。由于是有限源，可逐项展开
并使用自旋翻转对称性：
\[
 \mu_D(\sigma_xe^{tX_D})
    =\mu_D(\sigma_x\sinh(tX_D))\ge t c_D(x).
\]
所以在非均匀正场 \(tw\) 下，
\[
 \mu_{D,tw}(\sigma_x)\ge
             t c_D(x)e^{-t^2v_D/2}.
\]
原模型的正场及域单调性又给
\(\mu_{D,tw}(\sigma_x)\le m_c(tb)\)。取
\(t=v_D^{-1/2}\)，并与 Cauchy 的 \(c_D(x)\le\sqrt{v_D}\)
合并，得到

\[
 \boxed{\quad
 c_D(x)\le
 \min\left\{\sqrt{v_D},\
       e^{1/2}\sqrt{v_D}\,m_c(b/\sqrt{v_D})\right\}
       ={\cal C}_w(v_D).
 \quad}
 \tag{TN4}
\]

该证明没有把临界零场磁化当作正的数，也没有在任意删域假设
反射正性。只在最后用均匀正场的原全格点模型作上界。

原 \(m_c\) 凹、非减，且 \(m_c(0)=0\)，所以
\(m_c(h)/h\) 随 \(h>0\) 非增。由
\[
 \sqrt v\,m_c(b/\sqrt v)
       =b\,\frac{m_c(b/\sqrt v)}{b/\sqrt v}
\]
可知 \({\cal C}_w(v)\) 随 \(v\) 非减。因此

\[
 0<v_D\le a
 \quad\Longrightarrow\quad
 \max_{x\in K}c_D(x)\le{\cal C}_w(a).
 \tag{TN5}
\]

这一单调性是末端统一上界所需的步骤。不能仅把
\(m_c(b/\sqrt{v_D})\) 单独换成 \(m_c(b/\sqrt a)\)，因为它
随 \(v_D\) 的变化方向相反。

## 3. 当前完整分量的源质量：一阶和二阶支付

令 \(C\sim Q^{\rm aug}_{D,w}\)，即在真实 \(D\) 中按
\(w_aw_bG_D(a,b)/v_D\) 抽源，再取有源电流与独立无源电流的
完整 marked 并图分量。重复源保留其标记点，内部整数电流
及全部原补图分配函数均在该法则中。

ADC 的 (A.10)、(A.11) 对原源求和，给
\[
 Q^{\rm aug}_{D,w}(x\in C)=\frac{c_D(x)^2}{v_D},\qquad
 Q^{\rm aug}_{D,w}(x,y\in C)
       \le\frac{2G_D(x,y)c_D(x)c_D(y)}{v_D}.
 \tag{TN6}
\]
原源分母 \(G_D(a,b)\) 正是被源权重消去的那个核。对角
\(x=y\) 时用第一式并放松系数；重复源亦在原 marked 公式
内。所用有限证明只依赖 switching 和自由域 GKS，适用于
当前任意删域。

写
\[
 M_K(C)=\sum_{x\in C\cap K}w_x,\qquad
 c_{D,K}^*=\max_{x\in K}c_D(x).
\]
由 \(\sum_{x\in D}w_xc_D(x)=v_D\) 和非负性，
\[
 E_{Q_D}M_K
 =\frac1{v_D}\sum_{x\in K\cap D}w_xc_D(x)^2
 \le c_{D,K}^* .
\]
TN6 还给
\[
 \begin{split}
 E_{Q_D}M_K^2
 &\le\frac{2}{v_D}
       \sum_{x,y\in K\cap D}
         w_xw_yG_D(x,y)c_D(x)c_D(y)\\
 &\le2(c_{D,K}^*)^2
          \frac{V_D(w\mathbf1_K)}{v_D}
 \le2(c_{D,K}^*)^2.
 \end{split}
\]
因而有统一的实际当前分量估计

\[
 \boxed{\quad
 E_{Q_D}M_K\le{\cal C}_w(v_D),\qquad
 E_{Q_D}M_K^2\le2{\cal C}_w(v_D)^2.
 \quad}
 \tag{TN7}
\]

这里并未使用未证明的任意阶访问图上界。二阶矩正是公开
两点访问不等式所能支付的部分。

## 4. 原 native 探测簇与末端分量的独立平均

给定一个完整分量 \(C\)，原独立探测法则的并集界为
\[
 Q_H^{\rm odd}(S\cap C\cap K\ne\varnothing)
 \le\sum_{x\in C\cap K}q_H(x)
 \le A_K M_K(C).
 \tag{TN8}
\]
用 TN7 平均当前 \(Q_D\)，即得 TN1。
这个简单比较的用途在于，分量的二阶源质量也已由 TN7 支付，
所以还可承受后面的真实记录选择。

现在沿实际 CD 链考虑候选步骤。假设是否检查或选取下一步骤
在 \({\cal F}_{j-1}\) 已决定，\({\cal F}\) 不读取独立 \(S\)。
源和 current 核不因策略而改变。对所有满足
\(0<v_{j-1}\le a\) 的候选，条件于抽之前的历史后仍可使用
TN1。因此，若这些候选的期望数至多 \(k\)，

\[
 \boxed{\quad
 P(\text{某个所选末端分量在 }K\text{ 命中 }S)
       \le k A_K{\cal C}_w(a).
 \quad}
 \tag{TN9}
\]

允许跳过任意多步、查看任意长的过去历史。这里的候选数可以
只受期望约束；与 NR2 的路径上候选数是不同的支付。
所有命中都包括在内，不要求是第一次接触。

如果候选时刻读取了 \(S\)，则该时刻的余图与原 \(S\) 不再
独立，不能在条件历史下使用原 \(q_H(x)\)。本文没有把 NR
允许读取探测簇的范围直接移到 TN9。

## 5. 原三维尺度上的扩大末端窗口

取原源
\[
 w_R(x)=f(x/R)/\sqrt{V_R},\qquad
 V_R=\mu\left(\sum_xf(x/R)\sigma_x\right)^2
          \asymp R^3\chi_R ,
\]
其中 \(f\ge0\) 为固定非零光滑紧支函数。选固定、具有非空内部的紧核心
\(K_0\subset\{f>0\}\)，令 \(K_R=RK_0\cap\mathbb Z^3\)。
同批原任务的局部源窗及其固定扩大窗可放在这样的核心内。
记
\[
 b_R=\|w_R\|_\infty,\qquad
 w_{*,R}=\min_{x\in K_R}w_R(x),\qquad
 s_R=\chi_R/R^3 .
\]
已有 source-separation 的原占据估计给
\[
 b_R\asymp_f w_{*,R}\asymp_f(R^3\chi_R)^{-1/2},\qquad
 \sup_{x\in K_R} q_H(x)\le C_fs_R
 \tag{TN10}
\]
在固定 \(R\) 的外部自由盒充分大时一致成立。这里用
native 包含于其原 augmented 分量及 TN6；没有假设 native
占据的匹配下界。

取确定的上包络
\[
 \bar q_R=C_fs_R,\qquad
 \bar A_R=\bar q_R/w_{*,R},\qquad
 a_{0,R}=\bar A_R^{-2},\qquad
 d_R=\bar A_R b_R,\qquad
 \zeta_R=m_c(d_R).
 \tag{TN11}
\]
增大固定 \(C_f\) 后保证 \(A_{K_R}\le\bar A_R\)。于是
\[
 \bar A_R\asymp_f(\chi_R/R)^{3/2},\qquad
 a_{0,R}\asymp_f R^3/\chi_R^3,\qquad
 d_R\asymp_f s_R,\qquad \zeta_R\to0.
\]
最后使用 \(\chi_R\le CR^2\) 和临界磁化连续性。
已有 \(\chi_R\ge cR^{4/3}\) 还给 \(a_{0,R}\to0\)。

在所有 \(v_D\le a_{0,R}\) 的真实余域中，TN1 已给
\[
 Q_H^{\rm odd}\otimes Q_D^{\rm aug}
       (S\cap C\cap K_R\ne\varnothing)
       \le e^{1/2}\zeta_R .
\]
无需另外要求 \(v_D/a_{0,R}\to0\)。还可扩大阈值为

\[
 \boxed{\quad
 a_R=\min\{a_{0,R}/\zeta_R,\sqrt{a_{0,R}}\},\qquad
 a_R\to0,\quad a_R/a_{0,R}\to\infty,\qquad
 \bar A_R{\cal C}_{w_R}(a_R)
       \le e^{1/2}\sqrt{\zeta_R}.
 \quad}
 \tag{TN12}
\]

证明中，对充分大的 \(R\)，
\(a_{0,R}\le a_R\le a_{0,R}/\zeta_R\)。
因此 \(b_R/\sqrt{a_R}\le d_R\)，同时
\(\bar A_R\sqrt{a_R}\le\zeta_R^{-1/2}\)。
再用 TN5 对整个 \(v_D\le a_R\) 阶段统一。
截断 \(\sqrt{a_{0,R}}\) 保证阈值趋零，不需要猜测
\(m_c(h)\) 的衰减速率。

因此，不读取 \(S\) 的固定期望候选预算在整个扩大末端窗口内
的核心命中概率趋零。对于原源对条件事件 \({\cal B}\)，若其
概率为 \(p_{\cal B}>0\)，有安全的
\(q_{H\mid{\cal B}}(x)\le q_H(x)/p_{\cal B}\)。
在选择策略仍不读取该随机探测记录的条件下，同一估计成为

\[
 P_{\cal B}(\text{末端核心命中})
 \le \frac{k\bar A_R{\cal C}_{w_R}(a)}{p_{\cal B}}.
 \tag{TN13}
\]

若策略先知道具体源盒标签，须分别使用那个条件源法则的
\(q_\lambda(x)\) 和相应 \(A_{K,\lambda}\)，或把标签透露计入
§8 的信息量。TN13 的混合分母不能无代价用于已知标签策略。

## 6. 两端控制与仍未付清的中间区间

令 \(\theta_H^{\rm na}\) 表示原独立 native/augmented 命中概率，
\(v_0=V_H(w)\)，\(B_H=-\kappa_{4,H}(X_w)/v_0^2\)。
NR 给 \(\theta_H^{\rm na}\le B_H\)。
对于不读取 \(S\)、路径上至多 \(k\) 个预测候选，把它们按
抽前 \(v_{j-1}>a\) 与 \(v_{j-1}\le a\) 分开。
NR10 和 TN9 给

\[
 \boxed{\quad
 P(\text{所选任意分量在 }K\text{ 命中 }S)
 \le k\left[\frac{v_0\theta_H^{\rm na}}a
                       +A_K{\cal C}_w(a)\right].
 \quad}
 \tag{TN14}
\]

可在 \(0<a<v_0\) 内取下确界；若使用 \(a=v_0\)，所有步骤
都归入晚段，第一项直接省去。仅用
\({\cal C}_w(a)\le\sqrt a\) 优化，得到
\[
 P(\text{核心命中})
 \le \min\{1,\ Ck(A_K^2v_0\theta_H^{\rm na})^{1/3}\}.
 \tag{TN15}
\]
若最优阈值超出 \(v_0\)，直接用全晚段上界
\(kA_K\sqrt{v_0}\)，它在该分支亦受 TN15 控制。

在原临界核心，这为
\(C_fk(B_R\chi_R^3/R^3)^{1/3}\)。
本稿没有证明 \(B_R\chi_R^3/R^3\to0\)。因此 TN14–TN15
不能宣布已经排除整条历史中的少数分量压缩。
准确的新限制是：较高方差阶段由 NR 支付，非常低的方差阶段
由 TN12 支付；两者之间是否仍有足以承载大量重访的区间，
是一个真实未解决问题。

## 7. 看见当前分量后再选择：二阶费用与实际检查次数

### 7.1 预测阶段参考保留真实余图核

先假设选择器不读取 \(S\)，但可以看完整删除历史后选择
一个非墓地步骤 \(J\)。也允许输出墓地；它没有源质量和
命中。把墓地作为源耗尽后的额外确定记录处理。
对真实步骤定义
\[
 r_j=P(J=j\mid{\cal F}_j),\qquad
 \alpha_j=P(J=j\mid{\cal F}_{j-1}).
 \tag{TN16}
\]

在“步骤标签与截至该步的记录”的不交并空间上，所选记录
测度的密度为 \(r_j\)，参考测度的密度为 \(\alpha_j\)。
两者在抽前前缀的边缘相同，因为
\(E[r_j\mid{\cal F}_{j-1}]=\alpha_j\)。
参考测度在这个前缀之后仍抽真正的
\(Q^{\rm aug}_{D_{j-1},w}\)。没有把未来余图换回 \(H\)。
墓地在两种测度中加入相同的相应质量，使两者总质量都为一。

其 KL 和局部二阶密度费用为
\[
 {\cal I}_{\rm draw}
   =E\sum_jr_j\log(r_j/\alpha_j),\qquad
 {\cal L}_a
   =E\sum_{\substack{j\le m\\0<v_{j-1}\le a}}
                         \frac{r_j^2}{\alpha_j}.
 \tag{TN17}
\]
零分母分支的 \(r_j\) 也几乎处处为零。若不限制末端阶段，
包括墓地的总和 \(\sum E(r_j^2/\alpha_j)\) 恰为
\(1+\chi^2\) 距离；\({\cal L}_a\) 是其真实末端子预算。
本节 KL 是观察当前分量所带来的选择偏差，不是 NR15
相对于方差损失选择的 KL。

### 7.2 二阶源质量给更强的选择上界

令
\[
 p_a=P(J\le m,\ 0<v_{J-1}\le a,\
                       S\cap C_J\cap K\ne\varnothing).
 \]
由于选择器与 \(S\) 独立，TN8 可以在所选记录后使用。然后
在上述阶段参考测度上应用 Cauchy：
\[
 \begin{split}
 p_a
 &\le A_K E\sum_{j\le m}
            r_jM_K(C_j)\mathbf1_{\{0<v_{j-1}\le a\}}\\
 &\le A_K\sqrt{{\cal L}_a}
       \left(E\sum_{j\le m}\alpha_j
            E_{Q_{D_{j-1}}}M_K^2
                    \mathbf1_{\{0<v_{j-1}\le a\}}\right)^{1/2}.
 \end{split}
 \]
TN7 和 \(\sum_jE\alpha_j\le1\) 因而证明

\[
 \boxed{\quad p_a\le
          \sqrt{2{\cal L}_a}\,A_K{\cal C}_w(a).\quad}
 \tag{TN18}
\]

这比只对稀有命中事件作 Cauchy 所得的
\(\sqrt{{\cal L}_a A_K{\cal C}_w(a)}\) 更强；
关键是先对原探测簇平均，再用当前分量源质量的二阶矩。

同一阶段参考下，末端核心命中事件的概率
\(q_a\le A_K{\cal C}_w(a)\)。二元数据处理还给

\[
 \boxed{\quad
 {\cal I}_{\rm draw}\ge {\rm kl}(p_a\Vert q_a)
 \ge p_a\log\frac{p_a}{A_K{\cal C}_w(a)}-p_a .
 \quad}
 \tag{TN19}
\]

这使“事后只输出一个分量”不再等同于“只支付一次检查”。
有界二阶密度费用可以传递 TN12 的趋零命中；只有熵预算时，
需要其相对于 \(\log[1/(A_K{\cal C}_w(a))]\) 足够小。

### 7.3 首个合格几何记录的具体费用

以下规则始终在真实链上运行，不读取 \(S\)：

- 先等待一个由过去删除历史决定的阶段；在纯末端版本中，
  只有抽前 \(0<v_{j-1}\le a\) 的步骤可被检查。
- 是否检查下一分量由抽之前的信息决定。检查后，可使用
  完整内部 current 记录、源标记及已有历史判定是否合格。
- 接受第一个合格记录。若在某个合格阶段的抽取后源耗尽，
  可以把这条当前记录规定为默认合格，以结束搜索。
  若跨过阈值的那一步已经灭绝且抽前仍有 \(v_{j-1}>a\)，
  不接受它，输出墓地。

记 \(E_j\) 为“尚未接受且决定检查步骤 \(j\)”的抽前事件，
\(p_j\) 为该历史下当前记录通过的真实条件概率。对真实输出，
\[
 r_j=\mathbf1_{E_j}\mathbf1_{\{\text{本次通过}\}},
 \qquad \alpha_j=\mathbf1_{E_j}p_j.
 \]
因此，条件于抽之前的信息，
\[
 E\!\left[\frac{r_j^2}{\alpha_j}
             \,\middle|\,{\cal F}_{j-1}\right]
       =\mathbf1_{E_j}\mathbf1_{\{p_j>0\}} .
 \]
若 \(N=\sum_j\mathbf1_{E_j}\) 为实际检查次数，便有

\[
 \boxed{\quad
 {\cal L}_a
   =E\#\{\text{已检查且 }p_j>0\text{ 的末端步骤}\}
   \le EN .
 \quad}
 \tag{TN20}
\]

零接受概率的检查不会产生选择密度项；墓地输出也不在
\({\cal L}_a\) 中。TN18 即给 TN2。
在 TN12 的扩大末端窗口，若输出的原核心命中概率
\(p_R\ge p_*>0\)，则

\[
 \boxed{\qquad EN_R\ge c_f p_*^2/\zeta_R\longrightarrow\infty .\qquad}
 \tag{TN21}
\]

这允许接受决定读取候选分量的几何，尚未要求知道怎样计算
条件概率 \(p_j\)。\(p_j\) 只用于证明真实检查费用。
如果读取 \(S\) 后专门等待“当前候选已命中 \(S\)”再接受，
TN18 的独立平均已经失效，不能引用 TN21。

### 7.4 全阶段几何搜索

同一首接受规则可以在全历史检查候选。令总期望检查数为
\(EN=\bar N\)。其在 \(v_{j-1}>a\) 阶段输出核心命中，必然
包含在某次已检查候选命中中。检查决定在抽之前作出，所以
NR11 可用于这些检查。晚段仍用 TN18、TN20。由此

\[
 \boxed{\quad
 P(\text{输出核心命中})
 \le 2\sqrt{\frac{\bar N v_0\theta_H^{\rm na}}a}
       +\sqrt{2\bar N}\,A_K{\cal C}_w(a).
 \quad}
 \tag{TN22}
\]

保留磁化包络后可对 \(a\) 直接优化。仅用
\({\cal C}_w(a)\le\sqrt a\)，平衡阈值
\(a\asymp\sqrt{v_0\theta_H^{\rm na}}/A_K\) 给

\[
 \boxed{\quad
 P(\text{输出核心命中})
 \le\min\{1,\ C\sqrt{\bar N}
               (A_K^2v_0\theta_H^{\rm na})^{1/4}\}.
 \quad}
 \tag{TN23}
\]

若平衡阈值大于 \(v_0\)，直接把所有检查归为晚段，用
\(\sqrt{2\bar N}A_K\sqrt{v_0}\)；它在该分支也受 TN23
控制。\(A_K=0\) 时命中概率为零，无须选阈值。

对原临界核心，TN23 的右侧为
\[
 C_f\sqrt{\bar N}\,(B_R\chi_R^3/R^3)^{1/4}.
\]
因此，当这个明确参数趋零时，正输出比例需要
\(\bar N\gtrsim (B_R\chi_R^3/R^3)^{-1/2}\)。
本稿没有支付该参数的衰减，也没有用它宣布原模型已经进入
这个分支。已无条件支付的是 TN12、TN21 的末端尺度和费用。

## 8. 读取 native 探测簇时，额外代价放在哪里

可以对任意探测可见的选择策略作一个精确分解。设 \(J\) 已
按策略输出，\(U=(J,\rho_1,\ldots,\rho_{J-1})\) 为所选步骤的
过去记录，\(R=\rho_J\) 为当前完整记录。包含墓地分支。
实际联合律记为 \(\mathsf P_{S,U,R}\)。
探测分量的边缘仍是原 \(Q_H^{\rm odd}\)。

构造共同参考
\[
 \mathsf R_{S,U,R}
       =Q_H^{\rm odd}(dS)\,\mathsf P_U(dU)\,
                               Q_{D(U),w}^{\rm aug}(dR).
 \]
它保留**实际被选过去记录的边缘**，只解除其与 \(S\) 的关联，
并在当前步骤使用真正的余图核。墓地核是确定的零质量记录。
相对熵的链式法则给

\[
 \boxed{\quad
 {\cal J}_{\rm tot}
 :=D(\mathsf P_{S,U,R}\Vert\mathsf R_{S,U,R})
 =I(S;U)+
 E_{S,U}D(\mathsf P_{R\mid S,U}
                         \Vert Q^{\rm aug}_{D(U),w}).
 \quad}
 \tag{TN24}
\]

若选择不读取 \(S\)，第一项为零，第二项恰为 TN17 的
\({\cal I}_{\rm draw}\)。若选择是探测可见的纯预测选择，当前
核未倾斜，第二项为零，但第一项一般不为零。完整历史后选
则可能同时支付两项。

参考中的末端核心命中概率仍由 TN1 控制，因为其中 \(S\)
独立于所选余图。因此

\[
 \boxed{\quad
 {\cal J}_{\rm tot}\ge
 p_a\log\frac{p_a}{A_K{\cal C}_w(a)}-p_a .
 \quad}
 \tag{TN25}
\]

TN25 不把已经读取 \(S\) 当成免费的条件化，也没有假设选择
时刻与探测簇独立。对核心末端 \(a_R\)，正捕获需要至少
\(\frac12p_*\log(1/\zeta_R)-O_{p_*}(1)\) 的这项联合费用。
单凭“初始已读取 \(S\)”不能界定 \(I(S;U)\)；这是仍需
几何估计的量。二阶源质量的更强 TN18 没有被宣称在此无需
额外假设地成立。

## 9. 实际极限、失败边界与来源

所有核、源权重、方差和 source mass 矩首先属于有限自由
外部盒上的实际 CD 链。固定格点尺度 \(R\) 后，使用原无限
态源归一化，先让外部盒耗尽。原 native 占据上界及原
一条 native/augmented 碰撞极限由既有完整记录局域化支付。
本稿的末端上界对盒内任意自由余图一致，故可作为逐外部盒的
有限实验直接使用；没有另行断言唯一无限域删除历史。

本批的新增估计把 NR 的末端例外进一步分开：

- 任意真实余图的源行有 TN4 的磁化包络；当前分量源质量
  的两阶矩因此在非常低方差阶段一起小。
- 对隐藏的原独立探测簇，TN12 给一个扩大、明确且无磁化
  指数假设的末端窗口。
- 对几何首接受，TN20–TN21 把事后选择费用化成真正检查
  过的当前分量数，而非只计最后一个输出。
- 对探测可见选择，TN24 将目标信息与当前记录后选费用分开，
  两项都不能免费省去。

这些结果不控制所有未加权晚期命中次数，不给任意后选一个
统一小密度，也不把很低的 \(v_D\) 当成剩余源点很少。
实际 CD 可以在仍保留许多源点时压低方差。正核心的下界
\(w_{*,R}>0\) 是本稿局部命中比较的一部分；不能直接覆盖
光滑源的零权重边缘或任意远处。

中间区间、目标可见时的信息量、以及几何后选是否有足够小的
原模型检查费用，仍未解决。没有证明原 \(B_R\) 的正下界、
非高斯全场极限、固定纯幂归一化或共形协变。

### 来源与采用范围

1. Aizenman–Duminil-Copin,
   [Marginal triviality of the scaling limits of critical 4D Ising
   and \(\phi_4^4\) models][ADC]，Appendix A.2，(A.10)–(A.16)。
   本批浏览其完整有限图两点访问证明，使用真正源权重求和
   得 TN6，并由此推导 TN7。不使用该文四维尺度假设，也不
   假定其未证明的任意阶访问延伸。
2. Griffiths–Hurst–Sherman,
   [Concavity of magnetization of an Ising ferromagnet in a
   positive external field][GHS]，J. Math. Phys. 11 (1970)，
   790–795。使用普通非负场 GHS；TN3 的相同积分已在本单元
   [field-interface.md](field-interface.md) FI5 使用。
   TN4 是本批保留非负矩展开和源尺度后的直接推导。
3. Aizenman–Duminil-Copin–Sidoravicius,
   [Random Currents and Continuity of Ising Model's Spontaneous
   Magnetization][ADS]。本批浏览原文入口；沿用本单元
   [pin-evolution.md](pin-evolution.md) PE9–PE12 使用的临界
   \(m_c(h)\to0\)，不从连续性抽取指数。
4. 已发布 [native-revisit-budget.md](native-revisit-budget.md)
   NR10–NR11 给 TN14、TN22 的高方差阶段输入；
   [current-occupation-law.md](current-occupation-law.md)
   给同一实际链及完整记录约定。
   [source-separation.md](source-separation.md) 的源方差、
   点占据及固定核心比较给 TN10。
   \(\chi_R\ge cR^{4/3}\) 使用已付
   [native-entrance.md](native-entrance.md) NE25；未追加独立
   复核，也未把旧稿的认证标签作为本稿的证明。

本稿没有新数值例子或额外测试。新的有限推导、阈值、记录
信息和失败边界已在正文给出；只新增本文件。

[ADC]: https://arxiv.org/html/1912.07973v4
[GHS]: https://doi.org/10.1063/1.1665211
[ADS]: https://arxiv.org/abs/1311.1937
