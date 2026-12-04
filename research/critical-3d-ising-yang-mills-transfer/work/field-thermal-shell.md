# 定磁化热容与两枚平行热键的空间距离

在三维最近邻、单位耦合 Ising 模型取真实均匀正场 $h$，它直接进入 Gibbs 指数。写 $m=m_\beta(h)$、$\chi_h=\partial_hm_\beta(h)$、$S_\beta(h)=m_\beta(h)/h$。每站压强为 $p$，能量取 $\mathcal E=\partial_\beta p$，$C=\partial_\beta\mathcal E$。沿同一真实磁化的逆场曲线求导所得热容记为 $C^{\rm fix}$。压强的混合偏导给 $C^{\rm exc}:=C-C^{\rm fix}=(\partial_\beta m)^2/\chi_h$。在同一 $(\beta,h)$，这个差受两枚平行近邻键的空间协方差约束。[定磁化热容恒等式与磁割线 (15)](thermal-field-amplitude.md#两个正场端点与定磁化热容)

## 同温的热层与磁层

取 $e_1$ 为层的法向，在每一层测切向键 $E_x=\sigma_x\sigma_{x+e_2}$。记
$$
 A_n=\sum_{x_1=n}\operatorname{Cov}(E_0,E_x),\qquad
 P_n=\sum_{x_1=n}\operatorname{Cov}(\sigma_0,\sigma_x),\qquad
 D_n=\sum_{x_1=n}\operatorname{Cov}(E_0,\sigma_x),\qquad n\in\mathbb Z.
$$
各项非负，且 $\sum_nP_n=\chi_h$、$3\sum_nD_n=\partial_\beta m$。因子三来自每站三个无向近邻键的平移类。逐个法向格距均有
$$
                  D_n^2\le A_nP_n,\qquad D_n\le 2mP_n.                 \tag{1}
$$
为证首式，在第零层同一大方片内分别求中心化切向键和与中心化自旋和。在平面 $x_1=n/2$ 的反射正形式中对二者用 Cauchy–Schwarz。两端支撑于同一侧，整键也在原观测层内；偶数 $n$ 用过站反射，奇数 $n$ 用过键反射。三项均除以原方片面积，再送片宽至无穷，每个位移的重叠份额趋于一。$n=0$ 时是同层通常的协方差比较，负 $n$ 由对称性给出。第二式是逐站 GHS 的 $\operatorname{Cov}(E_0,\sigma_x)\le m[\operatorname{Cov}(\sigma_0,\sigma_x)+\operatorname{Cov}(\sigma_{e_2},\sigma_x)]$，沿整层求和后两项相同。可先固定有限方片在反射对称宿主中耗尽。固定严格正场的截断相关可和，正场唯一态和铁磁不等式给出上述无限格读数。[格点反射与两点比较，§5.1](https://arxiv.org/html/1912.07973v4#S5.SS1) · [正场及纯相截断关联的指数衰减](https://arxiv.org/abs/1808.00439)

令 $P^{\le s}=\sum_{|n|\le s}P_n$、$A^{>s}=\sum_{|n|>s}A_n$，其中 $s\ge0$ 为整数。远层使用 (1) 首式并对 $n$ 作 Cauchy–Schwarz，近层使用次式，得到
$$
 \sqrt{C^{\rm exc}}
    \le \frac{3}{\sqrt{\chi_h}}\sum_n\sqrt{A_nP_n},\qquad
 \partial_\beta m\le 6mP^{\le s}+3\sqrt{\chi_h A^{>s}}.              \tag{2}
$$
首式保留每一层的位置。若把 $(A_n)$ 和 $(P_n)$ 分别归一成概率，两分布平方根乘积之和的平方，上盖 $C^{\rm exc}/(9\sum_n A_n)$。分母只含同方向热键。定场热容 $C$ 本身还计不同方向的热键对。

在次式保留近层原有的 $m$ 因子，用 $\chi_h\le S_\beta(h)$ 得
$$
 \partial_\beta\sqrt{S_\beta(h)}
   \le 3P^{\le s}\sqrt{S_\beta(h)}+\frac{3}{2h}\sqrt{A^{>s}}.
$$
取任意温段 $[\beta_0,\beta_1]$，$h>0$ 全程固定，允许逐温选择可测的整数 $s=s(\beta)$。积分给
$$
 \sqrt{S_{\beta_1}(h)}\le
  \exp\!\left(3\int_{\beta_0}^{\beta_1} P^{\le s(\beta)}\,d\beta\right)
  \left[\sqrt{S_{\beta_0}(h)}+
      \frac{3}{2h}\int_{\beta_0}^{\beta_1}\sqrt{A^{>s(\beta)}}\,d\beta\right]. \tag{3}
$$
这把 (15) 中的热容差落实到同一个正场中的两种空间读数，允许近邻热键的短距离协方差很大。

## 由临界两点选场和截止距离

令 $c=\beta_c$，假设原零场轴向两点在全部大距离满足 $G_{c,0}(0,re_1)\asymp r^{-3/2}(\log r)^a$，$a>0$。记 $U=u_R=\sum_{Q_R}G_{c,0}$、$J_R=U^2/R^3\asymp(\log R)^{2a}$。取固定非负光滑宽窗 $F_R$，$V_R=\operatorname{Var}_{c,0}F_R\asymp R^3U$。固定 $0<b\le1$、$0<\varepsilon<1$，选整段共用的自然场 $h=b/\sqrt{V_R}$。无序温度 $\beta_w$ 由 $\chi(\beta_w,0)=w=\varepsilon U$ 确定，写 $T=(c-\beta_w)U$。这个选择给 $S_{\beta_w}(h)\le\varepsilon U$。真实热钟还给 $T\lesssim_{\varepsilon}(\log R)^{2a+1}$，所以可取趋于无穷的下述截止。[自然场与半径的配准 (8a)](thermal-field-amplitude.md#在等温线记录上逐枚剔除承担四阶的零点) · [无序侧实际温宽 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

给定任意无界半径列，选非负整数 $s_R$ 满足 $(1+s_R)T/R\to0$。若沿此列在上述真实 $(\beta,h)$ 上有
$$
         R^{3/2}\int_{\beta_w}^{c}\sqrt{A^{>s_R}_{\beta,h}}\,d\beta
                      =O(1),                                         \tag{4}
$$
则 $S_c(h)=O(U)$，原临界零场磁化有非高斯标度子列。因此全高斯要求对每条这样的半径和截止列，(4) 的左端趋于无穷。

证明时先固定 $K>\varepsilon$。在 $S_\beta(h)$ 首次达到 $KU$ 以前，$\chi_h\le KU$，而各法向层一致满足 $P_n\le C(1+K)U/R$。确实，按横向距离分壳，$R$ 以内可由零场临界两点上盖，面行和为 $O(R^{1/2}(\log R)^a)=O(U/R)$。横向半径 $r\ge R$ 的一个二幂面环的截断磁量至多是 $C/r$ 倍同温同场的一个相邻体环磁量。这里用 MMS 从上比较面环各站、从下比较较小固定比例的体环，两侧均从原两点减去同一个 $m^2$。不同二幂体环的重叠有界，故外部至多 $C\chi_h/R$。[正体场的面行和及体外腿](plane-energy-tail.md)

于是 (3) 的近层指数在整段停止前为 $O_K((1+s_R)T/R)=o(1)$。设 (4) 的统一上界为 $B$，利用 $h\sqrt U\asymp_b R^{-3/2}$，(3) 的方括号除以 $\sqrt U$ 至多为 $\sqrt\varepsilon+C_b B$。先据此选 $\sqrt K>2(\sqrt\varepsilon+C_b B)$，再沿半径送极限，磁割线就不能达到 $KU$。这证得 $S_c(h)=O(U)$。最后按临界同场割线选原零场匹配半径。正对数幂包络使此半径至多为 $R$ 的固定倍数，而 $R^3 h m_c(h)=R^3 h^2S_c(h)=O(1)$，由原磁功下界得到非高斯子列。[先给真实场再配准原半径 (2a)](field-scale-matching.md#先指定真实外场的全部取值)

例如在一列 $T\le C(\log R)^\tau$ 的半径上，固定 $\tau\ge0$、$\eta>0$，取 $s_R=\lfloor R/(\log R)^{\tau+\eta}\rfloor$。只要该真实温段中有
$$
 \frac{1}{c-\beta_w}\int_{\beta_w}^{c} A^{>s_R}_{\beta,h}\,d\beta
                    \le C'(\log R)^{2a-2\tau},                     \tag{5}
$$
便有 (4)。其平方由 Cauchy–Schwarz 至多为 $R^3(c-\beta_w)^2$ 乘 (5) 的左端，而 $R^3(c-\beta_w)^2=T^2/J_R$。即便短距热协方差总和达到原平方泡的 $(\log R)^{2a+1}$ 量级，(5) 仍能闭合。一般三维原模型中，超过此法向距离的同向键能相关是否受 (4) 的积分预算控制，仍待证明。
