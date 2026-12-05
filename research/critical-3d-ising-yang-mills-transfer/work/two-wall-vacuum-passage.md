# 两枚不同的普通真空根穿过同一厚膜

在三维精确临界无限自由格，取同一份普通双无源电流。以 $\Pi_j$ 表第 $j$ 张平行坐标站面，$p_b=P_{00}(C_{(0,b)}\cap\Pi_0\ne\varnothing)$，$h_R=u_R/R^3$。若全部原磁场切向高斯，取任一 $G(0,\lfloor Rv\rfloor)/h_R$ 在穿孔紧集趋于非零连续正径向核的序列。存在固定 $\delta,c>0$，使在每个充分大的该列 $R$，至少一半的整数 $b\in[R,2R]$ 有如下实际报告。置 $l=\lfloor\delta R\rfloor$、$x=(0,-b)$、$y=(0,b)$，
$$
 P_{00}\{C_x\ne C_y,\ C_x\cap\Pi_{+l}\ne\varnothing,\
                         C_y\cap\Pi_{-l}\ne\varnothing\}
          \ \ge\ c h_R^2 .                                             \tag{1}
$$
因而两枚不同的原根各自贯穿整个 $[-l,l]$ 膜。两端锚及膜事先给定；只对满足下文确定性单臂增量界的深度作结论。横向触点未经限定。此结论使[同一格面上的两不同根 (7)](local-vacuum-magnetic-kernel.md)中的两根真正从相反方向越过一段宏距。

## 只在第二道面后方恢复第一根

沿正方向的单臂 $p_j$ 对深度递减，且 $q(2j)\le p_j\le4q(2j)$。令 $\mathcal E_{b,0}$ 为两不同根各碰 $\Pi_0$，$\mathcal E_{b,l}$ 为 (1) 的事件。任何自由有限图只要所示切面确实分隔两侧，在单根揭示后可用下述比较。在无限齐次原格，它给
$$
 P_{00}(\mathcal E_{b,l})\ \ge\ P_{00}(\mathcal E_{b,0})
                    -2(p_b-p_{b+l})p_{b-l},\quad 0<l<b .             \tag{2}
$$
在 $x$ 根到 $\Pi_0$ 却没有到 $\Pi_{+l}$ 的报告中，其全部站 $K$ 位于 $\Pi_{+l}$ 的开左侧。若 $C_y$ 与它不同，冻结整份 $K$ 的整数后，$y$ 根属于删域 $D=H-K$ 的自由双无源；要碰 $\Pi_0$ 须先碰 $\Pi_{+l}$。任取 $y$ 一岸的开半空间内完全不碰 $\Pi_{+l}$ 的连通站集 $L$。其内部双真空权 $w_y(L)$ 在 $D,H$ 相同，且
$$
 P^{D}_{00}(C_y=L)=w_y(L)(\mathcal Z_{D-L}/\mathcal Z_D)^2
                        \ \ge\ P^H_{00}(C_y=L).
$$
将孤立的 $K$ 站先放回，然后逐键恢复。所恢复的键均与 $L$ 不相交；每次对数配分比的导数是删 $L$ 图与完整图对同一键的能量之差，GKS 给非正。对 $L$ 求和取补就有 $P^{H-K}_{00}(C_y\cap\Pi_{+l}\ne\varnothing)\le p_{b-l}$。第一根的未延伸概率准确为 $p_b-p_{b+l}$。交换两岸给 (2)。这里的单调性只用于目标面另一岸的改键，未对一般双电流连通事件使用单调性。固定尺度有限盒先耗尽，普通根到无穷远的概率由原单面镜像上盖消去；给有限的 $K$ 后，单站对连通的上盖 $G_{H-K}(y,z)^2\le G_H(y,z)^2$ 在半径 $n$ 的球面求和为 $n^{-1+o(1)}$，足以传递删域的报告。

