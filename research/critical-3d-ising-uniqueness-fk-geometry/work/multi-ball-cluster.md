# 原 FK 大簇的固定根、多球与空间质量

记 $b_R=b(1/R)$、$\chi_R=\sum_{|z|_\infty\le R}G(z)$，
$q_R=(b_R R^3)^{-1}\asymp\sqrt{\chi_R/R^3}$。保持原全空间自由 FK 律、原临界点、全实格距；$D_R=3-\mathbb E X_{1/R}(\psi)^4$。对固定的有限组两两分离开球 $B_j$，$0\le f_j$ 为各球内非零的光滑紧支探针，记 $m_j(C)=b_R\sum_{x\in C} f_j(x/R)$；共同光滑包络 $h\ge f_j$ 给质量 $u_C$ 与 $Q=\sum_Cu_C^2$。常数可以依赖于球、探针及固定的 $\epsilon>0$。

## 四球中的固定格点

设组内有一个锚球 $B_0$ 和三个目标球。存在锚球中的一个小开球 $A$、常数 $\eta,c,C>0$，使得在所有充分大且 $D_R\ge\epsilon$ 的实尺度，对每个 $x/R\in A$，
$$
 c q_R\ \le\
 \mathbb P\big(m_j(C(x))\ge\eta\quad(0\le j\le3)\big)
 \ \le C q_R .
 \tag{1}
$$
$A$ 可围绕 $f_0>0$ 的任意预定位置选取。取从锚球到远球的固定距离，还给原根单臂下界 $\mathbb P(x\leftrightarrow\partial\Lambda_{cR}(x))\ge c'q_R$。同一簇在目标中有固定正质量是 (1) 比单臂更强的内容。

