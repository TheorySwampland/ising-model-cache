# 两个真实暖温之间的长度增长和磁谱底权重

三维最近邻零场原自由态，$c=\beta_c$、$\delta=c-\beta$、$m_\beta=1/\xi_\beta$、$v=\chi_\beta$。取 $0<\beta<c$，用同一轴向正转移谱
$$
 H_j=\sum_{z\in\mathbb Z^2}G_\beta(je_1+z)
       =\int e^{-|j|E}\nu_\beta(dE),\qquad
 Z_\beta=\nu_\beta(\{m_\beta\}),\qquad
 P_\beta=Z_\beta\coth(m_\beta/2)/v .
$$
$P_\beta$ 是单个最低奇极点实际承担的易感率份额。令 $b_0(\beta)=\partial_\beta v/(6v^2)$ 为最近邻两原源在零倾斜磁端取样下的分离率。以下在 $rG_c(re_1)\to0$ 时证明新的两温上盖；全高斯所余的一般振荡边际满足这个条件。

存在只依原格、随 $\beta_1\uparrow c$ 趋零的 $\omega(\beta_1)$，使 $\beta_1<\beta_2<c$ 有
$$
 \log\frac{\xi_{\beta_2}}{\xi_{\beta_1}}
   \le C\omega(\beta_1)\int_{\beta_1}^{\beta_2}v_\gamma P_\gamma\,d\gamma
    =\frac{C\omega(\beta_1)}6
       \int_{v_1}^{v_2}\frac{P_{\beta(w)}}{b_0(\beta(w))}\,\frac{dw}{w}.
                                                                        \tag{1}
$$
这里 $\beta(w)$ 按实际易感率取温。故若所有临界子列高斯，则
$$
 \lim_{v\to\infty}\frac{1}{\log v}
               \int_{v_0}^v\frac{P_{\beta(w)}}{b_0(\beta(w))}\frac{dw}{w}
                       =+\infty .                                     \tag{2}
$$
沿一列前缀有界就排除此热谱历程。特别，设 $B_\beta=\sum_z G_\beta(0,z)^2$，如果原极点只承担 $O(1/B_\beta)$ 的易感率份额于全部充分晚温度，则与全高斯不相容。该检验不指定 Binder 缺口的速率，也允许极点以外有任意多磁量。

## 局部真接通对全部正指数源一致

令 $K_\beta(p)=\sum_x e^{p x_1}G_\beta(0,x)$、$c(p)=4+2\cosh p$，$0\le p<m_\beta$。以权 $e^{p (e\cdot e_1)}/c(p)$ 抽一枚有向最近邻步 $e$，独立以 $e^{p x_1}G_\beta(0,x)/K_\beta(p)$ 抽 $X,Y$。给 $(-X,0)$、$(e,e+Y)$ 各一份真整数源，记两根在实际并支撑中的分离率为 $b_\beta(p)$。两个外端相对各自近根向相反方向倾斜。曾有固定温度的准确恒等式
$$
 -\partial_\beta K_\beta(p)^{-1}=c(p)b_\beta(p),\qquad
 -m'_\beta=c(m_\beta)Z_\beta b_\beta^\circ
                                                          \quad\text{a.e.}       \tag{3}
$$
$m$ 在紧无序温带局部 Lipschitz。$b_\beta^\circ$ 是 $h\downarrow0$ 时 $h^{-1}\lim_{p\uparrow m_{\beta+h}}\int_{\beta}^{\beta+h}b_\gamma(p)d\gamma$ 的极限。固定真实温度的 OZ 留数、正指数源和热微分给 (3)，这两个等式本身不含新的近临界一致性。[原磁留数、真实双源热微分与两温积分 (1)、(3)–(5)](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md)

在满足 $rG_c(re_1)\to0$ 的分支，临界相邻两 IIC 的实际并图几乎必有一条有限路接通两近根。给任意 $\eta>0$，先把见证限制在一枚固定格盒，使临界 IIC 的该局部接通率至少 $1-\eta$。Panis 的一致混合结论在其证明式 (3.8) 明确适用于所有足够近临界的 $\gamma$ 和所有落在另一固定盒外的源端。于是对每个方向 $e$，只要两个外端均在 $Q_N$ 之外，这个局部接通在真 $\gamma$ 源律中有概率至少 $1-2\eta$。$N$ 可随见证先固定。另一方面，每个倾斜外端留在固定盒内的概率至多 $C_N e^{(N+1)m_\gamma}/\chi_\gamma$，因为翻号对称和平移给 $K_\gamma(p)\ge v_\gamma$。该上盖在 $0\le p<m_\gamma$ 一致趋零。因此
$$
 \omega(\beta):=\sup_{\beta\le\gamma<c}\,
                  \sup_{0\le p<m_\gamma}b_\gamma(p)\longrightarrow0,
 \qquad b_\beta^\circ\le\omega(\beta)\quad\text{a.e.}                \tag{4}
