# 同一双副本的多根磁报告与三角余量

2026-12-01，作者推导。取有限自由铁磁 Ising 图，正磁源 $Y=\sum_i a_i\sigma_i$ 满足 $E Y^2=1$。写 $F_i=E(\sigma_i Y)>0$，$\pi_i=a_iF_i$，$d=3-EY^4$，$\theta_{ij}=\operatorname{Cov}(Y^2,\sigma_i\sigma_j)/(2F_iF_j)$，$\delta_{ij}=1-\theta_{ij}$。同一份真实 Ising 双副本的两色 FK 图可以给任意多枚磁腿发出带原站标号的随机报告。两色各有平均 $\lambda$ 枚报告时，全部报告与两套独立环境的总变差至多为 $\lambda^2d$。另外，三根度量的每项三角余量都有原双电流与删域磁方差的定量下盖，可以在一条格路的许多物理尺度上相加。

## 两色共用的全部磁报告

抽两个独立的原自旋，令 $S$ 为两本相同的站集。在 $S$ 及其补集分别抽一张自由边界、耦合 $2J$ 的 FK 图，记颜色为 $+,-$。两图给定 $S$ 后独立。以 $A^s_{ix}$ 记 $i,x$ 同在颜色 $s$ 的一个簇内，重复端点要求该站确属这种颜色。已知 $\Pr(A^s_{ix})=G_{ix}/2$，且 $8\operatorname{Cov}(\mathbf1_{A^+_{ix}},\mathbf1_{A^-_{jy}})=U_4(i,x,j,y)$。[共同稿式 (25)–(27)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit/work/fk-fourth-defect.md#a-rotated-replica-connection-criterion) · [van Engelenburg–Heeney–Lis，命题 6](https://arxiv.org/html/2609.01362v1#S3.SS4)

对任意两个确定根分布 $\nu,\upsilon$，在各色各自的图中给每对物理站产生磁权

$$
 M^+_{ix}=\frac{2\nu_i a_x}{F_i}\mathbf1_{A^+_{ix}},\qquad
 M^-_{jy}=\frac{2\upsilon_j a_y}{F_j}\mathbf1_{A^-_{jy}}.
$$

总权 $L^+=\sum M^+_{ix}$、$L^-=\sum M^-_{jy}$ 的均值都是一。跨色协方差正好是

$$
 -\operatorname{Cov}(L^+,L^-)=\sum_{ij}\nu_i\upsilon_j\delta_{ij}=:D(\nu,\upsilon).
                                                                         \tag{1}
$$

在这些**同一环境**的磁腿上分别开速率 $\lambda_+M^+_{ix}$、$\lambda_-M^-_{jy}$ 的独立 Poisson 钟，观察一个单位时段。可记下所有响声时刻、颜色及两枚物理端点。也可预先开不含连通指标的独立提议钟，记录每次提议的成败。令 $P$ 为两色完整报告律，以 $P^+,P^-$ 记各自边缘，则

$$
 \|P-P^+\otimes P^-\|_{\rm TV}
      \le 2\lambda_+\lambda_- D(\nu,\upsilon).
                                                                         \tag{2}
$$

证明。逐站暴露 $S$ 的成员资格，记已露部分为 $\mathcal F_v$。$S$ 的权正比于 $Z_S(2J)Z_{S^c}(2J)$，满足 FKG 格条件。确实，零场 GKS 给 $\log Z$ 对各边耦合的一阶导数、二阶混合导数均非负；将边 $e$ 置为 $2J_e\mathbf1_{e\subset S}$ 即得诱导子图的对数超模性，补集一项同理。任意固定已露部分保持格条件。当下一站取正或负时，剩余的正域可按包含关系单调耦合；给域后各色自由 FK 图也随自身域增加而随机增加。因此在同一批提议钟下，正域较大的一侧可同时保留原来全部成功的正色报告，并减少负色报告。

固定已露资料，令 $p$ 为下一站进入正域的条件概率。记 $A\ge0$ 为其取正与取负时 $E(L^+\mid\text{已露及本站})$ 之差，$B\ge0$ 为负色相反次序的均值差。按上述单调耦合，两种正色完整报告有任何差异的概率至多为其新增成功数的期望 $\lambda_+ A$；负色的界为 $\lambda_- B$。设 $K_v^\pm$ 是各色报告给定 $\mathcal F_v$ 的条件分布。两个条件分布鞅的张量乘积在这一步的均值增量，是 $p(1-p)$ 乘以各色两个可能条件分布之差的张量积。其总变差距离至多 $2p(1-p)\lambda_+\lambda_- A B$。在全域暴露后，条件联合报告律恰为 $K^+\otimes K^-$；开始时是两边缘的乘积。沿揭示次序求和，再对 $E(L^+\mid\mathcal F_v),E(L^-\mid\mathcal F_v)$ 作同一标量乘积计算，得 $\sum_vE[p(1-p)AB]=-\operatorname{Cov}(L^+,L^-)$，因为两色总权也给定全域独立。这证明 (2)。

取两边根分布都为原磁端 $\pi$，则 $D(\pi,\pi)=d/2$。沿任意 $d_R\to0$ 的记录，即使两个颜色各平均发出增长到 $\lambda_R=o(d_R^{-1/2})$ 的报告，保留每枚磁腿的两个原始格点、所有报告时刻及提议成败，联合律仍在总变差内趋于独立。这个比较不条件于预定数目的成功，且亮起的一条腿所经过的真实空间路径并非报告内容。

若一个可从报告判定的事件 $\mathcal B$ 强迫两组成功端点的任何连线共用某个顶点，在同一真实环境中它的概率为零。所以

$$
 d_R\ge\frac{(P^+\otimes P^-)(\mathcal B)}{\lambda_+\lambda_-}
 \qquad(\nu=\upsilon=\pi).                                             \tag{3}
$$

例如一枚正色成功磁腿由 $v$ 通向 $v$ 的闭邻域外，负色成功报告的端点覆盖 $v$ 的所有原邻站，便满足该条件。它不要求两色出现同一枚报告端点。也可用任何给定的顶点割代替邻站。对固定开钟强度，若相应独立仪器的判据在某串尺度具有正概率下界，(3) 即给原题的非高斯子列。三维齐次临界中尚待建立这个几何概率下界。给定任意多个预定的仪器，可以汇总所有提议权和保留仪器标签，(1)–(2) 的右边按它们的各对磁权展开。

## 亏损按实际重叠站逐项相加

已有全源的标量揭示预算与其头两站的费用。这里在同一揭示次序，把 (2) 证明中的条件增量分别对每个根写为 $A_i(v;\eta), B_i(v;\eta)$，其中 $\eta$ 是揭示 $v$ 以前的重叠标号历史，使用 $L_i^\pm=2\sum_x a_x\mathbf1_{A^\pm_{ix}}/F_i$。各根的条件概率 $p_v$ 都来自同一份原双副本律。互换两色给 $B_i(v;\eta)=A_i(v;-\eta)$。因此对所有根同时有精确的正分解。[原两次揭示、条件平方与逐点创新预算](overlap-reveal.md)

$$
 \delta_{ij}=\sum_v E\big[p_v(1-p_v) A_i(v;\eta)A_j(v;-\eta)\big],
 \qquad
 \frac d2=\sum_v E\big[p_v(1-p_v) A_\pi(v;\eta)A_\pi(v;-\eta)\big], \tag{3a}
$$

其中 $A_\pi=\sum_i\pi_iA_i$。给 $(v,\eta)$ 的原历史权乘以上述第二式中的非负被积函数，再除以 $d/2$，得到一枚共同的物理标记站。给定这枚站和历史，分别按 $\pi_iA_i(v;\pm\eta)$ 除以其总和，在正、负两边各自独立抽任意多枚根。每一对跨色根的联合律恰为 $2\pi_i\pi_j\delta_{ij}/d$。分母为零的历史没有抽样质量。若只留某个预定的原几何窗、某个由确定 $\theta$ 定出的球、某一批揭示阶段，或多个互不交叠的这类部分，(3a) 的对应正和直接给同一个 $d/2$ 作下界。

部分正和可完全由原自旋矩测得。取前缀站集 $U$、重叠位 $O_v=\sigma_v\sigma'_v$，令 $L^\pm=L^\pm_\pi$。累积到此的正和为

$$
 B(U)=-\operatorname{Cov}\big(E[L^+\mid O_U],E[L^-\mid O_U]\big),
 \qquad 0\le B(U)\le B(W)\le d/2\quad(U\subseteq W).                \tag{3b}
$$

因此 $B(U)$ 与 $U$ 内部的揭示次序无关。对 $H\subseteq U$ 置 $O_H=\prod_{v\in H}O_v$、$G_H=E\sigma_H$。$L^\pm$ 给重叠后的条件均值，等于 $(Y\pm Y')^2/2$ 给同一重叠后的条件均值。由两份自旋独立，奇数 $H$ 有 $E[L^+O_H]=(E[Y\sigma_H])^2$，偶数 $H$ 有 $\operatorname{Cov}(L^+,O_H)=G_H\operatorname{Cov}(Y^2,\sigma_H)$。在负色端奇数项变号，偶数项相同。以奇数重叠字符、非空偶数中心重叠字符为两组，各自 Gram 矩阵为 $K_o,K_e$，同色磁权对应的上述协方差列为 $v_o,v_e$。两组正交且与常数一起张成全部 $O_U$ 函数，所以

$$
 B(U)=v_o^{\mathsf T} K_o^{-1}v_o-v_e^{\mathsf T}K_e^{-1}v_e .       \tag{3c}
$$

有限耦合给重叠全支撑，从而非空组的矩阵可逆。单站 $B(\{v\})=F_v^4$。对两个站写 $g=G_{vw}$，所得第二站的单独费用为

$$
 B(\{v,w\})-B(\{v\})
    =\frac{(F_w^2-g^2F_v^2)^2-g^2 C_{vw}^2}{1-g^4}\ge0 .           \tag{3d}
$$

三站时奇数块只含三个单站及它们的三站乘积，偶数块只含三对。故在原坐标上测到 $Y$ 的二阶腿、$E(Y\sigma_i\sigma_j\sigma_k)$、$C_{ij}$ 和各对二点即足够算出该三站的全部累积费用。沿任何增长的格窗只须在每步增加新揭示的字符，新增的奇数解释方差总是足以支付新增的偶数解释方差。这一单调性依赖两色的真实条件域序。

## 三角余量中的实际磁方差损失

每个真实磁端本身带有一个热度量。对 $Y_a=\sum a_z\sigma_z$ 以及任意另一组非负系数 $c$，写 $F_i(a)=E(Y_a\sigma_i)$、$K_{ij}(a,c)=\operatorname{Cov}(Y_aY_c,\sigma_i\sigma_j)$。让两个幽灵各以 $ta_z,tc_z$ 接至真实格。三根切换 (B) 的三次项给

$$
 H_{a;c}:=F_j(a)K_{ik}(a,c)+F_i(a)K_{jk}(a,c)-F_k(a)K_{ij}(a,c)\ge0 .  \tag{3e}
$$

确实给原自旋后幽灵均值分别为 $\tanh(tY_a),\tanh(tY_c)$，物理边际的附加权正比于两个 $\cosh$ 之积。特别地 $K_{ij}(a,c)/(2F_i(a)F_j(a))$ 对每个固定 $c\ge0$ 都满足普通三角，而 $c$ 可以只在某一枚真实站 $z$ 非零。用回原 $Y=Y_a$ 和 $F_i$，置

$$
 \Theta_{ij}(z)=\frac{a_z\operatorname{Cov}(Y\sigma_z,\sigma_i\sigma_j)}{2F_i F_j},\quad
 P_i(z)=\frac{a_zG_{iz}}{F_i},\quad
 \Pi_{ij}(z)=\frac{-a_z U_4(Y,\sigma_z,\sigma_i,\sigma_j)}{2F_iF_j} .
$$

三个量逐项非负，$\sum_z\Theta_{ij}=\theta_{ij}$，$\sum_z P_i=1$，$\sum_z\Pi_{ij}=\delta_{ij}$，且 $\Theta_{ij}=(P_i+P_j)/2-\Pi_{ij}$。故对任何旁观根 $w$、原磁端 $z$ 或磁窗 $B$，

$$
 |\Theta_{uw}(z)-\Theta_{vw}(z)|\le\Theta_{uv}(z),\qquad
 \Pi_{ik}(B)+\Pi_{kj}(B)\le P_k(B)+\Pi_{ij}(B).                      \tag{3f}
$$

特别是沿一条原键移动一枚热根，整份保留物理磁端标号的热测度，其未经除二的 $\ell^1$ 变化至多为该键 $\theta$。沿格路可以按原磁端逐项望远镜。即使 $a_z=0$，(3e) 对加在该站的一枚额外正测试源仍成立。

固定三个不同的热根 $i,j,k$。取一份以 $i,j$ 为源的电流，另独立从 $k$ 出发抽一枚原磁端 $r$，概率为 $a_r G_{kr}/F_k$，再取一份 $k,r$ 源电流。令 $W$ 是两流并图中 $i$ 的整个连通分量，必含 $j$。在删去 $W$ 的原诱导子图上保留其余磁源，记磁方差为 $V_{G\setminus W}=\sum_{u,v\notin W}a_u a_v G^{G\setminus W}_{uv}$。则三角余量满足

$$
 T(i,k,j):=\theta_{ik}+\theta_{kj}-\theta_{ij}
 \ge\frac{G_{ij}}{F_iF_j}
       E^{ij,\,k\to Y}\!\left[\mathbf1_{k\notin W}(1-V_{G\setminus W})\right]
 \ge\frac{G_{ij}}{F_iF_j}E^{ij,\,k\to Y}\!\left[\mathbf1_{k\notin W}\pi(W)\right].  \tag{4}
$$

证明。在原图外给两个自由幽灵 $x,y$ 分别以 $ta_v$ 连到每个源站。使用三根切换式 (C) 的第二个非负项。固定第一份 $\{i,j,k,x\}$ 源流后，只有它使 $x,k$ 和 $i,j$ 分居两分量时，第二份流改变接通概率才有贡献。抽第二份空源流并看 $i$ 的全部并图分量 $W_t$。由 (D)，与带 $xy$ 源的第二份流相比，其对未接通概率之差的准确权为

$$
 \mathbf1_{x\notin W_t}\left(1-\frac{G_{xy}^{G_t\setminus W_t}}{G_{xy}^{G_t}}\right),
$$

当 $y\in W_t$ 时分子取零。乘 $2G^{G_t}_{xy}$ 和第一流的四点归一后就是所用正项。固定有限图令 $t\downarrow0$，$G^{G_t}_{xy}=t^2+O(t^4)$。四源流的最低次项只有一条 $x$ 到原站 $r$ 的边，权 $t a_r$；$y$ 在并图中孤立，删去 $W_t$ 后的两幽灵二点为 $t^2 V_{G\setminus W}+O(t^4)$。这些取极限对有限图的全部删集统一。余下物理电流是一份 $i,j,k,r$ 源流和一份空源流，保留 $i,j$ 与 $k,r$ 分居不同分量的事件。切换到 $ij$ 与 $kr$ 源不改并图和 $W$，故二阶分布权乘子为 $G_{ij}G_{kr}$。除以 $2t^3F_iF_jF_k$ 即得 (4) 第一式，(C) 的另一项保持非负。若 $r$ 与热根重叠，按标号奇偶读流源，分量连通要求照旧。最后 $G^{G\setminus W}_{uv}\le G^G_{uv}$，故 $1-V_{G\setminus W}\ge\sum_{u\in W,v}a_u a_vG_{uv}=\pi(W)$。[三根切换及目标分量的删域比 (A)–(D)](rotor-three-root-response.md)

式 (4) 在每个原空间尺度均可相加。对一条有限简单格路，任选把端点弦逐次劈成左右子弦的二叉区间树，直到每个叶都是一条原键。记一个内节点的两端、中点为 $i_B,j_B,k_B$，相应的 (4) 首个下盖为 $b_B$，则逐项望远镜给

$$
 \sum_{e\in\gamma}\theta_e-\theta_{\rm 首,末}\ge\sum_{B\text{ 为内节点}} b_B.   \tag{5}
$$

例如严格记录上原正平台逐真键有 $\theta_e\le C D_R[1+\log(1/D_R)]^2$。故任意该平台中的长度 $m$ 原格路，若 $m^{-1}\sum_B b_B$ 在某串尺度上有统一正下界，就给题面固定探针的 Binder 正子列。每个 $b_B$ 使用原弦电流、独立的中点磁臂和实际删域磁方差，可以分别测量再相加。对同一弦的多个中点实验还可共用同一份 $ij$ 源流。令其自身的 $i$ 分量为 $K$，将每项 $1-V_{G\setminus W}$ 换成共同的较小数 $1-V_{G\setminus K}$ 仍有下界，其余中点磁臂可给定该流相互独立。[原逐键温导上盖](fusion-descent.md)

两份正项都能展开为六个原物理标号，从而对磁源进一步极化。令 $M_{ijkruv}=E(\sigma_i\sigma_j\sigma_k\sigma_r\sigma_u\sigma_v)$；在以这六个标号按奇偶取源及一份空源流的并图中，记 $P_4$ 为 $i,j,u,v$ 在同一分量、$k,r$ 在另一分量的概率；$P_{222}$ 为分属三分量的两种配对 $iu|jv|kr$、$iv|ju|kr$ 的总概率。这里有三分量指所列标号的分量，允许其余未标记分量存在。对任意删集写

$$
 L_{a,c}(W)=\sum_{u,v}a_uc_v
   [G_{uv}-\mathbf1_{u,v\notin W}G^{G\setminus W}_{uv}].
$$

在 (3e) 的定义下有精确公式

$$
 H_{a;c}=\sum_{r,u,v}c_r a_u a_v M_{ijkruv}(2P_4+P_{222})
 +2G_{ij}\sum_r a_r G_{kr}\,E^{ij,kr}
         [\mathbf1_{k\notin W} L_{a,c}(W)].                            \tag{5a}
$$

为核对系数，(C) 第一正项的 $L$ 在其非零事件上等于二。三次项要求有源幽灵 $y$ 的一根线通到 $r$；另一幽灵 $x$ 在两份流中均为空源，最低只可能有两根线，必须同属某一份流。去除 $x$ 后这两根线的端点记为 $u,v$，按有序标号带系数 $a_ua_v/2$，也覆盖同一边流强为二。当两线在四源流中时，物理模型为六源流与空源流。若 $u,v$ 在其并图内已互通，$x$ 看见 $i,j$ 而避开 $y$ 的事件恰是 $P_4$。若 $u,v$ 在两处分量，重新接入 $x$ 将它们合并，因每个物理分量的六源标号数为偶数，所需事件恰是 $P_{222}$。当两线在第二份流中时，该份原流以 $u,v$ 为源，本身已将二者连接。将它们切换回第一份流，恰再出一份 $P_4$。第二正项与 (4) 的推导相同，分别以 $a_r$ 抽 $x$ 的物理端，以 $L_{a,c}$ 替代删域方差损失，得到 (5a)。

由 (5a)，固定第三个物理磁端后，$H_{a;c}$ 作为 $a$ 的二次式，每一个单项式的系数非负。允许两批不同的原正磁源 $a,b$ 后，$H_{a+b;c}-H_{a;c}-H_{b;c}\ge0$。这给两枚磁端**分别**放在两个不交热窗时的根三角余量，$c$ 的端点还可独立放在第三窗。六标号的当前分拆及原图删域均保持其非负权。

若将同色的两枚磁端也固定到互相指定的角色，存在严格的割锥障碍。取三个不同的原站 $i,j,k$，规定归一腿总去 $k$，热插入的两个磁端分别为 $i,j$。记 $K^{ij}_{ab}=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_a\sigma_b)$。这组热距 $K^{ij}_{ab}/(2G_{ak}G_{bk})$ 在三个原站的定向三角余量，乘回 $2G_{ik}G_{jk}$ 后恰为

$$
 G_{jk}K^{ij}_{ik}+G_{ik}K^{ij}_{jk}-K^{ij}_{ij}
   = G_{ij}^2+G_{ik}^2+G_{jk}^2-2G_{ij}G_{ik}G_{jk}-1
   =-\det[G_{ab}]_{a,b\in\{i,j,k\}}<0.                               \tag{5b}
$$

严格性来自三个原自旋的联合律对全部八种赋值有正概率，因此它们在零场 $L^2$ 中线性独立。三维无限临界 Gibbs 态也由局部有限能量保留这项严格性。所有割距离的非负组合满足三角，所以这个再细分后的核不容许任何非负割表示。独立的归一标号以及两枚磁端的角色对称化在 (3e)、(5a) 中都有实际作用。(5b) 没有给未细分的原 $\theta$ 一个割锥反例。

混合两源的几何平均归一也有严格反例。取 $Y_a=\sigma_x,Y_c=\sigma_y$，令 $g=G_{xy}$，并用 $f_v=(G_{vx}G_{vy})^{1/2}$ 归一热核 $d^*_{uv}=K^{xy}_{uv}/(2f_u f_v)$。在原格取关于 $k$ 镜像的不同端点 $x,y$，故 $G_{kx}=G_{ky}>0$。重复端点的原四矩直接给

$$
 d^*_{xy}=\frac{1-g^2}{2g},\qquad
 d^*_{xk}=d^*_{ky}=\frac{1-g}{2\sqrt g},\qquad
 \frac{d^*_{xy}}{d^*_{xk}+d^*_{ky}}=\frac{1+g}{2\sqrt g}>1 .          \tag{5bb}
$$

在三维临界把两个镜像物理端点送远，原红外界使 $g\to0$，违反三角的倍率发散。这一结论针对几何平均归一的真实热导；它含有两种磁腿的相对强度项，在文献的混合源 Gram 公式中有显式表达。[混合磁臂和归一几何项 (2)](dynamic-wick-square.md)

## 原格两步的严格收缩和复跨

在三维临界原格的固定正体平台上，让 $i,k,j$ 依次走两个不回头的最近邻步，允许直行和转弯。对所有足够大的 $R$，存在与 $R$、位置、磁端窗口 $B$ 无关的 $c>0$，使

$$
 \Theta_{ij}(B)\le(1-c)[\Theta_{ik}(B)+\Theta_{kj}(B)],\qquad
 \theta_{ij}\le(1-c)(\theta_{ik}+\theta_{kj}).                        \tag{5c}
$$

证明。选从 $i$ 到 $j$ 且不经 $k$ 的一条固定长原格路径 $P$，以下也用 $P$ 记其顶点集。直行时可向另一坐标轴平移中间两步，再走回；转弯时用同一方格的另一个角点。两种形状都可放在一个固定边长的小立方内部，使立方外表面及 $k$ 在删去 $P$ 后仍全部连通，余下内部站也与这条外表面相通。对每个 $r\notin P$ 有

$$
 G_{kr}^{G\setminus P}\ge c_0 G_{kr}.                                \tag{5d}
$$

确实在原自由 FK 中给小立方的外部边条件，令触 $P$ 的边全闭、立方内其余边全开。有限能量给这一指定局部状态统一正的条件概率。任何可行的 $k\leftrightarrow r$ 都在这次修改后保留；若 $r$ 在立方外，可将每次穿过内部的部分换成同一条已接通的边界。单独以触 $P$ 的所有边全闭为条件，外部 FK 律正是删 $P$ 后的自由 FK 律，故得 (5d)。

在 (5a) 的第二个正项中，对 $ij$ 源流规定 $P$ 的各条路径边流强为一，禁用其余所有触 $P$ 的边；在 $kr$ 源流中也禁用所有触 $P$ 的边。这时 $W=P$ 且 $k\notin W$。在所乘 $G_{ij}G_{kr}$ 的非归一权内，这次限制的精确值为 $\big(\prod_{e\in P_{\rm 边}} J_e\big)(Z_{G\setminus P}^\varnothing/Z_G^\varnothing)^2G_{kr}^{G\setminus P}$。分子分母均为真空流配分和。只改固定数目的边给配分商统一正下盖，(5d) 给最后一个二点的下盖。这里 $r\in P$ 的项可舍去。在正平台 $F_k\asymp\sqrt{\chi_R/R^3}$，源系数至多 $C/\sqrt{R^3\chi_R}$，故舍去的 $k$ 磁端份额至多 $C_P/\chi_R=o(1)$。于是 (3e) 的余量至少为 $c_1 F_k(a)L_{a,c'}(P)$，其中 $c'$ 是任意非负的第二份磁源，常数与它无关。

任取触 $P$ 的原键 $e$，先只删这一键后再删 $P$，GKS 保证混合二点磁化只下降。只删一键造成的 $E(Y_aY_{c'})$ 的下降准确为 $\tanh J_e\,K_e(a,c')/[1-\tanh J_e G_e]$，由原测度乘 $1-\tanh J_e\,\sigma_e$ 得到。取 $e=ik,kj$ 中下降较大的一个，得到 $L_{a,c'}(P)\ge c_2[K_{ik}(a,c')+K_{kj}(a,c')]$。相邻站的 $F$ 比由 $F_v\ge G_{vw}F_w$ 及 $G_{vw}\ge\tanh\beta_c$ 双侧控制。因此除以 $2F_iF_jF_k$ 得 (5c)，取 $c'_z=a_z\mathbf1_{z\in B}$ 即为指定磁窗。先在模型的无限自由态使用平台估计，再对每个固定 $R$ 穷竭充分大的有限自由盒，可保住同一结论的固定比例；所有小立方都置于外盒内部。[原平台磁腿与逐距下界](rotor-three-root-response.md)

若有一个公共随机分拆使跨块概率等于未细分的原 $\theta$，记 $E_-,E_+$ 为上述两枚相继原键跨块的事件。逐实现的三角余量在两端键都跨块时为一或二，其余为零。故 (5c) 强迫

$$
 \Pr(E_-\cap E_+)\ge\tfrac c2[\Pr(E_-)+\Pr(E_+)].                    \tag{5e}
$$

特别地在近邻热响应趋零的候选高斯化记录上，条件于其中一条原边跨块，相继一条也跨块的概率有固定正下盖。独立或负相关的稀疏跨键无法实现这一点。对直行三站，沿每条格线最多改变一次颜色的二染色割，逐割的三角余量恰为零；它们的任何正混合也不能给出原热距离。一般允许微观复跨的割锥表示仍未排除。

对原四点 Gram 单位向量 $v_i$，同一余量是两条向外磁臂差的角积。中心原站 $k$ 的六邻全在正平台时，六条不同的差向量两两满足 $\langle v_i-v_k,v_j-v_k\rangle\ge c(\theta_{ik}+\theta_{kj})$，从而

$$
 \left\|\sum_{i\sim k}(v_i-v_k)\right\|^2
       \ge(1+5c)\sum_{i\sim k}\|v_i-v_k\|^2 .                          \tag{5f}
$$

沿同一根轴按行进方向写 $g_l=v_{l+1}-v_l$，则相继两差的角积取相反符号。取任意长至少二的有限轴段，把 $g_l$ 在段外置零，令 $\widehat g(p)=\sum_l e^{\mathrm i lp}g_l$。Parseval 给

$$
 \frac{\int_{-\pi}^{\pi}\cos p\,\|\widehat g(p)\|^2\,dp}
      {\int_{-\pi}^{\pi}\|\widehat g(p)\|^2\,dp}\le -c/2 .             \tag{5g}
$$

分子除以 $2\pi$ 为 $\sum_l\langle g_l,g_{l+1}\rangle$，每条边的 $\theta$ 在相邻三角余量中至少出现一次。故 $\cos p\le-c/4$ 的空间频带承载至少 $c/(4-c)$ 的原热臂差谱质量。谱可由该有限轴段的原二、四点矩取离散傅里叶和直接测量，容许非均匀磁源和自由外盒。

对长 $2^n$ 的原格路还可将 (5) 按物理尺度乘起来。令 $L_s$ 为第 $s$ 层的全部长度 $2^s$ 弦的热响应之和，$s=0$ 时为全部真键。用任一组已证明的非负余量下盖 $b_B$，置 $\alpha_s=(\sum_{B\text{ 在第 }s\text{ 层}} b_B)/L_{s-1}$。则 $L_n\le L_0\prod_{s=1}^n(1-\alpha_s)\le L_0\exp(-\sum_s\alpha_s)$，零分母的层及其以后可直接取零。(5c) 使整条原直线路径的第一层可取 $\alpha_1\ge c$。在严格记录若末弦 $\theta$ 有正下盖且原边上盖为 $\epsilon_R$，则 $\sum_s\alpha_s\le\log(C2^n\epsilon_R)$。其余增长层的物理余量可由 (4) 或 (5a) 另测，(5c) 本身只给固定格距的常数。

## 两端磁源下任意五个标号的共同分拆

另取 $Y=a\sigma_x+b\sigma_y$，$a,b>0$，连通的两源 $x\ne y$。置 $g=G_{xy}$，$s=a+bg$，$t=b+ag$。给定两源自旋时写 $E(\sigma_i\mid\sigma_x,\sigma_y)=u_i\sigma_x+v_i\sigma_y$，因而 $F_i=su_i+tv_i$。用 $z_i=tv_i/F_i$、$D_{ij}=\theta_{ij}/\theta_{xy}$ 表示归一距离。此前的钉点比较给出

$$
 D_{xi}=z_i,\quad D_{yi}=1-z_i,\qquad
 |z_i-z_j|\le D_{ij}\le f(z_i,z_j):=z_i+z_j-2z_i z_j .               \tag{6}
$$

定义 $p_{ij}=(z_i+z_j-D_{ij})/2$。任意选三个其余物理根 $i,j,k$，存在一份共同的三位 Bernoulli 律，满足 $E B_i=z_i$ 和 $E B_iB_j=p_{ij}$ 等全部六个指定矩。可显式令 $t_*=\Pr(B_i=B_j=B_k=1)$ 为

$$
 \max(0,p_{ij}+p_{ik}-z_i,p_{ij}+p_{jk}-z_j,p_{ik}+p_{jk}-z_k).
$$

这个数至多是 $p_{ij},p_{ik},p_{jk},1-z_i-z_j-z_k+p_{ij}+p_{ik}+p_{jk}$ 的最小值。确实，(6) 给两位的全部 Fréchet 界。三个 $D$ 的普通三角支付如 $p_{ij}+p_{ik}-z_i\le p_{jk}$ 的比较。余下的 $0\le1-z_i-z_j-z_k+\sum p_{ij}$ 等价于 $\sum D_{ij}\le2$，由 (6) 的 $f$ 上盖，因为三个独立、相应均值的 Bernoulli 位至多有两对不同。故经包含排除得到的八个原子全非负。

用概率 $1-\theta_{xy}$ 令所有五个标号同块，否则按上述三位和 $B_x=0,B_y=1$ 分成两个块。任一对分居异块的概率即为原 $\theta$。这给出任意有限铁磁图上含两枚源和三个任意其余站的公共随机分拆。它允许这五个标号之间的图具有任意多条独立回路。对更多内根，(6) 仍给任一非负边权 $c_{ij}$ 的必要割上盖 $\sum c_{ij}D_{ij}\le E\sum c_{ij}|B_i-B_j|\le\operatorname{MaxCut}(c)$，这里取独立的 Bernoulli 位。一般带正负系数的割锥不等式尚未由此解决。[两钉点场比较和热距离 (11)–(13)](rotor-three-root-response.md) · [两端串并联图的全顶点分拆](rotor-thermal-resistance.md)

同样的坐标还给任意根数的矩阵比较。把 $D$ 写成原四点 Gram 所给的 Hilbert 平方距离，平移到 $x$ 处为零，令对应各根向量为 $w_i$。则 $\|w_i\|^2=z_i$, $\|w_y\|=1$, $\langle w_i,w_y\rangle=z_i$。所以 $p_{ij}-z_i z_j$ 是 $w_i-z_i w_y$ 的 Gram 矩阵。设 $V_\pm$ 为钉 $\sigma_x=+,\sigma_y=\pm$ 后余图自旋的协方差矩阵；对两种钉法展开直接得到

$$
 p_{ij}-z_i z_j=\frac{f(z_i,z_j)-D_{ij}}{2}
      =\frac{st}{4F_i F_j}\,[V_-(i,j)-V_+(i,j)].                      \tag{7}
$$

把任意两组非负场 $h,l$ 从两枚独立幽灵接入各余图站，就得到任意有限铁磁图上 $\operatorname{Cov}_{h-l}(\sigma)-\operatorname{Cov}_{h+l}(\sigma)$ 同时逐项非负且为半正定矩阵。逐项比较使用原钉场比较；半正定另由 (7) 的正对角共轭，故对任一带正负权的磁性读数也给两场的方差次序。若某些 $F_i=0$，先给各站微弱正的幽灵耦合再取极限。[原四点 Gram 核及重复根](rotor-ghost-thermal.md)
