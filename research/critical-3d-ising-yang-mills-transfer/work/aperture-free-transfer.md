# 软磁场下的穿孔路怎样回到原自由 FK

令 $H$ 为指定孔先接满的原有限自由图，$F=A+B$，$V=\langle F^2\rangle_H$，$C_0=\langle AB\rangle_H$，$p=2C_0/V$，$d=-\kappa_{4,H}(F)/V^2$。选中央无源区中一件只用实开边认证的递增事件 $E_k$，它要求在那里能找到 $k$ 条顶点不交的路。几何须保证上游的每条跨孔磁路在该区域给出所要求的一段，且从不同磁路取得的段仍互不相交。以下只用上游[多源穿孔估计 (6)](aperture-magnetic-packing.md)。各式中的常数独立于 $m$，绝对常数可按该估计取小。

## 由多源混合得到软实场

取整数 $m$ 使 $md\le c_0 p$，$c_0$ 充分小，$mp$ 充分大。存在确定的非负实场 $hF$ 满足
$$
 2m\le h^2 V\le 2m/(1-md/3),\qquad
 \Phi_{H,h}(E_{\lfloor c mp\rfloor}^c)\le C e^{-c' mp}.             \tag{1}
$$
$\Phi_{H,h}$ 是带场 FK 的物理键边际，判断实路时去掉鬼点的人工捷径。

具体令 $M_j=\langle F^{2j}\rangle_H$，对 $j$ 取权 $h^{2j}M_j/[(2j)!\langle\cosh(hF)\rangle_H]$。奇边电流补边给出的每一 $2j$ 源边际密度为 $\mathbb E(F^{2j}\mid\omega)/M_j$，故混合后相对普通 FK 的密度是 $\mathbb E(\cosh(hF)\mid\omega)/\langle\cosh(hF)\rangle_H$，恰为 $\Phi_{H,h}$。Lee–Yang 乘积分解使 $j$ 分布为独立 Bernoulli 数之和，参数为 $h^2/(h^2+\alpha_i^2)$，$\pm i\alpha_i$ 为磁源的零点。取其期望为 $m$。由 $h(\log\langle\cosh(hF)\rangle)'/2$ 的 Jensen 下界及 Wick 上界便得 (1) 中的 $h$ 范围。独立 Bernoulli 尾界给 $P(j\notin[m/2,2m])\le2e^{-c m}$，其余所有 $j$ 都有 $jd\le p/32$。在这一整段共用事件 $E_{\lfloor cmp\rfloor}$，对上游失败率求和即证。该做法不逐项除掉可能很小的偶矩。[同一 Lee–Yang 乘积及 Jensen 下界](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md)

以下 $G$ 可取 $H$ 或包含 $H$ 的完整有限自由盒。由于 $hF$ 是非负鬼键，添回其余原物理键和顶点的 FK 单调性将 (1) 的成功率传至 $\Phi_{G,h}$。源外的局部事件在完整盒中仍须按相同的物理位置、端口和实边认证。普通 $G$ 自由律又受原无限自由 FK 支配，所以下面的成功率下界都给原态。

## 外侧磁化与双向报告费用

令 $U$ 为包住观测键的无源窗口，以 $B$ 表示将这些键与全部磁源分隔的物理界面。给定内边的完整 FK 报告后，源外图的条件律只带报告诱导的 $B$ 上划分。可把窗口内全体边归入报告，界面间未读的键依原图保留。记 $G_{\rm ext}$ 为保留界面顶点、去掉窗内各边的外图。令 $\mu_U^+=\langle F\rangle_{G_{\rm ext};B+}$，只把这个孔周围的界面钉正，源区另一侧仍按 $G$ 的自由边界或原热力学历程处理。

在窗报告下的条件 $\mathbb E[\cosh(hF)\mid\omega_U]$ 介于外图上自由界面和全认同界面的归一偶母函数之间。因为固定边图后此量为 $\prod_C\cosh(hF(C))$，$F(C)$ 是该簇的非负源质量，合并分量提高此积，FK 条件律也按界面划分单调。认同界面相当于给 $B$ 同一公平号，偶母函数等于 $B+$ 下的偶母函数，后者至多为 $B+$ 下的 $\langle e^{hF}\rangle$。上盖与自由界面母函数之比至多 $e^{h\mu_U^+}$。为见此，将 $B$ 的非负钉场从零积分至无穷。GHS 保证附加 $tF$ 后，由这些钉场造成的 $F$ 均值增量至多为零场的 $\mu_U^+$；再在 $0\le t\le h$ 积分。无条件偶母函数也位于相同区间。故对整份真实窗报告有
$$
 e^{-h\mu_U^+}\le
 \frac{d\Phi_{G,h}|_U}{d\Phi_{G,0}|_U}\le e^{h\mu_U^+}.             \tag{2}
$$

(2) 可同时用于成功和失败，得到
$$
 \Phi_{G,0}(E_k)\ge
 \max\{(1-Ce^{-c'mp})e^{-h\mu_U^+},
                  1-Ce^{-c'mp+h\mu_U^+}\},\qquad k=\lfloor cmp\rfloor. \tag{3}
$$
例如 $\mu_U^+/\sqrt V=o(p\sqrt m)$ 时，普通自由 FK 的失败率至多 $e^{-c''mp}$。即使从未证明该磁化在原磁化标准差内有界，这一条件仍可成立。可以自行选择源外观测环带及其外界面，或取不同界面的最小费用。这里是从内侧硬壁送往远处磁源的**一侧**响应。用包围每个磁源的全正盒磁化上盖它时，恢复了[严格回返上原全正磁化可能产生的额外费用](arm-scale-return.md)，不能免费舍去。

## 用普通失败探索的删边磁损失取代最坏硬壁

在完整自由盒 $G$ 上，取任意使用相同独立随机种子、逐条读实边的探索，直到判定失败或成功。每份失败报告只记实际查闭的边集 $L$。令 $V_G=\langle F^2\rangle_G$，$V_{G-L}=\langle F^2\rangle_{G-L}$，$D_*\ge-\kappa_{4,G}(F)$ 可取原无限态缺口。任何报告上，给定报告的偶母函数至少为 $G-L$ 的归一偶母函数，因查开的收缩只会增大它。Lee–Yang 的 $\log(1+x)\ge x-x^2/2$ 给出 $\log\langle e^{hF}\rangle_{G-L}\ge h^2V_{G-L}/2-h^4D_*/24$，用到四点缺口的增键单调性；$G$ 的上盖为 $h^2V_G/2$。对任意 $a\ge0$，从而
$$
 \Phi_{G,0}\{E_k^c,\ V_G-V_{G-L}\le aV\}
 \le C\exp[-c'mp+h^2 aV/2+h^4D_*/24].                               \tag{4}
$$
报告的后验条件只用了真正查到的边；无需独立抽一个删图。若 $m D_*/V^2=o(p)$，存在绝对 $a_0>0$，使原样本发生失败且 $V_G-V_{G-L}\le a_0pV$ 的概率至多 $e^{-c''mp}$。因此若普通失败报告造成这么大磁损失的概率也小，便在原自由律得到许多实路。特别可直接使用确定观测层的**所有**边替代 $L$ 作充分条件。应在完整格评估这一删边损失。若先在孔图 $H$ 删去整个必经领圈，跨源协方差的消失就会损失至少 $2C_0=pV$。本式也可保留两份实际对数母函数之差，免用四阶余项。[真实查边后的磁方差比较](thermal-pivotal-contact.md#同一张揭示图上的两份热响应) · [孔图的两侧源与单孔传输](seam-component-matching.md)

## 剥去场的鬼簇

在 $\Phi_{G,h}$ 中揭示整个鬼簇 $K$ 及边界闭键，补图的条件律是普通自由 FK。任何用实边认证的路径若碰 $K$，其全部顶点均在 $K$。令 $Y_K$ 为 $K$ 中能独立承载的最大顶点不交证书路数，$Y$ 为整个有场图的相应路数。任一最大路族丢掉属于 $K$ 的路后仍有至少 $Y-Y_K$ 条；由补图的自由域单调性，对 $0\le l< k$ 有
$$
 \Phi_{G,0}(E_{k-l})\ge 1-Ce^{-c'mp}-\Phi_{G,h}(Y_K>l).              \tag{5}
$$
这里 $E_j$ 取具有至少 $j$ 条这一几何的路。要付的是鬼簇本身能承载多少条路，它可以已经抵达观测区。给定物理 FK 图后，各个实簇 $C$ 独立地以 $\tanh(hF(C))$ 的概率接到鬼点。这给另一个可操作的检验，先在实际图上选任一不交证书路族，再按其支撑实簇的源质量逐簇作上述独立删除。只要仍存的路数有正概率达到 $j$，普通自由律的 $E_j$ 就有相同下界。

需谨慎使用只看一站磁化的上盖。任取源外中央区非负顶点费用 $w$，每条证书路总费用至少一。则
$$
 E_{G,h}Y_K\le\sum_z w_z\langle\sigma_z\rangle_{G,h}
        \le h\sum_z w_zG_G(z,F).
$$
第二项是 GHS 的线性响应上盖。在严格增长记录上，这个**线性上盖本身**过大。每条孔图的 $AB$ 磁骨架都有一段证书路。按访问 $z$ 处切有序骨架、上盖其两段，得
$$
 C_0\le\sum_z w_z G_H(A,z)G_H(z,B),\qquad
 \frac{1}{\sqrt V}\sum_z w_z G_G(z,F)\ge c_\theta\frac{p}{\sqrt{h_R}}. \tag{6}
$$
第二式中 $h_R=\chi_R/R^3$。使用原远窗的 $V\asymp_\theta R^3\chi_R$ 以及源与中央区相隔 $cR$，由 MMS 与固定倍率比较得每条远腿 $G_H(A,z),G_H(z,B)\le C_\theta\sqrt{Vh_R}$。恢复真实物理键至 $G$ 只会增大右侧的线性腿。故 $h\sum wG_G(z,F)/(mp)\ge c_\theta/\sqrt{m h_R}$。在宽源原无限缺口满足严格记录单截止下界 $[D_*/V^2] [m^+(\rho R)]^2\gtrsim_\theta h_R$ 的分支，若按原场缺口选择 $mD_*/V^2\le c p$，则 $mh_R\to0$。所以将这个一阶磁腿和优化到所有确定割仍不足以验证 (5)。这里给的是线性上盖的下界，没有给真实鬼簇流量的下界。[骨架首次访问的两段比较](../../critical-3d-ising-lorentzian/work/first-backbone-meeting.md) · [匹配尺度上的单截止](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/wired-cutoff-certificate.md)

这些推论对每个有限宿主直接成立；确定事件只读有限实边时，零场有限自由盒的成功率下界可直接传至原无限自由 FK。界面磁化 (3)、普通失败报告的损失 (4)、鬼簇实际流量 (5) 给出三种可分别尝试的一侧输入。尚未在适用的三维孔尺度上证出其中一项总能满足所给费用。

在固定孔比的宽源记录上，可把 (3) 直接与[长回返的松弛量](arm-scale-return.md)对齐。写 $W_F=\sum_x f_x$，$M_R=m^+(\lfloor\rho R\rfloor)$，选固定 $\rho$ 使每一源点的小盒避开所钉界面。则 $\mu_U^+\le W_FM_R$，由小盒加边界支配；设 $a_U=\mu_U^+/(W_F M_R)$。定义该**同一宽源和同一终端规范**的松弛量 $2^{S_R(F)}=(D_*/V^2) W_F^2 M_R^2/V$，选择 $m=\lfloor c_0 p V^2/D_*\rfloor$ 且 $mp\to\infty$。由 (1) 与代入直接得到
$$
 \frac{h\mu_U^+}{mp}\asymp_{c_0}
              \frac{a_U\,2^{S_R(F)/2}}{p^{3/2}} .                    \tag{7}
$$
若 $a_U^2\,2^{S_R(F)}=o(p^3)$，原自由失败率为 $e^{-c''mp}$。此条件只需界面向远源的定向衰减足以抵消这一个携有四点缺口的松弛量；大尺度上未经四点补偿的 $M_R^2/h_R$ 本身可以很大。若前缀记录用另一源形状或另一盒方差，须先比较其 $D_*,V,W_F$ 才能代入。

## 已付清的随机跨孔区域

先在末半热记录 $(J,K)$ 上看同一个实参数 $h$。$J$ 是指定孔的该次真实升温状态，$K$ 是供给热增量的两份分离源分量。把[逐键的有场热响应 (2)](thermal-component-matching.md)从全剪积分到终端，给
$$
 \int (1-e^{-2[L_J(h)-L_{J-K}(h)]})\,d\Lambda
 \le C_0-\operatorname{Cov}_{H,hF}(A,B)\le h^2 D_*/4,                 \tag{8}
$$
$L_J(h)=\log\langle e^{hF}\rangle_{J,0}$。全剪时有场和零场跨源协方差都为零。最后用 GHS 的逐槽非负协方差亏损，以 $[V-\operatorname{Var}_{H,hF}F]/2$ 上盖。对每一 Lee–Yang 零点，置 $x=h^2/\alpha_i^2$，则 $1-(1-x)/(1+x)^2\le3x$，所以 $V-\operatorname{Var}_{H,hF}F\le h^2D_*/2$。

对固定报告集 $E(K)$，即与 $K$ 相接的全体物理键，软场报告密度至少为 $e^{-[L_J-L_{J-K}]}$。给定任一完整开闭报告，与 $K$ 相接的边全闭、再删 $K$ 本身最小化源偶母函数；若 $K$ 包含源站，全闭时多出的独立站 $\cosh(h f_x)$ 因子也至少为一。由此报告的总变差至多 $1-e^{-2[L_J-L_{J-K}]}$。按末半热质量 $C_0/2$ 归一，(8) 给平均总变差 $\le C h^2 D_*/C_0$。可固定 $h^2\asymp m/V$ 在各 $J$ 不动。固定孔比时，末段 $V_J\asymp_\theta V$、$C_J\asymp C_0$；用同一 $h$ 的 Bernoulli 源对数均值在这些 $J$ 上均 $\asymp_\theta m$，适当缩小 $c_0$ 即可同用 (1) 的浓度。此处两份待比较的 FK 图在同一个 $J$ 上另抽，$K$ 来自独立的原热实验。

还有可累积的版本，始终以固定终端 $H$ 为宿主。令 $H_0=H$。在 $H_i$ 依 $A_a B_bG_{H_i}(a,b)/C_i$ 抽端点，取 $ab$ 有源加空源电流根分量 $K_i$，置 $H_{i+1}=H_i-K_i$，其中 $C_i=G_{H_i}(A,B)$。令 $\tau$ 为首次 $C_i<C_0/2$ 的轮次，只在 $i<\min(l,\tau)$ 抽分量。在这个生成 $U=\bigcup_i K_i$ 的独立实验中有
$$
 \mathbb E\!\left[e^{-2[L_{H_i}(h)-L_{H_{i+1}}(h)]}\mid H_i\right]
        =\operatorname{Cov}_{H_i,hF}(A,B)/C_i.                        \tag{9}
$$
事实上有场截断两点是 $ab$ 源加空源中根分量回避鬼点的未归一总权。固定该分量内部的物理整数和边界零值，同一记录相对于零场只改变补图的两份空源配分和与全图归一，比值恰为 (9) 左端被积量。对根和两端求和即证。GHS 与上述逐零点界逐图适用，$C_i\ge C_0/2$ 时每轮的 $\mathbb E[1-e^{-2(L_{H_i}-L_{H_{i+1}})}\mid H_i]\le C h^2D_*/C_0$。

实际删图链上的对数母函数差望远镜。报告密度下盖应用在最初 $H$ 的全体 $E(U)$ 上，$1-e^{-\sum z_i}\le\sum(1-e^{-z_i})$。由此得到两项同宿主的估计
$$
 \begin{split}
 \mathbb E_U\left\|\Phi_{H,h}|_{E(U)}-\Phi_{H,0}|_{E(U)}\right\|_{\rm TV}
     &\le C l h^2 D_*/C_0,\\
 P(\tau<l)&\le C lD_*/C_0^2 .                                        \tag{10}
 \end{split}
$$
第二项用[顺次删分量的原方差损失 (1)](aperture-magnetic-packing.md)，以及混合四点绝对值由 $D_*$ 上盖；$C_i$ 单调。在未早停的记录上，$U$ 含 $l$ 条顶点不交、跨指定孔的真实宏观磁路。若 $mp\to\infty$ 且 $lm(D_*/V^2)/p\to0$，则两项均趋零。固定孔比时，$l,m$ 可同时趋于无穷且乘积为 $o(V^2/D_*)$。这给一片由许多原生长分量生成的观察区域，在其全部入射键上，软场与普通有限自由 FK 的报告能以趋于一的概率完全相同。含有这些路径的是用来选择位置的独立电流样本；后抽的 FK 图在这些位置是否有足够的实路，仍须检验。特别地，若软场的成功可由这些键以正概率认证，相同认证的原自由成功率只损失 (10) 的总变差，随后可对递增路径事件转回无限自由态。

这个可耦合区域在中央带的密度也有实际的上盖。任取该带内一个距磁源 $cR$ 的站 $z$，源加真空的单站访问换源给
$$
 P(z\in K_i\mid H_i)=\frac{G_{H_i}(A,z)G_{H_i}(z,B)}{C_i}
       \le C_\theta h_R/p\qquad(i<\tau).                              \tag{11}
$$
对 $U$ 及其一步邻域求联合界，故每一给定中心站被 $E(U)$ 读到的概率至多 $C_\theta l h_R/p$。若先由独立的软场样本及其多源见证选定至多 $C mp$ 条路，每条在固定中央层取一个访问标记，则这些标记中有任何一个被读到的概率至多 $C_\theta lm h_R$。在 (6) 所述的严格记录、(10) 的消线预算内，此数趋零。因而即使 $U$ 确实含许多独立原电流穿孔路，也不能靠它直接读出预选的那一批软场路径。若要同时使用 (10) 的位置和软场多路性，仍须证明在已见到 $U$ 后能在其上改选、重接或用较少的局部读数认证路径。[源分量的单站访问与两远腿](magnetic-flux.md)
