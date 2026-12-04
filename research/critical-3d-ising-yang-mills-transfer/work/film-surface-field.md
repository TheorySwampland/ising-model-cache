# 只在两张自由面加正场的磁响应

取三维最近邻临界自由盒 $H=[-5b,5b]^2\times[1,b]$，$a,v$ 是相对两张面 $P_-,P_+$ 的中心，$P=P_-\cup P_+$，$S_\pm=\sum_{x\in P_\pm}\sigma_x$。记 $g=G_H(a,v)$，$C(t)=\operatorname{Cov}_{H,t\mathbf1_P}(\sigma_a,\sigma_v)$，$c=\beta_c$。取只依原耦合的常数 $h_0=\frac12\operatorname{arcosh}(e^{2c})$。若原三维磁化场的所有子列高斯，每个充分大厚度都有
$$
 C(h_0)\le b^{-7/2+o(1)},\qquad
 \frac{C(t)}g\le \exp\!\left[-(1-o(1))\,\frac{t^2}{h_0^2}\log b\right]
                              \quad(0<t\le h_0).                      \tag{1}
$$
余项来自原零场尺度，与所选 $t$ 无关。于是 $t_b\to0$、$t_b^2\log b\to\infty$ 时该真实截断二点相对零场趋零。若 $t_b=\sqrt{\lambda/\log b}$，上极限至多 $e^{-\lambda/h_0^2}$。使 $C(t)=g/2$ 的首个场强至多 $(h_0\sqrt{\log2}+o(1))/\sqrt{\log b}$。同一必要条件还能由只用一张面的原四点读取。

## 同温接缝与有限正壁场

将两份 $H$ 在 $P$ 的同位站以 $c$ 耦合成法向周期 $2b$ 的齐次柱。$C_-$ 表其同副本 $a,v$ 二点减去第一副本 $a$ 与第二副本 $v$ 的二点。由半周正转移及两个互不相邻的真正边界盒，有
$$
          0\le C_-\le C b^{-2} b_+(\lfloor b/12\rfloor)^2,
            \qquad C_-/g\le b^{-1+o(1)}                              \tag{2}