在所选磁列，用[原单面的有限尺度公式 (7)](local-vacuum-magnetic-kernel.md)有 $P_{00}(\mathcal E_{b,0})\ge p_b^2-o(h_R^2)$，对 $R\le b\le2R$ 一致。若一致性失败，取 $b/R$ 收敛的子列，原穿孔紧集的协方差收敛仍可支持以该深度为心的固定小磁窗，再令窗宽趋零即矛盾。同样在 $R/2\le j\le3R$ 有 $c_0 h_R\le p_j\le C_0 h_R$。由 $\sum_{b=R}^{2R}(p_b-p_{b+l})\le l p_R$，除去至多 $R/2$ 个深度，$p_b-p_{b+l}\le 2l p_R/R$。选择固定 $\delta$ 使 $4\delta C_0^2<c_0^2/2$ 即得 (1)。在任一预给深度，若其实测的 $(p_b-p_{b+l})p_{b-l}$ 足够小，直接用 (2) 即可。

## 两张真实格面决定完整壁预测的法向谱

令 $x$ 距近面 $\Pi_0$ 为 $b$，位于负岸。取原自旋中 $\Pi_0,\Pi_{2l}$ 两层的壁号 $\eta_0,\eta_{2l}$，横坐标逐站配对。用[单壁公式 (5)–(6)](local-vacuum-magnetic-kernel.md)的 $m_x,\ell_K$ 及 $p_K=P_{00}(C_x=K)$，只取完全在开负岸的 $K$，置
$$
 v_b(\eta)=\left(m_x(\eta),\{\sqrt{p_K}[\ell_K(\eta)-1]\}_K\right).
$$
其各分量均值为零，$E\|v_b\|^2=p_b$。在另一份原**单**无源电流中沿 $\Pi_l$ 折叠，记 $\mathcal M_{b,l}$ 为 $x$ 的折叠分量碰 $\Pi_0$ 却不碰折叠壁 $\Pi_l$。有精确式
$$
 \frac12 E\|v_b(\eta_0)-v_b(\eta_{2l})\|^2
       =P_{\rm fold}(\mathcal M_{b,l}),\qquad
 0\le p_b-p_{b+l}\le P_{\rm fold}(\mathcal M_{b,l}).                  \tag{3}
$$
给两层实际壁号，由 Markov 性，$\ell_K(\eta_0)\ell_K(\eta_{2l})$ 的均值是同时删除 $K$ 和它关于 $\Pi_l$ 的镜像后的配分比 $\mathcal Z_{-K-\vartheta_l K}\mathcal Z/\mathcal Z_{-K}^2$。乘以 $p_K$ 就是这份单电流的折叠根恰为 $K$ 的权。求和给避开近面的概率。另有 $E m_x(\eta_0)m_x(\eta_{2l})=q(2b+2l)$，恰为折叠根真正触折叠壁的概率。展开平方即得第一式。对每个不碰折叠壁但碰近面的 $K$，沿 $\Pi_l$ 的反射 Cauchy 给 $\mathcal Z_{-K-\vartheta_l K}\mathcal Z/\mathcal Z_{-K}^2\ge1$。原双无源单根报告不大于同 $K$ 的折叠权，这给第二式。[原单真空折叠与自由余域](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)

揭去触 $\Pi_l$ 的全部折叠分量后，余域 $D$ 中是双自由真空。在 $\mathcal M_{b,l}$ 至少有一个 $w\in\Pi_0$ 与 $x$ 同属余域分量。于是
$$
 P_{\rm fold}(\mathcal M_{b,l})
 \le\sum_{w\in\Pi_0} E G_D(x,w)^2
 \le\sum_{w\in\Pi_0}G_{\mathbb H_l}(x,w)
                 [G(x,w)-G(x,\vartheta_l w)]
 \le C q(\lfloor c b\rfloor) l A_b .                                  \tag{4}
$$
$\mathbb H_l$ 是折叠壁内侧的未挖洞自由半空间；中步用 $E G_D=G-G\vartheta_l$。最后一项中的 $A_b$ 为[原层磁两点的法向两格差行和 (7)–(9)](single-wall-magnetic-screening.md)，镜差沿 $l$ 个两格增量展开，$A_j$ 单减。若全高斯，右端为 $l b^{-2+o(1)}$。在每个合格的 $b$，(2) 因而可直接取任意 $l\le b^{1/2-\epsilon}$，不再选择深度。沿 (1) 的比例厚度则用单臂的望远镜节省。式 (3)–(4) 也给真实法向转移的约束：$v_b$ 的各分量的谱相加、以 $p_b$ 归一后为概率；在 $E\ge b^{-1/2+\epsilon}$ 的权重趋零。这由 $l=1$ 的 $1-e^{-2E}$ 下盖及 $p_b\ge q(2b)$ 得到，奇磁通道和全部偶似然通道共用一份预算。

