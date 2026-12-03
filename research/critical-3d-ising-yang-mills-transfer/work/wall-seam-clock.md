# 两壁交互达到一时的真实接缝磁传输

取关于接缝镜像对称的有限自由立方柱，法向与切向尺寸均为 $R$ 的固定倍数。两张完整横壁 $W_+,W_-$ 位于距缝 $\asymp R$ 处，截断两壁间的走廊。两枚镜像的非负光滑体磁窗 $A,B$ 在两壁外侧的原自旋上，距壁、缝及外盒边界都有固定比例的裕量。只有指定的对应缝键集合 $P$ 接回，所有这些键的实际强度均为 $k$，记 $t=\tanh k$。全盒自由态的跨窗二点记为 $C(k)=\langle AB\rangle_k$；两壁钉同、异号的配分比对数为 $I(k)=\log(Z_{++}/Z_{+-})$。钉壁后两个外部区域各只见一张定号壁，其配分函数与壁符号无关，故 $I(k)$ 正是无磁源走廊上的硬壁交互。记 $V_R=R^3\chi_R$、$d_R=-\kappa_{4,c}(A+B)/V_R^2$，后者在未删键的原无限态中计算。

在[小孔终端传递](seam-two-scale-transfer.md)供应 $C(\beta_c)\ge c_0 V_R$ 的尺度，若 $I(\beta_c)<1$，已有[普通接线走廊的零穿越估计 (3)、(6)](wired-crossing-mass.md)直接给 $d_R\ge c c_0^2$。其余尺度取 $I(k_*)=1$ 的最早时刻。硬壁等价于两端分别认作一枚自由自旋，$b(k)=\langle\sigma_{g_+}\sigma_{g_-}\rangle_k=\tanh(I(k)/2)$；连续性和 GKS 保证阈值存在。在同一走廊、同一实际 $k_*$ 上，上述零穿越估计及四点增键给 $C(k_*)/V_R\le C\sqrt{d_R}$。下文各个磁势在同一矩形几何内定义。第一、二节中的剪态只求一次，另给一个与 $k_*$ 同时的单壁读数。

## 可直接在剪态检验的磁势

在一侧真实自由半盒中，以 $z\in P$ 的端口自旋标记矩阵 $H_{zw}=G_{\rm cut}(z,w)$ 和磁势 $g_z=G_{\rm cut}(A,z)$。在同一半盒仅把远壁全钉正，记 $m_z=\langle\sigma_z\rangle_{W+}$。设
$$
      \lambda=\|H\|_{2\to2},\qquad M=\sum_{z\in P}m_z^2,\qquad
                 S=\sum_{z\in P}g_z^2/V_R .
$$
对每个有硬阈值的尺度，均有
$$
                \frac{C(k_*)}{V_R}\ge c\frac{S}{\lambda+M},
       \qquad d_R\ge c'\left(\frac{S}{\lambda+M}\right)^2.          \tag{1}
$$
因此若在一列上 $S\gtrsim\lambda$ 且 $M\lesssim\lambda$，硬阈值保有外窗的正常数份额。反过来 $S\le C\lambda$ 恒成立，对剪态中 $A$ 与 $\sum_z g_z\sigma_z$ 作协方差 Cauchy–Schwarz 即得。

给出有限图证明。在一侧把整张壁认作单个自由磁符号 $g_+$。其端口到该符号的二点就是 $m_z$，其端口矩阵 $H^{\rm w}$ 满足逐项 $H^{\rm w}_{zw}\le H_{zw}+m_zm_w$，因为条件于 $g_+=+$ 后的截断二点由无场未钉的自由图上盖。将有序奇边骨架按穿缝次序切割，首末磁腿保留，中间半图段按端口二点上盖。放宽不得重复端口的条件，令 $b_*=\tanh(1/2)$，则
$$
 b(k)\le \frac{tM}{1-t^2(\lambda+M)^2}\quad(t(\lambda+M)<1),
 \qquad C(k)\le\frac{t\|g\|_2^2}{1-t^2\lambda^2}\quad(t\lambda<1).       \tag{2}
$$
在 $t\lambda<1$ 时还有真实软窗下盖
$$
 C(k)\ge \frac{a_t^2\|g\|_2^2}{1+2a_t^2\lambda/(1-t\lambda)},
                       \qquad a_t=\sqrt t/(1+t).                    \tag{3}