在每个 $f_j$ 的正开片中取闭包有余量的小球 $E_j$，在 $E_0$ 的一小片取 $A$。使 $f_j\ge a_j>0$ 在所有 $E_j$ 平移距离至多 $2\operatorname{diam}A$ 的区域上成立，锚球处直接取 $E_0=A$。[四球同簇定理 (1)](ranked-four-terminal.md)给一致正的概率，存在同一簇在这四个小球内各有至少 $\eta_0$ 的归一计数质量。于是
$$
 b_R\sum_{x'\in RA\cap\mathbb Z^3}
 \mathbb P\left(C(x')\text{ 在全部 }E_j\text{ 均有归一计数质量 }\ge\eta_0\right)\ge c_0.
$$
对任意 $x/R\in A$，将每个 $x'$ 平移到 $x$。平移后四个小球的质量仍被相应原 $f_j$ 从下控制，故左边至多是 $b_R|RA\cap\mathbb Z^3|$ 乘 (1) 中的概率，得其下界。另一方面，$\mathbb E m_j(C(x))=b_R\sum_y f_j(y/R)G(y-x)\le C b_R\chi_{CR}\le C' q_R$，再用 Markov。该估计可一致用于一切位于固定宏观盒内的根。

## 任意预定数目的球

设有 $m\ge4$ 个球，含锚球；取 $k=\lceil(m-1)/3\rceil$。在同一条件 $D_R\ge\epsilon$ 下，每个充分大尺度有同一个原临界 FK 簇在全部 $m$ 个球中均带固定正质量 $\eta$，且其全窗质量排序不超过 $J_R$，这一事件的概率至少为
$$
 c_m\,\frac{q_R^{\,k-1}}{1+(k-1)|\log q_R|},\qquad
 J_R\le C_m[1+(k-1)|\log q_R|].
 \tag{2}
$$
将目标按至多三个分组，每组使用同一锚球；不足三个时从其它组补齐。取共同的 $A$ 和最小正质量门槛。对固定根 $x$，各组在 $C(x)$ 上的正质量事件均随开边单调。FK 正关联与 (1) 使同时成功的概率至少 $c q_R^k$。在 $x/R\in A$ 上求和，得到所有成功簇在 $A$ 中的归一计数总质量 $Z$ 满足 $\mathbb E Z\ge c q_R^{k-1}$。在 $A$ 上令包络有固定正下界；成功簇皆 $u_C\ge\eta$，故 $Z\le C_\eta Q$。条件 Jensen 与完整自旋的 Wick 矩界给 $\mathbb E Q^n\le(2n-1)!!(\mathbb EQ)^n$，从而 $Q$ 有统一小正指数矩。取 $L=C[1+(k-1)|\log q_R|]$，$C$ 足够大时 $\mathbb E[Z;Q>L]\le(c/2)q_R^{k-1}$。在 $Q\le L$ 上，$Z\le C_\eta L$，每一成功簇之秩最多 $L/\eta^2$，得到 (2)。若只观察固定根，其簇在所有球均成功的概率至少 $c q_R^k$。对四球，(2) 与原定理均为不随格距衰减的下界；多于四球时 (2) 有显式幂损。

## 任意原簇的微球质量与维数

固定一个宏观紧立方体。对 $1\le r\le R$ 写 $t=r/R$、$v_R(t)=b_R^2r^3\chi_r\asymp t^3\chi_r/\chi_R$。存在 $c,C>0$，在每个原格距，以至少 $1-Ce^{-cz}$ 的概率，所有 $1\le r\le R$ 及该紧立方体内的所有半径 $r/R$ 球 $B$ 同时满足
$$
 \sup_C b_R\sum_{x\in C:\,x/R\in B}h(x/R)
 \ \le\ C\sqrt{v_R(t)}\,\sqrt{\,z+1+\log(R/r)\,},\qquad z\ge1 .
 \tag{3}
$$
对任一保护立方块（边长不超过 $Cr$），其窗方差 $\le C v_R(t)$。第 $2l$ 次单簇幂和包含在完整自旋偶矩中，故其均值至多 $(2l-1)!![C v_R(t)]^l$。Markov 取 $l$ 为大阈值平方的常数倍，得到最大块内簇质量超过 $L\sqrt{v_R(t)}$ 的概率至多 $C\exp(-cL^2)$。用 $O(t^{-3})$ 个扩大块覆盖所有这样的球，再在二进半径上求和。一般半径用相邻二进上档的保护盒与 $\chi_{2r}\le C\chi_r$ 比较。这也适用于原归一计数质量，取在所需紧集上等于一的 $h$ 即可。

例如在上述四球下界事件上，取充分大固定 $z$，仍有固定正概率使同一头部簇在每个目标球内同时满足以下所有微尺度计数：距探针支撑边界留出余量后，在 $r/R$ 足够小时，至少
$$
 c_\eta\,[v_R(t)(1+\log(1/t))]^{-1/2}
$$
个互相分离、半径 $O(t)$ 的小球各带该簇至少 $c_\eta t^3$ 的归一质量。确实，先用不交微格盒切分球内的探针质量；低于 $c_\eta t^3$ 的部分总和不到 $\eta/2$。对其余格盒用 (3) 数数，再以有限种网格颜色选取相互分离的扩大球。小球的位置可随样本选择。

在一条联合切线上，若对于全部小二次幂 $t$ 有 $\limsup_{j\to\infty}\chi_{\lfloor t R_j\rfloor}/\chi_{R_j}\le C t^d$，则几乎处处每一枚正质量原簇的极限测度 $\mu_i$ 局部同时满足
$$
 \sup_x\mu_i(B(x,t))\le C(\omega)\,t^{(3+d)/2}\sqrt{\log(1/t)}
 \quad(t\downarrow0).
 \tag{4}
$$
$x$ 取任意固定紧集。固定二进 $t$ 用增大一档的保护块和 Portmanteau 传递概率上界：测试开球质量超过指定阈值是开事件，对前任意有限个排序坐标同时成立，再对秩取并。选择阈值含足够大倍数的 $\sqrt{\log(1/t)}$ 使坏事件在 $t$ 上可求和，从而几乎处处最终 (4) 对全部秩和中心同时成立。去掉在紧集有正下界的包络即可换回未加权簇测度。覆盖估计表明对**每个** Hausdorff 维数小于 $(3+d)/2$ 的集合，所有这些 $\mu_i$ 均赋零质量，包括依赖原簇记录选择的随机集合。无附加条件时可取 $d=0$。若只有 $\chi_{\lfloor t R_j\rfloor}/\chi_{R_j}\le t^{d+o(1)}$ 的依次极限估计，对任意 $d'<d$ 用 (4) 仍给相同维数门槛。该结论是维数下界。

## 两份原 FK 样本的实际交点

取独立的两份临界配置，指定一个共同锚球，另为每个副本各指定三个目标球。可令两组目标彼此不同；允许两套探针分别选取。在 $D_R\ge\epsilon$ 的充分大尺度取以上共同的 $A,\eta$。各副本的 $V_i$ 为所有在其四球均有质量 $\ge\eta$ 的簇之顶点并，记 $I_R=|RA\cap V_1\cap V_2|$。设 $B_L=\sum_{|z|_\infty\le L}G(z)^2$。则
$$
 \mathbb E I_R\asymp\chi_R,\qquad
 \mathbb P(I_R\ge c\chi_R)
 \ge \frac{c}{1+R^3B_{CR}/\chi_R^2}.
 \tag{5}
$$
对于单份样本和 $x,y\in RA$，$x,y$ 落在同一好簇的概率至多 $G(x-y)$。若属相异好簇，按 $C(x)$ 条件化；[完整簇给定后的自由余域律](palm-deletion.md)表明，给定的另一根 $y$ 在其簇上达到一个目标质量门槛的条件概率至多原全空间 $Cq_R$，由自由单调性及 (1) 的上界证明。两根同属 $V_i$ 的概率因此至多 $G(x-y)+C q_R^2$。不同副本相互独立，由 (1) 的逐点双侧界得 $\mathbb E I_R\asymp R^3q_R^2$；刚得的两点界给 $\mathbb E I_R^2\le C(R^3 B_{CR}+\chi_R^2)$，Paley–Zygmund 即得 (5)。

若 $R^3B_{CR}/\chi_R^2$ 有界，(5) 的概率有一致正下界，再限制两份 $Q$ 均不超过足够大常数，仍有一致正概率。此时好簇的数目各有固定界。因此存在两枚各自排名有界、各自同时在指定四个球带固定正质量的原簇，它们在共同锚球内共占至少 $c'\chi_R$ 个相同格点。此处是两个独立副本的格点交集。泡图有界的一个充分条件是本尺度及其以下二进层上有 $\chi_s/\chi_R\le C(s/R)^d$，$d>3/2$。由[格点 MMS 估计](one-arm.md) $G(z)\le C\chi_{C|z|}/|z|^3$，泡图壳和受 $C\chi_R^2R^{-3}\sum_{l\ge0}2^{-l(2d-3)}$ 控制。磁化率的相应严格纪录给这样的下尺度控制；应用交点结论时还须有 $D_R\ge\epsilon$。

也可在两份原样本分别观察 $R\le S$，令两组四球各自按其观察尺度放大、共用以原点为中心的锚球和锚正片，假设两尺度均有 $D\ge\epsilon$。固定根结论在较小的 $RA$ 上同时适用，得到
$$
 \mathbb E|RA\cap V_R\cap V_S|\asymp R^3q_R q_S,\qquad
 \mathbb P(|RA\cap V_R\cap V_S|\ge c R^3q_Rq_S)
 \ge c\,\frac{\chi_R^2}{R^3B_{CR}}\frac{q_S^2}{q_R^2}.
 \tag{6}
$$
分母只从 $RA$ 内两个根的距离求和。滑动红外给 $q_S^2/q_R^2\le C R/S$；$R^3 B_{CR}\ge c\chi_R^2$ 来自 Cauchy–Schwarz。这两式使 (5) 的二阶矩证明可原样采用 $C R^3 B_{CR}$ 的上界。副本间大量相交的下界没有把两个样本中的连通路径实现为未扰动的单份原簇；单份原律的多球结论为 (1)–(2)。

## 用好簇的局部质量改进交点下界

同尺度的 (5) 可将二阶矩分母改为只需下尺度增长指数大于一的量。写 $h_t=\chi_{\max(1,\lfloor tR\rfloor)}/\chi_R$，令 $t$ 从固定常数到 $1/R$ 取二进壳层，末层包括重合格点。则
$$
 \frac{\mathbb E I_R^2}{\chi_R^2}
 \le C\left[1+\sum_t(h_t/t)^{3/2}\right].
 \tag{7}
$$
故若在所有实际子尺度 $1/R\le t\le1$ 有 $h_t\le C t^d$、$d>1$，就有一致正的概率出现 (5) 后面所述共占 $c'\chi_R$ 个实际格点的一对四球头簇。

确实，对单个副本及锚区内一保护盒 $B^*$，边长 $O(tR)$，以 $a_{CB}=b_R|C\cap B^*|$ 记其归一质量，另选紧支包络在锚区上为一并覆盖目标权。由[任意两正源的混合单簇界 (1)](fk-response-law.md)，
$$
 \mathbb E\sum_{C\ {\rm 好}}a_{CB}^2
 \le C_\eta\mathbb E\sum_Cu_C^2a_{CB}^2
 \le C_\eta\sqrt{t^3h_t}\,K_{Bh}
 \le C_\eta t^3\sqrt{t^3h_t}.
$$
最后一步用每个锚点对整窗的势至多 $Cb_R\chi_{CR}$。异簇好点对概率至多 $Cq_R^2$，所以它们在单盒内的归一双点质量均值至多 $Ct^6$。用 $O(t^{-3})$ 个保护盒覆盖锚内全部距离至多 $tR$ 的点对，得单副本归一近对总均值至多 $C(t^3+\sqrt{t^3h_t})$。另一个独立副本在距离约 $tR$ 的壳内，逐对概率由 MMS 及异簇项控制为 $Cq_R^2(1+t^{-3}h_t)$，用 $\chi_{CtR}\le C'\chi_{tR}$ 吸收固定倍数。最后一格用 $G(0)=1$，仍有同样界。两者相乘，因 $q_R^2b_R^{-2}\asymp\chi_R^2$，所有壳的贡献至多
$$
 C\sum_t (t^3+\sqrt{t^3h_t})(1+t^{-3}h_t)
 \le C\left[1+\sum_t(h_t/t)^{3/2}\right].
$$
这里 $h_t=t(h_t/t)\le t+(h_t/t)^{3/2}$，其余非奇异项为可求和几何级数。Paley–Zygmund 与 (5) 中的有限好簇选择完成证明。特别地，任何下尺度指数纪录 $d>1$ 都满足这项泡图替代条件；四球的前提 $D_R\ge\epsilon$ 仍须检查。

## 独立极限簇质量支撑的相交维数

设同一联合几何子列处处 $D_R\ge\epsilon$，仅假定对**每个固定**小二进 $t$ 有 $\limsup_{R\to\infty}h_t\le C t^d$，其中 $1<d\le2$。取两个独立的原极限几何样本，各用上面的四球；则有正概率存在一对各自给指定四球正质量的排序头簇，二者的**质量测度支撑**在共同锚区的交集满足
$$
 \dim_{\rm H}\big(\operatorname{supp}\mu_i^{(1)}
         \cap\operatorname{supp}\mu_l^{(2)}\cap A\big)
 \ \ge\ \tfrac32(d-1).
 \tag{8}
$$
在这个结论中先取原格距极限，允许低于任何固定宏观占比的实际格点泡图额外增大。证明用重叠质量的正则化，单靠格点交点数不足以传递质量支撑。

取 $\vartheta$ 为锚区 $A$ 内的光滑紧支非负函数，在更小开球上等于一。对每份样本，提取好簇并集顶点测度 $\lambda_R=b_R\sum_{x\in V}\vartheta(x/R)\delta_{x/R}$ 的极限 $\lambda$，连同好簇标记一起提取。好簇数至多 $Q/\eta^2$，均带至少 $\eta$ 的目标质量，故 $\lambda$ 支撑在有限个极限好簇质量支撑的并上。由 (1)，其平均测度在 $\vartheta=1$ 的开片上有介于正常数间的密度。以下取独立的两个极限 $\lambda_1,\lambda_2$。记 $a=(3+d)/2$。前节的单盒和近对估计在先取格距极限后给
$$
 \mathbb E\lambda(B(x,t))^2\le Ct^{3+a},\qquad
 \mathbb E\iint_{|x-y|\le t}d\lambda(x)d\lambda(y)\le C t^a .
$$
各常数在所用的紧锚区上一致。另有二阶矩测度密度上界 $C(1+|x-y|^{d-3})$：离对角逐二进壳传递格点逐对界 $G(x-y)+Cq_R^2$，再用刚得的近对估计去掉对角。这里两次采样均来自同一份 $\lambda$。

取非负光滑单位质量近似恒等核 $\rho_e$，支撑在半径 $e$ 的球内。在 $\vartheta=1$ 开片中另取非零 $0\le w\in C_c^\infty$，令
$$
 dL_e(x)=w(x)\,(\lambda_1*\rho_e)(x)(\lambda_2*\rho_e)(x)\,dx .
$$
独立性给 $\mathbb E L_e(1)\ge c>0$。对任意 $0\le s<s_*:=a+d-3$，有
$$
 \sup_{e\downarrow0}\mathbb E\iint |x-y|^{-s}\,dL_e(x)dL_e(y)<\infty .
$$
在距约 $t\ge4e$ 的壳内，一副本卷积后双点密度至多 $Ct^{d-3}$；另一副本在此壳积分至多 $Ct^a$，因为原两点距至多 $Ct$。二者独立，乘以 $Ct^{-s}$ 再求和收敛。在距 $\le4e$ 处，每个副本的卷积双点密度至多 $C e^{-6}\mathbb E\lambda(B(x,6e))^2\le C e^{a-3}$。积分 $|x-y|^{-s}$ 后此部分为 $O(e^{2a-3-s})$，此处 $2a-3=d>s_*$。$s=0$ 正是总质量的二阶矩控制。

由 Paley–Zygmund，每个充分小 $e$ 有统一概率 $p>0$ 使 $L_e(1)\ge c'$。取 $s_n\uparrow s_*$、$0<s_n<s_*$，为第 $n$ 项选能量门槛 $K_n$ 使其超限概率对所有小 $e$ 至多 $2^{-n-2}p$。因此以概率至少 $p/2$，沿某个 $e\downarrow0$ 子列质量下界和全部能量上界同时成立（对确定 $e_j\downarrow0$ 取事件上极限）。同一紧支集和第一项能量给上界，可再取非零弱极限 $L$。它支撑在 $\operatorname{supp}\lambda_1\cap\operatorname{supp}\lambda_2\cap\operatorname{supp}w$，因任一副本支撑之外的紧集最终无卷积质量。能量下半连续使 $L$ 对每个 $s_n$ 能量有限，故支撑维数至少 $s_*$。两份 $\lambda$ 各由有限个好簇质量支撑覆盖，有限并的维数取最大，得到 (8)。还可将两份几何的 $Q$ 限于充分大的常数而保持正概率，所选两秩即有共同确定上界。