## 改一个真实壁号的全部磁与似然损失

任给有限半图的实场 $h$，允许混号，取一枚 $x$。定义 $u_K(h)=\sqrt{w_x(K)}\,\mathcal Z^h_{-K}/\mathcal Z^h$，删掉的站同时去掉其场；无场固定壁号的表示中，其它外场边按原样保留。两源换色给 $\sum_K u_K^2=1-m_x(h)^2$。任意站 $w$ 满足
$$
 (\partial_{h_w}m_x)^2+\sum_K(\partial_{h_w}u_K)^2
                 =\sum_{K\ni w}u_K^2 .                               \tag{5}
$$
为证，将场再加 $s$，写 $t=\tanh s$、$m=m_w(h)$、$M=E_h(\sigma_x\sigma_w)$。把单位球恒等式乘 $(1+tm)^2$，右侧变为 $(1+tm)^2-(m_x+tM)^2$。左侧在 $w\notin K$ 的项为 $u_K^2(1+t m_w^{-K})^2$，在 $w\in K$ 的项为 $u_K^2(1-t^2)$。比较三个系数，用 $\partial_{h_w}u_K=u_K(m_w^{-K}-m)$（缺站置 $m_w^{-K}=0$）即得 (5)。

回到平衡壁，$u_K(\beta_c\eta)=\sqrt{p_K}\ell_K(\eta)$，$w$ 是被翻壁号的内侧邻站。考虑两份端点间真实单场插值 $h_w\in[-\beta_c,\beta_c]$。每个 $u_K^2$ 在这一有界区间内只变常数倍，由归一配分单场变化逐项得到。对 (5) 沿场积分并用 Cauchy，得到该壁站一次热浴对 $v_b$ 的均方改变量至多为 $C E\sum_{K\ni w}u_K^2$。由同一份单真空折叠，后者就是 $E G_D(x,w)^2$，$D$ 这次是 $\Pi_0$ 的实际折叠余域。求和即 (4) 中的一格宽镜差估计（远端距第一内层 $b-1$）。

具体地，在两份独立平衡壁号 $\eta,\zeta$ 的任意有限预定站集各跑率一平衡热浴，$T_x$ 取[原两根的壁预测 (6)](local-vacuum-magnetic-kernel.md)。对 $b\ge2$ 和任意 $t>0$，
$$
 E\sup_{0\le s\le t}
      |\sqrt{T_x(\eta_s,\zeta_s)}-\sqrt{T_x(\eta_0,\zeta_0)}|^2
 \le C t\sum_{w\in\Pi_1^{\rm in}}G_{\mathbb H}(x,w)
                         [G(x,w)-G(x,\vartheta w)]
 \le C t q(\lfloor c b\rfloor) A_{b-1}.                              \tag{6}
$$
$\Pi_1^{\rm in}$ 表壁内侧相邻层。$\sqrt{T_x}$ 是向量 $(m_x(\eta),m_x(\zeta),\{u_K(\eta)-u_K(\zeta)\}_K)$ 的范数除以 $\sqrt2$，故上述壁站 Dirichlet 预算控制其真实热浴。正、反向鞅分解及 Doob 不等式给全过程上盖，常数与更新区面积无关。[可逆平衡壁热浴的最大变化 (3)–(4)](extreme-wall-prediction.md)

三维全高斯时，(6) 的右边至多 $t b^{-2+o(1)}$，而 $E T_x=p_b=b^{-3/2+o(1)}$。因而对 $t\le b^{1/2-\epsilon}$，完整两壁命中预测的平方根在其均方单位上稳定。这里控制了磁化平方以外的全部删域似然。式 (1) 的两根可在厚膜内保持不同分量；这些估计尚未迫使它们在原格相遇。