$$
逐端口加辅助符号 $\eta_z$，利用 $1+t\sigma_z^+\sigma_z^-=\frac12\sum_{\eta_z=\pm1}(1+\sqrt t\eta_z\sigma_z^+)(1+\sqrt t\eta_z\sigma_z^-)$。给定 $\eta$ 两自由半侧独立且镜像，故 $C(k)=\mathbb E[\mathbb E(A\mid\eta)^2]$；给定两半自旋时 $\eta_z$ 条件独立、均值为 $a_t(\sigma_z^++\sigma_z^-)$。有 $\langle A\eta_z\rangle\ge a_t g_z$。双半端口的对称自旋和的协方差算子范数至多 $2\lambda/(1-t\lambda)$，由同一骨架级数计入奇、偶穿越得到。对 $\sum g_z\eta_z$ 作 Cauchy–Schwarz 即证 (3)。取 $t_0=c/(\lambda+M)$ 且固定 $c/(1-c^2)<b_*$，由 (2) 必有 $\tanh k_*\ge t_0$；若 $t_0$ 超出物理耦合范围则本尺度本就没有硬阈值。软窗按 GKS 只增，在 $t_0$ 处使用 (3) 即证 (1)。[原骨架切割与镜面符号](../../critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md) · [未钉半图磁腿的双边估计](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#真弱缝两侧的体传播) · [Ding–Song–Sun，外场影响比较](https://arxiv.org/abs/2107.09243)

## 硬壁单臂平方和主导时的阈值渐近

若一列剪态读数满足 $M/\lambda\to\infty$，则本列一定存在硬阈值，且
$$
              k_* M\longrightarrow \tfrac12,\qquad
          \frac{C(k_*)}{V_R}=(1+o(1))\frac{S}{2M}\longrightarrow0.  \tag{4}
$$
这里无需假设临界切向高斯。这是硬时刻不能保住软磁份额的一个原模型充分条件；现无证明所有实际尺度满足该条件。

在删去两张定号壁站的走廊，用两端内邻层的非负物理场 $h_+,h_-$ 施加壁符号。记 $m_s,m_x$ 为只开一壁正场时的同侧、异侧端口磁化向量，$v,w$ 为同号、异号两壁时左侧端口磁化（左壁恒正）。右侧相应为 $v,-w$。以下均在当前 $k$ 读取。对真实硬壁交互有
$$
 2\sum_z v_z w_z\ \le\ I'(k)\ \le\ 2(\|m_s\|_2^2+\|m_x\|_2^2).    \tag{5}
$$
左式在两壁分认自由符号的图中对 $b(k)$ 用真实热配对。两种配对各自非负，分离权之差恰为同侧壁端口二点的平方减异侧二点的平方，因为交汇部分的未归一权相等。以两墙符号条件化，这个平方差为 $(1-b^2)v_z w_z$。再用 $I'=2b'/(1-b^2)$。右式对 $++$ 与 $+-$ 的普通缝键二点求差，其中同号减异号的截断协方差非正，因为 $h_++h_-\ge|h_+-h_-|$ 且正向强场的分歧域受混场分歧域支配。剩下每键至多 $v_z^2+w_z^2$。DSS 的背景影响比较给 $0\le(v+w)/2\le m_s$、$0\le(v-w)/2\le m_x$，相加平方即得上界。[分歧域的有号场比较](../../critical-3d-ising-free-tangent/work/ym-matching-overlap.md#普通方向的分歧域四阶比较)

还需确保一壁开正场时在对面只有小的实际响应。以该壁自由认同符号为一端，另一壁的邻层保持零场。两半分别用端口矩阵范数 $\lambda+M$、$\lambda$，首段是 $m$。对 $x=t^2\lambda(\lambda+M)<1$，按同一有序穿缝骨架求和得到
$$
          \|m_s\|_2\le\sqrt M/(1-x),\qquad
          \|m_x\|_2\le t\lambda\sqrt M/(1-x).
$$
零场半侧可保留硬走廊的自由截面，放大到原完整半盒只增大这些上盖。凡 $0\le kM\le K$、$K$ 先固定，$M/\lambda\to\infty$ 使 $x=o(1)$、$t\lambda=o(1)$ 一致。GKS 给 $v\ge m$，DSS 又给 $v\le m_s+m_x$、$v-w\le2m_x$。故 $\sum v_z w_z\ge\|v\|_2^2-2\|v\|_2\|m_x\|_2\ge(1-o(1))M$。(5) 两端使 $I'(k)=2M(1+o(1))$ 于此段一致。$\lambda\ge1$ 故 $M\to\infty$；正好包住 $1/(2M)$ 的固定相对上下两端均为物理弱耦合，积分给 (4) 的第一式。(2)–(3) 在此 $t\lambda=o(1)$ 区间的首项一致，得到第二式。更一般地，若仅知 $t_*\lambda\le1-\epsilon$，则 (2) 或其分母失效的备选给 $t_* M\ge c_\epsilon$，由 (3) 得 $C(k_*)/V_R\ge c'_{\epsilon} S/M$。

## 在同一强度读取单侧远壁和软窗

回到全盒未钉的辅助符号律 $\pi_k$。记 $L(\eta)$ 为条件于缝符号后一边远壁自旋全正的概率，则全负概率为 $L(-\eta)$。写 $a(\eta)=\mathbb E(A\mid\eta)$，它为奇函数。令 $m_A^{\rm opp+}(k)$ 是仅钉**对面**整壁为正时本侧 $A$ 的均值，按全软盒的同一 $k$ 作用。条件独立给
$$
 e^{I(k)}=\frac{\mathbb EL(\eta)^2}{\mathbb E[L(\eta)L(-\eta)]},
 \qquad m_A^{\rm opp+}(k)=\frac{\mathbb E[a(\eta)L(\eta)]}{\mathbb EL(\eta)}.
$$
$\pi_k$ 是铁磁辅助图的边际，具有正关联。$L(\eta)$ 递增而 $L(-\eta)$ 递减，故分母 $\mathbb E[L(\eta)L(-\eta)]\le (\mathbb EL)^2$。令 $L_o=(L(\eta)-L(-\eta))/2$，有 $\mathbb E L_o^2=(e^I-1)\mathbb E[L(\eta)L(-\eta)]/2$。以 $C(k)=\mathbb E a^2$ 作 Cauchy–Schwarz，即得
$$
                 C(k)\ge \frac{2[m_A^{\rm opp+}(k)]^2}{e^{I(k)}-1}
                       \qquad (I(k)>0).                            \tag{6}
$$
在 $I(k_*)=1$，仅需对面单壁诱导出 $\gtrsim\sqrt{V_R}$ 的真实磁均值即足够。全高斯必要条件是 $m_A^{\rm opp+}(k_*)/\sqrt{V_R}\le C d_R^{1/4}$。此处全壁钉扎事先可极稀，分母仍仅为 $e-1$。

另一个读数可加在硬热钟的每个时刻。记 $g_s,g_x$ 为原自由全盒的 $A$ 至同、异侧面端口的二点向量。镜像配对与 (5) 给 $C'(k)\ge\|g_s\|_2^2-\|g_x\|_2^2\ge0$，同时 $I'(k)\le2(\|m_s\|_2^2+\|m_x\|_2^2)$。因此
$$
 \frac{C(k_*)}{V_R}\ge \frac12\int_0^{k_*}
       \frac{\|g_s\|_2^2-\|g_x\|_2^2}
            {V_R(\|m_s\|_2^2+\|m_x\|_2^2)}\,dI(k).                \tag{7}
$$
分母为零处的硬钟质量为零。各量都是真实的一侧壁或零场磁腿。若全高斯，这个非负比值在硬钟的概率测度 $dI$ 下均值至多 $C\sqrt{d_R}$；若其中一份正常数硬钟质量上有正常数下盖，即反证完成。这里同侧与异侧软腿的平方差必须实际保留。

剪态磁势间另有一个不经硬时钟的已有约束。壁确实隔开 $A$ 与 $z$，故在原剪半盒施 $hA$ 时，$m_z(hA)\le m_z$：条件于壁后，余下的外源不能越过该壁的全正边界值。记 $D_A=-\kappa_{4,c}(A,A,A,A)$。单站混合 Lee–Yang 正谱给 $m_z(hA)\ge h g_z/(1+h^2\sqrt{D_A/12})$。确实 $m_z(hA)/h$ 是非负线性余项与 $1/(1+h^2/\alpha_j^2)$ 的非负组合；零场组合总和为 $g_z$，每个发生的极点来自 $A$ 的零点，$1/\alpha_j^2\le\sqrt{D_A/12}$。剪态四点用全格上盖。取 $h=D_A^{-1/4}$ 并在端口平方求和，有
$$
                    S/M\le C\sqrt{D_A}/V_R .                       \tag{8}
$$
这条单端分离式先于任何 $k$，即使没有硬阈值也成立。特别地，(1) 的纯剪态充分条件在切向高斯时已被这个单端界排除。(4) 测定的硬阈值位置与该时真实软份额则使用了实际缝上的热导数。[原单站混合正谱](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

## 薄板给硬磁腿的额外衰减

写 $q(r)=G_c(re_1)$，$H_\partial(r)=G_{D_+}((0,0),(0,r e_1))$ 为无限自由半空间的表面轴向二点，$b_+(r)$ 为原正边界立方中心磁化。剪开时，每个端口到唯一远正壁的磁化均满足
$$
 m_z\le C b_+(cR)\,E_R,\qquad
 E_R=\sum_{u\in\mathbb Z^2}\min\{q(cR),H_\partial(|u|_\infty)\}.       \tag{9}
$$
从端口出发在法向中间层 $\ell\asymp R$ 作一次 Simon–Lieb 切割，直到这里的磁腿保留在两端法向面都自由的薄板，续段在只钉远壁的原半盒中，磁化受 $b_+(cR)$ 上盖。后一比较可将缺失侧邻站也设为正边界。把前段的切向边界放大至无限薄板。对横距 $|u|_\infty$ 最大的一轴作中垂反射，两个自像二点各自处于薄板的一张自由面，均由对应的半空间 $H_\partial(|u|_\infty)$ 上盖。另按厚度有 $q(cR)$ 上盖。若 $s_H=\sum_{u\in\mathbb Z^2}G_{D_+}((0,0),(0,u))<\infty$，面内 MMS 使轴向包络亦可和，支配收敛得 $E_R\to0$。[自由面的切向反射比较](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md)

在 $p_*=3/2$ 且 $H_\partial(r)\le r^{-q_s+o(1)}$、$q_s>2$ 的分支，按 $|u|_\infty\asymp R^{3/(2q_s)}$ 分区，$E_R\le R^{-3(q_s-2)/(2q_s)+o(1)}$。原端点估计给 $b_+(cR)\le R^{-3/4+o(1)}$；孔至多 $O(R^2)$ 站，所以
$$
                    M\le R^{-(5/2-6/q_s)+o(1)}.                    \tag{10}
$$
$12/5<q_s\le5/2$ 时 $M\to0$，$\lambda\le s_H<\infty$。此处比较的是没有被既有必要幂 $3/2+q_s\le4$ 排除的范围；尚未证明原模型取其中某个指数。[平方端点的正边界磁化 (1)](boundary-marginal.md) · [原自由面所需的下盖](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#横向分离的自由面二点下界)

这时可与软磁腿使用同一个自避端口门槛。令 $S_0=s_H-1$ 及 $L_H=S_0^2-\sum_{u\ne0}H(u)^2$，此处 $H(u)$ 表示无限自由面的真实位移二点。全自由端口的两步核禁止组内立即折返，行和至多 $L_H$。硬半图则以 $U+mm^{\mathsf T}$ 上盖一个中间步，$U_{zw}=H(z-w)\mathbf1_{z\ne w}$。两步展开中带至少一份 $mm^{\mathsf T}$ 的算子范数至多 $2S_0M+M^2$。硬骨架的首末段仍为 $m$；与 (2) 同样求和，或直接使用分母非正的备选，得到
$$
       1-t_*^2 L_H\le (t_*/b_*+2t_*^2S_0)M+t_*^2M^2,
                            \qquad t_*=\tanh k_* .                   \tag{11}
$$
$M\to0$ 时硬时钟必须离开每一个固定 $t^2L_H<1$ 的弱缝区。[真实自避端口与软窗弱耦合](../../critical-3d-ising-free-tangent/work/defect-plane-propagator.md#真弱缝两侧的体磁腿)

## 同一个硬时刻保留的软端口方向

令 $F_{ss}(k),F_{sx}(k)$ 为无壁钉场的原全盒端口二点的同侧及跨侧矩阵，仍用剪态的指定权 $m$。在 $M\to0$、$\lambda M\to0$ 分支，**同一硬阈值**有
$$
                  t_*^2 m^{\mathsf T}F_{sx}(k_*)m\ge c>0 .          \tag{12}
$$
证明中保留当时的 $m_s,m_x$。记 $\alpha=t m^{\mathsf T}m_x$、$\beta=t m^{\mathsf T}m_s$、$D=t^2m^{\mathsf T}F_{ss}m$、$B=t^2m^{\mathsf T}F_{sx}m$。在只认同左壁的自由符号图，从该壁符号出发按首次穿缝切开。没有穿缝的前缀至多由 $m$ 支付，首穿后的二点在认同图内等于单壁条件协方差加单壁均值乘积。前者由无钉全盒上盖。对左右端口的两个所得向量不等式各乘 $tm$ 求和，即有
$$
                 \alpha(1-\alpha)\le D,
                 \qquad \beta(1-\alpha)\le tM+B .
$$
再对两个认同壁符号作一次左侧 Simon–Lieb 切割。右侧端口到右壁符号的二点为 $(v+w)/2+b(v-w)/2\le m_s+b m_x$，故 $b\le\beta+b\alpha$。假如 $\alpha$ 直到阈值都小于 $1/2$，则 $B(k_*)\ge b_*/4-t_*M$。否则首次 $\alpha=1/2$ 时 $D\ge1/4$。镜面重叠分歧域的单调性给 $m^{\mathsf T}(F_{ss}-F_{sx})m\le m^{\mathsf T}H m\le\lambda M$，因此这一时刻 $B\ge1/4-t_c^2\lambda M$，其中 $t_c=\tanh\beta_c$。由 GKS，$B$ 随 $k$ 不减。两种情形均证 (12)。例如 (10) 中 $q_s=5/2$ 时 $\max_z m_z\le R^{-21/20+o(1)}$，故 $R$ 量级面板在该时刻的实际无权跨层二点总和至少为 $R^{21/10-o(1)}$，每个面积单位已有 $R^{1/10-o(1)}$ 的增益。[真实镜面的反向磁模 (2)](../../critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md#真空归一的同向与反向场)

一般情形不需假设 $\lambda M\to0$。将证明中的首达水平 $1/2$ 换为 $a=b_*/(1+b_*)$，保留真正的 $m^{\mathsf T}Hm$，两种情形的常数 $a(1-a)=b_*(1-a)^2$ 相等，得到
$$
 t_*^2 m^{\mathsf T}F_{sx}(k_*)m+
   \max\{t_*M,\ t_*^2 m^{\mathsf T}Hm\}\ge \frac{b_*}{(1+b_*)^2}.   \tag{12a}
$$
这也适用于无限自由面的磁化率无界、有限盒有某些大本征值的分支。决定第一项能否保住的是这份实际单壁权的自由面二次型。

欲把 (12) 传给软体窗，可直接测同一剪半盒的一种正场截断响应。条件于两侧全体孔站的自旋，$A,B$ 条件独立。其一侧条件均值 $f_A(\xi)$ 与 $k$ 无关，且逐站递增。定义 $l_z$ 为 $f_A$ 在端口 $z$ 的半差对其余端口符号的最小值。$f_A(\xi)-\sum_z l_z\xi_z$ 仍递增，FKG 给全状态的 $C(k)\ge l^{\mathsf T}F_{sx}(k)l$。取 $D$ 为含软窗的完整自由半盒，删掉 $P$ 后以实际的全正孔自旋确定外场 $+P$。有可核算的两侧比较
$$
 l_z\asymp_{\beta_c}\beta_c\sum_{u\sim z,\ u\notin P}
                    \operatorname{Cov}_{D\setminus P,+P}(A,\sigma_u).   \tag{13}
$$
下界把第 $z$ 个端口向留存邻站的场连续从负变正。其它孔站任意定号和该插值给出的场，其绝对值受 $+P$ 上盖，用分歧域比较得到每一项的下盖。上界只取其它孔站全正来评估最小半差；插值只改动固定数目邻站的有界场。双副本的分歧域边际相对 $+P$ 有常数密度上盖，而给定分歧域后的两点截断核由该域的零场铁磁矩给出，与改动场的具体值无关。故积分也由 (13) 支付。

在 (12) 的同一真实成对端口律 $\mu(z,w)\propto m_zF_{sx}(k_*)_{zw}m_w$ 中，只需检验
$$
 \frac{C(k_*)}{V_R}\ge (m^{\mathsf T}F_{sx}(k_*)m)
     \mathbb E_\mu\!\left[\frac{l_z}{\sqrt{V_R}m_z}
                              \frac{l_w}{\sqrt{V_R}m_w}\right].       \tag{14}
$$
零权端口不参与。若右侧两个比值的乘积平均有固定正下盖，(12) 即保住正常数的软体窗份额。全高斯时该平均必须是 $O(\sqrt{d_R})$。在已定分隔几何中 (8) 还使 $l_z/(\sqrt{V_R}m_z)\le C(D_A/V_R^2)^{1/4}$：孔钉正的截断核可放大到零场，或直接用 FKG 给 $l_z\le g_z$。因此要利用 (14) 闭合，还需从真实半图物理输入给出与这次单端饱和要求不相容的下盖；(12) 自身只证到了指定的零场端口方向。

有一个可另行选用的真实几何变形。在末半盒中置一面自由腔，把入口、出口安排在该腔同一张自由面上、面积 $O(R^2)$ 且相隔 $cR$，其余部位没有通往远壁的捷径。向入口以外接入钉壁储库，使每条到远壁的磁路都要穿过入口。对每个出口从腔中作一次 Simon–Lieb 切割，以 $a_u$ 表示该实际单壁状态下入口另一侧的磁化。出口磁化向量逐项由 $t_c H_{\rm out,in}a$ 上盖，因此
$$
       M_{\rm out}\le C\Big(\sum_{cR\le|z|_\infty\le CR}H(z)\Big)^2
                                 \sum_{u\in\rm in}a_u^2 .           \tag{15}
$$
矩阵行列和均由同一自由面磁壳支付。若采用镜像的两个这种腔并保留完整的分隔电极，硬配分比和 (12) 仍在同一几何上。$p_*=3/2$ 时，即使仅用 $a_u\le b_+(c'R)$，若 $q_s>9/4$ 则 $M_{\rm out}\le R^{9/2-2q_s+o(1)}=o(1)$；$q_s=5/2$ 时每个出口 $m_z\le R^{-5/4+o(1)}$，(12) 给完整出口面板每面积的跨缝磁增益 $\ge R^{1/2-o(1)}$。若有费用更小的实际入口磁化，(15) 可保留它的平方和。当前的原自由面下盖允许这层的两点壳质量刚好补回体单臂的损失；此幂匹配仍未给 (14) 的正常数。几何变形要用于目标时，仍须在该盒核对全耦合的软体窗跨通量（例如保留固定宽度比的三维通管），不得从不同盒移用终端读数。

## 有限壁场怎样建立硬交互

在固定 $k_*$ 的同一走廊，删去两张壁站，以 $H_L=h_+\cdot\sigma,H_R=h_-\cdot\sigma$ 记上面的两份物理邻层磁源；这段中 $H_R$ 只指右壁场。令 $I(s,t)$ 为壁强度 $s,t\in[0,1]$ 时同反场的对数配分差，$I(1,1)=1$。完整场盒两软窗到相应同侧壁内邻层的磁势各有下盖 $c\chi_R$，例如在上述已选宏观记录上，取完全在同一半盒内的真实体管；若壁缘没有侧壁裕量，可选用切向周期柱，或保留有限自由柱的**实际**最小磁势 $m_L^0,m_R^0$。记 $D_W$ 为零场未钉体图中单壁内邻层二点的最大行和（场系数为有界度数乘 $\beta_c$）。由有限体积混场正交叉导数和 DSS，
$$
 I(s,t)=\frac12\int_{-s}^{s}\!du\int_{-t}^{t}\!dv\,
          \operatorname{Cov}_{uH_L+vH_R}(H_L,H_R)
       \le Cst\frac{D_W^2}{m_L^0m_R^0}\,C(k_*).                     \tag{16}
$$
最后在完整自由图用[倒磁势访问权 (2)](seam-two-scale-transfer.md#法向望远镜给每个孔内深度供应一条磁腿)各传一次；将剔壁图的零场磁腿放大到完整图的方向适用于上盖。若两侧磁势确有 $c\chi_R$ 的下盖，且严格历史给 $D_W\le C\chi_R/R$，则右端至多 $C(s\sqrt{R\chi_R})(t\sqrt{R\chi_R})\sqrt{d_R}$。在一般自由侧壁几何，始终用 (16) 中可读的 $L_R=D_W\sqrt{V_R/(m_L^0m_R^0)}$。全高斯时，给定 $\epsilon>0$，正积分的至少 $1-\epsilon$ 来自归一方形 $|u|L_R,|v|L_R\le c\sqrt\epsilon\,d_R^{-1/4}$ 以外。这个有限场检验区分单壁强磁化与两壁都保持微弱时的交互；它仍需额外资料来决定强场区域中的软磁通量。
