# 在钉正的磁化固定时接回体磁腿

在三维最近邻、精确临界、零场原格，记 $h_b=u_b/b^3$、$q(j)=G(0,je_3)$。令 $v=(0,0,b)$，$P_a=[-a,a]^2\times\{0\}$，$\mathbb H^+=\{x_3\ge0\}$ 为上方真自由半空间。记
$$
 m_b(L)=\langle\sigma_v\rangle_{\mathbb H^+,\,P_L=+}.
$$
只在有限方片 $P_L$ 钉正，超过方片的壁仍自由，外体始终零场。以 $b_+(j)$ 表正壁立方中心磁化，取 $L\ge8b$。在三维全高斯的剩余分支，对于每个小的固定 $\epsilon>0$ 有
$$
 \frac{h_b}{m_b(L)^2}
    \left(\frac{[q(3b)-b_+(\lfloor L/4\rfloor)^2]_+}{h_b}\right)^3
                  \le C_\epsilon d_{Cb}^{\,1/3-\epsilon}.           \tag{1}
$$
$C$ 是覆盖 $P_b,v$ 的固定体窗倍径，独立于 $L$。若对全部 $1/b\le s\le1$ 有 $u_{\lfloor sb\rfloor}/u_b\le C_0s^a$、$a>1$ 固定，上界可取 $C_{\epsilon,C_0,a}d_{Cb}^{\,1-\epsilon}$。其推论之一是在 $q(3b)\ge c_0h_b$ 的尺度上，只须证明一张有限正片的 $m_b(L_b)\le C_1\sqrt{h_b}$，便排除全高斯。这里 $L_b$ 由两点及正盒磁化选至首次满足 $L\ge8b$、$b_+(\lfloor L/4\rfloor)^2\le q(3b)/2$ 即可。在全高斯分支它是 $b^{1+o(1)}$；任意固定 $\eta>0$ 的 $L=\lceil b^{1+\eta}\rceil$ 对大 $b$ 也够。

## 接回原键时哪个磁响应固定

在 $P_L$ 的正下方接回下半空间，只有穿过该方片的原来竖键取 $c=\beta_c$，其它穿面键仍断开，所得零场图记为 $D_L$。内部左右格键都原样保留。$\widehat\Phi_b(L)=G_{D_L}(v,\sum_{x\in P_b}\sigma_x)$ 是接回后在**小片**上的线性响应。所有 $P_L$ 站一旦钉正，两个半空间的剩余配分严格分解。于是
$$
 \langle\sigma_v\rangle_{D_L,\,P_L=+}=m_b(L),\qquad
 \sup_{t\ge0}\langle\sigma_v\rangle_{D_L,t\mathbf1_{P_b}}\le m_b(L).
                                                                         \tag{2}
$$
对每个 $x\in P_b$，包含 $x,v$ 及其各自半径 $\lfloor L/4\rfloor$ 邻域的公共内域可与全部缺键分开。自由内域的两点用 GKS 从下比较，条件于其外的全格两点至多为该自由腿加上两探针全正局部磁化的乘积。因而
$$
 G_{D_L}(v,x)\ge G(v,x)-b_+(\lfloor L/4\rfloor)^2,\qquad
 \widehat\Phi_b(L)\ge |P_b|[q(3b)-b_+(\lfloor L/4\rfloor)^2]_+.     \tag{3}
$$
使用的 $G(v,x)\ge q(3b)$ 是原格对角镜比较。邻域可取两座局部盒之并再加其它不触缺键的站；两探针各自至人工边界的距离只需 $\lfloor L/4\rfloor$。几何取整可将局部盒外围再加一层，$L\ge8b$ 留有裕量。以上均可先在足够大的有限自由宿主再取极限。[局部域与正壁磁化平方的比较 (1)](field-bridge-return.md) · [真实平衡壁的磁量 (2)–(4)](single-wall-magnetic-screening.md)

在 $D_L$ 用普通磁路的饱和不等式，得
$$
 -\kappa_{4,D_L}(\sigma_v,S_b,S_b,S_b)
              \ge 6e^{-2}\frac{\widehat\Phi_b(L)^3}{m_b(L)^2},
       \qquad S_b=\sum_{x\in P_b}\sigma_x.
$$
把零场图增到原全格，逐槽负四阶只增。此后四磁槽的几何支撑只是 $v$ 和三份 $P_b$。按真实近对扣除、把四个槽厚化并作共同平移，原全格左侧除以 $b^6h_b^2$ 的上盖就是 (1) 右边。该上盖只用原全格与这四个小支撑，对补回键的 $L$ 没有费用。代 (3) 即证 (1)。在全高斯下 $q(3b)=b^{-3/2+o(1)}$、$b_+(L)^2\le L^{-3/2+o(1)}$，给 $L_b$ 的尺度。所有局部体窗始终按原全格自由态归一。[实际磁化饱和 (9)–(10)](nested-face-return.md) · [三面一体四磁槽的原体窗上盖 (12)–(13)](surface-four-spin-transport.md)

## 选择下一项独立估计

原自由立方的充分量 $T_b=\Phi_b^3/(u_b^2 m_b^2)$ 可写为
$$
       T_b=\left(\frac{\Phi_b}{b^2h_b}\right)^3\frac{h_b}{m_b^2}.
                                                                         \tag{4}