$$
这里使用有限路径事件；不需要把无穷分离事件当成局部事件，也没有把零倾斜取样的收敛直接用于接近发散点的权。[两有源 IIC 的有限接通见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [Panis，定理 2.5 和式 (3.5)–(3.8)](https://arxiv.org/html/2406.15243v2#S3.SS1)

原磁层留数还可直接读作一条从第零层通往第 $N$ 层的真源加真空完整根，在远离两端的一层所占的平均站数极限。由 (3)–(4)，$0\le m_{\beta_1}-m_{\beta_2}\le C\omega(\beta_1)\int_{\beta_1}^{\beta_2} Z_\gamma d\gamma$。在实际质量每次减半的一段，单根的这一平均层足迹对真实温度的积分除以起温质量必须发散；这里无需用易感率给层足迹重新归一。[原长源的逐层一访 (1)](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md)

把 (3) 除以 $m$。$c(m) Z/m=C_m vP$，其中 $C_m=c(m)\tanh(m/2)/m\to3$。于是 (4) 给 (1)。若全高斯，原两点 $u_a=a^{3/2+o(1)}$，原暖 $v\le C u_{\lceil\xi\rceil}$，并有 $\log\xi=(2/3+o(1))\log v$ 和 $\log(1/\delta)=(1+o(1))\log v$。在 (1) 中先固定任意充分晚的起温，再送终温趋于 $c$，最后令起温趋于 $c$，即得 (2)。$b_0\ge c'/B_\beta$ 为实际磁易感率的微分下盖，故文首的整尾例子成立。[无序原磁长度、易感率及边际幂](../../critical-3d-ising-free-tangent/work/massive-pole-weight.md) · [原热斜率与平方泡](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

## 同一批物理温度上的两种极点下限

可用长度本身的增长取温，无须分别在两个热时钟选两列。令 $t=\log(1/\delta)$、$s=t+\log v$，置
$$
       A_\beta=\frac{P_\beta}{(\delta v)^{-1}+6b_0(\beta)} .
$$
两温变化的准确密度为
$$
             \frac{d\log\xi_\beta}{ds}=C_{m_\beta} A_\beta b_\beta^\circ
                                    \qquad\text{a.e.}                 \tag{5}
$$
确实 $ds/d\beta=1/\delta+6v b_0$。在全高斯剩余分支 $\log\xi_\beta/s\to1/3$。于固定起温至 $\beta$ 的前缀，以 $d\log\xi$ 取样并除以长度总对数增量。对每个固定 $K$，$A_\gamma\le K$ 的份额趋零：从晚起温 $\beta_0$ 开始，这些温度至多负担 $C K\omega(\beta_0)\Delta s$，早期有限磁长度的份额则消失。因此在这一真实量度下，以下两项**同时**依概率趋于无穷：
$$
        P_\gamma/b_0(\gamma),\qquad
        (c-\gamma)\chi_\gamma P_\gamma .                              \tag{6}
$$
(6) 不断言均匀选温或每一温度都满足同样下限。它给出实际温度列，其中 $B_\gamma P_\gamma\to\infty$；在正对数幂 $\alpha$ 支，$B_\gamma\le C[\log(1/(c-\gamma))]^{2\alpha+1}$。最后这个上盖由真实指数尾 $B_\gamma\le C B_{\lceil\xi\rceil}$ 及上述温长幂比较得到。因此 $(\log(1/\delta))^{2\alpha+1}P_\beta=O(1)$ 的整尾热谱历程也已排除。这里仍允许单极点份额趋零，先前仅知某些真实温度上 $P\ge v^{-o(1)}$。[同温磁量与指数尾 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 起温低能带限制下一温度的质量

另有不先取导数的原两点读数。取 $\beta_1<\beta_2<c$，$m_i=m_{\beta_i}$、$\lambda_i=2(\cosh m_i-1)$、$x=\lambda_2/\lambda_1$。在起温按 $\coth(E/2)\nu_{\beta_1}(dE)/v_1$ 取能量，$P_{1,L}$ 是 $2(\cosh E-1)\le L\lambda_1$ 的份额。置 $q=c(m_2)\omega(\beta_1)(\beta_2-\beta_1)v_1$。若 $x<1$、$L>1$，温度积分 (3) 及实际正转移给
$$
 \frac1q\le\frac{K_{\beta_1}(m_2)}{v_1}\le
       P_{1,L}\frac{1}{1-x}
         +(1-P_{1,L})\frac{1}{1-x/L}.                                 \tag{7}
$$
在温度积分中先取 $p<m_2$ 再令 $p\uparrow m_2$，冷端 $K_{\beta_2}(p)^{-1}\to0$；另一边来自 $K_{\beta_1}(p)/v_1$ 的真实核 $(1-2(\cosh p-1)/[2(\cosh E-1)])^{-1}$。例如 $L=2,q\le1/4$ 时，(7) 给 $1-x\le2qP_{1,2}$；$x=1$ 时该式自动成立。因此从任意晚起温只增 $K/v_1$ 的耦合、$K$ 任意固定，质量平方的相对下降至多为 $o(1)P_{1,2}$，只要终温仍无序。由 $\delta v\to\infty$，这段温程在剩余分支确实可取。(7) 亦可不依赖未知的收敛速度使用：把 $\omega$ 换成一仍对每个无序温对成立。要以本项在一倍相关长度上读出固定份额的极点，还须上盖其余低能带权，或独立估计 (1) 中的总极点供给。


## 两个靠近的实际温度已有相同限制

(6) 也能在移动温段读到。对每个固定 $0<p<q$，取温差从 $\delta^p$ 降至 $\delta^q$。无规则平方边际的真实长度和易感率幂给 $\Delta\log\xi\sim (2/3)(q-p)\log(1/\delta)$、$\Delta s\sim2(q-p)\log(1/\delta)$。因起温已趋于 $c$，(5) 在 $A\le K$ 部分所能支付的长度对数为 $o(\Delta\log\xi)$。故 (6) 对每个这样的整段都成立，也有 $\int vP\,d\beta/\log(\delta^p/\delta^q)\to\infty$。

在 $q_c(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$ 支，令 $L=\log(1/\delta)$。任给固定 $k>3\alpha+1$，两个实际温差取为 $\delta$ 与 $\delta/L^k$ 就已够：
$$
 \frac1{\log L}\int_{\delta/L^k}^{\delta}
                 \chi_{c-u}P_{c-u}\,du \longrightarrow\infty .        \tag{8}
$$
在同一温段正归一的 $d\log\xi$ 下，(6) 照常成立。于是若在一列这样的温段，极点只供给 $O(\log\log(1/\delta))$ 的磁积分，或以易感率时钟计 $P/b_0$ 的积分有同一上盖，便与全高斯不相容。这里可直接将 $P$ 改成包含这个极点的任何可测谱带的总易感率份额作为上盖检验。

证明只需已有真两点上下界。真实半方差窗给 $\xi_{c-\delta}\gtrsim\delta^{-2/3}L^{-\alpha/3}$。另一向，Duminil–Copin–Panis 下界在 $n\asymp\xi$ 处及 MMS 给 $\xi\lesssim v^{2/3}(\log v)^{\alpha/3}$。具体取 $u_{r_v}\asymp v$，该下界分母的轴腿和在 $r_v$ 以内至多 $C\sqrt{r_v}(\log r_v)^\alpha$，更远部分至多 $Cv/r_v$，故 $\xi\lesssim r_v(\log r_v)^\alpha$。又 $B_\beta\lesssim(\log\xi)^{2\alpha+1}\lesssim L^{2\alpha+1}$；将真实 $-\partial_\beta(1/v)\gtrsim1/B_\beta$ 从 $c-\delta$ 至 $c-\delta/2$ 积分即得 $v\lesssim\delta^{-1}L^{2\alpha+1}$。所以起温 $\xi_{c-\delta}\le C\delta^{-2/3}L^{(5\alpha+2)/3}$，而终温的上述半方差下盖给
$$
   \Delta\log\xi\ge \tfrac23(k-3\alpha-1)\log L-O(1).
$$
这期间 $\Delta s\le(2k+2\alpha+1)\log L+C$，由 $v_{c-\delta}\ge c'/\delta$ 即可。应用 (1)、(5)。固定的 $k$ 门槛使用了真实温度界，无须预估四阶趋零的速度或热分离的混合速度。[真实热带所保留的磁长度](spectral-width-thermal-flow.md) · [锐长度下的轴腿与易感率比较](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

因此 (1) 是对两个实温长度比的上盖，(8) 是把它与同段原磁长度下盖对接后的排除。仍允许低极点份额随温度趋零，只要在长度实际增长的温段足以支付这项积分；上述结论未给该份额固定正下界。