$$
其中 $b_+(r)$ 是原全正边立方的中心磁化。第一界无须全高斯，第二界在剩余分支使用 $b_+(r)^2\le r^{-3/2+o(1)}$ 及逐厚度的真实下盖 $g\gtrsim1/(b u_{5b})\ge b^{-5/2-o(1)}$。[周期半周与有限自由两端 (2)–(4)](film-interface-occupation.md#半周相邻两点的准确归一)

对两个原 Ising 副本 $\sigma,\tau$ 记自旋同号站集为 $A$。在无场独立律下，其边际与 $Z_{2J,A}(0)Z_{2J,A^c}(0)$ 成正比。给定 $A$，两域的 $\sigma$ 自旋独立，内部各取双倍耦合。该边际是 FKG 的。事实上在统一补回孤站的归一约定下，$\log Z$ 对原铁磁键坐标非减且超模；$A\cap B$ 的内部边是两边集的交，$A\cup B$ 的内部边包含其并。GKS 给顶点集上的超模性，取补集亦保持。

在两副本间只施同位键 $t_x\ge0$ 时，$A$ 的这份边际乘以 $\exp(2\sum_{x\in A}t_x)$ 后归一，仍是 FKG。在两份独立副本分别施同一真实场 $h_x\ge0$ 时，只有 $A$ 域受到 $2h_x$ 的场，边际改乘 $M_{2J,A}(2h)=Z_{2J,A}(2h)/Z_{2J,A}(0)$。若 $\cosh(2h_x)\ge e^{2t_x}$ 逐点成立，第二种相对于第一种的密度随 $A$ 增大。添入一站时先将它作为独立自旋，磁配分比乘 $\cosh(2h_x)$；再与已有同号站恢复正键，GKS 给磁配分比继续增大。于是独立实场下的 $A$ 随机支配同位键下的 $A$。

两种图给定 $A$ 后，反对称端观测 $(\sigma_a-\tau_a)(\sigma_v-\tau_v)/2$ 的条件均值均是 $2\mathbf1_{\{a,v\in A^c\}}G_{2J,A^c}(a,v)$，随 $A$ 增大而下降。因此在 $t_x=c\mathbf1_P(x)$、$h_x=h_0\mathbf1_P(x)$ 时，
$$
                               C(h_0)\le C_- .                         \tag{3}
$$
联用 (2) 得 (1) 第一个绝对上盖，未用 $g$ 的上估。

在同一个原自由 $av+0$ 完整源分量 $K$ 上也能直接比较。记 $N=|K\cap P|$、$\Phi_K(t)=\log M_H(t\mathbf1_P)-\log M_{H-K}(t\mathbf1_{P\setminus K})$，$\mathcal D(K)=\log(L_H/L_{H-K})$ 是两份原膜均删去 $K$ 所改变的真实接缝磁功。任意确定 $K$ 有
$$
                 \mathcal D(K)\le 2\Phi_K(c),\qquad
                 cN+\mathcal D(K)\le 2\Phi_K(h_1),\qquad
                 \cosh h_1=e^{c/2}\cosh c .                          \tag{4}
$$
具体从两份完整膜先删第一份的 $K$，再删第二份的 $K$。每一步给定伙伴膜全部壁号，所留膜的站场为 $h_x\in\{0,\pm c\}$。在固定 $h$ 时，$M_H(h)/M_{H-K}(h)$ 至多为 $e^{\Phi_K(c)}$。先让 $K$ 都为孤点，场因子逐个以 $\cosh c$ 上盖；恢复每枚与 $K$ 关联的原键时，$\log M$ 的导数为有场键能减零场键能。有符号场的键能不超过全正满面场的键能。给两套同耦合自旋分别以 $c\mathbf1_P,h$ 施场，在每站改用和、差变量，指数中所有系数非负，基准单项式均值非负，即得这一比较。它允许伙伴删去部分站。对给定壁号的不等式分别在两步中取其伙伴期望，得到 (4) 第一式。对 $t\ge0$，$\Phi'_K(t)\ge N\tanh t$，因为保留站上的磁化在大图更大、$K$ 中场站的原磁化至少 $\tanh t$。积分得第二式。两份删域确实都已计入。结合真实删簇等式，(4) 也给 $C(h_1)\le C_-$；(3) 的 $h_0$ 稍小。

## 弱场按平方剂量插回零场

对每个确定 $K$，$\Phi_K(t)/t^2$ 随 $t>0$ 非增。为证，将删去的站逐个作为孤点补回，然后沿正键重接。每枚孤立场站给 $\log\cosh(t)/t^2$，它非增。对任一时刻的实键 $e$ 和非负窗 $f=\mathbf1_P$，以 $\partial_e$ 记键强导数。$\partial_e\langle M_f\rangle_{tf}/t$ 等于该图零场两份真实分离源的正热权，乘上一个随 $t$ 非增的保留率。写 $K_1,K_2$ 为按两次换源依次揭开的有源分量，后次在前一余域中。保留率在每条记录就是从 $u=0$ 至 $1$ 积分 $\exp[-2\Phi_{D,K_1}(t)-2\Phi_{D-K_1,K_2}(ut)]$。两个磁功均由 GKS 随各非负站场增大；规定外端先按 $f$ 取权，故该式可在有限、非齐次图和支撑于壁的真实外场使用。将这些正热权沿全部还原键积分，得 $\Phi'_K(t)/t$ 非增；再用 $\Phi_K(t)/t^2=\int_0^1 u[\Phi'_K(ut)/(ut)]\,du$ 即证。[真实两分量的全剂量权 (2)](field-work-flow.md#从一对相邻磁根读取场费用) · [逐键恢复和孤立站场 (7)](thermal-screening-tail.md#有限剂量只需同一删除造成的四点损失)

在原零场 $av+0$ 根律，用真实有场协方差删簇式 $C(t)/g=E e^{-2\Phi_K(t)}$。记 $s=\min(1,t^2/h_0^2)$。对 $t\le h_0$ 用上面的逐 $K$ 估计、再对 $x^s$ 用 Jensen；更大场用 GHS。于是原有限图任意厚度都有
$$
                 C(t)/g\le [C(h_0)/g]^s\le(C_-/g)^s .                \tag{5}
$$
这同时给 (1) 的弱场结论。若在实际厚度上测得这个比值，原归一四点还满足
$$
 d_{5b}\ge
 \frac{c_\varphi [C(t)/g]^{2/s}}
      {bB_{5b}\,b_+(\lfloor b/12\rfloor)^4}.
                                                                         \tag{6}
$$
将 (5) 代入原接缝的四点下盖即可；$t>0$ 可随厚度取。[真正的有场根删簇式](../../critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问) · [原四点对接缝负指数矩的下盖 (4)](film-interface-occupation.md)

## 一张面就要承担的真实零场四点

设 $\Delta_K V_P=\operatorname{Var}_H(S_-+S_+)-\operatorname{Var}_{H-K}(S_-+S_+)$，删站后两和均只记余站。逐 $K$ 的平方剂量比较在零点给 $2\Phi_K(h_0)\le h_0^2\Delta_K V_P$。由 (2)、(3) 和删簇式，对固定 $0<\eta<1$ 有
$$
 \Pr\{\Delta_K V_P\le(1-\eta)h_0^{-2}\log b\}\le b^{-\eta+o(1)},
 \qquad E\Delta_K V_P\ge (1-o(1))h_0^{-2}\log b .                   \tag{7}
$$
第一式先以 $C_-/g$ 上盖 $Ee^{-h_0^2\Delta_K V_P}$ 再作 Markov，均值界也可直接用 Jensen。对真实原图的任意面磁源 $F$，在删簇式零点作二阶导，$E\Delta_K\operatorname{Var}(F)=-\kappa_4(\sigma_a,\sigma_v,F,F)/(2g)$。有号 $F$ 可由双线性极化识别。

对固定 $a,v$，这个平均四阶核 $D(F,F')=-\kappa_4(\sigma_a,\sigma_v,F,F')/(2g)$ 半正定。确实任意有号磁场下两站截断二点均以零场 $g$ 为上盖，其在零点的 Hessian 非正。原图厚度中镜使 $D(S_-,S_-)=D(S_+,S_+)$；Cauchy–Schwarz 得 $D(S_-,S_+)\le D(S_-,S_-)$。于是
$$
              D(S_-,S_-)\ge (1-o(1))\frac{\log b}{4h_0^2}.            \tag{8}
$$
这项结论只要求余两枚磁标都在**同一张**原自由面；低尾 (7) 所用的则是两面之和。[任意有号场下的逐对协方差比较，Ding–Song–Sun](https://arxiv.org/abs/2107.09243)

若底面中心真实磁行和 $L=\sum_{x\in P_-}G_H(a,x)=o(\log b)$，(8) 中还有同尺度的离对角质量。面心横向反射使 $G_H(v,x)\le g$ 对底面所有 $x$ 成立。置 $A_x=G_H(a,x)$、$B_x=G_H(v,x)/g\le1$，逐位换源给
$$
                0\le D(\sigma_x,\sigma_y)
                           \le\min(A_x B_y,A_yB_x).
$$
若 $|x-a|\le r$，先对 $y$ 用第二项求和；$|y-a|\le r$ 对称处理；若 $|x-y|\le r$，先对同一 $x$ 附近的 $y$ 用第一项。所去三类总费至多 $C(1+r)^2L$。选充分小的固定 $c_0$，取 $r=c_0\sqrt{\log b/L}$，仍有
$$
 \sum_{\substack{x,y\in P_-\\
       |x-a|,\,|y-a|,\,|x-y|>r}}
       \frac{-\kappa_4(\sigma_a,\sigma_v,\sigma_x,\sigma_y)}{2g}
                      \ \ge\ c_1\log b .                              \tag{9}
$$
在有限面行和分支，三个同面真站因而可强制彼此相距 $c\sqrt{\log b}$，第四端始终在相对面中心。这里仍是面和按端间磁二点归一，尚未把它变成固定远体窗的归一四阶。[有限自由盒的横向反射比较 (5)–(6)](free-film-face-flow.md)

必要时弱场本身也可从探针附近移走。对任意 $B\subset P$，真实正磁化的增域单调性和 GHS 给
$$
 0\le\Phi_K(t\mathbf1_P)-\Phi_K(t\mathbf1_{P\setminus B})
       \le |B|\min(t,t^2 L_P),\quad
       L_P=\max_{x\in P}\sum_{y\in P}G_H(x,y).
$$
逐 $x\in B$ 积分时两种删域磁化之差至多为完整膜满场磁化，后者至多 $\min(1,t L_P)$。于是 (5) 的右边只需再乘 $\exp[2|B|\min(t,t^2L_P)]$。例如 $L_P=O(1)$、$t=A/\sqrt{\log b}$，取足够大的固定 $A$ 后，可同时去掉以两探针为心、半径 $c_2\sqrt{\log b}$ 的整面圆盘，$c_2>0$ 足够小，剩余场仍令截断二点至多为 $g/2$。