$$
三个同面磁端各带一次壁磁腿相对于体磁腿的份额。按普通自由边界的物理标度，体自旋维数约 $x_\sigma=0.518$，表面自旋维数约 $x_1=2-0.7374=1.263$。若将该标度用于固定宽高比的盒，预测 $\Phi_b$ 具有幂 $2-x_\sigma-x_1$、$u_b$ 具有幂 $3-2x_\sigma$、钉正一面的 $m_b$ 具有幂 $-x_\sigma$。故 (4) 的预测幂为 $3(x_\sigma-x_1)\simeq-2.23$。这些是有限尺寸标度预期，用于判断研究方向。直接追求自由盒 $T_b$ 有正常数下盖，在物理数值上没有支撑。将外部原键接回只提升未钉正的磁响应，(2) 使钉正代价固定；(1) 因而把余下问题交给一张有限正片在深部的实际磁化。若改攻同一真实壁的条件保留率或单次翻号总响应，[同面及深部读数 (9)、(13)–(14)](single-wall-magnetic-screening.md)亦能直接回到原四点。[Deng、Blöte、Nightingale 的普通表面磁指数](https://arxiv.org/abs/cond-mat/0504173) · [三维 Ising 的体–壁关联与单点标度](https://arxiv.org/html/2502.14965v1) · [体自旋维数与正边界数据](https://arxiv.org/abs/2508.20854)

此前整面等温线在双侧慢变支已表明，给无限整面一个由方差指定的弱场，远点磁化除以 $\sqrt{h_b}$ 须发散。本处 (1) 对振荡允许取同一真实好半径，在原自由半空间只需钉住一张大小可由格数据确定的有限片，并给出与原四阶同尺度的幂次比较。尚缺这张正片的独立磁化上盖，或一列实壁条件影响的反向界。[已有整面弱场的体内响应 (4)–(7)](magnetic-plane-isotherm.md)

## 同一张有限面片只加真实的有限正场

还可将接键剂量 $s$ 与真实正场放到同一段参数上。允许 $0<s\le c$，将接往下半空间的那一批竖键取 $s$，记此图为 $D_{L,s}$。设
$$
 \Phi_s=G_{D_{L,s}}(v,S_b),\qquad
 M_s=\langle\sigma_v\rangle_{\mathbb H^+,\,s\mathbf1_{P_L}},
 \qquad V_s=-\kappa_{4,D_{L,s}}(\sigma_v,S_b,S_b,S_b).
$$
对任一 $t>0$，在 $D_{L,s}$ 给定下半空间。其每个实际邻站发给 $P_L$ 的场至多为 $s$，加上仅在 $P_b$ 施的场 $t$ 后，GKS 的正磁化比较及 GHS 的割线单调给
$$
  \langle\sigma_v\rangle_{D_{L,s},t\mathbf1_{P_b}}
       \le \langle\sigma_v\rangle_{\mathbb H^+,(s+t)\mathbf1_{P_L}}
       \le (1+t/s)\,M_s .                                              \tag{5}
$$
上式第一步对任意有号外部条件用自旋单调性。另一方面，开普通 $vS_b$ 路后的磁功平方剂量上盖及 Jensen 给同一磁化至少为 $t\Phi_s\exp[-t^2 V_s/(6\Phi_s)]$。当 $\Phi_s>eM_s/s$ 时，取 $t=eM_s/(\Phi_s-eM_s/s)$；否则保留 $V_s\ge0$。由此在每个实际接键参数上有
$$
       V_s\ \ge\ \frac6{e^2}\Phi_s
                        [\,\Phi_s/M_s-e/s\,]_+^2 .                    \tag{6}
$$
所以 (1) 的三维体窗右侧还上盖 $c'\Phi_s[\Phi_s/M_s-e/s]_+^2/u_b^2$，$L$ 可变化、$s$ 可看完各尺度的确定性实量再选择。特别取 $s=c$、$L=L_b$、$q(3b)\ge c_0h_b$ 时，全高斯反设已有 $\Phi_c\gtrsim b^2 h_b=b^{1/2+o(1)}$；$M_c\le1$，(6) 中减去的固定项可以吸收。因此在这列半径上，全高斯要求
$$
 \frac{M_c}{\sqrt{h_b}}
             \ge c_{\epsilon,c_0}\, d_{Cb}^{-1/6+\epsilon}.            \tag{7}
$$
有上述易感率短距包络时指数可换成 $-1/2+\epsilon$，每个固定充分小的 $\epsilon>0$ 均可。$M_c$ 只读**一份真自由半空间**，其内在有限面片上给定大小恰为原单键耦合的场。证明 (7) 的正常数反向上盖便可闭合。$\Phi_c$ 的体磁供应可由 (3) 取得；(7) 中有待独立估计的，是回到原自由半空间以后有限面片所致的深部磁化。

用 (7) 时确有充足的可用尺度。在全高斯剩余支，对于足够小的固定 $c_0>0$，满足 $q(3b)\ge c_0 h_b$ 的二幂 $b$ 占正下比例。在任何 $N^\alpha\le b\le N$ 的二幂段也如此，$0<\alpha<1$ 固定。事实上 $u_{6b}-u_{3b}\le C b^3 q(3b)$，由壳上 MMS 直接得到。若 $\log(u_{6b}/u_{3b})$ 超过一个固定正阈值，这就强制 $q(3b)\ge c_0 h_b$。这些对数增量有固定上盖，且在上述二幂段的平均趋于 $(3/2)\log 2$，由 $u_b=b^{3/2+o(1)}$ 望远镜。取较小阈值便得正比例。若只在另选的一列得 $M_c$ 上盖，还须使它与这些真实好半径配准。
