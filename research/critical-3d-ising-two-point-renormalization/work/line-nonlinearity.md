# 线场的非线性转折、远端钉正与根磁化谱

在三维最近邻临界无限自由态记 $q(j)=G_c(0,je_1)$。也取真实暖温 $\beta_R$，其易感率为 $R^7$。$b_c(r)$ 是以原点为中心、半宽 $r$ 的临界方盒在全正边界下的中心磁化。以下的端点结论使用仓内已经推出的 $p_*=3/2\Rightarrow q(r)=r^{-3/2+o(1)},\ b_c(r)=r^{-3/4+o(1)}$。后一项是全正边界量。远线段钉正时也保留原铁磁模型，未把钉正响应当作未施场 FK 打中概率。[端点的自由两点和全正边界磁化 (1)](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

## 转折两侧的原响应

给 $1\le j\le R$ 的轴向格点加 $h j/R$，原点磁化记 $m_R(h)$；同一温度的零场交叉磁量为 $F_R=R^{-1}\sum_{j\le R}j q_\beta(j)$。若 $p_*=3/2$，在 $\beta_c$ 与 $\beta_R$ 两种温度下，固定 $s\ge0$ 均有
$$
 m_R(R^{-s})=
 \begin{cases}
 R^{-3(1+s)/5+o(1)},&0\le s\le1/4,\\
 R^{-s-1/2+o(1)},&s\ge1/4.
 \end{cases}                                                        \tag{1}
$$
在 $s>1/4$ 时 $m_R(h)/(hF_R)\to1$；在 $s<1/4$ 时该比为 $R^{-(1-4s)/10+o(1)}$。因此使 $m_R(h)/(hF_R)=1/2$ 的真实场为 $R^{-1/4+o(1)}$。这些式子确定对数幂指数，转折点的绝对系数尚未确定。

证明中对同一个温度取 $1\le r\le R$。删去 $j>r$ 的场、或用 GHS 将内外场的作用从上分开，再对远部以半宽 $\lfloor r/2\rfloor$ 的盒外硬钉正，给出
$$
 m_{\beta,r}(hr/R)\le m_{\beta,R}(h)
 \le (h r/R)F_{\beta,r}+ b_c(\lfloor r/2\rfloor) .                   \tag{2}
$$
上界第二项来自条件边界的铁磁随机支配及正边界磁化对 $\beta$ 的单调性。近部只用原零场线性上盖。对 $r=R^{a+o(1)}$、固定 $0<a\le1$，暖温与临界均有 $F_{\beta,r}=r^{-1/2+o(1)}$：全格逐点温差至多 $C R^{-7/4}$，近部交叉磁量的绝对损失至多 $C r R^{-7/4}$。取 $r=\lfloor R^{4(1+s)/5}\rfloor$ 用于 $s\le1/4$，则 $(hr/R)^2 r F_{\beta,r}=R^{o(1)}$。真实顺序配对下盖 $m_{\beta,r}(H)\ge H F_{\beta,r}/[1+C H^2(1+rF_{\beta,r})]$ 与 (2) 给同一幂。对 $s\ge1/4$ 直接在 $r=R$ 用配对下盖和 GHS。正谱保证归一磁化连续单调；由其在正轴的极限与上述两个幂区可夹出半斜率场。[顺序配对、正谱及全格温差](axial-field.md)

把温度固定在临界点，按 $j=1,2,\ldots$ 给整条半射线加 $g j$。这里及下文的无限线场都定义为有限截段磁化随支撑增大所得的有界单调极限。给定 $r$，超过 $r$ 的全部场仍只付同一个 $b_c(\lfloor r/2\rfloor)$。直接在 (2) 把 $h/R$ 换成 $g$，取 $r=\lfloor g^{-4/5}\rfloor$，得到端点的独立临界场响应
$$
                m^{\rm ray}_{j}(g)=g^{3/5+o(1)}.                     \tag{3}
$$

## 远线段强钉

改给 $R\le j\le2R$ 同一场 $h$，记中心读数 $M_R(h)$。在任一原温度 $\beta\le\beta_c$，令 $T=\sum_{j=R}^{2R}q_\beta(j)$、$J=\sum_{a=0}^R(a+1)q_\beta(a)$，有
$$
 \frac{hT}{1+C h^2 J}\le M_R(h)\le\min\{hT,b_c(\lfloor R/2\rfloor)\},
 \qquad M_R(+\infty)\ge cT/\sqrt J .                                \tag{4}
$$
三个场点按 $i\le j\le k$ 排序后，$-U_4(0,i,j,k)\le2q_\beta(j)q_\beta(k-i)$；对跨过 $j$ 的两端计数给 $D\le12TJ$，根正谱的 Jensen 给下界。钉正下界取 $h=J^{-1/2}$ 再用单调性。在临界点，平面删键的严格滑动增长给 $T\asymp Rq(R)$、$J\asymp R^2q(R)$。暖温 $\chi(\beta_R)=R^7$ 的逐点误差至多 $C R^{-7/4}$，结合 $q(R)\gtrsim R^{-3/2}$，两项比较在同一暖温也成立。因此在两种温度，无需指数假设就有
$$
 M_R\big(1/[R\sqrt{q(R)}]\big)\ge c\sqrt{q(R)},\qquad
               R^{3/4}M_R(+\infty)\longrightarrow\infty .             \tag{4a}
$$
第二式使用仓内全尺度边际振幅。这里 $O(R)$ 个被施场的格点与原点相距均为 $R$ 至 $2R$。作为尺度对照，知道整张距离 $R$ 的普通格平面后，原点条件磁化的均方根恰为 $\sqrt{q(2R)}$；(4a) 说明一段远线上的有限正场就能达到这个量级的下界。[壳和与点态比较](signed-plane-capacity.md) · [原平面的条件磁化](plane-spin-budget.md)

边际时 $T=R^{-1/2+o(1)}$、$J=R^{1/2+o(1)}$，对原温 $\beta_c,\beta_R$ 均成立。因此
$$
 M_R(+\infty)=R^{-3/4+o(1)},\qquad
 M_R(R^{-s})=R^{-\max(3/4,\,s+1/2)+o(1)} .                          \tag{5}
$$
当 $s<1/4$，用 $h=R^{-1/4}$ 所得下界和单调性即可。真实钉正发生在线段上，截段只有 $O(R)$ 个自旋。

一般地，若已知 $q(r)=r^{-p+o(1)}$ 且**另外**有 $b_c(r)\le r^{-p/2+o(1)}$、$1\le p<2$，则以相同夹逼，在临界温度有远段指数 $\max(p/2,s+p-1)$；有梯度的有限段在 $-1<s\le1-p/2$ 的指数为 $p(1+s)/(4-p)$，在 $s\ge1-p/2$ 为 $s+p-1$，半无限梯度场指数为 $p/(4-p)$。前一分支取 $r=R^{2(1+s)/(4-p)}$。单独的 $q$ 幂只在 (4) 给钉正下盖 $R^{-p/2+o(1)}$；一般 $p$ 的匹配正边界上盖是额外输入。

## 根四阶亏损与谱窗口

取 (1) 的分级源 $S_R$，写 $D_R=-\kappa_4(\sigma_0,S_R,S_R,S_R)$。在前稿式 (3) 的根 Stieltjes 表示中，按 $u^{-1}d\mu/F_R$ 抽谱点，置 $Z=1/u$，常数项计为 $Z=0$，并记此概率律为 $P_R$。它按根响应加权；对应的虚场高度是 $\sqrt u$。于是 $m_R(h)/(hF_R)=E(1+h^2 Z)^{-1}$、$D_R/(6F_R)=E Z$。在端点及上述两种温度，每个固定 $0<\eta<1/2$ 有
$$
 P_R(Z\le R^{1/2-\eta})\le R^{-\eta/5+o(1)},\qquad
 P_R(Z\ge R^{1/2+\eta})\le R^{-\eta+o(1)}.                           \tag{6}
$$
第一式用 $h=R^{-1/4+\eta/2}$，在所述事件上 $1/(1+h^2Z)\ge1/2$，而 (1) 给其期望上盖。第二式由 $E Z\le C(1+RF_R)=R^{1/2+o(1)}$ 和 Markov 得到。所以根磁化权重集中于 $|\operatorname{Im}h|=R^{-1/4+o(1)}$ 的谱窗，并有
$$
    D_R/F_R=R^{1/2+o(1)},\qquad D_R=R^{o(1)}.                        \tag{7}
$$
这里 $D_R=R^{o(1)}$ 表示上下两侧的对数幂，允许 $D_R$ 次幂趋零或增长。对更高阶，需另证谱支撑的上界。令 $E_R=-\kappa_4(S_R,S_R,S_R,S_R)$。四个沿线场点按 $i\le j\le k\le l$ 排序，令 $m=k-i$。同一换源式给 $-U_4\le 2q_\beta(m) q_\beta(l-j)$。若 $q(n)\le C_b(1+n)^{-b}$、$1<b<3/2$，则
$$
 \sum_{j=i}^k\sum_{l=k}^{R}q_\beta(l-j)
 \le C_b\sum_{u=0}^m\sum_{v\ge0}(1+u+v)^{-b}
 \le C'_b(1+m)^{2-b}.
$$
场权均至多一，故再对 $m,i$ 求和得 $E_R\le C_b R\sum_{m\le R}(1+m)^{2-2b}\le C'_b R^{4-2b}$。边际时 $E_R\le R^{1+o(1)}$。此处四个点都沿同一条线，控制的是原源的零点，而非从 (6) 假定谱没有稀少尾部。

设 $y_j>0$ 为 $\langle\exp(zS_R)\rangle$ 的正虚零点高度，计重数。有限支撑磁化的母函数为偶整函数，指数型至多 $\|S_R\|_\infty$，且由 Lee–Yang 其零点均在虚轴。Hadamard 乘积配对 $\pm i y_j$ 后为 $\prod_j(1+z^2/y_j^2)$，偶性与原点处归一消去线性指数因子。因此 $12\sum_j y_j^{-4}=E_R$，最小高度 $y_1\ge (12/E_R)^{1/4}\ge R^{-1/4-o(1)}$。根磁化的谱点是该母函数零点的子集，(6) 给另一侧 $y_1\le R^{-1/4+o(1)}$。于是 $Z\le R^{1/2+o(1)}$ 在整个根谱支撑成立，并得每一固定阶的双侧指数
$$
 y_1=R^{-1/4+o(1)},\qquad
 \frac{(-1)^k\kappa(\sigma_0,\underbrace{S_R,\ldots,S_R}_{2k+1})}{(2k+1)!}
    =F_R E Z^k=R^{(k-1)/2+o(1)}\quad(k\ge1).                        \tag{8}
$$
下侧使用 (6)，上侧用刚证明的全谱支撑。对于普通线磁化也有 $(-1)^{k+1}\kappa_{2k}(S_R)=R^{k/2+o(1)}$ 于每个固定 $k\ge2$：按乘积取 $\sum_j y_j^{-2k}$，下限只需首零点，上限用 $y_1^{4-2k}E_R/12$。独立于端点假设，对任意 $\beta\le\beta_c$ 若沿一列有 $y_1\le R^{-1/4-\delta}$，上述 $E_R$ 上盖已给 $p_*\le3/2-2\delta$（右端至少为一时）。这些是有限支撑真场的零点和零场 cumulant，不要求对线场外推一个缩放函数。[根正谱及原流四点配对](axial-field.md#同温的顺序配对与正谱)

## 平方根剖面的所有小场

给半射线站 $j$ 加真实场 $g\sqrt j$，记根磁化为 $m_{\sqrt j}^{\rm ray}(g)$。设 $Y(r)=\sum_{j\le r}\sqrt j\,q(j)$。截取 $r=\lfloor1/g\rfloor$；对 $S=\sum_{j\le r}\sqrt j\,\sigma_j$，顺序配对留中间权 $\sqrt j$，其余两权乘积至多 $r$，故 $D/F\le Cr\sum_{a\le r}(a+1)q(a)\le Cr^2$，末步用三维红外。由根谱和源单调性，对全部充分小 $g$ 有 $m_{\sqrt j}^{\rm ray}(g)\ge c gY(\lfloor1/g\rfloor)$。同一下盖（改变常数）也适用于温钟 $\chi=r^7$ 的真实暖态，因为 $Y(r)$ 的温差损失只有 $O(r^{3/2}r^{-7/4})$。

已发表的 DCP 定理 1.3 单独给出 $Y(r)\ge c\log r$。具体记 $a_i=2^{3i/2}q(2^i)$，在式 (1.13) 取 $n=2^j$；用 MMS 按二幂壳上盖 $\chi_{4n}$ 与 $n\sum_{k\le4n}(k+2)q(k)$。除以 $n^{3/2}$ 后，它们之和至多为 $C\sum_{i\le j+2}2^{-(j-i)_+/2}a_i+C2^{-j/2}$。故 $a_j$ 与此上盖的乘积有正下界。AM–GM 后对 $j$ 求和，几何权的列和有界，得 $\sum_{i\le J}a_i\ge cJ$（末端多出的两项由 $q$ 单调以常数倍 $a_J$ 吸收），而单调性给 $Y(2^J)\ge c\sum_{i\le J}a_i$。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

采用仓内全尺度振幅下盖可进一步得到某个固定 $\sigma>0$，使两种温度的实际磁化均有
$$
 \frac{m_{\sqrt j}^{\rm ray}(g)}{g\log(1/g)[\log\log(1/g)]^\sigma}
                    \longrightarrow\infty.                          \tag{9}
$$
该输入使用仓内的滑动下指数 $p_->1$、加权四点树图和有限强度清除估计，给 $j^{3/2}q(j)/[1+\log B_{\lfloor j^{1/25}\rfloor}]^\sigma\to\infty$。再用临界平方泡 $B_r\ge c\log r$，只对 $\sqrt r\le j\le r$ 的调和权求和即可。[全尺度原格振幅 (1)](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

在边际 $p_*=3/2$ 下，上述半无限平方根场还允许分辨对数修正的系数。固定 $0<\epsilon<1/3$，置 $r_-=\lfloor g^{-(4/3-\epsilon)}\rfloor$、$r_+=\lfloor g^{-(4/3+\epsilon)}\rfloor$。在临界温度有
$$
 (1-o(1))Y(r_-)\le m_{\sqrt j}^{\rm ray}(g)/g
                                \le Y(r_+)+o(1).                      \tag{10}
$$
左侧截段场的 $D/F\le C r_-\sum_{a\le r_-}(a+1)q(a)=r_-^{3/2+o(1)}$，故 $g^2D/F=o(1)$。右侧截开 $r_+$ 后，用 $b_c(\lfloor r_+/2\rfloor)/g=g^{3\epsilon/4+o(1)}$ 付全部远端。仅知端点已得 $m_{\sqrt j}^{\rm ray}(g)=g^{1+o(1)}$，而 (9) 表明 $g$ 的系数发散。若已有 $q(j)\sim A j^{-3/2}(\log j)^a$，则对与原全尺度下盖相容的 $a>0$，让 $\epsilon\downarrow0$ 得
$$
 m_{\sqrt j}^{\rm ray}(g)\sim
 \frac{A}{a+1}\left(\frac43\right)^{a+1}g[\log(1/g)]^{a+1}.          \tag{11}
$$
这是所设对数修正轨迹的固定响应系数。原模型仍未证明具有其中任何一种指定轨迹。
